# BGS D183 Intermediate-Amplitude Recovery And Dynare Parity Plan

Date: 2026-06-29

## Objective

Use the D182 accepted scale-`0.15` synthetic paths to test whether moving above
the low-amplitude `0.1` stability probes changes the independent synthetic-data
blocker:

1. pydsge must evaluate the known generating vector finitely under the
   D172/D173 fixed measurement-covariance contract;
2. bounded local recovery geometry must show whether nearby parameter moves
   still dominate the generating vector;
3. Dynare must replay the same synthetic paths with the same fixed measurement
   covariance and produce likelihoods that match pydsge up to the existing
   D179 tolerance scale.

## Entry Conditions

- D181 classified D173-D180 as low-amplitude stability diagnostics, not full
  known-DGP recovery.
- D182 classified the amplitude ladder as `intermediate_amplitude_feasible`:
  scale `0.15` passed for all three seeds, while scales `0.2` and above
  returned `-11`.
- D179 already showed fixed-R pydsge-Dynare likelihood parity on the longer
  low-amplitude D178 paths.

## Evidence Contract

Question: Do the newly feasible scale-`0.15` synthetic paths preserve
pydsge-Dynare fixed-R likelihood parity, and do they materially improve the
known-truth local recovery geometry?

Baseline/comparators:

- D177 short low-amplitude recovery mean best-minus-true posterior gap:
  `36.484791331936394`.
- D178 longer low-amplitude recovery mean best-minus-true posterior gap:
  `79.0806` total and about `0.160096` per observation.
- D179 worst fixed-R pydsge-Dynare likelihood residual on D178 paths:
  about `4.0843e-05` log units.

Primary pass/narrowing criteria:

- `intermediate_amplitude_parity_pass`: all accepted D182 scale-`0.15` paths
  have finite pydsge true-vector likelihoods and Dynare fixed-R likelihood
  residual below `1.0` log unit, with objective-available teardown warning
  permitted.
- `intermediate_amplitude_recovery_improves`: mean best-minus-true local
  posterior gap per observation is below half the D178 per-observation gap.
- `intermediate_amplitude_recovery_still_open`: parity passes, but recovery
  does not improve enough to close the known-truth blocker.
- `intermediate_amplitude_parity_blocked`: pydsge/Dynare likelihood parity
  fails or required true-vector evaluations are nonfinite.

Veto diagnostics:

- Do not use any path not accepted by D182 as finite/no-flag.
- Do not rebuild measurement covariance from the synthetic sample.
- Do not run posterior/MCMC.
- Do not edit source YAML/data/model files.
- Do not interpret local coordinate search as publication-grade posterior
  recovery.

Explanatory diagnostics:

- accepted local search moves by parameter family;
- total and per-observation best-minus-true gaps;
- Dynare teardown status after objective printing;
- scale-`0.15` observable and shock magnitudes inherited from D182.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim;
- no source YAML/data/model edit.

## Skeptical Plan Audit

Wrong-baseline risk: D183 might be mistaken for full-DGP validation because the
amplitude is larger than D173-D180. Mitigation: D183 labels the scale explicitly
as `0.15 * estimated shock_sigma` and keeps full-DGP validation blocked.

Proxy-metric risk: a local coordinate-search result can diagnose geometry but
cannot prove posterior recovery. Mitigation: local recovery is a narrowing
diagnostic only; publication-grade recovery remains a later posterior or
identification protocol.

Likelihood-object risk: pydsge could silently rebuild measurement covariance
from synthetic data, reproducing the D171 failure. Mitigation: D183 uses the
D170 Dynare measurement errors to set fixed `R`, exactly as D172/D173/D179 did.

Dynare runtime risk: Dynare may return `-11` after printing an objective.
Mitigation: classify objective-available teardown separately from likelihood
parity.

Artifact-answer risk: a recovery-only run would not answer the independent
cross-implementation blocker. Mitigation: D183 bundles pydsge recovery geometry
and Dynare replay on the same paths.

Audit verdict: pass to execute. The plan is bounded, package-local, and directly
answers the D182-nominated frontier.

## Fixable Packaging Repair After First Launch

The first D183 launch reached finite pydsge true-vector evaluations and local
recovery geometry, but Dynare stopped before objective evaluation because the
package-local `.mod` filenames were too long. This is a packaging blocker, not
a scientific parity result. The repair is to rerun the same D183 evidence
contract with short Dynare stems such as `d183s1`, `d183s2`, and `d183s3`, while
leaving the synthetic paths, fixed measurement covariance, mode file, and
source model unchanged.

## Planned Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29/run/d183_intermediate_amplitude_recovery_and_dynare_parity.py`
- `.../run/d183_true_vector_reproduction.tsv`
- `.../run/d183_profile_grid.tsv`
- `.../run/d183_local_search_summary.tsv`
- `.../run/d183_pydsge_fixed_R_accounting.tsv`
- `.../run/d183_dynare_fixed_R_accounting.tsv`
- `.../run/d183_parity_summary.tsv`
- `.../run/d183_intermediate_amplitude_result.json`
- `.../d183_phase_result.md`
- `.../senior_pi_readout_d183.md`
- `.../d183_gap_ledger_update.md`
