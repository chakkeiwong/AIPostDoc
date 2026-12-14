# BGS D38 Result: Bounded pydsge Pre-MCMC Setup Gate

Date: 2026-06-18

## Verdict

`CLOSED_PASS_WITH_LIMITS_D38_PYDSGE_PRE_MCMC_SETUP_OPERATIONAL`

D38 shows that the local BGS pydsge model is operational through the bounded
pre-MCMC setup path in the historical `bgs-pydsge-py38` environment, with one
recorded author-script/API compatibility repair.

## Evidence

| check | result |
| --- | --- |
| isolated env | `bgs-pydsge-py38` |
| `DSGE.read(bgs_rnk_exo.yaml)` | OK |
| corrected data span | 1973-04-01 to 2019-10-01 |
| ELB adjustment | `elb_level = 0.05`; 28 raw FFR observations below ELB; adjusted min 0.05 |
| `mod.load_data(start='1973Q1', end='2019Q4')` | OK, 186 x 11 |
| author-script `prep_estim(..., use_prior_transform=True)` | FAIL: unsupported keyword forwarded to `TEnKF` |
| compatibility retry `prep_estim(N=350, seed=0, verbose=False)` | OK |
| filter | `TEnKF` |
| model dimensions | 85 states, 11 shocks, 11 observables, 54 prior parameters |
| likelihood smoke after prep | OK, `-6085.846166894105` |
| observation covariance | OK, 11 x 11 |
| FFR covariance adjustment | `0.009954665674012724` to `0.0009954665674012724` |
| tiny prior draw | OK, `mod.get_par('prior', nsamples=4, full=False)` gives 4 x 54 |

## Compatibility Repair

The author script calls:

```text
mod.prep_estim(N=350, seed=0, verbose=True, use_prior_transform=True)
```

In the locally installed BGS-tagged package stack, `prep_estim` forwards
unknown keyword arguments to `econsieve.TEnKF`; that constructor rejects
`use_prior_transform`. D38 therefore recorded the failure and retried from a
fresh model/data load with:

```text
mod.prep_estim(N=350, seed=0, verbose=False)
```

This is an executable compatibility repair, not a proof that the omitted
keyword is irrelevant for posterior replication.

## Non-Claims

D38 does not run MCMC, posterior inference, counterfactuals, IRFs, shock
decompositions, or source-model edits. It does not establish branch truth, a
final BGS model, QE/CBL scientific validity, or headline QE claims.

## Next Frontier

`BGS_D39_TINY_PYDSGE_MCMC_ENTRY_SMOKE`

Run a bounded sampling-entry smoke in the same package-local D38/D39 style:
instantiate the DIME move, generate prior starts, run at most a tiny one-step
MCMC/backend test in a package-local output directory, and stop. This should
test the MCMC API/storage boundary only, not posterior validity.

