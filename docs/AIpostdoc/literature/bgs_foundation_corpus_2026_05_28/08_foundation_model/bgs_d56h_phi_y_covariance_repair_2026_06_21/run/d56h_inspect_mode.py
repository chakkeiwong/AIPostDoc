#!/usr/bin/env python3
"""Inspect a D56H mode artifact."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]


def finite_count(values: np.ndarray) -> str:
    return f"{int(np.isfinite(values).sum())}/{int(values.size)}"


def names_from_mat(value: np.ndarray) -> list[str]:
    names = []
    arr = np.asarray(value)
    for item in arr[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def inspect(path: Path) -> dict[str, object]:
    result: dict[str, object] = {
        "mode_path": str(path.relative_to(ROOT)) if path.exists() else str(path),
        "mode_file_present": path.exists(),
    }
    if not path.exists():
        return result
    data = sio.loadmat(path)
    result["keys"] = sorted(key for key in data if not key.startswith("__"))
    names: list[str] = []
    if "parameter_names" in data:
        names = names_from_mat(data["parameter_names"])
        result["parameter_count"] = len(names)
        result["parameter_names"] = names
    if "xparam1" in data:
        xparam1 = np.asarray(data["xparam1"], dtype=float).reshape(-1)
        result["xparam1_shape"] = list(np.asarray(data["xparam1"]).shape)
        result["xparam1_finite"] = finite_count(xparam1)
        result["xparam1_min"] = float(np.nanmin(xparam1))
        result["xparam1_max"] = float(np.nanmax(xparam1))
        if names and len(names) == len(xparam1):
            result["xparam1_by_name"] = {name: float(xparam1[idx]) for idx, name in enumerate(names)}
    if "hh" in data:
        hh = np.asarray(data["hh"], dtype=float)
        result["hh_shape"] = list(hh.shape)
        result["hh_finite"] = finite_count(hh)
        result["hh_nonfinite_entries"] = int((~np.isfinite(hh)).sum())
        bad = np.argwhere(~np.isfinite(hh))
        bad_indices = sorted(set(int(i) for i in bad[:, 0]) | set(int(j) for j in bad[:, 1])) if bad.size else []
        result["hh_nonfinite_indices"] = bad_indices
        if names:
            result["hh_nonfinite_parameter_names"] = [names[idx] for idx in bad_indices]
        if np.isfinite(hh).all():
            try:
                np.linalg.cholesky(hh)
                result["hh_cholesky"] = "pass"
            except Exception as exc:  # noqa: BLE001
                result["hh_cholesky"] = f"fail:{type(exc).__name__}"
        else:
            result["hh_cholesky"] = "fail:nonfinite"
    if "fval" in data:
        result["fval"] = float(np.asarray(data["fval"]).reshape(-1)[0])
    finite_x = str(result.get("xparam1_finite", "0/1")).split("/")
    finite_hh = str(result.get("hh_finite", "0/1")).split("/")
    result["passes_finite_covariance_gate"] = (
        result.get("mode_file_present") is True
        and len(finite_x) == 2
        and finite_x[0] == finite_x[1]
        and len(finite_hh) == 2
        and finite_hh[0] == finite_hh[1]
        and result.get("hh_cholesky") == "pass"
    )
    result["non_claim"] = "Mode inspection only; no posterior/convergence/final BGS claim."
    return result


def append_progress(row: str) -> None:
    path = PACKAGE / "progress_ledger.md"
    path.write_text(path.read_text(encoding="utf-8") + row, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode_path")
    parser.add_argument("--label", required=True)
    args = parser.parse_args()
    path = Path(args.mode_path)
    if not path.is_absolute():
        path = (PACKAGE / path).resolve()
    result = inspect(path)
    (PACKAGE / f"run/{args.label}_mode_inspection.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["field\tvalue"]
    for key, value in result.items():
        if isinstance(value, (dict, list)):
            value = json.dumps(value)
        lines.append(f"{key}\t{value}")
    (PACKAGE / f"run/{args.label}_mode_inspection.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    append_progress(
        f"| 2026-06-21 inspect | Inspected mode artifact for `{args.label}`. | `run/{args.label}_mode_inspection.*` | pass={result.get('passes_finite_covariance_gate')} |\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
