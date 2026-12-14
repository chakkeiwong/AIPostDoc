# Equation Inventory And Static Code Map

Date: 2026-07-14

| Source unit | Scientific role | Pinned code location | Static status | Open obligation |
| --- | --- | --- | --- | --- |
| eq. (1) | production with level and trend productivity | lines 85, 122 | direct normalized mapping | verify exponent/normalization derivation |
| eq. (2) | transitory AR(1) shock | line 86 | direct mapping | none for intake |
| growth law following eq. (2) | cumulative trend and AR(1) growth shock | lines 87, 168-180, 217-229 | mapped with `G_{t-1}` reaccumulation | verify initial condition and indexing numerically |
| detrending definition | `x_t/G_{t-1}` information timing | lines 50, 85, 91, 98, 171-179 | consistent on static reading | historical-code comparison |
| eq. (3) | consumption-leisure CRRA utility | lines 88-90, 132-134 | direct mapping | verify FOC scaling cancellation |
| eq. (4) | nonnormalized resource constraint | represented through normalized eq. (7) | indirect mapping | derive normalization explicitly |
| eq. (5) | debt-elastic interest rate | line 92 | functional mapping | inspect SGU source; verify normalization of debt gap |
| eq. (6) | recursive normalized problem | model FOCs lines 93-97 | code contains conditions, not Bellman object | derive discount-growth factor and transversality obligations |
| eq. (7) | normalized resource constraint | line 91 | direct structural mapping | verify debt timing and adjustment-cost algebra |
| eq. (8) | capital accumulation/investment | line 98 | direct mapping | verify source/code `X` definition |
| eqs. (9)-(11) | Beveridge-Nelson decomposition | absent | missing | source derivation required for direct-estimation replication |
| eqs. (12)-(14) | random-walk variance shares | absent | missing | source derivation and estimator required |
| Table 3 | calibrated parameters | lines 60-68 | mostly mapped | resolve printed `beta=0.98` versus code `1/1.02` |
| Table 4 specification 1 | shock standard deviations | lines 197-207 | Mexico and Canada mapped | distinguish estimated inputs from reproduced estimates |
| Figure 3 | IRFs to trend and transitory shocks | lines 145-192 | implemented | runtime not authorized or assessed |
| Table 5 specification 1 | business-cycle moments | lines 194-261 | simulated approximation implemented | paper uses theoretical moments; seed/uncertainty missing |
| Figure 5 | empirical/model Solow-residual autocovariances | absent | missing | data and standard-error construction required |
| Figure 6 | Kalman-smoothed sudden-stop reconstruction | absent | missing | data, smoother, and parameter contract required |

This inventory is explanatory intake substrate. It does not satisfy full
foundation equation-count floors or certify derivation/code alignment.

