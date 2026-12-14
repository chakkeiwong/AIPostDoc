#!/usr/bin/env python3
"""Count nonfinite Hessian rows/columns for D60 mode artifacts."""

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
    names: list[str] = []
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
    args = parser.parse_args()

    path = Path(args.mode_path)
    if not path.is_absolute():
        path = (PACKAGE / path).resolve()
    result: dict[str, Any] = {
        "mode_path": str(path.relative_to(ROOT)),
        "mode_file_present": path.exists(),
        "non_claim": "D60 Hessian row/column diagnostic only; no posterior/convergence/final BGS claim.",
    }
    if path.exists():
        data = sio.loadmat(path)
        names = names_from_mat(data["parameter_names"])
        hh = np.asarray(data["hh"], dtype=float)
        bad = ~np.isfinite(hh)
        row_counts = bad.sum(axis=1)
        col_counts = bad.sum(axis=0)
        result.update(
            {
                "n_parameters": len(names),
                "nonfinite_entries": int(bad.sum()),
                "all_finite": bool(np.isfinite(hh).all()),
                "rowcol_counts": [
                    {
                        "parameter": names[i],
                        "row_nonfinite": int(row_counts[i]),
                        "col_nonfinite": int(col_counts[i]),
                        "combined": int(row_counts[i] + col_counts[i]),
                    }
                    for i in range(len(names))
                    if row_counts[i] or col_counts[i]
                ],
            }
        )
        result["rowcol_counts"].sort(key=lambda item: item["combined"], reverse=True)

    out_json = PACKAGE / "run" / f"{args.label}_hessian_rowcol_diagnostic.json"
    out_tsv = PACKAGE / "run" / f"{args.label}_hessian_rowcol_diagnostic.tsv"
    out_json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    rows = ["parameter\trow_nonfinite\tcol_nonfinite\tcombined"]
    for item in result.get("rowcol_counts", []):
        rows.append(
            f"{item['parameter']}\t{item['row_nonfinite']}\t{item['col_nonfinite']}\t{item['combined']}"
        )
    out_tsv.write_text("\n".join(rows) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + f"| 2026-06-21 inspect | Ran D60 Hessian row/column diagnostic for `{args.label}`. | `run/{args.label}_hessian_rowcol_diagnostic.*` | nonfinite_entries={result.get('nonfinite_entries', 'missing')} |\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
