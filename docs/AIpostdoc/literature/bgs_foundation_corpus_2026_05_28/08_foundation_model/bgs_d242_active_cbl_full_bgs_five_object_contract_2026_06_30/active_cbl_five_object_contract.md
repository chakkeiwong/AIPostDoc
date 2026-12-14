# Active CBL Five-Object Contract For A Future Full-BGS Candidate

Date: 2026-06-30

Verdict:

```text
D242_ACTIVE_CBL_FULL_BGS_CONTRACT_BUILT_FINAL_BGS_BLOCKED
```

## Why This Contract Exists

The current committee-facing report has a reproducible limited-B16 work
surface, but not a final BGS model. The largest source-backed reason is the
central-bank-liquidity block. In the paper and code, liquidity is not a single
parameter that can simply be switched on or off. A valid active-CBL/full-BGS
candidate has to state what it does to five objects at the same time:

1. the contemporaneous effect of CBL in the bank incentive constraint;
2. the lagged old-bank cashflow from CBL;
3. the CBL state process;
4. the CBL observable and measurement equation;
5. the `NU_CBL` recursion and the prior/support for `lamb_cbl`.

This is why ordinary active `lamb_cbl` debugging stopped being a sampler-length
problem. If the five objects are inconsistent, a longer optimizer or MCMC run
can at best explore an ill-defined surface.

## The Source-Code Problem In Plain Language

The source YAML implements the contemporaneous CBL incentive coefficient as

```text
lamb_cbl + NU_CBL.
```

It also defines

```text
NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl + OM*R)
         / (1 - betabar*theta*rho_cbl*(1+MU)).
```

Therefore setting `lamb_cbl = 0` is not the same as removing the implemented
liquidity effect. Unless the intercept term in `NU_CBL` is also removed or
reinterpreted, the model still contains a CBL incentive effect through
`NU_CBL`. D131's algebra audit makes this concrete: under the audited
calibration, the total implemented CBL coefficient at `lamb_cbl = 0` is about
`1.3149`, and the `lamb_cbl` value that would zero the total coefficient is
about `-1.3007`. That value is outside the nonnegative support implied by the
gamma prior used for `lamb_cbl`.

The lagged old-bank net-worth equation is a separate object. It contains the
term

```text
(R - RCBL)/Y*cbl(-1).
```

That term is not governed by `lamb_cbl`. Thus zeroing the contemporaneous
incentive row does not remove every bank-dynamics channel through which CBL can
matter.

The state and measurement objects are separate again. The code keeps

```text
cbl = rho_cbl*cbl(-1) + e_cbl
CBL = cbl.
```

So CBL can remain an observed state even if one or more bank-effect rows are
zeroed. D83-D89 and D120 warn that retaining this state/observable while trying
to remove bank effects leaves a weak-identification or model-design problem.

## Consequence For The Committee Report

The current report may honestly present limited B16 as the restricted surface
of record. It may not present limited B16 as the final BGS model. A final-BGS
candidate requires a source-backed answer to the five-object contract before
posterior, lower-bound-regime, effect-size, regeneration, and synthetic
validation gates can be rerun on that candidate.

## Current Hypothesis Classifications

The current evidence supports the following classifications.

1. Ordinary active `lamb_cbl` as an interior estimated parameter is
   source-blocked. The total implemented CBL effect contains both `lamb_cbl`
   and `NU_CBL`, and earlier profiles repeatedly pushed the likelihood toward
   the boundary.

2. Setting only `lamb_cbl = 0` is source-blocked as a paper-zero
   interpretation. With the current `NU_CBL` formula active, the implemented
   total coefficient generally remains nonzero.

3. Setting the total bank-effect rows to zero while retaining the CBL state and
   observable is not a complete active-CBL repair. It is source-blocked for a
   main final-BGS claim because the state/observable identification problem
   remains.

4. Removing or reinterpreting the CBL state and observable is source-plausible
   only as a robustness target. It is not the main Section 5 BGS target unless
   the committee report explicitly changes the estimand.

5. A boundary-aware prior or likelihood treatment for `lamb_cbl` is a plausible
   future model-design lane, but it is not ready for runtime until the prior
   mass, boundary behavior, and state/observable contract are written.

6. A joint reparameterization in terms of a total CBL coefficient is a
   plausible model-change hypothesis, but it must either prove algebraic
   equivalence to the source implementation or state exactly which model
   feature is being changed.

7. Limited B16 remains a legitimate restricted work surface for bounded
   validation. It is not active-CBL/full-BGS restoration.

## Required Closure For A Future Active-CBL Candidate

A future active-CBL/full-BGS candidate can be nominated for runtime only if a
node card answers all of the following questions.

1. Does the contemporaneous incentive row use `lamb_cbl`, `NU_CBL`, their sum,
   or a reparameterized total coefficient?

2. Is the lagged old-bank CBL cashflow retained, removed, or reinterpreted?

3. Is `cbl` retained as an AR(1) state, fixed at zero, made exogenous, or
   dropped?

4. Is `CBL` retained as an observable, removed from `varobs`, transformed, or
   treated as a robustness-only measurement object?

5. What is the prior/support contract for the estimated liquidity object? If
   the total-zero value requires negative `lamb_cbl`, how is that reconciled
   with a gamma prior on `lamb_cbl`?

6. Which paper equation, appendix text, robustness exercise, or author-code row
   supports the choice?

7. Which downstream gates must be rerun if the candidate passes setup:
   pydsge/Dynare same-surface bridge, posterior diagnostics, lower-bound
   regime validation, effect-size validation, independent regeneration, and
   independent synthetic/known-truth validation.

## Nonclaims

- No active-CBL repair.
- No final-BGS code.
- No unique corrected BGS model.
- No source YAML/data/model edit.
- No posterior convergence.
- No exact OBC validation.
- No official QE/CBL structural effect-size validation.
- No committee-grade independent regeneration.
- No publication-grade synthetic known-truth validation.
- No paper-error accusation.

