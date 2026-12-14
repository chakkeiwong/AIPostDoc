# AI-PostDoc Industrial Design Thesis-Level Repair Plan

Date: 2026-05-21
Target class: `thesis_level_ai_postdoc_industrial_design_monograph_plan`

## Decision Kernel Admission

Planning object:

`docs/AIpostdoc/decision_kernel/validation_records/industrial_design_thesis_level_repair_plan_2026-05-21.json`

Validation result:

```text
status: accepted
selected_action_id: A1
candidate_action_count: 3
pruned_branch_count: 2
clear_blocker_valid: false
```

Selected path:

`A1`: write an audited thesis-level repair plan first, with quantitative
dominance gates, corpus-integration inventory, chapter architecture, and
Claude critical review before any monograph rewrite.

Pruned paths:

- `A2`: immediate 150-page rewrite, because it can create page-count padding
  before the stronger target class is defined;
- `A3`: validator/schema implementation first, because it can encode the same
  insufficient standard that accepted the 36-page artifact.

## Current Failure Verdict

The 2026-05-21 industrial-design rewrite is better than the 2026-05-20 thin
PDF, but it is not an AI-PostDoc thesis-level industrial design document.

Measured baseline:

- PDF length: 36 pages;
- extracted word count: about 10,644 words;
- TeX source: 1,254 lines;
- review target passed: `design_document_substance_review`;
- new target failed: `thesis_level_ai_postdoc_industrial_design_monograph`.

This is a target-class failure. The previous gates asked whether every major
chapter had objective tie, case evidence, failure anatomy, design mechanism,
worked scenario, tradeoff analysis, enforcement hook, claim boundary, and
reader-facing synthesis. That blocked the paragraph-scale PDF failure, but it
did not require thesis-level scope, corpus coverage, proposal depth, or
quantitative dominance over the existing research record.

The correct label is:

```text
accepted_medium_design_brief_failed_thesis_level_industrial_design_target
```

## What Failed

| Failure | Evidence | Why old gate passed | Why new target fails | Required repair |
| --- | --- | --- | --- | --- |
| Target class too weak | 36-page artifact accepted under `design_document_substance_review` | It had the nine required chapter elements | It did not aim at thesis-level industrial design monograph depth | Add a distinct `thesis_level_ai_postdoc_industrial_design_monograph` target |
| Quantitative depth absent | 36 pages, about 10.6k words | Page count was not a gate | User target is 150+ pages of solid material | Add quantitative floors that reject 36-page outputs |
| Corpus integration too thin | Many BGS and AI-PostDoc ledgers exist but are not systematically dispositioned | Chapters cited BGS lessons in broad families | Most failure notes, remedy outcomes, run records, and tool-design artifacts remain unused | Require artifact disposition ledger and fulfillment audit |
| Proposal units too shallow | Chapters name mechanisms but do not fully specify APIs, schemas, states, failure modes, and examples | Mechanism section existed | Industrial design needs substantial proposals, not just mechanism names | Require proposal-depth packets per mechanism |
| Case lessons omitted | Failure ledger has many specific failures, including Snapshot 04 quantitative masking | Document only covers a subset | Missing lessons mean the monograph cannot teach the full case | Require failure-to-design translation coverage floor |
| Tables could fake future depth | Existing standards allow matrices and audit tables | They were used as support, not substance | A 150-page target could be gamed by repetitive tables | Cap table credit and require prose-dominant pages |
| Claude acceptance overused | Claude accepted the document under a narrow target | Review prompt was valid for substance slices | It did not certify thesis-level scope | Require new Claude target and explicit rejection of current artifact |

## Thesis-Level Quality Standard

The future monograph must be a 150-plus-page thesis-level industrial design
document. Page count is a floor, not a sufficient condition.

Minimum target:

```text
pages: >= 150 compiled pages
words: >= 55,000 reader-facing words
prose-dominant pages: >= 120
repetitive table or appendix credit: <= 20 pages toward the 150-page floor
major chapters: 14 to 18
proposal-depth packets: >= 25
failure-to-design translations: >= 60
worked scenarios: >= 40
case artifact integrations: >= 80
new or materially strengthened design requirements: >= 40
explicit non-claim/claim-boundary blocks: >= 25
negative design results or rejected alternatives: >= 15
```

The floor is blunt by design. A shorter document may be useful, but it must not
be called the thesis-level industrial design monograph.

## Non-Padding Rules

The following do not count toward the thesis-level substance floor unless they
also produce reader-facing argument:

- repeated acceptance matrices;
- raw artifact listings;
- pasted review logs;
- repeated non-claim boilerplate;
- repeated schema fields without explanation;
- page-filling tables with no design consequence;
- appendices that are not interpreted in body chapters;
- literature or case summaries with no mechanism, proposal, or gate.

Every counted page must contain at least one of:

- design argument;
- failure anatomy;
- mechanism specification;
- API/schema/state-machine proposal;
- worked operational scenario;
- tradeoff/rejected alternative;
- evaluation gate;
- claim-boundary implication;
- case-to-design translation;
- implementation roadmap with testable acceptance criteria.

## Required Corpus Integration

Before writing the monograph, create:

`docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_XX/corpus_disposition_ledger.md`

The ledger must review at least 200 artifacts or all relevant artifacts if
fewer are relevant. It must include, at minimum, these artifact families:

| Corpus family | Minimum reviewed | Minimum integrated into body | Purpose |
| --- | ---: | ---: | --- |
| AI-PostDoc process failure ledger | all major failures | 20 | Convert failures into design laws |
| AI-PostDoc remedy outcome ledger | all remedy statuses | 20 | Separate remedies that worked from remedies that only improved governance |
| Trial-1 experiment record and final pilot report | all major sections | 10 | Preserve the real case lesson |
| FullRealLifeCaseStudy source manifest and overview | all relevant source families | 8 | Ground evidence and witness roles |
| Research dossiers and proposition packets | at least 20 | 10 | Show local proposition vs parent-claim boundaries |
| Candidate `.mod` branch reports and scorecards | at least 25 | 8 | Design diagnostic implementation portfolio |
| Tool-design gap reports | all available | 8 | Convert blockers into MCP requirements |
| Existing industrial-design artifacts | all 2026-05-20 and 2026-05-21 artifacts | 10 | Explain old design-document failures |
| Review records and convergence reports | at least 20 | 8 | Define review-target router behavior |
| Thesis snapshot/synthesis failure audits | all available | 8 | Define quantitative dominance gates |

Concentration guard:

No single corpus family may supply more than 25 percent of the fulfilled
`integrate_now` rows counted toward the 80 integrated case artifacts. At least
six corpus families must contribute fulfilled body integrations. This prevents
the monograph from satisfying the integration floor by repeatedly mining the
easiest artifact family while omitting difficult but central lessons.

Disposition labels:

```text
integrate_now
reject_not_useful_this_round
defer_blocked
duplicate_or_superseded
disputed_needs_human_decision
```

Each `integrate_now` row must later map to a visible monograph-body delta:
paragraph, equation/proof/table, requirement, state machine, schema,
architecture section, scenario, rejected alternative, or evaluation gate.

## Proposal-Depth Packet Standard

Every major mechanism must have a proposal-depth packet. A packet contains:

```text
proposal_id:
mechanism_name:
objective:
case_failures_addressed:
old_behavior:
new_control_law:
state_model_or_schema:
API_or_artifact_contract:
worked_scenario:
counter_scenario_or_rejected_alternative:
tradeoffs:
failure_modes:
enforcement_gate:
replay_fixture_or_test:
integration_dependencies:
non_claims:
```

Minimum proposal packets for the monograph:

1. Objective-output contract manager.
2. Decision Kernel and game-tree planner.
3. Clear-blocker certificate system.
4. Stop-certificate controller.
5. Frontier/MCTS research scheduler.
6. Hypothesis-world ledger.
7. Witness reliability model.
8. Equation witness packet service.
9. Claim registry and support-status router.
10. Review-target router.
11. Reviewer availability/fallback state machine.
12. Artifact disposition ledger.
13. Artifact-to-chapter integrator.
14. Quantitative dominance gate.
15. Chapter-package admission gate.
16. Diagnostic `.mod` candidate portfolio.
17. Dynare branch scorecard and promotion blocker.
18. State/observation contract gate.
19. Data/likelihood readiness gate.
20. Tool-design requirement extractor.
21. Failure/remedy/outcome learning ledger.
22. Human-PI intervention policy.
23. Reset memo and run-manifest system.
24. Full-document substance review protocol.
25. Thesis-level industrial design monograph review protocol.

## Failure-To-Design Translation Coverage

The monograph must include at least 60 concrete translations. Each translation
must use:

```text
case_failure:
source_artifact_or_family:
old_agent_behavior:
why_old_checks_passed:
why_real_goal_failed:
design_requirement:
mechanism_or_policy:
worked_agent_scenario:
replay_fixture_or_gate:
monograph_chapter_location:
non_claim:
```

Required coverage categories:

- wrong objective function and local completion;
- review target drift;
- planning/reset cycles as false progress;
- blocked dossier as failed thesis gate;
- artifact compilation instead of chapter writing;
- short/managerial report mode;
- PDF build as proxy;
- page count and qualitative acceptance masking weak quantitative dominance;
- broad budgets too shallow;
- uncertainty treated as stop condition;
- human review requested before safe hypothesis testing;
- ground-truth confusion across paper/YAML/code/data/parser/diagnostic branch;
- diagnostic `.mod` absence and overpromotion;
- missing source witnesses;
- missing primitive derivations;
- data/likelihood overpromotion;
- tool-design lessons not extracted;
- failure notes not updated during execution;
- network/API reviewer fragility;
- stop-certificate discipline failure;
- corpus integration failure.

## Monograph Architecture

The future 150-plus-page document should not merely expand the ten current
chapters. It should be rebuilt as a monograph with four parts.

### Part I: Problem, Evidence, And Failure Theory

Target: 35-45 pages.

Chapters:

1. Product objective and reader contract.
2. Trial-1 BGS case narrative as design evidence.
3. Failure taxonomy of AI-PostDoc behavior.
4. Why governance succeeded while substance failed.

Required substance:

- full failure taxonomy;
- quantitative comparison of 2026-05-20 and 2026-05-21 artifacts;
- explanation of accepted-medium-brief failure;
- evidence-role theory.

### Part II: AI-PostDoc Control Law

Target: 35-45 pages.

Chapters:

5. Objective-output contract and Decision Kernel.
6. Game-tree planning, clear blockers, and stop certificates.
7. Frontier scheduler, hypothesis worlds, and node budgets.
8. Human intervention policy and reviewer availability.

Required substance:

- state machines;
- schemas;
- examples of correct and incorrect behavior;
- rejected alternatives;
- replay fixtures.

### Part III: Research Evidence And Implementation Design

Target: 45-55 pages.

Chapters:

9. Witness reliability and equation witness packets.
10. Claim registry and proof/derivation obligations.
11. Diagnostic implementation portfolio and `.mod` branch governance.
12. Data, observation, likelihood, and TFP readiness gates.
13. Tool-design requirement extraction across MCPs.

Required substance:

- detailed MCP-level proposals;
- artifact contracts;
- case-to-design translations from BGS artifacts;
- diagnostic branch portfolio examples;
- promotion blockers.

### Part IV: Authoring, Evaluation, And Rollout

Target: 35-45 pages.

Chapters:

14. Artifact-to-chapter integrator.
15. Thesis-level chapter package gates.
16. Quantitative dominance and corpus-integration gates.
17. Industrial rollout plan, risks, and staged implementation.
18. Non-claims and future research program.

Required substance:

- monograph-writing workflow;
- disposition ledger fulfillment audit;
- quantitative floors;
- review-loop protocols;
- implementation roadmap with tests.

## Execution Phases

This task creates the plan only. A later execution task must follow these
phases.

### Phase 0: New Decision Kernel

Create a new planning object for the actual monograph rewrite. The selected
path must not be "write 150 pages now" unless corpus inventory and prototypes
already pass.

### Phase 1: Corpus Inventory And Disposition

Create `corpus_disposition_ledger.md` with at least 200 reviewed artifacts or
all relevant artifacts if fewer. Claude must audit the ledger.

Gate: no monograph drafting beyond prototypes until the ledger is accepted.

### Phase 2: Thesis-Level Standard And Quantitative Gate

Create:

- `thesis_level_industrial_design_standard.md`;
- `quantitative_monograph_substance_gate.md`;
- replay fixtures that block the 36-page artifact and a 150-page padded
  table-heavy artifact.

Gate: the current 36-page artifact must fail the new gate.

### Phase 3: Proposal Packet Bank

Write at least 25 proposal-depth packets before full drafting.

Gate: Claude reviews the packet bank and blocks if packets are generic,
repetitive, missing APIs/schemas/state models, or lacking failure modes.

### Phase 4: Chapter Blueprint And Two Prototype Chapters

Write detailed chapter blueprints for all 14-18 chapters and two prototype
chapters:

- one control-law chapter;
- one evidence/implementation chapter.

Gate: both prototypes must pass thesis-level review. Slice acceptance does not
certify the full monograph.

### Phase 5: Full Monograph Draft

Write the full TeX/PDF in a new dated directory. The target is 150-plus pages
and 55k-plus words of prose-dominant material.

Gate: build success plus quantitative gate plus chapter audit.

### Phase 6: Fulfillment Audit

Create:

- `disposition_fulfillment_audit.md`;
- `proposal_packet_fulfillment_audit.md`;
- `failure_translation_fulfillment_audit.md`;
- `quantitative_substance_delta_gate.md`;
- `non_padding_audit.md`.

Gate: failed fulfillment blocks final review.

### Phase 7: Claude Critical Review Loop

Claude review target:

`thesis_level_ai_postdoc_industrial_design_monograph_review`

Loop until `ACCEPT` or max 5 rounds. Accept round 5 only if no major blocker
remains.

Major blockers:

- under 150 pages or under 55k reader-facing words without human override;
- table/repetition padding;
- fewer than 80 integrated case artifacts;
- fewer than 60 failure-to-design translations;
- fewer than 25 proposal-depth packets fulfilled in the body;
- missing quantitative dominance gate;
- failure to block the 36-page artifact under the new gate;
- unsupported BGS scientific claims;
- implementation/production/thesis-progress overclaim;
- review-target transfer.

### Phase 8: Final Reset Memo And Scoped Commit

Record commands, review rounds, gates, non-claims, next prompt, scoped commit,
and push.

## Claude Audit Prompt For This Plan

Use this prompt to review this plan:

```text
Review target class: thesis_level_industrial_design_repair_plan_review.

We are in /home/chakwong/python/DynareMCP. Critically review:
- docs/AIpostdoc/plans/ai_postdoc_industrial_design_thesis_level_repair_plan_2026-05-21.md
- docs/AIpostdoc/decision_kernel/validation_records/industrial_design_thesis_level_repair_plan_2026-05-21.json
- docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_21/final_convergence_report.md
- docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md
- docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md
- AGENTS.md

Return ACCEPT or BLOCK.

BLOCK if the plan would still allow the 36-page accepted 2026-05-21 design
brief to satisfy the new thesis-level target. BLOCK if it relies on page count
alone, repetitive tables, Claude acceptance under a weaker target, PDF build,
or governance prose as sufficient evidence. BLOCK if it lacks corpus
integration floors, proposal-depth requirements, failure-to-design translation
requirements, quantitative gates, or a future review loop. BLOCK if it permits
unsupported BGS scientific claims, implementation readiness, production
readiness, or thesis progress claims.

If accepting, state exactly why the current 36-page artifact would fail this
new target and what residual risks remain.
```

## Non-Claims

This plan does not rewrite the monograph. It does not claim BGS scientific
correctness, corrected model status, implementation readiness, production
readiness, thesis progress, or that the 36-page PDF is thesis-level. It only
defines the repair path and gates required before a future monograph rewrite
can be credible.
