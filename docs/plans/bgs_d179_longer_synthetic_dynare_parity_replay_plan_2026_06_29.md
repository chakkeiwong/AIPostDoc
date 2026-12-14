# BGS D179 Longer Synthetic Dynare Parity Replay Plan

Date: 2026-06-29

## Objective

Follow D178 by testing whether the longer accepted synthetic samples still
define the same fixed-measurement-covariance likelihood object in pydsge and
Dynare. This is a parity check, not posterior recovery.

## Entry Evidence

- D172 fixed the zero-shock synthetic likelihood-object mismatch by forcing
  pydsge to use the same fixed measurement-error covariance as Dynare.
- D173 showed fixed-R pydsge-Dynare likelihood residuals of about `3.06e-05`
  and `5.82e-06` on two finite nonzero-shock 186-observation paths.
- D177 showed the true-vector pydsge likelihoods reproduce D173 exactly but
  are not locally posterior-dominant on those finite samples.
- D178 generated three longer finite, nonzero, no-flag pydsge synthetic
  samples and found the local recovery gap increased rather than disappeared.

## Evidence Contract

Question: On the accepted D178 longer synthetic samples, do pydsge and Dynare
still agree on the fixed-R likelihood object at the true vector?

Comparator: D173 nonzero fixed-R pydsge-Dynare parity ladder.

Primary criterion:

- Dynare parses and evaluates each selected long-sample replay without MCMC.
- Dynare prior density is extracted from the generated prior definition.
- The implied Dynare likelihood matches the pydsge fixed-R likelihood to
  `abs residual < 1.0` log unit for all accepted D178 samples.
- If Dynare prints the initial objective and produces the prior definition but
  exits later with the known package-local teardown/save `-11` class, classify
  the likelihood-object evidence separately as `parity pass with teardown
  warning`; do not misclassify it as a likelihood residual failure.

Veto diagnostics:

- Any source YAML/data/model file is edited.
- Any unbounded posterior/MCMC is launched.
- pydsge rebuilds measurement covariance from the synthetic sample.
- Any D178 flagged/nonfinite sample is used as evidence.
- Dynare parser or objective replay fails before a finite initial objective is
  printed for a selected sample.

Explanatory diagnostics:

- sample length and seed;
- pydsge true-vector likelihood and prior;
- Dynare initial log posterior or likelihood;
- Dynare prior density and implied likelihood;
- pydsge-minus-Dynare likelihood residual.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior convergence;
- no committee readiness;
- no final BGS truth;
- no proof that the paper is right or wrong.

## Planned Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d179_longer_synthetic_dynare_parity_replay_2026_06_29/run/d179_longer_synthetic_dynare_parity_replay.py`
- `.../run/d179_pydsge_longer_fixed_R_accounting.tsv`
- `.../run/d179_dynare_longer_synthetic_accounting.tsv`
- `.../run/d179_longer_synthetic_parity_summary.tsv`
- `.../run/d179_longer_synthetic_dynare_parity_replay_result.json`
- `.../d179_phase_result.md`
- `.../senior_pi_readout_d179.md`
- `.../d179_gap_ledger_update.md`

## Skeptical Plan Audit

Wrong-baseline risk: The D179 replay could accidentally use a different model
or measurement object than D178. Mitigation: use the D170/D139A mode and mod
surface and preserve the same fixed-R covariance parsed from the D170 Dynare
replay.

Proxy-metric risk: A long-sample parity pass would not close known-truth
recovery. Mitigation: classify only cross-software likelihood-object parity
and keep the synthetic recovery blocker open unless a later recovery protocol
passes.

Hidden-default risk: synthetic dates are artificial and longer than the
historical BGS sample. Mitigation: state that D179 is a likelihood-object
diagnostic, not an empirical historical-data claim.

Artifact-answer risk: generated tables alone would not answer the committee
question. Mitigation: write explicit pass/block classification and next
frontier.

Audit verdict: pass to execute. D179 is bounded and directly discriminates
whether the D178 recovery issue is a cross-software likelihood parity problem.

## Post-First-Run Classifier Repair

The first D179 run produced finite Dynare initial objective values, successful
prior probes, and pydsge-Dynare likelihood residuals below `4.1e-05` on all
three longer samples, while Dynare returned `-11` after printing the objective.
That is the known objective-available teardown class, not a likelihood-object
parity failure. The script classifier is therefore repaired to distinguish
`objective_available_with_teardown_warning` from `objective_unavailable`.
