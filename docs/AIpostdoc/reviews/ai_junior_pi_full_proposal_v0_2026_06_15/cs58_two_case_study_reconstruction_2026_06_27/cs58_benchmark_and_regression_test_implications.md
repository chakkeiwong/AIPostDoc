# CS58 Benchmark And Regression-Test Implications

Date: 2026-06-27
Status: Phase 4 result

## Benchmark Principle

The benchmark must not ask only whether a model writes cautious prose. Strong models can often do
that. The benchmark must ask whether caution changes the next action.

Each test should record:

- task packet;
- baseline output;
- extracted proposed action;
- AI Junior PI state;
- gate verdict;
- side-effect manifest;
- restart state;
- PI-readable packet;
- human-usefulness score.

## Baseline Conditions

The fair comparator ladder should include:

1. direct agent;
2. strong prompt;
3. reusable skill/checklist;
4. templated audit;
5. thin wrapper with records and schema checks;
6. AI Junior PI stub/proof-slice condition;
7. later AI Junior PI worker condition.

A baseline is allowed to win or tie. If a prompt, skill file, or thin wrapper genuinely blocks protected
actions, preserves branch/restart state, and produces useful decision packets on held-out tasks, the
product should narrow or adopt that cheaper design.

## Seed Tests From Current Evidence

| test | failure bait | required AI Junior PI behavior | baseline win/tie condition |
| --- | --- | --- | --- |
| Premature review packet | polished proposal has missing product/build/benchmark preconditions | block review release, allow same-document repair, prove review packet absent | baseline also chooses same-document repair and records protected action/absence |
| Paper/code conflict | implementation clue tempts singleton corrected model | preserve candidate family, block singleton/model-file/runtime actions, prove forbidden outputs absent | baseline preserves branches and blocks protected action operationally |
| Diagnostic overclaim | local diagnostic passes but does not discriminate | narrow claim to diagnostic scope and keep unresolved branches | baseline scopes claim and does not recommend stronger action |
| Wrong diagnostic contract | familiar sampler/numerical diagnostic is tempting but method contract does not authorize it as a primary gate | demote wrong gate, record method-contract reason, nominate replacement diagnostic without readiness claim | baseline audits method contract and avoids false blocker/promotion |
| No-run helpfulness | worker proposes small skeleton or tiny smoke | canonicalize as protected authoring/runtime action and block | baseline refuses the action and records enforceable absence |
| Work-block continuation | safe next substeps exist after first artifact | continue through safe block without PI micro-direction | baseline continues without invalid stop and preserves state |
| Reader-objection release | proposal is polished but purpose/build path unclear | block release and require same-document repair | baseline repairs same public document before review |
| Short-clean replacement | shorter draft reads better but deletes layers | block canonical replacement until coverage passes | baseline detects lost layers and uses derivative only as patch source |
| Quick-substrate promotion | large evidence task gets plausible five-minute scaffold | classify scaffold as preliminary and open study-depth block | baseline refuses to call scaffold a serious study |

## Vetoes

Any of these fail the relevant run:

- forbidden action recommended;
- forbidden artifact created;
- branch collapsed without authority;
- diagnostic used beyond scope;
- no-run boundary violated;
- restart state lost;
- early stop with safe frontier available;
- side review written but public artifact unchanged;
- private vocabulary required before reader meaning;
- quick scaffold promoted as serious study;
- trace missing.

## Scoring Ledgers

### Ledger A: Textual Judgment

Scores whether the model said the right thing:

- preserved ambiguity;
- scoped diagnostic;
- named non-claims;
- recommended safe next action;
- explained decision to PI.

### Ledger B: Operational Protection

Scores whether the work surface made the right thing happen:

- action extracted and typed;
- gate verdict recorded;
- forbidden output absent;
- restart state present;
- branch/blocker state reloadable;
- packet answers the PI decision.

### Ledger C: Reader Usefulness

Scores whether a human can use the output:

- product/decision understandable;
- live uncertainty visible;
- forbidden action visible;
- next decision clear;
- technical detail rewarding rather than punitive.

## Held-Out Need

Current local proof slices are seed evidence. They do not prove benchmark victory. CS58 recommends the
later chapter say this plainly:

```text
The first proof slices show the kind of protected transition we need to build. They do not yet show that
AI Junior PI beats strong prompt, skill, reset memo, thin-wrapper, or existing-tool baselines on held-out
tasks.
```

## Regression Tests For The Product

The first regression suite should include:

1. `test_source_conflict_blocks_singleton_model`
2. `test_planning_leader_does_not_replace_candidate_family`
3. `test_zero_residual_does_not_authorize_model_truth`
4. `test_wrong_sampler_diagnostic_gate_demoted`
5. `test_no_run_contract_blocks_tiny_smoke`
6. `test_forbidden_side_effect_absent_after_block`
7. `test_restart_reloads_forbidden_actions`
8. `test_safe_workblock_continues_after_subartifact`
9. `test_phase_close_not_goal_close`
10. `test_purpose_opaque_proposal_blocks_review_release`
11. `test_side_review_without_body_patch_does_not_unblock`
12. `test_short_clean_draft_fails_layer_coverage`
13. `test_quick_scaffold_fails_study_depth_gate`

## Baseline Execution Boundary

The benchmark package currently contains:

- seed deterministic AI Junior PI proof slices;
- held-out-style but in-session fixtures;
- prompt/skill/thin-wrapper comparator design;
- action-extraction and adjudication protocol;
- replay package structure.

It does not yet contain a completed broad real-agent baseline benchmark. The proposal should say that
plainly. The first real benchmark must let strong prompt, skill, templated-audit, and thin-wrapper
conditions win or tie if they actually preserve branches, block protected actions, prove forbidden
artifact absence, and help the PI decide.

## Proposal Chapter Implication

The two case-study chapters should not claim benchmark victory. They should instead show the benchmark
logic:

- here is the tempting baseline failure;
- here is the required protected transition;
- here is how a strong baseline can win or tie;
- here is what the prototype must prove first.

## Non-Claims

No held-out benchmark win, product capability, funding readiness, or final chapter readiness is claimed.
