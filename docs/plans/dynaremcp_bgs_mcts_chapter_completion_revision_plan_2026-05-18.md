# BGS MCTS Chapter-Completion Governance Revision Plan

Date: 2026-05-18
Review role: `modification_plan`
Target class: `revision_plan_governance`
Scope: governance-only revision after `overnight_mcts_2026_05_18`

## Objective

Revise the BGS AI-postdoc master program and subplans so the next run cannot mistake honest
node-level MCTS execution for chapter-level or thesis-level success.

The prior overnight run succeeded under `node_execution` governance. It still left the higher
research objective incomplete:

- node dossiers were completed, but chapter packages were not forced to acceptance;
- safe child nodes were expanded, but recursive depth pressure stopped after the declared six-node
  budget;
- Claude's `ACCEPT` reviewed role-scoped execution, not thesis-grade research;
- diagnostic `.mod` branches were ranked, but steady-state/determinacy/OBC/data gates were not
  converted into mandatory promotion work packages;
- tool gaps were recorded, but not uniformly converted into executable MCP requirements.

## Files Expected To Change

| File | Role | Planned change |
| --- | --- | --- |
| `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md` | `execution_plan` | Add chapter-completion controller, target-class review law, and tool-design harvesting law |
| `docs/plans/dynaremcp_bgs_real_test_phase_4_corrected_annotated_model_spec_2026-05-14.md` | `execution_plan` | Tie branch/spec nodes to chapter-package readiness and recursive child-depth handoff |
| `docs/plans/dynaremcp_bgs_real_test_phase_5_dynare_prototype_2026-05-14.md` | `execution_plan` | Convert `.mod` diagnostics into promotion-gate work packages and chapter implications |
| `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md` | `execution_plan` | Require process records to track chapter-readiness backpropagation and tool requirements |
| `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md` | `execution_plan` | Add primary chapter-completion controller and target-class review law |
| `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md` | `final_review_plan` | Prevent final artifact assembly from treating node acceptance as chapter/thesis acceptance |
| `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md` | `final_review_plan` | Add canonical chapter-completion, target-class, and tool-harvesting laws |
| `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md` | `final_review_plan` | Require monograph inputs to be accepted chapter packages or precisely blocked chapter packages |
| `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md` | `audit_plan` | Add audit checks for chapter-completion controller and target-class cross-promotion |
| `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md` | `learning_note` | Record the overnight failure mode |
| `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md` | `learning_note` | Record proposed remedy and expected outcome metric |

Review records will be written under:

```text
docs/plans/reviews/bgs_mcts_chapter_completion_revision_2026_05_18/
```

## Required New Governance

### 1. Chapter Completion Controller

The MCTS controller must optimize for chapter package completion, not node completion.

Each research node must include:

```text
target_chapter:
chapter_completion_impact:
chapter_package_requirements_advanced:
chapter_package_requirements_missing:
chapter_readiness_before:
chapter_readiness_after:
```

Node backpropagation must update chapter readiness. A node can be locally accepted while the
chapter remains blocked. In that case, high-value safe child nodes inherit a local three-round
budget and are selected recursively until chapter package acceptance, declared max depth, true
veto, or safe frontier exhaustion.

### 2. Recursive Child-Node Depth Rule

Safe high-value child nodes do not merely appear in a "next prompt." They must be enqueued with:

```text
depth:
max_depth:
local_round_budget: 3
parent_chapter_gap:
selection_score:
```

The controller may stop after a bounded run only with a stop certificate stating:

- budget exhausted at which depth;
- chapter gaps still open;
- why remaining child nodes were not selected in this run;
- whether the next run is justified.

### 3. Chapter Package As Primary Artifact

A node dossier is not a chapter package. A chapter package must include:

- model background and economic mechanism;
- notation, timing, unit, and normalization table;
- primitive assumptions;
- equation inventory and status table;
- derivations and proposition/proof packet;
- source/witness citations;
- competing worlds;
- rejected worlds and rejection tests;
- surviving worlds and limitations;
- implementation implications;
- `.mod` candidate implications and promotion-gate status where relevant;
- next tests;
- critic review scoped to `chapter_package`.

### 4. Target-Class Review Law

Claude or any critic must review under exactly one target class:

- `plan_governance`;
- `node_execution`;
- `chapter_package`;
- `mod_candidate_promotion`;
- `final_thesis_artifact`.

Acceptance of one target class cannot certify another:

```text
node_execution_ACCEPT != chapter_package_ACCEPT
chapter_package_ACCEPT != final_thesis_artifact_ACCEPT
mod_candidate_promotion_ACCEPT != thesis_grade_ACCEPT
```

`ACCEPT with limitations` triggers continued research unless the declared target class is
explicitly limited and the artifact label reflects that limit.

### 5. `.mod` Candidate Promotion Gates

Diagnostic `.mod` candidates remain allowed before final correctness. Promotion requires badge
status:

```text
parse
count
timing
residual
steady_state
determinacy
OBC_runtime
data_contract
likelihood_readiness
```

Each badge must be `pass`, `fail`, `blocked`, `not_applicable`, or `not_attempted`, with evidence
path and claim limit.

### 6. No-Mod Certificate Rule

A no-mod certificate is allowed only when no honest diagnostic candidate world is sufficiently
specified. It must list missing equations, closures, assumptions, normalizations, data/measurement
objects, and the child nodes needed to make a diagnostic candidate possible.

### 7. Tool-Design Harvesting Law

Every failure must become a tool-design record:

```text
original_failure:
attempted_remedy:
result_of_remedy:
remaining_failure:
owner_mcp_or_skill:
schema_or_api_need:
motivating_case_artifact:
proposed_acceptance_test:
```

Tool gaps cannot remain only as prose recommendations.

## Patch Strategy

1. Add canonical law to thesis governance first.
2. Add inherited chapter-completion law to master program.
3. Patch Phase 10a as the primary execution controller.
4. Patch Phase 10 and monograph plan to consume only accepted or precisely blocked chapter
   packages and to reject target-class cross-promotion.
5. Patch Phase 5 `.mod` governance with promotion badges.
6. Patch Phase 4 and Phase 9 to feed chapter readiness and tool-design records.
7. Patch the consistency audit to enforce the new requirements.
8. Patch learning ledgers with the observed overnight failure and remedy.

## Acceptance Criteria

Claude plan review must accept that this plan:

- identifies the correct failure mode;
- modifies governing files rather than research artifacts;
- prevents node completion from substituting for chapter completion;
- prevents role-scoped acceptance from masquerading as thesis acceptance;
- keeps `.mod` candidate creation diagnostic but promotion gated;
- converts tool gaps into executable requirements;
- preserves role-scoped review law without recursive self-governance drift.

Final Claude review must inspect the modified files and reject if:

- node completion can still be treated as chapter completion;
- chapter packages are optional before final synthesis;
- target-class acceptance can promote across levels;
- blocked status can occur without attempted research or a valid stop certificate;
- `.mod` existence can imply implementation readiness;
- tool gaps can remain unowned prose;
- Phase 10 can stitch logs/node dossiers into final prose without chapter packages.
