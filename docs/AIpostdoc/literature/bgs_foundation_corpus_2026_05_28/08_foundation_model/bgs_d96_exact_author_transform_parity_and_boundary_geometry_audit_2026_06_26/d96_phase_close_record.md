# D96 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D96_EXACT_AUTHOR_TRANSFORM_ABSENT_BOUNDARY_REPAIR_NOMINATED
```

D96 followed D95 without running a sampler. It inspected the historical py38
pydsge/emcwrap lane, the live D91-D94 model object, local author-script
evidence, local artifacts, and D94 transformed/raw boundary geometry.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| live model object native `bptrans` | absent |
| `pydsge.DSGE` class `bptrans` | absent |
| reconstructed `emcwrap.tools.get_prior` transform | present |
| author script transform contract | `use_prior_transform=True`, `mod.bptrans`, 200 walkers, tune 500, nsteps 2500 |
| local artifact `bptrans` mentions | 26, but no live native implementation on the D91-D94 object |
| sampler runtime | none |

## Boundary Geometry

| parameter | raw mean | raw max | fraction above 0.95 | fraction above 0.98 | D94 smoke R-hat |
| --- | ---: | ---: | ---: | ---: | ---: |
| `rho_p` | `0.9636` | `0.9892` | `0.9030` | `0.0284` | `1.5491` |
| `rho_lk` | `0.9744` | `0.9929` | `0.9809` | `0.1967` | `1.4991` |
| `rootb1` | `0.9733` | `0.9937` | `0.9694` | `0.2121` | `1.4660` |

The near-one persistence/root geometry is not a vague suspicion. The D94 chain
spends most of its mass above `0.95` for these parameters, and `rho_lk`/`rootb1`
spend about one fifth of draws above `0.98`.

## Interpretation

D96 does not find exact native author-transform parity on the live local model
object. Therefore the next runtime should not claim exact author replication.
The right next step is source/model repair before more MCMC:

```text
D97_SOURCE_MODEL_MEASUREMENT_CONTRACT_AUDIT_FOR_FINANCIAL_QE_RIDGE
```

D97 should inspect the source/YAML/Dynare bridge around `GZSpread`,
`CB_Bonds_10Y`, `CBL`, `LEV`, `lamb_k`, `sig_lk`, `rho_lk`, `kap_tau`, and QE
root equations. The goal is to decide whether the financial/QE measurement
contract is correctly reconstructed or whether a source-backed model repair is
needed.

## Nonclaims

```text
No sampler runtime.
No posterior convergence.
No posterior validity.
No source YAML/data/model edit.
No exact native author bptrans replication.
No pydsge-Dynare equivalence.
No full active 54-row BGS model.
No active lamb_cbl posterior.
No shock extraction.
No counterfactual readiness.
No final BGS truth.
No overall project completion.
```
