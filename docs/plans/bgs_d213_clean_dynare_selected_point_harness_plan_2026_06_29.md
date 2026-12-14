# BGS D213 Clean Dynare Selected-Point Harness Plan

## Objective

Promote the D212 clean Dynare objective extraction repair from a single
selected point to the full D198 selected-point matrix. D198 contains twelve
accepted-amplitude selected-point replays: three seeds and four comparison
points per seed. Each full Dynare `estimation(...)` replay printed a usable
objective but returned `-11`. D213 tests whether the D212 lower-level Dynare
route can cleanly replay all twelve selected points.

This is a package-local harness preflight only. It must not edit source YAML,
source data, source model files, or Dynare installation files.

## Skeptical Plan Audit

Audit verdict: pass for bounded validation-harness preflight.

Risks checked:

- Wrong baseline: use the D198 scale-consistent synthetic truth repair matrix,
  not pre-D198 misdeclared synthetic data.
- Proxy metric drift: clean selected-point replay is an implementation and
  harness result, not posterior validation or final BGS validation.
- Hidden assumption: D212 passed one row only. D213 must test all twelve D198
  rows before saying the clean route is reusable for the limited
  accepted-amplitude harness.
- Environment mismatch: copy the exact D198 package-local `.mod`, CSV, mode
  files, and generated Dynare packages into a D213 package-local directory.
- Stop condition: stop after the twelve selected-point objective replays or
  timeout. Do not start MCMC/posterior or optimizer branching.
- Artifact mismatch: preserve row matrix, logs, result JSON, phase result,
  node card, senior-PI readout, and master-plan update.

## Evidence Contract

Question: Does the clean lower-level Dynare route reproduce the D198 selected
objective and likelihood evidence for all twelve accepted-amplitude selected
points?

Baseline: D198 selected-point matrix:

- seeds: `19601`, `19602`, `19603`;
- points: `full_sigma_truth`, `scale_consistent_truth`,
  `d196_local_best`, `d197_joint_endpoint`;
- D198 printed Dynare objective and pydsge likelihood columns.

Primary promotion criterion:

- Every row must return code `0`, have Dynare `info0=0`, reproduce the D198
  printed objective within `1e-3` log-posterior units, and keep the
  clean-Dynare-minus-pydsge likelihood residual within `1e-3` log-likelihood
  units.

Veto diagnostics:

- missing `.mod`, CSV, mode file, generated package, or generated driver;
- lower-level initialization failure;
- nonfinite objective or likelihood;
- positive Dynare `info` code;
- objective residual above `1e-3`;
- pydsge-Dynare likelihood residual above `1e-3`;
- process timeout or nonzero return code.

Explanatory diagnostics:

- direct log posterior, prior log density, and direct likelihood;
- residual against D198 printed objective;
- residual against pydsge likelihood;
- row-level classification and stdout/stderr paths.

Nonclaims:

- no posterior/MCMC validity;
- no final BGS candidate selection;
- no final committee submission readiness;
- no publication-grade synthetic recovery;
- no full-amplitude B16 DGP certification.

## Required Artifacts

- `run/d213_clean_dynare_selected_point_harness.py`
- `run/d213_clean_dynare_selected_point_matrix.tsv`
- `run/d213_clean_dynare_selected_point_harness_result.json`
- per-row generated init-only and lower-level scripts under `local_inputs/`
- per-row stdout/stderr logs under `run/logs/`
- `d213_phase_result.md`
- `d213_gap_ledger_update.md`
- `senior_pi_readout_d213.md`
- `node_cards/d213_node_001_clean_selected_point_harness.md`
- master-program update
- report refresh if the result changes committee-facing claims

## Stop Conditions

Stop after all twelve selected-point rows finish, fail, or time out. Do not
run posterior/MCMC. If any row fails, classify the exact row-level blocker and
leave the clean route as a partial harness component.
