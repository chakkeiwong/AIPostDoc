# Exact-Same-Object Candidate Evidence Matrix

Date: 2026-07-15

Status: `POINT_MOMENT_BRIDGE_SELECTED_WITH_PRINTED_OBJECT_LIMIT`

## Evidence Classes

| Class | Meaning |
| --- | --- |
| Recovered fact | Explicit in the primary paper or a hash-bound source artifact |
| Source-grounded inference | Mathematical or implementation consequence that follows from recovered facts but is not printed as an algorithm |
| Third-party witness | Useful independent code behavior or documentation, not author code or truth |
| Conjectural repair | A necessary choice not determined by current sources |

## Candidate Ranking

| Rank | Candidate | Supporting evidence | Blocking or limiting evidence | Decision |
| --- | --- | --- | --- | --- |
| 1 | First-order spectral population point-moment bridge | Paper explicitly says first-order log-linear solution, `G_(t-1)` reconstruction, theoretical moments, HP 1600, and unfiltered output growth. All ten point rows have explicit population operators. Pfeifer code corroborates equations, timing, observables, and row inventory. | Infinite-sample spectral/HP algorithm is source-grounded inference, not recovered author code. Specification-1 `mu_g` is ambiguous. Table 5 parameter covariance and delta-method convention are absent. | Select for a separately authorized ten-point-moment implementation, with exact-Table uncertainty blocked. |
| 2 | Recovered historical author runtime/code | A verified historical program emitting Table 5 would be the strongest lineage witness and might reveal integration and delta-method conventions. | No author runtime has been recovered. Current official Dynare source contains a working-paper/GHH illustration and Pfeifer's published-paper implementation is explicitly third-party. Public-search failures are not absence proof. | Keep open as provenance branch; do not make it the critical path. |
| 3 | Empirical data and GMM reconstruction | Paper describes GMM estimation, empirical moments, and delta-method inference. A future empirical lane could recover Table 4 and data-side Table 5 objects. | It is a different scientific object, needs data vintage/transformation/instrument/weighting evidence, and does not by itself recover theoretical point moments. | Defer to a new human scope. It cannot substitute for candidate 1. |

## Claim-Level Evidence Matrix

| Claim or choice | Evidence class | Evidence | Current verdict |
| --- | --- | --- | --- |
| The target point values are theoretical moments | Recovered fact | Paper pp. 82 and 93-95; extract lines 684-689 and 1096-1185 | Accepted |
| The model is solved at first order around a deterministic steady state | Recovered fact | Paper extract lines 684-689 | Accepted |
| Trending levels use `G_(t-1)` | Recovered fact | Paper extract lines 525-555 | Accepted |
| Level moments use a two-sided HP filter with lambda 1600 | Recovered fact | Paper extract lines 242-315, 466-469; Table 5 definitions | Accepted |
| Output growth is an unfiltered first difference | Recovered fact | Paper lines 289-301, 466-469; Pfeifer line 113 | Accepted |
| Population moments can be obtained by spectral integration of the first-order state space | Source-grounded inference | Standard covariance/spectral consequence of a stable linear solution; consistent with paper statement that moments come from solution coefficients | Accepted for scoping, requires mathematical review and implementation checks |
| The integrated trend can be combined with the HP transfer without simulating a finite history | Source-grounded inference | `G_(t-1)` normalization plus two-sided linear HP operator | Accepted for scoping, subject to zero-frequency and grid-convergence tests |
| NX is a filtered output share rather than logged level exports | Recovered fact plus third-party witness | Paper Table 5 notation/definitions; Pfeifer comments and lines 103, 231-248 | Accepted |
| Mexico specification-1 uses `beta=0.98` | Recovered fact | Paper Table 3 and text, extract lines 850-878 | Primary branch required |
| Mexico specification-1 uses `mu_g=log(1.0066)` | Third-party witness plus transfer hypothesis | Pfeifer lines 70-79 import 0.66%; paper Table 4 estimates 0.66 only in column 4 while specification 1 says nonestimated values come from Table 3, where `mu_g` is absent | Unresolved; nominal reconstruction value only, not a paper fact |
| Dynare's 512-point filtered theoretical grid is scientifically sufficient | Third-party software default | Current Dynare manual documents default 512 and warns larger grids may be needed for persistent processes | Rejected as a default; require convergence |
| Pfeifer's finite-simulation `full_v3` validates the spectral bridge | Third-party diagnostic | 20 accepted processes, mixed compatibility against paper point targets | Explanatory cross-check only; different estimator/object |
| Table 5 parenthetical model standard errors can be recovered from printed marginal parameter SEs | Unsupported/conjectural | Paper requires delta method; covariance matrix and convention absent | Blocked; diagonal covariance is forbidden as same-object claim |
| Current public-search failure proves historical author code does not exist | Unsupported | Search routes were bounded and incomplete | Rejected; absence is not established |

## Selected Bridge Decision

The best scientifically defensible reconstruction is the first-order spectral
population point-moment bridge. It dominates another finite simulation
because it targets population moments directly, and it dominates empirical
GMM reconstruction for the narrow theoretical-moment question.

The strongest honest verdict is:

```text
POINT_MOMENT_BRIDGE_READY_FOR_SEPARATE_AUTHORIZATION_WITH_EXACT_TABLE_UNCERTAINTY_BLOCKED
```

This verdict would be overturned if verified author code establishes a
different Table 5 operator, if mathematical review finds that the spectral HP
construction does not reproduce the paper's stated transformations, or if a
future implementation fails state-space and grid-convergence vetoes.

## What A Reader Can Learn Now

The earlier finite simulation was not a scientific endpoint. Current evidence
supports a sharper reconstruction: the ten published point moments are
computable, in principle, from a first-order state-space solution and explicit
frequency-domain transformations without Monte Carlo noise. What remains
uncertain is exact historical implementation identity, the specification-1
mean-growth convention, and the delta-method uncertainty layer. Those limits
block a complete printed-Table-5 claim, not the point-moment bridge itself.
