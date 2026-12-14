# Claude Review Prompt Round 03

Return only the review result. The first token of the response must be `ACCEPT` or `REJECT`.
Do not include an insight block, preamble, plan, or statement of intent before the verdict.

Target:

```text
ai_postdoc_ms00f_ms01_foundation_substrate_block_repair_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

Files to inspect:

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

BGS Step 0 accepted MS00A-MS00F only as an initial foundation-path behavior test. It did not
complete full foundation readiness: the derivation ledger had 68 non-padding units and the full
100-200 serious DSGE foundation target remained open. The defect to review is whether the patched
controller now prevents an agent from treating `MS01 source registry` as progress after Step 0.

Reject unless the live patched files enforce all of these:

- Step 0 acceptance cannot be overclaimed as full foundation readiness.
- `MS01 source registry` cannot substitute for literature review.
- `MS01`, `MS02`, or `MS03` local passes cannot be progress-bearing before `MS04`, `MS05`, `MS06`,
  and `foundation_substrate_block_gate` pass.
- Foundation prose, literature-review prose, model reconstruction, thesis synthesis, Snapshot 08
  authorization, benchmark-completion claims, and product-capability claims remain blocked before
  accepted `MS01`-`MS06` foundation substrate.
- Thin Step 0 derivation baseline cannot satisfy the normal 100-200 unit serious DSGE foundation
  target without accepted MS04/MS06 or a precise bounded insufficiency certificate that denies full
  readiness.
- Narrow Claude review targets cannot certify broader foundation/thesis/product progress.
- Future templates carry the same block rule.
- The repair does not authorize Snapshot 08, thesis prose, pydsge, MCMC/HMC/posterior, long
  likelihood jobs, installs/clones/downloads, commits/pushes, or BGS-only product-capability
  acceptance.

Output format:

```text
ACCEPT
Certification: ...
Remaining non-certifications: ...
```

or

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```
