# BGS Process-History Phase 57 Subplan: V20 Executive Narrative And Human Chapter Architecture

Date: 2026-07-08

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

## Phase Objective

Produce V20 of the BGS process-history/tool-design monograph by making the
reader architecture more human: a short executive narrative first, shorter
theme-first process-history chapters, then several explicit tool-design
chapters. The edit must reduce reliance on internal phase labels as explanation
while preserving provenance, scientific boundaries, and V19 substance.

## Entry Conditions Inherited From Previous Phase

- V19 exists as TeX, PDF, and text extract.
- V19 readback accepted the implementation-manual chapter with limits.
- V19 remaining reader gap: public-facing/readable version still needs fewer
  internal phase labels and a more direct executive narrative.
- Mission-control validators accepted before this phase.
- No authorization exists for fresh public retrieval, runtime execution,
  product-readiness claims, or fresh-pilot launch.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v20.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v20.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v20_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v20_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase57_result.md
```

## Required Checks, Tests, And Reviews

- Build V20 with `latexmk -pdf`.
- Extract rendered text with `pdftotext`.
- Scan V20 TeX and text for stale current-version `V19` wording.
- Scan for forbidden overclaims around product readiness, universal
  replication, fresh-pilot launch, runtime/public retrieval, automatic
  derivation, committee readiness, and final BGS truth.
- Scan the table of contents/headings to confirm an executive narrative,
  process-history chapters, and tool-design chapters are visible.
- Run `python3 -m pytest tests/test_audit_replicate_cli.py`.
- Run `python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`.
- Run `python3 docs/AIpostdoc/validate_mission_control.py`.
- Write a rendered readback as senior PI, first-year reader, future tool
  developer, and skeptical reviewer.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V20 make the monograph read as a human book with a clear executive narrative, shorter themed process-history chapters, and a separate tool-design manual? |
| Baseline | V19: implementation-manual chapter added, 119-page PDF, readback accepted with the remaining gap of internal phase-label density and missing executive narrative. |
| Primary criterion | V20 builds and its rendered text shows a new executive narrative plus human-themed history/tool-design architecture, without stale V19-current labels or weakened nonclaims. |
| Veto diagnostics | V20 merely renames V19; phase IDs still substitute for explanation; tool-design material becomes command inventory; raw artifact appendix filler returns; overclaim scan finds product/runtime/public-retrieval/final-truth/fresh-pilot claims; PDF build fails. |
| Explanatory diagnostics | Page count, word count, heading list, phase-label context scan, stale-label scan, readback persona notes. |
| Not concluded | Product readiness, universal replication, final BGS truth, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, or committee readiness. |

## Skeptical Plan Audit

Verdict:

```text
PHASE57_PLAN_PASS_WITH_READER_DELTA_REQUIREMENT
```

The tempting failure is to copy V19 to V20, rename the title, and declare
reader improvement. That would not answer the phase question. The required
delta is reader-facing: a busy reader should understand the whole book from the
front matter, and internal phase labels should appear as provenance rather than
as the main explanatory language.

The second risk is deleting provenance while reducing phase-label density. The
repair is to keep source/phase evidence in compact context paragraphs and
sidecar references, while making chapter titles and main arguments stand on
human concepts.

The third risk is letting tool-design chapters turn into a command list. The
repair is to explain each tool surface by the problem it solves and the failure
it prevents, with command names only as implementation evidence.

## Forbidden Claims And Actions

- Do not claim product readiness.
- Do not claim universal paper replication.
- Do not claim fresh-pilot launch or public retrieval completion.
- Do not claim runtime execution or automatic derivation.
- Do not claim committee readiness or final BGS truth.
- Do not edit source model, YAML, data, or runtime package files in this phase.
- Do not use raw artifact tables or appendices as page-count filler.

## Exact Next-Phase Handoff Conditions

If V20 passes, the next safe local frontier is either:

- a V21 prose pass that rewrites the most phase-heavy remaining paragraphs into
  reader-facing examples; or
- a protected-action authorization packet for a bounded fresh small-paper
  pilot, if the PI wants to cross from replay/design into fresh retrieval or
  runtime work.

## Stop Conditions

Valid stops:

- V20 builds, extracts, scans pass, readback/result/state are written, and the
  next frontier is explicit.
- A material build/test/validator failure remains after focused repair.
- A fresh public retrieval, runtime, product-readiness, or publication decision
  is required.

Invalid stops:

- the plan file exists;
- a PDF builds but no reader-facing body delta exists;
- one scan passes;
- the next safe edit is known.
