# Review Prompt: BGS No-Run Row-Level Model-File Plan v1

You are Claude acting as a read-only reviewer for Codex. Do not edit files. Return a concise
verdict and actionable defects only.

## Files To Review

```text
docs/plans/bgs_no_run_row_level_model_file_plan_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_row_level_model_file_plan_v1_close_record_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_model_spine_v1_branch_preserving_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/node_derivations_2026_06_09/close_record.md
```

## Review Question

Does the no-run row-level model-file plan preserve branch metadata and non-claims strongly enough
to be used as a planning surface, without overclaiming model-file readiness?

## Required Checks

1. Does the plan explicitly carry `L64-A`, `L64-B`, and `L64-C` for the banker SDF row?
2. Do SDF-dependent rows preserve the line-64 unresolved status strongly enough, or should they cite
   all three `L64-*` branch IDs explicitly?
3. Does line 68 preserve both source-favored bank-held and YAML-total comparator branches?
4. Does EQ8 preserve both source-favored BGS/YAML and SW/Pfeifer comparator branches?
5. Are `CBL`, OBC/ZLB, QE observables, runtime, and measurement layers treated as flags/guards
   rather than model-correctness evidence?
6. Does the artifact avoid authorizing `.mod`, YAML edits, pydsge/Dynare, empirical work, thesis
   progress, or a singleton BGS model?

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

If rejecting, focus on defects that can be patched in the row-level plan or close record.
