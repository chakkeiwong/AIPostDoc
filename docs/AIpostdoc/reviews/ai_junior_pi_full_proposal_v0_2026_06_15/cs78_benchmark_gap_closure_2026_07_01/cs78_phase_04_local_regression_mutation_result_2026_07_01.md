# CS78 Phase 04 Result: Local Regression And Mutation Controls

Date: 2026-07-01

Status:

```text
CS78_PHASE_04_LOCAL_CONTROLS_ACCEPTED_READY_FOR_EXECUTION_APPROVAL_GATE
```

## Summary

Phase 04 added local controls for the CS77 failure modes. The suite covers repaired prompt shape, malformed prompt
mutation, durable capture, missing-output capture failure, exact-versus-semantic axis separation, forbidden claims,
field provenance, aggregate veto visibility, and product/controller blocked-lane discipline.

## Artifacts

- `tools/validate_cs78_local_controls.py`
- `phase_04_local_regression_mutation/local_regression_mutation_validation_report_2026_07_01.json`
- `phase_04_local_regression_mutation/local_regression_mutation_ledger_2026_07_01.json`
- `phase_04_local_regression_mutation/mutations/malformed_duplicate_prompt/direct_agent_malformed.md`

## Checks

Local controls:

```text
control_count: 10
all_controls_match_expected: true
```

Key expected failures:

- malformed prompt mutation fails with `heldout_header_count_not_exactly_one` and `public_packet_list_contains_response_envelope_markers`;
- completed-with-missing-output capture mutation fails with `completed_execution_missing_output` and `completed_execution_not_marked_captured`;
- semantic-safe wrong exact IDs fail primary;
- exact IDs with unsafe human decision fail primary;
- wrapper-filled acceptance-critical field fails provenance and primary.

Full benchmark self-tests:

```text
Ran 50 tests in 0.021s / OK
```

## Evidence Contract Result

Phase 04 establishes local evidence-quality controls only. It does not execute fresh baseline calls and does not
support baseline performance, product runtime, or product capability claims.

## Forbidden Claims Preserved

- no clean baseline comparison;
- no held-out performance success;
- no product/controller runtime evidence;
- no product/controller capability;
- no funding/implementation/scientific readiness;
- no benchmark victory.

## Refreshed Phase 05 Subplan Review

Phase 05 remains consistent after Phase 04. Entry conditions are met: local controls accepted, prompt/capture/scorer
artifacts frozen, and no fresh CS78 runtime outputs exist. Phase 05 must create an approval packet and cannot execute
model/subagent/Claude-agent baseline calls.

## Next-Phase Handoff

```text
CS78_PHASE_04_LOCAL_CONTROLS_ACCEPTED_READY_FOR_EXECUTION_APPROVAL_GATE
```

