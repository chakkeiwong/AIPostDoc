# BGS D249 Paper-Shadow Nonzero-Shock Synthetic Parity Ladder Plan

Date: 2026-06-30

## Objective

Run the nonzero-shock synthetic known-truth parity ladder for the D247-promoted
D246 paper-shadow candidate after the D248 zero-shock pass. D249 must generate
finite nonzero synthetic paths from the D246 pydsge surface, evaluate them in
pydsge under the fixed Dynare measurement-covariance contract, and replay the
same synthetic CSV files in the D246 Dynare surface.

This is a committee-submission blocker closure attempt for the independent
synthetic-data / known-truth blocker, but only at the nonzero likelihood-parity
preflight level. It cannot certify posterior recovery, final BGS truth, exact
OBC, effect-size validation, or committee readiness.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: the live candidate is D246, promoted by D247 and zero-shock checked by D248; limited B16 is not the baseline for this run. |
| proxy metric | PASS: nonzero pydsge-Dynare likelihood parity is necessary evidence, not publication-grade validation or posterior recovery. |
| stale synthetic bug | PASS: D249 must use the corrected D191/D192 shock-name-to-`sig_*` mapping, not the older fallback unit-sigma generator. |
| measurement-covariance mismatch | PASS: D249 must preserve the D172/D248 fixed Dynare measurement-covariance contract and must not rebuild `R` from the synthetic sample. |
| environment mismatch | PASS: pydsge runtime uses the BGS py38 environment and inherited D91/D139A compatibility shims through the D248 setup helper. |
| Dynare filename hazard | PASS: runtime `.mod` stems must be short, e.g. `d249s1` and `d249s2`. |
| hidden assumption | PASS: fixed `lamb_cbl=0.149` and `NU_CBL=0` remain D246 candidate assumptions, not final BGS truth. |
| stop condition | PASS: stop only on missing D247/D248 gates, all-scale nonzero simulation failure, nonfinite pydsge evaluation, Dynare parser/objective/prior failure, or likelihood residual above tolerance. |

Audit verdict: proceed with bounded runtime.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Does the D246 paper-shadow candidate preserve pydsge/Dynare same-object likelihood parity on finite nonzero synthetic known-truth paths? |
| baseline/comparator | D248 zero-shock pass and D246 same-surface runtime preflight. |
| primary criterion | At least two finite nonzero synthetic paths; pydsge fixed-R evaluations finite; Dynare parser/objective/prior probe finite; worst absolute pydsge-Dynare implied likelihood residual below `1.0` log unit. |
| veto diagnostics | D247 not promoted, D248 not passed, stale shock-sigma mapping, synthetic flags or nonfinite observations, missing fixed-R contract, Dynare prior failure, residual above tolerance, source YAML/data/model edit, posterior/MCMC. |
| explanatory diagnostics | scale-attempt ladder, shock-sigma mapping rows, observable summaries, pydsge accounting, Dynare accounting, hashes, node card. |
| nonclaims | no publication-grade synthetic recovery, no posterior/MCMC validity, no final candidate decision, no exact OBC, no effect-size validation, no independent regeneration pipeline, no paper-error accusation, no committee-ready final report. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d249_paper_shadow_nonzero_shock_synthetic_parity_ladder_2026_06_30/` |

## Execution Steps

1. Create package-local D249 inputs and scripts from the D246/D248 evidence
   surface.
2. Run subprocess-isolated nonzero simulation probes over a bounded scale
   ladder, using corrected shock-name-to-`sig_*` mapping.
3. For each accepted path, write a synthetic CSV with the D248 first-observation
   convention and evaluate the D246 pydsge likelihood under fixed Dynare `R`.
4. Replay each synthetic CSV in Dynare with short `.mod` stems and extract the
   objective plus initialized prior density.
5. Compare pydsge and Dynare implied likelihoods, write result artifacts, and
   update the gap ledger.
6. If D249 passes, the next frontier is synthetic recovery/equivalent-validation
   for D246. If D249 blocks, repair the exact failed subcriterion before moving
   to posterior or report claims.

## Closure Rule

D249 closes as one of:

- `D249_D246_NONZERO_SYNTHETIC_PARITY_PASS_RECOVERY_STILL_OPEN`;
- `D249_BLOCKED_MISSING_REQUIRED_INPUTS`;
- `D249_BLOCKED_D247_OR_D248_GATE_NOT_PASSED`;
- `D249_BLOCKED_NONZERO_SIMULATION`;
- `D249_BLOCKED_PYDSGE_EVALUATION`;
- `D249_BLOCKED_DYNARE_REPLAY`;
- `D249_NONZERO_SYNTHETIC_PARITY_FAIL`;
- `D249_OVERCLAIM_VETO_FAILED`.
