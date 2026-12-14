#!/usr/bin/env python3
"""Assemble the enhanced blocked thesis dossier after Phase 10a Rounds 5-8.

This is not a thesis-grade final monograph. It integrates the new evidence that the critic accepted
with limitations: rendered page witnesses, corrected observable contract, and local coefficient
derivations, plus the Round 8 timing/normalization audit and integrated branch-conditioned atlas.
Global BGS correction, Dynare readiness, TFP readiness, and production data/likelihood claims remain
blocked.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path


ROOT = Path("docs/FullRealLifeCaseStudy")
LATEX_DIR = ROOT / "10_final_latex"
MONO = ROOT / "09_review_loops" / "phase10_blocked_dossier_assembly"
ROUND2 = ROOT / "09_review_loops" / "phase10a_postdoc_round_02"
ROUND5 = ROOT / "09_review_loops" / "phase10a_postdoc_round_05"
ROUND6 = ROOT / "09_review_loops" / "phase10a_postdoc_round_06"
ROUND7 = ROOT / "09_review_loops" / "phase10a_postdoc_round_07"
ROUND8 = ROOT / "09_review_loops" / "phase10a_postdoc_round_08"
HK = timezone(timedelta(hours=5))
NOW = datetime.now(HK).replace(microsecond=0).isoformat()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def load_json(path: Path):
    return json.loads(read(path))


def esc(s: str) -> str:
    return (
        s.replace("\\", r"\textbackslash{}")
        .replace("&", r"\&")
        .replace("%", r"\%")
        .replace("$", r"\$")
        .replace("#", r"\#")
        .replace("_", r"\_")
        .replace("{", r"\{")
        .replace("}", r"\}")
        .replace("~", r"\textasciitilde{}")
        .replace("^", r"\textasciicircum{}")
    )


def verbatim(text: str) -> str:
    return "\\begin{verbatim}\n" + text.strip() + "\n\\end{verbatim}\n"


def md_subset(md: str, max_lines: int | None = None) -> str:
    lines = md.splitlines()
    if max_lines is not None:
        lines = lines[:max_lines]
    out: list[str] = []
    in_code = False
    verb: list[str] = []

    def flush_verb() -> None:
        nonlocal verb
        if verb:
            out.append(verbatim("\n".join(verb)))
            verb = []

    for raw in lines:
        line = raw.rstrip()
        if line.startswith("```"):
            if in_code:
                out.append(verbatim("\n".join(verb)))
                verb = []
                in_code = False
            else:
                flush_verb()
                in_code = True
            continue
        if in_code:
            verb.append(line)
            continue
        if line.startswith("# "):
            flush_verb()
            out.append("\\section{" + esc(line[2:].strip()) + "}")
        elif line.startswith("## "):
            flush_verb()
            out.append("\\subsection{" + esc(line[3:].strip()) + "}")
        elif line.startswith("### "):
            flush_verb()
            out.append("\\subsubsection{" + esc(line[4:].strip()) + "}")
        elif line.startswith("|") or line.startswith("- "):
            verb.append(line)
        elif not line:
            flush_verb()
            out.append("")
        else:
            flush_verb()
            out.append(esc(line))
    flush_verb()
    return "\n".join(out)


def chapter_status_table() -> str:
    records = load_json(ROUND2 / "per_dossier_blocked_status_ledgers.json")
    rows = []
    for r in records:
        rows.append(
            "{} & {} & {} & {} \\\\".format(
                esc(r["dossier_id"]),
                esc(r["status"]),
                esc(r["allowed_integration_mode"]),
                esc(r["next_action"]),
            )
        )
    return "\n".join(rows)


def witness_figures() -> str:
    manifest = load_json(ROUND6 / "rendered_witness_manifest.json")
    parts = []
    for item in manifest:
        path = Path(os.path.relpath(item["path"], LATEX_DIR))
        caption = (
            f"{item['id']} on PDF page {item['pdf_page']}: "
            + ", ".join(item["objects"])
            + f". SHA256 prefix {item['sha256'][:12]}."
        )
        parts.append(
            "\\begin{figure}[p]\n"
            "\\centering\n"
            f"\\includegraphics[width=0.95\\textwidth]{{{path.as_posix()}}}\n"
            f"\\caption{{{esc(caption)}}}\n"
            "\\end{figure}\n"
        )
    return "\n".join(parts)


def blocked_items() -> str:
    records = load_json(ROUND2 / "per_dossier_blocked_status_ledgers.json")
    return "\n".join(
        "\\item \\textbf{" + esc(r["dossier_id"]) + "}: " + esc(r["status"]) + ". "
        + esc(r["admitted_local_subclaims"])
        + " Remaining: "
        + esc("; ".join(r["unmet_requirements"]))
        for r in records
    )


def write_artifacts() -> None:
    claim_update = {
        "date": NOW,
        "status": "enhanced_blocked_thesis_dossier_round8_refreshed",
        "critic_status": "Round 8 accepted with limitations",
        "promoted_local_claims": [
            "C.71 locally coefficient-derived under stated linearization/normalization assumptions",
            "C.76 locally coefficient-derived after balance-sheet substitution and growth normalization",
            "C.52 locally supports h/gamma habit convention",
            "C.55-C.56 have local coefficient-level portfolio-cost support",
            "C.57 is a real inconsistency/fork under shared variable definitions",
            "final CSV contract corrected to semicolon-delimited 187x17 panel with no literal missing cells",
            "rendered page/equation witnesses exist with hashes",
            "Round 8 branch-conditioned equation atlas exists as a diagnostic model object",
            "Round 8 cross-links C.71/C.76 local derivations to source-heuristic branch timing evidence",
            "Round 8 strengthens C.57 as an h/gamma implementation-world survivor while preserving review debt",
        ],
        "forbidden_promotions": [
            "corrected BGS model",
            "globally admitted banking block",
            "globally admitted household block",
            "implementation-ready Dynare model",
            "runtime OBC validation",
            "raw-source data parity",
            "TFP likelihood readiness",
        ],
    }
    write(MONO / "enhanced_blocked_dossier_claim_update.json", json.dumps(claim_update, indent=2))
    write(
        MONO / "phase10b_enhanced_blocked_dossier_report.md",
        f"""# Phase 10b Enhanced Blocked Dossier Report

Date: {NOW}
Status: regenerated stronger blocked dossier after Phase 10a Rounds 5-8.

## Why Regeneration Is Justified

Claude accepted Round 8 with limitations and recommended regenerating Phase 10 as a refreshed
blocked dossier. The new report integrates local algebra, rendered witnesses, source-heuristic
timing evidence, the C.57 witness audit, and the branch-conditioned atlas while preserving global
blocked status.

## Integrated New Evidence

- Round 5 corrected observable contract and proof-obligation packets.
- Round 6 rendered page/equation witnesses with SHA256 hashes.
- Round 7 local coefficient derivations for C.71/C.76 and household growth-normalization
  propositions.
- Round 8 timing/normalization audit for C.71/C.76 against diagnostic `.mod` branches.
- Round 8 C.57 source-definition witness audit.
- Round 8 integrated branch-conditioned equation atlas.
- Claude Round 8 acceptance-with-limitations.

## Still Blocked

The report remains blocked for thesis-grade status and implementation readiness. The next research
loop should seek authoritative source-definition evidence for C.57, machine-checked timing
incidence for candidate branches, and stronger raw-source data/measurement parity.
""",
    )


def write_tex() -> None:
    tex = rf"""\documentclass[11pt]{{report}}
\usepackage[margin=0.85in]{{geometry}}
\usepackage[T1]{{fontenc}}
\usepackage[utf8]{{inputenc}}
\usepackage{{lmodern}}
\usepackage{{amsmath,amssymb,amsthm}}
\usepackage{{booktabs,longtable,array}}
\usepackage{{graphicx}}
\usepackage{{hyperref}}
\usepackage{{listings}}
\hypersetup{{colorlinks=true,linkcolor=blue,urlcolor=blue,citecolor=blue}}
\lstset{{basicstyle=\ttfamily\small,breaklines=true,frame=single,columns=fullflexible,keepspaces=true}}
\graphicspath{{{{..}}}}
\emergencystretch=3em
\sloppy

\newtheorem{{proposition}}{{Proposition}}[chapter]
\newtheorem{{conjecture}}{{Conjecture}}[chapter]
\newcommand{{\status}}[1]{{\textbf{{[#1]}}}}
\newcommand{{\proved}}{{\status{{proved}}}}
\newcommand{{\diagnostic}}{{\status{{diagnostic}}}}
\newcommand{{\blocked}}{{\status{{blocked}}}}
\newcommand{{\reviewdebt}}{{\status{{review debt}}}}

\title{{Enhanced Blocked Thesis Dossier For The BGS Quantitative Easing Model\\
\large Phase 10b Assembly After Post-Doc Research Rounds 5--8}}
\author{{DynareMCP / ResearchAssistant / MathDevMCP case-study fixture}}
\date{{{esc(NOW)}}}

\begin{{document}}
\maketitle
\tableofcontents

\chapter*{{Status Notice}}
\addcontentsline{{toc}}{{chapter}}{{Status Notice}}

This is an \textbf{{enhanced blocked thesis dossier}}, not a thesis-grade final monograph and not a
corrected implementation. It integrates evidence produced after the earlier Phase 10 report:
corrected data-contract evidence, rendered page witnesses, local coefficient derivations, and a
Round 8 branch-conditioned atlas accepted with limitations by Claude Code. The report promotes only
local propositions and diagnostic evidence objects. It does not promote the BGS model, any
diagnostic \texttt{{.mod}} file, or any TFP likelihood path to implementation-ready status.

\chapter{{Executive Research-Salvage Summary}}

The BGS paper and public code are useful as a realistic test bed precisely because they are not a
clean textbook replication exercise. The goal of this case study is to learn how MCP tools and
coding agents should help a macro-finance researcher salvage useful ideas from inconsistent paper,
code, and data witnesses.

\section{{Promoted Local Claims After Round 8}}

\begin{{itemize}}
\item \proved{{}} C.71 is locally coefficient-derived from the binding incentive-constraint FOC
under stated linearization and normalization assumptions.
\item \proved{{}} C.76 is locally coefficient-derived after old-banker net-worth linearization,
balance-sheet substitution, and growth normalization.
\item \proved{{}} C.52 locally supports the \(h/\gamma\) habit convention also used in the YAML
representative-saver Euler equation.
\item \proved{{}} C.55--C.56 have local coefficient-level support from quadratic portfolio
adjustment costs.
\item \proved{{}} C.57 is a real inconsistency/fork under shared variable definitions: the
\(h\gamma\) and \(h/\gamma\) coefficients are not algebraically equivalent unless \(\gamma=1\).
\item \diagnostic{{}} The final CSV witness is semicolon-delimited with 187 observations, 17
columns, and no literal empty/NaN cells. This is not raw-source data parity.
\item \diagnostic{{}} Rendered PDF page/equation witnesses now exist with hashes for pages 49, 50,
54, 55, 56, and 57.
\item \diagnostic{{}} A branch-conditioned equation atlas now exists for the
\texttt{{bgs-branch-iter07-b}} diagnostic branch. This branch is coverage-maximizing for the local
fixture, not a preferred economic specification.
\item \diagnostic{{}} The C.71/C.76 timing audit links local derivations to branch equations, but
all timing tags remain source-heuristic unless Dynare JSON incidence evidence exists.
\item \reviewdebt{{}} C.57 still lacks an authoritative source-definition witness. The surviving
worlds are typo candidate, alternate normalization, weak OCR/visual ambiguity, and the rejected
degenerate \(\gamma=1\) equivalence.
\end{{itemize}}

\section{{Still Forbidden}}

\begin{{itemize}}
\item No corrected BGS model is claimed.
\item No globally admitted household, real-side, banking, policy, data, Dynare, or TFP block is
claimed.
\item No diagnostic \texttt{{.mod}} file is implementation-ready.
\item No runtime OBC behavior has been validated.
\item No raw-source data transform parity, measurement covariance, likelihood target, or posterior
parity has been established.
\item C.57 may be called a strong typo candidate only under shared variable definitions, not a
final typo without source-level confirmation.
\item The integrated atlas may not be described as covering the model without saying
branch-conditioned, partial-admission, source-heuristic, and non-runtime.
\end{{itemize}}

\chapter{{Dossier Acceptance Matrix}}

\begin{{longtable}}{{p{{0.20\linewidth}}p{{0.19\linewidth}}p{{0.18\linewidth}}p{{0.32\linewidth}}}}
\toprule
Dossier & Status & Integration & Next action \\
\midrule
{chapter_status_table()}
\bottomrule
\end{{longtable}}

\chapter{{What Remains Blocked}}

\begin{{itemize}}
{blocked_items()}
\end{{itemize}}

\chapter{{Rendered Source Witnesses}}

Round 6 created rendered page and equation-region witnesses because raw text extraction garbled
hats, subscripts, and line breaks. These figures are evidence objects, not equation corrections.

{witness_figures()}

\chapter{{Banking Local Derivations}}

{md_subset(read(ROUND7 / "banking_coefficient_derivation_packet.md"))}

\chapter{{Household Local Derivations}}

{md_subset(read(ROUND7 / "household_growth_derivation_packet.md"))}

\chapter{{Corrected Observable Contract}}

{md_subset(read(ROUND5 / "observable_contract_corrected.md"))}

\chapter{{Branch-Conditioned Model Atlas}}

{md_subset(read(ROUND8 / "equation_atlas_integrated.md"), max_lines=170)}

\chapter{{C.71/C.76 Timing And Normalization Audit}}

{md_subset(read(ROUND8 / "c71_c76_timing_normalization_audit.md"), max_lines=150)}

\chapter{{C.57 Source-Definition Witness Audit}}

{md_subset(read(ROUND8 / "c57_source_definition_witness_audit.md"), max_lines=150)}

\chapter{{Dynare Candidate Portfolio}}

{md_subset(read(ROOT / "05_candidate_mods" / "mod_candidate_portfolio.md"))}

\chapter{{Critic Review And Limits}}

{md_subset(read(ROUND7 / "claude_round7_review.md"))}

\section{{Round 8 Critic Review}}

{md_subset(read(ROUND8 / "claude_round8_review.md"))}

\chapter{{Tool-Design Lessons}}

This case shows why the three MCPs need stronger orchestration:

\begin{{itemize}}
\item ResearchAssistant should produce page-crop/equation-witness packets with hashes, source
locations, OCR alternatives, and citation metadata.
\item MathDevMCP should produce primitive derivation packets with assumptions, proposition/proof
status, rejected worlds, and surviving worlds.
\item DynareMCP should maintain typed equation atlases, branch-conditioned \texttt{{.mod}}
portfolios, timing/normalization audits, and promotion ladders.
\item A cross-MCP post-doc research agent should continue safe research actions automatically:
collect evidence, form worlds, derive, test, update ledgers, and only block after evidence-producing
actions are exhausted.
\item A thesis auditor must separate local algebra claims from global model admission and enforce
hard vetoes against thin chapters.
\end{{itemize}}

\chapter{{Final Decision}}

\blocked{{}} The case has materially advanced from a thin blocked dossier to an enhanced blocked
dossier with rendered witnesses, local coefficient derivations, source-heuristic timing audits, a
C.57 witness audit, and a branch-conditioned equation atlas. It is still not a thesis-grade
candidate. The correct next phase is another Phase 10a research loop focused on:

\begin{{enumerate}}
\item machine-checked timing incidence for candidate branches rather than source-heuristic timing
tags;
\item authoritative source-definition evidence for C.57, such as author TeX/source or an equivalent
public witness;
\item raw-source data and measurement parity strong enough to support state-space and likelihood
readiness analysis;
\item runtime OBC/complementarity validation before any lower-bound implementation claim.
\end{{enumerate}}

\appendix
\chapter{{Source And Process Fixture}}

The durable fixture lives under \texttt{{docs/FullRealLifeCaseStudy}}. The public BGS PDF, YAML,
CSV, metadata snapshots, candidate \texttt{{.mod}} branches, proposition packets, rendered witnesses,
and process ledgers are tracked there so future agents can reproduce and critique the case study.

\end{{document}}
"""
    write(LATEX_DIR / "final_bgs_forensic_reconstruction_report.tex", tex)


def main() -> None:
    write_artifacts()
    write_tex()


if __name__ == "__main__":
    main()
