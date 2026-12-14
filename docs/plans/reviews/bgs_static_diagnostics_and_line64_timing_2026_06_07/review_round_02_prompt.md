# Claude Review Prompt Round 02: Repaired BGS Static Diagnostics And Line-64 Timing

You are reviewing a bounded repair after your round-01 rejection. Act as a skeptical macro-finance
reviewer.

Return a top-level first-line verdict exactly as one of:

```text
ACCEPT
REJECT
```

Then provide concise reasons. Reject if the repaired artifacts still overclaim line-64 timing,
certify source consistency from hazardous C.75, close/merge the line-64 branch, authorize runtime or
model-file work, or imply thesis/PDF progress.

## Round-01 Rejection To Check

Read:

```text
docs/plans/reviews/bgs_static_diagnostics_and_line64_timing_2026_06_07/review_round_01_reject.md
docs/plans/reviews/bgs_static_diagnostics_and_line64_timing_2026_06_07/review_round_01_codex_response.md
```

The required repair was to downgrade line 64 to:

```text
rd_lag_plausible_from_C24_C34_C37_but_not_certified_by_C75
BREAK_L64_TIMING_REMAINS_UNRESOLVED_WITH_NO_RUNTIME_CERTIFICATE
```

## Review Target

Root:

```text
/home/chakwong/python/DynareMCP
```

Read these live artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/diag_002_line64_banker_sdf_timing.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/static_residual_result_summary.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/next_step_after_static_diagnostics.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/break_l64_banker_sdf_timing_derivation/README.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/break_l64_banker_sdf_timing_derivation/source_timing_anchor_table.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/break_l64_banker_sdf_timing_derivation/c24_c34_c37_c75_timing_derivation.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/break_l64_banker_sdf_timing_derivation/yaml_line64_timing_alignment.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/break_l64_banker_sdf_timing_derivation/timing_derivation_verdict.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/candidate_world_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/candidate_world_A_source_faithful_static_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/candidate_world_B_code_faithful_static_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/candidate_world_verdict.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/predecessor_derivation_workplan.md
docs/plans/bgs_historical_predecessor_baseline_and_mod_selection_plan_2026_06_07.md
```

Use source witnesses as needed:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/bgs_qe_primary_pdftotext.txt
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
```

## Acceptance Criteria

Accept only if all are true:

1. The package states that `rd(-1)` is plausible/leading no-runtime hypothesis, not source-certified.
2. C.75 printed/extracted sign-layout hazard remains a blocker to source consistency.
3. Line 64 remains unresolved with a no-runtime certificate; it is not closed as a branch difference.
4. Eq. (8) and line 68 remain the only currently source-favored active branch differences.
5. No `.mod`, YAML edit, pydsge/Dynare run, empirical/posterior claim, thesis/PDF claim, or singleton
   BGS model claim is authorized.

Reject with concrete file/line or section references if any criterion fails.
