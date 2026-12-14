# AI-PostDoc Reader-Understanding Controller Repair Plan

Date: 2026-05-30
Workspace: `/home/chakwong/python/DynareMCP`
Status: plan candidate pending Claude critical review
Target class: `ai_postdoc_reader_understanding_controller_repair_plan_review`

## Objective-Output Contract

Goal: repair the AI-PostDoc master program and subplans so a blocked scholarly substrate cannot
turn into another ritual of rows, gates, IDs, and Claude acceptances. The next BGS foundation work
must be organized around future reader understanding of the GK2013 benchmark and BGS extension,
not around hitting a 100-200 row count.

Concrete output of this plan stage:

```text
An accepted governance/controller repair plan that specifies exact patches to the master program,
micro-gated subplan, automatic execution plan, AI-PostDoc skill, AGENTS.md, CLAUDE.md, and new
templates. This task creates the plan and gets Claude critical review acceptance only. It does not
execute the patches.
```

Intended reader/user: future AI-PostDoc agents and reviewers who must continue the BGS and
unseen-paper lanes without repeating the previous failure where elaborate gates looked like
scholarly progress.

Prior state to improve:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
```

That state correctly blocks as:

```text
FOUNDATION_SUBSTRATE_BLOCK_GATE_ACCEPTED_AS_BLOCKED
BLOCKED_BENCHMARK_MODEL_TOO_THIN_FOR_DOWNSTREAM_WORK
```

Required new capability: when a substrate block gate blocks for thin foundation work, the next
frontier must force a reader-understanding contract before any MS04-MS06 delta expansion. New
equation/derivation units must be selected because they help a future macro-finance reader
understand the benchmark mechanism, extension boundary, or code/no-run alignment, not because they
increase a row count.

Fake-progress modes this plan must block:

- treating the reader-understanding contract as another approval badge;
- adding 32+ rows to reach 100 without improving the plain-language mechanism;
- satisfying 100-200 units by splitting algebra mechanically;
- expanding audit IDs while leaving the GK2013 mechanism opaque;
- letting method rows, BGS extension rows, or no-run rows stand in for the primary GK2013 economic
  foundation;
- treating accepted MS04/MS05/MS06 delta reviews as thesis or prose progress;
- beginning foundation prose, model reconstruction, literature review, Snapshot, or rendered
  artifact work before explanatory substrate sufficiency is accepted;
- using common-sense rendered-artifact review only after the damage is done, instead of installing
  a pre-delta reader-understanding compass.

## Source Context Read

This plan is based on the following local sources:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/advice/bgs_agent_common_sense_controller_advice_2026-05-30.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
```

Key observed context:

- The master program already has Phase -1, Phase 0, Phase 0.5, and common-sense rendered-artifact
  review machinery.
- The current MS01-MS06 BGS substrate correctly blocks rather than laundering local prerequisite
  acceptances into prose.
- The current next frontier is `MS04_MS06_DELTA_EXPANSION_TO_100_200_SOURCE_GROUNDED_NON_PADDING_UNITS`.
- The missing control is a mandatory reader-understanding contract before that delta expansion.
- Current common-sense rendered-artifact review is too late for this specific failure, because row
  expansion can ritualize before a rendered artifact exists.

## Proposed Controller Change

Add a new pre-delta stage:

```text
foundation_substrate_block_gate
-> if blocked as benchmark_model_too_thin_for_downstream_work:
   reader_understanding_contract
   -> explanatory_derivation_delta_plan
   -> MS04-MS06 delta expansion for explanatory sufficiency
   -> explanatory_derivation_delta_review
   -> rerun foundation_substrate_block_gate
```

This stage is only required when the substrate gate blocks because the foundation is too thin,
unclear, padded, or not explanatory enough. It is not a substitute for Phase -1, Phase 0.5,
common-sense rendered-artifact review, or the final reader-facing exposition reviews. It is a
pre-row-count compass.

## New Required Artifact: Reader-Understanding Contract

Create a reusable template:

```text
docs/AIpostdoc/templates/reader_understanding_contract_template.md
```

Expected instantiated path for BGS-style lanes:

```text
docs/AIpostdoc/literature/<case_or_paper>_foundation_corpus_<date>/09_reviews/reader_understanding_contract.md
```

Required live rows:

| row | pass condition |
| --- | --- |
| plain-language benchmark mechanism | Explains the selected primary benchmark in 5-10 sentences without repo history or audit IDs. |
| reader prerequisites | Names what a macro-finance/DSGE reader must understand before the project-specific paper appears. |
| essential equation families | Lists equation families needed for understanding, not raw row IDs alone. |
| current opacity map | Names which current source-equation/derivation rows are audit residue, summary-only, extension-only, or method-only. |
| future explanation paragraph map | For each proposed family of new units, names the future paragraph/mechanism explanation it will support. |
| BGS extension boundary | States what belongs to GK2013 primary foundation, SW macro backbone, BGS target extension, and method/no-run layer. |
| educated-outsider two-minute question | Names what a fresh educated reader would still ask after two minutes. |
| row-count risk | States how row-count expansion could become ritualized for this lane. |
| veto criterion | Blocks if row count rises while the plain-language mechanism remains unclear. |
| non-claim boundary | States that the contract is not thesis prose, foundation prose, model reconstruction, executable validation, benchmark completion, or product capability. |

Hard authority rule:

```text
The reader_understanding_contract is non-authoritative. It cannot certify progress, readiness,
foundation acceptance, prose permission, thesis progress, Snapshot authorization, or product
capability. It only constrains which substrate units may be added next.
```

Failure labels:

```text
reader_understanding_contract_missing
reader_understanding_contract_treated_as_progress
row_count_rises_but_mechanism_remains_unclear
equation_delta_without_reader_understanding_contract
mechanical_row_count_expansion
audit_substrate_expanded_without_explanatory_payoff
method_rows_substituted_for_primary_mechanism
extension_rows_substituted_for_primary_foundation
reader_understanding_contract_private_vocabulary_only
```

## New Required Artifact: Explanatory Derivation Delta Plan

Create a reusable template:

```text
docs/AIpostdoc/templates/explanatory_derivation_delta_plan_template.md
```

Expected instantiated path:

```text
docs/AIpostdoc/literature/<case_or_paper>_foundation_corpus_<date>/09_reviews/explanatory_derivation_delta_plan.md
```

Required rows:

| row | pass condition |
| --- | --- |
| starting substrate state | Names current unit count, derivation-ready count, and gate blocker. |
| target explanation gap | Names the human-understanding gap, not just the numeric deficit. |
| proposed source-equation families | Groups new units by mechanism, source, and future explanatory paragraph. |
| not-padding justification | Explains why each family is needed and why algebra splitting is not being used. |
| source and appendix basis | Names source sections/equations/appendices to inspect before row creation. |
| extension boundary | States whether each proposed family is primary foundation, SW extension, BGS target extension, method layer, or no-run/code alignment. |
| expected MS04/MS05/MS06 delta | Names which substrate artifacts will change and what review target will inspect them. |
| stop condition | Stops if source support is insufficient, explanation remains unclear, or adding units would be padding. |

This plan must be created before any new MS04/MS05/MS06 rows are added after a thin-substrate
block.

## New Required Review: Explanatory Derivation Delta Review

Create a reusable template:

```text
docs/AIpostdoc/templates/explanatory_derivation_delta_review_template.md
```

Review target:

```text
explanatory_derivation_delta_review
```

Reject unless:

- `reader_understanding_contract.md` exists and is non-authoritative;
- `explanatory_derivation_delta_plan.md` exists before row creation;
- each new unit is mapped to a future explanation paragraph, mechanism, extension boundary, or
  code/no-run alignment;
- the plain-language benchmark mechanism is clearer after the delta;
- the added units are source-grounded and non-padding;
- method rows and BGS extension rows do not replace the primary GK2013 mechanism;
- accepted delta rows remain substrate only and cannot authorize prose/model/Snapshot/product
  claims.

The review must include a plain-language mechanism retell row:

```text
Can the reviewer retell why GK2013 is the BGS benchmark, what SW supplies, what BGS extends, and
what remains missing without relying on audit IDs?
```

## Exact Files To Patch In Execution Phase

Patch:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

Create:

```text
docs/AIpostdoc/templates/reader_understanding_contract_template.md
docs/AIpostdoc/templates/explanatory_derivation_delta_plan_template.md
docs/AIpostdoc/templates/explanatory_derivation_delta_review_template.md
```

Optional but recommended execution-phase BGS artifact, after controller patch acceptance:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/reader_understanding_contract.md
```

This optional BGS artifact should not be created during this plan-review task unless the user
authorizes execution. The current task is plan creation and review only.

## Planned Patches By File

### `docs/plans/ai_postdoc_master_program_2026-05-25.md`

Add a new stage after current stage 6 or as stage 6.5:

```text
6.5 reader-understanding delta compass
```

Progress condition:

```text
Required when the substrate block gate blocks as too thin or unclear. Produces a
reader_understanding_contract and explanatory_derivation_delta_plan before MS04-MS06 delta
expansion. Non-authoritative; cannot certify prose or progress.
```

Modify the Mandatory Step 0 / substrate text:

```text
If foundation_substrate_block_gate blocks as benchmark_model_too_thin_for_downstream_work, the next
frontier is not raw row expansion. The next frontier is reader_understanding_contract ->
explanatory_derivation_delta_plan -> MS04-MS06 delta expansion for explanatory sufficiency.
```

Add non-progress states and failure labels listed above.

### `docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md`

Add micro-steps:

```text
MS06B reader-understanding contract
MS06C explanatory derivation delta plan
MS06D MS04-MS06 explanatory delta expansion
MS06E explanatory derivation delta review
MS06G rerun foundation substrate block gate
```

Clarify that these steps trigger only after a blocked substrate gate whose blocker is thin,
unclear, padding-risk, or explanation-insufficient foundation substrate.

Add rule:

```text
No new source-equation, notation, or derivation-obligation rows may be added after a thin-substrate
block until MS06B and MS06C exist and pass their local diagnostic.
```

### `docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md`

Patch the BGS micro-step automatic path so that a blocked `bgs_foundation_substrate_block_gate.md`
does not stop with a status-only summary and does not jump to prose. It must route to:

```text
bgs_reader_understanding_contract.md
-> bgs_explanatory_derivation_delta_plan.md
-> bgs_MS04_MS06_delta_expansion
-> bgs_explanatory_derivation_delta_review
-> rerun bgs_foundation_substrate_block_gate.md
```

Add review target mapping:

```text
reader-understanding contract -> bgs_benchmark_micro_step_review and explanatory_derivation_delta_review
explanatory derivation delta plan -> explanatory_derivation_delta_review
MS04-MS06 explanatory delta -> bgs_benchmark_micro_step_review, audit_grounding_review, explanatory_derivation_delta_review, equation_derivation_unit_anti_padding_review
```

### `docs/AIpostdoc/skills/ai_postdoc/SKILL.md`

Add a "Reader-Understanding Before Delta Expansion" rule:

```text
If foundation_substrate_block_gate blocks as too thin or unclear, do not add rows immediately. First
write a non-authoritative reader_understanding_contract and explanatory_derivation_delta_plan. New
units must support future mechanism explanation, benchmark derivation, extension boundary, or
code/no-run alignment.
```

Add the failure labels and non-claim boundary.

### `AGENTS.md`

Add project-local rule mirroring the master-program rule so all agents inherit it:

```text
Before expanding MS04-MS06 after a thin substrate block, create the reader-understanding contract
and explanatory derivation delta plan. Row count is not an objective. Reader-understanding is the
objective; audit substrate is evidence only.
```

### `CLAUDE.md`

Add reviewer instructions:

Reject plan/execution artifacts if:

- a thin substrate block proceeds directly to row expansion without a reader-understanding contract;
- a reader-understanding contract is treated as progress;
- the 100-200 target is met by mechanical row multiplication;
- new units lack a future reader-facing mechanism/explanation role;
- the reviewer cannot retell the benchmark mechanism without audit IDs.

Add review target:

```text
ai_postdoc_reader_understanding_controller_repair_plan_review
ai_postdoc_reader_understanding_controller_repair_execution_review
explanatory_derivation_delta_review
```

## Review Loop Contract For This Plan

Claude review target:

```text
ai_postdoc_reader_understanding_controller_repair_plan_review
```

Exact command:

```text
claude -p "$(cat docs/plans/reviews/reader_understanding_controller_repair_2026_05_30/round_NN_prompt.md)"
```

Maximum rounds:

```text
5 valid review rounds
```

Valid top-level verdicts:

```text
ACCEPT
REJECT
PROCEDURAL_LIVE_READ_FAILURE
```

Invalid or no-verdict responses must be recorded as:

```text
invalid_no_top_level_verdict
```

and rerun with a tighter prompt or local inspection transcript within the review budget.

Claude must inspect:

```text
docs/plans/ai_postdoc_reader_understanding_controller_repair_plan_2026-05-30.md
docs/AIpostdoc/advice/bgs_agent_common_sense_controller_advice_2026-05-30.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
AGENTS.md
CLAUDE.md
```

Claude must REJECT unless the plan:

- adds a mandatory reader-understanding contract before MS04-MS06 delta expansion after a
  thin-substrate block;
- keeps that contract non-authoritative and non-progress-bearing;
- adds an explanatory delta plan before row creation;
- defines review criteria that inspect whether the mechanism becomes clearer, not just whether
  rows exist;
- blocks mechanical row expansion and equation padding;
- blocks method/BGS extension rows from substituting for the primary GK2013 benchmark mechanism;
- prevents accepted delta reviews from authorizing prose, model reconstruction, Snapshot,
  executable validation, benchmark completion, or product capability;
- patches the master program, micro-gated subplan, automatic execution plan, skill, AGENTS, CLAUDE,
  and templates;
- preserves the already-installed common-sense rendered-artifact review as a later rendered-artifact
  gate, without relying on it to solve the pre-delta row ritual failure.

On valid rejection: patch this plan and rerun within budget.

Stop only after:

```text
ACCEPT
claude_hard_veto_after_max_rounds
review_unavailable_no_independent_work
```

## Skeptical Plan Audit

| risk | audit question | plan control | status |
| --- | --- | --- | --- |
| wrong baseline | Does the plan assume the existing common-sense rendered review solves pre-delta row ritual? | Adds a separate pre-delta reader-understanding contract. | PASS |
| proxy metric | Can 100-200 rows become the promotion criterion? | Adds row-count-risk, mechanism-clarity veto, explanatory delta plan, and anti-padding review. | PASS |
| hidden assumption | Does it assume any reader-facing artifact exists now? | No; rendered-artifact review remains later. | PASS |
| stale context | Does it use the current BGS state? | Reads final MS01-MS06 blocked status and current gate. | PASS |
| artifact mismatch | Would the planned artifacts answer the stated question? | Reader-understanding contract and explanatory delta plan directly answer what new units are needed for understanding. | PASS |
| approval-surface loophole | Can the contract itself certify progress? | Explicit non-authoritative hard rule and failure label. | PASS |
| row padding | Can the agent split algebra mechanically? | Delta review rejects mechanical row expansion and requires future explanation paragraph map. | PASS |
| method substitution | Can method rows replace economic foundation? | Extension boundary and review rejection criteria. | PASS |
| prose bypass | Can the agent jump from blocked gate to foundation prose? | Micro-step route blocks prose until rerun substrate gate returns full acceptance and later exposition reviews pass. | PASS |
| narrow Claude review | Can a plan review certify execution or thesis progress? | Plan review certifies plan only; execution review required later; non-claim boundary. | PASS |

Skeptical audit verdict:

```text
PASS_FOR_PLAN_REVIEW
```

This plan is ready for Claude critical review. It is not ready for execution until Claude accepts
or the plan is repaired through the review loop.
