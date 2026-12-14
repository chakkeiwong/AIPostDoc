# AI-PostDoc MS00F-to-MS01 Foundation Substrate Block Repair Plan

Date: 2026-05-29
Status: controller repair plan before Claude review

## Objective

Repair the AI-PostDoc master program so an agent cannot treat Step 0 acceptance or `MS01` source
registry completion as full foundation readiness, literature-review progress, foundation prose
authorization, thesis progress, or product-capability evidence.

The immediate defect was observed after the BGS Step 0 junior-PI run: `MS00A`-`MS00F` passed for
the initial foundation path, but the derivation ledger had 68 non-padding units and explicitly
left the full 100-200 unit foundation target unfinished. The documented next micro-step is `MS01`
source registry. Without a transition rule, an agent can drift back to registry production and
overclaim progress.

## Skeptical Plan Audit

| loophole | risk | repair |
| --- | --- | --- |
| `MS01` source registry treated as literature review | repeats the original registry escape | make `MS01` local prerequisite only; no progress-bearing status until `MS01`-`MS06` block passes |
| Step 0 acceptance treated as full foundation readiness | `ACCEPT_FOR_STEP0` can be inflated into thesis/foundation progress | add explicit `STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY` versus `FULL_FOUNDATION_SUBSTRATE_ACCEPTED` |
| 68-unit Step 0 derivation ledger treated as 100-200 foundation package | thin baseline can unlock prose | require `MS04`/`MS06` to carry the serious-foundation equation/derivation target or a precise bounded insufficiency certificate |
| source registry rows treated as reading notes | titles/abstracts can re-enter through `MS01` | require source rows to cite accepted PI notes and exact inspected technical locations |
| foundation prose begins after Step 0 but before substrate | "only then source registry / foundation prose" is ambiguous | change transition to "only then `MS01`-`MS06` substrate; only after accepted substrate may model reconstruction/prose start" |
| Claude reviews a narrow micro-step and certifies broad progress | source-registry review could be overread | require review artifacts for `MS01`-`MS06` to deny broader progress until block gate passes |

The repair is scoped to controller/governance files and templates. It does not create Snapshot 08,
thesis prose, downloads, installs, clones, pydsge, posterior, MCMC/HMC, or long likelihood jobs.

## Files To Patch

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md
docs/AIpostdoc/templates/canonical_source_registry_template.md
docs/AIpostdoc/templates/foundation_substrate_block_gate_template.md
```

## Required Controller Change

After `MS00F`, the next executable micro-step remains `MS01 source registry`, but the next
progress-bearing stage is the indivisible foundation substrate block:

```text
MS01 source registry
-> MS02 code registry or precise no-code/no-run certificate
-> MS03 selected primary foundation
-> MS04 source equation inventory
-> MS05 source-grounded notation contract
-> MS06 derivation obligation ledger
-> foundation_substrate_block_gate
```

`MS01`, `MS02`, and `MS03` may pass as local prerequisites, but they cannot certify literature,
foundation, benchmark, thesis, or product progress by themselves.

`STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY` is non-progress-bearing beyond choosing
and bounding the next foundation path. It does not certify literature review, foundation readiness,
model reconstruction, benchmark completion, thesis progress, Snapshot 08 authorization, empirical
validity, or reusable AI-PostDoc product capability.

Every live `MS01`, `MS02`, or `MS03` review/close artifact must include:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

## New Failure Labels

```text
source_registry_completed_without_foundation_substrate
step0_acceptance_overclaimed_as_full_foundation_readiness
foundation_prose_before_ms01_ms06_substrate
literature_review_before_foundation_substrate
ms01_local_pass_misreported_as_progress
```

## Claude Review Contract

Target:

```text
ai_postdoc_ms00f_ms01_foundation_substrate_block_repair_review
```

Claude must return `ACCEPT` or `REJECT` as the first line. It must reject unless the patched
controller blocks:

- Step 0 acceptance overclaiming;
- source registry as a literature-review substitute;
- `MS01` local pass as progress-bearing status;
- foundation prose before accepted `MS01`-`MS06` substrate;
- thin benchmark derivation passing as full 100-200 unit foundation readiness;
- narrow Claude review targets certifying broad foundation/thesis progress.

This repair itself does not authorize Snapshot 08, thesis prose, pydsge, MCMC/HMC/posterior work,
long likelihood jobs, installs, clones, downloads, commits, pushes, local BGS repair as product
capability, or any empirical result claim.

Maximum rounds: 5. Invalid/no-verdict outputs are rerun or tightened. Valid rejection is patched
and rerun.
