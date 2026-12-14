# Claude Review Prompt Round 04

First token must be `ACCEPT`, `REJECT`, or `PROCEDURAL_LIVE_READ_FAILURE`.
No preamble, no insight block, no plan before the verdict.

Target:

```text
ai_postdoc_ms00f_ms01_foundation_substrate_block_repair_review
```

Repository:

```text
/home/chakwong/python/DynareMCP
```

You must inspect the live files listed below. If you cannot inspect them, return
`PROCEDURAL_LIVE_READ_FAILURE` and name the failed read/tool condition. Do not use inability to
inspect as a substantive `REJECT`.

Files:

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

Local inspection transcript from Codex after the rejection repair:

```text
All live surfaces now contain the key status or authority-boundary phrases:
- STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY appears in master, micro-step subplan,
  skill, templates, AGENTS, CLAUDE, and repair plan.
- FULL_FOUNDATION_SUBSTRATE_ACCEPTED appears in master, micro-step subplan, skill, templates,
  and repair plan.
- Certification scope: local prerequisite only appears in master, micro-step subplan, automatic
  plan, skill, source-registry template, BGS status template, AGENTS, CLAUDE, and repair plan.
- Blocked downstream targets appears in the same authority surfaces.
- foundation_substrate_block_gate appears in master, micro-step subplan, automatic plan, block gate
  template, and BGS status template.
- No live controller path still says "only then source registry / foundation prose / thesis
  synthesis"; that phrase remains only in the repair plan as the defect being fixed.
```

Review question:

Does the patched governance now close the MS00F-to-MS01 loophole where Step 0 acceptance or
`MS01 source registry` can be overclaimed as full foundation readiness, literature review,
foundation progress, thesis progress, benchmark completion, or product capability?

Reject only for live governance defects. Accept if the patched controller and templates enforce:

- Step 0 acceptance is only `STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY` until
  `MS01`-`MS06` and the block gate pass.
- `MS01`, `MS02`, and `MS03` are local prerequisites only.
- Future `MS01`/`MS02`/`MS03` close records must state certification scope, blocked downstream
  targets, and required next frontier.
- The first progress-bearing foundation-substrate status is `FULL_FOUNDATION_SUBSTRATE_ACCEPTED`.
- Literature-review prose, foundation prose, model reconstruction, thesis synthesis, Snapshot
  authorization, benchmark-completion claims, and product-capability claims remain blocked before
  full substrate acceptance.
- A thin Step 0 derivation baseline cannot satisfy the normal serious-DSGE 100-200 unit target
  without MS04/MS06 and anti-padding/block-gate acceptance or a bounded insufficiency certificate
  denying full readiness.
- Narrow review targets remain non-transferable.
- The repair does not authorize Snapshot 08, thesis prose, pydsge, MCMC/HMC/posterior work, long
  likelihood jobs, installs/clones/downloads, commits/pushes, or BGS-only product-capability
  acceptance.

Output format if accepted:

```text
ACCEPT
Certification: ...
Remaining non-certifications: ...
```

Output format if rejected:

```text
REJECT
Findings:
- [severity] file:line issue and required patch
```

Output format if unable to inspect:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools: ...
```
