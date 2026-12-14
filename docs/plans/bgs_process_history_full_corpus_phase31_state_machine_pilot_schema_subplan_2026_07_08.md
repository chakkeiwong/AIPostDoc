# BGS Process-History Phase 31 Subplan: State-Machine And Pilot-Screening Schema Implementation

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_03_gate_engine
```

Secondary milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Implement the safe local schema slice implied by V10: a controller
state-machine artifact and a pilot-screening package artifact. These artifacts
make the tool-design chapters testable without launching a fresh pilot.

## Entry Conditions

- V10 TeX/PDF/text/readback/result exist.
- Phase 29 local pilot-screening form and ledger template exist.
- Existing audit-replicate CLI supports init, validate, status, resume,
  replay-map, phase-templates, protected-actions, and check-action.
- Public retrieval and runtime remain unauthorized.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase31_state_machine_pilot_schema_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase31_result.md
```

Run-directory artifacts:

```text
controller_state_machine.json
pilot_screening_package.json
```

## Required Checks

```text
python3 -m pytest tests/test_audit_replicate_cli.py
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V10's state-machine and pilot-screening design become validated local controller artifacts? |
| Baseline | V10 chapters `One-Command Controller State Machine` and `Pilot Screening And Fresh-Paper Launch Gate`. |
| Primary pass criterion | Init creates both artifacts, refresh commands work, validator rejects missing required fields, and focused tests pass. |
| Veto diagnostics | Missing invalid-stop rule, missing transition questions, missing candidate veto criteria, missing protected-action boundary, missing no-run fallback, nonclaims lost, or commands imply pilot launch. |
| Explanatory diagnostics | JSON field coverage, command payloads, pytest result, py_compile result. |
| Not concluded | Product readiness, universal replication, fresh pilot launch, public retrieval authorization, runtime authorization, final BGS truth. |

## Forbidden Claims And Actions

- Do not browse or fetch sources.
- Do not run Dynare, pydsge, MCMC, or model diagnostics.
- Do not edit source model/YAML/data files.
- Do not claim the fresh pilot has launched.
- Do not claim product readiness or universal replication capability.

## Handoff Conditions

The phase may hand off when:

- run initialization writes both new artifacts;
- `state-machine` and `pilot-screening` commands refresh those artifacts;
- validation checks the new artifacts;
- tests prove validation rejects corrupted state-machine and pilot-screening
  fields;
- result note records nonclaims and next frontier.

## Skeptical Plan Audit

Verdict:

```text
PHASE31_PLAN_AUDIT_PASS_LOCAL_SCHEMA_IMPLEMENTATION
```

The main risk is confusing local schema implementation with a fresh pilot. The
phase avoids that by adding only local JSON artifacts and focused tests. It
does not authorize retrieval, runtime, MCMC, source edits, publication, or
product-readiness claims.
