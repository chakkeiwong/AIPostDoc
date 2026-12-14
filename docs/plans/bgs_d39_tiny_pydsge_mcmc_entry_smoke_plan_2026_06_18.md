# BGS D39 Tiny pydsge MCMC Entry Smoke Plan

Date: 2026-06-18

Master-program row: `0.859EA`

## Objective

Use the D37-D38 validated `bgs-pydsge-py38` lane to test only the pydsge MCMC
API/storage entry boundary:

```text
parse/load/prep as in D38
-> create package-local output/backend path
-> instantiate `emcwrap.DIMEMove(aimh_prob=0.1, live_dangerously=True)`
-> draw tiny prior starts via `mod.get_par('prior', nsamples=8, full=False)`
-> run `mod.mcmc(..., nsteps=1, tune=1, backend=package_local_h5, update_freq=False)`
-> inspect backend chain/log-prob shape
```

This is deliberately not a posterior, convergence, or replication run.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the BGS pydsge stack enter the MCMC API and write a backend in the isolated historical env? |
| exact baseline/comparator | D38 pre-MCMC setup pass and the author script's MCMC entry lines. |
| primary criterion | DIME move instantiates, tiny prior starts are generated, one-step MCMC call returns or fails with actionable error, and backend evidence is recorded. |
| veto diagnostics | more than one MCMC step; treating tiny smoke as posterior evidence; source YAML/data edits; writing outside package-local output; branch/candidate pruning; counterfactual/shock extraction. |
| explanatory diagnostics | backend path, walker count, ndim, chain shape, log-prob shape, acceptance fraction if available, traceback if failure. |
| not concluded | no posterior validity, no convergence, no scientific estimates, no final BGS model, no branch truth, no QE headline claim. |
| preserving artifact | D39 package result JSON, backend file if created, check/readout/close files, master-program row update. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | Controlled: uses D38 setup and author-script MCMC entry path. |
| proxy metric risk | Controlled: one-step MCMC can only certify API/storage entry. |
| missing stop condition | Controlled: `nsteps=1`, timeout, and package-local backend only. |
| hidden assumption risk | Controlled: `live_dangerously=True` and tiny walker count are recorded as smoke-only choices. |
| artifact-answer mismatch | PASS: artifacts answer sampler-entry feasibility only. |

Execution may proceed.

## Fixable Blocker Repair Patch: Red-Blue Walker Count

Date: 2026-06-18

First D39 execution reached sampler entry but failed:

```text
RuntimeError: It is unadvisable to use a red-blue move with fewer walkers than twice the number of dimensions.
```

The model has 54 prior dimensions, so a red-blue/DIME move requires at least
108 walkers even for a one-step smoke. The initial `nwalks=8` was too small for
the sampler API boundary. This is a smoke-design error, not a BGS model failure.

### Repair

Rerun the same one-step package-local backend smoke with:

```text
nwalks = 108
nsteps = 1
```

All other stop conditions remain unchanged. The result still cannot support
posterior, convergence, counterfactual, or scientific claims.

## Fixable Blocker Repair Patch: Backend Storage

Date: 2026-06-18

The repaired `nwalks=108` D39 run completed the one-step MCMC call, but backend
reading failed:

```text
AttributeError: You must run the sampler with 'store == True' before accessing the results
```

Inspection of the pydsge MCMC implementation shows that `debug=True` constructs
`emcee.EnsembleSampler` without the backend argument. Thus the one-step sampler
ran in memory and only initialized the HDF file. This is a smoke-design error,
not a sampler-entry failure.

### Repair

Rerun the one-step smoke with:

```text
debug = False
backend = package-local HDF file
```

This tests API plus storage. It remains a one-step smoke only.
