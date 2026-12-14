# Trial-2 Chapter Package Candidate: State-Space, Likelihood, And TFP Readiness Contract

Date: 2026-05-17
Dossier target: TFP/state-space/likelihood readiness
Target class: `chapter_package_candidate`
Objective class: `research_salvage` and `tool_design`
Iteration: Phase 10a Trial-2 substantive iteration 8 of 10
Status before critic review: `chapter_package_candidate_pending_claude`

## Reader-Facing Thesis

This package does not claim likelihood/filter validation or TFP readiness. It asks:

> What exact contract must exist before a BGS branch can be ported to TensorFlow Probability or
> evaluated by a real-data likelihood/filter?

The answer is a gate ladder:

1. a closed branch with solved transition representation;
2. ordered states, shocks, parameters, and observables;
3. measurement equations and covariance/zero-error policy;
4. explicit missingness and row-drop policy;
5. fixed parameter/calibration vector;
6. reference filter/likelihood parity target;
7. only then posterior or HMC work.

## Economic Background

The final goal of DynareMCP is not merely to parse papers. It is to help move macro-finance models
toward reliable computational implementations. But likelihood work is a high-stakes diagnostic:
without a closed state-space model and strict data contract, finite likelihood numbers can create
false confidence. This package therefore treats TFP work as a readiness contract rather than a code
generation task.

## Source Witnesses

See `source_witness_packet.md`. The relevant witnesses are:

- Phase 7 likelihood/readiness governance;
- Phase 8 TFP porting governance;
- blocked TFP/readiness dossier;
- accepted measurement/data package;
- accepted diagnostic Dynare portfolio package.

## Proposition 1: Production Likelihood Readiness Is Not Admitted

### Statement

The current BGS pilot artifacts do not support a production real-data likelihood/filter claim.

### Proof

A likelihood/filter needs a transition equation and observation equation:

```text
x_t = f_theta(x_{t-1}, epsilon_t),
y_t = h_theta(x_t, eta_t).
```

The pilot has no admitted solved transition object, no ordered state vector, no admitted
observation matrix/function, no measurement covariance, no production missingness policy, no fixed
parameter vector, and no reference likelihood target. The accepted measurement package admits final
CSV facts and partial measurement mapping only. The accepted Dynare portfolio admits diagnostic
branch source files only. Therefore production likelihood readiness is blocked.

### Status

`proved_by_gate_absence`.

## Proposition 2: Contract-Only TFP Planning Is Safe And Useful

### Statement

Even though production TFP readiness is blocked, a contract-only readiness chapter is useful.

### Proof

A contract can list the exact objects required before code generation: state order, shock order,
observable order, covariance objects, missingness policy, parameter vector, and reference backend.
Writing that contract does not execute code or claim readiness. It converts an undifferentiated
blocker into a checklist of future tests.

### Status

`proved_by_research_logic`.

## Proposition 3: Posterior/HMC Work Is Out Of Scope

### Statement

Posterior/HMC work should not begin before fixed-parameter likelihood parity is defined.

### Proof

HMC diagnostics would depend on the posterior kernel, which depends on a trusted likelihood. If the
fixed-parameter likelihood is not validated, posterior diagnostics confound model errors,
data-contract errors, likelihood implementation errors, and sampler tuning. Therefore posterior/HMC
work is not an admissible next step.

### Status

`proved_by_ladder_logic`.

## Hypothesis Tree Summary

| World | Decision |
| --- | --- |
| `TFP-W1-CONTRACT-ONLY` | admissible |
| `TFP-W2-EXPLORATORY-SHAPE-SKELETON` | future exploratory node |
| `TFP-W3-FIXED-PARAMETER-FILTER` | blocked |
| `TFP-W4-SYNTHETIC-DATA-SMOKE` | future exploratory node, not production |
| `TFP-W5-FINAL-CSV-LIKELIHOOD` | blocked |
| `TFP-W6-POSTERIOR-HMC` | rejected/out of scope |
| `TFP-W7-PRODUCTION-TFP-PORT` | blocked |

## Implementation Implications

Future tooling should generate a readiness matrix before generating TFP code. The matrix should
state the branch ID, states, shocks, observables, measurement covariance, missingness policy,
parameter vector, reference target, and allowed diagnostic level.

## Forbidden Claims

This package forbids:

- "The BGS model is likelihood-ready."
- "The BGS model is TFP-ready."
- "Final CSV plus diagnostic `.mod` files imply real-data likelihood readiness."
- "Synthetic shape smoke proves real-data validity."
- "Posterior/HMC tuning can start before fixed-parameter parity."

## Chapter-Package Decision Before Critic Review

The TFP/likelihood contract is a candidate for local admission as a readiness-contract chapter
package. It is not a candidate for production likelihood or TFP implementation admission. Because
this is iteration 8 of 10, acceptance should continue Phase 10a rather than move to Phase 10.

