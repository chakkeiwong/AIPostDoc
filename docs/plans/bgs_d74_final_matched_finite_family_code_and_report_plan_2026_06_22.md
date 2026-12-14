# BGS D74 Final Matched Finite-Family Code And Report Plan

Date: 2026-06-22

Parent phase: D73 D64 filter/state-space and measurement-accounting repair.

## Objective

Assemble the endpoint-facing BGS finite-family package after D73:

1. package-local runnable Dynare code artifacts for the retained D63 and D64
   candidate families with calibrated observable measurement covariance matching
   the pydsge QE `filter.R`;
2. bounded no-MCMC objective/mechanics checks for those artifacts;
3. senior-PI-readable final resolved-or-blocked report.

D74 must not restart broad model search. It should turn the D63-D73 evidence
into a coherent endpoint package.

## Entry Conditions

| condition | status |
| --- | --- |
| D63 finite/mechanics-passing candidate exists | satisfied |
| D64 finite/mechanics-passing candidate exists | satisfied |
| active `lamb_cbl` source-backed boundary blocker exists | satisfied |
| D73 calibrated-H objective bridge exists | satisfied |
| source YAML/data/model edits allowed | not allowed |
| posterior/MCMC authorized | not authorized |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the current D63/D64 restricted finite-family BGS endpoint be packaged as runnable matched code plus a senior-PI-readable resolved-or-blocked report after D73? |
| exact baseline/comparator | D63 candidate from D63/D66 and D64 candidate from D64/D66; D73 calibrated-H `lik_init=1` objective-accounting bridge; D73 pydsge likelihood/prior accounting table |
| primary criterion | D74 produces package-local matched `.mod` artifacts, bounded objective/mechanics evidence, and a report that names current code paths, resolved accounting issues, remaining blockers, and explicit nonclaims |
| diagnostics that can veto | missing D63/D64 source artifacts; calibrated-H code changes estimated-parameter dimension; no-MCMC objective fails to run; report overclaims final truth/posterior validity/convergence; source YAML/data/model edit; broad optimizer/MCMC/shock/counterfactual runtime |
| explanatory diagnostics | Dynare initial objective under `lik_init=1`; `M_.H` dimension/diagonal check; estimated-parameter dimension check; presence of result MAT files; optional direct comparison to D73 bridge table |
| what will not be concluded | no unique fully active 54-parameter BGS model, no posterior convergence, no shock/counterfactual readiness, no final BGS truth, no QE/CBL headline replication |
| preserving artifact | D74 package with code artifacts, logs, TSV/JSON checks, final report, phase result, gap ledger/readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| retain D63 and D64 families | D63-D66 finite/PD mechanics evidence | both remain runnable restricted candidates and represent different repaired active surfaces | report may imply both are equally true | table labels them candidate families, not truth | reviewed baseline |
| use calibrated observable measurement covariance | D73 bridge | closes D64 objective-accounting mismatch and matches pydsge filter.R | H syntax may change parameter dimension | check `estim_params_.nvn=0`, `nvx+np=43`, `M_.H` 11x11 | reviewed default |
| use `lik_init=1` for objective checks | D72-D73 | matches pydsge likelihood after calibrated-H/prior accounting; `lik_init=4` worsens under H | could be overpromoted as posterior setting | label as objective-accounting comparator only | reviewed default |
| no posterior/MCMC | user boundary and D61-D73 protocol | D74 is code/report endpoint assembly, not posterior validation | final report might sound stronger than evidence | nonclaim table and report gate | reviewed boundary |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D74 starts from D63/D64 retained finite-family candidates and D73 bridge, not old failed candidates |
| proxy promoted to proof | PASS_WITH_LIMIT: objective checks support code/accounting readiness only, not posterior/scientific truth |
| missing stop conditions | PASS: missing artifacts, H dimension failure, objective failure, or report overclaim blocks closure |
| unfair comparison | PASS: D63 and D64 remain separate families; report must not choose a unique truth without evidence |
| hidden assumptions | PASS_WITH_RISK: calibrated-H is pydsge parity convention; source paper truth remains separate |
| stale context | PASS: master row `0.859ET-W` names D74 immediately after D73 |
| artifacts would not answer question | PASS: matched code, no-MCMC checks, and final report directly answer endpoint packaging |

Verdict:

```text
PASS_TO_EXECUTE_D74_FINAL_MATCHED_FINITE_FAMILY_CODE_AND_REPORT
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D74-A | create package-local D74 directory and copy source candidate inputs | source audit TSV |
| D74-B | build D63/D64 calibrated-H matched `.mod` artifacts using observable `shocks` measurement variances and `lik_init=1` | code artifact hashes |
| D74-C | run bounded no-MCMC Dynare checks and inspect `M_.H`/estimated-parameter dimensions | objective/mechanics TSV |
| D74-D | write final matched finite-family report | senior-PI report |
| D74-E | write phase result, gap ledger/readout, and master update | close artifacts |

## Allowed

- Package-local copies and variants.
- Bounded no-MCMC Dynare diagnostics.
- Code/report assembly.
- Read-only review if useful.

## Forbidden

- Source YAML/data/model edits.
- Broad optimizer branching.
- Posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth.
- Posterior validity or convergence claims.
- Treating the finite-family endpoint as a unique fully active 54-parameter BGS
  model.
