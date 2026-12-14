#!/usr/bin/env python3
"""Summarize Dynare resid(1) logs for the D3-D4 residual-only package."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LOGS = ROOT / "logs"
PATTERN = re.compile(r"Equation number\s+(\d+)\s+:\s+([^:]+)\s+:\s+(.*)$")

RUNS = [
    "cand_l64a_l68a_eq8a_zero",
    "cand_l64a_l68a_eq8a_probe_l64",
    "cand_l64a_l68a_eq8a_probe_l68",
    "cand_l64a_l68a_eq8a_probe_eq8",
    "cand_l64a_l68a_eq8a_probe_guard",
]


def parse_log(path: Path) -> list[tuple[int, float, str]]:
    rows: list[tuple[int, float, str]] = []
    for line in path.read_text(errors="replace").splitlines():
        match = PATTERN.search(line)
        if not match:
            continue
        number = int(match.group(1))
        value = float(match.group(2).strip())
        tag = match.group(3).strip()
        rows.append((number, value, tag))
    return rows


def main() -> None:
    raw_path = ROOT / "raw_residuals.tsv"
    matrix_path = ROOT / "residual_signature_matrix.tsv"
    summary_path = ROOT / "residual_summary.tsv"

    with raw_path.open("w") as raw, matrix_path.open("w") as matrix, summary_path.open("w") as summary:
        raw.write("run_id\tequation_number\tresidual\ttag\n")
        matrix.write("run_id\tnonzero_count\tmax_abs_residual\tnonzero_signature\n")
        summary.write("run_id\tresidual_rows\tzero_rows\tnonzero_rows\tmax_abs_residual\n")

        for run_id in RUNS:
            rows = parse_log(LOGS / f"{run_id}.dynare.log")
            nonzero = [(n, v, t) for n, v, t in rows if abs(v) > 1e-12]
            max_abs = max((abs(v) for _, v, _ in rows), default=0.0)

            for number, value, tag in rows:
                raw.write(f"{run_id}\t{number}\t{value:.12g}\t{tag}\n")

            signature = "; ".join(f"{n}:{v:.6g}:{t}" for n, v, t in nonzero)
            if not signature:
                signature = "ALL_ZERO"
            matrix.write(f"{run_id}\t{len(nonzero)}\t{max_abs:.12g}\t{signature}\n")
            summary.write(f"{run_id}\t{len(rows)}\t{len(rows)-len(nonzero)}\t{len(nonzero)}\t{max_abs:.12g}\n")


if __name__ == "__main__":
    main()

