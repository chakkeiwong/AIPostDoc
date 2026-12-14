# Phase 41 Subplan: V14 Short-Themed History And Tool-Design Rewrite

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

Produce V14 of the BGS process-history/tool-design monograph by splitting the
process history into shorter chapters with one clear theme each, then giving
the future audit-replicate tool several readable design chapters. The document
must remain human-readable and story-like. It must not become a governance
appendix, traceability dump, or artifact-count report.

## Entry Conditions

- V13 exists with PDF, text extract, and readback review.
- Phase 38 traceability matrix exists.
- Phase 40 local source-witness provenance is implemented and closed.
- Public retrieval and runtime remain unauthorized.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v14.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v14.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v14_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v14_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase41_result.md
```

## Required Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v14.tex
pdftotext bgs_replication_bumpy_ride_monograph_v14.pdf bgs_replication_bumpy_ride_monograph_v14_pdf_text.txt
pdfinfo bgs_replication_bumpy_ride_monograph_v14.pdf
wc -w bgs_replication_bumpy_ride_monograph_v14_pdf_text.txt
rg "This V13|V13 draft|current V13|This version is therefore|TODO|PLACEHOLDER|package-local copies for|page-count appendix|artifact wall" bgs_replication_bumpy_ride_monograph_v14.tex
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the current process-history/tool-design monograph be made more readable by splitting overloaded history sections into shorter themed chapters and by expanding the tool-design part into readable design chapters? |
| Baseline | V13: 91-page checkpoint with strong traceability alignment, but some process-history chapters still carry multiple themes and the tool-design part still leans on dense requirement summaries. |
| Primary pass criterion | V14 builds successfully; the table of contents shows shorter themed history chapters followed by several tool-design chapters; stale V13 labels are absent; readback confirms the document is more reader-facing rather than more governancish. |
| Veto diagnostics | V14 only renames headings; V14 adds raw ledgers or padding; tool-design chapters become a traceability dump; stale version labels remain; PDF build fails; nonclaims are weakened. |
| Explanatory diagnostics | Page count, word count, table-of-contents chapter count, targeted stale-label scan. |
| Not concluded | Final BGS scientific truth, exact BGS replication, fresh-pilot launch, product-ready audit-replicate automation, or universal paper-replication capability. |
| Preserving artifact | V14 TeX/PDF/text extract, readback review, and Phase 41 result note. |

## Forbidden Claims And Actions

- Do not fetch public sources.
- Do not run pydsge, Dynare, MCMC, or posterior diagnostics.
- Do not edit source model/data/YAML.
- Do not claim product readiness.
- Do not replace human-readable prose with raw tables, file lists, or
  governance appendices.
- Do not claim that every historical file was read line by line.

## Exact Next-Phase Handoff Conditions

If V14 passes, the next local frontier can be either:

1. another tool-surface implementation pass from the Phase 38 partial rows; or
2. a fresh small-paper pilot authorization request, if the user wants public
   retrieval and bounded runtime.

## Stop Conditions

Stop this phase only if V14 builds and passes readback with limits, or if the
rewrite reveals a material contradiction that cannot be repaired without
changing the scientific boundary or requesting new permissions.

## Skeptical Plan Audit

Verdict:

```text
PLAN_AUDIT_PASS_WITH_LIMITS_READER_FACING_REWRITE_ONLY
```

The plan answers the user's current criticism because it changes the artifact
the reader sees, not merely a ledger. It also avoids the repeated failure mode:
the phase does not pretend that a document rewrite launches a fresh pilot or
proves BGS. The main risk is doing a superficial heading split. The evidence
contract therefore requires table-of-contents inspection and rendered readback
focused on whether chapters have one human theme each and whether the
tool-design part teaches the future controller rather than dumping traceability
rows.
