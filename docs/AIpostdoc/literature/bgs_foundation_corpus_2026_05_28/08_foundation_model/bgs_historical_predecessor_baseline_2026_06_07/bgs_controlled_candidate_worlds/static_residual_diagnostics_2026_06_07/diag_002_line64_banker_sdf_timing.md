# STATIC-DIAG-002: BGS Line 64 Banker-SDF Timing

Date: 2026-06-07

Break:

```text
BREAK-L64-001
```

## Question

Can source-static evidence resolve whether YAML line 64 should use:

```text
source-timing branch: timing derived from BGS C.75 and GK banker-SDF recursion
YAML-faithful branch: omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
```

## Source And Witness Comparison

| item | evidence |
| --- | --- |
| BGS source C.75 | `ANCH-BGS-C75` gives the linearized banker SDF but the text extraction is typography-fragmented around the deposit-rate timing. |
| GK source anchors | `SEQ-GK2013-011` to `SEQ-GK2013-013` define bank-adjusted SDF and spread FOCs; these support the conceptual timing but not an immediate BGS line-64 edit. |
| BGS derivation slice | `ANCH-BGS-SLICE-C75` maps C.75 to YAML line 64 and explicitly records a timing note. |
| YAML witness | `ANCH-BGS-YAML-L64` uses lagged `rd(-1)`. |
| adjacent YAML rows | line 62 uses `nu_n = omeg(+1)+rd`; lines 58/60 use future risky returns and current `rd`; line 66 uses `rd(-1)` in old-bank net worth. |

## Static Residual Logic

Unlike eq. (8) and line 68, this diagnostic does not reduce to a simple source-variable mismatch.
The source equation is a linearized stochastic discount factor and depends on the dating convention
for:

```text
deposit contracts
household SDF
banker continuation value
linearized net-worth timing
```

The source text around C.24 says deposits raised in period `t-1` have an interest rate determined in
the same period, while risky asset returns are only known at the beginning of period `t`. This makes
the presence of a lagged deposit-rate term in line 64 plausible, but not mechanically certified for
the linearized banker SDF without a dedicated timing derivation.

## Follow-Up Timing Derivation

The dedicated package:

```text
../break_l64_banker_sdf_timing_derivation/
```

audits the timing from BGS C.24, C.34, C.37, and C.75. Claude review round 01 rejected the stronger
claim that YAML line 64's `rd(-1)` is source-certified. The repaired status is that `rd(-1)` is
plausible from C.24/C.34/C.37 and adjacent YAML rows, but not certified because C.75 remains
printed/extraction hazardous.

## Diagnostic Result

| branch | source-static status | code-static status | interpretation |
| --- | --- | --- | --- |
| source-timing branch | `UNRESOLVED_WITH_RD_LAG_HYPOTHESIS` | `N/A` | C.24/C.34/C.37 make `rd(-1)` plausible; C.75 hazard blocks certification |
| YAML-faithful line-64 branch | `PASS_YAML_STATIC_UNCERTIFIED_SOURCE_TIMING` | `PASS_YAML_STATIC` | local YAML uses `rd(-1)`, but source consistency remains unresolved |

## Diagnostic Verdict

```text
LINE64_STATIC_DIAGNOSTIC_UPDATED_AFTER_TIMING_DERIVATION
BREAK_L64_TIMING_REMAINS_UNRESOLVED_WITH_NO_RUNTIME_CERTIFICATE
YAML_RD_LAG_PLAUSIBLE_NOT_CERTIFIED
PRINTED_C75_SIGN_OR_LAYOUT_HAZARD_RECORDED
NO_RUNTIME_OR_CODE_EDIT_AUTHORIZED
```

## Non-Claims

This diagnostic does not say line 64 is wrong. It also does not say line 64 is correct. It preserves
the accepted review constraint: `BREAK-L64-001` remains unresolved and may require additional source
derivation before static residuals are meaningful.
