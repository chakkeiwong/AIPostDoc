# Claude Review Prompt: BGS Historical Predecessor Baseline Patch

Target class:

```text
bgs_historical_predecessor_baseline_controller_patch_review
```

Review date: 2026-06-07

Workspace:

```text
/home/chakwong/python/DynareMCP
```

Inspect the actual modified files:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/bgs_pydsge_bank_block_runtime_validation_plan_2026_06_07.md
docs/plans/bgs_historical_predecessor_baseline_and_mod_selection_plan_2026_06_07.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/README.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md
```

Context:

The user corrected the BGS reconstruction strategy. The wrong move was to continue pydsge/runtime
debugging before there is a predecessor-derived candidate BGS model. The required academic
sequence is:

```text
historical/predecessor forensic work
-> closest executable/source baseline
-> predecessor derivations
-> controlled BGS deltas
-> candidate worlds only where predecessor+BGS mapping breaks
```

Review as a skeptical macro-finance replication PI and AI-PostDoc controller reviewer.

Return a top-level verdict exactly one of:

```text
ACCEPT
REJECT
```

Accept only if the patch:

- installs general reusable replication principles in the master program;
- adds predecessor-lineage and closest-executable-baseline gates before candidate search/runtime work;
- defers the pydsge runtime plan clearly enough that a future agent should not install/debug pydsge now;
- treats BGS YAML as a later audit witness rather than the conceptual baseline;
- creates a concrete BGS historical predecessor/closest `.mod` baseline plan;
- includes skeptical audit, evidence contract, default/assumption audit, stop conditions, and non-claims;
- explicitly preserves that no singleton BGS model, corrected BGS model, executable validation, empirical validation, thesis progress, or new PDF is claimed;
- includes local textbooks and ResearchAssistant only as source-inspection aids, not as substitutes for source-led predecessor reconstruction.

Reject if any loophole remains that would let an agent:

- resume pydsge/runtime debugging now;
- treat the old Gate 0 static pydsge preflight as BGS model progress;
- treat BGS YAML or old candidate `.mod` files as the baseline without predecessor lineage;
- start candidate-world search before predecessor and closest executable baseline artifacts;
- claim thesis/PDF/model/executable progress from this patch;
- use generic textbook derivations instead of source-led predecessor derivation.

If rejecting, identify exact file/section defects and minimal repairs. Do not ask for broad unrelated
scope expansion, new PDFs, pydsge installation, Dynare execution, or empirical replication.
