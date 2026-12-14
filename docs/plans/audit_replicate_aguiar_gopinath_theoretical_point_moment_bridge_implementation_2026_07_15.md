# Aguiar-Gopinath Theoretical Point-Moment Bridge Implementation Plan

Date: 2026-07-15

Status: `BLOCKED_EXPLICIT_IMPLEMENTATION_AUTHORIZATION_REQUIRED`

Milestone:
`arc_milestone_13_aguiar_gopinath_theoretical_point_moment_bridge_implementation`

## Objective

Implement and locally validate the deterministic spectral operator needed for
the ten Aguiar-Gopinath Table 5 specification-1 theoretical point moments,
without creating or modifying a Dynare model, extracting a live model decision
rule, or producing paper-comparison scientific results.

This is the smallest implementation tranche justified by milestone 12. It
separates operator correctness from model extraction and prevents a new model
run from debugging basic HP, spectrum, timing, or row-scaling defects.

## Entry Conditions

- milestone 12 is closed with verdict
  `POINT_MOMENT_BRIDGE_READY_FOR_SEPARATE_AUTHORIZATION_WITH_EXACT_TABLE_UNCERTAINTY_BLOCKED`;
- the accepted scoping plan remains SHA-256
  `dca82b2e81601e9e40e869a9cf34833129837a809aafdd438ad007412c896d4e`;
- the frozen point-moment contract and reviewed operator map are hash-bound in
  the milestone-12 result and mission-control state;
- all previous model-process authorities remain consumed and disabled; and
- a new explicit human authorization names this plan hash and the exact
  implementation-only scope below.

## Skeptical Plan And Default Audit

The wrong next action is a live Dynare extraction or another simulated seed.
Either would mix operator bugs with model/timing issues and spend scientific
runtime before the deterministic transform is tested. Printed-target distance
is also the wrong promotion criterion because an implementation can be
incorrect yet accidentally close at two decimals.

The smallest discriminating action is an implementation that accepts an
already supplied stable linear state space and observable loading/timing map,
then returns HP-filtered population covariances, unfiltered output-growth
covariances, grid-convergence evidence, and the ten-row result schema. Its
tests use only synthetic systems with independently known or independently
computed moments.

Material defaults remain hypotheses:

| Choice | Provenance/status | Failure mode | Early diagnostic |
| --- | --- | --- | --- |
| HP lambda 1600 | Paper requirement for eventual target; parameterized in library | Hard-coded gain or wrong power in cross-spectra | Closed-form gain tests including zero and Nyquist |
| Frequency grid starts at 512 | Dynare software convention, convenience only | False stability for persistent systems | Grid-doubling tests on low- and high-persistence synthetic systems |
| Convergence tolerance `1e-6` | Engineering proposal, not paper fact | Loose or dimensionally inconsistent stopping | Deliberate non-convergent fixture and one-extra-doubling assertion |
| State-space spectral convention | Standard mathematical hypothesis | Timing, transpose, or lag-sign error | Compare to discrete Lyapunov truth and analytical AR(1) lag moments |
| `G_(t-1)` transfer | Reviewed source-grounded inference | One-period trend shift | Phase-sensitive cross-spectrum fixture, not variance-only test |
| Row scaling and NX share | Paper/source requirement | Ratios or NX multiplied/logged incorrectly | Exact schema/scaling fixtures |

The plan passes skeptical preflight because its artifacts answer whether the
operator is correct independently of the target model, it has explicit
vetoes, and it stops before the next scientific decision boundary.

## Evidence Contract

| Item | Contract |
| --- | --- |
| Engineering question | Does the implementation correctly transform a stable linear state space into the ten specified population-moment operators? |
| Exact baseline | Independent analytical AR(1), multivariate discrete-Lyapunov covariance, and direct high-resolution numerical reference fixtures |
| Primary pass criterion | Every focused test passes; two independent covariance routes agree within declared tolerances; all grid, zero-frequency, timing, row-inventory, and scaling checks pass |
| Vetoes | unstable or malformed state space accepted; literal zero-frequency division; wrong HP cross-spectrum power; lag sign/timing error; missing row; false grid convergence; imaginary/negative variance silently discarded; target-paper proximity used as pass evidence |
| Explanatory only | runtime speed, line coverage, artifact count, Claude agreement, and any accidental similarity to Table 5 |
| Not concluded | model extraction correctness, Aguiar-Gopinath numerical agreement, exact replication, historical author-runtime identity, delta-method standard errors, GMM/data replication, publication readiness, or product readiness |
| Durable result | implementation/test files, static manifest and validation, focused test output, review record if a material defect requires review, and one consolidated result |

## Exact Authorized Surface Requested

After explicit human authority, Codex may create or edit only:

```text
docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/
  08_foundation_model/theoretical_moments/
    aguiar_gopinath_table5_spectral.py
    test_aguiar_gopinath_table5_spectral.py
  08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/
    static_v1/
      static_manifest.json
      static_validation.json
      focused_test_output.txt
docs/AIpostdoc/results/
  audit_replicate_aguiar_gopinath_theoretical_point_moment_bridge_implementation_2026_07_15.md
```

The implementation may use the Python standard library plus already installed
NumPy/SciPy only after an import-only check. No install or environment mutation
is allowed. Tests must be CPU-only with `CUDA_VISIBLE_DEVICES=-1` even though
the intended libraries do not use GPU.

## Required Tests

1. scalar AR(1) spectrum integrates to its analytical variance and lag-one
   covariance;
2. multivariate stable VAR spectral covariances agree with an independent
   discrete Lyapunov solution;
3. HP gain is zero at frequency zero, finite everywhere, and matches its
   closed form at interior and Nyquist points;
4. filtering both legs of a cross-spectrum applies `H^2`;
5. integrated-trend plus HP transfer has a finite zero limit and the
   `G_(t-1)` phase is distinguished from `G_t` by a cross-moment fixture;
6. output-growth transfer matches a direct analytical covariance construction;
7. grid doubling passes a convergent fixture, fails a capped non-convergent
   fixture, and requires one confirmation doubling;
8. unstable matrices, non-positive shock covariance, shape errors, material
   imaginary residuals, and non-positive row denominators fail closed;
9. exactly ten named rows are returned with paper-consistent scaling; and
10. no import, test, or validation path starts Dynare, Octave, MATLAB, a model
    subprocess, network, GPU, or a target-paper numerical comparison.

## Review And Repair

Run local focused tests first. Independent review is required only if a
material mathematical defect or ambiguity appears during implementation; the
accepted milestone-12 review already covers the design. A fixable defect may
be repaired under the unchanged contract and retested. A proposed change to
the operator, evidence contract, allowed files, dependency set, or scientific
scope stops for a revised plan and authority.

## Stop And Handoff

Close as `IMPLEMENTATION_VALIDATED_MODEL_EXTRACTION_AUTHORITY_REQUIRED` only if
all tests and static evidence pass. Then prepare a separate, hash-bound packet
for the smallest CPU-only model decision-rule extraction and ten-row point-
moment run.

Stop as `IMPLEMENTATION_BLOCKED` on a dependency/environment gap, unresolved
mathematical inconsistency, or inability to obtain independent synthetic
agreement. Stop immediately on any attempt to cross the forbidden boundaries.

This plan does not authorize implementation by its existence. Even after its
implementation tranche passes, it does not authorize Dynare/Octave/model
execution, generated `.mod` authoring, source-original mutation, empirical
data work, network, install, GPU, publication, commit/push, destructive action,
or claim/default/product promotion.
