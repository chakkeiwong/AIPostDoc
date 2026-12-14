# Automatic Phase-Handoff Subplan Template

Subplan ID:

Master row / authorized frontier:

Phase objective:

Status:

```text
draft | execution | closed_pass | closed_blocked
```

## Entry Conditions

| entry condition | source artifact / close record | required state | present? |
| --- | --- | --- | --- |
| | | | |

## Required Artifacts

| artifact | path | required before close? | role in next phase |
| --- | --- | --- | --- |
| | | | |

## Decision Inputs For Next Phase

| decision input | why the next phase needs it | produced by this phase? | artifact/source |
| --- | --- | --- | --- |
| | | | |

## Evidence Contract

| field | contract |
| --- | --- |
| question | |
| baseline/comparator | |
| primary criterion | |
| veto diagnostics | |
| explanatory diagnostics | |
| not concluded | |

## Required Checks / Tests / Reviews

| check | command or review target | pass condition | phase-blocking? |
| --- | --- | --- | --- |
| | | | |

## Forbidden Claims / Actions

```text
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_PRODUCTION_READINESS_CLAIM
NO_FUNDING_READY_CLAIM
NO_PANEL_READY_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_RUNTIME_OR_MODEL_FILE_AUTHORIZATION
NO_MOD_OR_YAML_AUTHORIZATION
NO_UNSUPERVISED_AUTONOMY_CLAIM
```

Add or remove boundaries only when the master program explicitly permits it.

## Next-Phase Handoff Contract

The previous phase must produce all rows required by the next phase. If a row is missing, this
phase cannot close as ready for automatic continuation.

| next-phase entry condition | produced by this phase? | artifact path | verifier/check |
| --- | --- | --- | --- |
| | | | |

Decision inputs handed forward:

| next-phase decision input | produced by this phase? | artifact/source | verifier/check |
| --- | --- | --- | --- |
| | | | |

## Next Subplan Draft / Refresh

Next subplan path:

Next subplan must state:

```text
phase objective
entry conditions inherited from this phase
required artifacts
required checks/tests/reviews
evidence contract
forbidden claims/actions
exact next-phase handoff conditions
stop conditions
```

## Next-Subplan Review Loop

Reviewer:

```text
local_only | Claude_read_only | colleague | not_required_with_reason
```

Review question:

```text
Is the next subplan consistent, correct, feasible, artifact-complete, boundary-safe, and capable of
being executed without re-discovering the previous phase?
```

Maximum rounds:

```text
5
```

| round | reviewer | verdict | repair applied | rerun checks | close status |
| --- | --- | --- | --- | --- |
| | | | | | |

If review finds a fixable problem, patch the same subplan visibly and rerun focused checks. Do not
create a parallel subplan unless the existing subplan is explicitly superseded and closed.

## Stop Conditions

```text
human_direction_required
permission_blocker
privacy_or_external_disclosure_blocker
runtime_or_model_file_authorization_required
missing_source_evidence
handoff_contract_missing
previous_phase_failed_to_produce_next_phase_entry_conditions
next_subplan_review_failed_after_five_rounds
```

## Result / Close

Verdict:

```text
PASS_PHASE_HANDOFF_READY
PASS_WITH_LIMITS_PHASE_HANDOFF_READY
BLOCK_PHASE_HANDOFF_REPAIR_REQUIRED
TRUE_BLOCKER_HUMAN_DIRECTION_REQUIRED
```

Close record path:

Authorized next frontier:

Non-claims:
