# Review Prompt: BGS No-Run Candidate-Authoring Protocol

You are Claude acting as a read-only reviewer for Codex. Do not edit files. Return a concise
verdict and actionable defects only.

## Files To Review

```text
docs/plans/bgs_no_run_candidate_authoring_protocol_plan_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_candidate_authoring_protocol_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_matrix_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_branch_quarantine_rules_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_candidate_authoring_protocol_close_record_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_model_spine_v1_branch_preserving_2026_06_10.md
```

## Review Question

Does the protocol prevent the accepted no-run row-level plan from drifting into a fake singleton
BGS model, while still giving a useful finite frontier for later candidate dossiers?

## Required Checks

1. Does the protocol clearly prohibit `.mod` authoring, YAML edits, pydsge/Dynare runtime,
   empirical validation, thesis/PDF progress claims, and a corrected/singleton BGS model claim?
2. Are branch vectors explicit in the candidate ID scheme, including one `L64*`, one `L68*`, and
   one `EQ8*` branch?
3. Are all line-64 worlds preserved: `L64-A_CODE_EULER_NEGATIVE_RD_LAG`,
   `L64-B_PRINTED_C75_POSITIVE_RD_LAG`, and `L64-C_C75_IDENTITY_TIMING_HAZARD`?
4. Are line-68 and EQ8 comparator branches preserved rather than silently deleted:
   `L68-A_BANK_HELD_KB_BB`, `L68-B_YAML_TOTAL_K_B`, `EQ8-A_BGS_SOURCE_YAML_FACTOR`, and
   `EQ8-B_SW_PFEIFER_NO_FACTOR`?
5. Are `CBL`, OBC/ZLB, and QE/observable layers kept as flags, guards, or measurement rows rather
   than evidence of economic correctness?
6. Does the variant matrix name a finite and sensible first dossier frontier, especially
   `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B`, without making those worlds implemented candidates?
7. Are the branch quarantine rules strong enough to reject candidate collapse, reviewer-overclaiming,
   and source-favored-branch overclaiming?
8. Does the close record state that Claude review, if accepted, is no-run planning acceptance only
   and not mathematical certification?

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

If rejecting, focus on defects that can be patched in the protocol, variant matrix, quarantine
rules, or close record. Do not request runtime tests or model authoring for this review.
