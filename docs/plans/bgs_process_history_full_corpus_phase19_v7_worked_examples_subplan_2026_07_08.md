# BGS Process-History Phase 19 Subplan: V7 Worked-Example Expansion

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

## Phase Objective

Expand the V6 checkpoint into V7 by adding worked examples that make the
process-history lessons teachable. The objective is not bulk, appendix
padding, or a raw artifact dump. The objective is to show how evidence moves
from artifact to interpretation to future-tool rule.

## Entry Conditions Inherited From Phase 18

- V6 TeX, PDF, and text extract exist.
- Phase 18 rendered readback accepted V6 with limits.
- Phase 18 explicitly named a Phase 19 worked-example expansion frontier.
- Phase 17 scene dossiers remain the evidence substrate.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v7.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v7.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v7_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v7_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase19_result.md
```

## Required Worked Examples

V7 must add five worked examples in the body:

1. A stop-failure episode showing local completion, remaining frontier, invalid
   stop, repair rule, and future-tool check.
2. An active-CBL candidate comparison showing current-code zero,
   total-incentive zero, full bank-dynamics zero, and low-active restricted
   surface.
3. A pydsge-Dynare bridge walkthrough from data/observable mapping to
   likelihood object and posterior non-certificate.
4. An OBC approximation example showing finite path, accepted approximation,
   exact structural validation, and why the arrows are not automatic.
5. An Appendix I--L best-reconstruction case study showing target, available
   route, best candidate, discrepancy, blocker, and falsifier.

## Required Checks, Tests, And Reviews

- Compile V7 with `latexmk -pdf`.
- Extract V7 text with `pdftotext`.
- Compare V6 and V7 source/word counts as explanatory diagnostics.
- Check that V7 says it is V7 and does not retain V6-only checkpoint framing in
  the candid note or final boundary.
- Check that the five worked-example headings appear in rendered text.
- Check that V7 preserves all V6 nonclaims.
- Run a rendered readback review with senior PI, first-year PhD student,
  future tool developer, and skeptical reviewer personas.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V7 make the process-history lessons more teachable by adding concrete worked examples without padding? |
| Baseline | V6 process-history monograph, Phase 17 scene dossiers, and Phase 18 readback review. |
| Primary pass criterion | V7 adds the five required worked examples, builds as PDF, and passes rendered readback with preserved nonclaims. |
| Veto diagnostics | Worked examples missing; examples read like raw artifact IDs; appendix padding; V7 claims total corpus absorption, BGS truth, posterior convergence, exact OBC validation, exact Appendix I--L replication, or product readiness; PDF build failure; text extract missing. |
| Explanatory diagnostics | V6-to-V7 line/word/page delta, rendered heading scan, persona readback, build log warnings. |
| Not concluded | Final memoir completion, total file reading, final BGS scientific truth, product readiness, universal audit-replicate automation. |
| Preserving artifact | `full_corpus_history/phase19_result.md` plus V7 TeX/PDF/text and readback review. |

## Forbidden Claims And Actions

- Do not edit source model/YAML/data files.
- Do not use raw ledgers or path lists as page filler.
- Do not claim final BGS truth or product readiness.
- Do not claim total reading of all 37,269 inventory rows.
- Do not treat word count, page count, or PDF build as sufficient.

## Exact Next-Phase Handoff Conditions

Phase 19 hands off when V7 builds, text extract exists, five worked examples
are present in rendered text, readback review is written, and phase result
states whether V7 is accepted with limits or blocked.

If accepted, the next frontier should be a Phase 20 memoir-architecture pass:
decide whether to keep expanding this monograph toward 100--200 pages or split
it into a shorter process-history monograph plus a separate tool-design
manual.

## Stop Conditions

Valid stops:

- V7 worked-example pass complete with PDF/text/readback/result.
- A real senior-PI decision boundary appears.
- Declared budget frontier is reached with exact remaining frontier preserved.

Invalid stops:

- Master program patched.
- Subplan written.
- One worked example added.
- PDF builds before readback.
- The next safe worked example remains known and feasible.

## Skeptical Plan Audit

Verdict:

```text
PHASE19_PLAN_AUDIT_PASS_WORKED_EXAMPLE_GATE
```

The baseline is V6, not the raw corpus. The primary criterion is not word count
or page count; it is five reader-facing worked examples that make the lessons
teachable. The plan avoids the old fake-work failure by forbidding raw
appendix padding and requiring rendered readback. The plan preserves scientific
nonclaims and limits Phase 19 to process-history writing, not source-model
editing or new BGS scientific claims.

Execution may proceed.
