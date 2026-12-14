# BGS D329 Active-Surface Parameter/Jacobian Audit Plan

Date: 2026-07-02

## Phase Objective

Test the most concrete remaining explanation after the corrected D327-D328
reruns: the pydsge and Dynare artifacts may not be using the same active
parameter surface. D329 compares pydsge active-lambda parameters and derived
bank constants against Dynare D319 `M_.params`, and compares implied
bank-block structural Jacobian coefficients where formulas are available.

This is a package-local diagnostic only. It does not edit source YAML, source
Dynare `.mod`, data, or pydsge package code.

## Entry Conditions

- Corrected D327/D328 now call `mod.set_par` with the D286 active-lambda
  parameter vector.
- D327 still finds matched pre-solution incidence.
- D328 still finds no material state/input vocabulary blocker.
- Corrected D327 structural derivatives show active pydsge coefficients that
  appear inconsistent with D319 Dynare `M_.params` for parameters such as
  `rho_lk`.

## Evidence Contract

Question: Are D325-D328 comparing pydsge and Dynare on the same numerical
parameter surface and derived bank constants?

Baseline/comparator:

- D286 pydsge active-lambda model after `mod.set_par(pars[0], l_max=3,k_max=16)`;
- D319 exact-name and lag-aware Dynare `.mat` result objects;
- corrected D327 pydsge structural derivative table.

Primary criterion:

- compare shared primitive parameters (`theta`, `lamb_cbl`, `rho_lk`, `LEV`,
  `pac`, `rho_g`, `phi_y`, and other D55/D58 dimensions when present);
- compare derived bank constants (`LAMB_K`, `NU_K`, `NU_B`, `NU_N`, `OM`,
  `MU`, `omega`, `KB_Y`, `N_Y`, `N_N`, `x_bar`);
- compare selected bank-block structural coefficients implied by these
  constants;
- classify D319/D325 as same-surface, cross-surface, or blocked by missing
  parameter evidence.

Veto diagnostics:

- pydsge active parameter vector or Dynare `M_.params` cannot be read;
- pydsge model was not reset to D286 active-lambda parameters before comparing;
- comparison ignores `rho_lk`, `theta`, `lamb_cbl`, `LAMB_K`, `NU_K`, and
  `NU_N`;
- structural coefficient rows cannot be computed for the bank block.

Explanatory diagnostics:

- primitive parameter comparison table;
- derived bank constant comparison table;
- structural coefficient comparison table;
- source artifact manifest and phase result.

Nonclaims:

- no final BGS replication;
- no exact OBC validation;
- no paper-error claim;
- no source-code edit;
- no structural QE/CBL effect-size validation;
- no posterior/convergence claim.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D329 explicitly tests whether the current D319/D325 comparator is a wrong baseline. |
| proxy promotion | PASS: parameter agreement would only permit solution-matrix comparison; it would not prove final equivalence. |
| hidden assumption | PASS: pydsge parameters are read after `mod.set_par` with D286 NPZ; Dynare parameters are read from D319 `.mat`. |
| stale context | PASS: D327/D328 were rerun after the active-parameter patch. |
| artifact irrelevance | PASS: the tables directly check the constants that drive the bank-block coefficient gap. |
| stop condition | PASS: close as same-surface cleared, cross-surface blocker, or missing-parameter blocker. |

Audit verdict:

```text
D329_PLAN_AUDIT_PASS_ACTIVE_SURFACE_PARAMETER_JACOBIAN
```

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d329_active_surface_parameter_jacobian_audit_2026_07_02/run/d329_active_surface_parameter_jacobian_audit.py
```
