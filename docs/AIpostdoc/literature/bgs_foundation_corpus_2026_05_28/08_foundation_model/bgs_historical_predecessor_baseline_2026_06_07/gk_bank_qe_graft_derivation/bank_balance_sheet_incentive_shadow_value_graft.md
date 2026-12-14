# Bank Balance Sheet, Incentive Constraint, Shadow Value, And Net-Worth Graft

Date: 2026-06-07

Scope:

```text
compact source-led derivation bridge from GK2013 bank/QE mechanism to BGS bank/liquidity target
```

This file deliberately reuses the existing BGS extension derivation slices instead of pretending to
derive the full extension from scratch. It is a bridge into the historical-predecessor baseline
package.

## Source Anchors

| anchor | role |
| --- | --- |
| `SEQ-GK2013-007` through `SEQ-GK2013-019` | GK2013 bank balance sheet, net worth, objective, incentive constraint, SDF, FOCs, leverage, aggregate net worth |
| `SEQ-GK2013-020` through `SEQ-GK2013-028` | GK2013 central-bank LSAP, market clearing, household direct holdings |
| `SEQ-GK2011-001` and `SEQ-GK2011-002` | GK2011 moral-hazard/credit-policy ancestry |
| `SEQ-BGS-003`, `SEQ-BGS-004`, `SEQ-BGS-006`, `SEQ-BGS-008` | BGS target bank/QE/linearized/observable rows |
| `bgs_bank_liquidity_first_derivation_slice.md` | BGS C.22-C.28 and C.31-C.32 first slice |
| `bgs_bank_shadow_value_linearization_second_slice.md` | BGS C.29-C.30, C.33-C.38, and C.69-C.77 static map |
| `bgs_bank_scaling_and_runtime_readiness_bundle.md` | C.71/C.76/C.77 scaling and runtime-readiness blockers |

## Graft Derivation

### 1. GK Bank Skeleton

GK2013 starts from a constrained intermediary balance sheet:

```text
private-security holdings + long-bond holdings = bank net worth + deposits.
```

The bank retains earnings until exit, so its objective is the discounted terminal value of net worth.
Depositors supply funds only if the continuation value is at least as large as the divertible portion
of bank assets. When that incentive constraint binds, private assets and government bonds earn
positive excess returns, with the government-bond excess return scaled by the weaker-divertibility
parameter.

This skeleton is the bank/QE graft. It is not supplied by SW2007.

### 2. BGS Balance Sheet Delta

BGS preserves the constrained-intermediary skeleton but changes the balance sheet:

```text
Q_t K_{b,t} + Q^b_t B_{b,t} = N_t + D_t + L^q_t.
```

The new object is central-bank liquidity `L^q_t`. In the existing derivation slice, this is recorded
as a BGS extension, not a GK2013 primitive.

YAML witnesses:

```text
line 56: liquidity enters the loan-supply / IC FOC relation through `(lamb_cbl+NU_CBL)*cbl`
line 66: lagged liquidity contributes to the net-worth law through `(R-RCBL)/Y*cbl(-1)`
line 133: `cbl` follows its own AR(1) process
line 155: `CBL` is an observable
```

### 3. Incentive Constraint Delta

GK2013's incentive constraint makes bank continuation value exceed the divertible portions of
private securities and government bonds. BGS adds a liquidity-relaxation term:

```text
V_t >= lambda_{k,t} Q_t K_{b,t} + lambda_b Q^b_t B_{b,t} - lambda_cbl L^q_t.
```

The existing first derivation slice shows that, under binding, this implies a loan-supply equation
where liquidity supports bank capital-claim demand through the coefficient family
`nu_L + lambda_cbl`. This is the correct sign logic for the graft: liquidity relaxes the constraint;
it is not an empirical QE-sign result.

### 4. Shadow Value And Banker SDF

GK2013 defines the augmented bank discount factor from household SDF and marginal value of bank net
worth. BGS keeps the same conceptual structure and adds a liquidity shadow value. The second slice
maps:

```text
C.35-C.38 -> YAML lines 58, 60, 62, 64
```

The line 64 banker-SDF mapping has a timing note because the YAML uses `rd(-1)` in the linearized
SDF relation. This is an interface issue, not a runtime failure.

### 5. Net Worth And New Banker Scaling

The existing scaling bundle maps:

```text
C.76 -> YAML line 66
C.77 -> YAML line 68
```

Line 66 is a strong static match for old-bank net worth with capital-asset, bond, deposit, liquidity,
lagged-net-worth, and entrant terms. Line 68 remains a controlled mismatch candidate because the
BGS source C.77 uses bank holdings, while the local YAML witness uses total asset variables `k` and
`b` rather than `kb` and `bb`.

This mismatch is important, but it does not authorize a code edit or runtime test yet.

## Graft Result

The bank/QE mechanism available for a future BGS candidate is:

```text
GK2013 constrained intermediary
+ GK2013 two-asset QE mechanism
+ GK2011 moral-hazard ancestry for explanatory discipline
+ BGS liquidity relaxation and empirical/QE observable deltas
+ static YAML witness rows
```

The missing layer is:

```text
SW-GK interface contract
```

Without that contract, a future candidate would not know whether a term like `q`, `k`, `rk`, `r`,
`rd`, or `R^k` is carrying the SW macro meaning, the GK asset-pricing meaning, or the BGS
linearized/scaled meaning.

## Graft Verdict

```text
BANK_BALANCE_SHEET_INCENTIVE_SHADOW_VALUE_GRAFT_CAPTURED
LINE68_TOTAL_VERSUS_BANK_HOLDINGS_MISMATCH_CARRIED_FORWARD
LIQUIDITY_DELTA_SOURCE_DERIVED_STATIC_ONLY
NO_RUNTIME_OR_EMPIRICAL_VALIDATION
```

