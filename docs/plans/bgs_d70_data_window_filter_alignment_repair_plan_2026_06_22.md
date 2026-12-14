# BGS D70 Data-Window And Filter Alignment Repair Plan

Date: 2026-06-22

Parent phase: D69 pydsge-Dynare log-kernel decomposition for the D63/D64
finite-family candidates.

## Objective

Resolve or precisely classify the pydsge/Dynare effective-sample and filter
contract mismatch that blocks interpretation of the D69 log-kernel gap.

D69 showed complete 43-parameter projections and finite pydsge objective
components for D63 and D64, but pydsge loaded `186 x 11` observations while the
Dynare candidate estimation commands use `first_obs=1, nobs=187, lik_init=2,
prefilter=0`. D70 must determine whether this is caused by pydsge
`load_data(start='1973Q1', end='2019Q4')`, date parsing, ELB adjustment, Dynare
sample options, filter initialization, or another documented convention.

D70 is a bounded no-MCMC diagnostic and repair phase. It must not claim
posterior validity, convergence, final BGS truth, or pydsge-Dynare equivalence.

## Entry Conditions

| condition | status |
| --- | --- |
| D63/D64 finite Dynare candidate artifacts exist | satisfied by D63/D64 |
| D67 observable/data metadata mapping exists | satisfied |
| D68 restricted pydsge surfaces instantiate | satisfied |
| D69 component decomposition exists | satisfied |
| pydsge-Dynare effective-sample equivalence exists | not satisfied; D70 may only repair or classify |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Do D63/D64 pydsge and Dynare likelihood diagnostics evaluate the same data window and filter sample? |
| exact baseline/comparator | D68 restricted pydsge YAML/data copies and D63/D64 package-local Dynare estimation `.mod`/data/mode artifacts |
| primary pass/fail criterion | produce a row-level data/filter contract table that identifies raw data span, parsed dates, pydsge `load_data` output for alternative windows, Dynare `first_obs/nobs/lik_init/prefilter/presample`, and either a package-local aligned-window pydsge comparison or a documented incompatibility certificate |
| veto diagnostics | source YAML/data/model edits; missing D63/D64/D68 artifacts; pydsge import/setup failure; nonfinite aligned pydsge component if an aligned comparison is claimed; treating a 186/187 row explanation as equivalence proof |
| explanatory diagnostics | raw CSV row/date table; pydsge index bounds; pydsge internal data/filter attributes; ELB-clipped FFR count; Dynare options; projected-mode `lprior/llike/lprob` under tested windows; first/last included/excluded dates |
| nonclaims | no posterior validity, no convergence, no final BGS truth, no MCMC, no shock extraction, no counterfactual, no pydsge-Dynare equivalence unless a later strict gate passes |
| preserving artifact | D70 package with harness, JSON/TSV diagnostics, phase result, gap ledger/readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| start from D68 restricted YAMLs | D68 narrow preflight passed | avoids rebuilding restriction semantics while testing only data/filter contract | stale D68 artifact could hide path mismatch | hash and path audit before runtime | reviewed baseline |
| compare D63 and D64 in the same D70 harness | D69 showed same 186-vs-187 mismatch for both | a shared data/filter mechanism is likely | candidate-specific mode paths could hide independent issues | per-candidate source audit and component table | reviewed default |
| inspect pydsge `load_data` behavior before editing variants | D37/D38/D68 already load 186 rows | source-led delta debugging: identify the sample convention first | blind row forcing could make an unfair comparison | run alternative start/end windows and inspect included dates | reviewed default |
| allow package-local pydsge window variants only | user scope and source-edit ban | legitimate repair without altering source data/YAML/model | a variant may not match Dynare's actual filter semantics | record exact window and nonclaim boundary | reviewed default |
| no new Dynare estimation run unless needed | D63/D64 already provide options/data/mode witnesses | D70's first target is pydsge/Dynare sample contract, not optimizer behavior | stale Dynare options parse could be incomplete | parse `.mod` options and data row count directly | reviewed baseline |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D70 starts from D68 pydsge restricted surfaces plus D63/D64 Dynare candidates used in D69 |
| proxy promoted to proof | PASS: row alignment can only unlock deeper comparison; it cannot certify equivalence or posterior validity |
| missing stop conditions | PASS: stop or classify on source edit risk, missing artifacts, pydsge setup failure, or nonfinite aligned components |
| unfair comparison | PASS_WITH_LIMIT: D63/D64 are restricted 43D candidate families; D70 cannot make full-54 claims |
| hidden assumptions | PASS_WITH_RISK: Dynare likelihood initialization and pydsge filter internals may not be fully transparent, so D70 must record attributes and nonclaims |
| stale context | PASS: master row `0.859ET-S` names this exact frontier after D69 |
| artifacts would not answer question | PASS: row-level date/window/filter tables directly answer whether the compared kernels use the same effective sample |

Verdict:

```text
PASS_TO_EXECUTE_D70_BOUNDED_DATA_WINDOW_FILTER_ALIGNMENT_REPAIR
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D70-A | audit source paths and hashes for D68 pydsge YAML/data plus D63/D64 Dynare data/mod/mode artifacts | source audit TSV |
| D70-B | inspect raw CSV dates, parsed pandas index, ELB clipping, duplicate/missing rows, and first/last quarters | raw data window TSV |
| D70-C | run pydsge `load_data` over alternative start/end windows around `1973Q1` and `2019Q4`; record loaded shape and first/last included dates | pydsge window sweep TSV |
| D70-D | inspect pydsge internal data/filter attributes after `prep_estim` and compare to Dynare `first_obs/nobs/lik_init/prefilter/presample` | filter contract TSV |
| D70-E | if a package-local fair aligned pydsge window exists, recompute projected-mode `lprior/llike/lprob` for D63/D64 under that window | aligned component TSV |
| D70-F | classify the remaining gap: sample-window repaired, Dynare-compatible 186-row certificate, filter-initialization blocker, or deeper objective-kernel blocker | phase result and gap ledger |
| D70-G | update master program and senior-PI readout | master row updated, readout written |

## Allowed

- Package-local scripts, data-window variants, and output artifacts.
- Bounded pydsge setup/component calls.
- Read-only Dynare artifact inspection.
- Claude read-only review if the sample/filter classification is ambiguous.

## Forbidden

- Source YAML/data/model edits.
- Optimizer branching.
- Posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth.
- pydsge-Dynare equivalence claims unless a later strict gate passes.
