# BGS D177 Synthetic Known-Truth Recovery Preflight Plan

Date: 2026-06-29

## Objective

Use the D172-D173 fixed-measurement-covariance synthetic likelihood parity as a base and run a bounded preflight for publication-grade synthetic known-truth recovery.

D177 is not a full posterior or publication-grade recovery protocol. It is a discriminating preflight that asks whether the true synthetic parameter vector is locally recoverable under the current likelihood/prior object, and if not, which mechanism explains the failure.

## Entry Evidence

- D172 fixed pydsge synthetic evaluation to the D139A/Dynare measurement covariance and reduced the zero-shock synthetic likelihood residual to about `4.96e-05`.
- D173 generated two finite nonzero synthetic paths at scale `0.1`; pydsge-Dynare likelihood residuals were about `3.06e-05` and `5.82e-06`.
- D173 local perturbation checks did not show the true vector beating all nearby perturbations.
- D176 integrated this state into the monograph and left publication-grade known-truth recovery open.

## Evidence Contract

Question: On the D173 finite synthetic paths and fixed-R likelihood object, is the true B16 synthetic vector locally favored or locally recoverable under a bounded diagnostic? If not, is the failure best explained by finite-sample noise, weak identification, prior pull, parameter scaling, or a runtime/protocol blocker?

Baseline/comparator: D173 true vector evaluation and D173 local perturbation table.

Primary preflight criteria:

- D177 must produce a deterministic profile table around the true vector for selected parameters and directions.
- D177 must produce a bounded local-search table from multiple starts around the true vector.
- D177 must classify the known-truth blocker into one of:
  - `local_recovery_preflight_pass_next_posterior_protocol`;
  - `finite_sample_or_weak_identification_recovery_not_expected_yet`;
  - `prior_pull_or_transform_geometry_blocks_recovery_claim`;
  - `runtime_or_protocol_blocker`;
  - `implementation_inconsistency_regression`.

Veto diagnostics:

- pydsge fixed-R likelihood at the D173 true vector cannot be reproduced.
- D173 finite synthetic CSV/array inputs cannot be read.
- Any run silently recomputes measurement covariance from the synthetic sample instead of holding fixed-R.
- Local search uses source YAML/data/model edits or unbounded posterior/MCMC.

Explanatory diagnostics:

- one-dimensional likelihood and posterior profiles around the true vector;
- local-search improvement over the true vector;
- which parameters move when the objective improves;
- whether improvement is likelihood-driven or prior-driven;
- whether search results are stable across seeds `17301` and `17302`.

Nonclaims:

- no publication-grade posterior validity;
- no committee readiness;
- no final BGS truth;
- no strong known-truth recovery unless a later full protocol passes;
- no source YAML/data/model edits;
- no unbounded MCMC.

## Planned Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d177_synthetic_known_truth_recovery_preflight_2026_06_29/run/d177_synthetic_known_truth_recovery_preflight.py`
- `.../run/d177_profile_grid.tsv`
- `.../run/d177_local_search_summary.tsv`
- `.../run/d177_recovery_classification.tsv`
- `.../run/d177_synthetic_known_truth_recovery_preflight_result.json`
- `.../d177_phase_result.md`
- `.../senior_pi_readout_d177.md`
- `.../node_cards/d177_node_001_synthetic_known_truth_recovery_preflight.md`

## Skeptical Plan Audit

Wrong-baseline risk: D177 must inherit D173's fixed-R synthetic likelihood object, not the earlier collapsed synthetic covariance object. Mitigation: script must set fixed-R from the Dynare measurement errors before every evaluation.

Proxy-metric risk: A local optimizer improving over the true vector is not proof that the true vector is wrong; a finite synthetic sample often has its sample optimum away from the data-generating vector. Mitigation: classify as local preflight only and separate likelihood movement from recovery claims.

Hidden-assumption risk: The prior can dominate short synthetic samples. Mitigation: record likelihood and prior separately and classify prior pull when present.

Environment risk: pydsge transition simulation previously segfaulted at scale `0.25`. D177 uses the already accepted D173 scale-`0.1` synthetic files and does not run new high-scale generation.

Runtime risk: Full posterior/MCMC is too large and forbidden for this preflight. Mitigation: use bounded deterministic profiles and small local-search diagnostics only.

Artifact-answer risk: A table of numbers is not useful unless it names the next gate. Mitigation: write a classification table and senior-PI readout.

Audit verdict: pass to execute. The plan is narrow enough to produce useful evidence without pretending to close publication-grade synthetic recovery.
