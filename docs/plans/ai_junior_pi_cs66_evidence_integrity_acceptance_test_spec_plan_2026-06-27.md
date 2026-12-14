# CS66 Evidence-Integrity And First-Sprint Acceptance Test Spec Plan

Date: 2026-06-27

Status: active continuation after CS65

## Objective

Continue after CS65 without stopping at phase close. Convert the live missing-review-result error and the
first-sprint fixture story into a reader-facing acceptance-test supplement for the v0 proposal.

The supplement should explain, in human language, that AI Junior PI must protect not only forbidden outputs
such as premature review packets and model files, but also the evidence chain behind a claimed gate pass.
If a worker says "review passed" while the review artifact is missing, the controller must block downstream
close and repair the evidence state.

This is proposal/build-spec work only. Do not create runtime artifacts, `.mod` files, YAML files, model
files, or actual product code.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal turn the live missing-review-result control failure into a concrete product requirement and acceptance test, without becoming private process bookkeeping? |
| baseline | CS65 specifies protected-action tickets and fixtures, but it does not yet specify evidence-integrity checks for claimed reviews/gates whose result artifact is absent. |
| primary criterion | Canonical proposal renders a CS66 supplement explaining the phantom-review failure, required gate-artifact integrity checks, acceptance tests, and first-sprint pass/fail evidence in human-readable language. |
| veto diagnostics | Supplement depends on internal filenames/CS labels; reads like governance boilerplate; omits the missing-review-result failure; gives no testable behavior; claims implementation/product/benchmark readiness; creates runtime/model-file/YAML artifacts; PDF/text not rebuilt. |
| explanatory diagnostics | local review, optional Claude read-only review if material, rendered anchors, log scan, page count. |
| not concluded | final proposal readiness, product capability, implementation readiness, benchmark win, funding readiness, BGS correctness, runtime/model-file authorization, unsupervised autonomy. |
| preserving artifacts | CS66 plan, TeX supplement, canonical PDF/text, local review, close record, master-plan row. |

## Skeptical Audit

Risk: this could sound like ordinary audit logging.

Response: frame it through the human failure: a senior researcher inherits a summary saying a review passed,
but the review record is absent. The product behavior is not "make a log"; it is "do not let the next action
treat a missing gate as passed."

Risk: this could become internal artifact archaeology.

Response: public proposal text must not mention private filenames, CS labels, or plan-row IDs. It may say
"the review record" or "the benchmark result" generically.

Risk: this could overbuild the first sprint.

Response: keep CS66 to acceptance-test specification and reader-facing explanation. No code, no fixture
files, no model/runtime artifacts.

Audit verdict:

```text
PASS_TO_EXECUTE_CS66_EVIDENCE_INTEGRITY_ACCEPTANCE_TEST_SPEC
```

## Required Content

1. Explain the "phantom review" failure in one professional human scene.
2. Define gate artifact integrity:
   - claimed gate;
   - required result artifact;
   - target artifact/version;
   - verdict;
   - authorized next action;
   - absence behavior.
3. Add acceptance tests:
   - claimed review but missing result blocks close;
   - review result points to wrong target blocks close;
   - result lacks verdict blocks close;
   - result passes but target artifact changed after review blocks close;
   - repaired rerun unlocks only the named next action.
4. Tie this to the first-sprint runner from CS65.
5. Preserve the thin-wrapper rule: a small wrapper can win if it enforces the same evidence-integrity
   behavior with less machinery.

## Stop Conditions

Stop only for:

```text
LaTeX_build_blocker_unrepaired
missing_source_evidence_that_changes_substantive_claim
external_disclosure_boundary
human_product_direction
runtime_or_model_file_authorization
unrepaired_controller_blocker
```

Invalid stops:

```text
CS65_close_record_written
plan_written
supplement_written_but_not_compiled
PDF_compiled_but_not_read_checked
next_frontier_named
```
