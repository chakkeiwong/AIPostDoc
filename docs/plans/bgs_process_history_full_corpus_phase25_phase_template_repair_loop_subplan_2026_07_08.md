# BGS Process-History Phase 25 Subplan: Phase Template And Repair-Loop Generalization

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

Turn the BGS-specific replay adapter into reusable gate-engine substrate:
workflow phase templates and a repair-loop policy that future audit-replicate
runs can validate before execution.

## Entry Conditions Inherited From Phase 24

- BGS run directories can initialize, validate, inspect status, resume, and
  write a replay adapter map.
- The replay adapter maps all required workflow phases and D447 visible phases.
- The next safe frontier after replay-map is
  `phase25_phase_template_repair_loop_generalization`.

## Required Artifacts

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/state.json
docs/AIpostdoc/audit_replicate_controller/milestones.json
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase25_result.md
```

## Required Checks, Tests, And Reviews

Run focused tests:

```text
python3 -m pytest tests/test_audit_replicate_cli.py
```

Run compile check:

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
```

Run mission-control validators:

```text
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

Run local smoke check in `/tmp`:

```text
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate phase-templates <run_dir>
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate <run_dir>
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller emit reusable phase templates and repair-loop invariants for the audit-replicate workflow? |
| Baseline | Phase 24 BGS replay adapter mapping. |
| Primary pass criterion | `phase-templates` writes all required templates and repair policy, and validation blocks missing required fields or unsafe repair-loop policy. |
| Veto diagnostics | Missing workflow phase; missing evidence contract; missing forbidden claims/actions; repair loop has no max rounds; repair loop can cross human/runtime/model/policy boundaries; templates claim scientific truth. |
| Explanatory diagnostics | Template count, required-field coverage, repair policy invariants. |
| Not concluded | Product readiness, universal paper replication, scientific truth, fresh BGS replication, or safe autonomous execution beyond the validated local phase templates. |
| Preserving artifact | `phase_templates.json`, `repair_loop_policy.json`, and Phase 25 result note. |

## Forbidden Claims And Actions

- Do not run pydsge, Dynare, MCMC, posterior, or model diagnostics.
- Do not edit BGS source YAML/data/model files.
- Do not fetch external sources.
- Do not claim phase templates prove scientific correctness or product
  readiness.

## Exact Next-Phase Handoff Conditions

Phase 25 hands off when:

- `phase_templates.json` exists;
- `repair_loop_policy.json` exists;
- every workflow phase has required template fields;
- repair loop policy forbids crossing human, runtime, model-file, funding,
  product, and scientific-claim boundaries;
- validator blocks a corrupted template or repair-loop policy.

If accepted, the next frontier is Phase 26: protected-action and authorization
surface integration for the audit-replicate controller.

## Stop Conditions

Valid stops:

- focused tests and smoke checks pass, and Phase 25 result records limits;
- a real implementation blocker appears.

Invalid stops:

- template files exist but validator does not inspect them;
- repair-loop policy is only prose;
- a missing field or unsafe policy passes validation.

## Skeptical Plan Audit

Verdict:

```text
PHASE25_PLAN_AUDIT_PASS_TEMPLATE_VALIDATION_NOT_PRODUCT_CLAIM
```

The plan is a safe local control slice. It does not execute scientific work.
The main risk is fake governance: template files without enforcement. The
validator and tests must therefore fail closed on missing template fields and
unsafe repair-loop settings.
