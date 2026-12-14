# CS66 Evidence-Integrity And First-Sprint Acceptance-Test Close Record

Date: 2026-06-27

Plan:

```text
docs/plans/ai_junior_pi_cs66_evidence_integrity_acceptance_test_spec_plan_2026-06-27.md
```

## Objective

Translate the live missing-review-result failure into a public, human-readable, testable product requirement
inside the v0 proposal. The section should show that AI Junior PI protects not only visible side effects,
but also the evidence chain behind claimed review, benchmark, and gate passes.

## Close Verdict

```text
CS66_EVIDENCE_INTEGRITY_ACCEPTANCE_TEST_SPEC_COMPLETE_WITH_LIMITS
```

This is a phase close only. It is not final proposal readiness, product capability, implementation
readiness, benchmark victory, funding readiness, BGS correctness, runtime/model-file authorization, or
unsupervised autonomy.

## What Changed

The canonical proposal now includes:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs66_evidence_integrity_acceptance_test_spec_2026_06_27.tex
```

The section adds:

- a human-readable "phantom review" scene;
- the product rule that a remembered review pass is not permission unless the saved result exists, matches
  the current target, contains a verdict, records limits, and authorizes the requested next action;
- guard fields for claimed gate, required result, target identity, verdict/limits, authorized next action,
  and absence behavior;
- five acceptance tests for missing result, wrong target, no verdict, substantive post-review edit, and
  repaired rerun with narrow unlock;
- thin-wrapper fairness for evidence-integrity enforcement.

## Claude Review And Repair Loop

Claude bounded read-only review returned:

```text
ACCEPT_WITH_LIMITS
```

with no must-fixes. Claude recommended:

- make the first observable product behavior more explicit;
- sharpen Test 4's post-review edit trigger;
- add one narrow-unlock example to Test 5.

Codex applied all three same-artifact repairs and rebuilt the canonical PDF/text.

Review result:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs66_evidence_integrity_claude_review_result_2026_06_27.md
```

Local review:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs66_evidence_integrity_local_review_2026_06_27.md
```

## Verification Summary

Commands passed:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
```

Focused checks:

- PDF page count: 136.
- Rendered text contains `Evidence-Integrity Acceptance Tests`.
- Rendered text contains `if the saved review result is missing or mismatched`.
- Rendered text contains `substantive post-review edit`.
- Rendered text contains the narrow-unlock example for same-document repair and focused review.
- Rendered text contains `thin wrapper is allowed to win`.
- Final log scan found only the package-identification line for `rerunfilecheck`; no fatal error,
  undefined reference, citation warning, overfull box, or underfull box was found.

## Remaining Limits

1. CS66 is proposal/build-spec work, not code.
2. Evidence-integrity tests are prose specifications, not executable fixtures.
3. The added technical layers make a whole-document reader-risk pass more important: the proposal may now be
   stronger technically but heavier emotionally.
4. No final proposal or funding readiness follows from this close.

## Next Frontier

The safe next frontier is:

```text
CS67_WHOLE_DOCUMENT_READER_PULL_AND_MECHANISM_OVERLOAD_PASS
```

Purpose:

- reread the 136-page rendered proposal as a first-time senior academic/industrial reviewer;
- identify places where the late build/evidence-integrity layers make the proposal feel mechanical,
  defensive, or hard to keep reading;
- patch only reader-facing sections where the reader's purpose, emotional pull, or implementation
  visualization is weakened by mechanism overload.

Invalid stops:

```text
CS66_close_record_written
PDF_compiled
Claude_accept_with_limits
next_frontier_named
```
