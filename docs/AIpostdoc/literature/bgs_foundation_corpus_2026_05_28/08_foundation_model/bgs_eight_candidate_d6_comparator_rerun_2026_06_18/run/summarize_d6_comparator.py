#!/usr/bin/env python3
"""Summarize the D6 eight-candidate comparator rerun."""

from __future__ import annotations

import csv
import re
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = RUN_DIR.parent


BRANCHES = {
    "cand_l64a_l68a_eq8a": ("A", "A", "A"),
    "cand_l64a_l68a_eq8b": ("A", "A", "B"),
    "cand_l64a_l68b_eq8a": ("A", "B", "A"),
    "cand_l64a_l68b_eq8b": ("A", "B", "B"),
    "cand_l64b_l68a_eq8a": ("B", "A", "A"),
    "cand_l64b_l68a_eq8b": ("B", "A", "B"),
    "cand_l64b_l68b_eq8a": ("B", "B", "A"),
    "cand_l64b_l68b_eq8b": ("B", "B", "B"),
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def parse_residuals(text: str) -> tuple[int | None, int | None, float | None]:
    found = None
    match = re.search(r"Found\s+(\d+)\s+equation\(s\)", text)
    if match:
        found = int(match.group(1))
    values = [
        float(match.group(1))
        for match in re.finditer(
            r"Equation number\s+\d+\s*:\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*:",
            text,
        )
    ]
    if not values:
        return found, None, None
    return found, sum(1 for value in values if abs(value) > 1e-10), max(abs(value) for value in values)


def parse_check(text: str) -> tuple[str, str, str]:
    unstable = "NA"
    forward = "NA"
    match = re.search(
        r"There are\s+(\d+)\s+eigenvalue\(s\) larger than 1 in modulus\s+for\s+(\d+)\s+forward-looking variable\(s\)",
        text,
        re.MULTILINE,
    )
    if match:
        unstable, forward = match.group(1), match.group(2)
    if re.search(r"The rank condition is verified", text, re.IGNORECASE):
        return "PASS_RANK_CONDITION_VERIFIED", unstable, forward
    if re.search(r"rank condition", text, re.IGNORECASE):
        return "CHECK_OUTPUT_PRESENT_RANK_NOT_VERIFIED_OR_UNCLEAR", unstable, forward
    return "NOT_REACHED_OR_BLOCKED", unstable, forward


def stage_status(text: str, row: dict[str, str]) -> tuple[str, str, str, str, str, str]:
    resid_status = "PASS" if "Residuals of the static equations" in text else "NOT_REACHED"
    steady_status = "PASS" if "STEADY-STATE RESULTS" in text else "NOT_REACHED_OR_BLOCKED"
    check_status, unstable, forward = parse_check(text)
    diagnostics_status = (
        "NO_OBVIOUS_PROBLEMS"
        if re.search(r"MODEL_DIAGNOSTICS:\s+No obvious problems", text, re.IGNORECASE)
        else "OUTPUT_PRESENT"
        if re.search(r"MODEL_DIAGNOSTICS|model diagnostics|model_diagnostics", text, re.IGNORECASE)
        else "NOT_REACHED_OR_UNAVAILABLE"
    )
    if row["dynare_exit"] != "0":
        if resid_status == "NOT_REACHED":
            resid_status = "BLOCK"
        elif steady_status != "PASS":
            steady_status = "BLOCK_OR_NO_STEADY_OUTPUT"
        elif not check_status.startswith("PASS"):
            check_status = "BLOCK_OR_NO_CHECK_OUTPUT"
    return resid_status, steady_status, check_status, unstable, forward, diagnostics_status


def first_blocker(row: dict[str, str], text: str, stderr: str) -> str:
    if row.get("runtime_note", "").startswith("PASS_AFTER_CLEAN_RETRY"):
        return "NO_D6_BLOCKER_AFTER_CLEAN_RETRY"
    if row["parser_pre_exit"] != "0":
        return "PARSER_PRE_BLOCK"
    if row["dynare_exit"] != "0":
        combined = text + "\n" + stderr
        if "Impossible to find the steady state" in combined:
            return "STEADY_BLOCKER"
        if "Rank condition" in combined or "Blanchard" in combined:
            return "CHECK_DETERMINACY_BLOCKER"
        if "MODEL_DIAGNOSTICS" in combined or "model_diagnostics" in combined:
            return "MODEL_DIAGNOSTICS_ENV_OR_MODEL_BLOCKER"
        return "DYNARE_UNCLASSIFIED_BLOCKER"
    if row["parser_post_exit"] != "0":
        return "PARSER_POST_JSON_PRESERVATION_BLOCK"
    return "NO_D6_BLOCKER"


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines) + "\n"


def evidence_excerpt(text: str, stderr: str) -> str:
    combined = (text + "\n" + stderr).splitlines()
    picked: list[str] = []
    patterns = [
        r"Found\s+\d+\s+equation",
        r"STEADY-STATE RESULTS",
        r"There are\s+\d+\s+eigenvalue",
        r"rank condition",
        r"MODEL_DIAGNOSTICS",
        r"warning:",
        r"error:",
    ]
    for index, line in enumerate(combined):
        if any(re.search(pattern, line, re.IGNORECASE) for pattern in patterns):
            lo = max(0, index - 1)
            hi = min(len(combined), index + 2)
            picked.extend(combined[lo:hi])
        if len(picked) >= 10:
            break
    return "<br>".join(line.replace("|", "\\|").strip() for line in picked if line.strip()) or "NA"


def main() -> None:
    commands = read_tsv(RUN_DIR / "command_results.tsv")
    retry_path = RUN_DIR / "retry_results.tsv"
    retries = {row["candidate_id"]: row for row in read_tsv(retry_path)} if retry_path.exists() else {}
    headers = [
        "candidate",
        "L64",
        "L68",
        "EQ8",
        "parser_pre_exit",
        "initial_dynare_exit",
        "dynare_exit",
        "parser_post_exit",
        "dynare_equations",
        "resid_nonzero",
        "resid_max_abs",
        "resid_stage",
        "steady_stage",
        "check_stage",
        "unstable_eigenvalues",
        "forward_looking_variables",
        "diagnostics_stage",
        "first_blocker",
        "runtime_note",
    ]
    ladder_rows: list[list[str]] = []
    blocker_rows: list[list[str]] = []
    for row in commands:
        cid = row["candidate_id"]
        initial_dynare_exit = row["dynare_exit"]
        runtime_note = "DIRECT_PASS"
        evidence_root = RUN_DIR
        log_path = RUN_DIR / "logs" / f"{cid}.dynare.log"
        stdout_path = RUN_DIR / "logs" / f"{cid}_dynare_stdout.log"
        stderr_path = RUN_DIR / "logs" / f"{cid}_dynare_stderr.log"
        accepted_row = dict(row)
        retry = retries.get(cid)
        if retry and row["dynare_exit"] != "0" and retry["dynare_exit"] == "0":
            evidence_root = RUN_DIR / retry["retry_dir"]
            log_path = evidence_root / f"{cid}.log"
            stdout_path = evidence_root / "logs" / f"{cid}_retry_dynare_stdout.log"
            stderr_path = evidence_root / "logs" / f"{cid}_retry_dynare_stderr.log"
            accepted_row["parser_pre_exit"] = retry["parser_pre_exit"]
            accepted_row["dynare_exit"] = retry["dynare_exit"]
            accepted_row["parser_post_exit"] = retry["parser_post_exit"]
            runtime_note = f"PASS_AFTER_CLEAN_RETRY_INITIAL_DYNARE_EXIT_{initial_dynare_exit}"
        accepted_row["runtime_note"] = runtime_note
        text = ""
        if log_path.exists():
            text += log_path.read_text(encoding="utf-8", errors="replace")
        if stdout_path.exists():
            text += "\n" + stdout_path.read_text(encoding="utf-8", errors="replace")
        stderr = stderr_path.read_text(encoding="utf-8", errors="replace") if stderr_path.exists() else ""
        dynare_equations, resid_nonzero, resid_max_abs = parse_residuals(text)
        resid_stage, steady_stage, check_stage, unstable, forward, diagnostics_stage = stage_status(text, accepted_row)
        blocker = first_blocker(accepted_row, text, stderr)
        l64, l68, eq8 = BRANCHES[cid]
        ladder_rows.append(
            [
                cid,
                l64,
                l68,
                eq8,
                accepted_row["parser_pre_exit"],
                initial_dynare_exit,
                accepted_row["dynare_exit"],
                accepted_row["parser_post_exit"],
                str(dynare_equations) if dynare_equations is not None else "NA",
                str(resid_nonzero) if resid_nonzero is not None else "NA",
                f"{resid_max_abs:.10g}" if resid_max_abs is not None else "NA",
                resid_stage,
                steady_stage,
                check_stage,
                unstable,
                forward,
                diagnostics_stage,
                blocker,
                runtime_note,
            ]
        )
        blocker_rows.append([cid, blocker, runtime_note, evidence_excerpt(text, stderr)])

    (RUN_DIR / "d6_summary.tsv").write_text(
        "\n".join("\t".join(row) for row in [headers] + ladder_rows) + "\n",
        encoding="utf-8",
    )
    (PACKAGE_DIR / "candidate_ladder_matrix.md").write_text(
        "# Candidate Ladder Matrix\n\n"
        "Commands: parser precheck, Octave/Dynare executing `resid(1); steady; check; model_diagnostics;`, then parser postrun JSON preservation.\n\n"
        + md_table(headers, ladder_rows),
        encoding="utf-8",
    )
    (PACKAGE_DIR / "survivor_blocker_matrix.md").write_text(
        "# Survivor Blocker Matrix\n\n" + md_table(["candidate", "first_blocker", "runtime_note", "evidence_excerpt"], blocker_rows),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
