# BGS D38 Bounded pydsge Pre-MCMC Setup Gate Plan

Date: 2026-06-18

Master-program row: `0.859DZ`

## Objective

Using the D37-validated isolated historical environment `bgs-pydsge-py38`, run
the BGS author-script path only up to pre-MCMC operational setup:

```text
DSGE.read
-> read and ELB-adjust BGS data
-> mod.load_data(start='1973Q1', end='2019Q4')
-> mod.prep_estim(N=350, seed=0, verbose=False, use_prior_transform=True)
-> mod.create_obs_cov(1e-1), with the author-script FFR variance adjustment
-> tiny prior sampler with test_lprob/check_likelihood disabled if setup succeeds
```

Stop before MCMC, posterior extraction, counterfactuals, IRFs, shock
decompositions, YAML edits, or candidate-family pruning.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the local BGS pydsge model operational through the author-script pre-MCMC setup path in the historical env selected by D37? |
| exact baseline/comparator | D37 `bgs-pydsge-py38` parse/data/load-data pass and the author replication script lines 11-38. |
| primary criterion | `DSGE.read`, ELB-adjusted `load_data`, `prep_estim`, observation covariance creation, FFR covariance adjustment, and tiny no-MCMC prior sampler either pass or fail with actionable error. |
| veto diagnostics | using Python 3.10 as the default lane; editing source YAML/data; running MCMC/posterior/counterfactual/shock extraction; treating setup success as model truth or replication. |
| explanatory diagnostics | timing, package versions, loaded data shape, filter dimensions, number of priors, likelihood smoke status, observation covariance diagonal, FFR index/covariance adjustment, prior sample shape. |
| not concluded | no final BGS model, no branch truth, no posterior validity, no counterfactual replication, no headline QE claim, no QE/CBL scientific validation. |
| preserving artifact | D38 package result JSON, run log, local check record, close record, senior-PI readout, and master-program row update. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | Controlled: D38 follows the author-script pre-MCMC path, not the local Dynare candidate path. |
| proxy metric risk | Controlled: setup success is operational readiness only, not scientific validation. |
| missing stop condition | Controlled: command uses a timeout and stops before MCMC/posterior/counterfactual work. |
| unfair comparison risk | Controlled: no candidate pruning or branch ranking occurs. |
| hidden assumption risk | Controlled: D37-compatible shims, env, package versions, and data date correction are recorded. |
| artifact-answer mismatch | PASS: artifacts answer whether pre-MCMC pydsge setup works. |

Execution may proceed.

## Fixable Blocker Repair Patch: `use_prior_transform`

Date: 2026-06-18

First D38 execution passed `DSGE.read`, ELB-adjusted data load, and
`mod.load_data`, then failed in `prep_estim`:

```text
TypeError: __init__() got an unexpected keyword argument 'use_prior_transform'
```

The error arises because BGS-tagged `pydsge.prep_estim` accepts arbitrary
`**filterargs` and forwards them to `econsieve.TEnKF`, while the installed
BGS-tagged `econsieve` TEnKF constructor does not accept
`use_prior_transform`. This is an author-script/API compatibility blocker, not
an economic-model verdict.

### Repair

Rerun D38 with two recorded setup attempts:

1. author-script attempt: `prep_estim(N=350, seed=0, verbose=False,
   use_prior_transform=True)`;
2. compatibility attempt: a fresh model/data load followed by
   `prep_estim(N=350, seed=0, verbose=False)` if and only if the first attempt
   fails with the unsupported-keyword error.

### Repair Boundary

The compatibility attempt may establish that the model can complete pydsge
pre-MCMC setup under the exact BGS-tagged package stack. It cannot establish
that the omitted keyword is scientifically irrelevant, that the modern
recommended script is exactly replicated, or that posterior/counterfactual
results are valid.

Execution may continue with this focused repair.
