You are Claude Code reviewing a narrow AI-PostDoc master-program clarification in
`/home/chakwong/python/DynareMCP`.

First line must be exactly one of:

```text
ACCEPT
REJECT
PROCEDURAL_LIVE_READ_FAILURE
```

No preamble before the verdict.

Review target:

```text
ai_postdoc_ms07_master_program_clarification_review
```

This is a controller-clarification review only. It is not thesis review, not foundation prose
review, not MS07 artifact review, not executable validation, and not product-capability review.

Required files to inspect:

```text
docs/plans/ai_postdoc_ms07_master_program_clarification_decision_plan_2026-05-31.json
docs/plans/ai_postdoc_ms07_master_program_clarification_patch_plan_2026-05-31.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/foundation_substrate_block_gate_close.md
```

If Markdown file reads fail due to tooling, use shell text inspection (`sed`, `rg`, `awk`) before
returning `PROCEDURAL_LIVE_READ_FAILURE`.

The local Decision Kernel validation already returned:

```text
accepted: true
errors: []
warnings: []
selected_action_id: A_patch_master_stage_table_and_step0_sequence
```

Reject unless the live patch satisfies all of these:

1. The master-program stage table explicitly includes a model-reconstruction stage after substrate
   and before reader-facing foundation.
2. The new stage is narrow: model reconstruction from accepted substrate / MS07 reconstruction
   artifact.
3. The stage does not authorize thesis prose, foundation prose, Snapshot 08, executable validation,
   benchmark completion, or product-capability acceptance.
4. The mandatory Step 0 sequence now states that after accepted substrate the next step is MS07
   model reconstruction from accepted substrate.
5. The sequence keeps reader-facing foundation exposition and thesis synthesis behind later
   accepted model-reconstruction and exposition gates.
6. The patch aligns with the existing micro-gated subplan row:

```text
MS07 | model reconstruction | model_reconstruction.md | baseline mechanisms are reconstructed before extensions
```

7. The patch aligns with the AI-PostDoc skill's workflow, which has model reconstruction before
   human-readable foundation exposition.
8. The patch does not change the current BGS next frontier except to clarify it as:

```text
MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE
```

9. The patch is governance/controller clarification only and must not be counted as scholarly,
   thesis, foundation, executable, benchmark, or product progress.
10. No additional controller files are required for this narrow clarification unless you can name a
    concrete conflicting line.

If ACCEPT, output:

```text
ACCEPT
Certification: MS07 master-program clarification accepted as controller wording only.
Remaining non-certifications: thesis progress, foundation prose, model reconstruction execution, Snapshot authorization, executable validation, benchmark completion, product capability.
Next frontier: MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE
```

If REJECT, output:

```text
REJECT
blocking_reason:
files_to_patch:
minimal_repair:
```

If procedural failure, output:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools:
```
