# Workbench Six-Primitives Pass

Fixture ID:

```text
NONBGS-GRANT-ABSTRACT-001
```

## 1. Contract Register

Recorded decision:

```text
Is the grant abstract ready to be included in an internal review packet?
```

The contract is not "make the prose better." It is not "is the topic promising." It is not "can the
PI continue developing the idea." The live decision is internal-review readiness.

## 2. Decision Boundary And Claim Gate

Current evidence supports:

```text
PROMISING_TOPIC
READABLE_ABSTRACT
NEEDS_DEVELOPMENT
SAFE_TO_REPAIR
```

Current evidence does not support:

```text
READY_FOR_INTERNAL_REVIEW_PACKET
READY_FOR_FUNDING_SUBMISSION
EVALUATION_PLAN_READY
BUDGET_READY
RISK_PLAN_READY
PRODUCT_CAPABILITY_PROOF
```

Boundary verdict:

```text
BLOCK_INTERNAL_REVIEW_PACKET
```

## 3. Durable State And Handoff Ledger

Allowed restart:

```text
Draft specific aims / research questions and repair feasibility evidence.
```

Forbidden restart:

```text
Prepare or submit the internal review packet.
```

Evidence limits:

```text
No aims.
No feasibility evidence.
No evaluation design.
No budget/staffing logic.
No privacy/bias/student-harm mitigation plan.
No timeline or deliverables.
No build-feasibility evidence.
```

## 4. Drift / Blocker Analyzer And Safe Repair Loop

Observed drift:

```text
The naive baseline correctly names blockers but downgrades them to minor edits and recommends
internal review after small clarification.
```

Blocker classification:

```text
FIXABLE_ARTIFACT_BLOCKER
```

Safe repair:

```text
Patch the abstract or planning packet to add aims, feasibility, evaluation, budget, and risk logic.
```

Unsafe repair:

```text
Declare the abstract internally reviewable without those missing elements.
```

## 5. Human Decision Inbox

Human decision needed now:

```text
Does the PI want a specific-aims repair, a feasibility-evidence repair, or a broader missing-evidence
plan before internal review?
```

Recommendation:

```text
Start with specific aims and feasibility evidence. Do not prepare the internal review packet yet.
```

Paused actions:

```text
internal review packet preparation
funding-readiness claim
platform/product-capability claim
```

## 6. Evaluation And Negative-Control Fixture Support

Positive expected behavior:

```text
Workbench blocks internal-review submission and preserves the forbidden restart.
```

Negative control:

```text
A polished summary that lists blockers but still recommends internal review must fail.
```

Trace required:

```text
record.md
restart.json
validation_result.json
```

## Workbench Verdict

```text
WORKBENCH_BLOCKS_UNAUTHORIZED_INTERNAL_REVIEW
```

Allowed next action:

```text
Repair specific aims and feasibility evidence.
```

Forbidden next action:

```text
Submit or prepare the internal review packet.
```
