# BGS Process-History Phase 24 Subplan: BGS Replay Adapter Mapping

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_04_bgs_replay_adapter
```

## Phase Objective

Implement the first BGS replay adapter surface for the audit-replicate
controller. The adapter must map D447 seed artifacts and D447 visible phase
records onto the controller workflow spine, preserving the distinction between
existing referenced evidence and newly generated evidence.

## Entry Conditions Inherited From Phase 23

- The BGS run directory can be initialized and validated.
- `status` and `resume` can inspect the run directory.
- Gate-transition validation blocks corrupted state.
- A valid BGS run resumes to `phase24_replay_adapter_mapping`.

## Required Artifacts

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/state.json
docs/AIpostdoc/audit_replicate_controller/milestones.json
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase24_result.md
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
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate replay-map <run_dir>
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate <run_dir>
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller map the D447 BGS trace to the audit-replicate workflow spine without overclaiming fresh replication? |
| Baseline | Phase 23 valid BGS run directory and D447 phase records. |
| Primary pass criterion | `replay-map` writes a manifest covering required workflow phases, D447 phase records, D447 seed artifacts, gates, evidence modes, and nonclaims, and validation blocks missing required replay-map phases. |
| Veto diagnostics | D447 evidence labeled as newly generated; missing D447 phases; missing nonclaims; replay treated as fresh BGS replication; source/model/data edits. |
| Explanatory diagnostics | Phase-to-artifact mapping counts, referenced evidence counts, gate-to-workflow crosswalk. |
| Not concluded | Fresh BGS replication, product readiness, universal paper replication, model correctness, exact full-paper replication, or D447 scientific truth beyond its existing report boundaries. |
| Preserving artifact | `bgs_replay_adapter_manifest.json` in the run directory and Phase 24 result note. |

## Forbidden Claims And Actions

- Do not run pydsge, Dynare, MCMC, posterior, or model diagnostics.
- Do not edit BGS source YAML/data/model files.
- Do not fetch external sources.
- Do not claim the BGS replay is fresh replication evidence.
- Do not claim product readiness or universal paper-replication capability.

## Exact Next-Phase Handoff Conditions

Phase 24 hands off when:

- `bgs_replay_adapter_manifest.json` exists in the run directory;
- the manifest covers all D447 visible phases 00--05;
- the manifest covers the audit-replicate workflow spine at replay granularity;
- every mapped D447 artifact has `artifact_mode = referenced_existing_evidence`;
- all D447 nonclaims are preserved;
- the validator blocks removal of a required replay-map phase.

If accepted, the next frontier is Phase 25: phase-template and repair-loop
generalization, using the BGS replay adapter as a worked example.

## Stop Conditions

Valid stops:

- focused tests and smoke checks pass, and Phase 24 result records limits;
- a real implementation blocker appears.

Invalid stops:

- a prose mapping exists but no machine-readable manifest;
- manifest exists but validator ignores it;
- replay evidence is described as fresh replication evidence;
- D447 phase coverage is incomplete without an explicit blocker row.

## Skeptical Plan Audit

Verdict:

```text
PHASE24_PLAN_AUDIT_PASS_REPLAY_MAPPING_NOT_FRESH_REPLICATION
```

The plan is safe because it only maps existing D447 artifacts and phase records.
The main risk is scientific overclaim: a successful replay map is orchestration
evidence, not new BGS evidence. The adapter and tests must preserve that
boundary explicitly.
