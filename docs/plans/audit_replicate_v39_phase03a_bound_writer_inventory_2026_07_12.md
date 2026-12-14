# Audit-Replicate V39 Phase 03A Bound-Writer Inventory

Date: 2026-07-12

Status: `LOCK_UNIFICATION_TRANCHE_AUTHORIZED_PENDING_IMPLEMENTATION_REVIEW`

Accepted design binding:

```text
05a99cf7f2661d87127250891f1c4714f34bc8c999e2e318585b72a90e7c995f
```

Human authorization:

```text
I authorize Phase 3A implementation and local synthetic execution under
accepted plan hash 05a99cf7....
```

This inventory is the required promotion veto before quarantine
implementation. It is not evidence that lock unification or quarantine
behavior has passed.

## Skeptical Pre-Execution Audit

- Baseline: accepted Phase 2 candidate
  `f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca`,
  not an arbitrary dirty-worktree aggregate.
- Proxy veto: CLI success, receipt counts, equal final bytes, or synthetic
  fixture counts cannot replace writer inventory, attempted-write traces,
  authority-probe equality, crash checks, and material review.
- Hidden assumptions exposed: initialization is reachable; direct public BGS
  and generic initializers must lock; accepted-run reinitialization must fail
  before every write; four explicit-BGS refreshers write authority files; raw
  V38 remains read-only; a local head is not rollback resistant.
- Environment: deterministic CPU-only local Python and synthetic files. No
  GPU, network, worker/API, retrieval, scientific/model runtime,
  model/data/YAML edit, publication, commit, or push is needed.
- Artifact fitness: static call-site scans and dynamic write/lock traces answer
  the serialization question; output shape alone does not.

Audit verdict:

```text
PASS_ONLY_AS_TWO_TRANCHES
```

Tranche 1 may unify the shared lock and add focused inventory/locking tests
only. It must not create the quarantine module, CLI surface, fixtures,
receipts, proposals, or quarantine state. Tranche 2 may begin only after
Tranche 1 tests pass and material review returns `AGREE` over an exact binding.

## Exact Authority Snapshot

```text
run_manifest.json
controller_state.json
frontier_node_ledger.jsonl
frontier_definition_anchor.json
frontier_transition_ledger.jsonl
frontier_migration_ledger.jsonl
controller_state_machine.json
scheduler_progress_ledger.jsonl
scheduler_heartbeat.jsonl
stop_checks.jsonl
protected_actions.json
authorization_records.jsonl
```

## Machine-Readable Inventory

```json
{
  "schema_version": "audit_replicate_phase03a_bound_writer_inventory.v1",
  "accepted_design_sha256": "05a99cf7f2661d87127250891f1c4714f34bc8c999e2e318585b72a90e7c995f",
  "shared_lock": "RUN_DIR.parent/.<RUN_DIR.name>.audit_replicate_frontier.lock",
  "lock_order": ["frontier_mutation_lock", "quarantine_lock"],
  "writer_classes": [
    {
      "writer_class": "initialization",
      "public_entry_points": [
        "initialize_audit_replicate_run",
        "initialize_bgs_backtest_run",
        "initialize_generic_audit_replicate_run"
      ],
      "private_locked_entry_points": [
        "_initialize_bgs_backtest_run_locked",
        "_initialize_generic_audit_replicate_run_locked"
      ],
      "authority_files": "all_12",
      "pre_tranche": "unlocked",
      "required": "one_public_lock_acquisition_then_private_locked_body",
      "accepted_existing_run": "output_directory_must_be_empty_before_any_write"
    },
    {
      "writer_class": "legacy_bgs_authority_refresh",
      "public_entry_points": [
        "write_bgs_replay_adapter_map",
        "write_phase_templates",
        "write_protected_actions",
        "write_state_machine"
      ],
      "authority_files": [
        "controller_state.json",
        "controller_state_machine.json",
        "protected_actions.json",
        "authorization_records.jsonl"
      ],
      "pre_tranche": "unlocked",
      "required": "public_lock_wrapper_then_private_locked_body"
    },
    {
      "writer_class": "frontier_close",
      "public_entry_points": ["close_audit_replicate_frontier_node"],
      "private_locked_entry_points": ["_close_audit_replicate_frontier_node_locked"],
      "authority_files": ["frontier_transition_ledger.jsonl"],
      "pre_tranche": "already_locked",
      "required": "unchanged"
    },
    {
      "writer_class": "frontier_migration",
      "public_entry_points": ["migrate_audit_replicate_frontier_v39"],
      "private_locked_entry_points": ["_migrate_audit_replicate_frontier_v39_locked"],
      "authority_files": [
        "frontier_node_ledger.jsonl",
        "frontier_definition_anchor.json",
        "frontier_transition_ledger.jsonl",
        "frontier_migration_ledger.jsonl",
        "controller_state_machine.json"
      ],
      "pre_tranche": "already_locked",
      "required": "unchanged"
    },
    {
      "writer_class": "scheduler_operation",
      "public_entry_points": ["run_audit_replicate_scheduler_once"],
      "private_locked_entry_points": ["_run_audit_replicate_scheduler_once_locked"],
      "authority_files": [
        "frontier_transition_ledger.jsonl",
        "scheduler_progress_ledger.jsonl",
        "scheduler_heartbeat.jsonl",
        "stop_checks.jsonl"
      ],
      "pre_tranche": "already_locked",
      "required": "unchanged"
    },
    {
      "writer_class": "stop_append",
      "public_entry_points": ["check_audit_replicate_stop"],
      "private_locked_entry_points": ["_check_audit_replicate_stop_locked"],
      "authority_files": ["stop_checks.jsonl"],
      "pre_tranche": "already_locked",
      "required": "unchanged"
    }
  ],
  "excluded_call_sites": [
    {
      "entry_point": "write_source_corpus_manifest",
      "reason": "reads run_manifest; writes only source_corpus/corpus_manifest.json"
    },
    {
      "entry_point": "other_write_commands",
      "reason": "AST scan found no mutation call targeting an exact authority filename"
    }
  ],
  "promotion_vetoes": [
    "inventory_call_site_scan_mismatch",
    "nested_or_reentrant_initializer_lock",
    "accepted_run_reinitialization_attempts_any_write",
    "reachable_authority_writer_without_shared_lock",
    "lock_order_inversion",
    "tranche1_creates_quarantine_surface"
  ]
}
```

## Static And Dynamic Proof Contract

The focused static test parses `src/dynaremcp/audit_replicate.py` with `ast`,
maps calls to `_write_json`, `_write_jsonl`, `_write_text`,
`_atomic_write_bytes`, `Path.write_*`, and replacement primitives against the
12 exact filenames, and requires the closed writer-class set above.

Dynamic tests must prove:

- aggregate, direct BGS, and direct generic initialization each acquire the
  shared lock exactly once with no nested acquisition;
- accepted generic and explicit-BGS reinitialization block before every
  mutation API;
- every legacy authority refresher holds the shared lock at each bound write;
- close, migration, scheduler, and stop retain one shared lock acquisition;
- no quarantine module, CLI, fixture, or artifact exists after Tranche 1.

## Exact Tranche 1 Allowed Files

```text
src/dynaremcp/audit_replicate.py
tests/test_audit_replicate_cli.py
tests/test_audit_replicate_mission_control.py
docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md
docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03a_lock_unification_review_bundle_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03a_lock_unification_codex_fallback_review_2026_07_12.md
docs/AIpostdoc/audit_replicate_controller/mission_control.md
docs/AIpostdoc/audit_replicate_controller/state.json
docs/AIpostdoc/audit_replicate_controller/milestones.json
docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
docs/plans/audit_replicate_v39_visible_execution_ledger_2026_07_11.md
docs/plans/audit_replicate_v39_visible_stop_handoff_2026_07_11.md
```

Tranche 1 forbids:

```text
src/dynaremcp/audit_replicate_quarantine.py
src/dynaremcp/cli.py edits
tests/test_audit_replicate_quarantine.py
tests/fixtures/audit_replicate_phase03a/**
any quarantine/receipt/proposal/operation/finalization artifact
```

## Exact Full Phase 3A Allowed Files

After Tranche 1 review returns `AGREE`:

```text
src/dynaremcp/audit_replicate_quarantine.py
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_quarantine.py
tests/test_audit_replicate_cli.py
tests/test_audit_replicate_mission_control.py
tests/fixtures/audit_replicate_phase03a/generic_valid_envelope.json
tests/fixtures/audit_replicate_phase03a/bgs_valid_envelope.json
tests/fixtures/audit_replicate_phase03a/untyped_worker_output.txt
docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md
docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md
docs/plans/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_subplan_2026_07_12.md
docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md
docs/AIpostdoc/reset_memos/audit_replicate_v39_phase03a_worker_output_quarantine_reset_memo_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03a_design_codex_fallback_review_r5_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03a_lock_unification_review_bundle_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03a_lock_unification_codex_fallback_review_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03a_implementation_review_bundle_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03a_implementation_codex_fallback_review_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03b_design_review_bundle_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03b_design_codex_fallback_review_2026_07_12.md
docs/AIpostdoc/audit_replicate_controller/mission_control.md
docs/AIpostdoc/audit_replicate_controller/state.json
docs/AIpostdoc/audit_replicate_controller/milestones.json
docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
docs/plans/audit_replicate_v39_visible_execution_ledger_2026_07_11.md
docs/plans/audit_replicate_v39_visible_stop_handoff_2026_07_11.md
```

No other source, runtime, model, data, YAML, worker, network, publication,
commit, push, or destructive path is authorized.

## Tranche 1 Handoff

```text
static_writer_inventory=exact
all_reachable_bound_writers=shared_lock_serialized
initializer_lock_ownership=single_level
accepted_run_reinitialization=blocked_before_write
phase03a_quarantine_surface=absent
focused_tests=passed
material_review=AGREE
```

Otherwise write a blocker and do not begin quarantine implementation.
