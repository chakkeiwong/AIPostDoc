# Node Report: CH-TOOL-ORCH-01

Node: `CH-TOOL-ORCH-01`
Primary family: Tool design and AI-postdoc orchestration
Target chapter: Tool-design lessons and next MCP requirements
Target class: `node_execution`
Disposition: `admitted_tool_requirement_package`

## Research Question

What tool requirements follow from the UCB100 thin-synthesis failure and the UCB150 corrected
valid-tick execution?

## Source Witnesses

1. The UCB100 stop certificate counted `20 selected nodes * local_round_budget 5`.
2. The revised governance defines valid ticks as artifact-producing research actions.
3. The current UCB150 run writes a `valid_tick_ledger` and invalid-attempt logic.
4. MathDevMCP live checks exposed assumption-substitution limitations.
5. Diagnostic `.mod` portfolio work requires badge schemas.

## Artifact Deltas

### TOOL-DELTA-01: Valid Tick Ledger Schema

The orchestrator needs a `valid_tick_ledger` schema with hard-required fields:
`tick_id`, `selected_node`, `primary_node`, `artifact_created_or_updated`, `artifact_type`,
`new_evidence_or_derivation`, `claim_status_change`, `chapter_readiness_delta`,
`mod_badge_delta`, `hypothesis_world_delta`, `tool_requirement_delta`, `why_this_tick_counts`, and
`critic_review_target`.

### TOOL-DELTA-02: Nonempty Delta Validator

The ledger validator must reject any counted row where all six research-delta fields are empty. This
is the direct mechanical fix for the UCB100 tick-accounting failure.

### TOOL-DELTA-03: Artifact Path Existence Validator

The ledger validator must check that `artifact_created_or_updated` points to an existing path and,
when possible, a section anchor. A tick that cites a nonexistent artifact cannot count.

### TOOL-DELTA-04: Substantive Review Target

Claude or any critic review for serious-run completion must include `substantive_research_progress`.
Honest label acceptance is useful but insufficient.

### TOOL-DELTA-05: Depth-Before-Width Controller

A serious 150-tick run should choose a small number of primary nodes and spend budget deeply. The
controller should require a breadth certificate before adding more than the declared primary-node
budget.

### TOOL-DELTA-06: Frontier Scorecard Validator

The orchestrator needs machine-readable UCB scorecards with one-sentence numeric justifications,
visit counts, exploration bonus, concentration share, and forced exploration-pick accounting.

### TOOL-DELTA-07: `.mod` Badge Schema

DynareMCP should expose badge statuses for parse, count, timing, residual, steady state,
determinacy, OBC runtime, data contract, and likelihood readiness. Each badge should be `pass`,
`fail`, `blocked`, `not_applicable`, or `not_attempted`, with evidence path and claim limit.

### TOOL-DELTA-08: Typed OBC Inspector

DynareMCP and MathDevMCP need a shared typed OBC schema: constrained variable, shadow policy object,
bound object, inequalities, equality/complementarity condition, runtime interpretation, and source
witness lines.

### TOOL-DELTA-09: Assumption Rewrite In MathDevMCP

MathDevMCP should support simple substitution assumptions like `r=xbar`, `r=rn`, and nonzero
conditions like `gamma != 0`. The current inability to encode or apply these assumptions turns
basic algebra into inconclusive diagnostics.

### TOOL-DELTA-10: Chapter Package Gate Validator

A chapter package validator should reject chapters that lack model background, notation,
assumptions, derivations/propositions, witness citations, competing worlds, rejected worlds,
implementation implications, and next tests.

### TOOL-DELTA-11: Review Target Non-Transfer Validator

The orchestrator should prevent `node_execution_ACCEPT` from being recorded as
`chapter_package_ACCEPT`, and prevent `chapter_package_ACCEPT` from becoming
`final_thesis_artifact_ACCEPT`.

### TOOL-DELTA-12: Stop Certificate Frontier Proof

The stop certificate schema should enumerate every open frontier node, child node, disposition
proof, citation lines, and `.mod` requirement. A generic "frontier remains open" statement is not
enough.

### TOOL-DELTA-13: Thin Synthesis Detector

A detector should compute the ratio of valid artifact-producing ticks to narrative/controller rows.
If the ratio is too low, the run should be automatically demoted to `thin_synthesis_batch`.

### TOOL-DELTA-14: Claim Registry Diff

Each run should output a claim-registry diff showing which claims were admitted, demoted, rejected,
or requeued. This prevents prose from hiding unchanged claims.

### TOOL-DELTA-15: Candidate World Ledger

The orchestrator should maintain explicit candidate worlds for hidden assumptions rather than
terminal blockers. Each world needs assumptions, included/excluded equations, evidence, diagnostics,
pros/cons, and next tests.

## Tool Requirement Ledger Rows

| Requirement | Owner | Proposed acceptance test |
| --- | --- | --- |
| `valid_tick_ledger` | cross-MCP orchestrator | reject `20 nodes * 5 summaries = 100` without 100 valid rows |
| `frontier_scorecard` | cross-MCP orchestrator | reject missing numeric justifications or concentration-cap violations |
| `mod_badge_schema` | DynareMCP | reject implementation-ready label when any required badge is blocked |
| `typed_obc_contract` | DynareMCP + MathDevMCP | reject product-zero OBC claims without inequalities/runtime semantics |
| `assumption_rewrite_contract` | MathDevMCP | simplify product-zero checks under explicit equality assumptions |
| `chapter_package_gate` | ResearchAssistant + orchestrator | reject log-bundle chapters missing derivation/proof/citation package |

## Claim Status Changes

- Tool-design chapter gains an executable schema/testing agenda.
- The UCB100 failure is converted into a validator requirement rather than another prose warning.
- This node is accepted as a tool-design package, not as research completion for BGS economics.

