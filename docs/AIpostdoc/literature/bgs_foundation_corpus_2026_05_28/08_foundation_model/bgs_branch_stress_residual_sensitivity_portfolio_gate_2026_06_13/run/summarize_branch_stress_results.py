#!/usr/bin/env python3
"""Summarize parser/resid branch-stress output into package matrices."""

from __future__ import annotations

import csv
import math
import re
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = RUN_DIR.parent


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def parse_residuals(log_path: Path) -> tuple[int | None, list[tuple[int, float, str]]]:
    if not log_path.exists():
        return None, []
    text = log_path.read_text(encoding="utf-8", errors="replace")
    found = None
    m = re.search(r"Found\s+(\d+)\s+equation\(s\)", text)
    if m:
        found = int(m.group(1))
    rows: list[tuple[int, float, str]] = []
    for m in re.finditer(r"Equation number\s+(\d+)\s*:\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*:\s*(.*)", text):
        rows.append((int(m.group(1)), float(m.group(2)), m.group(3).strip()))
    return found, rows


def tag_value(rows: list[tuple[int, float, str]], needle: str) -> str:
    matches = [(num, val, tag) for num, val, tag in rows if needle in tag]
    if not matches:
        return "NA"
    return "; ".join(f"{num}:{val:.10g}:{tag}" for num, val, tag in matches)


def max_abs(rows: list[tuple[int, float, str]], needles: list[str] | None = None) -> float:
    vals = []
    for _num, val, tag in rows:
        if needles is None or any(n in tag for n in needles):
            vals.append(abs(val))
    return max(vals) if vals else math.nan


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out) + "\n"


def main() -> None:
    manifest = read_tsv(RUN_DIR / "generated_branch_stress_files.tsv")
    command_rows = {row["file"]: row for row in read_tsv(RUN_DIR / "command_results.tsv")}

    authoring_rows = []
    parser_rows = []
    run_rows = []
    signature_rows = []
    raw_rows = [["file", "equation_number", "residual", "tag"]]

    for row in manifest:
        file_name = row["file_name"]
        base = file_name[:-4]
        command = command_rows.get(file_name, {"parser_exit": "NA", "resid_exit": "NA"})
        found, residuals = parse_residuals(RUN_DIR / "logs" / f"{base}.dynare.log")
        for num, val, tag in residuals:
            raw_rows.append([file_name, str(num), f"{val:.16g}", tag])

        authoring_rows.append(
            [
                row["branch_key"],
                row["branch_id"],
                row["probe_key"],
                file_name,
                row["file_sha256"][:16],
            ]
        )
        parser_rows.append(
            [
                file_name,
                command["parser_exit"],
                "PASS" if command["parser_exit"] == "0" else "BLOCK",
            ]
        )
        nonzero = sum(1 for _num, val, _tag in residuals if abs(val) > 1e-10)
        run_rows.append(
            [
                file_name,
                command["resid_exit"],
                str(found) if found is not None else "NA",
                str(len(residuals)),
                str(nonzero),
                f"{max_abs(residuals):.10g}" if residuals else "NA",
            ]
        )
        signature_rows.append(
            [
                row["branch_key"],
                row["branch_id"],
                row["probe_key"],
                tag_value(residuals, "NRP-015"),
                tag_value(residuals, "NRP-017"),
                tag_value(residuals, "NRP-009"),
                f"{max_abs(residuals, ['QE_OBSERVABLE', 'CBL_EXECUTABLE', 'OBC_ZLB']):.10g}",
                f"{max_abs(residuals):.10g}" if residuals else "NA",
            ]
        )

    (RUN_DIR / "raw_residuals.tsv").write_text(
        "\n".join("\t".join(r) for r in raw_rows) + "\n", encoding="utf-8"
    )

    (PACKAGE_DIR / "comparator_authoring_manifest.md").write_text(
        "# Comparator Authoring Manifest\n\n"
        "Generated from the 0.859AY `BASE-A` residual file. Only documented L64/L68/EQ8 branch rows were edited.\n\n"
        + md_table(["branch_key", "branch_id", "probe", "file", "sha256_prefix"], authoring_rows),
        encoding="utf-8",
    )
    (PACKAGE_DIR / "parser_result_matrix.md").write_text(
        "# Parser Result Matrix\n\n"
        "Dynare preprocessor command class: `dynare-preprocessor <file> onlyjson json=parse notime`.\n\n"
        + md_table(["file", "parser_exit", "verdict"], parser_rows),
        encoding="utf-8",
    )
    (PACKAGE_DIR / "residual_run_matrix.md").write_text(
        "# Residual Run Matrix\n\n"
        "Runtime command class: Octave/Dynare executing `.mod` files whose active diagnostic command is only `resid(1);`.\n\n"
        + md_table(
            ["file", "resid_exit", "dynare_equations_after_aux", "printed_residual_rows", "nonzero_rows", "max_abs_residual"],
            run_rows,
        ),
        encoding="utf-8",
    )
    (PACKAGE_DIR / "residual_signature_matrix.md").write_text(
        "# Residual Signature Matrix\n\n"
        "Residuals are artificial static `resid(1)` probe signatures. They are not steady states, simulations, or branch truth.\n\n"
        + md_table(
            [
                "branch_key",
                "branch_id",
                "probe",
                "NRP-015 signature",
                "NRP-017 signature",
                "NRP-009 signatures",
                "guard_max_abs",
                "all_max_abs",
            ],
            signature_rows,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
