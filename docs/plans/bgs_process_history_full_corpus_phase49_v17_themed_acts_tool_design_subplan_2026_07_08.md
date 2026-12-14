# Phase 49: V17 Themed Acts And Tool-Design Chapters Subplan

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

Produce V17 of the BGS process-history/tool-design monograph. The user-facing
repair is architectural: split the process history into shorter themed acts,
then keep several tool-design chapters as the second half of the document.
V17 should preserve V16's scientific substance, foundation-contract update,
traceability counts, and nonclaims while making the reading path clearer.

## Entry Conditions

- V16 TeX/PDF/text extract exists.
- Phase 47 foundation-contract hardening passed focused tests.
- Phase 48 V16 document alignment has a built PDF and text extract but still
  needs close/readback bookkeeping.
- Public retrieval, pydsge runtime, Dynare runtime, broad MCMC, source
  model/data/YAML edits, publication, and product-readiness claims remain
  unauthorized.

## Required Artifacts

- `bgs_replication_bumpy_ride_monograph_v17.tex`
- `bgs_replication_bumpy_ride_monograph_v17.pdf`
- `bgs_replication_bumpy_ride_monograph_v17_pdf_text.txt`
- `full_corpus_history/v17_rendered_readback_review.md`
- `full_corpus_history/phase49_result.md`
- lane state refreshed after Phase 48 and Phase 49.

## Required Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v17.tex
pdftotext bgs_replication_bumpy_ride_monograph_v17.pdf bgs_replication_bumpy_ride_monograph_v17_pdf_text.txt
pdfinfo bgs_replication_bumpy_ride_monograph_v17.pdf
wc -w bgs_replication_bumpy_ride_monograph_v17_pdf_text.txt
rg "This V16 draft|current V16|Candid Note About This V16|V16 theme|V15 draft|current V15|TODO|PLACEHOLDER|package-local copies for|page-count appendix|artifact wall|implemented local surface & 9|partial local surface & 4|9 implemented local surfaces, 4 partial" bgs_replication_bumpy_ride_monograph_v17.tex bgs_replication_bumpy_ride_monograph_v17_pdf_text.txt
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V17 make the document read as shorter process-history acts followed by a concrete tool-design manual, without losing V16 substance or weakening claim boundaries? |
| Baseline | V16: 108-page checkpoint with foundation-contract alignment and strong substance, but still a long procession of lessons. |
| Primary pass criterion | V17 builds; text extract exists; act headings and tool-design chapters are visible; stale-current V16 scan has no hits; readback accepts the architecture with limits. |
| Veto diagnostics | V17 only renames V16; act headings are decorative; appendix filler returns; stale version labels remain; internal phase labels substitute for explanation; nonclaims weaken; PDF build fails. |
| Explanatory diagnostics | Page count, word count, heading list, stale scan, readback persona comments, mission-control validator status. |
| Not concluded | Fresh-pilot launch, public retrieval, pydsge/Dynare runtime, automatic foundation generation, product readiness, universal paper replication, exact full-BGS replication, or final BGS truth. |
| Preserved artifact | V17 TeX/PDF/text/readback and Phase 49 result note. |

## Skeptical Plan Audit

Pass with a narrow target. The plan is justified because the user specifically
asked for shorter process-history chapters with themes and several later
tool-design chapters. The likely failure would be superficial relabeling:
renaming V16 while preserving the same long-reader experience. The repair must
therefore add a front-matter reader map and explicit process-history acts in
the rendered table of contents, while keeping tool-design chapters separate
and concrete. This phase must not broaden into runtime, retrieval, or product
claims.

## Forbidden Claims / Actions

- Do not fetch public sources.
- Do not run pydsge, Dynare, posterior, broad MCMC, or fresh-pilot runtime.
- Do not edit source model/data/YAML files.
- Do not claim product readiness, final BGS truth, exact full-paper
  replication, or universal paper-replication capability.
- Do not use raw inventories, ledgers, or appendix filler as report substance.

## Handoff Conditions

- V17 builds and text extraction succeeds.
- Stale label/count scan has no hits.
- Readback names the actual reader-facing delta.
- Phase 49 result records checks, nonclaims, and next local frontier.

## Stop Conditions

Stop only if V17 and required checks pass, or if a blocker appears that cannot
be repaired without public retrieval/runtime/source-edit authorization.
