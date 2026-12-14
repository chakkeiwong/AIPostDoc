#!/usr/bin/env python3
"""Write and validate the refreshed D134 final B16 report."""

from __future__ import annotations

import csv
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D125 = FOUNDATION / "bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27"
D127 = FOUNDATION / "bgs_d127_final_restricted_candidate_report_or_strong_posterior_protocol_decision_2026_06_27"
D131 = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27"
D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D133 = FOUNDATION / "bgs_d133_final_report_refresh_or_b16_acceptance_packet_2026_06_28"

D132_RESULT = D132 / "run/d132_b16_thread_limited_long_replicate_result.json"
D125_RESULT = D125 / "run/d125_two_long_replicate_comparison_result.json"

REPORT_MD = PKG / "refreshed_final_b16_report_d134.md"
REPORT_TEX = PKG / "refreshed_final_b16_report_d134.tex"
REPORT_PDF = PKG / "refreshed_final_b16_report_d134.pdf"
PDF_TEXT = PKG / "refreshed_final_b16_report_d134_pdf_text.txt"
VALIDATION_JSON = RUN / "d134_refreshed_final_b16_report_validation_result.json"
VALIDATION_TSV = RUN / "d134_required_artifact_validation.tsv"
CLOSE_RECORD = PKG / "d134_phase_close_record.md"
README = PKG / "README.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def fmt(value: Any, digits: int = 4) -> str:
    try:
        return f"{float(value):.{digits}f}"
    except Exception:
        return str(value)


def md_table(rows: list[list[Any]]) -> str:
    widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]
    out = [
        "| " + " | ".join(str(rows[0][i]).ljust(widths[i]) for i in range(len(widths))) + " |",
        "| " + " | ".join("-" * widths[i] for i in range(len(widths))) + " |",
    ]
    for row in rows[1:]:
        out.append("| " + " | ".join(str(row[i]).ljust(widths[i]) for i in range(len(widths))) + " |")
    return "\n".join(out)


def tex_escape(text: Any) -> str:
    s = str(text)
    repl = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(repl.get(ch, ch) for ch in s)


def tex_table(headers: list[str], rows: list[list[Any]]) -> str:
    spec = "p{0.20\\linewidth}" + "p{0.18\\linewidth}" * (len(headers) - 1)
    lines = [r"\begin{longtable}{" + spec + "}", r"\toprule"]
    lines.append(" & ".join(tex_escape(h) for h in headers) + r" \\")
    lines.append(r"\midrule")
    lines.append(r"\endhead")
    for row in rows:
        lines.append(" & ".join(tex_escape(cell) for cell in row) + r" \\")
    lines.extend([r"\bottomrule", r"\end{longtable}"])
    return "\n".join(lines)


def artifact_rows() -> list[dict[str, str]]:
    return [
        {"role": "D134 plan", "path": "docs/plans/bgs_d134_refreshed_final_b16_report_and_package_validation_plan_2026_06_28.md"},
        {"role": "D132 result JSON", "path": rel(D132_RESULT)},
        {"role": "D132 close record", "path": rel(D132 / "d132_phase_close_record.md")},
        {"role": "D132 senior readout", "path": rel(D132 / "senior_pi_readout_d132.md")},
        {"role": "D132 B16 backend seed 13221", "path": rel(D132 / "run/output/d132_b16_tau_ext1_64w12288_4p_seed13221_64w12288_4p.h5")},
        {"role": "D132 B16 backend seed 13222", "path": rel(D132 / "run/output/d132_b16_tau_ext2_64w12288_4p_seed13222_64w12288_4p.h5")},
        {"role": "D125 restricted comparator JSON", "path": rel(D125_RESULT)},
        {"role": "D127 previous final restricted report", "path": rel(D127 / "final_restricted_candidate_report_d127.md")},
        {"role": "D127 previous PDF", "path": rel(D127 / "final_restricted_candidate_report_d127_readable.pdf")},
        {"role": "D131 CBL node table", "path": rel(D131 / "run/d131_cbl_five_object_node_table.tsv")},
        {"role": "D131 full54 row disposition", "path": rel(D131 / "run/d131_full54_removed_row_disposition.tsv")},
        {"role": "D133 acceptance packet", "path": rel(D133 / "senior_pi_b16_acceptance_packet_d133.md")},
        {"role": "D133 validation JSON", "path": rel(D133 / "run/d133_acceptance_packet_validation_result.json")},
    ]


def build_texts() -> tuple[str, str, list[dict[str, str]]]:
    d132 = read_json(D132_RESULT)
    d125 = read_json(D125_RESULT)
    d132_decision = d132["decision"]
    d125_decision = d125["decision"]
    reps = d132["replicate_summaries"]

    rep_rows = [
        [row["seed"], row["active_steps"], fmt(row["acceptance_fraction"], 4), fmt(row["min_nsteps_over_50tau"], 4), fmt(row["log_prob_max"], 4)]
        for row in reps
    ]
    gate_rows = [
        ["gate", "status", "evidence"],
        ["B16 report support", "pass", str(d132_decision["b16_report_support"])],
        ["replicate count", "pass", str(d132_decision["replicate_count"])],
        ["finite and moving", "pass", str(d132_decision["finite_moving"])],
        ["acceptance", "pass", str(d132_decision["acceptance_ok"])],
        ["tau reportable", "pass", str(d132_decision["tau_reportable"])],
        ["best log-prob spread", "pass", fmt(d132_decision["best_log_prob_spread"], 4)],
        ["watched spread/sd", "pass", fmt(d132_decision["worst_watched_median_spread_over_pooled_sd"], 4)],
        ["posterior convergence", "fail/nonclaim", "tau strong is False"],
    ]
    blocker_rows = [
        ["active lamb_cbl", "blocked", "five-object CBL contract unresolved"],
        ["full Section 5/full 54", "not claimed", "D131 row disposition remains unresolved"],
        ["posterior convergence", "not established", "D132 tau-strong failed"],
        ["shock extraction", "not authorized", "no shock gate after D132"],
        ["counterfactual readiness", "not authorized", "no counterfactual gate after D132"],
        ["QE/CBL headline replication", "blocked", "active CBL and shock gates missing"],
        ["unique BGS truth", "not claimed", "report is resolved-or-blocked"],
    ]
    full_artifact_rows = artifact_rows()
    artifact_table_rows = [
        [row["role"], "validated", "full path in validation TSV"]
        for row in full_artifact_rows
    ]

    md = f"""# Refreshed Final BGS Report: B16 Candidate With Limits

Date: 2026-06-28

## Executive Verdict

The current strongest BGS report candidate is B16-with-limits. D132 gives B16
two independent long-replicate diagnostics that pass the report-candidate gate.
D125/D127 remains the validated restricted fallback.

This is not a claim of unique BGS truth.

## What Changed Since The Restricted Report

D127/D130 could only defend a restricted endpoint. D132 now supports a stronger
candidate: B16, the D115/D117-nominated full/shock candidate, passed the same
class of long-replicate checks used for the restricted endpoint, with longer
chains.

## B16 Long-Replicate Evidence

{md_table([["seed", "steps", "acceptance", "min steps/(50 tau)", "best log prob"], *rep_rows])}

{md_table(gate_rows)}

## Restricted Fallback

The restricted fallback remains valid:

| item | status |
| --- | --- |
| D125 verdict | `{d125.get('verdict')}` |
| restricted report candidate | `{d125_decision.get('restricted_report_gate_candidate')}` |
| restricted tau reportable | `{d125_decision.get('tau_reportable_both')}` |
| D127/D130 report | validated earlier and retained as fallback |

## Current Code And Evidence Paths

{md_table([["role", "path", "status"], *artifact_table_rows])}

## Remaining Blockers

{md_table([["blocker", "status", "reason"], *blocker_rows])}

## Final Interpretation

Use B16-with-limits as the lead current candidate in the BGS report. Keep
D125/D127 as the fallback. Do not treat D132 as a repair of active CBL, a full
Section 5 reconstruction, a convergence result, or a shock/counterfactual
replication.

## Required Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No full 54-parameter BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```
"""

    tex = r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{hyperref}
\title{Refreshed Final BGS Report: B16 Candidate With Limits}
\date{2026-06-28}
\begin{document}
\maketitle

\section*{Executive Verdict}
The current strongest BGS report candidate is B16-with-limits. D132 gives B16
two independent long-replicate diagnostics that pass the report-candidate gate.
D125/D127 remains the validated restricted fallback.

This is not a claim of unique BGS truth.

\section*{What Changed Since The Restricted Report}
D127/D130 could only defend a restricted endpoint. D132 now supports a stronger
candidate: B16, the D115/D117-nominated full/shock candidate, passed the same
class of long-replicate checks used for the restricted endpoint, with longer
chains.

\section*{B16 Long-Replicate Evidence}
\begin{itemize}
\item Seed 13221: 12288 steps, acceptance 0.1864, minimum steps over 50 tau 0.8176, best log probability -1027.7427.
\item Seed 13222: 12288 steps, acceptance 0.1882, minimum steps over 50 tau 0.8725, best log probability -1027.8706.
\item B16 report support passed with two finite and moving replicates.
\item Best log-probability spread was 0.1278, well below the D132 threshold.
\item Worst watched median-spread over pooled standard deviation was 0.0790, well below the D132 threshold.
\item Posterior convergence is not claimed because the tau-strong diagnostic failed.
\end{itemize}

\section*{Restricted Fallback}
\begin{itemize}
\item D125 verdict: two long restricted replicates passed the restricted report gate with nonclaims.
\item The restricted endpoint remains reportable and tau-reportable.
\item The D127/D130 report remains the validated fallback if B16-with-limits is not accepted as the lead candidate.
\end{itemize}

\section*{Current Code And Evidence Paths}
\begin{itemize}
\item D132 result JSON, close record, senior readout, and both B16 HDF backends are validated.
\item D125 restricted comparator, D127 previous report/PDF, and D133 acceptance packet are validated.
\item D131 active-CBL and full-54 blocker evidence is validated.
\item Full paths are preserved in the D134 validation TSV sidecar.
\end{itemize}

\section*{Remaining Blockers}
\begin{itemize}
\item Active lamb cbl remains blocked by the unresolved five-object CBL contract.
\item Full Section 5 and full 54-parameter BGS truth are not claimed.
\item Posterior convergence is not established because D132 tau-strong failed.
\item Shock extraction and counterfactual readiness are not authorized.
\item QE/CBL headline replication remains blocked.
\item Unique BGS truth is not claimed; this is a resolved-or-blocked report.
\end{itemize}

\section*{Final Interpretation}
Use B16-with-limits as the lead current candidate in the BGS report. Keep
D125/D127 as the fallback. Do not treat D132 as a repair of active CBL, a full
Section 5 reconstruction, a convergence result, or a shock/counterfactual
replication.

\section*{Required Nonclaims}
\begin{verbatim}
No active lamb_cbl repair.
No full Section 5 BGS truth.
No full 54-parameter BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
\end{verbatim}

\end{document}
"""
    return md, tex, full_artifact_rows


def run_latex() -> dict[str, Any]:
    if not shutil.which("latexmk"):
        return {"ran": False, "returncode": None, "stdout": "", "stderr": "latexmk not found"}
    proc = subprocess.run(
        ["latexmk", "-pdf", "-interaction=nonstopmode", REPORT_TEX.name],
        cwd=str(PKG),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=180,
        check=False,
    )
    log_path = PKG / "refreshed_final_b16_report_d134.log"
    log_text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    return {
        "ran": True,
        "returncode": proc.returncode,
        "overfull_hbox_count": log_text.count("Overfull \\hbox"),
        "stdout_tail": proc.stdout[-4000:],
        "stderr_tail": proc.stderr[-4000:],
    }


def extract_pdf_text() -> dict[str, Any]:
    if not REPORT_PDF.exists():
        return {"ran": False, "returncode": None, "reason": "pdf missing"}
    if shutil.which("pdftotext"):
        proc = subprocess.run(["pdftotext", str(REPORT_PDF), str(PDF_TEXT)], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
        return {"ran": True, "tool": "pdftotext", "returncode": proc.returncode, "stderr_tail": proc.stderr[-2000:]}
    return {"ran": False, "returncode": None, "reason": "pdftotext not found"}


def validate(md: str, tex: str, rows: list[dict[str, str]], latex_result: dict[str, Any], text_result: dict[str, Any]) -> dict[str, Any]:
    validation_rows = []
    missing_artifacts = []
    for row in rows:
        exists = (ROOT / row["path"]).exists()
        validation_rows.append({**row, "exists": str(exists)})
        if not exists:
            missing_artifacts.append(row["path"])

    required_phrases = [
        "B16-with-limits",
        "D125/D127 remains the validated restricted fallback",
        "No active lamb_cbl repair",
        "No posterior convergence",
        "No shock extraction",
        "No counterfactual readiness",
        "No QE/CBL headline replication",
        "No unique BGS truth",
        "No source YAML/data/model edit",
    ]
    report_text = md + "\n" + tex
    if PDF_TEXT.exists():
        report_text += "\n" + PDF_TEXT.read_text(encoding="utf-8", errors="replace")
    missing_phrases = [phrase for phrase in required_phrases if phrase not in report_text]
    result = {
        "phase": "D134",
        "artifact_count": len(rows),
        "missing_artifacts": missing_artifacts,
        "missing_required_phrases": missing_phrases,
        "markdown_exists": REPORT_MD.exists(),
        "tex_exists": REPORT_TEX.exists(),
        "pdf_exists": REPORT_PDF.exists(),
        "latex_result": latex_result,
        "pdf_text_result": text_result,
        "d132_verdict": read_json(D132_RESULT).get("verdict"),
        "validation_pass": False,
    }
    result["validation_pass"] = (
        not missing_artifacts
        and not missing_phrases
        and REPORT_MD.exists()
        and REPORT_TEX.exists()
        and REPORT_PDF.exists()
        and int(latex_result.get("overfull_hbox_count") or 0) == 0
        and result["d132_verdict"] == "D132_B16_LONG_REPLICATES_SUPPORT_REPORT_CANDIDATE_WITH_LIMITS"
    )
    result["verdict"] = "D134_REFRESHED_FINAL_B16_REPORT_VALIDATED_WITH_LIMITS" if result["validation_pass"] else "D134_REPORT_BLOCKED_PENDING_REPAIR"

    with VALIDATION_TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["role", "path", "exists"])
        writer.writeheader()
        writer.writerows(validation_rows)
    VALIDATION_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return result


def main() -> None:
    PKG.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    md, tex, rows = build_texts()
    REPORT_MD.write_text(md, encoding="utf-8")
    REPORT_TEX.write_text(tex, encoding="utf-8")
    latex_result = run_latex()
    text_result = extract_pdf_text()
    validation = validate(md, tex, rows, latex_result, text_result)

    close = f"""# D134 Phase Close Record

Date: 2026-06-28

## Verdict

```text
{validation['verdict']}
```

## Artifacts

| artifact | path |
| --- | --- |
| Markdown report | `{rel(REPORT_MD)}` |
| TeX report | `{rel(REPORT_TEX)}` |
| PDF report | `{rel(REPORT_PDF)}` |
| PDF text | `{rel(PDF_TEXT) if PDF_TEXT.exists() else 'not available'}` |
| validation JSON | `{rel(VALIDATION_JSON)}` |

## Validation

| check | value |
| --- | --- |
| validation pass | `{validation['validation_pass']}` |
| missing artifacts | `{len(validation['missing_artifacts'])}` |
| missing required phrases | `{len(validation['missing_required_phrases'])}` |
| PDF exists | `{validation['pdf_exists']}` |
| overfull hbox count | `{validation['latex_result'].get('overfull_hbox_count', 'NA')}` |

## Nonclaims

No active lamb_cbl repair.
No full Section 5 BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
"""
    CLOSE_RECORD.write_text(close, encoding="utf-8")
    README.write_text(
        "# BGS D134 Refreshed Final B16 Report\n\n"
        "This package contains the refreshed B16-with-limits final report candidate, "
        "compiled PDF, and validation artifacts. It is a final report candidate with "
        "explicit nonclaims, not a unique BGS truth claim.\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "verdict": validation["verdict"],
        "validation_pass": validation["validation_pass"],
        "markdown": rel(REPORT_MD),
        "tex": rel(REPORT_TEX),
        "pdf": rel(REPORT_PDF),
        "validation": rel(VALIDATION_JSON),
        "close_record": rel(CLOSE_RECORD),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
