# BGS Process-History Phase 58 Subplan: V21 Phase-Label Reduction And Reader Example Polish

Date: 2026-07-08

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

## Phase Objective

Produce V21 by keeping the V20 architecture while rewriting the most
phase-heavy remaining main-text passages into reader-facing examples. The goal
is not to erase provenance; the goal is to stop internal phase IDs from doing
the explanatory work that prose should do.

## Entry Conditions Inherited From Previous Phase

- V20 TeX/PDF/text exist and passed readback with limits.
- V20 added an executive narrative and split evidence-history chapters.
- Remaining V20 gap: some paragraphs still rely on phase labels as provenance
  and could be easier for a non-repository reader.
- No authorization exists for fresh public retrieval, runtime execution,
  product-readiness claims, or fresh-pilot launch.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v21.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v21.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v21_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v21_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase58_result.md
```

## Required Checks, Tests, And Reviews

- Build V21 with `latexmk -pdf`.
- Extract rendered text with `pdftotext`.
- Scan V21 TeX and text for stale current-version `V20` wording.
- Scan for forbidden overclaims around product readiness, universal
  replication, fresh-pilot launch, runtime/public retrieval, automatic
  derivation, committee readiness, and final BGS truth.
- Scan phase-label contexts before/after and confirm at least three main-text
  paragraphs were rewritten into human examples.
- Run `python3 -m pytest tests/test_audit_replicate_cli.py`.
- Run both mission-control validators.
- Write a rendered readback as senior PI, first-year reader, future tool
  developer, and skeptical reviewer.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V21 make V20 less dependent on internal phase labels by converting remaining phase-heavy passages into reader examples? |
| Baseline | V20: architecture accepted, but remaining phase labels are still visible in some main-text explanations. |
| Primary criterion | V21 builds, extracts, rewrites at least three phase-heavy main-text locations, preserves provenance/nonclaims, and readback accepts the polish with limits. |
| Veto diagnostics | Provenance is deleted rather than contextualized; V21 only renames V20; overclaim language appears; PDF build fails; compact reference becomes page filler. |
| Explanatory diagnostics | Heading list, phase-label context scan, stale-label scan, page/word count, readback notes. |
| Not concluded | Product readiness, universal replication, final BGS truth, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, or committee readiness. |

## Skeptical Plan Audit

Verdict:

```text
PHASE58_PLAN_PASS_WITH_PROVENANCE_PRESERVATION
```

The risk is over-correction. If V21 removes phase labels everywhere, the
reader loses the evidence trail. If V21 keeps phase labels everywhere, the
reader still feels trapped in repository shorthand. The repair is selective:
main chapters get examples and explanations; compact reference sections keep
provenance.

## Forbidden Claims And Actions

- Do not claim product readiness or universal replication.
- Do not claim public retrieval, runtime execution, automatic derivation,
  fresh-pilot launch, committee readiness, or final BGS truth.
- Do not edit source model, YAML, data, or runtime package files.
- Do not remove evidence provenance needed to verify the story.
- Do not add raw artifact tables as page filler.

## Exact Next-Phase Handoff Conditions

If V21 passes, the next safe local frontier is either:

- a V22 public-facing copyedit that moves more provenance into compact
  reference while preserving traceability; or
- explicit bounded fresh-pilot authorization if the PI wants to cross into
  public retrieval/runtime.

## Stop Conditions

Valid stops:

- V21 builds, extracts, scans pass, readback/result/state are written, and the
  next frontier is explicit.
- A material build/test/validator failure remains after focused repair.
- A fresh public retrieval, runtime, product-readiness, or publication decision
  is required.

Invalid stops:

- the plan file exists;
- only one paragraph was rewritten;
- the PDF builds but no reader-facing prose delta exists;
- the next safe edit is known.
