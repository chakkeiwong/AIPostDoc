# Claude Review Prompt Round 01

Date: 2026-06-13

You are a read-only reviewer. Do not edit files. Review the following package in the local repo:

```text
docs/plans/fixable_blockers/ai_postdoc_permission_gate_major_goal_repair_plan_2026_06_13.md
docs/plans/fixable_blockers/ai_postdoc_permission_gate_major_goal_repair_result_2026_06_13.md
docs/plans/bgs_branch_preserving_model_file_authoring_gate_plan_2026_06_13.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_branch_preserving_model_file_authoring_gate_2026_06_13/
```

Review questions:

1. Does the repair correctly diagnose the prior failure as
   `permission_gate_misclassified_as_major_goal` rather than changing the scientific verdict of
   the 2026-06-12 entry gate?
2. Is the new BGS authoring-gate package a meeting-scale objective block rather than another tiny
   permission gate?
3. Does the package preserve L64A/B/C, L68A/B, EQ8A/B, CBL, OBC/ZLB, QE observable, YAML
   witness-not-oracle, and runtime no-run boundaries?
4. Does it avoid creating or authorizing a `.mod`, YAML edit, executable pseudo-code, pydsge/Dynare
   runtime, BGS correctness claim, branch-truth claim, executable readiness claim, thesis/product
   claim, funding claim, or unsupervised-autonomy claim?
5. Is the recommended next decision concrete and safe:
   `BGS_FIRST_BRANCH_PRESERVING_MOD_DRAFTING_PACKAGE_NO_RUNTIME`?

Return one top-level verdict:

```text
ACCEPT
ACCEPT_WITH_LIMITS
REPAIR_REQUIRED
REJECT
```

If repair is required, list exact file-level fixes. Keep the review bounded to this package.
