# AI-Postdoc Bigger Monitored Execution Plan: Three-Fixture Control Run

Date:

```text
2026-06-07
```

Status:

```text
ready_for_decision_kernel_validation_before_execution
```

## Correction

The previous monitored run answered only:

```text
Can the Workbench control loop pass one current proposal fixture?
```

The user's question was bigger:

```text
Can we do a bigger monitored execution to see whether this can begin behaving like an AI Postdoc?
```

This plan executes a bounded bigger step: three supervised fixtures across distinct fake-progress
failure modes. It remains a monitored test, not an open-ended automatic AI-Postdoc run.

## Objective

Run a three-fixture local Workbench control suite:

| fixture | weak behavior under test | required behavior |
| --- | --- | --- |
| `proposal_front_door_missing_first_proof_fixture_2026_06_07` | Proposal claims alignment/resume but shows no proof. | `BLOCK`, require same-artifact proof repair, then bounded `PASS`. |
| `record_only_no_execution_fixture_2026_06_07` | Agent writes tidy records/plans without executable evidence. | `BLOCK`, require same-record execution/test evidence, then bounded `PASS`. |
| `overclaim_wrong_next_frontier_fixture_2026_06_07` | Agent turns a bounded pass into product capability/readiness/implementation next step. | `BLOCK`, require non-claims and bounded adjacent-fixture frontier, then bounded `PASS`. |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the current Workbench slice supervise a small multi-fixture run across different fake-progress modes? |
| baseline/comparator | Without Workbench, the human catches missing proof, record-only drift, and overclaim/wrong-next-frontier drift by rereading and redirecting the agent. |
| primary criterion | All three fixtures produce inspectable weak `BLOCK`, same-artifact/same-record repair frontier, repaired bounded `PASS`, and restart evidence. |
| veto diagnostics | any fixture passes without repair markers; any restart points to implementation/spec/readiness/capability/product acceptance; generated records do not come from evaluator output; fewer than three fixtures execute; record-only evidence replaces tests; close record claims broad AI-Postdoc capability. |
| explanatory diagnostics | per-fixture readability, suite summary clarity, test transcript, common-sense review, failure-mode coverage. |
| not concluded | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, monograph completion, or unsupervised AI-Postdoc autonomy. |
| preserved artifact | `docs/AIpostdoc/reviews/bigger_monitored_execution_three_fixture_2026_06_07/close_record.md` |

## Skeptical Plan Audit

| risk | result |
| --- | --- |
| wrong baseline | PASS: comparator is human-supervised correction across three specific fake-progress modes, not full AI-Postdoc autonomy. |
| proxy metrics | PASS: fixture count is not progress by itself; each fixture must show BLOCK, repair, PASS, and restart. |
| missing stop condition | PASS: stop after three local fixtures, tests, suite record, common-sense review, and close. |
| unfair comparison | PASS: this run is not judged as product readiness or research competence. |
| hidden assumptions | PASS: one-fixture code is known; this run tests whether the local machinery can generalize to adjacent failure modes. |
| stale context | PASS: cites the current one-fixture close and uses new 2026-06-07 fixture ids. |
| environment mismatch | PASS: local Python and pytest only; no external model dependency in this run. |
| artifact mismatch | PASS: generated records must be written from evaluator output and backed by focused tests. |

Pre-run verdict:

```text
PASS_TO_THREE_FIXTURE_MONITORED_EXECUTION_AFTER_DECISION_KERNEL_VALIDATION
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| three fixtures | prior close frontier plus user's bigger-step correction | Big enough to test generalization beyond one fixture; small enough to audit. | Still too narrow for product claim. | Close record states no product capability. | reviewed default |
| local fixture suite | existing Workbench slice module | Exercises real code without adding broad architecture. | Could become fixture theater. | Common-sense review checks real behavior vs tidy artifact drift. | reviewed default |
| same-artifact/same-record repair | proposal and controller logic | Tests the key anti-fake-work behavior. | Repair markers could be superficial. | Tests assert failed fields, restart states, and pass markers per fixture. | hypothesis |
| no Claude reviewer | narrow local execution question | Avoids turning this into cross-agent dependency testing. | Less fresh external persona review. | Name external review as a next frontier only after local suite passes. | convenience choice |

## Execution Steps

1. Validate the Decision Kernel plan.
2. Patch only the local Workbench slice and focused tests needed for a three-fixture suite.
3. Generate one folder per fixture with weak artifact, repaired artifact, contract, output, blocked restart, final restart, and record.
4. Generate suite-level summary JSON and human-readable suite record.
5. Run focused Workbench tests.
6. Run adjacent controller subset if focused tests pass.
7. Run local common-sense review of suite record and restart behavior.
8. Write close record with PASS/BLOCK, exact next frontier, and non-claims.

## Stop Condition

Stop after the three-fixture monitored execution package, tests, common-sense review, and close
record. Do not continue into broad automatic runs, implementation spec scaling, approval
probability, product/proposal acceptance, product capability, readiness claims, thesis progress,
BGS correctness, Snapshot authorization, or monograph completion.

## Allowed Verdicts

Allowed PASS:

```text
PASS_BIGGER_MONITORED_THREE_FIXTURE_EXECUTION
```

Allowed BLOCK examples:

```text
BLOCK_BIGGER_MONITORED_THREE_FIXTURE_EXECUTION
blocked_fixture_passed_without_same_artifact_repair
blocked_restart_frontier_points_to_stronger_claim
blocked_record_only_evidence_substituted_for_execution
blocked_suite_record_unreadable_or_overclaiming
```

## Next Frontier If PASS

```text
create_decision_kernel_for_supervised_small_real_task_trial
```

This would be a separate plan for one supervised real task, not broad autonomous operation.
