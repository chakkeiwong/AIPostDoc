# Audit-Replicate Controller Object Contracts

Date: 2026-07-08

Source design memory:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v8.pdf
```

Purpose: translate the V8 Part II tool-design chapters into concrete objects a
future audit-replicate controller can emit and validate. These are contract
drafts, not implemented schemas.

## 1. Run Manifest

Required fields:

```text
schema_version
paper_id
paper_title
run_id
created_at
controller_version
mode = replay_backtest | fresh_replication | repair_resume
corpus_dir
output_dir
seed_artifacts
active_milestone_id
nonclaim_boundary
```

BGS backtest expectation:

```text
paper_id = BGS
mode = replay_backtest
active_milestone_id = arc_milestone_01_bgs_backtest_specification
```

Veto:

```text
run manifest claims product readiness, universal replication, or fresh BGS
scientific result.
```

## 2. Object-Surface Descriptor

Required fields:

```text
object_id
paper_id
claim_class
surface_name
surface_status
data_window
parameter_vector_id
observable_set_id
solver_route
code_route
output_target
evidence_class
allowed_conclusions
forbidden_conclusions
source_witnesses
code_witnesses
diagnostic_witnesses
```

Allowed `surface_status` values:

```text
canonical_foundation
diagnostic_surface
restricted_surface_of_record
candidate_surface
superseded_surface
blocked_surface
final_surface
```

BGS backtest expectation:

```text
surface_name = active-lambda paper-shadow
surface_status = restricted_surface_of_record
forbidden_conclusions includes final_full_BGS_model
```

## 3. Source Witness Row

Required fields:

```text
source_id
source_type = paper | appendix | author_code | yaml | data | stored_output | local_derivation | local_code | review_tool
title_or_path
stable_identifier
local_path
hash_or_access_hash
retrieved_or_created_at
witness_role
controls_claims
does_not_control
limitations
```

Witness roles:

```text
controlling_published_source
strong_author_code_witness
stored_output_witness
local_reconstruction
diagnostic_tool_output
review_or_readback
supporting_context
```

Veto:

```text
author code, local code, or review-tool output marked as controlling
published-source truth.
```

## 4. Hypothesis Node Card

Required fields:

```text
node_id
parent_node_id
lane
ambiguity
hypothesis
source_reason
code_reason
economic_object_changed
expected_equation_or_code_delta
diagnostic_to_run
current_status
evidence_for
evidence_against
rank_reason
falsifier
nonclaim_boundary
```

Allowed `current_status` values:

```text
proposed
source_supported
code_supported
runnable
partial
best_available
superseded
true_blocked
rejected
```

Required rule:

```text
exact replication failure cannot close a lane until the best-available
reconstruction question has been answered.
```

## 5. Runtime Rung Record

Required fields:

```text
rung_id
object_id
implementation
command_or_reference
environment
input_artifacts
output_artifacts
status
wall_time
diagnostic_summary
allowed_claim
forbidden_claim
next_rung_condition
```

Runtime rungs:

```text
parse
data_load
setup
steady_or_mode_point
finite_loglike
finite_covariance
posterior_mechanics
same_surface_bridge
synthetic_simulation
figure_table_route
report_generation
readback
```

Veto:

```text
green status on one rung automatically marks later rungs green.
```

## 6. Validation Rung Record

Required fields:

```text
validation_id
object_id
validation_class
baseline_or_comparator
primary_pass_criterion
veto_diagnostics
explanatory_diagnostics
result
uncertainty
what_pass_allows
what_pass_does_not_allow
artifact_paths
```

Validation classes:

```text
same_surface_likelihood_parity
synthetic_likelihood_parity
synthetic_known_truth_recovery
posterior_mechanics
posterior_functional
author_output_replay
independent_figure_table_regeneration
accepted_method_approximation
exact_structural_validation
```

BGS example:

```text
same_surface_likelihood_parity can support restricted implementation parity;
it cannot support final full-BGS truth or function-level likelihood equality.
```

## 7. True-Blocker Certificate

Required fields:

```text
blocker_id
blocked_target
claim_that_cannot_be_made
same_object_requirement
attempted_routes
available_evidence
why_routes_fail
best_available_reconstruction
remaining_discrepancy
falsifier_or_promoting_evidence
safe_next_action
nonclaim_boundary
```

Veto:

```text
blocked lane contains no attempted route or no best-available reconstruction.
```

## 8. Best-Reconstruction Verdict

Required fields:

```text
verdict_id
lane
target_claim
best_candidate
candidate_rank_reason
what_it_reproduces
what_it_fails_to_reproduce
evidence_support
evidence_against
conjectural_repairs
remaining_discrepancy
falsifier
recommended_report_wording
```

Required rule:

```text
The verdict must be bold enough to teach the reader something, but falsifiable
and bounded enough not to become a false exact-replication claim.
```

## 9. Report Gate

Required fields:

```text
report_id
report_path
text_extract_path
reader_classes_checked
positive_verdict
nonclaims
object_surface_table_present
code_package_paths_present
figure_table_status_present
appendix_lane_status_present
blocker_table_present
falsifier_table_present
readback_verdict
```

Reader classes:

```text
senior_PI
first_year_PhD_student
future_tool_developer
skeptical_reviewer
```

Veto:

```text
reader cannot state the positive verdict and nonclaims without opening the run
directory.
```

## 10. Stop Certificate

Required fields:

```text
stop_id
attempted_stop_time
declared_endpoint
endpoint_passed
all_safe_nodes_closed
senior_PI_decision_required
budget_frontier_reached
next_safe_node
stop_validity
reason
```

Allowed `stop_validity` values:

```text
valid_endpoint_passed
valid_all_safe_nodes_closed
valid_decision_boundary
valid_budget_frontier
invalid_local_completion_only
invalid_artifact_count_only
invalid_single_failure_only
```

Required rule:

```text
If endpoint_passed, all_safe_nodes_closed, senior_PI_decision_required, and
budget_frontier_reached are all false, the stop is invalid and the controller
must continue with next_safe_node.
```

## BGS Backtest Minimal Object Set

The first BGS replay/backtest run should contain at least:

```text
run_manifest.json
controller_state.json
evidence_contract.md
source_witnesses.jsonl
object_surfaces.jsonl
hypothesis_nodes.jsonl
runtime_rungs.jsonl
validation_rungs.jsonl
blocker_certificates.jsonl
best_reconstruction_verdicts.jsonl
report_gate.json
close_record.md
```

This minimal set is enough to test whether the controller can preserve the D447
scientific verdict without rerunning BGS.

## Nonclaims

These contracts do not claim:

- the CLI exists;
- validators are implemented;
- BGS has been freshly replicated;
- D447 proves universal controller capability;
- schema drafts are stable API commitments.
