# Theoretical-Moment Default And Assumption Ledger

Date: 2026-07-15

Status: `SCOPING_LEDGER_NO_DEFAULT_PROMOTION`

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Published JPE model, Cobb-Douglas utility | Primary paper; pinned Pfeifer published-paper reconstruction | Correct target family for Table 5 panel A | Working-paper/GHH model silently substituted | Source/model identity manifest and equation inventory | Reviewed target definition |
| Mexico, Table 5 specification 1 | Primary paper Table 5 and Table 4 column 1 | Governing target | Canada or another specification selected | Exact parameter and target manifest | Reviewed target definition |
| `beta=0.98` primary | Paper Table 3 and calibration text | Exact printed benchmark | Pfeifer's `1/1.02` code value silently inherited | Emit beta; optional code-beta result may be explanatory only | Paper baseline |
| `mu_g=log(1.0066)` nominal candidate | Pfeifer code; 0.66% is Table 4 Mexico column-4 estimate | Only source-grounded executable candidate currently found | Column-4 estimate is incorrectly called the specification-1 value; changed steady state shifts moments | Label nominal branch; report sensitivity at `log(1.0051)` and `log(1.0081)` (column-4 estimate plus/minus its printed 0.15 percentage-point SE) | Transfer hypothesis, never an uncontested default |
| `rho_g=0.01`, `rho_z=0.95` | Paper Table 4 note for nonestimated persistence; Pfeifer code | Explicit specification-1 fixed values | Persistence silently taken from another column/model | Emit parameters and compare to target manifest | Reviewed paper default |
| `sigma_g=0.0281`, `sigma_z=0.0048` | Paper Table 4 Mexico column 1 | Estimated specification-1 shock SDs | Percent values used as levels or variances | Unit tests on shock covariance and emitted manifest | Reviewed target estimates |
| Remaining structural parameters (`gamma=.36`, debt/output=.1, `psi=.001`, `alpha=.68`, risk aversion 2, depreciation .05, adjustment cost 4) | Paper Table 3 | Printed benchmark parameters | Code notation or debt level/share mismatch | Static equation/steady-state audit and emitted parameter table | Reviewed paper baseline |
| First-order log-linear solution | Paper pp. 82, 93 | Matches stated theoretical-moment solution | Higher-order or finite-simulation object substituted | Decision-rule order and matrices in manifest | Reviewed paper method |
| Stable linear Gaussian covariance | First-order solution plus Gaussian shocks in paper | Sufficient for second moments | Indeterminacy, unstable eigenvalue, or wrong timing makes population covariance invalid | Residual, determinacy, spectral-radius, Lyapunov/spectral cross-check | Implementation hypothesis with mandatory vetoes |
| Reconstruct `Y`, `C`, `I` with `G_(t-1)` | Primary paper normalization; Pfeifer witness | Exact stated normalization/timing | One-period shift changes spectra and correlations | Timing unit test against explicit algebra and code identity | Reviewed source requirement |
| Treat NX as net-exports/output share | Paper notation and Pfeifer code | Matches Table 5 row | Logged or level NX changes moments | Observable definition assertion | Reviewed source requirement |
| HP lambda 1600, two-sided population transfer | Primary paper for lambda/two-sided data treatment; spectral operator is mathematical inference | Direct population analogue for theoretical moments | One-sided/sample-endpoint filter or wrong gain changes results | Analytical gain tests at zero/interior/Nyquist frequencies | Source-grounded hypothesis requiring review |
| Infinite-population spectral moments | Paper says theoretical moments from solution coefficients | Removes Monte Carlo error and directly targets point object | Author used a different finite-grid or state augmentation convention | Compare independent spectral and large-grid/Lyapunov constructions | Selected bridge hypothesis |
| Frequency grid | Dynare documents 512 as software default, with warning for persistent processes | Numerical quadrature is required | 512 silently induces material discretization error | Predeclare doubling ladder; require rowwise convergence | Convenience choice only; no fixed default |
| Grid convergence tolerance | No paper value | Needed to distinguish numerical stability | Too-loose tolerance manufactures agreement | Require successive doubling changes below `1e-6` absolute for correlations/ratios and `1e-6` percentage points for scaled SDs, plus repeat one further doubling | Proposed engineering criterion, not paper fact |
| Zero-frequency treatment | HP gain and integrated trend imply removable zero limit | Prevents division by zero | NaN, arbitrary epsilon, or omitted low-frequency mass | Closed-form limit test and grid-shift comparison | Source-grounded numerical requirement |
| Cross-spectrum/covariance convention | Standard state-space mathematics | Needed for lag and contemporaneous moments | Sign/transpose error changes correlations | Synthetic VAR with analytical covariance and lag-one truth | Engineering convention requiring tests |
| Percentage scaling | Paper notes SDs in percentage terms; Pfeifer multiplies SDs by 100 | Matches printed rows | Ratios multiplied by 100 or shock units misread | Exact row schema and scale assertions | Reviewed source requirement |
| Paper two-decimal target comparison | Published Table 5 | Natural reporting comparator | Printed proximity becomes a promotion test | Report target and difference, but primary pass remains operator/numerical validity | Explanatory only |
| `full_v3` finite-simulation branch | Accepted milestone-11 evidence | Useful independent observable/timing check | Monte Carlo compatibility called same-object validation | Keep all comparisons in explanatory ledger | Explanatory comparator only |
| Delta-method standard errors | Paper statement | Part of complete printed Table 5 object | Marginal SEs treated as full covariance; diagonal assumption overclaimed | Require parameter covariance, Jacobian convention, and author/runtime evidence | Blocked, no implementation claim |
| Historical author code absent | Bounded public search only | Current operational fact | Search failure overclaimed as nonexistence | Preserve provenance branch and stable access records | Unresolved, not a default |

## Pre-Mortem

The future run could execute cleanly yet mislead if the trend is shifted by one
period, if the HP gain is applied to spectra only once rather than to both
sides of a covariance, if NX is not filtered, if a 512-point grid appears
stable only at two printed decimals, or if fitted rows dominate the narrative.
The cheapest discriminators are transfer-function unit tests, analytical
synthetic systems, rowwise grid-doubling records, and a claim ledger that
separates the two fitted rows from the other eight.

The run could fail for engineering rather than scientific reasons if decision
rule ordering is misread, Dynare timing is transposed, or the zero-frequency
limit is evaluated literally. These failures weaken the implementation, not
the underlying model idea. The bridge is scientifically weakened only after
independent state-space extraction and validated spectral operators still
produce robust point moments materially inconsistent with the published
targets.
