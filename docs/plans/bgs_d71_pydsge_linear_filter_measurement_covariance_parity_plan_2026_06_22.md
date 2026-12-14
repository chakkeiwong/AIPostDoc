# BGS D71 Pydsge Linear-Filter And Measurement-Covariance Parity Plan

Date: 2026-06-22

Parent phase: D70 data-window and filter alignment repair.

## Objective

Determine whether the remaining D63/D64 pydsge-Dynare log-kernel gap after D70
is primarily explained by filter/objective-kernel semantics rather than by data
window, parameter projection, or prior-density accounting.

D70 repaired the pydsge 187-row sample window and showed that the log-kernel gap
does not shrink. D71 must now separate:

- pydsge default `TEnKF` reduced-form likelihood versus pydsge `linear=True`
  KalmanFilter likelihood;
- pydsge measurement covariance `filter.R`;
- Dynare candidate measurement-error structure, if any;
- Dynare `lik_init=2` and `prefilter=0` likelihood setup;
- remaining deeper model-equation/objective-kernel mismatch.

D71 is a bounded no-MCMC diagnostic and repair phase. It must not claim
posterior validity, convergence, final BGS truth, or pydsge-Dynare equivalence.

## Entry Conditions

| condition | status |
| --- | --- |
| D63/D64 finite Dynare candidate artifacts exist | satisfied |
| D68 restricted pydsge surfaces instantiate | satisfied |
| D69 component decomposition exists | satisfied |
| D70 repaired 187-row pydsge window is finite | satisfied |
| filter/covariance parity exists | not satisfied; D71 may only repair or classify |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Are the D63/D64 pydsge-Dynare log-kernel gaps mainly due to pydsge TEnKF/reduced-form filtering or measurement-covariance semantics? |
| baseline/comparator | D70 repaired 187-row pydsge components; D63/D64 Dynare mode/MH artifacts and estimation options |
| primary pass/fail criterion | table of projected-mode pydsge `lprior`, `llike`, `lprob`, and `get_ll` under at least TEnKF/reduced-form and Kalman/linear filter settings, with explicit `filter.R` variants and Dynare measurement-error audit |
| veto diagnostics | source YAML/data/model edits; missing artifacts; incomplete parameter projection; nonfinite all filter variants; pretending stochastic TEnKF diagnostics certify Dynare parity; claiming equivalence from a single filter/covariance match without review |
| explanatory diagnostics | pydsge filter class, `linear`, `reduced_form`, state/covariance dimensions, measurement covariance diagonal values, Dynare `varobs`, shocks, estimated shock stderr rows, absence/presence of measurement-error rows, `lik_init`, `prefilter` |
| nonclaims | no posterior validity, no convergence, no final BGS truth, no MCMC, no shock extraction, no counterfactual, no pydsge-Dynare equivalence unless a later strict gate passes |
| preserving artifact | D71 package with harness, JSON/TSV diagnostics, phase result, gap ledger/readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| use D70 repaired 187-row explicit window | D70 pass | aligns pydsge row count with Dynare `nobs=187` | author pydsge script may intentionally use 186 rows | retain author-186 values as comparator, but use 187 for parity baseline | reviewed baseline |
| evaluate at projected Dynare modes | D68/D69 projection complete | removes parameter-vector mismatch from first-order explanation | projected mode still belongs to Dynare candidate surface, not pydsge mode | preserve projection completeness and do not claim pydsge optimum | reviewed baseline |
| test `linear=True` pydsge KalmanFilter | pydsge `prep_estim` source chooses KalmanFilter when `linear=True` | closest pydsge analogue to Dynare linear Kalman likelihood | pydsge linear implementation may still differ from Dynare initialization | record filter internals and compare only as bounded diagnostic | hypothesis |
| test pydsge measurement covariance variants | pydsge author script sets `filter.R=create_obs_cov(1e-1)` and scales FFR | missing or different measurement errors can shift likelihood massively | zero or near-zero covariance may make likelihood nonfinite or unfair | bounded variants: author R, no R/default, diagonal scale alternatives if stable | hypothesis |
| no Dynare rerun unless needed | D71 first compares existing Dynare witnesses and source `.mod` structure | avoids optimizer/posterior drift | existing MH `logpo2` witness may not isolate likelihood from prior | compare to mode `fval`, MH-mode `fval`, and chain max separately | reviewed baseline |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D70 repaired 187-row pydsge components are the parity baseline; author-186 remains comparator only |
| proxy promoted to proof | PASS: filter/covariance diagnostics can classify gap drivers but cannot certify full equivalence |
| missing stop conditions | PASS: stop/classify on source-edit risk, missing artifacts, nonfinite all variants, or unsupported equivalence claim |
| unfair comparison | PASS_WITH_LIMIT: D63/D64 are restricted 43D finite-family surfaces, not full 54-parameter BGS |
| hidden assumptions | PASS_WITH_RISK: pydsge and Dynare Kalman initializations may still differ; D71 must record this as a possible next blocker |
| stale context | PASS: master row `0.859ET-T` names this exact frontier after D70 |
| artifact would not answer question | PASS: component-by-filter and covariance tables directly answer whether the gap follows filter/covariance settings |

Verdict:

```text
PASS_TO_EXECUTE_D71_BOUNDED_FILTER_COVARIANCE_PARITY_DIAGNOSTICS
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D71-A | audit D70/D68/D63/D64 source paths and hashes | source audit TSV |
| D71-B | parse Dynare candidates for `varobs`, `shocks`, `stderr`, estimated-parameter shock rows, and measurement-error rows | Dynare measurement audit TSV |
| D71-C | evaluate pydsge projected-mode components on the repaired 187-row sample under TEnKF reduced-form author covariance | component-by-filter TSV |
| D71-D | evaluate pydsge projected-mode components under `linear=True` KalmanFilter where feasible, using the same 187-row data and author covariance | component-by-filter TSV |
| D71-E | test bounded measurement covariance variants only if source/code evidence supports them: author covariance, no covariance override/default, and zero-measurement-error attempt if finite | covariance variant TSV |
| D71-F | classify the remaining gap as TEnKF/Kalman, measurement covariance, initialization, Dynare objective accounting, or deeper model-equation gap | phase result and gap ledger |
| D71-G | update master program and senior-PI readout | master row updated, readout written |

## Allowed

- Package-local scripts and output artifacts.
- Bounded pydsge setup/component calls.
- Read-only Dynare artifact inspection.
- Claude read-only review if the filter/covariance classification is ambiguous.

## Forbidden

- Source YAML/data/model edits.
- Optimizer branching.
- Posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth.
- pydsge-Dynare equivalence claims unless a later strict gate passes.
