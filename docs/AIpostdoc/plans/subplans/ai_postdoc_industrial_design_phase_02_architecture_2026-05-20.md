# Phase 2 Subplan: Method/Architecture And API Design

Program: `ai_postdoc_industrial_design_2026_05_20`
Target class: `phase_execution_review_architecture`

## Phase Question

What component architecture, API boundaries, artifact classes, and target-class
governance are required to implement the AI-PostDoc application without
repeating Trial-1 failure modes?

## Inputs

- Phase 1 requirements matrix.
- Existing AI-PostDoc design document.
- Tool proposal matrix.
- Thesis checkpoint protocol.

## Exact Outputs

- `component_api_matrix.md`
- `artifact_governance_matrix.md`
- phase execution log.

## Allowed Actions

- Design component responsibilities, inputs, outputs, and acceptance tests.
- Define artifact promotion and non-transferability rules.
- Use engineering inference where labeled as inference.

## Forbidden Actions

- Do not implement production MCP services.
- Do not claim proposed tools already exist.
- Do not collapse reviewer target classes.

## Baseline/Comparator

Baseline: role and tool lists in the first-cut design.

Comparator: buildable component/API matrix with owners, inputs, outputs,
states, failure modes, acceptance tests, and integration points.

## Evidence Contract

Question: can the requirements be turned into an executable architecture method
with explicit component contracts and artifact-state governance?

Primary criterion: every major component has owner, inputs, outputs, failure
mode, acceptance test, and integration point.

Vetoes: no artifact-state model, no target-class non-transferability, missing
component inputs/outputs, or no checkpoint integration.

Explanatory diagnostics: component count, acceptance-test coverage, artifact
class count, and unresolved API gaps.

What will not be concluded: that the components are implemented, or that an
architecture diagram alone proves system effectiveness.

Preserved artifact: `component_api_matrix.md`,
`artifact_governance_matrix.md`, `phase_02_execution_log.md`, and
`phase_02_claude_review_round_01.md`.

## Pass/Fail Criterion

Pass if a research-engineering team could identify what to build first and what
contracts the components must satisfy. Fail if the architecture remains a
conceptual list of agents and tools.

## Diagnostics That Can Veto

- No artifact-state model.
- No target-class non-transferability.
- No inputs/outputs for proposed components.
- No integration point for thesis-trajectory checkpointing.

## Explanatory Diagnostics

- Number of components with acceptance tests.
- Number of artifact classes with allowed and forbidden promotions.

## Artifact Locations

`docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/component_api_matrix.md`

`docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/artifact_governance_matrix.md`

## Claude Review Prompt

Review target class: `phase_execution_review_architecture`.
Review the architecture and artifact governance matrices. Reject if components
are vague, artifact classes can be falsely promoted, or APIs lack acceptance
tests.

## Stop/Continue Rule

Continue to Phase 3 only after architecture artifacts exist and review is
accepted or validly blocked. A review attempt must be recorded as
`phase_02_claude_review_round_01.md` or a later numbered round before stopping.
