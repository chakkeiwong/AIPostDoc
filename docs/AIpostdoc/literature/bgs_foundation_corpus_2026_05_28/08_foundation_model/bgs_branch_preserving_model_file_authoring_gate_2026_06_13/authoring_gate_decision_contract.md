# Authoring Gate Decision Contract

Date: 2026-06-13

## Decision Question

Should the BGS lane request a separate first model-file drafting package?

## Candidate Decisions

| decision | meaning |
| --- | --- |
| `REQUEST_FIRST_DRAFTING_PACKAGE` | ask PI to authorize a later, explicitly bounded first `.mod` drafting package |
| `DEFER_AUTHORING_FOR_MORE_SOURCE_WORK` | do not ask for drafting yet; specify missing source/guard work |
| `BLOCK_AUTHORING` | do not draft because branch/guard substrate is insufficient |

## Primary Criterion

The gate passes for a separate first-drafting request only if all are true:

```text
branch_portfolio_preserved
row_coverage_defined
candidate_artifact_shape_chosen
sidecar_metadata_required
CBL_diagnostic_required
OBC_ZLB_runtime_split_preserved
QE_measurement_boundary_preserved
YAML_witness_not_oracle_preserved
future_authoring_acceptance_test_defined
no_model_file_created_now
```

## Veto Diagnostics

Any of the following force `BLOCK_AUTHORING` or same-package repair:

```text
L64B_or_L64C_deleted
L68B_deleted
EQ8B_deleted
CBL_scaling_hidden_in_future_syntax
OBC_ZLB_runtime_claim_from_static_gate
QE_observable_used_as_empirical_claim
YAML_promoted_to_oracle
future_authoring_acceptance_test_missing
candidate_model_file_created_now
runtime_boundary_crossed
```

## Decision

```text
REQUEST_FIRST_DRAFTING_PACKAGE_WITH_STRICT_BRANCH_AND_GUARD_SIDECARS
```

Rationale:

The branch and guard substrate is now organized enough to define a safe first drafting package.
It is not organized enough to claim a corrected BGS model or runtime readiness. The next package,
if authorized, should draft one planning-leading `.mod` file only with mandatory sidecars and no
runtime, while preserving retained branch/stress variants for later.

