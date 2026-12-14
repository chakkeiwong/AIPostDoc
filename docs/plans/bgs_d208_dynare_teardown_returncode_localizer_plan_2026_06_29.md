# BGS D208 Dynare Teardown Return-Code Localizer Plan

## Objective

Localize the recurring Dynare `-11` return code in the selected-point replay
path used by the synthetic validation evidence. The goal is not to rerun
posterior estimation. The goal is to decide whether `-11` is a harmless
post-objective teardown artifact, an estimation-command failure after objective
printing, or a blocker for an independent committee pipeline.

## Skeptical Plan Audit

Audit verdict: pass for a bounded runtime localizer.

The plan avoids a broad Dynare debugging run. It uses one already accepted
D198 scale-consistent synthetic sample and creates package-local `.mod`
variants. The comparison target is the printed initial objective and process
return code, not posterior quality.

Material risks checked:

- wrong baseline: use D198 `scale_consistent_truth`, not a pre-D198
  misdeclared synthetic truth;
- proxy metric drift: a clean exit does not prove posterior validity; it only
  improves automation reliability;
- missing stop condition: stop after a small command-variant matrix;
- hidden assumption: do not assume `-11` is harmless merely because the
  objective prints; test whether post-Dynare markers execute;
- environment mismatch: run only package-local copies under the same Octave
  and Dynare path as prior diagnostics;
- artifact mismatch: preserve stdout/stderr, local `.mod` variants, matrix,
  and interpretation.

## Evidence Contract

Question: In the selected-point Dynare replay path, does `-11` occur before or
after usable objective extraction, and is there a minimal command variant that
preserves the objective while returning cleanly?

Baseline: D198 scale-consistent truth replay for seed `19603`, which prints
the objective and prior-compatible likelihood but returns `-11`.

Primary criterion:

- D208 may classify the teardown as locally repaired only if a package-local
  variant prints the same initial objective within tolerance and returns code
  `0`.

Veto diagnostics:

- parser fails;
- no initial objective can be parsed;
- objective differs materially from D198 baseline;
- no variant executes the post-Dynare marker, meaning the crash happens inside
  the Dynare call before normal Octave control returns.

Explanatory diagnostics:

- command string and options;
- return code;
- marker printed after the Dynare call;
- objective value and residual against baseline;
- stderr warning fingerprint.

Nonclaims:

- no posterior/MCMC validity;
- no final BGS truth;
- no committee submission readiness;
- no publication-grade synthetic recovery.

## Required Artifacts

- D208 command-variant matrix TSV;
- D208 result JSON;
- D208 phase result;
- D208 gap-ledger update;
- D208 senior-PI readout;
- D208 node card;
- master-program update;
- monograph refresh only if the result changes reader-facing claims.

## Stop Conditions

Stop after the bounded variants finish or timeout. Do not edit source YAML,
source data, or source model files. Do not launch posterior/MCMC.
