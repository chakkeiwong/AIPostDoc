# BGS Process-History Phase 26 Subplan: Protected-Action Authorization Surface

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_03_gate_engine
```

## Phase Objective

Add a machine-readable protected-action and authorization surface to the
audit-replicate controller so future runs can distinguish safe local replay
and validation from actions that require explicit approval.

This phase implements the BGS process-history lesson that a long-running junior
PI should keep moving on safe local work, but must not silently cross external
retrieval, runtime, model-file, MCMC, publication, or scientific-claim
boundaries.

## Entry Conditions

- Phase 25 accepted phase templates and repair-loop policy exist.
- `dynaremcp audit-replicate init/status/resume/replay-map/phase-templates`
  already validate local run-directory state.
- The current next frontier is
  `phase26_protected_action_authorization_surface`.
- No fresh pydsge, Dynare, web, MCMC, publication, source edit, or external
  disclosure action is authorized by this subplan.

## Required Artifacts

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

## Required Checks And Reviews

Focused local checks:

```text
python3 -m pytest tests/test_audit_replicate_cli.py
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Smoke check on a temporary run directory:

```text
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase26_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate phase-templates /tmp/bgs_audit_replicate_phase26_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate protected-actions /tmp/bgs_audit_replicate_phase26_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate check-action /tmp/bgs_audit_replicate_phase26_smoke --action local_validate_run_directory
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate check-action /tmp/bgs_audit_replicate_phase26_smoke --action run_dynare_runtime
```

The local action should pass. The runtime action should block without an
explicit authorization record.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller block unsafe audit-replicate action classes unless explicit authorization is present, while allowing safe local replay/status/validation? |
| Baseline | Phase 25 run-directory validation and repair-loop policy. |
| Primary pass criterion | A valid run directory contains protected-action records, authorization records, and a CLI action check that accepts safe local actions and blocks protected actions without authorization. |
| Veto diagnostics | Unsafe action marked allowed without authorization; missing protected-action matrix; unknown action silently accepted; authorization record without scope/provenance/nonclaims; protected-action files absent from validation. |
| Explanatory diagnostics | Action count, protected action count, authorization count, check-action payloads. |
| Not concluded | Product readiness, safe unsupervised autonomy, universal paper replication, final BGS truth, or permission to run pydsge/Dynare/MCMC/web/publication actions. |
| Preserving artifact | Phase 26 result note and focused test output. |

## Forbidden Claims And Actions

- Do not run pydsge, Dynare, web retrieval, MCMC, publication, source YAML,
  source data, source model, or external-disclosure actions in this phase.
- Do not treat protected-action records as human authorization.
- Do not treat an authorization record as scientific truth or product
  readiness.
- Do not claim the audit-replicate controller is product-ready.
- Do not claim new BGS scientific evidence.

## Handoff Conditions

The phase may hand off only when:

- `protected_actions.json` validates in a fresh run directory;
- `authorization_records.jsonl` validates, even if it contains only built-in
  local-control records;
- safe local actions are accepted without explicit authorization;
- protected actions are blocked without authorization;
- corrupted unsafe defaults are rejected by `validate`;
- result note states remaining limits and next frontier.

## Stop Conditions

Valid stops:

- Phase 26 implementation and checks pass, with next frontier preserved.
- A validator or CLI design issue requires a senior-PI decision because two
  plausible authority semantics would change future behavior.
- A required command fails for an environmental reason that cannot be repaired
  locally.

Invalid stops:

- The plan is written but not implemented.
- The command exists but no validator corruption test exists.
- One safe action passes but protected actions have not been tested.
- The next safe implementation step is known and local.

## Skeptical Plan Audit

Verdict:

```text
PHASE26_PLAN_AUDIT_PASS_WITH_LOCAL_SCOPE_ONLY
```

The main risk is building a warning-only policy file. The repair is to add a
CLI action check plus validation vetoes for unsafe defaults and malformed
authorization records.

The second risk is overclaiming authorization. This phase records policy
surface only. It does not approve web, runtime, model edits, MCMC, publication,
or final-claim escalation.

The third risk is stopping at governance prose. The phase must patch code and
tests, then write a result note.
