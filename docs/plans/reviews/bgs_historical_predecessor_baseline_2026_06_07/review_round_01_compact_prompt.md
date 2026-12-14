# Compact Claude Review Prompt

Target class: `bgs_historical_predecessor_baseline_controller_patch_review`

Inspect these files:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/bgs_pydsge_bank_block_runtime_validation_plan_2026_06_07.md
docs/plans/bgs_historical_predecessor_baseline_and_mod_selection_plan_2026_06_07.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/README.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md
```

Return exactly:

```text
ACCEPT
```

or

```text
REJECT
```

Then at most 8 bullets.

Accept only if the patch prevents premature pydsge/runtime debugging and candidate search by
requiring:

```text
historical predecessor forensics
-> closest executable/source baseline
-> predecessor derivations
-> controlled BGS deltas
-> candidate worlds only where predecessor+BGS mapping breaks
```

Reject if any inspected file still allows a future agent to:

- install/debug pydsge now;
- treat BGS YAML or old candidate `.mod` files as conceptual baseline;
- treat Gate 0 static preflight as BGS model progress;
- start candidate-world search before predecessor lineage and closest `.mod` baseline artifacts;
- claim singleton/corrected BGS model, executable validation, thesis/PDF progress, or empirical validation;
- use generic textbook derivations instead of source-led predecessor reconstruction.

If rejecting, give exact minimal file/section repairs only. Do not request PDFs, pydsge, Dynare,
empirical replication, or broad unrelated expansion.
