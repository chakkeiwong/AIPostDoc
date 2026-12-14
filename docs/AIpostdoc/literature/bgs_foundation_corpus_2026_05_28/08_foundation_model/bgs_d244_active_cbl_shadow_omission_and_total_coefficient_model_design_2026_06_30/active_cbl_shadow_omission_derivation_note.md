# D244 Active-CBL Shadow-Omission And Total-Coefficient Derivation Note

Date: 2026-06-30

## Question

The D242 contract says active CBL cannot be repaired by changing one scalar.
D244 asks the next source-level question: does the BGS paper itself support a
branch in which the shadow value of central-bank liquidity is omitted from
equilibrium dynamics, even though the source YAML propagates a derived
`NU_CBL` term into the incentive row?

## Source Tension

The paper gives CBL three roles.

First, liquidity enters the bank balance sheet as an emergency funding source.
The net-worth law then contains a lagged repayment/cashflow term. This supports
retaining a lagged CBL cashflow when the Section 5 empirical target keeps CBL.

Second, the incentive constraint includes a direct liquidity term. The paper's
plain-language interpretation says that a larger `lambda_CBL` makes liquidity
more effective, and that `lambda_CBL=0` means liquidity injections have no
effect. D244 reads this "no effect" statement narrowly unless a later source
row says otherwise: it means no direct incentive-relaxation effect from
`lambda_CBL`, not automatic removal of the lagged balance-sheet cashflow or
the CBL observation equation.

Third, the value-function guess includes a CBL shadow coefficient. But the
linearized appendix then says the shadow of central-bank liquidity can be
omitted because it does not affect the rest of equilibrium dynamics.

The source YAML implements a different-looking object. It places

```text
(lamb_cbl + NU_CBL)*cbl
```

in the incentive row and defines `NU_CBL` as a recursive derived parameter.
D131 shows that, with this recursion active, setting `lamb_cbl=0` leaves a
positive implemented total coefficient under the audited calibration.

## Candidate Interpretation 1: Paper-Shadow-Omission Branch

This branch reads the appendix literally. The CBL shadow term may be used in
the derivation but is not propagated into the later equilibrium dynamics.
Therefore the direct incentive coefficient is governed by `lambda_CBL`, and
`lambda_CBL=0` really removes the direct CBL incentive effect. It does not by
itself prove that every balance-sheet or measurement role of CBL disappears.

This is the most source-faithful way to reconcile the paper's zero-effect prose
with the C.75 omission note. It conflicts with the YAML `NU_CBL` recursion, so
it should be labeled as a package-local paper-faithful repair candidate rather
than as a claim that the current YAML already implements the paper.

It still does not remove the lagged old-bank cashflow, CBL AR(1) process, or
CBL observable. Those are separate objects. A runtime branch would need to say
whether the goal is "direct incentive effect active, cashflow retained,"
"direct incentive effect zero, cashflow retained," or "no CBL role anywhere."

## Candidate Interpretation 2: YAML-Recursive Branch

This branch treats the YAML as the operative model. The total contemporaneous
coefficient is `lamb_cbl+NU_CBL`. Under D131's audited calibration,
`lamb_cbl=0` does not imply zero total effect, and the total-zero value of
`lamb_cbl` is negative.

This branch has code-witness value. It should not be presented as the
paper-zero interpretation without an explicit model-change explanation.

## Candidate Interpretation 3: Total-Coefficient Reparameterization

This branch estimates a total CBL incentive coefficient directly. It can
represent the quantity the likelihood appears to see, but it is not yet
algebraically equivalent to the paper or YAML because the current `NU_CBL`
formula has an intercept and depends on other steady-state objects.

This is a model-change candidate unless an equivalence mapping is written.
The prior must move from `lambda_CBL` to the total coefficient, or an inverse
mapping must explain what prior on `lambda_CBL` implies for the total
coefficient.

## Candidate Interpretation 4: Boundary-Aware Direct Lambda

This branch combines the paper-shadow-omission reading with the empirical
evidence that `lambda_CBL` is low or near the boundary. It would keep
`lambda_CBL` as the direct coefficient but use a boundary-aware prior or
likelihood treatment.

This is plausible but not yet runtime-ready. It needs a written prior/support
contract, especially because the current paper prior is a gamma prior while
the active likelihood geometry has repeatedly favored the boundary.

## Candidate Interpretation 5: No-CBL Robustness

Appendix J gives source support for a robustness target that removes the
balance-sheet shock processes, observables, and `lambda_cbl`. This is a real
source-backed branch, but it changes the empirical target. It can support a
robustness report, not the main Section 5 final-BGS claim.

## D244 Decision

D244 does not nominate active-CBL runtime yet. The best next candidate for a
future authorized runtime plan is the paper-shadow-omission branch with
cashflow/state/observable retained unless separately justified. This branch
directly reconciles the paper's C.75 omission note with the paper's
`lambda_CBL=0` direct-incentive prose. But it still needs a package-local
YAML/Dynare delta and a same-surface bridge plan. The no-CBL branch remains
runtime-nominated only as robustness. Total-coefficient and boundary-aware
branches remain model-design lanes pending prior/equivalence contracts.

## Nonclaims

- No active-CBL repair.
- No final-BGS code.
- No source YAML/data/model edit.
- No runtime nomination without a separate authorized plan.
- No posterior validity.
- No paper-error accusation.
