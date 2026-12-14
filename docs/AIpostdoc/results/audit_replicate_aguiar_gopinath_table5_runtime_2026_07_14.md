# Aguiar-Gopinath Table 5 Runtime And Compatibility Result

Date: 2026-07-14

Verdict:
`AGUIAR_GOPINATH_TABLE5_FULL_V3_NUMERICALLY_VALID_SIMULATED_COMPARATOR_COMPLETE_WITH_MIXED_COMPATIBILITY`

Milestone: `arc_milestone_11_aguiar_gopinath_table5_runtime_authorization`

## Outcome

The exact authorized `full_v3` command completed. Both first-seed preflight
processes cleared every veto, the same frozen command expanded to the remaining
18 cases, and all 20 serial CPU-only processes were accepted. There was no
timeout, retry, extra branch, extra seed, source mutation, empirical-data
authoring, or unauthorized side effect.

The run establishes a numerically valid finite-simulation comparator for the
published Mexico Table 5 panel A, specification 1 targets under the installed
Dynare 5.0/Octave 6.4 environment. It does not reproduce the paper's
theoretical-moment calculation or GMM/data exercise and therefore is not exact
same-object replication.

Across the ten reported moments:

- paper-beta branch (`beta=0.98`): 5 compatible, 5 Monte Carlo inconclusive,
  0 discrepant;
- public-code beta branch (`beta=1/1.02`): 6 compatible, 4 Monte Carlo
  inconclusive, 0 discrepant;
- both fitted calibration rows are Monte Carlo inconclusive in both branches;
- among the eight diagnostic rows, paper beta has 5 compatible and 3
  inconclusive, while code beta has 6 compatible and 2 inconclusive;
- the only classification change is `sigma_nx_over_sigma_y`, which is
  inconclusive under paper beta and compatible under code beta.

The paired beta changes are small. The largest absolute mean change is
`-0.0031008` for `sigma_i_over_sigma_y`; all other absolute mean changes are
at most `0.0010565`. Paired intervals exclude zero because the same seeds make
the comparison precise, but the effect does not create a discrepant row or
resolve the fitted-row uncertainty. This supports the narrow conclusion that
the paper/code beta difference is not the main explanation for Table 5
compatibility on this finite-simulation surface.

## Pre-Run Audit

Fresh human authority bound the launch to:

- harness SHA-256
  `a98926fe9c67531b574bb88ec1ae2d30e0a4589c02f4e9dd8192cea020a9315a`;
- focused-test SHA-256
  `1c40e256fce4257b8e7ec4e568e2ba9b3dce766dc5b9d30ba0855b8ed1a5b2c2`;
- static-manifest SHA-256
  `ef6838912d5c3a974c597b75a29f09534e22403c44f3e1e65ccf35b2e7de394a`;
- static-validation SHA-256
  `465e463f1160196bdbc7ce5c199e0a6f7dc08d24200a2436776da38a73a8cde0`.

The unchanged plan, contract, and retrieved-source hashes matched; `full_v3`
was absent; both mission validators passed; and all 38 focused tests passed.

The skeptical plan and default audit found no material flaw. The theoretical
paper moments and finite simulated comparator remained separate numerical
objects; fitted rows remained calibration checks; the beta branch remained a
frozen sensitivity hypothesis; and all source, generated-copy, preprocessor,
process, timeout, identity, residual, determinacy, shape, finite-value,
transformation, and output-path checks remained vetoes before interpretation.

## Evidence Contract Result

| Contract item | Result |
| --- | --- |
| Question | Answered for the finite simulated comparator: it is numerically valid and broadly close to the printed targets, with mixed compatible/inconclusive classification and no discrepant rows. |
| Comparator | Published Table 5 theoretical targets versus paired paper-beta/code-beta 100,000-period HP-filtered simulations. These are not identical numerical objects. |
| Primary runtime criterion | Passed: 20/20 exact cases accepted and complete summaries emitted. |
| Veto diagnostics | All passed: source/allowlist/preprocessor/process/timeout/identity/residual/determinacy/finite/shape/transformation/output checks. |
| Explanatory only | Compatibility labels, fitted-row agreement, branch differences, runtime speed, and prior compatibility failures. |
| Not concluded | Exact replication, paper correctness, GMM estimation, empirical-data replication, Solow-residual decomposition, author-runtime identity, parameter uncertainty, universal capability, or product readiness. |

## Process And Numerical Audit

| Field | Result |
| --- | --- |
| Process graph | 2 preflight plus conditional 18 remaining |
| Processes attempted/accepted | 20/20 |
| Paired seeds | `2026071401` through `2026071410` |
| Cadence | one process at a time |
| Timeout | 180 seconds per process; none timed out |
| Wall time | 45.154 seconds |
| Runtime validations | 20/20 accepted |
| Maximum absolute static residual | `2.498001805406602e-16` |
| Determinacy | passed in all 20 payloads |
| Finite steady state | passed in all 20 payloads |
| Filtered payload shape | `100000 x 4` in all 20 payloads |
| Partial manifest | absent, as expected for a complete run |

## Moment Results

| Branch | Moment | Mean | 95% CI | Classification | Role |
| --- | --- | ---: | --- | --- | --- |
| paper beta | `sigma_y` | 2.40574 | [2.39583, 2.41565] | inconclusive | fitted |
| paper beta | `sigma_delta_y` | 1.72928 | [1.72617, 1.73239] | compatible | diagnostic |
| paper beta | `sigma_c_over_sigma_y` | 1.26586 | [1.26400, 1.26771] | inconclusive | fitted |
| paper beta | `sigma_i_over_sigma_y` | 2.59528 | [2.59199, 2.59857] | inconclusive | diagnostic |
| paper beta | `sigma_nx_over_sigma_y` | 0.70622 | [0.70450, 0.70794] | inconclusive | diagnostic |
| paper beta | `rho_y` | 0.77886 | [0.77748, 0.78023] | compatible | diagnostic |
| paper beta | `rho_delta_y` | 0.12763 | [0.12532, 0.12994] | compatible | diagnostic |
| paper beta | `rho_y_nx` | -0.65940 | [-0.66157, -0.65722] | compatible | diagnostic |
| paper beta | `rho_y_c` | 0.94485 | [0.94451, 0.94519] | inconclusive | diagnostic |
| paper beta | `rho_y_i` | 0.92322 | [0.92283, 0.92362] | compatible | diagnostic |
| code beta | `sigma_y` | 2.40514 | [2.39524, 2.41505] | inconclusive | fitted |
| code beta | `sigma_delta_y` | 1.72912 | [1.72600, 1.73223] | compatible | diagnostic |
| code beta | `sigma_c_over_sigma_y` | 1.26641 | [1.26455, 1.26826] | inconclusive | fitted |
| code beta | `sigma_i_over_sigma_y` | 2.59218 | [2.58889, 2.59546] | inconclusive | diagnostic |
| code beta | `sigma_nx_over_sigma_y` | 0.70727 | [0.70555, 0.70900] | compatible | diagnostic |
| code beta | `rho_y` | 0.77876 | [0.77739, 0.78014] | compatible | diagnostic |
| code beta | `rho_delta_y` | 0.12735 | [0.12504, 0.12965] | compatible | diagnostic |
| code beta | `rho_y_nx` | -0.66018 | [-0.66235, -0.65801] | compatible | diagnostic |
| code beta | `rho_y_c` | 0.94482 | [0.94448, 0.94516] | inconclusive | diagnostic |
| code beta | `rho_y_i` | 0.92338 | [0.92299, 0.92377] | compatible | diagnostic |

Compatibility means the Monte Carlo mean interval lies inside the paper's
two-decimal rounding interval. Inconclusive means the intervals overlap but
the simulation interval is not contained. Neither label proves or disproves
the theoretical paper result.

## Engineering History

The complete run followed two preserved single-process failures:

- `full_v1`: Dynare preprocessing, zero static residuals, and steady state
  passed, then Octave row orientation caused `g(2,_)` to be out of bounds;
- `full_v2`: the first normalization used `g = g(:);`, which Dynare's
  preprocessor rejected before simulation;
- static repair v2: workspace-only `transpose` aliases and an installed Dynare
  preprocessor gate passed for all 20 generated copies;
- `full_v3`: the preprocessor-valid repair completed 20/20 cases.

The retrieved source remained unchanged throughout. The two failed runs are
engineering compatibility evidence, not negative model or scientific results.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit recorded at runtime | `bbe0cbae93a12faa4a316523fdddf3b6a7d19bfd` |
| Command | `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 .../aguiar_gopinath_table5_runtime.py --mode full --execute-models --output-dir .../full_v3` |
| Environment | Python 3.11.15; GNU Octave 6.4.0; Debian Dynare 5.0; x86_64 WSL2 |
| CPU/GPU | CPU-only; GPU intentionally hidden with `CUDA_VISIBLE_DEVICES=-1` |
| Data version | published Table 5 panel A specification 1 printed values; no empirical dataset executed |
| Output | `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/full_v3` |
| Plan | `docs/plans/audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md` |
| Result | this file |

## Evidence Bindings

| Artifact | SHA-256 |
| --- | --- |
| retrieved source `.mod` | `4e16b74227230481b6fe92715d8555c919962cf97bdb9ede4aa55dea4aec7d07` |
| plan | `2c08c41751b0abed8462c588630d7090f021a0c5cc7258d41b5428f97fa7fa92` |
| runtime contract | `f8c471a8c15ac10e7f3779bb8c3311f054492068bfbd9f48bd32a7c94481b4cf` |
| harness | `a98926fe9c67531b574bb88ec1ae2d30e0a4589c02f4e9dd8192cea020a9315a` |
| focused test | `1c40e256fce4257b8e7ec4e568e2ba9b3dce766dc5b9d30ba0855b8ed1a5b2c2` |
| run manifest | `4471a314b5c05acba87b7f83f7397383b2f40eb20f7d1bcc1f305c049411843b` |
| runtime result | `af26aa0597f81190e9161465c977fefa9d15a7ad43cfac932b55e04978090bbf` |
| preflight certificate | `3eb30c9114de5894406da1f78e5735a7abb045db996c4780cf855bd4235f944f` |
| classification CSV | `a6a1be0857e8268fb94ae73b5e2cc517fd3dd79f6b182a906ee3def4a0e23f1a` |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept `full_v3` as a numerically valid finite-simulation comparator and consume runtime authority | passed: 20/20 exact cases and complete uncertainty summaries | all runtime vetoes passed | paper theoretical-moment implementation and empirical/GMM object remain unreproduced; several rows remain Monte Carlo inconclusive | plan a reader-facing report and reproducible third-case package grounded in this result, with material scientific review before any broader claim | exact replication, paper correctness, empirical replication, author-runtime identity, product capability, or publication readiness |

## Three Evidence Ledgers

- Engineering correctness: the repaired generated harness preprocesses and
  runs; process accounting, preflight, conditional expansion, and first-veto
  controls behaved as designed.
- Numerical validity: all frozen runtime vetoes passed for all 20 payloads.
  This certifies the finite comparator on the installed environment only.
- Scientific interpretation: the comparator is broadly consistent with the
  printed Table 5 targets and has no discrepant row, but 9 of 20 branch-row
  classifications remain inconclusive. The beta-code discrepancy has small
  effects and is not the main explanation for remaining uncertainty.

## Post-Run Red Team

The strongest alternative explanation is object mismatch: the paper reports
theoretical moments while this exercise simulates 100,000 observations and
applies a sample HP filter. Broad proximity could therefore reflect a
well-calibrated nearby comparator rather than recovery of the paper's exact
calculation. The fitted rows are not independent evidence, and the public
third-party model is a strong witness rather than author-code identity. A
reader should overturn the narrow conclusion if an authoritative analytical
moment implementation or historical author code produces materially different
targets under matched parameters and transformations.

## Next Frontier

No additional model execution is authorized or scientifically indicated by
this result alone. The next local frontier is to plan a reader-facing
Aguiar-Gopinath report and reproducible code/run package that keeps the
theoretical-versus-simulated distinction visible, preserves `full_v1` through
`full_v3`, and obtains independent material scientific review before any
broader capability or replication claim.
