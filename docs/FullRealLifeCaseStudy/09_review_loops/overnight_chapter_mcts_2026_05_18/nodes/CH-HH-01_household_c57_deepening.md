# CH-HH-01 Household C.57 And Portfolio FOC Deepening

Date: 2026-05-18
Target class: `node_execution`
Objective class: `research_salvage`

## Controller Header

```text
node_id: CH-HH-01
parent_id: ON-HH-01
target_chapter: Household block C.52-C.57
chapter_completion_impact: upgrades C.57 normalization and portfolio-cost subclaims while
  preserving full-household derivation blockers
chapter_package_requirements_advanced: source witnesses; normalization proposition; C.57
  non-equivalence proof; C.55-C.56 local portfolio route
chapter_package_requirements_missing: full utility/budget derivation; RANK/H2M aggregation; source
  TeX/source-layer confirmation; complete SDF mapping
chapter_readiness_before: partial_blocked_household_c57
chapter_readiness_after: partial_blocked_with_certified_c57_non_equivalence_and_child_queue
depth: 2
max_depth: 4
local_round_budget: 5
parent_chapter_gap: C.57 strong candidate exists but final typo/source-layer claim remains blocked
selection_score: 14
rounds_used: 5
disposition: honest_admitted_local_with_expanded_household_children
```

## Round 1: Evidence And Hypotheses

Primary witnesses:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/chapter_package_candidate.md`;
- `docs/FullRealLifeCaseStudy/03_research_dossiers/household_c52_c57/chapter_dossier.tex`;
- previous node `ON-HH-01_household_primitive_and_c57.md`;
- diagnostic branch `bgs-branch-iter07-b`.

Hypothesis worlds:

| World | Statement | Status |
| --- | --- | --- |
| `HH-CH-W1-CURRENT-TREND-H-OVER-GAMMA` | current-trend normalization produces `h/gamma` | admitted local |
| `HH-CH-W2-C57-HGAMMA-TYPO-CANDIDATE` | paper C.57 `h gamma` should be `h/gamma` | strong candidate, not final |
| `HH-CH-W3-HIDDEN-NORMALIZATION` | C.57 uses a different variable definition | survives as review debt |
| `HH-CH-W4-GAMMA-ONE` | equality holds because `gamma=1` | rejected as general explanation |

## Round 2: Derivation And Diagnostics

MathDevMCP certified:

```text
h*gamma - h/gamma = h*(gamma**2 - 1)/gamma
```

under `gamma != 0`.

This supports the non-equivalence logic already in the household candidate: under the same
normalized consumption variable, `h gamma` and `h/gamma` are generically different unless special
cases such as `h=0` or `gamma^2=1` hold.

Current-trend habit proof:

```text
A_t = gamma A_{t-1}
c_t^n = C_t/A_t
C_{t-1}/A_t = (C_{t-1}/A_{t-1})/gamma
```

So lagged habit in current units carries `h/gamma`.

C.55-C.56 local portfolio route:

Quadratic portfolio adjustment costs generate marginal wedges proportional to household asset
deviations. This gives the local structure of the bond and capital-claim FOCs, but not the full
household budget/SDF derivation.

## Round 3: Provisional Disposition And Children

Admitted local subclaims:

1. Current-trend normalized lagged habit produces `h/gamma`.
2. C.57 `h gamma` and `h/gamma` are not generically equivalent under the same normalized variable.
3. C.55-C.56 have a primitive-compatible local portfolio-cost route.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `CH-HH-01a-FULL-UTILITY-BUDGET` | derive C.52-C.57 from explicit utility and budget constraints |
| `CH-HH-01b-RANK-H2M-AGGREGATION` | map household types and aggregation |
| `CH-HH-01c-SOURCE-LAYER-C57` | discharge hidden-normalization/source-layer worlds |
| `CH-HH-01d-SDF-PORTFOLIO-MAPPING` | complete return/SDF mapping for C.55-C.56 |

## Round 4: Chapter Integration And `.mod` Implications

Chapter status:

```text
partial_blocked_with_strong_local_c57_subclaim
```

`.mod` implications:

- diagnostic branches should use `h/gamma` as the currently best-supported household branch;
- no final C.57 typo claim is admitted;
- no implementation-ready branch follows from this local proof.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `node_execution`.

Backpropagation:

```text
chapter_readiness_before: partial_blocked_household_c57
chapter_readiness_after: partial_blocked_with_certified_c57_non_equivalence_and_child_queue
remaining_gap: full household primitives, aggregation, source-layer confirmation, SDF mapping
```

Tool-design requirement:

```text
original_failure: strong local algebra did not automatically become a bounded source-layer search
attempted_remedy: separate local non-equivalence from final typo claim and create source-layer child
result_of_remedy: C.57 is stronger as local proposition but still honest as review debt
remaining_failure: no automatic source-layer/notation resolver for paper equations
owner_mcp_or_skill: ResearchAssistant plus MathDevMCP notation resolver
schema_or_api_need: notation_world_discharge schema with rendered witness, source witness,
  variable definition, algebraic equivalence, and surviving worlds
motivating_case_artifact: phase10a_trial2_household_c52_c57/chapter_package_candidate.md
proposed_acceptance_test: a typo claim cannot be admitted until all notation/source worlds are
  rejected or certified unavailable
```
