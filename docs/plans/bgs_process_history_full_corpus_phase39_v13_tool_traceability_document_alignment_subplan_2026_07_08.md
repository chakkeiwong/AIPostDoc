# Phase 39 Subplan: V13 Tool-Traceability Document Alignment

Date: 2026-07-08

Parent program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Milestones:

```text
arc_milestone_01_bgs_backtest_specification
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Produce a V13 process-history/tool-design checkpoint that keeps V12's
substantive evidence story while making the requested architecture clearer:
shorter themed process-history chapters first, then several tool-design
chapters. V13 must also incorporate the Phase 38 traceability matrix so the
reader sees which tool-design lessons are implemented locally, partial,
blocked by authorization, or planned.

## Entry Conditions

- V12 exists and passed rendered readback with limits.
- Phase 38 produced a validated tool-design traceability matrix.
- No fresh public retrieval, pydsge/Dynare runtime, broad MCMC, source edits,
  publication, or product-readiness claims are authorized in this phase.
- Mission-control and audit-replicate lane validators pass.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v13.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v13.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v13_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v13_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase39_result.md
```

## Required Checks, Tests, And Reviews

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v13.tex
pdftotext bgs_replication_bumpy_ride_monograph_v13.pdf bgs_replication_bumpy_ride_monograph_v13_pdf_text.txt
rg "TODO|PLACEHOLDER|current V12|This V12 draft|page-count appendix|package-local copies for" bgs_replication_bumpy_ride_monograph_v13.tex bgs_replication_bumpy_ride_monograph_v13_pdf_text.txt
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Claude review is optional. If used, review only the V13 chapter architecture
summary and readback note, not the full TeX source.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does V13 improve the reader-facing split between process-history chapters and tool-design chapters, while preserving V12 substance and Phase 38 implementation traceability? |
| Baseline | V12 TeX/PDF/text plus Phase 38 traceability matrix. |
| Primary pass criterion | V13 builds as a PDF, text extract exists, and rendered readback confirms a clearer process-history/tool-design split plus traceability integration. |
| Veto diagnostics | V13 loses V12 substantive depth; inserts raw governance/file tables as page filler; claims product readiness or fresh-pilot launch; stale V12 labels remain; build fails; validators fail. |
| Explanatory diagnostics | Page count, word count, chapter headings, stale-label scan, readback personas. |
| Not concluded | Final BGS scientific truth, product-ready audit-replicate automation, fresh-pilot completion, or universal paper replication. |
| Preserving artifact | V13 PDF/text/readback and Phase 39 result note. |

## Forbidden Claims And Actions

- Do not claim the audit-replicate controller is product-ready.
- Do not claim fresh-pilot launch or public retrieval.
- Do not run pydsge, Dynare, or broad MCMC.
- Do not edit source YAML/data/model files.
- Do not claim final BGS truth or exact full-paper replication.
- Do not pad with raw appendices, file-name walls, or governance artifacts.

## Exact Next-Phase Handoff Conditions

If V13 passes, the next frontier is either:

1. request explicit bounded fresh-pilot authorization; or
2. continue local-only controller hardening by implementing one partial
   traceability row from Phase 38 that does not require public retrieval or
   runtime.

## Stop Conditions

Stop this phase only if:

- V13 builds, readback passes with limits, and checks pass;
- a true blocker prevents a valid PDF/readback; or
- all remaining useful actions require protected public retrieval/runtime
  authorization.

Local TeX creation without PDF/readback is not sufficient.

## Skeptical Plan Audit

Verdict:

```text
PLAN_AUDIT_PASS_WITH_LIMITS_READER_FACING_ALIGNMENT_ONLY
```

Risks checked:

- Wrong baseline: V12 plus Phase 38 matrix are the baseline.
- Proxy metric drift: page/word count are explanatory only; the pass criterion
  is reader-facing architecture and traceability integration.
- Hidden authorization: fresh retrieval/runtime remains forbidden.
- Artifact substitution: raw matrix rows may be summarized but not pasted as
  padding.
- Stale context: mission-control validators are required after state updates.

Execution may proceed.
