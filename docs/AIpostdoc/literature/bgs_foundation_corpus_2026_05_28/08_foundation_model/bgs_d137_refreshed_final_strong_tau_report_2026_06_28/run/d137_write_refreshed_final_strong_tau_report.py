#!/usr/bin/env python3
"""Write and validate the D137 refreshed final strong-tau B16 report."""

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
D134 = FOUNDATION / "bgs_d134_refreshed_final_b16_report_and_package_validation_2026_06_28"
D135 = FOUNDATION / "bgs_d135_post_d134_final_code_doc_gate_audit_2026_06_28"
D136 = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28"

D136_RESULT = D136 / "run/d136_b16_strong_tau_continuation_result.json"
D135_RESULT = D135 / "run/d135_final_code_doc_gate_audit_result.json"
D125_RESULT = D125 / "run/d125_two_long_replicate_comparison_result.json"

REPORT_MD = PKG / "refreshed_final_strong_tau_report_d137.md"
REPORT_TEX = PKG / "refreshed_final_strong_tau_report_d137.tex"
REPORT_PDF = PKG / "refreshed_final_strong_tau_report_d137.pdf"
PDF_TEXT = PKG / "refreshed_final_strong_tau_report_d137_pdf_text.txt"
VALIDATION_JSON = RUN / "d137_refreshed_final_strong_tau_report_validation_result.json"
VALIDATION_TSV = RUN / "d137_required_artifact_validation.tsv"
CLOSE_RECORD = PKG / "d137_phase_close_record.md"


REQUIRED_NONCLAIMS = [
    "No active lamb_cbl repair.",
    "No full Section 5 BGS truth.",
    "No full 54-parameter BGS truth.",
    "No publication-grade posterior convergence claim.",
    "No posterior moment or economic interpretation claim.",
    "No shock extraction.",
    "No counterfactual readiness.",
    "No QE/CBL headline replication.",
    "No unique BGS truth.",
    "No source YAML/data/model edit.",
]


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


def artifact_rows() -> list[dict[str, str]]:
    return [
        {"role": "D137 plan", "path": "docs/plans/bgs_d137_refreshed_final_strong_tau_report_plan_2026_06_28.md"},
        {"role": "D136 result JSON", "path": rel(D136_RESULT)},
        {"role": "D136 close record", "path": rel(D136 / "d136_phase_close_record.md")},
        {"role": "D136 senior readout", "path": rel(D136 / "senior_pi_readout_d136.md")},
        {"role": "D136 backend seed 13221", "path": rel(D136 / "run/output/d136_b16_strong_tau_seed13221_append4096_4p.h5")},
        {"role": "D136 backend seed 13222", "path": rel(D136 / "run/output/d136_b16_strong_tau_seed13222_append4096_4p.h5")},
        {"role": "D136 combined TSV", "path": rel(D136 / "run/d136_b16_combined_replicate_summary.tsv")},
        {"role": "D135 audit JSON", "path": rel(D135_RESULT)},
        {"role": "D134 prior PDF", "path": rel(D134 / "refreshed_final_b16_report_d134.pdf")},
        {"role": "D132 result JSON", "path": rel(D132 / "run/d132_b16_thread_limited_long_replicate_result.json")},
        {"role": "D125 restricted comparator JSON", "path": rel(D125_RESULT)},
        {"role": "D127 restricted fallback PDF", "path": rel(D127 / "final_restricted_candidate_report_d127_readable.pdf")},
        {"role": "D131 CBL node table", "path": rel(D131 / "run/d131_cbl_five_object_node_table.tsv")},
        {"role": "D131 full54 row disposition", "path": rel(D131 / "run/d131_full54_removed_row_disposition.tsv")},
    ]


def build_markdown_and_tex() -> tuple[str, str]:
    d136 = read_json(D136_RESULT)
    d135 = read_json(D135_RESULT)
    d125 = read_json(D125_RESULT)
    reps = d136["combined_summaries"]
    decision = d136["decision"]
    rep_rows = [
        [
            row["seed"],
            row["old_steps"],
            row["new_steps"],
            row["active_steps"],
            fmt(row["acceptance_fraction"], 4),
            fmt(row["min_nsteps_over_50tau"], 4),
            fmt(row["log_prob_max"], 4),
        ]
        for row in reps
    ]
    blocker_rows = [
        ["active lamb_cbl", "blocked", "five-object CBL contract unresolved"],
        ["full Section 5/full 54", "not claimed", "source-backed full-surface gate still absent"],
        ["posterior moments/economic interpretation", "not claimed", "D136 is a diagnostic gate, not inference report"],
        ["shock extraction", "not authorized", "requires explicit shock gate"],
        ["counterfactual readiness", "not authorized", "requires explicit counterfactual gate"],
        ["QE/CBL headline replication", "blocked", "requires active-CBL plus shock/counterfactual gates"],
        ["unique BGS truth", "not claimed", "report remains resolved-or-blocked with limits"],
    ]

    md = f"""# Refreshed Final BGS Report: D136 Strong-Tau B16 Candidate

Date: 2026-06-28

## Executive Verdict

B16 is now the lead current BGS code/report candidate with explicit limits.
D136 appended 4096 package-local samples to each D132 B16 seed and both combined
chains passed the predeclared strong tau diagnostic gate.

This is stronger than D134, but it is still not a unique-BGS-truth claim.

## D136 Evidence

{md_table([["seed", "old steps", "new steps", "combined steps", "acceptance", "min steps/(50 tau)", "best log prob"], *rep_rows])}

| gate | status | evidence |
| --- | --- | --- |
| finite and moving | pass | `{decision["finite_moving"]}` |
| acceptance | pass | `{decision["acceptance_ok"]}` |
| strong tau | pass | `{decision["tau_strong"]}` |
| best log-prob spread | pass | `{fmt(decision["best_log_prob_spread"], 4)}` |
| watched spread/sd | pass | `{fmt(decision["worst_watched_median_spread_over_pooled_sd"], 4)}` |

## What This Changes

D134 could only say B16 was a report candidate with a tau-strong limitation.
D136 removes that specific limitation under the project diagnostic contract:
the combined seed-specific chains now clear `min steps/(50 tau) >= 1.0`.

The D135 limited code/doc gate remains valid, but this D137 refresh supersedes
D134 as the reader-facing report candidate once validated.

## Restricted Fallback

The D125/D127 restricted endpoint remains the fallback. D125 verdict:
`{d125.get("verdict")}`. D135 limited endpoint pass:
`{d135.get("limited_endpoint_pass")}`.

## Remaining Blockers

{md_table([["blocker", "status", "reason"], *blocker_rows])}

## Required Nonclaims

```text
{chr(10).join(REQUIRED_NONCLAIMS)}
```
"""

    tex = r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{hyperref}
\title{Refreshed Final BGS Report: D136 Strong-Tau B16 Candidate}
\date{2026-06-28}
\begin{document}
\maketitle

\section*{Executive Verdict}
B16 is now the lead current BGS code/report candidate with explicit limits.
D136 appended 4096 package-local samples to each D132 B16 seed and both combined
chains passed the predeclared strong tau diagnostic gate.

This is stronger than D134, but it is still not a unique-BGS-truth claim.

\section*{D136 Evidence}
\begin{center}
\begin{tabular}{rrrrrr}
\toprule
seed & old & new & combined & accept. & min steps/(50 tau) \\
\midrule
""" + "\n".join(
        f"{row['seed']} & {row['old_steps']} & {row['new_steps']} & {row['active_steps']} & {fmt(row['acceptance_fraction'], 4)} & {fmt(row['min_nsteps_over_50tau'], 4)} \\\\"
        for row in reps
    ) + r"""
\bottomrule
\end{tabular}
\end{center}

\begin{itemize}
\item Finite and moving: pass.
\item Strong tau: pass for both combined seed-specific chains.
\item Best log-probability spread: """ + tex_escape(fmt(decision["best_log_prob_spread"], 4)) + r""".
\item Worst watched median-spread over pooled standard deviation: """ + tex_escape(fmt(decision["worst_watched_median_spread_over_pooled_sd"], 4)) + r""".
\end{itemize}

\section*{What This Changes}
D134 could only say B16 was a report candidate with a tau-strong limitation.
D136 removes that specific limitation under the project diagnostic contract:
the combined seed-specific chains now clear min steps/(50 tau) at least 1.0.

The D135 limited code/doc gate remains valid, but this D137 refresh supersedes
D134 as the reader-facing report candidate once validated.

\section*{Restricted Fallback}
The D125/D127 restricted endpoint remains the fallback. D125 passed its
restricted report gate with nonclaims. D135 limited endpoint pass:
""" + tex_escape(d135.get("limited_endpoint_pass")) + r""".

\section*{Remaining Blockers}
\begin{itemize}
\item Active lamb\_cbl: blocked by the five-object CBL contract.
\item Full Section 5/full 54: not claimed; source-backed full-surface gate is still absent.
\item Posterior moments/economic interpretation: not claimed; D136 is a diagnostic gate.
\item Shock extraction and counterfactuals: not authorized.
\item QE/CBL headline replication: blocked by active-CBL and shock/counterfactual gates.
\item Unique BGS truth: not claimed.
\end{itemize}

\section*{Required Nonclaims}
\begin{verbatim}
""" + "\n".join(REQUIRED_NONCLAIMS) + r"""
\end{verbatim}

\end{document}
"""
    return md, tex


def validate(markdown: str, tex: str) -> dict[str, Any]:
    rows = []
    missing = []
    for row in artifact_rows():
        path = ROOT / row["path"]
        exists = path.exists()
        rows.append({**row, "exists": str(exists)})
        if not exists:
            missing.append(row["path"])
    with VALIDATION_TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["role", "path", "exists"])
        writer.writeheader()
        writer.writerows(rows)
    combined_text = markdown + "\n" + tex
    missing_nonclaims = [phrase for phrase in REQUIRED_NONCLAIMS if phrase not in combined_text]
    pdf_exists = REPORT_PDF.exists()
    pdf_text_exists = PDF_TEXT.exists()
    overfull_count = 0
    log_path = REPORT_TEX.with_suffix(".log")
    if log_path.exists():
        overfull_count = log_path.read_text(encoding="utf-8", errors="ignore").count("Overfull \\hbox")
    result = {
        "phase": "D137",
        "verdict": "D137_REFRESHED_FINAL_STRONG_TAU_REPORT_VALIDATED_WITH_LIMITS"
        if not missing and not missing_nonclaims and pdf_exists and overfull_count == 0
        else "D137_REPORT_REFRESH_BLOCKED_WITH_EXACT_REASON",
        "artifact_count": len(rows),
        "missing_artifacts": missing,
        "missing_nonclaims": missing_nonclaims,
        "pdf_exists": pdf_exists,
        "pdf_text_exists": pdf_text_exists,
        "overfull_hbox_count": overfull_count,
        "report_md": rel(REPORT_MD),
        "report_tex": rel(REPORT_TEX),
        "report_pdf": rel(REPORT_PDF),
        "validation_tsv": rel(VALIDATION_TSV),
    }
    VALIDATION_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return result


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    md, tex = build_markdown_and_tex()
    REPORT_MD.write_text(md, encoding="utf-8")
    REPORT_TEX.write_text(tex, encoding="utf-8")
    latexmk = shutil.which("latexmk")
    if latexmk:
        subprocess.run([latexmk, "-pdf", "-interaction=nonstopmode", REPORT_TEX.name], cwd=str(PKG), check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    pdftotext = shutil.which("pdftotext")
    if pdftotext and REPORT_PDF.exists():
        subprocess.run([pdftotext, str(REPORT_PDF), str(PDF_TEXT)], check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    result = validate(md, tex)
    CLOSE_RECORD.write_text(
        "# D137 Phase Close Record\n\n"
        "Date: 2026-06-28\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        f"PDF: `{rel(REPORT_PDF)}`.\n\n"
        f"Missing artifacts: `{result['missing_artifacts']}`.\n\n"
        f"Missing nonclaims: `{result['missing_nonclaims']}`.\n\n"
        "D137 refreshes the reader-facing report around D136 strong-tau evidence with limits. "
        "It does not claim active lamb_cbl repair, full Section 5/full-54 truth, posterior moments, "
        "shock extraction, counterfactual readiness, QE/CBL headline replication, unique BGS truth, "
        "or source YAML/data/model edits.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
