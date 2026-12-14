# Aguiar-Gopinath Table 5 Remaining-Gap Evidence Ledger

Date: 2026-07-16

This ledger separates target capture, same-object regeneration, source
provenance, runtime reconstruction, empirical replication, and discrepancy
explanation. A printed quantity can be captured without being regenerated.

| Gap | Terminal status | Primary evidence | Best reconstruction | Overturning evidence |
| --- | --- | --- | --- | --- |
| Complete printed Table 5 object | `closed_printed_target_capture_not_full_replication` | The published JPE source prints two panels, ten rows per panel, four columns, and a parenthetical uncertainty for every cell at layout-extract lines 1132-1185. `table5_complete_printed_target.json` validates 80 point cells plus 80 standard-error cells. | The target object is now complete and machine-readable. Only Mexico specification 1 point moments have been reconstructed numerically. | A source erratum or a higher-authority final table with different cells would replace the captured target. |
| Delta-method standard errors | `true_blocked_with_best_reconstruction` | The JPE note says theoretical standard errors use the delta method and parameter standard errors in Table 4. The recovered author page/program set contains no covariance matrix, Jacobian, or delta-method driver. Marginal parameter standard errors alone do not determine `J Sigma J'`. | All 80 printed standard errors and their semantics are captured. Exact regeneration is impossible without covariance and derivative conventions; a diagonal-covariance approximation is not a same-object result. | Recover the full parameter covariance matrices and exact moment Jacobian/differentiation convention, or the original delta-method program/output. |
| Specification-1 `mu_g` provenance | `closed_author_source_default_logic` | Archived author `environment.m:24` sets `Gbar0=1.006`; `key_moments.m:49-57` uses it for inputs of length at most four, which includes the two-variance specification-1 call. The historical `agtrend.mod` independently uses `mu_g=1.006` for Mexico GHH. | The authoritative author Matlab path therefore uses gross quarterly growth 1.006 for specification 1. Pfeifer's later Dynare file uses 1.0066 and remains a third-party reconstruction. | A complete author specification-1 driver showing a different call shape or overriding `Gbar` would overturn this default-path conclusion. |
| Historical author runtime identity | `true_blocked_with_best_reconstruction` | The archived author page and four source files are recovered and hash-bound. `solve_uhlig.m:6` requires `c:\\toolkit4_1`; the exact toolkit bytes/version and complete driver environment are absent. No retrieved program was executed. | Source lineage, parameter defaults, equations-to-toolkit mapping, and the theoretical-moment operator are recovered. This is the strongest historical runtime contract short of executable identity. | Recover the exact toolkit archive/version, Matlab version and platform contract, complete driver files, and a reproducible run whose source/output hashes bind. |
| Empirical data and GMM replication | `true_blocked_with_best_reconstruction` | The author-hosted `data_cycle_is_trend.xls` and supplementary Mexico Solow workbook are recovered. The public page exposes no GMM driver, transformation code, Newey-West implementation, weighting matrices, or estimation output. Two read-only LibreOffice conversions exited without output; no install was attempted. | Data provenance improved from absent to author-hosted binary witnesses. The 2004 working paper documents two-step GMM conceptually, but end-to-end transformations, weighting, estimation, and diagnostics are not reproducible. | Recover readable source data plus transformation scripts, sample/vintage rules, moment construction, first- and second-stage weighting code, optimizer contract, estimates, covariance, and diagnostics. |
| Explanation of two nonmatching cells | `true_blocked_with_discriminating_negative_result` | On the accepted compact decision rule, the source-exact archived `N=500`, `M_n=100` rounded HP operator still matches 8/10 cells and leaves `sigma(c)/sigma(y)` and `sigma(I)/sigma(y)` unmatched. The filter shifts are only `-1.1e-5` and `-3.4e-4`, too small to cross the printed targets. | Historical filter approximation alone is ruled out. Remaining ranked explanations are: author `Gbar=1.006` versus third-party 1.0066, historical Uhlig-versus-Dynare decision-rule differences, or an unpreserved table calculation/rounding path. | A no-target-tuning run using the recovered author runtime and source default that reproduces the cells would identify the cause; controlled one-factor comparisons could then attribute it. |

## Scientific Verdict

The published target is now complete, and specification-1 mean-growth
provenance is resolved for the author Matlab path. The strongest reproducible
point reconstruction remains the accepted ten-cell Dynare decision-rule
analysis: eight printed agreements and two one-hundredth discrepancies. The
archived HP convention does not resolve either discrepancy, which narrows the
remaining explanation to model/default/runtime differences rather than filter
approximation alone.

The four true blockers are not administrative stops. They identify exact
missing evidence and preserve a useful best reconstruction. They do not imply
that the paper is wrong, that private artifacts do not exist, or that exact
replication is impossible in principle.
