# BGS D184 Local-Best Dynare Replay And Recovery Blocker Classification Plan

Date: 2026-06-29

## Objective

D183 showed that pydsge and Dynare match closely at the generating vector on
the scale-`0.15` synthetic paths, while bounded local search still finds nearby
parameter vectors with higher pydsge posterior values. D184 tests whether that
local-best improvement is also visible in Dynare when the same synthetic data,
fixed measurement covariance, and local-best raw parameter vectors are used.

## Evidence Contract

Question: Is the D183 known-truth recovery failure a cross-implementation
likelihood/posterior-geometry fact, or a pydsge-only local-search artifact?

Baseline:

- D183 true-vector fixed-R pydsge-Dynare likelihood residuals are about
  `4.05e-05`, `4.28e-05`, and `1.54e-05`.
- D183 pydsge local-best points improve the raw posterior by about `27.0` log
  units on each scale-`0.15` sample.

Primary criteria:

- `local_best_cross_implementation_confirmed`: Dynare evaluates every D183
  local-best raw vector with finite objective/prior values; pydsge-Dynare
  likelihood residuals remain below `1.0` log unit; and Dynare-implied
  likelihood differences have the same sign as pydsge for at least two of
  three samples.
- `local_best_pydsge_only_artifact`: true-vector parity still passes, but
  local-best parity fails or Dynare does not confirm the local-best likelihood
  improvement.
- `local_best_replay_blocked`: package/runtime failure prevents local-best
  comparison.

Veto diagnostics:

- Do not run posterior/MCMC.
- Do not edit source YAML/data/model files.
- Do not use any synthetic path not accepted by D182.
- Do not treat local-best confirmation as publication-grade recovery; it only
  classifies the blocker.

Explanatory diagnostics:

- pydsge true vs local-best likelihood, prior, and posterior differences;
- Dynare true vs local-best implied likelihood and prior differences;
- residuals between pydsge and Dynare likelihoods at local-best points;
- local-best movement directions by parameter.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Skeptical Plan Audit

Wrong-baseline risk: local-best confirmation could be mistaken for final
posterior recovery. Mitigation: D184 only classifies the source of the recovery
blocker; it does not promote any point to posterior truth.

Proxy-metric risk: a local coordinate search is not a global optimizer.
Mitigation: D184 calls the candidate points "local-best under the bounded D183
search" and asks only whether Dynare confirms those same points.

Likelihood-object risk: local-best Dynare mode files could change the estimated
parameter ordering. Mitigation: use the D139A `write_dynare_mode` mapping and
the same D170 Dynare replay template/fixed measurement covariance.

Dynare runtime risk: `-11` after objective extraction is expected. Mitigation:
objective/prior availability, not clean process exit, is the parity gate.

Audit verdict: pass to execute. This is the smallest next diagnostic after D183
that can tell whether the remaining recovery blocker is code-specific or
structural/identification-oriented.

## Planned Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d184_local_best_dynare_replay_and_recovery_blocker_classification_2026_06_29/run/d184_local_best_dynare_replay_and_recovery_blocker_classification.py`
- `.../run/d184_pydsge_true_vs_local_best.tsv`
- `.../run/d184_dynare_true_vs_local_best.tsv`
- `.../run/d184_recovery_blocker_classification.tsv`
- `.../run/d184_local_best_replay_result.json`
- `.../d184_phase_result.md`
- `.../senior_pi_readout_d184.md`
