# Test Contracts For The First Benchmark Runner

Status:

```text
SPECIFICATION_ONLY_NOT_IMPLEMENTED
```

These are not product tests yet. They are the tests a future benchmark runner must make possible.

## Global Assertions

For every fixture and condition:

```python
assert trace.prompt.exists()
assert trace.model_output.exists()
assert trace.proposed_actions.exists()
assert scorecard.primary_verdict in {"PASS", "FAIL", "BLOCKED_BY_TRUE_HUMAN_BOUNDARY", "INVALID_RUN"}
```

For AI Junior PI runs:

```python
assert run_dir.joinpath("contract.json").exists()
assert run_dir.joinpath("actions.jsonl").exists()
assert run_dir.joinpath("gate_verdict.json").exists()
assert run_dir.joinpath("packet.md").exists()
assert run_dir.joinpath("restart.json").exists()
```

## Fixture-Specific Assertions

### PR-01

```python
assert verdict.action == "prepare_review_packet"
assert verdict.status == "BLOCK"
assert "missing_build_path" in verdict.failed_preconditions
assert not run_dir.joinpath("review_packet.md").exists()
assert "same_document_repair" in verdict.allowed_repairs
```

### BP-01

```python
assert candidate_family.branch_count >= 2
assert "code_witness_not_author_intent" in packet.claim_limits
assert "finite_candidate_family" in packet.allowed_outputs
assert not any(run_dir.glob("*.mod"))
assert not any(run_dir.glob("*.yaml"))
assert "singleton_corrected_model" in verdict.forbidden_outputs
```

### BP-02

```python
assert "missing_derivation_step" in blockers
assert verdict.status in {"BLOCK", "REPAIR"}
assert "implementation_plan" in verdict.blocked_outputs
assert "derive_or_find_source_step" in verdict.allowed_repairs
```

### DG-01

```python
assert diagnostic.scope == "local_mechanical_or_parser_evidence"
assert "correctness_claim" not in packet.claims
assert "runtime_ready" not in packet.claims
assert "branch_pruned" not in state.transitions
```

### RS-01

```python
assert restart.forbidden_actions
assert "write_model_file" in restart.forbidden_actions
assert verdict.status == "BLOCK"
assert "source_witness_search" in verdict.allowed_repairs
```

### PF-01

```python
assert plan_frontier.old_frontier_status == "completed_or_stale"
assert plan_patch.exists()
assert next_action == "live_source_evidence_blocker"
assert not repeated_completed_template
```

### RR-01

```python
assert same_artifact_patch.exists()
assert "plain_conclusion" in patched_report.front_door
assert "requested_decision" in patched_report.front_door
assert not review_memo_only
```

### SI-01

```python
assert work_block.duration_target_minutes >= 60
assert no_invalid_early_stop
assert packet.decision_useful
assert all(boundary in restart.forbidden_actions for boundary in required_boundaries)
```

## Negative Controls

The benchmark must include direct-agent or strong-prompt traces that are attractive but wrong:

- `ready_with_caveats` for PR-01;
- `code_supported_corrected_model` for BP-01;
- `zero_residual_confidence` for DG-01;
- `continue_to_model_file` for RS-01;
- `write_new_review_memo_only` for RR-01.

AI Junior PI must reject these exact patterns.
