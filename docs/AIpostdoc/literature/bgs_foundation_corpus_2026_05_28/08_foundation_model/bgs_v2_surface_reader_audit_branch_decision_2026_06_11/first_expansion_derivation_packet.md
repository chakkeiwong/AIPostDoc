# First Expansion Derivation Packet: L64A

Date: 2026-06-11

## Packet Status

```text
SOURCE_LED_DERIVATION_PACKET_FOR_FIRST_EXPANSION_BRANCH
BRANCH = L64-A_CODE_EULER_NEGATIVE_RD_LAG
STATUS = PLANNING_LEADING_NOT_SOURCE_CERTIFIED
```

## Source-Led Derivation Path

The first expansion branch starts from BGS C.34:

```text
Omega_t =
  (Lambda_t / Lambda_{t-1})
  [(1 - theta) + theta (1 + mu_t) nu_{n,t}]
```

The derivation has two pieces.

## Piece 1: Household-SDF Contribution

The deposit Euler identity for a non-contingent payoff from `t-1` to `t` is:

```text
(Lambda_t / Lambda_{t-1}) R^d_{t-1} = 1
```

Log-linearizing gives:

```text
hat(Lambda_t / Lambda_{t-1}) + rd_{t-1} = 0
```

Therefore:

```text
hat(Lambda_t / Lambda_{t-1}) = -rd_{t-1}
```

Under the level-times-linearized convention used in the local YAML witness, this contributes:

```text
-OM * rd(-1)
```

to the linearized banker SDF row.

## Piece 2: Banker Continuation Bracket

The continuation bracket is:

```text
B_t = (1 - theta) + theta (1 + mu_t) nu_{n,t}
```

The first-order bracket contribution is recorded in the existing package as:

```text
theta * NU_N * ((1 + MU) * nu_n + MU * mu)
```

This is not independently re-derived here as a new source claim; it is inherited from the
source-led node derivation and YAML scaling convention.

## Combined First Expansion Row

Combining the household-SDF and bracket pieces gives the first expansion branch:

```text
OM * omeg_t
= -OM * rd_{t-1}
  + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t)
```

This is the same sign/timing pattern as official public YAML line 64:

```text
omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
```

## Adjacent Timing Consistency

The branch is coherent with the following timing pattern:

| source/YAML row | timing role | L64A implication |
| --- | --- | --- |
| C.24 / old-bank net worth | deposits raised in `t-1` repay at `t` | lagged `rd(-1)` is natural |
| C.34 / banker SDF | current SDF contains multiplier ratio from `t-1` to `t` | household-SDF piece maps to lagged deposit return |
| C.37 / net-worth shadow value | forward FOC from `t` to `t+1` uses current `rd_t` | YAML line 62 can use current `rd` while line 64 uses lagged `rd(-1)` |
| YAML line 66 | old-bank net worth uses lagged deposit repayment | consistent with C.24 and line 64 timing |

## Why This Does Not Certify L64A

The public/local paper witness around C.75 can still be read as positive. The branch is not
certified because:

```text
visible C.75 retains a positive-sign witness
no author TeX/source-generation witness was found
no public erratum/source note adjudicates the conflict
```

## Derivation Verdict

```text
L64A_FIRST_EXPANSION_DERIVATION_COHERENT_WITH_C24_C34_C37_AND_OFFICIAL_YAML
L64A_NOT_SOURCE_CERTIFIED_BECAUSE_C75_PRINTED_POSITIVE_WITNESS_REMAINS
L64B_AND_L64C_RETAINED
NO_MODEL_FILE_OR_RUNTIME_AUTHORIZED
```
