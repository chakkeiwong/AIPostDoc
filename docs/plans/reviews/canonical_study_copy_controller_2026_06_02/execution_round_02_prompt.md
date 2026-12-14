Review target: ai_postdoc_canonical_study_copy_execution_review

First line exactly: ACCEPT or REJECT.

Round 1 timed out with no verdict, so this prompt gives a local inspection transcript. You may still
inspect files directly.

Patched files:
- AGENTS.md
- CLAUDE.md
- docs/plans/ai_postdoc_master_program_2026-05-25.md
- docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
- docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
- docs/AIpostdoc/skills/ai_postdoc/SKILL.md
- docs/AIpostdoc/templates/literature_foundation_step0_review_template.md
- docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
- docs/AIpostdoc/templates/canonical_model_study_copy_template.md

Local inspection evidence:
- AGENTS.md has Step 0 sequence:
  `primary_benchmark_model_choice_gate -> canonical_model_study_copy_gate -> derivation_based_baseline_model_gate`.
- CLAUDE.md has the same Step 0 sequence and adds `canonical_model_study_copy_review`.
- Master program has the same mandatory Step 0 sequence and adds `08_foundation_model/canonical_study_copy/`.
- Micro-gated subplan adds `MS00D2 canonical model study-copy` before `MS00E derivation-based baseline model`.
- Automatic execution plan adds `bgs_canonical_model_study_copy_gate.md` and maps it to `canonical_model_study_copy_review`.
- Skill workflow adds `canonical model study-copy gate`; Snapshot authorization requires it; unseen-paper product-capability evidence requires it.
- Literature foundation review template adds `canonical_model_study_copy_review` and LF07-LF10 study-copy checks.
- Micro-step contract template adds `MS00D2_canonical_model_study_copy` and fake-progress rows.
- New template `docs/AIpostdoc/templates/canonical_model_study_copy_template.md` requires canonical equation sequence, canonical notation map, annotated source equations, typo/inconsistency log, code/no-run comparison, learner reconstruction notes, final gate checks, failure labels, and non-claims.
- Local search found no remaining direct sequence:
  `primary_benchmark_model_choice_gate -> derivation_based_baseline_model_gate`
  or
  `primary benchmark model choice gate -> derivation-based baseline model gate`.

Reject if any patched approval or execution surface can still certify or proceed to derivation,
foundation prose, thesis synthesis, Snapshot authorization, or product capability without the
study-copy layer. Reject if the layer can be passed by unannotated copied equations, missing typo
log, missing code/no-run comparison, study-copy-as-final-prose, or verbatim final prose.

Return ACCEPT only if the installed controller closes those loopholes. If REJECT, list exact
file-level patches required.
