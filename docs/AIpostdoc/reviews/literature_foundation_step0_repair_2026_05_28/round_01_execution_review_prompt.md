# Claude Execution Review Prompt: Literature Foundation Step 0 Repair Round 01

Your first line must be exactly one of:

```text
ACCEPT
```

or

```text
REJECT
```

No preamble. If uncertain, return `REJECT`.

Target class:

```text
ai_postdoc_literature_foundation_step0_execution_review
```

Plan accepted in:

```text
docs/AIpostdoc/reviews/literature_foundation_step0_repair_2026_05_28/round_03_claude_plan_review.md
```

Execution artifacts to inspect:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/literature_foundation_corpus_gate_template.md
docs/AIpostdoc/templates/pi_technical_reading_note_template.md
docs/AIpostdoc/templates/derivation_unit_ledger_template.md
docs/AIpostdoc/templates/literature_foundation_step0_review_template.md
```

Review question:

Do the patched files now prevent an agent from certifying literature/foundation/benchmark/thesis
progress without durable paper corpus, bounded citation closure, PI-style technical reading,
foundation candidate comparison, derivation-based benchmark model, and executable/no-run alignment?

Reject if any approval surface can still certify literature/foundation/benchmark/thesis progress
without:

- durable paper corpus or stable access/blocker records;
- bounded citation closure;
- technical PI-style reading notes;
- foundation candidate comparison;
- exactly one non-composite primary benchmark model;
- derivation-based baseline model before project-specific extensions;
- executable/code alignment or precise no-code/no-run certificate;
- anti-padding control for the 100-200 displayed source-grounded equation/derivation-unit target.

Reject if source registry, code registry, equation inventory, review acceptance, governance
compliance, benchmark status, Snapshot 08 authorization, or final dominance verdict can still pass
without the Step 0 gates.

Reject if the templates silently omit required fields for:

- paper/source manifest rows;
- citation graph and skip/blocker reasons;
- PI-style technical reading notes;
- derivation-unit ledger and not-padding verdict;
- Step 0 review target checks and failure labels.

Reject if acceptance language overclaims thesis progress, foundation quality, paper reading,
paper download, executable correctness, posterior validity, or reusable AI-PostDoc product
capability.

Important context: some plan files are untracked in the local git state, so do not rely only on
`git diff --name-only`. Inspect the paths directly.

If `REJECT`, provide the smallest material gaps and exact patch instructions. If `ACCEPT`, state
what execution acceptance certifies and what it does not certify.
