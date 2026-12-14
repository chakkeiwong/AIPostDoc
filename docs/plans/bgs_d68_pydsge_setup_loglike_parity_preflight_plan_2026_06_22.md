# BGS D68 Pydsge Setup/Loglike Parity Preflight Plan

Date: 2026-06-22

Parent phase: D67 pydsge-Dynare metadata matching update.

## Objective

Test whether the current finite/mechanics-passing Dynare candidate families
D63 and D64 can be represented as package-local restricted pydsge YAML
surfaces, and if so run bounded pydsge setup/loglike diagnostics on those
surfaces.

D68 is not a posterior, MCMC, shock extraction, counterfactual, or final BGS
truth phase.

## Entry Conditions

| condition | status |
| --- | --- |
| D63 finite/PD Dynare candidate family exists | satisfied by D66/D67 |
| D64 finite/PD Dynare candidate family exists | satisfied by D66/D67 |
| observable/data metadata alignment exists | satisfied by D67 |
| pydsge setup machinery exists | satisfied by D38/D48 |
| pydsge-Dynare likelihood/posterior equivalence exists | not satisfied; D68 may only preflight |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can pydsge instantiate package-local 43-dimensional restricted surfaces corresponding to D63 and D64, and can those surfaces return finite bounded likelihood/log-probability diagnostics? |
| baseline/comparator | D38/D48 pydsge setup/loglike path on the original 54-prior BGS YAML, plus D67 D63/D64 metadata mapping |
| primary pass criterion | for each candidate, package-local YAML diff is exactly the declared restriction set, pydsge `DSGE.read`, `load_data`, `prep_estim(N=350, seed=0, verbose=False)`, `mod.ndim == 43`, observable list matches D67, `mod.get_ll()` finite, and at least 4 finite prior-draw `lprob` values collected within the bounded attempt budget |
| veto diagnostics | undeclared source/local YAML diff; source YAML/data modified; pydsge setup failure; dimension not 43; observable/data mismatch; nonfinite `get_ll`; no finite candidate-surface `lprob` values |
| explanatory diagnostics | log-probability levels, branch differences, compatibility shim report, prior draw rejection reasons, changed YAML rows |
| nonclaims | no posterior validity, no convergence, no pydsge-Dynare likelihood equivalence, no final BGS truth, no QE/CBL headline claim, no shock extraction, no counterfactual |
| preserving artifact | D68 package with plan, runner, JSON/TSV diagnostics, phase result, gap ledger, senior-PI readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| use D48 L68-A benchmark YAML row as base | D67 used D48 L68-A benchmark as pydsge comparator | D63/D64 Dynare candidates carry the L68-A-style corrected net-worth row | wrong branch could produce false mismatch | declared diff includes L68-A row replacement and source hash audit | reviewed baseline |
| restrict pydsge by removing fixed dimensions from `estimation: prior` and setting `calibration: parameters` values | pydsge YAML semantics: calibrated values live under `parameters`, estimated rows under `prior` | closest package-local analogue of Dynare fixed assignments | pydsge may expect original 54-row prior order or transform semantics | read setup `ndim`, `npriors`, parameter values, and failures | hypothesis to test |
| use D38 compatibility repair by dropping `use_prior_transform` | D38 recorded unsupported keyword in local stack | keeps D68 on known working pydsge setup path | omitted option may matter for posterior replication | record exact call and compatibility shims | reviewed default for preflight only |
| collect only tiny prior-draw/lprob evidence | D48 style bounded setup/loglike smoke | enough to test feasibility without MCMC | finite draws do not prove posterior equivalence | nonclaims and pass criterion restrict interpretation | bounded diagnostic |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D68 starts from D67 D63/D64 candidate families and D38/D48 pydsge setup machinery |
| proxy promoted to proof | PASS: finite pydsge setup/loglike is only a feasibility preflight, not posterior/equivalence proof |
| missing stop conditions | PASS: stop on source edit risk, undeclared diff, pydsge setup failure, dimension mismatch, observable mismatch, nonfinite/no finite loglike |
| unfair comparison | PASS_WITH_LIMIT: D63/D64 are restricted 43-parameter surfaces; D68 does not compare them as full 54-parameter BGS candidates |
| hidden assumption | PASS_WITH_RISK: YAML restriction semantics are a hypothesis; D68 explicitly tests and may block on it |
| stale context | PASS: master row 0.859ET-Q and D67 report identify this as the next frontier |
| artifact would not answer question | PASS: runner output directly answers whether restricted pydsge setup/loglike is feasible |

Verdict:

```text
PASS_TO_EXECUTE_D68_BOUNDED_PYDSGE_SETUP_LOGLIKE_PREFLIGHT
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D68-A | create package-local D63/D64 restricted pydsge YAML/data copies | declared diff and source hash audit |
| D68-B | run bounded pydsge setup/loglike preflight | JSON summary, compatibility report, logprob table |
| D68-C | classify result | pass, environment block, YAML restriction block, or likelihood mismatch/block |
| D68-D | write report/readout/gap ledger | senior-PI-readable, no final truth claims |
| D68-E | update master program | close row 0.859ET-Q and add next frontier if needed |

## Allowed

- Package-local YAML/data copies and scripts.
- Bounded pydsge setup/loglike diagnostics.
- Source/code/YAML inspection.
- Claude read-only review if the result is ambiguous.

## Forbidden

- Source YAML/data/model edits.
- Blind optimizer branching.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth claims.
- pydsge-Dynare equivalence claims unless a strict parity gate beyond D68 is
  separately passed.
