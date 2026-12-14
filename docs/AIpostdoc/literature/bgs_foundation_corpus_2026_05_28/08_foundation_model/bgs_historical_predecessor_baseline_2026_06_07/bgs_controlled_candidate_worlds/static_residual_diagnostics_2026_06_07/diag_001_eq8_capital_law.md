# STATIC-DIAG-001: SW Equation 8 Capital-Law Factor

Date: 2026-06-07

Break:

```text
BREAK-EQ8-001
```

## Question

For the capital accumulation equation, does source-static evidence favor:

```text
BGS-CW-A: include (1+betabar*gamma) in the investment-shock coefficient
BGS-CW-B: omit that factor, following the Pfeifer SW executable witness
```

## Source And Witness Comparison

| item | evidence |
| --- | --- |
| SW/Pfeifer header | `ANCH-SW-HDR-EQ8` states the SW code implementation omits `(1+cbetabar*cgamma)` relative to the paper expression. |
| SW/Pfeifer sticky code | `ANCH-SW-CODE-EQ8-STICKY` implements `kp = (1-cikbar)*kp(-1)+cikbar*inve + cikbar*cgamma^2*csadjcost*qs`. |
| SW/Pfeifer flex code | `ANCH-SW-CODE-EQ8-FLEX` implements the same no-factor coefficient for `kpf`. |
| BGS paper source | `ANCH-BGS-C59` gives capital accumulation with `(1 + beta)` multiplying the investment-shock coefficient. |
| BGS YAML sticky witness | `ANCH-BGS-YAML-L45` includes `(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i`. |
| BGS YAML flex witness | `ANCH-BGS-YAML-L104` includes `(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i`. |

## Static Residual Logic

Normalize the common capital law form as:

```text
k_t = (1-k_1) k_{t-1} + k_1 i_t + A_i eps_{i,t}
```

The source-faithful candidate sets:

```text
A_i^A = (1+betabar*gamma) k_1 gamma^2 phiss
```

The SW executable-witness candidate sets:

```text
A_i^B = k_1 gamma^2 phiss
```

Relative to the BGS source and BGS YAML witness, the static coefficient residual is:

```text
residual_A = 0
residual_B = -betabar*gamma*k_1*gamma^2*phiss
```

This residual is algebraic and source-static. It is not a numerical simulation result.

## Diagnostic Result

| branch | source-static status | code-static status | interpretation |
| --- | --- | --- | --- |
| `BGS-CW-A` | `PASS_SOURCE_STATIC` | `PASS_BGS_YAML_STATIC` | matches BGS C.59 and local BGS YAML lines 45/104 |
| `BGS-CW-B` | `FAILS_BGS_SOURCE_STATIC_FOR_EQ8` | `PASS_SW_EXECUTABLE_WITNESS_STATIC` | matches Pfeifer SW `.mod` code but not the BGS source/YAML coefficient |

## Diagnostic Verdict

```text
EQ8_SOURCE_STATIC_FAVORS_BGS_CW_A
BGS_CW_B_REMAINS_SW_CODE_FAITHFUL_COMPARATOR
NO_RUNTIME_OR_MODEL_CORRECTNESS_CLAIM
```

## Non-Claims

This diagnostic does not prove that `BGS-CW-A` is a correct BGS model. It only says the capital-law
coefficient for this single break is source-static aligned with BGS C.59 and BGS YAML, while
`BGS-CW-B` records the SW executable-witness alternative.

