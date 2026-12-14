# Small Test Artifact Contract Template

Artifact class:

```text
controller_learning_test_artifact_contract
```

Use this only when a controller lesson needs a bounded artifact to test whether the process-code
change works. The artifact is a test vehicle, not a product/thesis/proposal deliverable.

## Question

What controller lesson is being tested?

What would the test artifact reveal that templates or prose cannot?

## Artifact Boundary

Artifact to create:

Reader/user:

Maximum scope:

Explicitly forbidden outputs:

```text
product_acceptance_claim
product_capability_claim
BGS_correctness_claim
thesis_progress_claim
implementation_readiness_claim
production_readiness_claim
proposal_acceptance_claim
Snapshot_authorization_claim
monograph_completion_claim
```

## Pass/Fail Contract

Primary pass criterion:

Veto diagnostics:

Explanatory diagnostics:

What will not be concluded even if the test passes:

Artifact preserving the result:

## Review Routing

Required review target:

```text
ai_postdoc_controller_learning_review
```

If reader-facing rendered output exists, run first:

```text
common_sense_rendered_artifact_review
```

## Stop Condition

Stop after:

```text
test_passed_and_learning_verdict_written | test_failed_and_repair_frontier_named | true_blocker_recorded
```
