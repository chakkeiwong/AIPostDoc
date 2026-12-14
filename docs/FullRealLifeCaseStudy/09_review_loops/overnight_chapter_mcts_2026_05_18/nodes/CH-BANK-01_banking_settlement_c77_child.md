# CH-BANK-01 Banking Settlement And C.77 Child Node

Date: 2026-05-18
Target class: `node_execution`
Objective class: `research_salvage`

## Controller Header

```text
node_id: CH-BANK-01
parent_id: ON-BANK-01
target_chapter: Banking and intermediary mechanism
chapter_completion_impact: sharpens C.75 settlement and C.77 asset-base worlds, but does not close
  full C.71/C.76 chapter requirements
chapter_package_requirements_advanced: competing worlds; local derivation; rejected weak world;
  implementation implications; child tests
chapter_package_requirements_missing: full C.71/C.76 term-by-term proof; source-level C.75
  settlement convention; C.77 source-runtime explanation
chapter_readiness_before: partial_blocked_c75_c77_worlds
chapter_readiness_after: partial_blocked_with_stronger_settlement_and_c77_child_queue
depth: 2
max_depth: 4
local_round_budget: 5
parent_chapter_gap: C.75 sign and C.77 asset-base branches remain central to banking chapter
selection_score: 15
rounds_used: 5
disposition: honest_admitted_local_with_expanded_settlement_and_source_runtime_children
```

## Round 1: Source Witnesses And Hypotheses

Primary witnesses:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/chapter_package_candidate.md`;
- `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/nodes/ON-BANK-01_banking_c75_c77.md`;
- `docs/FullRealLifeCaseStudy/04_proposition_packets/banking_c71_c75_c76_c77_proposition_packet.md`;
- diagnostic branches in the `.mod` portfolio.

Hypothesis worlds:

| World | Statement | Current decision |
| --- | --- | --- |
| `BANK-CH-W1-MINUS-C75-PAPER-C77` | primitive deposit-SDF sign and paper bank-held C.77 | dominant local survivor |
| `BANK-CH-W2-PLUS-C75-PAPER-C77` | positive sign rationalized by settlement convention | survives as source/notation review debt |
| `BANK-CH-W3-MINUS-C75-YAML-C77` | negative sign plus YAML aggregate C.77 alias/shortcut | survives as implementation branch |
| `BANK-CH-W4-PLUS-C75-YAML-C77` | positive sign plus aggregate C.77 | weak survivor with high burden |

## Round 2: Derivation And Diagnostics

C.75 local sign route:

```text
X_t R^d_t = 1
=> hat X_t + rd_t = 0
=> hat X_t = -rd_t
=> OM * hat X_t = -OM * rd_t
```

This supports the negative deposit-return contribution under the local log-deviation convention.
It does not prove a final paper typo because a settlement convention or source-layer explanation
could alter the mapping.

C.77 asset-base route:

Paper/new-banker entry uses bank-held lagged asset values:

```text
N^n_t = omega [Q_{t-1}K_{b,t-1} + Q^b_{t-1}B_{b,t-1}].
```

YAML uses aggregate asset deviations. The difference is not generically zero unless household and
bank holdings co-move under restrictive alias assumptions and QE residuals vanish. This keeps the
YAML branch alive as an implementation shortcut/source-generation candidate, not as an admitted
equivalence.

## Round 3: Provisional Disposition And Child Expansion

Admitted local subclaims:

1. The negative-sign C.75 world is primitive-dominant under the local deposit-SDF identity.
2. Paper bank-held C.77 and YAML aggregate C.77 are not generically equivalent.
3. Existing diagnostic `.mod` branches already represent the main banking worlds.

Rejected/weakened worlds:

- `BANK-CH-W4-PLUS-C75-YAML-C77` is weakened by compounded explanatory burden.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `CH-BANK-01a-SETTLEMENT-CONVENTION` | search paper/source notation for a convention that rationalizes positive C.75 |
| `CH-BANK-01b-C77-SOURCE-RUNTIME` | decide alias, shortcut, source-generation artifact, or bug candidate |
| `CH-BANK-01c-C71-C76-FULL-PROOF` | complete chapter-package proof obligations |

## Round 4: Chapter Integration And `.mod` Implications

Chapter status remains:

```text
partial_blocked_with_admitted_local_subclaims
```

`.mod` implications:

- no new diagnostic `.mod` candidate is needed; existing branches cover the worlds;
- `bgs-branch-iter03-a`, `bgs-branch-iter03-c`, `bgs-branch-iter02-b`, and
  `bgs-branch-iter07-b` remain diagnostic;
- no implementation-ready promotion is possible while settlement convention, C.77 source/runtime,
  full C.71/C.76 proof, steady state, and determinacy are open.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `node_execution`.

Expected review question:

> Did this node run five substantive rounds, sharpen C.75/C.77 worlds, avoid paper/code bug
> overclaims, and create the right chapter child nodes?

Backpropagation:

```text
chapter_readiness_before: partial_blocked_c75_c77_worlds
chapter_readiness_after: partial_blocked_with_stronger_settlement_and_c77_child_queue
remaining_gap: settlement convention, C.77 source-runtime, full C.71/C.76 proof
next_selected_child: CH-MODBADGE-01 or CH-CROSS-01 depending on controller score
```

Tool-design requirement:

```text
original_failure: branch worlds existed but source/settlement explanations were not forced deeper
attempted_remedy: split C.75 settlement and C.77 source-runtime into explicit child nodes
result_of_remedy: local subclaims sharpened without final typo/bug claim
remaining_failure: no automated source-TeX/runtime witness resolver
owner_mcp_or_skill: ResearchAssistant plus MathDevMCP source-layer bridge
schema_or_api_need: source_convention_hypothesis schema linking rendered witness, source text,
  primitive derivation, and implementation branch
motivating_case_artifact: ON-BANK-01_banking_c75_c77.md
proposed_acceptance_test: a paper-error/code-bug claim is blocked until all recorded
  source-convention worlds are tested or certified impossible
```
