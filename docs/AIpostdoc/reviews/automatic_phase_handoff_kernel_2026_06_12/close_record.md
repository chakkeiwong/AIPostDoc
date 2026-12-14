# Automatic Phase-Handoff Kernel Close Record

Date: 2026-06-12

Status:

```text
CLOSED_AUTOMATIC_PHASE_HANDOFF_KERNEL_PATCH_WITH_LIMITS
```

## Objective

Make master-program execution more automatic by requiring each phase subplan to produce the entry
conditions, artifacts, checks, and decision inputs needed by the next phase, then review the next
subplan before automatic continuation.

## Patched Surfaces

| surface | path | change |
| --- | --- | --- |
| master program | `docs/plans/ai_postdoc_master_program_2026-05-25.md` | added `Automatic Phase-Handoff Kernel` under Automatic Execution Mode |
| active proposal subplan | `docs/plans/ai_postdoc_product_function_and_nontriviality_layers_2026-06-11.md` | added handoff contract for `SAME_PROPOSAL_LAYER_1_2_PRODUCT_SUBSTANCE_WRITING_PASS` |
| new template | `docs/AIpostdoc/templates/automatic_phase_handoff_subplan_template.md` | reusable phase-handoff subplan structure |
| review-loop template | `docs/AIpostdoc/templates/autonomous_review_loop_template.md` | added handoff-contract fields, authority boundary, same-subplan repair rule, and five-round cap |
| micro-step template | `docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md` | added automatic phase-handoff fields |
| Claude review | `docs/plans/reviews/automatic_phase_handoff_kernel_2026_06_12/review_round_01_accept_with_repairs.md` | accepted with repair to expose decision inputs |

## Rule Installed

The installed kernel requires:

```text
phase subplan
-> required local checks
-> phase result / close record
-> draft or refresh next subplan
-> review next-subplan handoff consistency/correctness/feasibility
-> same-subplan repair if fixable
-> max five review rounds for same blocker
-> continue only after handoff converges
```

Claude may be used as a read-only reviewer for material handoffs, but Claude is not an execution
authority and cannot authorize crossing human, runtime, model-file, funding, product-capability,
thesis, scientific-claim, privacy, destructive-action, or permission boundaries.

Claude review returned:

```text
ACCEPT_WITH_REPAIRS_AUTOMATIC_PHASE_HANDOFF_KERNEL
```

The same artifacts were repaired to make `decision inputs` explicit in the reusable templates and
the active Layer 1/2 proposal subplan.

## Focused Checks

Required terms to verify:

```text
Automatic Phase-Handoff Kernel
phase objective
entry conditions
required artifacts
required checks/tests/reviews
next-phase handoff
decision inputs
five review rounds
same subplan
Claude is not an execution authority
automatic_phase_handoff_subplan_template
SAME_PROPOSAL_LAYER_1_2_PRODUCT_SUBSTANCE_WRITING_PASS
handoff_contract_missing
```

## Non-Claims

```text
NO_PROPOSAL_ACCEPTANCE_CLAIM
NO_FUNDING_READY_CLAIM
NO_PANEL_READY_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_PRODUCTION_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_RUNTIME_OR_MODEL_FILE_AUTHORIZATION
NO_MOD_OR_YAML_AUTHORIZATION
NO_UNSUPERVISED_AI_POSTDOC_AUTONOMY_CLAIM
```
