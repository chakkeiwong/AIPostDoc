#!/usr/bin/env python3
"""Summarize BGS convergence-ladder logs into candidate/blocker matrices."""

from __future__ import annotations

import csv
import re
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = RUN_DIR.parent


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def parse_residuals(text: str) -> tuple[int | None, int | None, float | None]:
    found = None
    m = re.search(r"Found\s+(\d+)\s+equation\(s\)", text)
    if m:
        found = int(m.group(1))
    vals = [float(m.group(1)) for m in re.finditer(r"Equation number\s+\d+\s*:\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*:", text)]
    if not vals:
        return found, None, None
    nonzero = sum(1 for val in vals if abs(val) > 1e-10)
    max_abs = max(abs(val) for val in vals)
    return found, nonzero, max_abs


def stage_status(text: str, ladder_exit: str) -> tuple[str, str, str, str]:
    resid_status = "PASS" if "Residuals of the static equations" in text else "NOT_REACHED"
    steady_status = "PASS" if re.search(r"STEADY-STATE RESULTS|steady state", text, re.IGNORECASE) else "NOT_REACHED_OR_BLOCKED"
    check_status = "PASS_OR_OUTPUT_PRESENT" if re.search(r"EIGENVALUES|Blanchard|Rank condition", text, re.IGNORECASE) else "NOT_REACHED_OR_BLOCKED"
    diagnostics_status = "OUTPUT_PRESENT" if re.search(r"MODEL_DIAGNOSTICS|model diagnostics|model_diagnostics", text, re.IGNORECASE) else "NOT_REACHED_OR_UNAVAILABLE"
    if ladder_exit != "0":
        if resid_status == "NOT_REACHED":
            resid_status = "BLOCK"
        elif steady_status != "PASS":
            steady_status = "BLOCK_OR_NO_STEADY_OUTPUT"
        elif check_status != "PASS_OR_OUTPUT_PRESENT":
            check_status = "BLOCK_OR_NO_CHECK_OUTPUT"
    return resid_status, steady_status, check_status, diagnostics_status


def first_blocker(parser_exit: str, ladder_exit: str, text: str, stderr: str) -> str:
    if parser_exit != "0":
        return "PARSER_BLOCK"
    if ladder_exit == "0":
        return "NO_FIRST_LADDER_BLOCKER"
    combined = text + "\n" + stderr
    if "Impossible to find the steady state" in combined or "The steadystate file did not compute" in combined:
        return "STEADY_BLOCKER"
    if "MODEL_DIAGNOSTICS" in combined or "model_diagnostics" in combined:
        return "MODEL_DIAGNOSTICS_ENV_OR_MODEL_BLOCKER"
    if "Blanchard" in combined or "Rank condition" in combined:
        return "CHECK_DETERMINACY_BLOCKER"
    return "UNCLASSIFIED_LADDER_BLOCKER"


def excerpt(text: str, patterns: list[str], max_lines: int = 8) -> str:
    lines = text.splitlines()
    picked: list[str] = []
    for i, line in enumerate(lines):
        if any(re.search(p, line, re.IGNORECASE) for p in patterns):
            lo = max(0, i - 1)
            hi = min(len(lines), i + 3)
            picked.extend(lines[lo:hi])
            if len(picked) >= max_lines:
                break
    if not picked:
        return "NA"
    cleaned = [ln.replace("|", "\\|").strip() for ln in picked if ln.strip()]
    return "<br>".join(cleaned[:max_lines])


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out) + "\n"


def main() -> None:
    manifest = {row["candidate_id"]: row for row in read_tsv(RUN_DIR / "candidate_generation_manifest.tsv")}
    commands = read_tsv(RUN_DIR / "command_results.tsv")
    ladder_rows = []
    blocker_rows = []
    for row in commands:
        cid = row["candidate_id"]
        log_path = RUN_DIR / "logs" / f"{cid}.dynare.log"
        stdout_path = RUN_DIR / "logs" / f"{cid}_ladder_stdout.log"
        stderr_path = RUN_DIR / "logs" / f"{cid}_ladder_stderr.log"
        text = ""
        if log_path.exists():
            text += log_path.read_text(encoding="utf-8", errors="replace")
        if stdout_path.exists():
            text += "\n" + stdout_path.read_text(encoding="utf-8", errors="replace")
        stderr = stderr_path.read_text(encoding="utf-8", errors="replace") if stderr_path.exists() else ""
        found, nonzero, max_abs = parse_residuals(text)
        resid_status, steady_status, check_status, diagnostics_status = stage_status(text, row["ladder_exit"])
        blocker = first_blocker(row["parser_exit"], row["ladder_exit"], text, stderr)
        m = manifest[cid]
        ladder_rows.append(
            [
                cid,
                m["L64"],
                m["L68"],
                m["EQ8"],
                row["parser_exit"],
                row["ladder_exit"],
                str(found) if found is not None else "NA",
                str(nonzero) if nonzero is not None else "NA",
                f"{max_abs:.10g}" if max_abs is not None else "NA",
                resid_status,
                steady_status,
                check_status,
                diagnostics_status,
                blocker,
            ]
        )
        blocker_rows.append(
            [
                cid,
                blocker,
                excerpt(text + "\n" + stderr, ["Impossible", "steady", "Blanchard", "Rank condition", "MODEL_DIAGNOSTICS", "error"], 10),
            ]
        )

    headers = [
        "candidate",
        "L64",
        "L68",
        "EQ8",
        "parser_exit",
        "ladder_exit",
        "dynare_equations",
        "resid_nonzero",
        "resid_max_abs",
        "resid_stage",
        "steady_stage",
        "check_stage",
        "diagnostics_stage",
        "first_blocker",
    ]
    (PACKAGE_DIR / "candidate_ladder_matrix.md").write_text(
        "# Candidate Ladder Matrix\n\n"
        "Commands: parser, then Octave/Dynare executing `resid(1); steady; check; model_diagnostics;`.\n\n"
        + md_table(headers, ladder_rows),
        encoding="utf-8",
    )
    (PACKAGE_DIR / "survivor_blocker_matrix.md").write_text(
        "# Survivor Blocker Matrix\n\n"
        + md_table(["candidate", "first_blocker", "evidence_excerpt"], blocker_rows),
        encoding="utf-8",
    )
    (RUN_DIR / "ladder_summary.tsv").write_text(
        "\n".join("\t".join(row) for row in [headers] + ladder_rows) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
