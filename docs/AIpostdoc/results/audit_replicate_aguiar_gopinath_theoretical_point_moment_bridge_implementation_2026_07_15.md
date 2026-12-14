# Aguiar-Gopinath Theoretical Point-Moment Bridge Implementation Result

Date: 2026-07-15

Milestone:
`arc_milestone_13_aguiar_gopinath_theoretical_point_moment_bridge_implementation`

Verdict: `IMPLEMENTATION_VALIDATED_MODEL_EXTRACTION_PLAN_REQUIRED`

## Outcome

The deterministic spectral point-moment operator is implemented and validated
against analytical and independent synthetic references. It accepts a supplied
stable real state space, validates its shock covariance and exact observable
loading inventory, constructs state spectra, applies the two-sided HP transfer
and lagged integrated-trend transfer, computes unfiltered output-growth
moments, returns the exact ordered ten-row Table 5 schema, and requires two
consecutive grid-doubling passes before accepting convergence.

The primary engineering criterion passed:

- focused synthetic tests: `19/19`;
- focused control-plane tests: `76/76`;
- full Audit-Replicate regression tests: `497/497` in 90.35 seconds;
- static synthetic validation: accepted in 0.46 seconds;
- final convergence grid: 2048 after passing at 1024 and confirming at 2048;
- largest recorded row delta: `1.5631940186722204e-13`, below `1e-6`;
- independent Lyapunov maximum absolute error:
  `4.6629367034256575e-15`;
- independent lag-one maximum absolute error:
  `1.9984014443252818e-15`; and
- maximum grid-ledger imaginary residual below `1.6e-16`.

No `.mod` file was created or modified. No Dynare, Octave, MATLAB, model,
published-target comparison, empirical-data, network, or GPU execution
occurred. GPU devices were intentionally hidden with
`CUDA_VISIBLE_DEVICES=-1` for focused and static runs.

## Decision Table

| Decision | Primary criterion status | Veto diagnostic status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept local spectral implementation | Pass: analytical, Lyapunov, phase, growth, grid, schema, and fail-closed checks all pass | Pass: stable/finite shapes, covariance validity, zero frequency, HP per leg, lag phase, imaginary residual, denominator, row order, and forbidden runtime surfaces | The operator has not consumed a source-faithful Aguiar-Gopinath decision rule; `mu_g` and historical runtime conventions remain unresolved | Write a new skeptical scientific plan for the smallest source-faithful decision-rule extraction and ten-row target comparison | Model correctness, Table 5 numerical agreement, exact replication, historical identity, delta-method SEs, GMM/data replication, publication or product readiness |

## Independent Comparators

The implementation was not tested against the published Table 5 point values
or the prior `full_v3` simulation. Those are scientific targets/proxies, not
engineering truth for the operator.

Engineering comparators were:

- scalar AR(1) closed-form variance and lag-one covariance;
- SciPy's independent `solve_discrete_lyapunov` result for a multivariate VAR;
- closed-form two-sided HP gains at zero, an interior frequency, and Nyquist;
- direct time-domain covariance algebra for
  `Delta log(Y_t) = Delta log(yhat_t) + g_(t-1)`; and
- a correlated two-state phase-sensitive system that distinguishes the
  source-required `G_(t-1)` transfer from a `G_t` transfer.

## Numerical Evidence

The deterministic grid ladder recorded:

| Grid | Pass below `1e-6` | Consecutive passes | Maximum row delta | Maximum imaginary residual |
| --- | --- | --- | --- | --- |
| 512 | N/A, baseline rung | 0 | N/A | `1.5480035330840691e-16` |
| 1024 | Yes | 1 | `5.684341886080802e-14` | `6.76328279811773e-17` |
| 2048 | Yes | 2, confirmation complete | `1.5631940186722204e-13` | `1.4374784389615917e-16` |

The synthetic values themselves carry no paper interpretation. Their role is
to exercise all ten transformations and expose numerical instability.

## Focused Repair Record

The first static-evidence invocation stopped before writing evidence because
the implementation resolved the repository root one parent too high. This was
an implementation-path defect, not a mathematical or numerical failure. It
left the planned `static_v1` directory empty.

The focused repair:

- corrected repository-root resolution;
- allowed resume only when the preexisting output directory is empty;
- continued to reject every nonempty preexisting output directory; and
- added a regression test for root identity and the empty-output resume
  contract.

The scientific question, operators, comparators, tolerances, grid ladder, and
forbidden scope did not change. The focused suite then passed `19/19`, and the
same static output path completed successfully.

## Artifact Bindings

| Artifact | SHA-256 |
| --- | --- |
| Execution plan | `8884b577df40704a50c30e453746a2d20ae13c0554aa109ddcb3dba97c0c0a44` |
| Plan review | `86a3f7a9ba9b0121d56f61deaae2de6f4f2fccb67cfc9c93397f975f23b7b35f` |
| Implementation | `f7953bbbec5696f766a133bde2e40d28435a39eaf2dc73bb475bd5ccfc51e553` |
| Focused tests | `7b9f84defa6da112a11b5a0260f5aa73e49f95803caae9c38a1c629d02a3f714` |
| Static manifest | `6da133b112e45fab702ce0d879c44dc995bbb91b6248187fe4501958ff5a8056` |
| Static validation | `2f087f3cad247ca93d5d462f6536ac232f6ab9543dc98885fdd8015a0d451bde` |
| Grid convergence ledger | `0df75c8939f347bdeda001708ace26ecbedd59b3c5e2102afd376698bdca6e05` |

## Plan Review

Claude Opus at max effort returned `VERDICT: AGREE` on the bounded execution
plan. It accepted the independent comparator ladder, phase-sensitive timing
test, two-step convergence confirmation, default discipline, feasible short
CPU scope, and standing Tier A/Tier B execution boundary. It cautioned that
the wildcard regression was the least tightly scoped command; the command was
kept within `tests/test_audit_replicate*.py` and performed no scientific model
execution. The review is advisory evidence, not scientific proof.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `e265fa43126d27cc1da1ac6075f36a6cb1a29d97` |
| Focused command | `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/theoretical_moments/test_aguiar_gopinath_table5_spectral.py` |
| Static command | `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/theoretical_moments/aguiar_gopinath_table5_spectral.py --write-static-evidence --output-dir docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/static_v1` |
| Regression command | `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q tests/test_audit_replicate*.py` |
| Environment | Python 3.11.15; NumPy 2.1.3; SciPy 1.17.1; no install |
| CPU/GPU status | CPU-only; GPU intentionally hidden for focused/static runs |
| Data version | N/A; deterministic synthetic matrices embedded in the implementation |
| Random seeds | N/A; deterministic spectral integration, no simulation |
| Static wall time | 0.46 seconds after focused repair |
| Focused wall time | 1.18 seconds after focused repair |
| Full regression wall time | 90.35 seconds |
| Output directory | `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/static_v1` |
| Plan | `docs/plans/audit_replicate_aguiar_gopinath_point_moment_local_implementation_execution_2026_07_15.md` |
| Result | `docs/AIpostdoc/results/audit_replicate_aguiar_gopinath_theoretical_point_moment_bridge_implementation_2026_07_15.md` |

## Ledger Separation

- Engineering correctness: accepted. The pure matrix operator, exact row
  schema, input validation, grid confirmation, static-evidence writer, and
  forbidden-surface checks pass.
- Numerical validity: accepted for the synthetic operator fixtures. Spectral
  covariances agree with analytical and Lyapunov references to floating-point
  precision, and the grid ladder is stable.
- Scientific interpretation: not yet evaluated. No Aguiar-Gopinath decision
  rule or target value entered this phase, so the result says nothing about
  numerical agreement or exact replication.

## Negative-Result Classification

The initial failure was an implementation-path failure. It was neither a
tuning failure, numerical diagnostic failure, nor evidence against the
spectral bridge. The repair and complete rerun resolved it without changing
the scientific contract.

## Post-Run Red Team

Strongest alternative explanation: the synthetic systems may not expose a
decision-rule ordering or timing convention specific to Dynare's actual
Aguiar-Gopinath solution. The phase-sensitive fixture validates the operator's
declared convention, not a future extractor.

What would overturn this result: an independently reproducible analytical
counterexample, a defect in the HP/integrated-trend derivation, or a failure of
the same operator under a correctly mapped source-faithful decision rule after
engineering extraction vetoes pass.

Weakest evidence: the target model has not been connected. This is intentional
phase separation, but it means `IMPLEMENTATION_VALIDATED` cannot be promoted
to `TABLE5_RECONSTRUCTED`.

## Handoff

Milestone 13 may close `complete_with_limits`. The next frontier is planning,
not automatic model execution: specify the smallest source-faithful method to
obtain the paper-primary first-order decision rule, bind state/observable
ordering and `mu_g` treatment, apply this validated operator, and compare all
ten point moments under the frozen scientific evidence contract.

That next plan must explicitly reassess whether it creates or first-executes a
generated model path under Tier C. This result does not authorize `.mod`
authoring, Dynare/Octave/model execution, target comparison, publication,
commit/push, or claim/default/product promotion.
