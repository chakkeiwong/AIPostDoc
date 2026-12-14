# BGS D178 Longer Synthetic Recovery Geometry Plan

Date: 2026-06-29

## Objective

Follow D177 by testing whether the known-truth recovery failure is mainly a small finite-sample issue. Generate longer package-local synthetic samples from the same B16 true vector and run the fixed-measurement-covariance local recovery geometry without MCMC.

## Entry Evidence

- D172/D173: pydsge and Dynare agree on the same fixed-R synthetic likelihood object for zero-shock and two finite nonzero-shock paths.
- D177: true-vector pydsge likelihoods reproduce D173 exactly, but bounded local search improves the posterior by about `36.97` and `36.00` log units on the two 186-observation finite synthetic paths.
- D177 classification: `finite_sample_or_weak_identification_recovery_not_expected_yet`.

## Evidence Contract

Question: When synthetic sample length is increased under the same true vector and fixed-R likelihood object, does local recovery geometry move toward the data-generating vector?

Baseline/comparator: D177 two-seed, 186-observation local recovery geometry.

Primary diagnostic:

- Generate finite nonzero synthetic samples at longer lengths.
- Reproduce true-vector likelihood evaluation under fixed-R.
- Run the same profile and bounded coordinate search used in D177.
- Compare best-minus-true posterior and likelihood gaps to D177.

Pass/decision criteria:

- `longer_sample_recovery_geometry_improves`: local search gains fall materially relative to D177 on longer samples.
- `longer_sample_recovery_still_not_local`: local search gains remain large on longer samples.
- `runtime_generation_blocker`: longer paths crash or produce flagged/nonfinite samples at all tested lengths/scales.
- `fixed_R_evaluation_blocker`: generated samples exist but fixed-R pydsge evaluation fails.

Veto diagnostics:

- Any script silently rebuilds measurement covariance from the synthetic sample.
- Any source YAML/data/model file is edited.
- Any unbounded posterior/MCMC is launched.
- Generated paths are nonfinite or flagged and still used as recovery evidence.

Explanatory diagnostics:

- accepted synthetic length and scale per seed;
- profile-grid movement by parameter;
- coordinate-search accepted moves and displacement from truth;
- whether improvement is likelihood-driven or prior-driven;
- whether the same parameters move as in D177.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior convergence;
- no committee readiness;
- no final BGS truth;
- no pydsge-Dynare long-sample parity unless a separate selected long-sample Dynare replay is run later.

## Planned Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d178_longer_synthetic_recovery_geometry_2026_06_29/run/d178_longer_synthetic_recovery_geometry.py`
- `.../run/d178_simulate_probe.py`
- `.../run/d178_generation_attempts.tsv`
- `.../run/d178_true_vector_reproduction.tsv`
- `.../run/d178_profile_grid.tsv`
- `.../run/d178_local_search_summary.tsv`
- `.../run/d178_recovery_comparison.tsv`
- `.../run/d178_longer_synthetic_recovery_geometry_result.json`
- `.../d178_phase_result.md`
- `.../senior_pi_readout_d178.md`

## Skeptical Plan Audit

Wrong-baseline risk: A longer sample cannot be compared to D177 unless the same true vector and fixed-R likelihood object are used. Mitigation: inherit D177 setup and fixed-R helper.

Proxy-metric risk: Local-search improvement is not a full recovery test. Mitigation: classify geometry only; no posterior or committee-ready claim.

Runtime risk: pydsge compiled transition crashed for D173 scale `0.25`. Mitigation: use subprocess generation and accept only finite/no-flag samples; start at scale `0.1`.

Hidden-default risk: Longer samples may use future calendar dates. This is a pydsge likelihood geometry check, not a historical-data claim; record synthetic calendar and do not use it as empirical evidence.

Artifact-answer risk: If the run only writes grids, it will not answer the blocker. Mitigation: write an explicit recovery comparison and next-frontier recommendation.

Audit verdict: pass to execute. D178 is bounded and directly follows the D177 blocker classification.
