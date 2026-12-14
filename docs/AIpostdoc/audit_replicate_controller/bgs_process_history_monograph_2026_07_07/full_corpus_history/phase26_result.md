# Phase 26 Result: Protected-Action Authorization Surface

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase26_protected_action_authorization_subplan_2026_07_08.md
```

Lane milestone:

```text
arc_milestone_03_gate_engine
```

## Verdict

```text
PHASE26_COMPLETE_WITH_LIMITS_PROTECTED_ACTION_AUTHORIZATION_SURFACE
```

Phase 26 added a local protected-action and authorization surface to the
audit-replicate controller. A run directory now carries explicit action-policy
records, authorization records, and a command that can answer whether a named
action is currently allowed.

This is control-plane safety evidence only. It does not authorize any fresh BGS
runtime, web retrieval, MCMC, source edit, publication, final scientific claim,
or product-readiness claim.

## Artifacts Written Or Patched

```text
docs/plans/bgs_process_history_full_corpus_phase26_protected_action_authorization_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase26_result.md
```

Run-directory artifacts:

```text
protected_actions.json
authorization_records.jsonl
```

## New Command Surface

```text
dynaremcp audit-replicate protected-actions <run_dir>
dynaremcp audit-replicate check-action <run_dir> --action <action_id>
```

The protected-action surface currently distinguishes:

- safe local control actions, such as validation, status inspection, resume
  inspection, replay-map refresh, phase-template refresh, and protected-action
  refresh;
- protected actions requiring explicit authorization, including public
  retrieval, pydsge runtime, Dynare runtime, broad MCMC, source YAML/data/model
  edits, external disclosure, publication or committee submission, final
  scientific-truth claims, and product-readiness claims.

## Checks Run

Focused tests:

```text
python3 -m pytest tests/test_audit_replicate_cli.py
```

Result:

```text
11 passed
```

Compile check:

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
```

Result:

```text
passed
```

Real D447 seed smoke:

```text
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase26_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate protected-actions /tmp/bgs_audit_replicate_phase26_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate check-action /tmp/bgs_audit_replicate_phase26_smoke --action local_validate_run_directory
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate check-action /tmp/bgs_audit_replicate_phase26_smoke --action run_dynare_runtime
```

Result:

```text
init: accepted
protected-actions: accepted
local_validate_run_directory: accepted, gate_reason = allowed_safe_local_action
run_dynare_runtime: blocked, gate_reason = blocked_requires_explicit_authorization:run_dynare_runtime
```

Mission-control checks:

```text
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Result:

```text
accepted
```

## Validator Vetoes Added

The validator now blocks:

- missing `protected_actions.json`;
- missing `authorization_records.jsonl`;
- protected actions marked default-allowed;
- protected actions missing an authorization boundary;
- malformed authorization records;
- authorization records missing provenance, scope, budget/expiry, status, or
  nonclaim boundary.

## What This Allows

The controller can now preserve a local authority model across resume. A future
long run can ask the run directory whether an action is allowed before it
crosses a consequential boundary.

## What This Does Not Allow

Phase 26 does not claim:

- product readiness;
- universal paper replication;
- fresh BGS replication;
- final BGS truth;
- safe unsupervised autonomy;
- permission to run pydsge, Dynare, MCMC, web retrieval, publication, or source
  edits.

## Next Frontier

```text
PHASE27_FRESH_SMALL_PAPER_PILOT_AUTHORIZATION_PACKET
```

The next progress-bearing step is to prepare a fresh small-paper pilot package:
choose or declare the pilot target surface, define what actions are required,
write the authorization packet, and keep protected actions blocked until the
packet explicitly permits them.
