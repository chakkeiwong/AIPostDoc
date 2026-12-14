# D65 `lamb_cbl` Next Decision Record

Date: 2026-06-22

## Decision

```text
STOP_BLIND_LAMB_CBL_RUNTIME
REPORT_FINITE_CANDIDATE_FAMILIES_WITH_ACTIVE_LAMB_CBL_BLOCKED
CREATE_D66_ONLY_IF_IT_IS_SOURCE_BACKED_AND_ENDPOINT_ORIENTED
```

D65 chooses the honest finite-family/non-identifiability report path. A new
active-`lamb_cbl` runtime phase is not justified by the present evidence.

## Why

The active `lamb_cbl` failure survives the most obvious support repair. The
paper's own table and prose say low or zero liquidity-effect values are
plausible, and the D64 low-support probe found exactly that boundary. The
resulting Hessian failure is therefore not a random optimizer accident.

## What Would Justify Reopening Active `lamb_cbl`

Any future `lamb_cbl` runtime must satisfy all four pre-runtime checks:

| check | required content |
| --- | --- |
| source rationale | exact BGS paper/code/data location showing why the current mapping may be incomplete |
| hypothesis node | one concrete explanation: measurement mismatch, boundary-aware parameterization, derived-parameter recomputation, or banker-admissibility interaction |
| expected diagnostic | what should change if the hypothesis is right |
| nonclaim boundary | what the run cannot prove even if it passes |

Examples of legitimate future nodes:

| node | pre-runtime question | possible diagnostic |
| --- | --- | --- |
| `D66-LCBL-MEASUREMENT` | Is `CBL : 0 + cbl` scaled or transformed differently from the BGS data construction? | compare local data series, observable units, and YAML measurement to the paper's Appendix A/FRED definition |
| `D66-LCBL-BOUNDARY-PARAMETERIZATION` | Does a parameter with posterior mass at zero require a boundary-aware treatment rather than interior Hessian covariance? | derive a transformed or mixture/spike-near-zero diagnostic and state an alternative covariance gate |
| `D66-LCBL-NUCBL-INTERACTION` | Does `NU_CBL` create singular curvature through `theta`, `rho_cbl`, `MU`, or banker admissibility? | inspect derivative sensitivities and run a bounded fixed-vs-active local curvature check only after math audit |

## What Is Not Legitimate

```text
No optimizer rerun with only new starts.
No wider bounds without a source/code hypothesis.
No source YAML/data/model edit under current authorization.
No posterior or counterfactual claim from 40-draw mechanics.
No final BGS truth claim from D63 or D64.
```

## Immediate Next Frontier

The next useful frontier is report assembly and, if needed, a small D66
source-backed audit that works backward from the final report/code gates:

```text
BGS_D66_FINAL_FINITE_FAMILY_REPORT_AND_OPTIONAL_LAMB_CBL_SOURCE_NODE
```

The D66 endpoint should be either:

1. a final senior-PI-readable finite-family report with exact code artifacts,
   restrictions, blockers, and nonclaims; or
2. one newly justified `lamb_cbl` measurement/parameterization node with a
   bounded diagnostic plan.

It should not restart broad debugging.

