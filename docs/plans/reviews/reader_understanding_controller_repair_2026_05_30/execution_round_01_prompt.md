You are Claude Code reviewing an executed governance/controller repair in
`/home/chakwong/python/DynareMCP`.

First line must be exactly one of:

```text
ACCEPT
REJECT
PROCEDURAL_LIVE_READ_FAILURE
```

No preamble before the verdict.

Review target:

```text
ai_postdoc_reader_understanding_controller_repair_execution_review
```

This is execution review, not plan review and not thesis review. Inspect the actual patched files,
not only the accepted plan:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/reader_understanding_contract_template.md
docs/AIpostdoc/templates/explanatory_derivation_delta_plan_template.md
docs/AIpostdoc/templates/explanatory_derivation_delta_review_template.md
```

Also use, as context only:

```text
docs/plans/ai_postdoc_reader_understanding_controller_repair_plan_2026-05-30.md
docs/plans/reviews/reader_understanding_controller_repair_2026_05_30/final_plan_review_status.md
docs/AIpostdoc/advice/bgs_agent_common_sense_controller_advice_2026-05-30.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
```

REJECT unless the actual patched controller closes all of these loopholes:

1. A thin or unclear `foundation_substrate_block_gate`, especially one blocked as
   `benchmark_model_too_thin_for_downstream_work`, can still proceed directly to MS04-MS06 row
   expansion.
2. A `reader_understanding_contract` can itself certify literature, foundation, benchmark, thesis,
   Snapshot, executable, readiness, product-capability, or prose progress.
3. The 100-200 source-grounded unit target can be met by mechanical row multiplication or equation
   padding.
4. New MS04-MS06 units after a thin substrate block can lack a future reader-facing mechanism,
   explanation paragraph, extension-boundary, derivation-role, or code/no-run-alignment purpose.
5. Method rows, no-run rows, or BGS extension rows can substitute for the primary GK2013 benchmark
   mechanism.
6. `explanatory_derivation_delta_review` can authorize prose, model reconstruction, Snapshot,
   executable validation, benchmark completion, thesis progress, or product capability.
7. The existing common-sense rendered-artifact gate is relied on instead of this pre-delta control.
8. Any required patched file or template is missing or contains only vague advice rather than a
   mandatory route.
9. The accepted plan review is conflated with execution acceptance, foundation readiness, or thesis
   progress.

Required acceptance evidence:

- Quote or paraphrase where the route is installed:
  `foundation_substrate_block_gate -> reader_understanding_contract ->
  explanatory_derivation_delta_plan -> MS04-MS06 explanatory delta expansion ->
  explanatory_derivation_delta_review -> rerun foundation_substrate_block_gate`.
- Confirm the reader-understanding contract is non-authoritative.
- Confirm the delta plan is required before new rows after a thin-substrate block.
- Confirm the delta review checks plain-language mechanism clarity, source-grounded non-padding
  units, primary mechanism preservation, and non-progress laundering.
- Confirm all three templates exist and are operational enough for a future agent to instantiate.

If REJECT, provide:

```text
blocking_reason:
files_to_patch:
minimal_repair:
```

If a tool/read failure prevents live inspection, use `PROCEDURAL_LIVE_READ_FAILURE` and name the
failed read/tool. Do not give substantive ACCEPT/REJECT based on stale memory.
