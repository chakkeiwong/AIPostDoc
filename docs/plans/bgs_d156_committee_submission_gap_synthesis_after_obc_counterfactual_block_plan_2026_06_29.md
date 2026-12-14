# BGS D156 Committee Submission Gap Synthesis After OBC Counterfactual Block Plan

Date: 2026-06-29

## Objective

Synthesize D153-D155 into a committee-submission gap statement that a senior PI
can read without reconstructing the debugging trail.

The goal is not another runtime branch. The goal is to preserve the narrowed
scientific state:

- B16 pydsge setup/extraction/counterfactual runtime is runnable locally.
- Official cumulative counterfactual paths are finite under author-style
  pydsge `simulate`.
- Official cumulative counterfactual effect-size claims remain blocked because
  pydsge reports OBC no-exact-solution flags and D155 shows the approximation
  materiality can be large.

## Evidence Contract

Question: What exactly remains before a committee-submission report can claim a
final BGS code/report result?

Baseline evidence:

- D153 OBC flag localization;
- D154 source-method decision;
- D155 forced closest-regime approximation-materiality diagnostic;
- prior runnable pydsge B16 path from D150-D152.

Primary criterion:

- produce a concise senior-PI-readable remaining-gap report with code paths,
  exact blockers, allowed claims, forbidden claims, and next executable goal.

Veto diagnostics:

- do not call the project complete;
- do not claim final BGS counterfactual replication;
- do not claim the paper is wrong;
- do not bury the OBC flag blocker under artifact counts.

Nonclaims:

- no final committee readiness;
- no final effect-size interpretation;
- no source/package/model/data edits.

## Skeptical Plan Audit

Wrong-baseline risk: The synthesis must start from D153-D155, not older failed
pydsge attempts.

Proxy-metric risk: Runnable code is not enough. The scientific blocker is exact
OBC regime validity under official masks.

Artifact-answer mismatch risk: A list of files alone would not answer the PI's
question. The synthesis must state the decision and next action in prose.

Audit verdict:

```text
D156_PLAN_AUDIT_PASS_FOR_COMMITTEE_GAP_SYNTHESIS
```

## Work Order

1. Create a D156 package directory.
2. Write a current-code-and-evidence map.
3. Write a remaining-blockers report for final committee submission.
4. Write a senior-PI readout with the next executable goal.
5. Update the gap ledger without claiming completion.

## Close Criteria

```text
D156_COMMITTEE_SUBMISSION_GAP_SYNTHESIS_COMPLETE_OVERALL_GOAL_NOT_COMPLETE
```
