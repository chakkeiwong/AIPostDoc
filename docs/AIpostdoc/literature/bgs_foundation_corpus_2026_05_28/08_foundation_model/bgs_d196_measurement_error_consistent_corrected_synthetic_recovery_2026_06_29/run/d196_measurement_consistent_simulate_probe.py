#!/usr/bin/env python3
"""Corrected synthetic probe with fixed-R measurement-error draws for D196."""

from __future__ import annotations

import importlib.util
import json
import re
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
D170_MOD = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29/local_inputs/d170_b16_synthetic_dynare_replay.mod"
OBSERVABLES = [
    "GDP",
    "Cons",
    "Inv",
    "Lab",
    "Infl",
    "Wage",
    "FFR",
    "CB_Bonds_10Y",
    "CBL",
    "CB_Loans",
    "GZSpread",
]
SHOCK_TO_SIG = {
    "e_z": "sig_z",
    "e_u": "sig_u",
    "e_g": "sig_g",
    "e_i": "sig_i",
    "e_r": "sig_r",
    "e_p": "sig_p",
    "e_w": "sig_w",
    "e_lk": "sig_lk",
    "e_qe_b": "sig_qe_b",
    "e_qe_k": "sig_qe_k",
    "e_cbl": "sig_cbl",
}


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


def dynare_measurement_stderr() -> np.ndarray:
    text = D170_MOD.read_text(encoding="utf-8")
    out: dict[str, float] = {}
    for match in re.finditer(r"var\s+([A-Za-z0-9_]+)\s*;\s*\n\s*stderr\s+([-+0-9.eE]+)\s*;", text):
        name, value = match.group(1), float(match.group(2))
        if name in OBSERVABLES:
            out[name] = value
    missing = sorted(set(OBSERVABLES) - set(out))
    if missing:
        raise RuntimeError(f"missing measurement stderr entries: {missing}")
    return np.asarray([out[obs] for obs in OBSERVABLES], dtype=float)


def main() -> int:
    if len(sys.argv) != 6:
        print("usage: d196_measurement_consistent_simulate_probe.py SEED NOBS SCALE OUT_NPZ OUT_JSON", file=sys.stderr)
        return 2
    seed = int(sys.argv[1])
    nobs = int(sys.argv[2])
    scale = float(sys.argv[3])
    out_npz = Path(sys.argv[4])
    out_json = Path(sys.argv[5])
    out_npz.parent.mkdir(parents=True, exist_ok=True)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {"seed": seed, "nobs": nobs, "scale": scale, "status": "STARTED"}
    try:
        d170 = load_module(D170_SCRIPT, "d196_probe_d170")
        wrapper, names, _loaded, raw_mode = d170.setup_b16_wrapper()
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
        shocks = list(getattr(mod, "shocks", []))
        neps = len(shocks)
        state_dim = len(getattr(mod, "vv", []))
        mapping_rows = []
        sigma_values = []
        for shock in shocks:
            sig_name = SHOCK_TO_SIG.get(shock)
            if sig_name is None or sig_name not in names:
                raise RuntimeError(f"unresolved corrected shock sigma mapping for {shock}")
            sigma = float(raw_mode[names.index(sig_name)])
            sigma_values.append(sigma)
            mapping_rows.append({"shock": shock, "sigma_parameter": sig_name, "sigma_value": sigma})
        shock_sigma = np.asarray(sigma_values, dtype=float)
        meas_stderr = dynare_measurement_stderr()
        rng = np.random.default_rng(seed)
        resid = rng.normal(loc=0.0, scale=scale, size=(1, nobs - 1, neps)) * shock_sigma.reshape(1, 1, neps)
        source = {
            "pars": np.asarray(raw_mode, dtype=float).reshape(1, -1),
            "resid": resid,
            "init": np.zeros((1, state_dim), dtype=float),
        }
        sim, lk, flags = mod.simulate(source=source, verbose=False, debug=True)
        sim_arr = np.asarray(sim, dtype=float)
        structural_obs = np.asarray(mod.obs(sim_arr, pars=source["pars"]), dtype=float)
        measurement_error = rng.normal(loc=0.0, scale=meas_stderr.reshape(1, 1, -1), size=structural_obs.shape)
        obs_arr = structural_obs + measurement_error
        flags_arr = np.asarray(flags)
        finite = bool(np.isfinite(sim_arr).all() and np.isfinite(obs_arr).all())
        flag_any = bool(flags_arr.any())
        nonzero = bool(np.max(np.abs(resid)) > 0.0 and np.max(np.abs(measurement_error)) > 0.0)
        np.savez_compressed(
            out_npz,
            pars=source["pars"],
            resid=resid,
            init=source["init"],
            sim=sim_arr,
            structural_obs=structural_obs,
            measurement_error=measurement_error,
            obs=obs_arr,
            flags=flags_arr,
            LK=np.asarray(lk),
            mapping=np.asarray(json.dumps(mapping_rows), dtype=object),
            measurement_stderr=meas_stderr,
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
                "measurement_stderr": meas_stderr,
                "max_abs_resid": float(np.max(np.abs(resid))),
                "max_abs_measurement_error": float(np.max(np.abs(measurement_error))),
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
                "max_abs_measurement_error": float("nan"),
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
