Review target: ai_postdoc_canonical_study_copy_execution_review

First line exactly: ACCEPT or REJECT.

Question: do the patched AI-PostDoc controller files require canonical model study-copy after
primary benchmark choice and before derivation-based baseline modeling?

Evidence to verify:
- AGENTS.md: `primary_benchmark_model_choice_gate -> canonical_model_study_copy_gate -> derivation_based_baseline_model_gate`.
- CLAUDE.md: same sequence plus `canonical_model_study_copy_review`.
- Master program: same sequence plus `08_foundation_model/canonical_study_copy/`.
- Micro subplan: `MS00D2 canonical model study-copy` before `MS00E derivation-based baseline model`.
- Automatic execution plan: `bgs_canonical_model_study_copy_gate.md`.
- Skill: workflow and Snapshot authorization require `canonical model study-copy gate`.
- Templates: `canonical_model_study_copy_template.md` and LF07-LF10 checks require equation sequence,
  notation map, annotations, typo log, code/no-run comparison, learner notes, and no final-prose
  substitution.

Reject only if you find a remaining patched-file loophole that allows derivation/prose/Snapshot or
product-capability certification without the study-copy layer, or if unannotated copying/final prose
copying can pass.

Return concise verdict and exact required patch if REJECT.
