# Claude Review Prompt: Automatic Phase-Handoff Kernel

You are a read-only reviewer. Do not edit files, do not execute implementation, and do not certify
product capability, BGS correctness, thesis progress, runtime/model-file readiness, funding
readiness, or unsupervised autonomy.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Review targets:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_product_function_and_nontriviality_layers_2026-06-11.md
docs/AIpostdoc/templates/automatic_phase_handoff_subplan_template.md
docs/AIpostdoc/templates/autonomous_review_loop_template.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/reviews/automatic_phase_handoff_kernel_2026_06_12/close_record.md
```

Specific sections to inspect:

```text
Automatic Phase-Handoff Kernel
Automatic Phase-Handoff To Next Subplan
Same-Subplan Repair Rule
Automatic Phase-Handoff template fields
```

Question:

Does this patch make master-program execution more automatic in a safe way by requiring each phase
subplan to produce the next phase's entry conditions, artifacts, checks, and decision inputs, then
reviewing/repairing the next subplan before automatic continuation?

Please check:

1. Does the rule avoid self-authorizing machinery?
2. Does it make Claude a reviewer rather than an execution authority?
3. Does it require same-subplan repair instead of parallel-plan proliferation?
4. Does it cap review loops at five rounds for the same blocker?
5. Does the active proposal Layer 1/2 subplan now hand off enough to the next writing pass?
6. Is anything missing that would make automatic execution safer or clearer?

Give one top-level verdict:

```text
ACCEPT_AUTOMATIC_PHASE_HANDOFF_KERNEL_WITH_LIMITS
ACCEPT_WITH_REPAIRS_AUTOMATIC_PHASE_HANDOFF_KERNEL
BLOCK_AUTOMATIC_PHASE_HANDOFF_KERNEL_SELF_AUTHORIZING
```

If repairs are needed, name the smallest same-artifact patches.
