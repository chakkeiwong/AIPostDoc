#!/usr/bin/env python3
"""Inspect D63 bounded MH mechanics artifacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
RUN = PACKAGE / "run"
METROPOLIS = LOCAL / "d63_candidate_mh40" / "metropolis"
OUTPUT = LOCAL / "d63_candidate_mh40" / "Output"


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def read_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def jsonable(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        if value.dtype == object:
            return {
                "shape": list(value.shape),
                "object_preview": [jsonable(item) for item in value.reshape(-1)[:5]],
            }
        if value.size <= 20:
            return [jsonable(item) for item in value.tolist()]
        return {"shape": list(value.shape), "finite": finite_count(np.asarray(value, dtype=float)) if np.issubdtype(value.dtype, np.number) else "not_numeric"}
    if isinstance(value, (np.integer, np.floating)):
        return value.item()
    if isinstance(value, list):
        return [jsonable(item) for item in value]
    if isinstance(value, tuple):
        return [jsonable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): jsonable(item) for key, item in value.items()}
    return value


def main() -> None:
    chain = METROPOLIS / "d63_candidate_mh40_mh1_blck1.mat"
    history = METROPOLIS / "d63_candidate_mh40_mh_history_0.mat"
    results = OUTPUT / "d63_candidate_mh40_results.mat"
    mh_mode = OUTPUT / "d63_candidate_mh40_mh_mode.mat"
    result: dict[str, Any] = {
        "chain_file": str(chain),
        "chain_file_present": chain.exists(),
        "history_file": str(history),
        "history_file_present": history.exists(),
        "results_file": str(results),
        "results_file_present": results.exists(),
        "mh_mode_file": str(mh_mode),
        "mh_mode_file_present": mh_mode.exists(),
        "mechanics_gate_pass": False,
        "non_claim": "D63 40-draw mechanics only; no posterior validity, convergence, parameter estimate, pydsge-Dynare equivalence, shock extraction, counterfactual, or final BGS truth claim.",
    }
    if chain.exists():
        data = read_mat(chain)
        result["chain_keys"] = sorted(data)
        if "x2" in data:
            x2 = np.asarray(data["x2"], dtype=float)
            result["x2_shape"] = list(x2.shape)
            result["x2_finite"] = finite_count(x2)
        if "logpo2" in data:
            logpo2 = np.asarray(data["logpo2"], dtype=float)
            result["logpo2_shape"] = list(logpo2.shape)
            result["logpo2_finite"] = finite_count(logpo2)
    if history.exists():
        hist = read_mat(history)
        result["history_keys"] = sorted(hist)
        for key in ("acceptance_ratio", "record", "AcceptanceRatio"):
            if key in hist:
                arr = np.asarray(hist[key])
                result[f"history_{key}"] = jsonable(arr)
    x_ok = result.get("x2_finite", "0/1")
    l_ok = result.get("logpo2_finite", "0/1")
    result["mechanics_gate_pass"] = bool(
        chain.exists()
        and results.exists()
        and "/" in x_ok
        and "/" in l_ok
        and x_ok.split("/")[0] == x_ok.split("/")[1]
        and l_ok.split("/")[0] == l_ok.split("/")[1]
    )
    (RUN / "d63_mh40_inspection.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in result.items()]
    (RUN / "d63_mh40_inspection.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
