# STATIC-DIAG-003: BGS Line 68 New-Banker Holdings Base

Date: 2026-06-07

Break:

```text
BREAK-L68-001
```

## Question

For new bankers' starting net worth, does source-static evidence favor:

```text
BGS-CW-A: bank-held quantities kb(-1), bb(-1)
BGS-CW-B: total quantities k(-1), b(-1), following local YAML line 68
```

## Source And Witness Comparison

| item | evidence |
| --- | --- |
| BGS C.25 | `ANCH-BGS-C25` says new bankers' starting capital is a share of last period asset holdings of the banking sector. |
| BGS C.77 | `ANCH-BGS-C77` uses `Kb` and `Bb` bank-held asset bases in the linearized new-bankers equation. |
| BGS scaling bundle | `ANCH-BGS-SCALE-C77` derives the bank-holdings YAML-style version with `kb(-1)`, `bb(-1)`. |
| YAML old-bank row | `ANCH-BGS-YAML-L66` uses bank-held `kb(-1)` and `bb(-1)` in the old-bank net-worth law. |
| YAML new-bankers row | `ANCH-BGS-YAML-L68` uses total `k(-1)` and `b(-1)`. |
| YAML market clearing | `ANCH-BGS-YAML-L76-L77` separates total `k,b` from bank holdings `kb,bb`, household holdings `kh,bh`, and QE shocks. |

## Static Residual Logic

Normalize the new-bankers row as:

```text
N_N nn_t = omega/gamma [
  KB_Y (q_{t-1} + X^K_{t-1})
  + QB BB_Y (qb_{t-1} + X^B_{t-1})
]
```

The source-faithful branch sets:

```text
X^K = kb
X^B = bb
```

The YAML-faithful branch sets:

```text
X^K = k
X^B = b
```

Using YAML market clearing:

```text
k = KH/K*kh + KB/K*kb + eps_qe_k
b = BH/B*bh + BB/B*bb + eps_qe_b
```

the YAML-faithful branch includes total-market components that are not banking-sector holdings
unless restrictive special cases hold. Therefore the source-static difference between branches is:

```text
Delta_line68 =
omega/gamma * [
  KB_Y (k(-1)-kb(-1))
  + QB*BB_Y (b(-1)-bb(-1))
]
```

This difference is generally nonzero when household holdings or QE holdings differ from zero.

## Diagnostic Result

| branch | source-static status | code-static status | interpretation |
| --- | --- | --- | --- |
| `BGS-CW-A` | `PASS_SOURCE_STATIC` | `DIFFERS_FROM_LOCAL_YAML_LINE68` | matches BGS C.25/C.77 and line-66 bank-held convention |
| `BGS-CW-B` | `FAILS_BGS_SOURCE_STATIC_FOR_LINE68_UNLESS_SPECIAL_CASES` | `PASS_YAML_STATIC` | preserves local YAML but uses total quantities where source says banking-sector holdings |

## Diagnostic Verdict

```text
LINE68_SOURCE_STATIC_FAVORS_BGS_CW_A
BGS_CW_B_REMAINS_YAML_FAITHFUL_COMPARATOR
YAML_LINE68_TOTAL_VERSUS_BANK_HOLDINGS_MISMATCH_CONFIRMED_STATICALLY
NO_YAML_EDIT_OR_RUNTIME_AUTHORIZED
```

## Non-Claims

This diagnostic does not prove a corrected executable model. It only says that, for line 68, the
source-static branch using `kb,bb` is better aligned with BGS C.25/C.77 than the local YAML row using
`k,b`.

