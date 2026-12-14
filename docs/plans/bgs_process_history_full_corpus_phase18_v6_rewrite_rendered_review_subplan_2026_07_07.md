# BGS Process-History Phase 18 Subplan: V6 Rewrite And Rendered Review

Date: 2026-07-07

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

## Phase Objective

Write the V6 process-history monograph from the accepted Phase 17 scene
dossiers, build a PDF, extract rendered text, and run a reader-facing readback
review. The objective is a material document delta relative to V5, not another
sidecar bundle or renamed PDF.

## Entry Conditions Inherited From Previous Phase

- Phase 16 direct-reading queue has status coverage for every attempted
  second-wave row.
- Phase 17 scene dossier acceptance audit passed.
- `v6_chapter_expansion_blueprint.md` exists.
- Accepted scene dossiers exist for C01--C10.
- V5 TeX/PDF/text exist and serve as the baseline.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v6.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v6.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v6_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v6_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase18_result.md
```

## Required Checks, Tests, And Reviews

- Compile V6 with `latexmk -pdf`.
- Extract V6 text with `pdftotext`.
- Compare V5 and V6 source line counts and body changes.
- Check that V6 says it is V6 and does not leave V5-only framing in the
  candid note, reader promise, or final boundary.
- Check that V6 does not claim total line-by-line reading of all 37,269
  inventory rows or total historical absorption.
- Check that V6 does not claim final BGS truth, exact Appendix I--L
  same-object replication, publication-grade posterior convergence, exact
  OBC structural validation, product readiness, or universal one-command
  paper replication.
- Check that raw scene IDs and file paths do not dominate body prose. Scene
  IDs may appear in comments, cross-reference sidecars, or very small
  provenance notes, but the main narrative must use ordinary language.
- Check that appendices remain compact and human-readable.
- Run a rendered readback review with at least four personas: senior PI,
  first-year PhD student, future tool developer, and skeptical reviewer.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific/process question | Can V6 convert the second-wave scene evidence into a substantially more complete, human-readable process history without overclaiming full corpus absorption? |
| Baseline | V5 process-history monograph and Phase 17 scene dossier blueprint. |
| Primary pass criterion | V6 body contains material reader-facing scene-level expansion in the blueprint target chapters, builds as PDF, and passes readback checks. |
| Veto diagnostics | No meaningful body delta from V5; raw artifact IDs substitute for story; appendices become filler; V6 claims total corpus reading; scientific/product overclaims; PDF build failure; rendered text missing. |
| Explanatory diagnostics | Source line delta, chapter expansion map, scene-dossier coverage in prose, readback persona notes, PDF page count. |
| Not concluded even if pass | Total 37k-file reading, final BGS truth, exact full-paper replication, exact Appendix I--L same-object replication, exact OBC structural validation, posterior convergence, or audit-replicate product readiness. |
| Preserving artifact | `full_corpus_history/phase18_result.md` plus V6 TeX/PDF/text and rendered readback review. |

## Forbidden Claims And Actions

- Do not claim the agent has read every BGS artifact line by line.
- Do not claim Phase 18 completes the future automatic audit-replicate tool.
- Do not claim V6 is the final BGS scientific report.
- Do not edit BGS source YAML, source data, model files, or pydsge source in
  this history-writing phase.
- Do not use raw ledgers, tables, or file lists as page filler.
- Do not treat a successful PDF build as document acceptance.

## Exact Next-Phase Handoff Conditions

Phase 18 hands off only when:

1. V6 TeX, PDF, and text extract exist.
2. The readback review records what improved and what remains weak.
3. The result note states whether V6 passes, passes with limits, or blocks.
4. If V6 still feels piecemeal, the result identifies the next named rewrite
   frontier rather than calling the overall goal complete.

## Stop Conditions

Valid stops:

- V6 is built and read back, with Phase 18 result written.
- A genuine decision boundary appears that affects publication, source claims,
  product policy, or permissions.
- The declared execution budget frontier is reached, with exact state and
  next safe frontier preserved.

Invalid stops:

- The subplan exists.
- One chapter was expanded.
- The PDF built once.
- A local readback check passed while other required checks remain.
- The next safe action is known and does not cross a forbidden boundary.

## Skeptical Plan Audit

Verdict:

```text
PHASE18_PLAN_AUDIT_PASS_WITH_READER_DELTA_GATE
```

The wrong baseline risk is controlled by using V5 as the baseline and Phase
17 accepted scene dossiers as the only expansion substrate. The proxy-metric
risk is controlled by making source-line count and page count explanatory only,
while the primary criterion is reader-facing scene-level body delta plus
rendered readback. The stale-context risk is controlled by revalidating mission
control and reading the Phase 17 result, audit, and blueprint before execution.
The artifact-padding risk is controlled by keeping raw ledgers and scene IDs in
sidecars. The stop-condition risk is controlled by marking plan creation, one
chapter expansion, and PDF build as invalid stops.

Execution may proceed.
