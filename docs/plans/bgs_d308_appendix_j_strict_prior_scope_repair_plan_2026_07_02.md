# BGS D308 Appendix J Strict Prior-Scope Repair Plan

Date: 2026-07-02

## Objective

Repair the D306 Appendix J caveat. D306 successfully built finite pre-crisis
Appendix J data-window/no-balance-sheet-observable seeds, but the generated
J YAML still retained several balance-sheet and purchase-process prior rows.
D308 reruns only the bounded seed preflight after robustly removing the
Appendix-J-excluded estimation-prior rows while preserving calibration values
needed for parsing.

Endpoint:

```text
D308_APPENDIX_J_STRICT_PRIOR_SCOPE_REPAIR_PASS
D308_APPENDIX_J_STRICT_PRIOR_SCOPE_REPAIR_PARTIAL
D308_APPENDIX_J_STRICT_PRIOR_SCOPE_REPAIR_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the Appendix J finite seed be made consistent with the D306 source contract by removing the intended Fed-balance-sheet/CBL/purchase prior rows from estimation while preserving calibration and finite setup? |
| baseline/comparator | D306 J seeds, official Appendix J text, captured benchmark YAML/data, D91 pydsge compatibility shim. |
| primary criterion | Both Appendix J endpoints parse in pydsge, load the 1983Q1--2008Q2 and 1983Q1--2008Q3 eight-observable data windows, remove the intended prior rows, and return finite prior/likelihood/posterior-kernel values at declared local prior means. |
| intended removed prior rows | `rho_cbl`, `rootb1`, `rootb2`, `rootk1`, `rootk2`, `sig_cbl`, `sig_qe_b`, `sig_qe_k`, `lamb_cbl`. |
| required retained calibration | calibration/parameter values for CBL and purchase-root symbols may remain if needed to parse equations and parafunctions; they are not estimated-prior rows in strict J. |
| veto diagnostics | Any removed prior row remains in `mod.prior_names`; any expected J observable mismatch; missing test vector; nonfinite prior, likelihood, or posterior kernel; treating finite setup as posterior/table/figure replication. |
| explanatory diagnostics | YAML patch matrix, prior-name before/after comparison, observable list, row count, lprior/llike/lprob, and exact nonclaims. |
| not concluded | No Appendix J posterior, Table J.4/J.5 replication, Figure J.11/J.12 replication, OBC validation, structural effect-size validation, or paper-error claim. |
| artifact | D308 package with strict J YAML/data copies, result JSON, route matrix, patch matrix, phase result, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D306's explicit caveat and official Appendix J text, not from old D131. |
| proxy promotion | PASS: finite setup remains a seed only. |
| hidden assumptions | PASS: calibration symbols may remain; only estimation-prior scope is being repaired. |
| stale context | PASS: runs after D306/D307 and integrates only if the J caveat changes. |
| artifact irrelevance | PASS: directly tests the known D306 prior-scope failure. |
| stop condition | PASS: pass only if both endpoints satisfy observable, removed-prior, and finite checks; otherwise write exact blocker. |

Audit verdict:

```text
D308_PLAN_AUDIT_PASS_APPENDIX_J_PRIOR_SCOPE_REPAIR
```

## Allowed

- Package-local YAML/data copies.
- Bounded pydsge parse/setup/finite-probability diagnostics.
- Source/code inspection and report/gate patches if material.

## Forbidden

- Source YAML/data/model edits.
- MCMC, posterior sampling, mode optimization, or counterfactuals.
- Appendix J posterior/table/figure, structural QE effect-size, paper-error, or final full-BGS claims.
