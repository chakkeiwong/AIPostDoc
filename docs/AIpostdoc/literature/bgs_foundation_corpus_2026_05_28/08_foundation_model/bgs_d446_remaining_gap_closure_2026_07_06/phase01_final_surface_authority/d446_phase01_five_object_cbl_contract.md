# D446 Phase 01 Five-Object CBL Contract

Date: 2026-07-06 HKT

## Purpose

State the exact central-bank-liquidity objects that must be resolved before a
surface can be promoted from restricted active-lambda paper-shadow to final
full-BGS.

## Evidence Baseline

- D83 CBL derivation note.
- D283 active-lambda surface-of-record result.
- D285 active-lambda multipoint pydsge-Dynare bridge.
- D429 Phase 02 CBL/liquidity derivation delta sheet and final-surface matrix.
- D445 final committee report prose.
- BGS source-equation inventory and PI reading note for Appendix C bank,
  policy, linearized, observable, and shock/process blocks.

## Contract Objects

| Object | Source role | Current restricted active-lambda treatment | Why it blocks final full-BGS authority |
| --- | --- | --- | --- |
| `lambda_CBL` / `lamb_cbl` | Direct liquidity relaxation parameter in the bank incentive/loan-supply row. BGS text says liquidity relaxes the incentive constraint and discusses low estimated liquidity effect. | Restored positive value/prior. D285 YAML uses `lamb_cbl*cbl` in the bank incentive row and gamma prior `lamb_cbl: [gamma,3.0,3.0]`. D285 parameter order maps `lamb_cbl` at index 42. | Positive direct lambda support is defensible for the restricted surface, but it does not by itself settle total liquidity effect because other CBL channels remain coupled. |
| `NU_CBL` / liquidity shadow propagation | Shadow-value propagation term appearing in earlier/full implementation logic through the total incentive-row coefficient `lamb_cbl + NU_CBL`. | Set to zero in the active-lambda paper-shadow surface: YAML `NU_CBL : 0`; Dynare `DYN_NU_CBL = 0`. | This is a modeling restriction. D83 shows that in the fuller implementation `NU_CBL` depends on lambda, banker continuation, liquidity persistence, and return objects; setting only lambda to zero does not zero total effect. |
| Lagged old-bank CBL cashflow | Old-bank net-worth law contains the lagged liquidity cashflow term `(R-RCBL)/Y*cbl(-1)`. | Retained in the active-lambda surface. D285 YAML line 66 and Dynare row NRP-016 keep `(R-RCBL)/Y*cbl(-1)`. | The source says liquidity is lent at zero nominal interest and enters balance-sheet/net-worth accounting. Turning off the incentive effect does not automatically remove this lagged cashflow channel. |
| CBL AR(1) state and shock | Liquidity follows an exogenous process, BGS policy/process block C.41/C.96 family. | Retained as `cbl = rho_cbl*cbl(-1) + e_cbl`; parameters include `rho_cbl` and `sig_cbl`; shock `e_cbl` is mapped in pydsge-Dynare order. | The state can remain as an observable/accounting object even if structural effect is restricted. Final surface must state whether CBL is policy state, structural channel, observable only, or removed. |
| CBL observable/measurement and zero-steady-state convention | Estimation observes CBL and the CBL stock has special level/log/zero-steady-state handling. | Retained as `CBL : 0 + cbl` in YAML and `CBL = cbl` in Dynare. `RCBL = 1/PI` encodes zero nominal liquidity rate in the real-rate convention. | Final surface authority requires a source-backed measurement and units contract: keeping the observable while altering structural channels can change likelihood and interpretation. |

## Mathematical Implication

D83 shows the key failure of a one-parameter interpretation. In the fuller CBL
logic, the contemporaneous liquidity coefficient is

```text
C_incentive = lamb_cbl + NU_CBL
```

with

```text
NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl + OM*R)
         / (1 - betabar*theta*rho_cbl*(1+MU)).
```

Therefore setting only `lamb_cbl = 0` generally leaves a nonzero implemented
liquidity coefficient. The D445 report records that, under an audited
calibration, `lambda_CBL=0` can still leave a large total implemented CBL
coefficient, while the value that zeroes the total coefficient is outside the
nonnegative gamma-prior support.

## D446 Contract Decision

The five-object contract is not resolved by current evidence. The restricted
active-lambda paper-shadow surface is defensible because it states its
restriction explicitly:

```text
direct positive lamb_cbl term retained;
NU_CBL propagation set to zero;
lagged cbl cashflow retained;
cbl AR(1) and observable retained;
source gamma prior for lamb_cbl restored.
```

That is a coherent restricted surface with code evidence, not a final full-BGS
surface. A final full-BGS promotion would require either:

1. source-backed active-CBL/full-54 repair that explains all five objects;
2. a derivation proving the active-lambda restriction is equivalent to the BGS
   intended full surface for the claims made; or
3. an explicit PI/scientific narrowing decision that the committee submission is
   restricted rather than final full-BGS.

## Nonclaims

- This contract does not reopen exact OBC validation.
- This contract does not prove the published paper wrong.
- This contract does not certify publication-grade posterior convergence.
- This contract does not validate any posterior or synthetic result from a
  surface other than the scoped surface.
