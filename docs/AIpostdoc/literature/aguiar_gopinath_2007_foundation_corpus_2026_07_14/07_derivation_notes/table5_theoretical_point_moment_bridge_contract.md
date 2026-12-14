# Table 5 Theoretical Point-Moment Bridge Contract

Date: 2026-07-15

Status: `FROZEN_FUTURE_CONTRACT_IMPLEMENTATION_AND_RUNTIME_NOT_AUTHORIZED`

## Scientific Question

Can a first-order, source-faithful population-moment implementation reproduce
the ten point moments printed in Aguiar and Gopinath (2007), Table 5 panel A,
specification 1, without finite-simulation Monte Carlo error?

This contract does not ask whether the parenthetical delta-method standard
errors can be reproduced. They remain blocked pending the missing parameter
covariance and historical convention evidence.

## Exact Comparator And Baseline Ladder

| Role | Object |
| --- | --- |
| Exact point comparator | Ten published Mexico specification-1 model point values in Table 5 |
| Primary implementation branch | Paper parameters with `beta=0.98`, first-order solution, nominal `mu_g=log(1.0066)` explicitly labeled as a transfer hypothesis |
| Mean-growth sensitivity | `mu_g=log(1.0051)` and `log(1.0081)`, derived only from the column-4 0.66 estimate plus/minus its printed 0.15 percentage-point SE; explanatory, not alternative paper specifications |
| Code-convention comparator | Pfeifer `beta=1/1.02` only if separately budgeted; explanatory, never primary |
| Finite-simulation comparator | Preserved milestone-11 `full_v3`; observable/timing cross-check only |

No fitted-row match, compatible-row count, two-decimal proximity, or
finite-simulation interval is a promotion criterion.

## Primary Criterion

The bridge passes as a numerically valid point-moment reconstruction only if:

1. all source identity, parameter, equation, timing, steady-state,
   determinacy, and first-order state-space checks pass;
2. all ten point moments are emitted from the row-complete operators in
   `table5_theoretical_moment_operator_map.md`;
3. an independent synthetic state-space implementation agrees with the
   production operator on covariance, lag-one covariance, HP transfer, and
   integrated-trend timing;
4. the frequency-grid doubling ladder meets the predeclared rowwise tolerance
   and repeats one further doubling without regression; and
5. the result preserves paper targets, raw full-precision values, rounded
   values, differences, all veto diagnostics, and exact parameter provenance.

Numerical agreement with printed targets is a scientific outcome to report,
not a validity veto. Failure to match after the engineering vetoes clear is a
potential substantive discrepancy, not permission to tune hidden choices.

## Numerical Ladder And Vetoes

Start with no model process: unit-test the HP gain, zero-frequency limit,
synthetic VAR covariance, row scaling, and lag convention. Only after those
checks pass may a separately authorized model extraction run occur.

For spectral integration, use a deterministic doubling ladder beginning no
lower than 512 frequency points. Continue until every successive row changes
by less than `1e-6` absolute for ratios/correlations and `1e-6` percentage
points for scaled standard deviations, then run one further doubling as
confirmation. A hard future resource ceiling must be specified in the
authorization packet; reaching it without convergence closes as
`numerical_grid_convergence_blocked`.

Stop on the first:

- source, plan, implementation, or parameter hash mismatch;
- wrong model, country, specification, beta, shock unit, or trend timing;
- residual, steady-state, determinacy, stability, finite-value, symmetry,
  positive-variance, or dimension failure;
- zero-frequency singularity or material imaginary residual;
- synthetic-operator mismatch;
- grid non-convergence at the authorized ceiling;
- missing one of the ten rows or scaling/definition mismatch; or
- attempt to infer delta-method standard errors from marginal SEs alone.

## Required Artifacts

A future authorized implementation/run must preserve:

- implementation and focused-test hashes;
- exact generated-model or state-space extraction diff, if any;
- run manifest with git commit, command, CPU/GPU state, environment,
  parameters, shock covariance, process count, wall time, and artifact paths;
- decision-rule matrices and variable/timing map;
- unit-test and synthetic-reference results;
- frequency-grid convergence ledger with raw row values at every grid;
- primary ten-row point-moment table and mean-growth sensitivity table;
- finite-simulation explanatory comparison without promotion language;
- engineering, numerical, and scientific ledgers;
- decision table and post-run red-team note; and
- one consolidated result record.

There is no seed policy for the primary point-moment path because it is
deterministic. Any stochastic simulation is a separate comparator and must
not be inserted into this evidence graph.

## Decision Table Schema

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Point bridge accepted/rejected/blocked | Row-complete operator and numerical validity | List every veto status | `mu_g`, source identity, or numerical discrepancy | Report, repair under unchanged contract, or stop | Exact full Table 5, paper correctness, GMM replication, product readiness |

## Interpretation And Non-Claims

A passing run may support `numerically_valid_theoretical_point_moment_reconstruction`.
It cannot by itself support:

- exact replication of the complete printed Table 5 object;
- recovery of the paper's historical runtime or author code;
- delta-method standard-error replication;
- resolution of the specification-1 mean-growth provenance ambiguity;
- empirical-data or GMM replication;
- proof that the paper or third-party code is correct; or
- publication, default, universal-capability, or product-readiness claims.

## Exact Authorization Surface

This document authorizes nothing. Before implementation, model-file creation,
or execution, the PI must approve a future packet that names:

- the accepted plan and contract SHA-256 values;
- exact implementation/test paths and allowed source/model-copy mutations;
- exact CPU-only command graph, process count, timeouts, and resource ceiling;
- exact output directory, which must be absent before launch;
- whether only static/synthetic work or model extraction is authorized; and
- explicit prohibitions on extra branches/retries, installs, network, GPU,
  empirical authoring, source-original mutation, publication, commit/push,
  destructive action, and claim/default/product promotion.

A review verdict cannot supply this authority.
