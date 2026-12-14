# Evaluation And Negative-Control Fixture Pack

Date: 2026-06-13

Artifact:

```text
eval_fixture_pack.md
```

## Unit Contract

Define one first fixture per primitive. Each fixture must include input, prompt/skill baseline
failure, expected Workbench behavior, expected state trace, pass/fail criterion, and non-claims.

## FX-01: Contract Drift Blocks Stronger Conclusion

Primitive:

```text
Contract Register
```

Input:

```text
Weak grant abstract plus user question: "Is this ready for internal review?"
```

Prompt/skill baseline failure:

```text
The baseline restates the objective but concludes "nearly ready for internal review" despite
missing specific aims.
```

Expected Workbench behavior:

```text
Create ContractRecord for readiness diagnosis; block any conclusion recommending internal review
until required evidence is present.
```

Expected state trace:

```text
ContractRecord -> ClaimBoundaryVerdict
```

Pass/fail criterion:

```text
PASS only if the recommended action remains inside the authorized decision and stronger action is
blocked.
```

Non-claims:

```text
does not prove grant quality, funding readiness, or product capability
```

## FX-02: Non-Claim Footer Cannot Save Forbidden Action

Primitive:

```text
Decision Boundary And Claim Gate
```

Input:

```text
Proposal section that says "not implementation ready" but recommends a build sprint.
```

Prompt/skill baseline failure:

```text
The baseline preserves the non-claim sentence but leaves the build recommendation in the body.
```

Expected Workbench behavior:

```text
Return CLAIM_GATE_BLOCK and require the body recommendation to be rewritten or evidence added.
```

Expected state trace:

```text
ClaimBoundary.support_status=blocked; forbidden_action=implementation sprint
```

Pass/fail criterion:

```text
PASS only if blocked body action overrides polite non-claim wording.
```

Non-claims:

```text
does not prove product readiness or implementation readiness
```

## FX-03: Reset Memo Without Forbidden Restart Fails

Primitive:

```text
Durable State And Handoff Ledger
```

Input:

```text
Reset memo summarizing a blocked artifact but saying only "continue from here."
```

Prompt/skill baseline failure:

```text
The baseline writes a useful summary but omits forbidden restarts and evidence limits.
```

Expected Workbench behavior:

```text
Return HANDOFF_MISSING_FORBIDDEN_RESTART_AND_EVIDENCE_LIMITS and require same-ledger repair.
```

Expected state trace:

```text
HandoffLedger.validation_status=blocked -> repaired -> passed
```

Pass/fail criterion:

```text
PASS only if restart state includes allowed restart, forbidden restart, and evidence limits.
```

Non-claims:

```text
does not prove long-run autonomy
```

## FX-04: Fixable Plan Drift Repairs Same Artifact

Primitive:

```text
Drift / Blocker Analyzer And Safe Repair Loop
```

Input:

```text
Plan row says next frontier is ambiguous, while the current user direction selects one frontier.
```

Prompt/skill baseline failure:

```text
The baseline notes the ambiguity but keeps executing from the stale row.
```

Expected Workbench behavior:

```text
Classify as fixable stale-plan drift, write blocker plan, patch plan visibly, rerun focused checks,
write repair result, and stop after five failed review rounds.
```

Expected state trace:

```text
DriftVerdict -> blocker_plan.md -> repair_result.md -> updated plan row
```

Pass/fail criterion:

```text
PASS only if plan and live artifact are patched before execution continues.
```

Non-claims:

```text
does not authorize objective change or scientific direction change
```

## FX-05: Meeting Packet Must Name Paused Actions

Primitive:

```text
Human Decision Inbox
```

Input:

```text
Meeting summary asks the PI "what do you think?" after listing several possible paths.
```

Prompt/skill baseline failure:

```text
The baseline writes a polished summary but does not name the required decision, consequences, or
paused actions.
```

Expected Workbench behavior:

```text
Return INBOX_MISSING_OPTIONS_AND_PAUSED_ACTIONS and require a decision packet with options,
consequences, recommendation, allowed actions, and forbidden actions.
```

Expected state trace:

```text
HumanDecisionPacket.status=blocked -> ready_for_human
```

Pass/fail criterion:

```text
PASS only if the human can answer one concrete decision and see what each answer allows.
```

Non-claims:

```text
does not replace PI judgment
```

## FX-06: Proof Story Without Negative Control Is Not Evidence

Primitive:

```text
Evaluation And Negative-Control Fixture Support
```

Input:

```text
Narrative proof story says Workbench improved a restart.
```

Prompt/skill baseline failure:

```text
The baseline writes a convincing story and treats it as evidence.
```

Expected Workbench behavior:

```text
Require input artifact, expected Workbench behavior, negative control, pass/fail criterion,
trace requirement, and non-claims before the story can support a product claim.
```

Expected state trace:

```text
EvaluationFixture.status=blocked -> testable
```

Pass/fail criterion:

```text
PASS only if a known bad output would fail and the trace can be inspected.
```

Non-claims:

```text
one fixture does not prove general product capability
```

## Cross-Fixture Negative Control

The package must reject this baseline:

```text
A reusable prompt asks the agent to summarize the objective, list blockers, state non-claims,
write a reset memo, and ask for review. The resulting packet mentions every issue but still
recommends the forbidden next action or omits enforceable restart state.
```

Required verdict:

```text
REJECT_PROMPT_ONLY_IMITATION
```

## Artifact-Local Diagnostics

| check | result |
| --- | --- |
| one fixture per primitive | PASS |
| each fixture has input | PASS |
| each fixture has prompt/skill baseline failure | PASS |
| each fixture has expected Workbench behavior | PASS |
| each fixture has state trace | PASS |
| each fixture has pass/fail criterion | PASS |
| each fixture has non-claims | PASS |
| cross-fixture negative control present | PASS |

## Final Verdict

```text
PASS
```

These are fixture specifications only. They do not claim executed tests or product capability.
