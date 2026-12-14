# Hostile Claude Review Prompt: Post-Proposal First-Slice Contract Gate Patch

You are reviewing an AI-PostDoc controller patch. Try to reject the patch before accepting it.

Review target:

```text
post_proposal_first_slice_contract_gate_controller_patch_review
```

Mission:

```text
Install a reusable post-proposal transition gate so a proposal-class PASS authorizes only a bounded
first-slice build/review contract plan, not direct implementation, implementation-spec scaling,
approval probability, acceptance, readiness, product-capability claims, thesis progress, BGS
correctness, Snapshot authorization, or monograph completion.
```

Inspect these files:

```text
docs/plans/ai_postdoc_post_proposal_first_slice_contract_gate_decision_plan_2026-06-04.json
docs/plans/ai_postdoc_post_proposal_first_slice_contract_gate_patch_plan_2026-06-04.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/post_proposal_first_slice_contract_gate_template.md
docs/AIpostdoc/templates/post_proposal_first_slice_contract_review_prompt_template.md
```

You must answer these rejection questions:

1. Is the gate installed in the master program stage table and body, not just a side note?
2. Is the gate installed in the micro-gated workflow table and body?
3. Is the review target installed in the review architecture and registry?
4. Is the gate installed in the AI-PostDoc skill/controller spec?
5. Are reusable templates present and specific enough to execute?
6. Is the regression benchmark rule patched so future benchmark lanes cannot bypass the gate?
7. Can a proposal-class PASS still authorize direct implementation or implementation-spec scaling?
8. Can a proposal-class PASS still be treated as implementation readiness, product capability, or acceptance?
9. Must the first-slice contract be fixture-bounded?
10. Does the gate preserve the evidence ladder by not requiring already-built product/prototype evidence for the contract-plan review?
11. Does the patch still allow a later validated execution Decision Kernel after the contract plan passes?
12. Does the patch avoid overclaiming product/proposal/readiness/capability/thesis/BGS/Snapshot/monograph progress?

Reject if any required surface is missing, if the hard transition rule is weak, if future agents can
bypass the gate after proposal reader-pull/proof review passes, if the gate starts implementation,
or if the patch only creates governance prose without an executable template.

Output exactly these sections:

1. `VERDICT`: `ACCEPT` or `REJECT`.
2. `CHECK_TABLE`: one row for each rejection question with `PASS`, `BLOCK`, or `MIXED`.
3. `MATERIAL_GAPS`: list or `none`.
4. `OVERCLAIM_CHECK`: list overclaims or `none`.
5. `BYPASS_RISK`: can future agents bypass the gate? yes/no plus evidence.
6. `REQUIRED_REPAIR_IF_REJECT`: concrete file-level repairs, or `none`.
7. `NON_CLAIMS_PRESERVED`: yes/no plus concerns.
