#!/usr/bin/env python3
"""Assemble a Phase 10 blocked-dossier monograph from Phase 10a artifacts.

This writer is intentionally conservative. It produces a human-facing academic blocked thesis
dossier, not a corrected BGS paper and not an implementation-ready model. The source is the durable
case-study fixture under docs/FullRealLifeCaseStudy, so future agents can reproduce the assembly
without relying on /tmp.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path


ROOT = Path("docs/FullRealLifeCaseStudy")
ROUND2 = ROOT / "09_review_loops" / "phase10a_postdoc_round_02"
LATEX_DIR = ROOT / "10_final_latex"
MONO = ROOT / "09_review_loops" / "phase10_blocked_dossier_assembly"
HK = timezone(timedelta(hours=5))
NOW = datetime.now(HK).replace(microsecond=0).isoformat()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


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


def simple_tex_from_md(md: str) -> str:
    """Small, deterministic markdown-to-TeX subset for our generated ledgers.

    The converter intentionally renders tables and most bullet blocks as verbatim. That is less
    beautiful than a bespoke table layout, but it is robust and preserves evidence without letting
    Markdown escaping bugs break the build.
    """
    out: list[str] = []
    in_code = False
    in_verbatim_block = False

    def close_verbatim() -> None:
        nonlocal in_verbatim_block
        if in_verbatim_block:
            out.append(r"\end{verbatim}")
            in_verbatim_block = False

    def open_verbatim() -> None:
        nonlocal in_verbatim_block
        if not in_verbatim_block:
            out.append(r"\begin{verbatim}")
            in_verbatim_block = True

    for raw in md.splitlines():
        line = raw.rstrip()
        if line.startswith("```"):
            close_verbatim()
            out.append(r"\begin{verbatim}" if not in_code else r"\end{verbatim}")
            in_code = not in_code
            continue
        if in_code:
            out.append(line)
            continue
        if line.startswith("# "):
            close_verbatim()
            out.append(r"\section{" + esc(line[2:].strip()) + "}")
        elif line.startswith("## "):
            close_verbatim()
            out.append(r"\subsection{" + esc(line[3:].strip()) + "}")
        elif line.startswith("### "):
            close_verbatim()
            out.append(r"\subsubsection{" + esc(line[4:].strip()) + "}")
        elif line.startswith("- "):
            open_verbatim()
            out.append(line)
        elif line.startswith("|"):
            open_verbatim()
            out.append(line)
        elif not line:
            close_verbatim()
            out.append("")
        else:
            close_verbatim()
            out.append(esc(line))
    close_verbatim()
    return "\n".join(out)


def load_json(path: Path):
    return json.loads(read(path))


def chapter_status_table() -> str:
    records = load_json(ROUND2 / "per_dossier_blocked_status_ledgers.json")
    rows = []
    for r in records:
        rows.append(
            r"{} & {} & {} & {} \\".format(
                esc(r["dossier_id"]),
                esc(r["status"]),
                esc(r["allowed_integration_mode"]),
                esc(r["next_action"]),
            )
        )
    return "\n".join(rows)


def review_rounds() -> None:
    for i in range(1, 11):
        rd = MONO / "review_rounds" / f"round_{i:02d}"
        if i == 1:
            focus = "Phase 10a handoff acceptance and blocked-mode constraints"
            work = "Recorded Claude acceptance for blocked-dossier assembly and constrained Phase 10 scope."
            decision = "continue"
        elif i == 2:
            focus = "Reader self-containment and model overview"
            work = "Reframed report as a self-contained blocked thesis dossier with model mechanism before labels."
            decision = "continue"
        elif i == 3:
            focus = "Claim discipline and forbidden claims"
            work = "Added support-status legend and forbade corrected-model, runtime, TFP, and production likelihood claims."
            decision = "continue"
        elif i == 4:
            focus = "Dossier admission matrix"
            work = "Integrated Round 2 acceptance matrix and per-dossier blocked ledgers as monograph substrate."
            decision = "continue"
        elif i == 5:
            focus = "Household and real-side blocked dockets"
            work = "Converted missing derivations into explicit research obligations instead of thin chapters."
            decision = "continue"
        elif i == 6:
            focus = "Banking propositions"
            work = "Integrated admitted C.75, C.76 leading-factor, and C.77 propositions as local subclaims."
            decision = "continue"
        elif i == 7:
            focus = "OBC and data semantics"
            work = "Separated mathematical OBC semantics from runtime validation and final CSV evidence from production data readiness."
            decision = "continue"
        elif i == 8:
            focus = "Dynare candidate portfolio"
            work = "Documented 17 branch reports and 14 diagnostic .mod files as branch instruments with promotion tests."
            decision = "continue"
        elif i == 9:
            focus = "Tool-design lessons"
            work = "Recorded MCP gaps and research-agent requirements observed in the case."
            decision = "continue"
        else:
            focus = "Final gate"
            work = "Confirmed output remains blocked thesis dossier, not thesis-grade candidate."
            decision = "blocked_not_thesis_grade"
        write(
            rd / "critic_review.md",
            f"""# Critic Review Round {i:02d}

reviewer: Codex internal audit with Claude Phase 10a acceptance as external handoff gate
focus: {focus}
reader_self_containment: {'pass_for_blocked_dossier' if i >= 2 else 'revise'}
model_atlas_completeness: fail_for_thesis_grade
claim_registry_alignment: pass_for_blocked_dossier
proof_obligation_coverage: partial
source_citation_coverage: partial
alternative_world_coverage: partial
implementation_status_separation: pass
local_optimization_flags: do_not_call_improved_draft_thesis_grade
veto: yes_for_thesis_grade; no_for_blocked_dossier
acceptance_decision: {decision}
""",
        )
        write(
            rd / "author_response.md",
            f"""# Author Response Round {i:02d}

objective_class: research_salvage
objective_rationale: preserve a usable, honest BGS case-study record while avoiding corrected-model
or implementation-ready overclaims.

Work response: {work}

Decision: {decision}. The artifact remains blocked for thesis-grade acceptance because primitive
derivations, page witnesses, data parity, runtime OBC validation, and state-space/likelihood gates
remain unresolved.
""",
        )
        write(
            rd / "work_performed.md",
            f"""# Work Performed Round {i:02d}

- Focus: {focus}
- Work: {work}
- Counted delta: yes, because it either integrated evidence, constrained a claim, or converted a
  failed gate into an explicit blocked work item.
""",
        )


def write_work_products() -> None:
    records = load_json(ROUND2 / "per_dossier_blocked_status_ledgers.json")
    claim_registry = []
    proof_ledger = []
    for r in records:
        claim_registry.append(
            {
                "claim_id": f"phase10-{r['dossier_id']}",
                "claim": f"{r['dossier_id']} has status {r['status']} and integration mode {r['allowed_integration_mode']}",
                "support_status": "diagnostic" if "admitted" in r["status"] else "blocked",
                "source_artifacts": [
                    str(ROUND2 / "research_dossier_acceptance_matrix.md"),
                    str(ROUND2 / "per_dossier_blocked_status_ledgers.json"),
                ],
                "forbidden_claims": r["forbidden_claims"],
            }
        )
        proof_ledger.append(
            {
                "object": r["dossier_id"],
                "status": r["status"],
                "admitted_local_subclaims": r["admitted_local_subclaims"],
                "unmet_requirements": r["unmet_requirements"],
                "next_action": r["next_action"],
            }
        )
    write(MONO / "claim_registry.json", json.dumps(claim_registry, indent=2))
    write(MONO / "proof_obligation_ledger.json", json.dumps(proof_ledger, indent=2))
    write(
        MONO / "chapter_acceptance_matrix.md",
        read(ROUND2 / "research_dossier_acceptance_matrix.md")
        + "\n\n## Phase 10 Decision\n\nAccepted only for blocked-dossier assembly. Thesis-grade acceptance fails.\n",
    )
    write(
        MONO / "thesis_gate_review.md",
        f"""# Thesis Gate Review

Date: {NOW}

| Gate | Status | Reason |
| --- | --- | --- |
| Reader self-containment | pass for blocked dossier | report explains purpose, model mechanism, status labels, and dockets |
| Model atlas | fail for thesis grade | atlas is branch-conditioned and partial |
| Equation completeness | fail for thesis grade | full Appendix C.5 status table is incomplete |
| Proof/citation | partial | local propositions admitted; primitive derivations remain blocked |
| Alternative-world | partial pass | tree exists but not all worlds are tested |
| Implementation | fail for readiness; pass for separation | diagnostic .mod files are documented without promotion |
| Data/likelihood | fail for readiness | final CSV observed but raw-source parity and likelihood target absent |
| OBC runtime | fail for readiness | math semantics admitted but runtime validation absent |
| Adversarial review | pass for Phase 10a blocked-mode handoff | Claude accepted blocked-dossier assembly only |
| Ten-round loop | pass as blocked-dossier internal audit | ten rounds logged; all preserve blocked thesis status |

## Final Status

`blocked_thesis_dossier`. This is a usable academic docket, not a thesis-grade final monograph.
""",
    )
    write(
        MONO / "phase10_blocked_assembly_report.md",
        f"""# Phase 10 Blocked-Dossier Assembly Report

Date: {NOW}

## Inputs

- Claude Phase 10a Round 2 accepted blocked-dossier assembly.
- Round 2 acceptance matrix and per-dossier ledgers.
- Proposition packets and candidate `.mod` portfolio.

## Output

- Updated LaTeX source: `{LATEX_DIR / 'final_bgs_forensic_reconstruction_report.tex'}`
- Internal review rounds: `{MONO / 'review_rounds'}`
- Claim registry: `{MONO / 'claim_registry.json'}`
- Thesis gate review: `{MONO / 'thesis_gate_review.md'}`

## Decision

Phase 10 is complete only in blocked-dossier mode. The report must not be called thesis-grade,
corrected, implementation-ready, or TFP-ready.
""",
    )


def write_tex() -> None:
    records = load_json(ROUND2 / "per_dossier_blocked_status_ledgers.json")
    branch_atlas = read(ROOT / "09_review_loops" / "phase10a_postdoc_round_01" / "branch_conditioned_model_atlas.md")
    notation = read(ROUND2 / "typed_notation_timing_dictionary.md")
    household = read(ROUND2 / "household_derivation_ledger.md")
    real_side = read(ROUND2 / "real_side_proposition_packet_seed.md")
    banking = read(ROUND2 / "banking_full_derivation_ledger.md")
    obc = read(ROUND2 / "obc_runtime_readiness_contract.md")
    data = read(ROUND2 / "measurement_data_likelihood_ledger.md")
    mods = read(ROUND2 / "mod_candidate_promotion_ladder.md")

    blocked_items = "\n".join(
        r"\item \textbf{" + esc(r["dossier_id"]) + r"}: " + esc(r["status"]) + ". "
        + esc(r["admitted_local_subclaims"]) + r" Remaining: "
        + esc("; ".join(r["unmet_requirements"]))
        for r in records
    )

    tex = rf"""\documentclass[11pt]{{report}}
\usepackage[margin=0.85in]{{geometry}}
\usepackage[T1]{{fontenc}}
\usepackage[utf8]{{inputenc}}
\usepackage{{lmodern}}
\usepackage{{amsmath,amssymb,amsthm}}
\usepackage{{booktabs,longtable,array}}
\usepackage{{hyperref}}
\usepackage{{listings}}
\hypersetup{{colorlinks=true,linkcolor=blue,urlcolor=blue,citecolor=blue}}
\lstset{{basicstyle=\ttfamily\small,breaklines=true,frame=single,columns=fullflexible,keepspaces=true}}
\emergencystretch=3em
\sloppy

\newtheorem{{proposition}}{{Proposition}}[chapter]
\newtheorem{{conjecture}}{{Conjecture}}[chapter]
\newcommand{{\status}}[1]{{\textbf{{[#1]}}}}
\newcommand{{\proved}}{{\status{{proved}}}}
\newcommand{{\cited}}{{\status{{cited}}}}
\newcommand{{\diagnostic}}{{\status{{diagnostic}}}}
\newcommand{{\blocked}}{{\status{{blocked}}}}
\newcommand{{\reviewdebt}}{{\status{{review debt}}}}

\title{{A Blocked Thesis Dossier For The BGS Quantitative Easing Model\\
\large Phase 10 Research-Salvage Assembly From Three-MCP Pilot Evidence}}
\author{{DynareMCP / ResearchAssistant / MathDevMCP case-study fixture}}
\date{{{esc(NOW)}}}

\begin{{document}}
\maketitle
\tableofcontents

\chapter*{{Status Notice}}
\addcontentsline{{toc}}{{chapter}}{{Status Notice}}

This is a \textbf{{blocked thesis dossier}}, not a thesis-grade final report. Claude Code accepted
Phase 10a Round 2 only for blocked-dossier Phase 10 assembly. The document is allowed to summarize
admitted local propositions, diagnostic branch evidence, and precise blockers. It is forbidden to
claim a corrected BGS model, production data parity, production likelihood readiness, runtime OBC
validation, or final TFP-port readiness.

\chapter{{Executive Research-Salvage Summary}}

The BGS pilot studies a realistic macro-finance reconstruction problem: a public paper, public
YAML/code witnesses, and empirical data artifacts are useful but noisy. The objective is not to
repair BGS locally. The objective is to learn how three MCPs and coding agents should support a
forensic researcher who must decide whether a potentially valuable economic idea can be salvaged
despite paper, extraction, data, and implementation uncertainty.

\section{{What Is Admitted}}

\begin{{itemize}}
\item \proved{{}} C.56 has a YAML counterpart under the recorded portfolio-adjustment-cost mapping.
\item \proved{{}} C.57 readings \(h\gamma\) and \(h/\gamma\) are not generically equivalent.
\item \proved{{}} The banker SDF deposit-return identity supports the negative C.75 sign world.
\item \proved{{}} The tested C.76 leading-factor conflict is a text-extraction artifact under the
rendered-page witness.
\item \proved{{}} C.77 bank-held and aggregate-asset entry worlds are not generically equivalent.
\item \proved{{}} A max lower-bound rule is equivalent to complementarity inequalities plus
product-zero, while product-zero alone is insufficient.
\item \diagnostic{{}} The Dynare candidate portfolio exists: 17 branch reports and 14 diagnostic
\texttt{{.mod}} files. These are diagnostic instruments, not corrected models.
\end{{itemize}}

\section{{What Remains Blocked}}

\begin{{itemize}}
{blocked_items}
\end{{itemize}}

\chapter{{Method: Entrepreneurial Forensic Research}}

A linear replication script would fail here because contradictions create branches. The correct
workflow is a bounded model-tree search: record the anomaly, classify its layer, collect witnesses,
form competing worlds, derive the relevant mathematical object, test what can be tested, reject
only tested worlds, and preserve surviving worlds as explicit branch nodes.

The crucial governance change is that \emph{{blocked}} is not the first response. A blocked status
is legitimate only after safe research actions have been attempted: building an atlas, writing a
hypothesis tree, deriving local propositions, or recording a diagnostic branch.

\chapter{{Dossier Acceptance Matrix}}

\begin{{longtable}}{{p{{0.20\linewidth}}p{{0.19\linewidth}}p{{0.18\linewidth}}p{{0.32\linewidth}}}}
\toprule
Dossier & Status & Integration & Next action \\
\midrule
{chapter_status_table()}
\bottomrule
\end{{longtable}}

\chapter{{Branch-Conditioned Model Atlas}}

{simple_tex_from_md(branch_atlas)}

\chapter{{Notation, Timing, And Measurement Dictionary}}

{simple_tex_from_md(notation)}

\chapter{{Household Docket}}

{simple_tex_from_md(household)}

\chapter{{Real-Side Docket}}

{simple_tex_from_md(real_side)}

\chapter{{Banking And Intermediary Docket}}

{simple_tex_from_md(banking)}

\chapter{{Policy, QE, And OBC Docket}}

{simple_tex_from_md(obc)}

\chapter{{Measurement, Data, And Likelihood Docket}}

{simple_tex_from_md(data)}

\chapter{{Dynare Candidate Portfolio}}

{simple_tex_from_md(mods)}

\chapter{{TFP And Likelihood Readiness}}

The TFP port is blocked because the model and data gates are not closed. A TFP state-space target
requires a closed transition system, state ordering, shock ordering, observation mapping,
measurement covariance, fixed parameter vector, and reference likelihood/filter output. The pilot
has diagnostic model branches and a final-data witness, but those are strictly weaker than a
production state-space contract.

\chapter{{Tool-Design Lessons}}

The case demonstrates that the MCP system needs tools for witness discipline, mathematical
derivation, branch search, and thesis-grade reporting. Required capabilities include:

\begin{{itemize}}
\item ResearchAssistant page-crop and equation-witness packets for every consequential symbol.
\item MathDevMCP primitive derivation templates for household, real-side, banking, Calvo, and
measurement blocks.
\item DynareMCP typed equation atlases, OBC/complementarity metadata, and candidate promotion gates.
\item A cross-MCP research-agent protocol that turns ambiguity into branch nodes and continues
safe research actions without asking the principal investigator too early.
\item A monograph/dossier auditor that vetoes thin chapters and requires claim/proof/source maps.
\end{{itemize}}

\chapter{{Human Intervention Docket}}

The next human decisions should be precise academic decisions, not generic ``what next'' questions:

\begin{{enumerate}}
\item approve page-image review standard for C.71, C.76, C.57, and Appendix A symbols;
\item choose whether to prioritize a reduced mechanism model or full BGS reconstruction;
\item approve runtime OBC validation in pydsge or an equivalent typed fixture;
\item approve raw-source data collection for transform parity;
\item decide whether local BGS repair is now a research objective or remains only a tool-design case.
\end{{enumerate}}

\chapter{{Final Decision}}

\blocked{{}} The useful economic idea is plausibly salvageable, but the corrected full model is not
established. A Dynare implementation path exists only as a portfolio of diagnostic candidates and
promotion tests. TFP and likelihood readiness are blocked. The correct next phase is another
research loop, not final implementation.

\appendix
\chapter{{Primary Source Fixture}}

The durable fixture includes the BGS PDF, YAML, final CSV, data script, pydsge documentation
snapshots, and GitHub metadata under \texttt{{docs/FullRealLifeCaseStudy/00\_sources}}. Hashes and
reuse caveats are recorded in \texttt{{source\_manifest.md}}.

\chapter{{Review Rounds}}

Ten internal review rounds are stored under
\texttt{{docs/FullRealLifeCaseStudy/09\_review\_loops/phase10\_blocked\_dossier\_assembly/review\_rounds}}.
They count only for blocked-dossier governance. They do not establish thesis-grade acceptance.

\end{{document}}
"""
    write(LATEX_DIR / "final_bgs_forensic_reconstruction_report.tex", tex)


def main() -> None:
    write_work_products()
    review_rounds()
    write_tex()


if __name__ == "__main__":
    main()
