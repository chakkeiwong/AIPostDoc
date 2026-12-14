# Committee Synthetic Validation Saved-Chain Audit

Verdict: `D230_SAVED_CHAIN_AUDIT_PASS_VALIDATION_BLOCKER_OPEN`

Saved D228 chains are readable and internally usable, but they do not close the independent synthetic-data/known-truth blocker. 4 watched truth rows remain outside 5--95 percent intervals, 3 watched split-chain rows exceed R-hat 1.1, 12 watched rows have early/late median drift above 0.5 within-chain standard deviations, and the worst best-minus-truth target gap is about 18.85.

The saved generated-data chains are useful because they show the limited-B16 posterior route is mechanically runnable. They are not enough to claim publication-grade known-truth recovery. A committee-ready validation claim would require a predeclared recovery criterion, convergence protocol, accepted-amplitude or full-amplitude scope, and cross-software recovery evidence rather than selected-point likelihood replay only.

## Headline Diagnostics

- D228 input verdict: `D228_LONG_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_PASS_VALIDATION_OPEN`.
- Saved backends readable and finite: `True`.
- Watched truth rows outside 5--95 percent intervals: `4`.
- Watched split-chain rows with R-hat above 1.1: `3`.
- Watched rows with early/late median drift above 0.5 within-chain standard deviations: `12`.
- Worst best-minus-truth target gap: `18.853891513911094`.

## Missing Rows For Future Acceptance

- `declared_committee_recovery_criterion`: truth coverage, target improvement, and posterior concentration need predeclared pass/fail thresholds.
- `multi_chain_convergence_protocol`: saved D228 chains are bounded diagnostics; split-chain checks show whether longer continuation is even meaningful.
- `accepted_amplitude_or_full_amplitude_recovery_scope`: current samples are accepted-amplitude 0.15-scale paths, not full-amplitude validation.
- `cross_software_recovery_not_only_selected_point_replay`: Dynare agrees at selected likelihood points, but no full generated-data posterior/recovery pipeline exists in Dynare.
- `final_candidate_surface_scope`: limited B16 is the surface of record, not yet the final BGS candidate.
