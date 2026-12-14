# Phase 48: V16 Foundation-Contract Document Alignment Subplan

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

Produce V16 of the BGS process-history/tool-design monograph so the
reader-facing document reflects Phase 47. The process history should remain
split into shorter themed chapters, and Part II should now explain the
foundation contract as an implemented local controller surface rather than
only as prose or a phase-template rule.

## Entry Conditions

- Phase 46 V15 PDF/text/readback exists.
- Phase 47 foundation-contract hardening passed focused tests.
- Traceability matrix now reports:
  - `implemented_local_surface: 10`;
  - `partial_local_surface: 3`;
  - `blocked_pending_authorization: 1`;
  - `planned_future_surface: 1`.
- Public retrieval, pydsge runtime, Dynare runtime, broad MCMC, source
  model/data/YAML edits, publication, and product-readiness claims remain
  unauthorized.

## Required Artifacts

- `bgs_replication_bumpy_ride_monograph_v16.tex`
- `bgs_replication_bumpy_ride_monograph_v16.pdf`
- `bgs_replication_bumpy_ride_monograph_v16_pdf_text.txt`
- `full_corpus_history/v16_rendered_readback_review.md`
- `full_corpus_history/phase48_result.md`
- `docs/AIpostdoc/audit_replicate_controller/state.json` updated to record
  Phase 47 and Phase 48.

## Required Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v16.tex
pdftotext bgs_replication_bumpy_ride_monograph_v16.pdf bgs_replication_bumpy_ride_monograph_v16_pdf_text.txt
pdfinfo bgs_replication_bumpy_ride_monograph_v16.pdf
wc -w bgs_replication_bumpy_ride_monograph_v16_pdf_text.txt
rg "This V15|V15 draft|current V15|This V14|V14 draft|current V14|TODO|PLACEHOLDER|package-local copies for|page-count appendix|artifact wall|implemented local surface & 9|partial local surface & 4|9 implemented local surfaces, 4 partial" bgs_replication_bumpy_ride_monograph_v16.tex bgs_replication_bumpy_ride_monograph_v16_pdf_text.txt
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does V16 close the stale reader-facing gap introduced by Phase 47, making the foundation contract visible in the monograph and updating traceability counts without bloating the appendix? |
| Baseline | V15 PDF builds and is readable, but it predates Phase 47 and still says TD03 is partial with 9 implemented / 4 partial local surfaces. |
| Primary pass criterion | V16 builds; text extract is generated; stale-count scan has no hits; prose explains `foundation_contract.json` as a local contract and validator; readback records the reader-facing delta and nonclaims. |
| Veto diagnostics | V16 only renames V15; stale counts remain; foundation contract is described as automatic foundation generation; page-count padding returns; appendix grows with raw artifacts; nonclaims weaken; PDF build fails. |
| Explanatory diagnostics | Page count, word count, stale scan, readback persona comments, mission-control validator status. |
| Not concluded | Fresh-pilot launch, public retrieval, pydsge/Dynare runtime, automatic foundation generation, product readiness, universal paper replication, final BGS truth. |
| Preserved artifact | V16 TeX/PDF/text/readback and Phase 48 result note. |

## Skeptical Plan Audit

Pass with a narrow target. A document patch is justified because Phase 47
created a real objective delta that the current human-readable V15 report does
not yet reflect. The plan would be flawed if it merely updated version labels
or added a long appendix. The useful change is to update the reader-facing
history and tool-design chapters around the implemented foundation-contract
surface while preserving the short themed architecture.

## Forbidden Claims / Actions

- Do not fetch public sources.
- Do not run pydsge, Dynare, posterior, broad MCMC, or fresh-pilot runtime.
- Do not edit source model/data/YAML files.
- Do not claim product readiness, final BGS truth, exact full-paper
  replication, or universal paper-replication capability.
- Do not use raw inventories, ledgers, or appendix filler as report substance.

## Handoff Conditions

- V16 builds and text extraction succeeds.
- Stale label/count scan has no hits.
- Readback names the actual reader-facing delta.
- Phase 48 result records checks, nonclaims, and next local frontier.

## Stop Conditions

Stop only if V16 and required checks pass, or if a blocker appears that cannot
be repaired without public retrieval/runtime/source-edit authorization.
