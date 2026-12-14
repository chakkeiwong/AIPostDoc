# Common Blocker Analysis

Date: 2026-06-14

## Verdict

```text
NO_COMMON_FIRST_LADDER_BLOCKER
```

All eight finite candidates passed:

```text
parser
resid(1)
steady
check
model_diagnostics
```

The first executable convergence ladder therefore did not eliminate any candidate.

## Common Evidence

| evidence item | result |
| --- | --- |
| candidate count | 8 |
| parser exits | all `0` |
| ladder exits | all `0` |
| Dynare equation count | all report 79 equations after auxiliary equations |
| residual nonzero count | all `0` |
| residual max abs | all `0` |
| steady output | present for all candidates |
| check output | present for all candidates |
| unstable eigenvalues | all report 12 eigenvalues larger than 1 for 12 forward-looking variables |
| rank condition | verified for all candidates |
| `model_diagnostics` | no obvious problems for all candidates |

## Nonfatal Environment Warnings

Each ladder stderr log reports the same Octave/Dynare warnings:

```text
warning: function /usr/lib/dynare/matlab/dynare.m shadows a core library function
warning: X13 binary is not available.
error: ignoring const execution_exception& while preparing to exit
```

Because all ladder commands exited `0`, these are recorded as environment warnings, not candidate
blockers.

## What The Full Pass Means

The full pass is useful but narrow. It means the finite branch family is executable through the
first Dynare ladder under the explicit zero-initval policy inherited from 0.859AY/0.859BB.

It does not mean any branch is true. The likely reason this ladder does not discriminate is that
the tested equations are linearized around a homogeneous zero baseline, so multiple branch
variants can share a zero static residual and a viable first-order check while still implying
different off-baseline behavior.

## Eigenvalue Signal

The check logs are not identical. All candidates have 12 unstable roots for 12 forward-looking
variables and verified rank condition, but the largest reported roots differ and two candidates
contain an infinite reported root:

| candidate | unstable roots | largest finite reported root | infinite root reported |
| --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | 12 | `1.55e+19` | no |
| `cand_l64a_l68a_eq8b` | 12 | `1.569e+19` | no |
| `cand_l64a_l68b_eq8a` | 12 | `2.348e+19` | no |
| `cand_l64a_l68b_eq8b` | 12 | `1.834e+17` | no |
| `cand_l64b_l68a_eq8a` | 12 | `2.508e+17` | yes |
| `cand_l64b_l68a_eq8b` | 12 | `2.51e+17` | no |
| `cand_l64b_l68b_eq8a` | 12 | `4.926e+17` | no |
| `cand_l64b_l68b_eq8b` | 12 | `5.245e+17` | yes |

This is explanatory only. It should not be used as a promotion criterion without a source/economic
contract, because very large roots may reflect scaling, placeholders, or guard conventions rather
than branch correctness.

## Implication For The Next Move

The next gate should not try to "repair" a common executable blocker, because no such blocker
appeared. The next gate should discriminate surviving candidates by source and economics:

```text
BGS_SURVIVOR_SOURCE_AND_DYNAMIC_SIGNATURE_DISCRIMINATION_GATE
```

That gate should explicitly decide whether the current evidence supports:

```text
planning-leading candidate selection
ranked finite candidate family
honest non-identifiability report path
```

