# CH-MODBADGE-01 Diagnostic `.mod` Promotion Badge Ledger

Date: 2026-05-18
Target class: `mod_candidate_promotion`
Objective class: `tool_design` and `research_salvage`

## Controller Header

```text
node_id: CH-MODBADGE-01
parent_id: CH-DYN-01
target_chapter: Dynare diagnostic portfolio and promotion ladder
chapter_completion_impact: instantiates branch promotion badges required by post-overnight
  governance
chapter_package_requirements_advanced: badge table; claim limits; child work packages
chapter_package_requirements_missing: actual steady-state, determinacy, OBC runtime, data binding,
  and likelihood diagnostics
chapter_readiness_before: portfolio chapter accepted but promotion badges not instantiated
chapter_readiness_after: badge ledger instantiated; no branch promoted
depth: 3
max_depth: 4
local_round_budget: 5
parent_chapter_gap: implementation-relevant branches needed explicit badge statuses
selection_score: 16
rounds_used: 5
disposition: mod_candidate_promotion_rejected_for_all_current_candidates_with_child_gates
```

## Round 1: Candidate Set

Leading candidates from the portfolio:

| Candidate | Current role |
| --- | --- |
| `bgs-branch-iter07-b` | broadest source-backed diagnostic branch |
| `bgs-branch-iter05-a` | financial/QE closure slice |
| `bgs-branch-iter03-a` | banking sign/asset-base branch |
| `bgs-branch-iter09-obc-*` | OBC semantic fixtures |
| `bgs-branch-iter06-c` | real-side frontier |

## Round 2: Badge Ledger

| Candidate | parse | count | timing | residual | steady_state | determinacy | OBC_runtime | data_contract | likelihood_readiness | Promotion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `iter07-b` | pass/static | pass/source count | pass/static | blocked/unsupported | blocked | blocked | blocked | blocked | blocked | diagnostic only |
| `iter05-a` | pass/static | partial | pass/static | blocked/unsupported | blocked | blocked | not_applicable_or_blocked | blocked | blocked | diagnostic only |
| `iter03-a` | pass/static | partial | pass/static | blocked/unsupported | blocked | blocked | blocked_if_policy_connected | blocked | blocked | diagnostic only |
| `iter09-obc-max` | partial/fail-closed literal max | not_applicable fixture | pass/static | fail_closed/unsupported max | not_applicable | not_applicable | blocked | not_applicable | not_applicable | OBC fixture only |
| `iter09-obc-product` | pass/static | not_applicable fixture | pass/static | pass arithmetic but semantically incomplete | not_applicable | not_applicable | fail_semantics_without_inequalities | not_applicable | not_applicable | diagnostic counterexample |
| `iter09-obc-placeholder` | pass/static | not_applicable fixture | pass/interior only | pass interior, fail constrained standalone | not_applicable | not_applicable | blocked runtime | not_applicable | not_applicable | source placeholder fixture |
| `iter06-c` | pass/static | partial | pass/static | blocked/unsupported | blocked | blocked | blocked_if_policy_connected | blocked | blocked | diagnostic only |

Badge statuses use the post-overnight vocabulary: `pass`, `fail`, `blocked`,
`not_applicable`, or `not_attempted`, with local qualifiers when the evidence is static only.

## Round 3: Promotion Decisions And Child Work

No candidate is promoted to `implementation_ready_candidate`.

Required badges for promotion are explicit and conjunctive: parse, count, timing, residual,
steady_state, determinacy, OBC_runtime when applicable, data_contract, and likelihood_readiness
must each be either `pass` or `not_applicable` with justification before any candidate can be
promoted.

Child gates:

| Child gate | Applies to | Reason |
| --- | --- | --- |
| steady-state assumption packet | `iter07-b`, `iter05-a`, `iter03-a`, `iter06-c` | no admitted branch steady state |
| determinacy packet | dynamic candidates after steady state | no solution/determinacy evidence |
| typed OBC runtime | OBC fixtures and policy-connected branches | source placeholder/runtime semantics unvalidated |
| data binding | all empirical branches | no state-observable binding |
| likelihood readiness | all empirical branches | no reference likelihood target |

## Round 4: Chapter Integration

The badge ledger strengthens the Dynare portfolio chapter by showing exactly why the portfolio is
valuable but unpromoted. It also prevents local artifact completion from becoming implementation
readiness.

No new `.mod` candidate is created. No-mod certificate is not applicable because candidate worlds
already exist.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `mod_candidate_promotion`.

Backpropagation:

```text
chapter_readiness_before: portfolio chapter accepted but promotion badges not instantiated
chapter_readiness_after: badge ledger instantiated; no branch promoted
remaining_gap: actual gate execution
```

Tool-design requirement:

```text
original_failure: branch ranking lacked machine-enforced promotion badges
attempted_remedy: manual badge ledger for leading candidates
result_of_remedy: implementation-ready promotion rejected for all current branches with exact gates
remaining_failure: badges remain manual and need DynareMCP schema/runtime support
owner_mcp_or_skill: DynareMCP
schema_or_api_need: mod_candidate_badges with status, evidence_path, claim_limit, child_node
motivating_case_artifact: CH-MODBADGE-01_mod_promotion_badge_ledger.md
proposed_acceptance_test: tool refuses implementation_ready_candidate when any required badge is
  blocked, failed, or not_attempted without not_applicable justification
```
