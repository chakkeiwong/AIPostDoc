# BGS D73 D64 Filter/State-Space And Measurement-Accounting Repair Plan

Date: 2026-06-22

Parent phase: D72 objective-accounting and measurement-error bridge.

## Objective

Explain or narrowly classify why the D72 initialization-accounting bridge nearly
closes D63 but fails for D64.

D72 established:

```text
D63 pydsge lprob = -1330.7545293264704
D63 Dynare lik_init=1/3 no-MCMC objective = -1331.0771
D63 residual = about 0.3226

D64 pydsge lprob = -1112.8903538223078
D64 Dynare lik_init=2 no-MCMC objective = -1138.6238
D64 Dynare lik_init=1/3 no-MCMC objective = -1083.3226
D64 residuals = about +25.73 versus lik_init=2 and -29.57 versus lik_init=1/3
```

D73 treats D63 as the control near-match and D64 as the live mismatch. The
phase must inspect source/code/state-space/accounting deltas before any runtime
variant. It must not branch into broad candidate search.

## Entry Conditions

| condition | status |
| --- | --- |
| D72 split verdict exists | satisfied |
| D63 near-match under `lik_init=1/3` exists | satisfied |
| D64 remains unresolved under all tested `lik_init` values | satisfied |
| D71 pydsge Kalman/QE-covariance frontier exists | satisfied |
| source YAML/data/model edits allowed | not allowed |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | What D64-specific state-space, measurement, covariance, parameter-surface, or objective-accounting difference explains why the D63 initialization bridge fails for D64? |
| exact baseline/comparator | D63 package-local finite-family candidate under D71/D72 pydsge Kalman/QE covariance and D72 Dynare `lik_init=1/3` no-MCMC near-match; D64 package-local finite-family candidate under the same accounting harness |
| primary criterion | A D73 delta table that identifies either a quantitatively plausible D64-specific mismatch node or a precise unresolved blocker after inspecting D63-vs-D64 pydsge/Dynare state-space, observable, shock-covariance, measurement, active/fixed parameter, and `lik_init` evidence |
| diagnostics that can veto | missing D63/D64 artifacts; incomplete mode projection; nonfinite pydsge components; package-local variant without source/code delta rationale; source YAML/data/model edits; posterior/MCMC; broad optimizer branching; treating a small diagnostic as equivalence |
| explanatory diagnostics | pydsge filter attributes and matrix shapes/norms; pydsge covariance and prior rows; Dynare `M_`, `oo_`, `options_`, `bayestopt_`, and decision-rule fields; D63-vs-D64 key parameter values; no-MCMC `lik_init` objective table; measurement equations and covariance rows |
| what will not be concluded | no final BGS truth, no posterior validity, no convergence, no shock/counterfactual readiness, no pydsge-Dynare equivalence, no unique full 54-parameter BGS model |
| preserving artifact | D73 package with scripts, TSV/JSON diagnostics, node cards if any, phase result, gap ledger/readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D63 is the control case | D72 near-match residual about 0.32 under `lik_init=1/3` | it is the same code family but a nearly bridged objective | D63 may match accidentally | compare state-space/accounting deltas and keep non-equivalence label | reviewed baseline |
| D64 is the treatment case | D72 failed both `lik_init=2` and `lik_init=1/3` | it is the remaining live mismatch after D72 | mismatch may be a hidden pydsge/Dynare constant rather than model content | compare D63-vs-D64 differences under same harness before variants | reviewed baseline |
| inspect state-space and measurement surfaces before variants | D72 split verdict | prevents blind tuning and identifies plausible causal deltas | internal matrices may be hard to compare across implementations | start with robust shape/norm/signature tables | reviewed default |
| focus on active `pac`/`theta` versus active `phi_y`/`LEV` | D63/D64 candidate-family definitions | this is the main candidate-surface difference after D65-D68 | other fixed support changes may dominate | produce full active/fixed and key-parameter delta table | hypothesis |
| no posterior/MCMC | D61/D72 boundary and user authorization limits | objective-accounting repair does not require posterior sampling | runtime success could be mistaken for posterior evidence | only no-MCMC or direct component diagnostics | reviewed boundary |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D63 near-match and D64 unresolved are exactly the D72 outputs to explain |
| proxy promoted to proof | PASS: objective diagnostics can nominate a mismatch node only; they cannot certify equivalence or final BGS truth |
| missing stop conditions | PASS: stop or classify on missing artifacts, incomplete projections, nonfinite components, unsupported variants, or source-edit risk |
| unfair comparison | PASS_WITH_LIMIT: D63 and D64 are different restricted 43-row surfaces; D73 uses D63 only as a control diagnostic, not as truth |
| hidden assumptions | PASS_WITH_RISK: pydsge and Dynare may use different constants or Kalman-state conventions; D73 records unresolved constants rather than forcing a match |
| stale context | PASS: master row `0.859ET-V` names this frontier immediately after D72 |
| artifacts would not answer question | PASS: state-space, measurement, covariance, parameter-surface, and `lik_init` tables directly target the D64-only split verdict |

Verdict:

```text
PASS_TO_EXECUTE_D73_BOUNDED_D64_STATE_SPACE_AND_ACCOUNTING_DIAGNOSTICS
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D73-A | create package-local D73 directory and source artifact audit | source audit TSV |
| D73-B | compare D63/D64 candidate-surface deltas: active/fixed rows, key parameters, priors, observables, data, and measurement equations | surface delta TSV |
| D73-C | load D63/D64 pydsge restricted surfaces under the D71 Kalman/QE-covariance frontier and extract robust filter/state-space signatures | pydsge state-space TSV/JSON |
| D73-D | inspect Dynare result/mode/MH structures for `M_`, `oo_`, `options_`, shock covariance, decision-rule dimensions, and mode/covariance signatures | Dynare structure TSV/JSON |
| D73-E | build a D63-vs-D64 mismatch-classification table using D72 `lik_init` evidence plus D73 state/covariance/surface diagnostics | classification TSV |
| D73-F | only if D73-B through D73-E identify a source/code-backed local variant, run a bounded no-MCMC variant; otherwise classify next node without runtime | optional no-MCMC evidence or explicit no-variant reason |
| D73-F2 | if `estimated_params` measurement-error rows change the Bayesian mode dimension, test only source-code-backed calibrated measurement covariance routes: a `shocks`-block observable-variance route or a package-local generated-driver `M_.H` injection before the likelihood call | calibrated-H probe TSV/JSON or exact blocker |
| D73-G | write phase result, gap ledger/readout, and master-program update | close artifacts |

## Mid-Phase Repair Note

The first D73 measurement-error variant used `estimated_params; stderr
<observable>, <value>;`. Dynare parsed the variants, but runtime blocked before
the initial objective with:

```text
Estimation must be either fully ML or fully Bayesian. Maybe you forgot to
specify a prior distribution.
```

That is a useful negative result, not a valid calibrated measurement-error
bridge. It changes the estimated-parameter structure and cannot be compared to
the existing 43-row Bayesian mode files. D73-F2 therefore restricts the
remaining measurement-accounting probe to calibrated `M_.H` routes that preserve
the original mode dimension.

## Allowed

- Package-local scripts, copies, node cards, and diagnostic outputs.
- Read-only source YAML/data/model/MAT/log inspection.
- Bounded pydsge component and state-space inspection using the D68 compatibility
  shims.
- Bounded no-MCMC Dynare diagnostics only after a source/code-backed delta
  rationale exists.
- Claude read-only review if classification remains ambiguous.

## Forbidden

- Source YAML/data/model edits.
- Blind optimizer branching.
- Posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth.
- pydsge-Dynare equivalence claims.
- Treating D73 phase close as overall D61 project completion unless final code
  and final doc gates pass.
