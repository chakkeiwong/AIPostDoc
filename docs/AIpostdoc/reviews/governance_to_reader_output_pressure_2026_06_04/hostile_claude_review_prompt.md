# Hostile Claude Review Prompt: Governance-To-Reader-Output Pressure Patch

You are reviewing an AI-PostDoc controller patch. Try to reject the patch before accepting it.

Review target:

```text
governance_to_reader_output_pressure_controller_patch_review
```

Mission:

```text
Install a reusable rule that accepted governance/controller patches must cash out into rendered
reader-facing artifacts and fresh common-sense reads when their purpose is improving
human-facing proposal, introduction, PDF, rendered demo, chapter, or explanatory artifacts.
```

Inspect these files:

```text
docs/plans/ai_postdoc_governance_to_reader_output_pressure_decision_plan_2026-06-04.json
docs/plans/ai_postdoc_governance_to_reader_output_pressure_patch_plan_2026-06-04.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/governance_to_reader_output_pressure_gate_template.md
docs/AIpostdoc/templates/rendered_artifact_batch_common_sense_review_template.md
```

You must answer these rejection questions:

1. Is the gate installed in the master program body and stage table, not just a side note?
2. Is the gate installed in the micro-gated workflow table and body?
3. Is the review target installed in the review architecture and registry?
4. Is the regression benchmark subplan patched so benchmark lanes cannot bypass the gate?
5. Is the gate installed in the AI-PostDoc skill/controller spec?
6. Are reusable templates present and executable?
7. Does the patch force rendered reader-facing output or a precise blocker after governance patches
   whose purpose is human-facing improvement?
8. Does the patch forbid PDF count, page count, review count, gate count, and artifact count as
   progress metrics?
9. Does the patch require fresh common-sense reads using rendered-only input?
10. Does the patch preserve the entertaining/easy-to-read/proposal-pull goal for proposal-class
    artifacts?
11. Does the patch protect backstage specs, audit ledgers, schema references, and deterministic
    fixtures from inappropriate entertainment/sales criteria?
12. Does the patch avoid product/proposal/readiness/capability/thesis/BGS/Snapshot/monograph
    overclaims?
13. Is the exact next frontier a bounded rendered proposal-artifact batch plan with fresh reads, not
    another governance patch?

Reject if the patch only adds more governance prose, if future agents can keep producing governance
artifacts by default, if PDF quantity can count as progress, if fresh readers are not required, if
rendered artifacts are not required, if backstage artifacts are forced to sell, or if the patch
overclaims.

Output exactly these sections:

1. `VERDICT`: `ACCEPT` or `REJECT`.
2. `CHECK_TABLE`: one row for each rejection question with `PASS`, `BLOCK`, or `MIXED`.
3. `MATERIAL_GAPS`: list or `none`.
4. `GOVERNANCE_LOOP_RISK`: can future agents still default to more governance artifacts? yes/no plus evidence.
5. `ANTI_METRIC_CHECK`: can PDF/page/review/gate/artifact count still certify progress? yes/no plus evidence.
6. `REQUIRED_REPAIR_IF_REJECT`: concrete file-level repairs, or `none`.
7. `NON_CLAIMS_PRESERVED`: yes/no plus concerns.
