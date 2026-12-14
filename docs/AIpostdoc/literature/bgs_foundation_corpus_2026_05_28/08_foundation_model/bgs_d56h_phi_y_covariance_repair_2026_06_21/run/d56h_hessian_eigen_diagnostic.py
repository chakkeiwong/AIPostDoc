#!/usr/bin/env python3
"""Localize non-positive Hessian directions in a D56H mode artifact."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode_path")
    parser.add_argument("--label", required=True)
    parser.add_argument("--top", type=int, default=8)
    args = parser.parse_args()

    path = Path(args.mode_path)
    if not path.is_absolute():
        path = (PACKAGE / path).resolve()
    data = sio.loadmat(path)
    hh = np.asarray(data["hh"], dtype=float)
    names = names_from_mat(data["parameter_names"])
    sym = 0.5 * (hh + hh.T)
    vals, vecs = np.linalg.eigh(sym)
    order = np.argsort(vals)
    result: dict[str, object] = {
        "mode_path": str(path.relative_to(ROOT)),
        "n_parameters": len(names),
        "all_finite": bool(np.isfinite(hh).all()),
        "min_eigenvalue": float(vals[order[0]]),
        "max_eigenvalue": float(vals[order[-1]]),
        "negative_eigenvalue_count": int((vals < -1e-8).sum()),
        "near_zero_eigenvalue_count": int((np.abs(vals) <= 1e-8).sum()),
        "smallest_eigenvalues": [float(vals[idx]) for idx in order[: min(10, len(order))]],
        "non_claim": "Hessian eigen diagnostic only; no posterior/convergence/final BGS claim.",
    }
    weak = []
    for rank, eig_idx in enumerate(order[: min(5, len(order))], start=1):
        vec = vecs[:, eig_idx]
        top_indices = np.argsort(np.abs(vec))[::-1][: args.top]
        weak.append(
            {
                "rank": rank,
                "eigenvalue": float(vals[eig_idx]),
                "top_loadings": [
                    {"parameter": names[idx], "loading": float(vec[idx]), "abs_loading": float(abs(vec[idx]))}
                    for idx in top_indices
                ],
            }
        )
    result["weak_directions"] = weak
    (PACKAGE / f"run/{args.label}_hessian_eigen_diagnostic.json").write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    lines = ["rank\teigenvalue\tparameter\tloading\tabs_loading"]
    for direction in weak:
        for item in direction["top_loadings"]:
            lines.append(
                f"{direction['rank']}\t{direction['eigenvalue']}\t{item['parameter']}\t{item['loading']}\t{item['abs_loading']}"
            )
    (PACKAGE / f"run/{args.label}_hessian_eigen_diagnostic.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + f"| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `{args.label}`. | `run/{args.label}_hessian_eigen_diagnostic.*` | min_eig={result['min_eigenvalue']} |\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
