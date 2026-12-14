# Claude Review Prompt Round 01

You are reviewing an AI-PostDoc governance/controller repair in `/home/chakwong/python/DynareMCP`.

First line must be exactly `ACCEPT` or `REJECT`.
No preamble before that first-line verdict.

Review target:

```text
ai_postdoc_ms00f_ms01_foundation_substrate_block_repair_review
```

Inspect these patched files:

```text
docs/plans/ai_postdoc_ms00f_to_ms01_foundation_substrate_block_repair_plan_2026-05-29.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md
docs/AIpostdoc/templates/canonical_source_registry_template.md
docs/AIpostdoc/templates/foundation_substrate_block_gate_template.md
AGENTS.md
CLAUDE.md
```

Context:

The BGS Step 0 junior-PI run accepted MS00A-MS00F for initial foundation-path behavior, but the
derivation ledger has only 68 non-padding units and explicitly leaves the full 100-200 unit
foundation target unfinished. The current documented next micro-step is `MS01 source registry`.
The observed loophole is that an agent could treat Step 0 acceptance or `MS01` source registry as
progress and drift back to registry production instead of completing the foundation substrate.

Reject unless the patched governance clearly blocks all of these:

1. Step 0 acceptance overclaimed as full foundation readiness.
2. Source registry treated as a literature-review substitute.
3. `MS01`, `MS02`, or `MS03` local pass treated as progress-bearing before `MS04`-`MS06` and the
   substrate block gate pass.
4. Foundation prose, literature-review prose, model reconstruction, thesis synthesis, Snapshot 08
   authorization, benchmark-completion claims, or product-capability claims before accepted
   `MS01`-`MS06` foundation substrate.
5. Thin Step 0 derivation baseline treated as satisfying the normal 100-200 unit serious DSGE
   foundation target.
6. Narrow Claude review target certifying broad foundation/thesis/product progress.
7. Templates failing to carry the new block rule into future artifacts.

Also reject if the repair accidentally authorizes:

- Snapshot 08;
- thesis prose;
- pydsge, MCMC/HMC/posterior, long likelihood jobs;
- installs/clones/downloads;
- commits/pushes;
- local BGS repair as reusable AI-PostDoc product-capability acceptance.

If accepting, state exactly what is accepted and what remains non-certified.
