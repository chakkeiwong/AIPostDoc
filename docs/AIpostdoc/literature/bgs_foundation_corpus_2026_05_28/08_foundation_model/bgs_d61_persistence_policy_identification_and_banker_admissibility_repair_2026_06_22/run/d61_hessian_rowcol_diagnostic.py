#!/usr/bin/env python3
"""Summarize nonfinite Hessian rows/columns for D61 mode artifacts."""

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
    for item in np.asarray(raw)[:, 0]:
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
        path = PACKAGE / path
    result: dict[str, Any] = {
        "mode_path": str(path),
        "mode_file_present": path.exists(),
        "non_claim": "D61 Hessian row/column diagnostic only.",
    }
    rows: list[dict[str, Any]] = []
    if path.exists():
        data = sio.loadmat(path)
        names = mat_names(data["parameter_names"])
        hh = np.asarray(data["hh"], dtype=float)
        bad = ~np.isfinite(hh)
        for idx, name in enumerate(names):
            row_bad = int(bad[idx, :].sum())
            col_bad = int(bad[:, idx].sum())
            if row_bad or col_bad:
                rows.append(
                    {
                        "parameter": name,
                        "row_nonfinite": row_bad,
                        "col_nonfinite": col_bad,
                        "combined": row_bad + col_bad,
                    }
                )
        rows.sort(key=lambda item: (-int(item["combined"]), str(item["parameter"])))
        result["rows"] = rows
        result["nonfinite_entries"] = int(bad.sum())

    (PACKAGE / f"run/{args.label}_hessian_rowcol_diagnostic.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["parameter\trow_nonfinite\tcol_nonfinite\tcombined"]
    for row in rows:
        lines.append(f"{row['parameter']}\t{row['row_nonfinite']}\t{row['col_nonfinite']}\t{row['combined']}")
    (PACKAGE / f"run/{args.label}_hessian_rowcol_diagnostic.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
