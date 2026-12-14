#!/usr/bin/env python3
"""Localize non-positive Hessian directions in D59 mode artifacts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]


def names_from_mat(value: np.ndarray) -> list[str]:
    names = []
    arr = np.asarray(value)
    for item in arr[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def submatrix_status(hh: np.ndarray, names: list[str], name: str) -> dict[str, Any]:
    idx = names.index(name)
    keep = [i for i in range(len(names)) if i != idx]
    sub = 0.5 * (hh[np.ix_(keep, keep)] + hh[np.ix_(keep, keep)].T)
    if not np.isfinite(sub).all():
        return {
            "dropped_parameter": name,
            "all_finite": False,
            "cholesky": "fail:nonfinite",
            "min_eigenvalue": None,
        }
    vals = np.linalg.eigvalsh(sub)
    try:
        np.linalg.cholesky(sub)
        chol = "pass"
    except Exception as exc:  # pragma: no cover - diagnostic script
        chol = f"fail:{type(exc).__name__}"
    return {
        "dropped_parameter": name,
        "all_finite": True,
        "cholesky": chol,
        "min_eigenvalue": float(vals[0]),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode_path")
    parser.add_argument("--label", required=True)
    parser.add_argument("--top", type=int, default=10)
    args = parser.parse_args()

    path = Path(args.mode_path)
    if not path.is_absolute():
        path = (PACKAGE / path).resolve()
    data = sio.loadmat(path)
    hh = np.asarray(data["hh"], dtype=float)
    names = names_from_mat(data["parameter_names"])
    result: dict[str, Any] = {
        "mode_path": str(path.relative_to(ROOT)),
        "n_parameters": len(names),
        "all_finite": bool(np.isfinite(hh).all()),
        "non_claim": "D59 Hessian eigen diagnostic only; no posterior/convergence/final BGS claim.",
    }
    if not np.isfinite(hh).all():
        bad_indices = np.argwhere(~np.isfinite(hh))
        bad_names = sorted({names[i] for i, _ in bad_indices} | {names[j] for _, j in bad_indices})
        result.update(
            {
                "finite_pd_gate": False,
                "nonfinite_entries": int((~np.isfinite(hh)).sum()),
                "nonfinite_parameter_names": bad_names,
            }
        )
    else:
        sym = 0.5 * (hh + hh.T)
        vals, vecs = np.linalg.eigh(sym)
        order = np.argsort(vals)
        try:
            np.linalg.cholesky(sym)
            chol = "pass"
        except Exception as exc:  # pragma: no cover - diagnostic script
            chol = f"fail:{type(exc).__name__}"
        weak = []
        leave_one_out_names: list[str] = []
        for rank, eig_idx in enumerate(order[: min(5, len(order))], start=1):
            vec = vecs[:, eig_idx]
            top_indices = np.argsort(np.abs(vec))[::-1][: args.top]
            top_loadings = [
                {
                    "parameter": names[idx],
                    "loading": float(vec[idx]),
                    "abs_loading": float(abs(vec[idx])),
                }
                for idx in top_indices
            ]
            if rank == 1:
                leave_one_out_names = [item["parameter"] for item in top_loadings]
            weak.append(
                {
                    "rank": rank,
                    "eigenvalue": float(vals[eig_idx]),
                    "top_loadings": top_loadings,
                }
            )
        result.update(
            {
                "finite_pd_gate": bool(chol == "pass"),
                "hh_cholesky": chol,
                "min_eigenvalue": float(vals[order[0]]),
                "max_eigenvalue": float(vals[order[-1]]),
                "negative_eigenvalue_count": int((vals < -1e-8).sum()),
                "near_zero_eigenvalue_count": int((np.abs(vals) <= 1e-8).sum()),
                "smallest_eigenvalues": [float(vals[idx]) for idx in order[: min(10, len(order))]],
                "weak_directions": weak,
                "leave_one_out_top_direction": [
                    submatrix_status(hh, names, name) for name in leave_one_out_names
                ],
            }
        )

    out_json = PACKAGE / "run" / f"{args.label}_hessian_eigen_diagnostic.json"
    out_tsv = PACKAGE / "run" / f"{args.label}_hessian_eigen_diagnostic.tsv"
    out_json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    rows = ["kind\trank\teigenvalue\tparameter\tloading\tabs_loading\tcholesky\tmin_eigenvalue"]
    for direction in result.get("weak_directions", []):
        for item in direction["top_loadings"]:
            rows.append(
                "weak_direction\t"
                f"{direction['rank']}\t{direction['eigenvalue']}\t"
                f"{item['parameter']}\t{item['loading']}\t{item['abs_loading']}\t\t"
            )
    for item in result.get("leave_one_out_top_direction", []):
        rows.append(
            "leave_one_out\t\t\t"
            f"{item['dropped_parameter']}\t\t\t{item['cholesky']}\t{item['min_eigenvalue']}"
        )
    if "nonfinite_parameter_names" in result:
        for name in result["nonfinite_parameter_names"]:
            rows.append(f"nonfinite\t\t\t{name}\t\t\tfail:nonfinite\t")
    out_tsv.write_text("\n".join(rows) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + f"| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `{args.label}`. | `run/{args.label}_hessian_eigen_diagnostic.*` | finite_pd={result['finite_pd_gate']} |\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
