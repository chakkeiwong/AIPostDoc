# BGS Process-History Phase 59 Subplan: V22 Compact-Reference Simplification And Public-Facing Copyedit

Date: 2026-07-08

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

## Phase Objective

Produce V22 by simplifying the compact reference appendix and making it more
public-facing. The main repair is to replace the dense episode/lesson
cross-reference table with short annotated paragraphs that preserve provenance
without asking the reader to decode an internal spreadsheet.

## Entry Conditions Inherited From Previous Phase

- V21 TeX/PDF/text exist and passed readback with limits.
- V21 reduced phase-label dependence in main prose.
- Remaining V21 gap: compact reference appendix still uses dense phase and
  scene labels.
- No authorization exists for fresh public retrieval, runtime execution,
  product-readiness claims, or fresh-pilot launch.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v22.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v22.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v22_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v22_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase59_result.md
```

## Required Checks, Tests, And Reviews

- Build V22 with `latexmk -pdf`.
- Extract rendered text with `pdftotext`.
- Scan V22 TeX and text for stale current-version `V21` wording.
- Scan for forbidden overclaims around product readiness, universal
  replication, fresh-pilot launch, runtime/public retrieval, automatic
  derivation, committee readiness, and final BGS truth.
- Confirm the compact cross-reference table has been replaced by annotated
  prose while sidecar provenance remains available.
- Run `python3 -m pytest tests/test_audit_replicate_cli.py`.
- Run both mission-control validators.
- Write a rendered readback as senior PI, first-year reader, future tool
  developer, and skeptical reviewer.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V22 make the compact reference usable to a human reader while preserving traceability? |
| Baseline | V21: main prose accepted, but compact reference appendix remains table-heavy. |
| Primary criterion | V22 builds, extracts, replaces the episode/lesson table with annotated prose, preserves sidecar provenance, and readback accepts the public-facing polish with limits. |
| Veto diagnostics | Provenance is deleted; dense table remains unchanged; V22 only renames V21; overclaim language appears; PDF build fails. |
| Explanatory diagnostics | Compact-reference scan, stale-label scan, page/word count, readback notes. |
| Not concluded | Product readiness, universal replication, final BGS truth, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, or committee readiness. |

## Skeptical Plan Audit

Verdict:

```text
PHASE59_PLAN_PASS_WITH_TRACEABILITY_PRESERVATION
```

The risk is making the appendix friendlier by erasing the evidence trail. The
repair is to keep the sidecar path and compact IDs while converting the table
into annotated paragraphs that tell the reader what each cluster is for.

## Forbidden Claims And Actions

- Do not claim product readiness or universal replication.
- Do not claim public retrieval, runtime execution, automatic derivation,
  fresh-pilot launch, committee readiness, or final BGS truth.
- Do not edit source model, YAML, data, or runtime package files.
- Do not remove evidence provenance needed to verify the story.
- Do not add raw artifact tables as page filler.

## Exact Next-Phase Handoff Conditions

If V22 passes, the next safe frontier is either:

- a protected fresh-pilot authorization packet; or
- a final local copyedit/packaging pass if the PI wants this monograph frozen
  as a design-memory artifact before pilot work.

## Stop Conditions

Valid stops:

- V22 builds, extracts, scans pass, readback/result/state are written, and the
  next frontier is explicit.
- A material build/test/validator failure remains after focused repair.
- A fresh public retrieval, runtime, product-readiness, or publication decision
  is required.

Invalid stops:

- the plan file exists;
- the table is renamed but still dense;
- the PDF builds but no compact-reference reader delta exists;
- the next safe edit is known.
