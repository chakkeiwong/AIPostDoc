# Aguiar-Gopinath Decision-Rule Point-Moment Comparison Result

Date: 2026-07-15

Milestone:
`arc_milestone_14_aguiar_gopinath_decision_rule_extraction_and_point_moment_comparison`

Verdict: `POINT_MOMENT_COMPARISON_COMPLETE_WITH_LIMITS`

## Scientific Result

The paper-beta, nominal-`mu_g` decision rule preserved in accepted `full_v3`
was mapped without re-solving or executing the model into the validated
frequency-domain point-moment operator. Every source, ordering, timing,
recurrence, cross-seed, stability, covariance, observable, and grid veto
passed.

Eight of the ten computed population point moments agree with the published
Table 5 panel A specification-1 cells at two decimal places. Two do not:

- `sigma(c)/sigma(y)` is `1.265234787279201`, which rounds to `1.27`, versus
  the published `1.26`;
- `sigma(I)/sigma(y)` is `2.590435056425837`, which rounds to `2.59`, versus
  the published `2.60`.

This is a strong source-grounded reconstruction of the ten theoretical point
moments under the preserved third-party decision rule. It is not exact
replication of the complete printed Table 5 object because the historical
author runtime and delta-method standard-error object remain unavailable, and
the specification-1 provenance of `mu_g=log(1.0066)` remains unresolved.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit at run | `e265fa43126d27cc1da1ac6075f36a6cb1a29d97` |
| Command | `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/theoretical_moments/aguiar_gopinath_table5_decision_rule.py --output-dir docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/decision_rule_v1` |
| Environment | Python 3.11.15; NumPy 2.1.3; SciPy 1.17.1 |
| CPU/GPU | CPU only; `CUDA_VISIBLE_DEVICES=-1`, GPU intentionally hidden |
| Data version | Published Table 5 point values; no empirical dataset |
| Random seeds | N/A for deterministic extraction and quadrature; ten preserved seed-specific result files used only for decision-rule identity |
| Successful evidence wall time | 0.696 seconds |
| Plan | `docs/plans/audit_replicate_aguiar_gopinath_decision_rule_extraction_and_point_moment_execution_2026_07_15.md` |
| Review | `docs/reviews/audit_replicate_aguiar_gopinath_decision_rule_execution_plan_review_2026_07_15.md` |
| Output | `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/decision_rule_v1` |
| Model execution | None |
| Model authoring | None |
| Simulation | None |
| Network/GPU/install | None |

The durable machine-readable run manifest is `run_manifest.json` in the output
directory. It binds input and output hashes, environment, command, plan,
review, extraction map, operator map, and the repair record.

## Extraction Evidence

The bound decision-rule source is the accepted paper-beta first-seed
`Aguiar_Gopinath_2007_results.mat`, SHA-256
`84d8591ceaf79dcf8e7ab9fe93b7031b00f2f92eddb80f8ffec260720f90b77a`.
It was produced by Dynare 5.0 and contains:

- `ghx` with shape `21 x 5`;
- `ghu` with shape `21 x 2`;
- exact row and state ordering metadata;
- declaration-order steady state and parameter vector;
- shock order `[eps_z,eps_g]` and covariance
  `diag(0.0048^2,0.0281^2)`; and
- stored endogenous and exogenous paths.

The extracted state order is `[b,z,k,y,g]`. The observable rows are
`[log_y,log_c,log_i,nx,g]`. The augmented state
`w_t=[x_(t-1),eps_t]` preserves the contemporaneous `ghu` feed-through.

The recurrence replay checked all 99,999 transitions observable between
adjacent columns of the stored 100,000-period endogenous path. Maximum
absolute error was `8.881784197001252e-16`, below the `1e-12` veto. The first
stored column cannot be checked independently because the pre-simulation
initial state was not retained. A deliberate one-period shock shift fails by
more than `1e-3` in the focused test.

All ten paper-beta MAT results contained exactly identical `ghx`, `ghu`,
ordering, state metadata, steady state, shock covariance, and parameters; the
maximum cross-seed decision-rule difference was exactly zero.

## Numerical Evidence

The augmented transition has spectral radius
`0.982826319371965`. Its frequency-domain state covariance agrees with an
independent discrete-Lyapunov solution to maximum absolute error
`2.1649348980190553e-15`; lag-one agreement error is
`2.0539125955565396e-15`.

The unchanged grid policy was `512` start, `1e-6` absolute row tolerance, and
one passing delta plus one confirmation. The ladder was:

| Grid | Pass | Consecutive passes | Maximum row delta | Maximum imaginary residual |
| ---: | --- | ---: | ---: | ---: |
| 512 | No prior comparison | 0 | N/A | `1.407001134728198e-19` |
| 1024 | No | 0 | `2.0112614975975607e-06` | `3.705851862298819e-20` |
| 2048 | Yes | 1 | `2.828635659035683e-10` | `6.605440441784546e-20` |
| 4096 | Yes | 2 | `5.773159728050814e-15` | `6.737536015730436e-20` |

## Ten-Row Comparison

Printed-cell agreement is descriptive only. It was not a validity or repair
criterion.

| Row | Role | Point moment | Paper | Difference | Two-decimal agreement |
| --- | --- | ---: | ---: | ---: | --- |
| `sigma_y` | fitted calibration check | 2.398868475167450 | 2.40 | -0.001131524832550 | Yes |
| `sigma_delta_y` | diagnostic | 1.727697170964463 | 1.73 | -0.002302829035537 | Yes |
| `sigma_c_over_sigma_y` | fitted calibration check | 1.265234787279201 | 1.26 | 0.005234787279201 | No |
| `sigma_i_over_sigma_y` | diagnostic | 2.590435056425837 | 2.60 | -0.009564943574163 | No |
| `sigma_nx_over_sigma_y` | diagnostic | 0.707429078414140 | 0.71 | -0.002570921585860 | Yes |
| `rho_y` | diagnostic | 0.779582017413031 | 0.78 | -0.000417982586969 | Yes |
| `rho_delta_y` | diagnostic | 0.127690002419289 | 0.13 | -0.002309997580712 | Yes |
| `rho_y_nx` | diagnostic | -0.660596765776879 | -0.66 | -0.000596765776879 | Yes |
| `rho_y_c` | diagnostic | 0.944673586640317 | 0.94 | 0.004673586640317 | Yes |
| `rho_y_i` | diagnostic | 0.923639987147064 | 0.92 | 0.003639987147064 | Yes |

No preregistered scientific materiality threshold exists for these
differences. Therefore the two nonmatching printed cells are reported as
scientific outcomes, not classified post hoc as material/immaterial or as
implementation failures.

## Verification

- plan self-audit: passed after correcting recurrence count, result-label, and
  preserved Dynare-version provenance;
- bounded Claude review gate: `bounded_fallback_agree`, `VERDICT: AGREE`;
  the primary Opus response timed out, so this is a weaker summary-only review;
- primary Claude Opus material result review: `REVIEW_STATUS=agreed`,
  `VERDICT: AGREE`; it accepted the algebra, validity evidence, result
  reporting, repair, verdict, and nonclaims within the bounded scope;
- focused spectral plus extraction tests before first run: `32/32`;
- focused suites after repair: `33/33` in 1.77 seconds;
- full Audit-Replicate regression: `503/503` in 88.67 seconds;
- machine-readable artifact audit: all extraction, no-model, recurrence,
  cross-seed, grid, row, comparison, and repair checks passed; and
- `git diff --check`: passed on the implementation surface before result write.

## Execution Repair

The first evidence invocation passed all scientific vetoes and wrote five
planned pre-manifest artifacts, then failed before `run_manifest.json` because
the CLI supplied a relative output path while final command formatting called
`relative_to()` against an absolute repository root. This was a path-resolution
implementation defect, not a source, mathematical, numerical, or scientific
failure.

The repair resolves relative output paths against the repository root and
permits resume only from the exact recognized five-file pre-manifest state
with accepted validation, accepted grid ledger, passed validity vetoes, and no
foreign or final manifest file. The final manifest records the five pre-repair
hashes. The source, decision rule, augmented-state algebra, parameters,
ordering, timing, operator, grid policy, targets, and nonclaims did not change.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Close Milestone 14 with limits | All source/extraction/numerical vetoes pass and ten rows are reported without target tuning | All passed | Historical author implementation and specification-1 `mu_g` provenance remain unavailable | Independent bounded result review, then mission-control closeout | Complete printed Table 5 replication, paper correctness, delta-method SEs, GMM/data replication, product readiness |

## Three Evidence Ledgers

### Engineering correctness

Accepted. Bound hashes, exact metadata, negative ordering/timing controls,
99,999-transition recurrence replay, ten-seed identity, focused tests, and full
lane regressions passed. The one path-formatting defect was repaired without
changing the scientific contract.

### Numerical validity

Accepted. The transition is stable, spectral and Lyapunov covariance routes
agree near machine precision, imaginary residuals are negligible, and two
consecutive grid deltas pass below `1e-6` by grid 4096.

### Scientific interpretation

Complete with limits. The reconstruction produces all ten source-defined point
moments and matches eight printed cells. The two remaining cell differences do
not invalidate the extraction, but they prevent a stronger same-printed-cell
statement. No result here identifies the historical author's numerical
conventions or recovers the blocked standard errors.

## Negative-Result Classification

The two nonmatching printed cells are not implementation failures because all
predeclared implementation and numerical vetoes pass. They are also not
evidence that the paper is wrong. They are residual scientific discrepancies
within a third-party, source-grounded reconstruction. Viable explanations
include unrecovered historical solver/filter conventions, more precise or
different underlying parameter values, and the unresolved `mu_g` lineage.
Resolving them would require new source evidence or a separately scoped model
branch, not target-directed tuning.

## Post-Run Red Team

The strongest alternative explanation is that the augmented-state recurrence
is correct for the preserved Pfeifer/Dynare implementation but the historical
paper's theoretical-moment program used a different decision rule, parameter
precision, or HP integration convention. The recurrence and Lyapunov checks
cannot rule that out because they validate this preserved implementation, not
an unrecovered author runtime.

Evidence that would overturn the conclusion includes a recovered author
program or exact parameter file yielding different matrices, a mathematical
demonstration that the infinite-sample HP transfer or `G_(t-1)` phase is wrong,
or a source showing a different specification-1 `mu_g`. The weakest part of
the scientific evidence is provenance equivalence to the historical author
calculation, not local extraction or numerical stability.

## Nonclaims And Close Boundary

This result does not claim:

- exact replication of the complete printed Table 5 object;
- recovery of delta-method standard errors;
- resolution of `mu_g` provenance;
- historical author-runtime identity;
- GMM or empirical-data replication;
- paper correctness or error;
- publication readiness, universal capability, or product readiness.

The independent primary result review agreed. After control-plane validation,
Milestone 14 closes as complete with limits. No Milestone 15 or automatic
further execution is inferred.
