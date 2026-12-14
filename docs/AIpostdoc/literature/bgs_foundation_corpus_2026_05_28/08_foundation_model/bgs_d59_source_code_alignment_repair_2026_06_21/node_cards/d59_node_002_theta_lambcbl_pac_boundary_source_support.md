# D59 Node 002: Boundary-Support Review For Theta, Lamb-CBL, And PAC

Date: 2026-06-21

## Classification

```text
RECORD_AND_EXPAND_AFTER_NODE_001
```

## Source/Code Evidence

| parameter | source calibration | source prior | D58 active result |
| --- | --- | --- | --- |
| `theta` | `0.95` | beta prior with mean `0.95`, std `0.05` | nonfinite Hessian near `0.9457` |
| `lamb_cbl` | `2` | gamma prior mean/std `3.0/3.0` | lower-bound nonfinite Hessian near `0.1`; fixed low compatible |
| `pac` | `1` | gamma prior mean/std `2.0/4.0` | lower-bound nonfinite Hessian near `0.1`; fixed `0.50` and fixed source `1.0` compatible |

The official pydsge estimation script uses:

```text
mod.prep_estim(N=350, seed=0, verbose=True, use_prior_transform=True)
```

whereas the current Dynare bridge encodes explicit bounded prior rows. Earlier
D56 work also quarantined `theta` and `pac` because Dynare warned about
unbounded prior densities.

## Ambiguity

The source gives two different kinds of information:

1. calibration values used in the YAML parameter section;
2. estimation prior rows used by pydsge with prior transforms.

D58 active restorations show that straightforward Dynare prior rows can create
boundary/nonfinite covariance behavior. This may be an identification issue,
but it may also be a prior-support/transform mismatch relative to pydsge.

## D59 Status

Do not run these first. Node 001 is more directly source/code-repairable because
D58 attempted a spread fix but did not actually freeze the rows. After Node 001,
legitimate successor diagnostics are:

```text
fixed-source calibration surfaces with parameter removed from estimated_params
active support/start variants only when a source/prior transform rationale is stated
```

## Nonclaims

No claim is made that `theta`, `lamb_cbl`, or `pac` should be fixed in the final
model. This node records why blind active-restoration retries are not justified.

