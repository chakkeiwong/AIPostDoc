# AI Junior PI Integrated Controller Product Surface Plan

Date: 2026-06-18

Master-program row: `0.859CS12`

## Objective

Plan the transition from bounded proof-slice functions to a usable command surface and run
directory that a PI or junior researcher can operate, preserving the proof ladder's discipline
while moving closer to a buildable prototype.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Risks:

- The plan could merely rename current proof-slice writers as a product.
- The plan could jump into implementation before specifying the command/run-directory contract.
- The plan could create `.mod`, YAML, runtime, or external-tool actions without authorization.
- The plan could overclaim implementation readiness or product capability.
- The plan could become another abstract architecture note rather than something a first-year PhD
  student or engineer could build.

Repairs:

- Write a product-surface design artifact with concrete commands, state files, module ownership,
  migration path from current functions, tests, and non-goals.
- Treat existing proof-slice functions as substrate, not as the final product.
- Explicitly ban `.mod`, YAML, runtime, external-tool execution, product capability, and benchmark
  completion claims.
- Keep the artifact human-readable and builder-readable, with minimal filename clutter.

## Evidence Contract

Question:

```text
Can a skeptical reviewer now see how the bounded PR-01/BP-01/HBP-01/HBP-02 proof slices become a
usable first product surface rather than isolated demos?
```

Primary pass criterion:

```text
Create an integrated controller product-surface design artifact that specifies user commands,
state/run-directory contract, module ownership, command-to-current-function migration, first tests,
and non-goals. The artifact must make clear that this is a plan/design, not implementation
readiness or product capability.
```

Veto diagnostics:

- The artifact claims the integrated controller already exists.
- The artifact authorizes `.mod`, YAML, runtime, or external tool execution.
- The artifact omits tests or migration from current proof-slice functions.
- The artifact is mostly slogans rather than command/state/module detail.
- The artifact is unreadable to a skeptical senior academic-industrial reviewer.

## Planned Artifacts

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/integrated_controller_product_surface_design_2026_06_18.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/integrated_controller_product_surface_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/integrated_controller_product_surface_close_record.md
```

Possible proposal/index patch:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
```

Only patch if the design artifact needs a front-door pointer.

## Verification

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py -q
```

Review checks:

- command surface is explicit;
- run directory state is explicit;
- current proof-slice functions have migration targets;
- first tests are executable-looking;
- non-goals are honest.

## Non-Claims

No blinded held-out benchmark, benchmark completion, product capability, implementation readiness,
funding readiness, proposal acceptance, AI Junior PI win over baselines, BGS correctness, thesis
progress, runtime/model-file authorization, `.mod`/YAML authorization, external-tool execution, or
unsupervised autonomy is claimed.
