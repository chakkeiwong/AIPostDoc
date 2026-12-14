# BGS Process-History Phase 30 Subplan: V10 Short-Themed History And Tool-Design Repair

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

Secondary controller milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Produce V10 of the BGS process-history/tool-design monograph by splitting the
process-history part into shorter thematic chapters and strengthening the
tool-design part. V10 should read less like one long chronological notebook and
more like a human-readable history followed by a design manual.

## Entry Conditions

- V9 TeX, PDF, text extract, readback, and Phase 28 result exist.
- Phase 29 local pilot screening artifacts exist or are being closed in the
  same work block.
- The master program now contains Phase 30.
- No new public retrieval, runtime, source edits, broad MCMC, publication, or
  final scientific claims are authorized for this phase.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase30_v10_short_theme_tool_design_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v10.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v10.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v10_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v10_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase30_result.md
```

## Required Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v10.tex
pdftotext bgs_replication_bumpy_ride_monograph_v10.pdf bgs_replication_bumpy_ride_monograph_v10_pdf_text.txt
pdfinfo bgs_replication_bumpy_ride_monograph_v10.pdf
rg -n "Candid Note About This V10|Part I|Part II|Part III|Protected Actions|Pilot Screening|One-Command Controller" bgs_replication_bumpy_ride_monograph_v10_pdf_text.txt
rg -n "This V9|current V9|V9 draft|V9 checkpoint" bgs_replication_bumpy_ride_monograph_v10_pdf_text.txt
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

The stale-version grep is expected to find historical references only if they
are clearly about earlier drafts, not language describing V9 as the current
artifact.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V10 make the monograph more readable by splitting history into shorter themes and turning lessons into explicit tool-design chapters? |
| Baseline | V9 split architecture, V9 readback, and Phase 29 pilot-screening artifacts. |
| Primary pass criterion | V10 builds as a PDF, the rendered text shows a clearer chapter split, and the readback says the document is more navigable without becoming a raw artifact dump. |
| Veto diagnostics | Raw artifact appendix padding; stale current-version wording; lost nonclaims; product-readiness or universal-replication implication; governance-only prose that does not teach the BGS ride. |
| Explanatory diagnostics | PDF page count, text word count, heading list, targeted grep results, readback notes. |
| Not concluded | Final BGS truth, exact same-object replication, product readiness, universal paper replication, fresh pilot launch, or senior-PI submission readiness. |

## Forbidden Claims And Actions

- Do not browse, fetch, or download sources.
- Do not run Dynare, pydsge, MCMC, or scientific diagnostics.
- Do not edit source model/YAML/data files.
- Do not claim that V10 is the final scientific BGS report.
- Do not claim the fresh small-paper pilot has launched.
- Do not use raw artifact tables as page filler.

## Handoff Conditions

The phase may hand off when:

- V10 TeX/PDF/text extract exist;
- rendered headings confirm the shorter thematic history and strengthened
  tool-design part;
- stale-version and nonclaim checks are recorded;
- readback review exists;
- Phase 30 result states exact changes and limits.

## Stop Conditions

Valid stops:

- V10 artifacts and checks are complete;
- a LaTeX build blocker remains after focused repair attempts and requires
  human direction;
- an action needed for the next frontier crosses a protected boundary.

Invalid stops:

- one chapter was patched;
- the PDF merely builds;
- the next safe local edit is known;
- the work feels long.

## Skeptical Plan Audit

Verdict:

```text
PHASE30_PLAN_AUDIT_PASS_READER_STRUCTURE_NOT_PADDING
```

The main risk is padding the document to look more substantial. The phase
therefore requires structural chapter repair, rendered-text heading checks, and
a readback that asks whether the document became more human-readable. The
second risk is drifting from history into product claims. The phase preserves
the V9 nonclaims and keeps fresh-pilot runtime/retrieval outside the current
authority.
