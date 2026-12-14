# Phase 24 Result: BGS Replay Adapter Mapping

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase24_bgs_replay_adapter_mapping_subplan_2026_07_08.md
```

Lane milestone:

```text
arc_milestone_04_bgs_replay_adapter
```

## Verdict

```text
PHASE24_COMPLETE_WITH_LIMITS_BGS_REPLAY_ADAPTER_MAPPING
```

Phase 24 made the D447 replay/backtest state command-addressable and
validator-inspected. The controller now writes and validates a
`bgs_replay_adapter_manifest.json` that maps the D447 final-report trace onto
the audit-replicate workflow spine.

This is orchestration over existing evidence. It is not fresh BGS replication.

## Artifacts Written Or Patched

```text
docs/plans/bgs_process_history_full_corpus_phase24_bgs_replay_adapter_mapping_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase24_result.md
```

Run-directory artifact:

```text
bgs_replay_adapter_manifest.json
```

## New Command Surface

```text
dynaremcp audit-replicate replay-map <run_dir>
```

The command writes or refreshes the replay adapter manifest and advances the
run state from:

```text
phase24_replay_adapter_mapping
```

to:

```text
phase25_phase_template_repair_loop_generalization
```

## Manifest Coverage

The replay adapter manifest contains:

- 13 audit-replicate workflow phase mappings;
- 6 D447 visible phase records;
- 7 BGS backtest gate crosswalk records;
- an evidence-mode policy forbidding `new_BGS_replication_evidence`;
- the full D447 nonclaim boundary.

All mapped D447 phases are labeled:

```text
artifact_mode = referenced_existing_evidence
```

## Checks Run

Focused tests:

```text
python3 -m pytest tests/test_audit_replicate_cli.py
```

Result:

```text
7 passed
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
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase24_smoke2
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate replay-map /tmp/bgs_audit_replicate_phase24_smoke2
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_audit_replicate_phase24_smoke2
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate status /tmp/bgs_audit_replicate_phase24_smoke2
```

Result:

```text
accepted
workflow_phase_count = 13
d447_phase_count = 6
referenced_evidence_count = 6
next_frontier = phase25_phase_template_repair_loop_generalization
resume_recommendation = resume_allowed_at_next_frontier_phase25_phase_template_repair_loop_generalization
```

Validator corruption test:

```text
remove workflow_phase = synthetic_validation_gate from bgs_replay_adapter_manifest.json
dynaremcp audit-replicate validate <run_dir>
```

Expected and tested result:

```text
blocked with bgs_replay_adapter_missing_workflow_phase:synthetic_validation_gate
```

Mission-control checks:

```text
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

Result:

```text
accepted
```

## What This Allows

The BGS replay/backtest run can now show how D447 evidence maps to the intended
one-command controller workflow:

```text
intake -> corpus -> foundation/derivation -> inventories -> code/evidence
-> candidate tree -> executable/cross-implementation status -> validation
-> figures/appendices -> best reconstruction -> final report -> readback
```

The controller can also detect a damaged replay adapter manifest rather than
silently accepting incomplete workflow coverage.

## What This Does Not Allow

Phase 24 does not claim:

- fresh BGS replication;
- final BGS truth;
- exact full-paper replication;
- exact same-object Appendix I-L replication;
- exact official-mask OBC validation;
- product readiness;
- universal paper-replication capability.

## Next Frontier

```text
PHASE25_PHASE_TEMPLATE_REPAIR_LOOP_GENERALIZATION
```

The next progress-bearing step is to generalize the BGS replay adapter into
phase templates and repair-loop records that can be used beyond D447: entry
conditions, evidence contracts, allowed actions, stop conditions, close
records, and corruption/veto checks for each phase.
