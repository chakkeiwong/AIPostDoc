#!/usr/bin/env python3
"""Subprocess nonzero synthetic simulation probe for D249.

The pydsge transition can fail hard on some nonzero paths. This probe isolates
one seed/scale attempt so the parent D249 runner records failed scales instead
of losing the whole ladder.
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"

D248_SCRIPT = BASE / "bgs_d248_paper_shadow_zero_shock_synthetic_known_truth_preflight_2026_06_30/run/d248_paper_shadow_zero_shock_synthetic_preflight.py"


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    if len(sys.argv) != 6:
        print("usage: d249_simulate_probe.py SEED NOBS SCALE OUT_NPZ OUT_JSON", file=sys.stderr)
        return 2
    seed = int(sys.argv[1])
    nobs = int(sys.argv[2])
    scale = float(sys.argv[3])
    out_npz = Path(sys.argv[4])
    out_json = Path(sys.argv[5])
    out_npz.parent.mkdir(parents=True, exist_ok=True)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {"seed": seed, "nobs": nobs, "scale": scale, "status": "STARTED"}
    try:
        d248 = load_module(D248_SCRIPT, "d249_probe_d248")
        d248.LOCAL = LOCAL
        d248.RUN = RUN
        d248.LOGS = LOGS
        d248.SYNTH_YAML = LOCAL / "bgs_rnk_exo_l68a_d249_paper_shadow_copy.yaml"
        d248.SYNTH_MODE = LOCAL / "d249_paper_shadow_true_mode.mat"
        shutil.copy2(d248.D246_YAML, d248.SYNTH_YAML)
        shutil.copy2(d248.D246_MODE, d248.SYNTH_MODE)
        mod, _loaded, prior_names, raw_mode, d139a = d248.setup_d246_model()
        if hasattr(mod, "pool"):
            try:
                mod.pool.close()
            except Exception:
                pass
            try:
                delattr(mod, "pool")
            except Exception:
                pass

        shocks = list(getattr(mod, "shocks", []))
        neps = len(shocks)
        state_dim = len(getattr(mod, "vv", []))
        mapping_rows: list[dict[str, Any]] = []
        sigma_values = []
        for shock in shocks:
            sigma_name = d139a.SHOCK_NAME_MAP.get(shock)
            if sigma_name is None or sigma_name not in prior_names:
                raise RuntimeError(f"unresolved shock sigma mapping for {shock}")
            sigma = float(raw_mode[prior_names.index(sigma_name)])
            if not np.isfinite(sigma) or sigma <= 0:
                raise RuntimeError(f"invalid sigma {sigma} for {shock}->{sigma_name}")
            sigma_values.append(sigma)
            mapping_rows.append({"shock": shock, "sigma_parameter": sigma_name, "sigma_value": sigma})
        shock_sigma = np.asarray(sigma_values, dtype=float)
        rng = np.random.default_rng(seed)
        resid = rng.normal(loc=0.0, scale=scale, size=(1, nobs - 1, neps)) * shock_sigma.reshape(1, 1, neps)
        source = {
            "pars": np.asarray(raw_mode, dtype=float).reshape(1, -1),
            "resid": resid,
            "init": np.zeros((1, state_dim), dtype=float),
        }
        sim, lk, flags = mod.simulate(source=source, verbose=False, debug=True)
        sim_arr = np.asarray(sim, dtype=float)
        obs_arr = np.asarray(mod.obs(sim_arr, pars=source["pars"]), dtype=float)
        flags_arr = np.asarray(flags)
        finite = bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all())
        flag_any = bool(flags_arr.any())
        nonzero = bool(np.max(np.abs(resid)) > 0.0)
        np.savez_compressed(
            out_npz,
            pars=source["pars"],
            resid=resid,
            init=source["init"],
            sim=sim_arr,
            obs=obs_arr,
            flags=flags_arr,
            LK=np.asarray(lk),
            mapping=np.asarray(json.dumps(mapping_rows), dtype=object),
        )
        result.update(
            {
                "status": "ACCEPT_FINITE_NONZERO" if finite and not flag_any and nonzero else "REJECT_NONFINITE_OR_FLAGGED",
                "finite": finite,
                "flag_any": flag_any,
                "nonzero": nonzero,
                "neps": neps,
                "state_dim": state_dim,
                "mapping_rows": mapping_rows,
                "max_abs_resid": float(np.max(np.abs(resid))),
                "max_abs_obs": float(np.nanmax(np.abs(obs_arr))) if obs_arr.size else float("nan"),
                "error_type": "",
                "error": "",
            }
        )
        return 0 if result["status"] == "ACCEPT_FINITE_NONZERO" else 1
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "status": "REJECT_EXCEPTION",
                "finite": False,
                "flag_any": "UNKNOWN",
                "nonzero": "UNKNOWN",
                "max_abs_resid": float("nan"),
                "max_abs_obs": float("nan"),
                "error_type": type(exc).__name__,
                "error": str(exc),
            }
        )
        return 1
    finally:
        out_json.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())

