# BGS D72 Objective-Accounting And Measurement-Error Bridge Plan

Date: 2026-06-22

Parent phase: D71 pydsge linear-filter and measurement-covariance parity.

## Objective

Explain, bridge, or precisely classify the remaining 24-26 pydsge-Dynare
log-probability units after D71.

D71 established the current best parity frontier:

```text
pydsge restricted D63/D64 surfaces
-> explicit 187-row sample, 1973-04-01 to 2019-10-01
-> linear=True KalmanFilter
-> downloaded QE author-script measurement covariance for FFR, CB_Bonds_10Y,
   CB_Loans, and CBL
```

At that frontier, the absolute pydsge `lprob` gaps against the Dynare MH
`logpo2` witness are about 23.95 for D63 and 25.79 for D64. D72 must determine
whether those residual units are explained by objective accounting, prior
density translation, Dynare/pydsge Kalman initialization, measurement-error
semantics, or a remaining implementation/model-equation mismatch.

D72 is a bounded no-MCMC diagnostic and source-backed repair phase. It must not
claim posterior validity, convergence, final BGS truth, shock/counterfactual
readiness, or pydsge-Dynare equivalence unless a later strict gate passes.

## Entry Conditions

| condition | status |
| --- | --- |
| D63/D64 finite Dynare candidate artifacts exist | satisfied |
| D68 restricted pydsge surfaces instantiate | satisfied |
| D69 component decomposition exists | satisfied |
| D70 effective sample repaired to 187 rows | satisfied |
| D71 best pydsge Kalman/QE-covariance frontier exists | satisfied |
| residual 24-26 log-probability units explained or bridged | not satisfied; D72 target |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | What explains the remaining 24-26 log-probability-unit gap between pydsge and Dynare at the D71 best parity frontier? |
| exact baseline/comparator | D71 `kalman_qe_script_R_187` pydsge components for D63/D64; D63/D64 Dynare mode, MH-mode, chain, and results artifacts |
| primary criterion | A D72 accounting table that decomposes the gap into Dynare objective witnesses, pydsge `lprior`/`llike`/`lprob`, prior-by-parameter rows, Dynare `M_.H` and `options_` fields, mode-vector projection status, and explicit classification of the residual |
| diagnostics that can veto | missing required artifacts; incomplete mode projection; nonfinite D71 frontier recomputation; source YAML/data/model edits; MCMC/posterior runtime; unsupported measurement-error bridge; claiming equivalence from near-matching values without independent objective-contract review |
| explanatory diagnostics | Dynare `fval`, MH `logpo2`, results `M_.H`, `M_.Sigma_e`, `options_.lik_init`, `options_.filter_covariance`, `options_.kalman_algo`, `estimation_info`, `bayestopt_` prior metadata, pydsge prior component rows, pydsge filter `P/Q/R` dimensions and initialization flags |
| what will not be concluded | no final BGS truth, no posterior validity, no convergence, no shock extraction, no counterfactual readiness, no production posterior, no pydsge-Dynare equivalence unless a future strict gate passes |
| preserving artifact | D72 package with script, JSON/TSV diagnostics, optional package-local bridge artifacts, phase result, gap ledger/readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| use D71 `kalman_qe_script_R_187` as baseline | D71 pass-with-limits | it is the smallest observed gap and source-backed by QE script covariance | may be close for accidental constant offset reasons | recompute components and compare with D71 table before interpretation | reviewed baseline |
| compare to Dynare MH `logpo2` max and mode `fval` witnesses | D69/D71 witnesses | current Dynare artifacts contain these objective witnesses | one witness may include a sign/constant convention different from pydsge | record all witnesses separately and avoid single-witness equivalence | reviewed baseline |
| inspect Dynare `.mat` internals before creating variants | D72 objective | prevents blind runtime branching | MAT structs may be hard to parse or incomplete | run a read-only MAT field inventory first | reviewed default |
| test prior-density translation | D69 showed nonzero pydsge priors; D72 residual is comparable to prior constants | prior normalizing constants and parameter transformations can shift log posterior by tens | Dynare prior metadata may not be directly recoverable | compute pydsge prior rows and extract Dynare prior specs/options for comparison | hypothesis |
| inspect measurement-error bridge only if source-backed | D71 found pydsge covariance scaling but no Dynare measurement-error priors | missing measurement error could explain objective gap, but forcing Dynare ME entries could change the scientific surface | unsupported Dynare variant could become blind tuning | only build package-local parser/no-MCMC bridge after source/code syntax inspection | hypothesis |
| no posterior/MCMC | user and D61/D72 boundaries | residual accounting does not require posterior sampling | short MCMC could be mistaken for posterior evidence | skip posterior/MCMC entirely | reviewed boundary |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D71's Kalman/QE-covariance frontier is the exact residual frontier to explain; older TEnKF gaps are retained only as context |
| proxy promoted to proof | PASS: near objective agreement is diagnostic only; D72 cannot certify equivalence without a separate strict gate |
| missing stop conditions | PASS: stop or classify on missing artifacts, incomplete projection, nonfinite recomputation, unsupported bridge syntax, or source-edit risk |
| unfair comparison | PASS_WITH_LIMIT: D63/D64 are restricted 43-row finite-family candidates, not full 54-parameter BGS surfaces |
| hidden assumptions | PASS_WITH_RISK: Dynare and pydsge may differ by constants or initialization; D72 must preserve this as a named residual if not resolved |
| stale context | PASS: master row `0.859ET-U` names this exact frontier after D71 |
| artifacts would not answer question | PASS: MAT/objective/prior/covariance tables directly answer accounting classification; optional bridge is allowed only if source-backed |

Verdict:

```text
PASS_TO_EXECUTE_D72_BOUNDED_OBJECTIVE_ACCOUNTING_DIAGNOSTICS
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D72-A | create package-local run directory and source artifact audit | source audit TSV |
| D72-B | inspect Dynare result/mode/MH MAT structs for objective, covariance, options, priors, and measurement-error fields | Dynare MAT inventory TSV/JSON |
| D72-C | recompute D71 best pydsge components and prior-by-parameter rows at projected Dynare modes | component and prior TSV |
| D72-D | compare Dynare objective witnesses against pydsge `lprior`, `llike`, and `lprob` under explicit accounting hypotheses | accounting classification TSV |
| D72-E | inspect local Dynare examples/docs and candidate `.mod` syntax for fixed measurement-error bridge feasibility; build only package-local no-MCMC bridge if justified | bridge feasibility TSV and optional parser/runtime log |
| D72-F | classify residual as explained, bridgeable with bounded next node, or unresolved objective-kernel mismatch | phase result and gap ledger |
| D72-G | update master program and senior-PI readout | master row updated, readout written |

## Allowed

- Package-local scripts, copies, variants, and diagnostic outputs.
- Read-only Dynare `.mat`, `.mod`, log, data, YAML, and source-script inspection.
- Bounded pydsge component calls using D68 compatibility shims.
- Bounded no-MCMC Dynare parser or `mh_replic=0` diagnostics only if source/code evidence supports a measurement-error bridge.
- Claude read-only review if the accounting classification remains ambiguous.

## Forbidden

- Source YAML/data/model edits.
- Blind optimizer branching.
- Posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth.
- pydsge-Dynare equivalence claims unless a later strict gate passes.
- Treating D72 phase close as overall D61 goal completion unless final code and final doc gates pass.
