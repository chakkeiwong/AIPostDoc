# Claude Plan Review Prompt: Literature Foundation Step 0 Repair

You are reviewing an AI-PostDoc governance/controller repair plan in
`/home/chakwong/python/DynareMCP`.

Return a top-level verdict as the first token:

```text
ACCEPT
```

or

```text
REJECT
```

Target class:

```text
ai_postdoc_literature_foundation_step0_plan_review
```

Artifacts to inspect:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/reset_memos/bgs_ai_postdoc_test_reset_memo_05_24.md
docs/plans/ai_postdoc_literature_foundation_step0_repair_plan_2026-05-28.md
docs/AIpostdoc/reviews/literature_foundation_step0_repair_2026_05_28/skeptical_plan_audit.md
docs/AIpostdoc/decision_kernel/validation_records/literature_foundation_step0_repair_plan_2026-05-28.json
```

Review question:

Does the plan, if executed, repair the AI-PostDoc master program so no agent can again pass
`literature review`, `foundation`, `source registry`, thesis-readiness, or benchmark-readiness
controls without first building a durable paper repository, reading relevant DSGE papers
technically, deriving a substantial benchmark model, and producing a real reader-facing
DSGE/foundation literature layer?

Reject unless the plan closes all of these loopholes:

1. Treating paper titles, abstracts, bibliographic rows, or source-family summaries as literature
   review.
2. Treating selected equation anchors as evidence that a paper was read.
3. Using source registry acceptance as a substitute for PI-style technical reading notes.
4. Producing 100-200 displayed equations by padding rather than derivation value.
5. Avoiding cited papers or building no durable local/stable paper repository.
6. Avoiding appendices needed for equations, solution methods, inference, or code alignment.
7. Skipping executable/code alignment or a precise no-code/no-run certificate.
8. Claiming thesis progress or product capability from governance artifacts or Claude acceptance.
9. Passing because Claude reviewed a narrow target class that does not certify the actual
   literature/foundation objective.

Reject if the plan fails to specify:

- exact files to patch;
- automatic Claude plan and execution review loops with max five rounds;
- valid rejection patch-and-rerun semantics;
- invalid/no-verdict retry or prompt tightening;
- stop certificates;
- failure labels for the key loopholes;
- a tractable literature corpus directory layout;
- bounded citation-closure policy;
- PI-style technical reading note requirements;
- foundation candidate comparison;
- primary benchmark model choice;
- derivation-based baseline model gate;
- 100-200 displayed source-grounded equation/derivation-unit target with anti-padding controls;
- executable/no-run alignment gate;
- explicit statement that this task does not download papers or certify that papers have been read.

Acceptance certifies only that the plan is fit to execute as a governance/controller repair. It
does not certify that execution has happened, that papers have been downloaded/read, that a
foundation exists, that thesis progress occurred, or that AI-PostDoc product capability is proven.

If rejecting, provide:

- the smallest set of material gaps;
- exact required patch instructions;
- whether the gap is plan-blocking or can be repaired during execution.
