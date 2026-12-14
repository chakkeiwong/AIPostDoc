#!/usr/bin/env python3
"""Inspect D60 Dynare mode artifacts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


PACKAGE = Path(__file__).resolve().parents[1]


def mat_names(raw: np.ndarray) -> list[str]:
    names: list[str] = []
    arr = np.asarray(raw)
    for item in arr[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def cholesky_status(matrix: np.ndarray) -> str:
    if not np.isfinite(matrix).all():
        return "fail:nonfinite"
    try:
        np.linalg.cholesky(matrix)
        return "pass"
    except Exception as exc:  # pragma: no cover - diagnostic script
        return f"fail:{type(exc).__name__}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode_path")
    parser.add_argument("--label", required=True)
    args = parser.parse_args()

    mode_path = Path(args.mode_path)
    if not mode_path.is_absolute():
        mode_path = PACKAGE / mode_path
    result: dict[str, Any] = {
        "mode_path": str(mode_path),
        "mode_file_present": mode_path.exists(),
        "passes_finite_pd_covariance_gate": False,
        "non_claim": "D60 mode inspection only; no posterior/convergence/final BGS claim.",
    }
    if mode_path.exists():
        data = sio.loadmat(mode_path)
        result["keys"] = sorted(key for key in data if not key.startswith("__"))
        if "parameter_names" in data:
            names = mat_names(data["parameter_names"])
            result["parameter_count"] = len(names)
            result["parameter_names"] = names
        else:
            names = []
        if "xparam1" in data:
            xparam1 = np.asarray(data["xparam1"], dtype=float)
            result["xparam1_shape"] = list(xparam1.shape)
            result["xparam1_finite"] = finite_count(xparam1)
            if names and xparam1.size == len(names):
                result["xparam1_by_name"] = dict(zip(names, [float(x) for x in xparam1.reshape(-1)]))
        if "hh" in data:
            hh = np.asarray(data["hh"], dtype=float)
            result["hh_shape"] = list(hh.shape)
            result["hh_finite"] = finite_count(hh)
            result["hh_nonfinite_entries"] = int((~np.isfinite(hh)).sum())
            result["hh_cholesky"] = cholesky_status(hh)
            if names and hh.shape[0] == len(names):
                bad = sorted(
                    {
                        names[i]
                        for i, j in np.argwhere(~np.isfinite(hh))
                    }
                    | {
                        names[j]
                        for i, j in np.argwhere(~np.isfinite(hh))
                    }
                )
                result["hh_nonfinite_parameter_names"] = bad
        if "fval" in data:
            result["fval"] = float(np.asarray(data["fval"]).reshape(-1)[0])
        x_num, x_den = result.get("xparam1_finite", "0/1").split("/")
        h_num, h_den = result.get("hh_finite", "0/1").split("/")
        result["passes_finite_pd_covariance_gate"] = bool(
            x_num == x_den and h_num == h_den and result.get("hh_cholesky") == "pass"
        )

    out_json = PACKAGE / "run" / f"{args.label}_mode_inspection.json"
    out_tsv = PACKAGE / "run" / f"{args.label}_mode_inspection.tsv"
    out_json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in result.items()]
    out_tsv.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
