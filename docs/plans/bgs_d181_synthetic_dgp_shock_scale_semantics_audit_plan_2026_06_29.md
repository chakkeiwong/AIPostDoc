# BGS D181 Synthetic DGP Shock-Scale Semantics Audit Plan

Date: 2026-06-29

## Objective

Audit whether the D173-D180 synthetic recovery diagnostics are full
known-DGP draws from the selected model or low-amplitude stability probes.
This determines how the committee report should describe the synthetic blocker.

## Entry Evidence

- D173 and D178 generated accepted nonzero synthetic samples using `scale=0.1`.
- D173 attempted `scale=0.25` and received `-11` process exits before usable
  JSON for both tested seeds.
- D179 showed pydsge-Dynare fixed-R likelihood parity on the accepted D178
  samples.
- D180 showed the local recovery gap mostly scales per observation, but
  recovery remains open.

## Evidence Contract

Question: Do D173-D180 constitute a full publication-grade known-truth
synthetic recovery exercise, or a low-amplitude mechanics/parity/recovery
diagnostic?

Primary diagnostic:

- inspect the local simulation probe code for how residual shocks are drawn;
- verify whether residuals are generated as `scale * estimated shock_sigma`;
- summarize accepted and rejected scales in D173 and D178;
- classify the committee claim boundary.

Pass/decision criteria:

- `low_amplitude_stability_probe_not_full_known_dgp`: accepted paths use
  `scale < 1` multiplying estimated shock standard deviations, while larger
  scales are rejected or untested.
- `full_dgp_semantics_supported`: accepted paths use the model's declared
  innovation distribution without shrinkage, or a source-backed argument shows
  the scale convention is itself the DGP.
- `semantics_audit_blocked`: required code/results are missing.

Veto diagnostics:

- Do not treat low-amplitude paths as publication-grade known-truth recovery.
- Do not discard their parity evidence.
- Do not run unbounded MCMC or source edits.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee readiness;
- no final BGS truth;
- no paper-error claim.

## Planned Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d181_synthetic_dgp_shock_scale_semantics_audit_2026_06_29/run/d181_synthetic_dgp_shock_scale_semantics_audit.py`
- `.../run/d181_scale_semantics_rows.tsv`
- `.../run/d181_scale_attempt_summary.tsv`
- `.../run/d181_synthetic_dgp_shock_scale_semantics_audit_result.json`
- `.../d181_phase_result.md`
- `.../senior_pi_readout_d181.md`

## Skeptical Plan Audit

Wrong-baseline risk: We could confuse `pydsge` internal shock convention with
our probe's external stability scale. Mitigation: inspect only the local probe
code and preserved scale-attempt artifacts; do not claim more about pydsge
than the local code proves.

Proxy-metric risk: scale acceptance is not model validity. Mitigation: use it
only to classify the synthetic validation boundary.

Artifact-answer risk: a scale table alone may be cryptic. Mitigation: write a
committee-readable claim-boundary paragraph.

Audit verdict: pass to execute. The audit is bounded, source-local, and
directly affects the committee-submission blocker.
