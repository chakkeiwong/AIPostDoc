#!/usr/bin/env python3
"""Subprocess simulation probe for D173.

The pydsge nonzero-shock transition can segfault inside compiled code. This
helper isolates one seed/scale simulation so the parent D173 runner can record
crashes as rejected scale attempts instead of losing the whole run.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
D170_SCRIPT = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29/run/d170_synthetic_known_truth_preflight.py"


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
    if len(sys.argv) != 5:
        print("usage: d173_simulate_probe.py SEED SCALE OUT_NPZ OUT_JSON", file=sys.stderr)
        return 2
    seed = int(sys.argv[1])
    scale = float(sys.argv[2])
    out_npz = Path(sys.argv[3])
    out_json = Path(sys.argv[4])
    out_npz.parent.mkdir(parents=True, exist_ok=True)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "seed": seed,
        "scale": scale,
        "status": "STARTED",
    }
    try:
        d170 = load_module(D170_SCRIPT, "d173_probe_d170")
        wrapper, names, loaded, raw_mode = d170.setup_b16_wrapper()
        mod = wrapper.mod
        if hasattr(mod, "pool"):
            try:
                mod.pool.close()
            except Exception:
                pass
            try:
                delattr(mod, "pool")
            except Exception:
                pass

        nobs = int(getattr(loaded, "shape", [186])[0])
        neps = len(getattr(mod, "shocks", []))
        state_dim = len(getattr(mod, "vv", []))
        shock_sigma = np.asarray(
            [float(raw_mode[names.index(name)]) if name in names else 1.0 for name in getattr(mod, "shocks", [])],
            dtype=float,
        )
        shock_sigma = np.where(np.isfinite(shock_sigma) & (shock_sigma > 0), shock_sigma, 1.0)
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
        )
        result.update(
            {
                "status": "ACCEPT_FINITE_NONZERO" if finite and not flag_any and nonzero else "REJECT_NONFINITE_OR_FLAGGED",
                "finite": finite,
                "flag_any": flag_any,
                "nonzero": nonzero,
                "nobs": nobs,
                "neps": neps,
                "state_dim": state_dim,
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
                "nonzero": True,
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
