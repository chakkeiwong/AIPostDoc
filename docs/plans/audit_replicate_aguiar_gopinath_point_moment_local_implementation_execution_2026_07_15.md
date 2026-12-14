# Aguiar-Gopinath Point-Moment Local Implementation Execution Plan

Date: 2026-07-15

Status: `READY_FOR_LOCAL_EXECUTION_AFTER_PLAN_REVIEW`

Milestone:
`arc_milestone_13_aguiar_gopinath_theoretical_point_moment_bridge_implementation`

This plan supersedes the authorization-only workflow in
`audit_replicate_aguiar_gopinath_theoretical_point_moment_bridge_implementation_2026_07_15.md`.
The replacement `AGENTS.md` and the lane academic threat model classify scoped
repository-local implementation and short CPU-only synthetic diagnostics as
standing Tier A/Tier B work. They do not require per-action authorization.

## Objective

Implement and validate a deterministic frequency-domain operator that accepts
a supplied stable linear state space and source-defined observable loadings,
then computes the ten Aguiar-Gopinath Table 5 point-moment operators. This
phase establishes reusable operator correctness on analytical and synthetic
systems only.

It does not extract the Aguiar-Gopinath decision rule, create or modify a
Dynare `.mod` file, execute Dynare/Octave/MATLAB, or compare computed values to
the published Table 5 targets.

## Entry Conditions

- milestone 12 closed with
  `POINT_MOMENT_BRIDGE_READY_FOR_SEPARATE_AUTHORIZATION_WITH_EXACT_TABLE_UNCERTAINTY_BLOCKED`;
- the row-complete operator map and point-moment contract exist and passed a
  bounded Claude Opus mathematical review;
- NumPy and SciPy import from the existing environment without installation;
- the implementation and static output paths are absent before execution;
- prior `full_v1`, `full_v2`, and `full_v3` evidence remains immutable; and
- all Dynare/Octave/model-process authorities remain inactive.

## Skeptical Plan Audit

### Wrong baselines and proxy risks

The baseline is not the printed Table 5 values or the accepted `full_v3`
finite simulation. Target proximity could pass accidentally under a wrong lag,
filter, or cross-spectrum convention. The engineering baselines are instead:

1. an analytical scalar AR(1) variance and lag-one covariance;
2. an independent SciPy discrete-Lyapunov solution for a multivariate VAR;
3. closed-form HP gains at zero, interior frequencies, and Nyquist;
4. direct time-domain covariance algebra for unfiltered output growth; and
5. a phase-sensitive synthetic system that distinguishes `G_(t-1)` from
   `G_t`.

Test count, line count, runtime, review agreement, and accidental target
similarity are explanatory only.

### Hidden assumptions and environment

| Choice | Provenance/status | Justification | Failure mode | Earliest diagnostic |
| --- | --- | --- | --- | --- |
| State convention `x_t=A x_(t-1)+B eps_t` | Reviewed operator map | Matches the frozen mathematical contract | Lag covariance sign or transpose error | AR(1) and Lyapunov fixtures |
| Real finite matrices | Engineering input contract | Target first-order solution is real and finite | NaN/complex input silently corrupts moments | Shape/dtype/finiteness vetoes |
| Stable `A` | Population-moment requirement | Unconditional moments require spectral radius below one | Near/unit-root state accepted as stationary | Explicit eigenvalue veto |
| Shock covariance positive semidefinite with positive mass | Standard covariance requirement | Zero variance in one shock is valid; negative variance is not | Indefinite matrix or all-zero system accepted | Symmetry/eigenvalue/mass checks |
| HP lambda 1600 | Paper requirement for the eventual target | Correct target filter while remaining a function parameter | Hard-coded or wrong gain | Closed-form unit tests |
| Uniform even grid on `[-pi,pi)` | Deterministic quadrature hypothesis | Includes exactly one zero-frequency point and supports FFT-style convergence | Endpoint duplication or omitted zero | Grid inventory and AR(1) checks |
| Grid starts at 512 | Dynare software convention, convenience only | Reasonable first rung, never accepted without convergence | Persistent process appears stable at two decimals | Doubling ladder |
| Absolute row tolerance `1e-6` | Reviewed engineering hypothesis | Applied in each row's reported units | Loose convergence or dimension mismatch | Ledger records every row delta |
| Two consecutive passing deltas | Reviewed contract requires one confirmation doubling | Prevents one accidental crossing | Stops on first lucky delta | Deliberate capped fixture |
| `G_(t-1)` trend transfer | Paper normalization plus reviewed derivation | Exact source-defined timing | Current rather than lagged trend used | Phase-sensitive cross-moment fixture |
| Zero-frequency combined transfer equals zero | Limit of HP gain times integrated trend | Avoids singular arithmetic | Literal division by zero or arbitrary epsilon | Exact zero and small-frequency tests |
| Imaginary tolerance `1e-10` | Numerical engineering hypothesis | Real systems should integrate to real covariances | Material convention error silently discarded | Explicit realness veto |

### Pre-mortem

The implementation could pass while misleading us if all tests inspect only
variances, because a one-period phase error can preserve variances while
changing cross-correlations. The phase-sensitive fixture is therefore a veto.
It could also pass a single grid delta by chance, so two consecutive passing
deltas are required. It could fail because of quadrature resolution rather
than mathematics; the grid ledger must distinguish capped non-convergence from
invalid state-space inputs. Finally, a synthetic pass does not validate Dynare
decision-rule extraction or the Aguiar-Gopinath model.

### Audit verdict

The plan passes skeptical preflight after removing the stale authorization
gate. Its commands produce artifacts that answer the stated engineering
question, the comparator ladder is independent of the target table, every
material numerical default has an early diagnostic, and the phase stops before
model execution or scientific interpretation.

## Evidence Contract

| Item | Contract |
| --- | --- |
| Engineering question | Does the implementation correctly transform a stable real linear state space into the ten frozen population-moment operators? |
| Exact comparators | Analytical AR(1), independent discrete Lyapunov covariance, direct growth covariance algebra, and closed-form HP transfer |
| Primary pass criterion | All focused tests pass; independent covariance routes agree; every row meets two consecutive grid-doubling deltas below `1e-6`; all vetoes clear |
| Veto diagnostics | Invalid shapes/finiteness; unstable state; invalid shock covariance; zero-frequency singularity; HP cross-spectrum error; wrong lag phase; material imaginary residual; non-positive required variance; missing/reordered row; false convergence |
| Explanatory only | Runtime, artifact count, test count, review verdict, and any target-table similarity |
| Not concluded | Aguiar-Gopinath decision-rule correctness, numerical agreement with Table 5, exact replication, author-runtime identity, `mu_g` resolution, delta-method standard errors, GMM/data replication, publication readiness, or product readiness |
| Durable artifacts | Implementation, focused tests, static manifest, static validation, grid ledger, focused-test evidence, review record, and consolidated result note |

## Implementation Contract

Create:

```text
docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/
  08_foundation_model/theoretical_moments/
    aguiar_gopinath_table5_spectral.py
    test_aguiar_gopinath_table5_spectral.py
  08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/
    static_v1/
      static_manifest.json
      static_validation.json
      grid_convergence_ledger.json
docs/AIpostdoc/results/
  audit_replicate_aguiar_gopinath_theoretical_point_moment_bridge_implementation_2026_07_15.md
```

The module must expose:

- state-space and observable-loading validation;
- state spectrum and population lag-covariance integration;
- stable two-sided HP gain and lagged integrated-trend transfer;
- filtered level and unfiltered output-growth transfers;
- the exact ordered ten-row Table 5 moment schema;
- deterministic grid-doubling convergence with a confirmation rung; and
- static evidence generation over synthetic systems only.

No subprocess, socket, Dynare, Octave, MATLAB, model-file, paper-target, random
seed, or empirical-data path may exist in the implementation.

## Required Checks

1. scalar AR(1) spectral variance and lag-one covariance match closed form;
2. multivariate state covariance and lag-one covariance match SciPy's
   independent discrete-Lyapunov result;
3. HP gain passes zero, interior, Nyquist, range, and finiteness checks;
4. filtered cross-spectra apply one HP gain to each observable leg;
5. HP-plus-integrated-trend transfer has the correct zero limit and
   `G_(t-1)` phase-sensitive cross moment;
6. output-growth variance and lag-one covariance match direct time-domain
   algebra;
7. grid convergence requires two consecutive passing deltas and fails closed
   at a deliberately insufficient cap;
8. unstable, nonfinite, malformed, nonsymmetric/indefinite covariance, all-zero
   shock, material-imaginary, and non-positive-denominator cases fail closed;
9. output contains exactly the ten ordered rows with correct scaling; and
10. static source inspection confirms absence of external/runtime surfaces.

## Execution Commands

All commands are local, CPU-only, and expected to finish well under 15 minutes:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q \
  docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/theoretical_moments/test_aguiar_gopinath_table5_spectral.py

CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/theoretical_moments/aguiar_gopinath_table5_spectral.py \
  --write-static-evidence \
  --output-dir docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/static_v1

PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q tests/test_audit_replicate*.py

python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Review And Repair

Before code edits, review this plan against the milestone-12 operator map,
default ledger, point-moment contract, and replacement `AGENTS.md`. A material
finding must be patched in this same plan before execution. The existing
Claude mathematical review covers the operator design; obtain a bounded
read-only plan review because this plan changes the execution boundary and
freezes the concrete test ladder. Claude remains advisory.

During execution, fix an implementation defect only while the engineering
question, operator definitions, comparators, tolerances, and forbidden scope
remain unchanged. Any need for a new dependency, model extraction, `.mod`
authoring, target comparison, or altered scientific operator stops this phase.

## Result And Handoff

The consolidated result must contain the actual commands, environment, CPU/GPU
status, git commit, wall time, artifact hashes, test results, grid ledger,
decision table, engineering/numerical/scientific ledgers, negative-result
classification if needed, and post-run red team.

Close as `IMPLEMENTATION_VALIDATED_MODEL_EXTRACTION_PLAN_REQUIRED` only if all
checks pass. The next action is then a new scientific plan for the smallest
source-faithful decision-rule extraction and ten-row comparison. That later
plan must reassess whether generated model execution crosses the Tier C
first-execution boundary.

Stop as `IMPLEMENTATION_BLOCKED` if independent comparators disagree, the
grid does not converge within the static ceiling, a material mathematical
ambiguity appears, or an existing dependency is unusable.

## Forbidden Actions

- creating or modifying any `.mod`, empirical-data, or retrieved-original
  file;
- Dynare, Octave, MATLAB, scientific-model, target-comparison, network, GPU,
  install, broad sweep, or stochastic execution;
- importing paper targets into the implementation or using them as tests;
- publication, commit/push, destructive action, or claim/default/product
  promotion; and
- treating synthetic operator validation as model or paper replication.
