# CH-CROSS-01 Cross-Package Synthesis Node

Date: 2026-05-18
Target class: `node_execution`
Objective class: `research_salvage`

## Controller Header

```text
node_id: CH-CROSS-01
parent_id: root
target_chapter: Cross-package synthesis and partial thesis artifact
chapter_completion_impact: maps accepted and blocked chapter packages into an honest Phase 10
  synthesis plan without stitching logs
chapter_package_requirements_advanced: claim-support map; accepted chapter inputs; blocked chapter
  docket; forbidden claims
chapter_package_requirements_missing: full thesis-grade monograph prose; final all-chapter acceptance
chapter_readiness_before: mixed accepted/blocked node dossiers
chapter_readiness_after: partial_synthesis_plan_ready_for_phase10
depth: 2
max_depth: 4
local_round_budget: 5
parent_chapter_gap: final synthesis needed chapter-package mapping rather than raw node stitching
selection_score: 15
rounds_used: 5
disposition: honest_admitted_phase10_partial_synthesis_plan
```

## Round 1: Inputs

Accepted or partial chapter inputs:

| Chapter area | Current status |
| --- | --- |
| Dynare diagnostic portfolio | accepted diagnostic chapter package |
| OBC/lower-bound math semantics | accepted mathematical-semantics chapter package, runtime blocked |
| TFP/readiness contract | accepted contract-only chapter package |
| Measurement/data | partial accepted, raw parity/likelihood blocked |
| Household | admitted local C.57/portfolio subclaims, parent blocked |
| Banking | admitted local C.75/C.77 subclaims, parent blocked |
| Real side | admitted local identities and child proof queue, parent blocked |
| Tool design | accepted chapter input as requirements ledger |

## Round 2: Claim-Support Map

| Claim family | Support status | Phase 10 integration |
| --- | --- | --- |
| diagnostic `.mod` portfolio exists | proved by filesystem and portfolio witnesses | main chapter |
| no implementation-ready `.mod` | proved by gate absence | main chapter plus forbidden claims |
| final CSV facts | proved by artifact check | data chapter |
| raw-source parity | blocked | blocked docket |
| OBC max/complementarity | proved by hand | OBC chapter |
| OBC runtime validation | blocked | blocked docket |
| C.57 non-equivalence | local proof and MathDevMCP equality check | household subchapter with review debt |
| C.75 negative sign | local primitive derivation | banking subchapter with settlement review debt |
| C.77 bank-held vs aggregate | local non-equivalence proof | banking subchapter with source/runtime review debt |
| production likelihood/TFP | blocked/rejected current claim | readiness chapter |

## Round 3: Provisional Disposition And Children

Admitted local subclaim:

- Phase 10 can assemble a `partial_thesis_candidate` that teaches the current frontier without
  claiming thesis grade.

Expanded child:

| Child node | Reason |
| --- | --- |
| `CH-PHASE10-01` | assemble the honest Phase 10 artifact |

## Round 4: Integration Rules

Phase 10 must not import raw logs or node dossiers as prose. It may use them as cited evidence and
must write a reader-facing synthesis with claim statuses.

Allowed label:

```text
partial_thesis_candidate
```

Forbidden label:

```text
thesis_grade_candidate
```

because household, banking, real-side, data/raw parity, steady-state, determinacy, OBC runtime, and
likelihood gates remain open.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `node_execution`.

Backpropagation:

```text
chapter_readiness_before: mixed accepted/blocked node dossiers
chapter_readiness_after: partial_synthesis_plan_ready_for_phase10
remaining_gap: final artifact review and future child nodes
```

Tool-design requirement:

```text
original_failure: previous Phase 10 assembled machine logs rather than chapter packages
attempted_remedy: cross-package node maps support statuses before synthesis
result_of_remedy: Phase 10 has a partial-thesis plan with forbidden claims
remaining_failure: full monograph prose still needs future author/critic rounds
owner_mcp_or_skill: cross-MCP orchestrator plus monograph-writing skill
schema_or_api_need: claim_support_map with source node, status, target chapter, and forbidden claim
motivating_case_artifact: CH-CROSS-01_cross_package_synthesis.md
proposed_acceptance_test: final artifact review fails if any claim lacks proved/cited/diagnostic/
  conjecture/review_debt/blocked status
```
