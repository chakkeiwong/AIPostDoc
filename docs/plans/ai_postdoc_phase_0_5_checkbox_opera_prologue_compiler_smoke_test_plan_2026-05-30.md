# AI-PostDoc Phase 0.5 Checkbox Opera Prologue Compiler Smoke Test Plan

Date: 2026-05-30

Status: execution plan for controlled retry

Controlling Decision Kernel record:

```text
docs/plans/ai_postdoc_phase_0_5_checkbox_opera_prologue_compiler_smoke_test_decision_plan_2026-05-30.json
```

## Objective

Run the repaired AI-PostDoc master-program front end on the Checkbox Opera lesson:

```text
selected narrative prototype
-> Phase 0 objective lock
-> Phase 0.5 prologue draft
-> reader contract
-> body architecture
-> trace/evidence demotion map
-> Prologue-to-Body Consistency Gate
-> blind fresh-reader review
```

This is a smoke test of the document-generation controller, not a full proposal rewrite.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the repaired master-program front end turn the Checkbox Opera narrative into a prologue-governed product document architecture a fresh reader can understand? |
| baseline/comparator | Old v6 proposal: useful plain first chapter, but support-evidence chapter returned too much internal trace detail to the reader path. |
| primary pass criterion | A fresh-reader review can state what the Workbench is, who it is for, what decision the package supports, why the old document failed, and what the next artifact should be. |
| veto diagnostics | Veto if the package claims product/proposal/thesis progress, uses internal vocabulary before translation, hides behind prior acceptance labels, places raw trace tables in the main reader path, or treats planned body architecture as actual body acceptance. |
| explanatory diagnostics | Reviewer comments on tone, length, section order, and naming are explanatory unless they block fresh-reader understanding. |
| non-conclusions | No BGS correctness, product proposal acceptance, implementation readiness, production readiness, thesis progress, product-capability acceptance, or monograph completion. |
| preserved artifact | Dated Phase 0.5 package, review prompt, review result, and this plan. |

## Skeptical Plan Audit

| risk | audit verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | baseline is the old v6 product proposal body plus Checkbox Opera narrative source |
| proxy metric as promotion | PASS | fresh-reader clarity can pass only the smoke test, not product/proposal acceptance |
| missing stop condition | PASS | stop after package, validation, blind review, and named next frontier |
| unfair comparison | PASS | compare against the old formal body only for clarity failure diagnosis, not to claim superiority |
| hidden assumption | PASS with control | assumes Checkbox Opera has a product-relevant section; selected line anchors are recorded |
| stale context | PASS | uses the 2026-05-30 Phase 0.5 master-program patch |
| artifacts would not answer question | PASS | package contains every required Phase 0.5 output plus a blind fresh-reader review |

The plan survives audit because it tests the repaired control flow before any full document rewrite.

## Planned Artifacts

```text
docs/AIpostdoc/design/phase_0_5_checkbox_opera_prologue_compiler_2026_05_30/phase_0_5_checkbox_opera_prologue_compiler_package.md
docs/AIpostdoc/reviews/phase_0_5_checkbox_opera_prologue_compiler_2026_05_30/blind_fresh_reader_review_prompt.md
docs/AIpostdoc/reviews/phase_0_5_checkbox_opera_prologue_compiler_2026_05_30/blind_fresh_reader_claude_review.md
```

## Review Budget

Maximum Claude review rounds: 2.

Review target:

```text
phase_0_5_blind_fresh_reader_understanding_probe
```

Stop conditions:

- `ACCEPT` for fresh-reader understanding only;
- `REJECT` after round 2 with no safe same-turn repair;
- review infrastructure unavailable after retry, recorded as `review_pending`.

## Non-Claims

This smoke test does not claim:

- BGS correctness;
- product proposal acceptance;
- implementation readiness;
- production readiness;
- thesis progress;
- AI-PostDoc product-capability acceptance;
- monograph completion.
