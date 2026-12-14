# D120 CBL Five-Object Derivation Map

Date: 2026-06-27

## Purpose

This note turns the D83/D89/D118 evidence into a concrete repair contract for
active `lamb_cbl`. A future active-`lamb_cbl` runtime branch is legitimate only
if it states what happens to all five CBL objects:

1. contemporaneous bank-incentive CBL effect;
2. lagged old-bank CBL cashflow;
3. CBL AR(1) state process;
4. CBL observable/measurement equation;
5. `NU_CBL`/shadow-value recursion and prior/support contract.

## Source-Led Algebra

BGS equation (6) gives the economic source role: liquidity injections enter the
bank incentive constraint through `lambda_CBL L_t^q`. The log-linear appendix
then produces a CBL term in C.71, with the paper warning that `L_t^q` is an
absolute deviation because the steady state of central-bank liquidity is zero.

The source YAML/D75-D implementation gives the operative bank-incentive CBL
coefficient as:

```text
C_incentive = lamb_cbl + NU_CBL
```

with:

```text
NU_CBL = betabar * theta * rho_cbl * (MU*lamb_cbl + OM*R)
         / (1 - betabar * theta * rho_cbl * (1 + MU)).
```

Therefore, unless the denominator or steady-state terms imply a special zero:

```text
C_incentive(lamb_cbl = 0)
  = betabar * theta * rho_cbl * OM * R
    / (1 - betabar * theta * rho_cbl * (1 + MU)).
```

This is generally nonzero. Thus, the code operation `lamb_cbl=0` does not by
itself implement the paper-prose statement that liquidity injections have no
effect.

The old-bank net-worth equation also contains:

```text
(R - RCBL) / Y * cbl(-1).
```

This is a lagged CBL cashflow/funding-cost channel. It is not directly governed
by `lamb_cbl`.

Finally, the model keeps:

```text
cbl = rho_cbl*cbl(-1) + e_cbl
CBL = cbl
```

so CBL can remain an observed state even when one or more bank-effect rows are
zeroed.

## Candidate Repair Semantics

| candidate | contemporaneous incentive effect | lagged old-bank CBL cashflow | CBL AR(1) state | CBL observable | `NU_CBL`/prior-support contract | D120 classification |
| --- | --- | --- | --- | --- | --- | --- |
| D75-D/D119 fixed-low sensitivity | active through `lamb_cbl + NU_CBL` with `lamb_cbl=0.149` fixed | active | active | active | `NU_CBL` formula active; `lamb_cbl` not estimated | runnable restricted sensitivity if D119 passes; not active restoration |
| H1 current-code zero | `lamb_cbl=0`, but `NU_CBL` formula remains, so total effect generally nonzero | active | active | active | prior not active if fixed; `NU_CBL` remains endogenous-derived | source-blocked as paper-zero; possible sensitivity only |
| H2 total incentive zero | zero by setting `lamb_cbl=0` and `NU_CBL=0` | active | active | active | `NU_CBL` formula replaced by zero; prior inactive | source-blocked as complete repair because lagged cashflow and observed state remain; D89 found weak-identification geometry |
| H3 bank-dynamics zero | zero | zero | active | active | `NU_CBL=0`; prior inactive | source-blocked as complete repair because CBL process/observable remains in estimation; D89 found weak-identification geometry |
| Robustness no-CBL-observable contract | zero or omitted | zero or omitted | removed or treated as exogenous nonestimated path | removed from `varobs`/estimation target | `lamb_cbl` excluded; CBL shock/process parameters excluded | source-plausible for robustness appendix, but requires PI decision because it is not the main Section 5 target |
| Boundary-aware active estimate | active but constrained with boundary-aware support/mass near zero | active unless separately changed | active | active | explicit constrained prior/likelihood contract required | record/defer until D119 result and prior-boundary contract; no runtime yet |
| Joint `lamb_cbl`/`NU_CBL` reparameterization | active through a new transformed total coefficient | active unless separately changed | active | active | must prove algebraic equivalence or state model change | derivation-needed; no runtime yet |

## Runtime Admissibility Decision

D120 does not nominate a new active-`lamb_cbl` runtime branch yet.

Reasons:

1. H1, H2, and H3 were already explored by D83-D89 and do not solve the
   observation/state issue.
2. A no-CBL-observable robustness contract is source-plausible, but it changes
   the empirical target and therefore needs a senior-PI decision before runtime.
3. A boundary-aware active estimate or joint `lamb_cbl`/`NU_CBL`
   reparameterization may be scientifically sensible, but it lacks a written
   prior/likelihood and algebraic equivalence contract.
4. D119 already tests the currently runnable restricted sensitivity, so a new
   active branch should not interrupt it.

## Next Legitimate Active-CBL Node

The next active-CBL work, after D119 is classified, should be one of:

```text
D121_BOUNDARY_AWARE_LAMBCBL_PRIOR_LIKELIHOOD_CONTRACT
D121_CBL_OBSERVATION_STATE_ROBUSTNESS_TARGET_PI_DECISION_PACKAGE
D121_JOINT_LAMBCBL_NUCBL_ALGEBRA_EQUIVALENCE_OR_MODEL_CHANGE_NOTE
```

The choice depends on the scientific target:

- If the target is a reportable restricted BGS candidate, D119 may be enough
  with explicit nonclaims.
- If the target is full active restoration, D121 should start with the
  boundary-aware prior/likelihood contract.
- If the target is a no-CBL-effect robustness model, D121 needs a PI decision
  because it changes the estimation target relative to the main BGS Section 5
  model.

## Nonclaims

```text
No active lamb_cbl repair.
No posterior validity.
No full-54 BGS truth.
No proof that liquidity effects are zero.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
```
