# CH-TOOL-01 Tool-Design Requirement Ledger

Date: 2026-05-18
Target class: `node_execution`
Objective class: `tool_design`

## Controller Header

```text
node_id: CH-TOOL-01
parent_id: CH-DYN-01
target_chapter: Tool-design lessons and MCP requirements
chapter_completion_impact: converts recurring failures into executable owner/schema/test records
chapter_package_requirements_advanced: original failures; attempted remedies; remaining failures;
  owner MCP/skill; schema/API need; acceptance tests
chapter_package_requirements_missing: actual MCP implementation
chapter_readiness_before: partial_tool_lessons_without_complete_executable_schema
chapter_readiness_after: tool_design_requirement_ledger_accepted_as_chapter_input
depth: 3
max_depth: 4
local_round_budget: 5
parent_chapter_gap: tool gaps were recorded but needed executable owner/schema/test form
selection_score: 13
rounds_used: 5
disposition: honest_admitted_tool_design_chapter_input
```

## Round 1: Failure Inventory

Observed failures:

1. Node completion did not force chapter completion.
2. Diagnostic `.mod` files were useful but lacked promotion-badge schema.
3. OBC semantics mixed mathematical max, complementarity, product-zero, source placeholder, and
   runtime validation.
4. Data semantics mixed final CSV facts, static script witnesses, raw-source parity, observable
   subset, covariance, and likelihood readiness.
5. Standard DSGE derivations remained broad blockers rather than template-driven proof packets.
6. Source/notation worlds such as C.57 and C.75 were difficult to discharge automatically.

## Round 2: Requirement Records

| Requirement | owner_mcp_or_skill | schema_or_api_need | proposed_acceptance_test |
| --- | --- | --- | --- |
| Chapter-completion controller | cross-MCP orchestrator | `chapter_frontier_node` with readiness before/after and child gaps | cannot close node without chapter-readiness delta |
| `.mod` badge gate | DynareMCP | `mod_candidate_badges` | cannot label implementation-ready while required badge blocked/failed/not attempted |
| Typed OBC contract | DynareMCP + MathDevMCP | `typed_obc_contract` | product-zero-only rejected unless inequalities are present |
| Data contract | future DataMCP | `data_contract` with final/static/raw/covariance/readiness layers | likelihood readiness blocked unless all required fields pass |
| DSGE derivation templates | MathDevMCP skill | `primitive_derivation_template` | emits proof packet or missing-assumption certificate |
| Source/notation discharge | ResearchAssistant + MathDevMCP | `notation_world_discharge` | typo/error claim blocked until notation/source worlds are rejected/certified unavailable |

## Round 3: Provisional Disposition And Children

Admitted local subclaims:

- The tool chapter can now cite executable requirements rather than prose lessons.
- Requirements are tied to observed BGS artifacts.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `TOOL-CHILD-01-SCHEMA-PROTOTYPES` | define JSON schemas for frontier nodes, badges, data contracts |
| `TOOL-CHILD-02-MCP-ACCEPTANCE-TESTS` | turn proposed acceptance tests into runnable fixture tests |

## Round 4: Chapter Integration

Chapter status:

```text
tool_design_requirement_ledger_accepted_as_chapter_input
```

This is not implementation. It is a design requirement ledger for future MCP work.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `node_execution`.

Backpropagation:

```text
chapter_readiness_before: partial_tool_lessons_without_complete_executable_schema
chapter_readiness_after: tool_design_requirement_ledger_accepted_as_chapter_input
remaining_gap: actual MCP/schema implementation
```

Tool-design requirement:

```text
original_failure: tool gaps were recorded in prose
attempted_remedy: convert gaps into owner/schema/test table
result_of_remedy: tool-design chapter can consume executable requirements
remaining_failure: no implementation in this governance-limited run
owner_mcp_or_skill: cross-MCP orchestrator
schema_or_api_need: requirement_ledger schema
motivating_case_artifact: this run's node reports
proposed_acceptance_test: every new failure record missing owner/schema/test fails Phase 9/10 audit
```
