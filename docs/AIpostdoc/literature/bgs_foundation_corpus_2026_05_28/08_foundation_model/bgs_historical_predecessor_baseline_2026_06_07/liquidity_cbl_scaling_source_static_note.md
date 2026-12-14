# Liquidity `cbl` Scaling Source-Static Note

Date: 2026-06-08

Block ID:

```text
PDW-012_LIQUIDITY_CBL_SCALING_SOURCE_STATIC_NOTE
```

Part of bundled execution:

```text
JPI-BGS-2026-06-08-A
```

## Purpose

This note closes the next planned source-static blocker as far as the available sources permit. It
maps the BGS central-bank liquidity object across the bank balance sheet, incentive constraint,
old-bank net-worth law, exogenous process, aggregate QE identity, and observable row.

It asks:

```text
Does liquidity `cbl` remain a source-static blocker for a future model-file plan, or only an
executable/code-convention flag?
```

## Evidence Contract

| field | value |
| --- | --- |
| question | Can BGS C.27/C.41/C.71/C.76/C.81 and YAML lines 56, 66, 133, 136, 155 be mapped to a coherent source-static liquidity convention? |
| baseline/comparator | prior BGS bank-liquidity slice, bank-scaling bundle, BGS Appendix C text, and local YAML static witness |
| primary criterion | classify liquidity rows as source-static plannable, source-static partial, or unresolved |
| veto diagnostics | treating `cbl` as empirically validated, treating YAML parser scaling as source proof, editing YAML, running pydsge, or claiming model-file readiness |
| non-claims | no executable validation, no OBC validation, no likelihood/posterior/counterfactual evidence, no thesis/final PDF claim |

## Source Sequence

### 1. Liquidity enters the bank balance sheet as funding support

BGS states the representative bank balance sheet as:

```text
Q_t K_{b,t} + Q^b_t B_{b,t} = N_t + D_t + L^q_t.
```

The liquidity object `L^q_t` is therefore a funding-side support object. It is not a productive
capital stock, not a household direct-holding object, and not the same as private-security or
government-bond QE purchases.

### 2. Liquidity relaxes the incentive constraint

BGS C.27 adds liquidity to the GK-style incentive constraint as a negative diversion-side term:

```text
V_t >= lambda_{k,t} Q_t K_{b,t} + lambda_b Q^b_t B_{b,t} - lambda_cbl L^q_t.
```

Combining the value-function guess with the binding incentive constraint yields the liquidity
support term:

```text
(nu_{L,t} + lambda_cbl) L^q_t.
```

Static YAML witness:

```text
line 56: ... + (lamb_cbl+NU_CBL)*cbl
```

Verdict:

```text
C27_C71_TO_YAML_LINE56_SOURCE_STATIC_PLANNABLE
```

### 3. Liquidity enters old-bank net worth through a return spread

BGS C.24/C.76 include the old-bank net-worth effect of liquidity. The source sign is:

```text
(R - R^L) L^q_{t-1}
```

after substituting the balance sheet into the old-bank net-worth law. The economic meaning is that
liquidity supports net worth when its repayment/return cost differs from the deposit funding return.

Static YAML witness:

```text
line 66: +(R-RCBL)/Y*cbl(-1)
```

The sign and economic role match the source-static derivation. The remaining issue is the exact
normalization of `cbl`: BGS C.41/C.81 define the process variable as a percentage of GDP, while line
66 divides `cbl` by `Y`. That is not a source contradiction by itself; it is a code-convention flag
about whether the YAML `cbl` token is a level, GDP ratio, percentage, or parser-scaled observable.

Verdict:

```text
C76_TO_YAML_LINE66_SOURCE_STATIC_SIGN_AND_ROLE_PASS
CBL_LEVEL_VERSUS_GDP_RATIO_REMAINS_EXECUTABLE_CONVENTION_FLAG
```

### 4. Liquidity has its own exogenous process and observable

BGS C.41 and C.81 define the liquidity process:

```text
tilde L_t = rho_cbl * tilde L_{t-1} + epsilon_CBL,t,
```

where the source says `tilde L` is central-bank liquidity as a percentage of GDP. The YAML witness is:

```text
line 133: cbl = rho_cbl*cbl(-1) + e_cbl
line 155: CBL = 0 + cbl
```

YAML line 136 also constructs:

```text
qe_all = eps_qe_b_GDP + eps_qe_k_GDP + cbl
```

This is source-static coherent if `cbl` is read as the GDP-scaled liquidity observable/process token.
It does not prove that the exact parser scaling used in line 66 has the correct magnitude.

Verdict:

```text
C41_C81_TO_YAML_LINES133_136_155_SOURCE_STATIC_PLANNABLE
MEASUREMENT_MAGNITUDE_NOT_RUNTIME_VALIDATED
```

## Row-Level Classification

| row family | source anchors | YAML witness | source-static verdict | remaining flag |
| --- | --- | --- | --- | --- |
| bank liquidity relaxation in IC/loan-supply row | BGS C.27/C.31-C.32/C.71; prior liquidity derivation slice | line 56 | `SOURCE_STATIC_PLANNABLE` | no runtime validation |
| old-bank net-worth liquidity term | BGS C.24/C.76; bank-scaling bundle | line 66 | `SOURCE_STATIC_SIGN_AND_ROLE_PASS` | `CBL_LEVEL_VERSUS_GDP_RATIO_EXECUTABLE_CONVENTION_FLAG` |
| liquidity exogenous process | BGS C.41/C.81 | line 133 | `SOURCE_STATIC_PLANNABLE_AS_GDP_SCALED_PROCESS` | no parser scaling validation |
| aggregate QE identity | BGS policy/QE observable block | line 136 | `STATIC_MEASUREMENT_MAP_PLANNABLE` | no empirical claim |
| liquidity observable | BGS C.41/C.81 | line 155 | `SOURCE_STATIC_PLANNABLE_AS_CBL_OBSERVABLE` | no data/likelihood claim |
| liquidity shadow-value calibration | BGS C.38 lineage; prior scaling bundle | YAML line 204 | `SOURCE_CONSISTENT_CODE_WITNESS` | not fully derived as executable calibration |

## Binary Verdict

```text
LIQUIDITY_CBL_SOURCE_STATIC_PLANNING_PASS_WITH_EXECUTABLE_CONVENTION_FLAG
```

Reason:

```text
Liquidity `cbl` no longer needs to be treated as a source-static blocker for row-level model-file
planning. Its sign, role, process, aggregate-QE identity, and observable mapping are coherent at the
source-static level. The remaining uncertainty is an executable/code-convention flag about the
level-versus-GDP-ratio scaling used when the bank net-worth row divides `cbl` by `Y`.
```

## Consequence For The Candidate Spine

The row table should be updated as follows:

```text
RSP-011: SOURCE_STATIC_PLANNABLE_WITH_CBL_EXECUTABLE_CONVENTION_FLAG
RSP-016: SOURCE_STATIC_SIGN_AND_ROLE_PASS_WITH_CBL_EXECUTABLE_CONVENTION_FLAG
RSP-024: SOURCE_STATIC_PLANNABLE_AS_GDP_SCALED_CBL_PROCESS
RSP-025: STATIC_MEASUREMENT_MAP_PLANNABLE_WITH_NO_EMPIRICAL_CLAIM
```

This does not make the model file ready because line 64 remains unresolved and method/runtime remain
deferred.

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
```
