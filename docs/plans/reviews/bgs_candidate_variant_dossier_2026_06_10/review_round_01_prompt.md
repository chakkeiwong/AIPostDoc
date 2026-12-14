# Review Prompt: BGS Candidate Variant Dossier

You are Claude acting as a read-only reviewer for Codex. Do not edit files. Return a concise
verdict and actionable defects only.

## Files To Review

```text
docs/plans/bgs_candidate_variant_dossier_plan_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/README.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/candidate_variant_dossier_overview.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/variant_dossier_VAR_BASE_C.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/variant_dossier_VAR_L64A.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/variant_dossier_VAR_L64B.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/row_coverage.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/branch_vector.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/source_anchor_map.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/non_claims.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/close_record.md
```

## Review Question

Does the dossier represent the first three no-run line-64 worlds as finite row-level planning
candidates without collapsing them into a singleton/corrected BGS model or authorizing model-file,
YAML, runtime, empirical, thesis, or PDF work?

## Required Checks

1. Are exactly the intended first three worlds represented: `VAR-BASE-C`, `VAR-L64A`, and
   `VAR-L64B`?
2. Does each variant include a complete candidate ID with one `L64*`, one `L68*`, one `EQ8*`, plus
   `CBLFLAG-OBCGUARD-QEFLAG`?
3. Are all line-64 worlds preserved across the package:
   `L64-A_CODE_EULER_NEGATIVE_RD_LAG`, `L64-B_PRINTED_C75_POSITIVE_RD_LAG`, and
   `L64-C_C75_IDENTITY_TIMING_HAZARD`?
4. Are `L68-B_YAML_TOTAL_K_B` and `EQ8-B_SW_PFEIFER_NO_FACTOR` retained as comparator branches?
5. Does row coverage identify `NRP-012`, `NRP-013`, `NRP-014`, `NRP-015A`, `NRP-015B`, and
   `NRP-015C` as the line-64 quarantine/dependency zone?
6. Are `CBL`, OBC/ZLB, and QE/observable layers kept as flags, guards, or measurement rows rather
   than correctness, runtime, or empirical evidence?
7. Does the dossier avoid authorizing `.mod`, YAML edits, pydsge/Dynare runtime, empirical
   validation, thesis/PDF progress, and singleton/corrected BGS model claims?
8. Does the close record state that any acceptance is no-run dossier planning acceptance only, not
   mathematical certification or executable authorization?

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

If rejecting, focus on defects that can be patched in the dossier or close record. Do not request
runtime tests, model authoring, or YAML edits for this review.
