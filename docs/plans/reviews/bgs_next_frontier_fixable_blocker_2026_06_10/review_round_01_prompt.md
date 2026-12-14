# Review Prompt: BGS Next-Frontier Fixable Plan Blocker

You are Claude acting as a read-only reviewer for Codex. Do not edit files. Return a concise
verdict and actionable defects only.

## Files To Review

```text
docs/plans/fixable_blockers/bgs_next_frontier_after_no_run_template_repair_plan_2026_06_10.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/close_record.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_authoring_template_2026_06_10/close_record.md
docs/plans/reviews/bgs_no_run_authoring_template_2026_06_10/review_round_01_accept.md
```

## Review Question

Is the repair plan a valid use of the `fixable_plan_blocker_repair` routine to select
`LINE64_SOURCE_CODE_WITNESS_PACKAGE` as the next BGS no-run frontier after the no-run authoring
template has already been completed and reviewed?

## Required Checks

1. Is the blocker correctly classified as `material_fixable` rather than requiring PI direction?
2. Does live evidence show the no-run authoring template already exists and was accepted only for
   comments-only branch metadata preservation?
3. Is selecting `LINE64_SOURCE_CODE_WITNESS_PACKAGE` scientifically sensible because line-64
   correctness remains unresolved?
4. Does the plan avoid authorizing `.mod`, YAML edits, pydsge/Dynare runtime, empirical validation,
   thesis/PDF progress, product/implementation claims, singleton BGS model claims, or corrected BGS
   model claims?
5. Are the planned patches and focused checks sufficient?

## Verdict Format

Return exactly one of:

```text
ACCEPT
REJECT
```

Then:

```text
Main defects:
- ...

Required fixes:
- ...

Residual risks:
- ...
```

If rejecting, focus on defects that can be patched in the repair plan before navigation surfaces
are edited. Do not request runtime tests, model authoring, or YAML edits for this review.
