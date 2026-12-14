# D261 Phase Result: Official-Mask Timing-Shift Exact-OBC Probe

Verdict: `D261_TIMING_SHIFT_MINOR_IMPROVEMENT_DOES_NOT_RESCUE_EXACT_OBC_BLOCKER`

Small official-mask timing shifts slightly reduce some exact-OBC failures, mainly in the e_r mask, but no individual mask is rescued and the full official-mask set remains flagged. The timing-offset hypothesis is therefore only a narrow clue, not a repair path or validation result.

Evidence:
- Timing summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d261_official_mask_timing_shift_exact_obc_probe_2026_06_30/run/d261_timing_shift_exactness_summary.tsv`.
- Mask improvement summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d261_official_mask_timing_shift_exact_obc_probe_2026_06_30/run/d261_mask_timing_improvement.tsv`.
- Event ledger: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d261_official_mask_timing_shift_exact_obc_probe_2026_06_30/run/d261_timing_shift_flag_event_ledger.tsv`.
- JSON result: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d261_official_mask_timing_shift_exact_obc_probe_2026_06_30/run/d261_official_mask_timing_shift_exact_obc_probe_result.json`.

Nonclaims:
- no final OBC validation
- no structural QE/CBL effect-size validation
- no committee-grade regeneration closure
- no paper-error claim
- no source YAML/data/model edits
