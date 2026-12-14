#!/usr/bin/env python3
"""Inspect D56F Dynare mode artifacts for finite/PD covariance gates."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]


def mat_names(values: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def finite_count(values: np.ndarray) -> str:
    return f"{int(np.isfinite(values).sum())}/{int(values.size)}"


def cholesky_status(values: np.ndarray) -> str:
    try:
        np.linalg.cholesky(values)
        return "pass"
    except Exception as exc:  # noqa: BLE001
        return f"fail:{type(exc).__name__}"


def inspect_mode(path: Path) -> dict[str, object]:
    result: dict[str, object] = {
        "mode_path": str(path.relative_to(ROOT)) if path.exists() else str(path),
        "mode_file_present": path.exists(),
    }
    if not path.exists():
        return result

    data = sio.loadmat(path)
    result["mat_keys"] = sorted(key for key in data.keys() if not key.startswith("__"))
    if "xparam1" in data:
        xparam1 = np.asarray(data["xparam1"], dtype=float).reshape(-1)
        result["xparam1_shape"] = list(np.asarray(data["xparam1"]).shape)
        result["xparam1_finite"] = finite_count(xparam1)
        result["xparam1_min"] = float(np.nanmin(xparam1))
        result["xparam1_max"] = float(np.nanmax(xparam1))
    else:
        xparam1 = np.asarray([])
        result["xparam1_finite"] = "missing"

    if "parameter_names" in data:
        names = mat_names(np.asarray(data["parameter_names"]))
        result["parameter_count"] = len(names)
        result["parameter_names"] = names
        if xparam1.size == len(names):
            watched = {}
            for name in ["rho_g", "lamb_cbl", "phi_y", "mean_l", "rho_i", "rho_w", "rootb2"]:
                if name in names:
                    watched[name] = float(xparam1[names.index(name)])
            result["watched_parameters"] = watched
    else:
        result["parameter_count"] = "missing"

    if "hh" in data:
        hh = np.asarray(data["hh"], dtype=float)
        result["hh_shape"] = list(hh.shape)
        result["hh_finite"] = finite_count(hh)
        result["hh_nonfinite_entries"] = int((~np.isfinite(hh)).sum())
        if hh.ndim == 2 and hh.shape[0] == hh.shape[1]:
            result["hh_sym_abs_max"] = float(np.nanmax(np.abs(hh - hh.T)))
            result["hh_cholesky"] = cholesky_status(hh)
            hh_sym = (hh + hh.T) / 2
            if np.isfinite(hh_sym).all():
                eig = np.linalg.eigvalsh(hh_sym)
                result["hh_sym_eig_min"] = float(eig.min())
                result["hh_sym_eig_max"] = float(eig.max())
                result["hh_sym_nonpositive_count"] = int((eig <= 0).sum())
            else:
                result["hh_sym_eig_status"] = "nonfinite"
    else:
        result["hh_finite"] = "missing"
        result["hh_cholesky"] = "missing"

    if "fval" in data:
        result["fval"] = float(np.asarray(data["fval"]).reshape(-1)[0])

    result["passes_finite_pd_gate"] = (
        result.get("mode_file_present") is True
        and isinstance(result.get("xparam1_finite"), str)
        and str(result.get("xparam1_finite")).split("/")[0] == str(result.get("xparam1_finite")).split("/")[-1]
        and isinstance(result.get("hh_finite"), str)
        and str(result.get("hh_finite")).split("/")[0] == str(result.get("hh_finite")).split("/")[-1]
        and result.get("hh_cholesky") == "pass"
    )
    result["non_claim"] = "Mode artifact inspection only; posterior validity and BGS truth remain unclaimed."
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode_path")
    parser.add_argument("--label", required=True)
    args = parser.parse_args()
    path = Path(args.mode_path)
    if not path.is_absolute():
        path = (PACKAGE / path).resolve()

    result = inspect_mode(path)
    json_path = PACKAGE / f"run/{args.label}_mode_inspection.json"
    tsv_path = PACKAGE / f"run/{args.label}_mode_inspection.tsv"
    json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["field\tvalue"]
    for key, value in result.items():
        if isinstance(value, (dict, list)):
            value = json.dumps(value)
        lines.append(f"{key}\t{value}")
    tsv_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
