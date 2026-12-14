# BGS AI-Postdoc MCTS-Style Governance Revision Plan

Date: 2026-05-18
Target class: `plan_governance`
Scope: governance and planning revision only; no new BGS research, no monograph regeneration, no
source-code edits, no pydsge/runtime execution, no commit/push.

Review role: `modification_plan`.

This file is a `modification_plan` under the canonical review-role law in
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It specifies intended governance changes, acceptance criteria, and review scope. It is not itself a
BGS research-tree execution plan and must not be recursively reviewed as a selected research node.
Claude has hard veto power over whether this plan correctly modifies execution/final-review/audit
governance, but Claude must not require this modification plan, learning notes, or review records
to reproduce full controller transition tables unless their declared role requires it.

## Motivation

The previous BGS AI-postdoc workflow improved traceability and prevented overclaiming, but it still
used budgets that were too broad and too shallow. A fifteen-node global pass produced a useful
partial thesis candidate, but many nodes were entire research programs. The workflow needs to pivot
from linear phase progression and global round budgets to a bounded forensic research-tree search.

The research-tree search should be inspired by Monte Carlo tree search, but not copied mechanically.
The domain is scholarly forensic reconstruction, so rollouts are expensive, evidence-bearing
research actions rather than random simulations. The controller should therefore use a bounded
best-first tree search with UCB-like priority scores.

## Required Governance Changes

### 1. Record The Pivot In AI-Postdoc Notes

Patch the AI-postdoc failure/remedy records and, if useful, the tree-search notes so future agents
see this as a major Trial-2/Trial-3 lesson:

- global broad budgets created shallow coverage;
- unresolved issues must become research nodes;
- each node receives a local three-round research-review budget;
- unresolved promising nodes expand into children rather than becoming terminal blockers;
- a final answer requires a stop certificate proving budget exhaustion, empty frontier, true veto,
  or explicit user pause.

The AI-postdoc notes are `learning_note` files. They must record the lesson and cite/adopt the
canonical governance, but they must not be forced to reproduce the full controller law. A review
that rejects a learning note solely because it lacks a local transition table is out of role.

### 2. Add Research Tree Controller To The Master Program

Patch the master program to make the research tree the controlling workflow after initial evidence
intake:

```text
initialize frontier
select node by UCB-like priority
run exactly three research-review rounds on the node unless a true veto, human-gated permission
  boundary, or `scope_invalid` certificate is written
admit, prune, expand, block, or requeue the node only after the mandatory node budget or valid
  early-stop certificate
backpropagate value/uncertainty/dependency effects to ancestors
repeat until thesis gates pass or a valid stop certificate exists
```

The master program must state that phases remain useful ownership boundaries, but they are no
longer a strictly linear completion ladder for unresolved research objects.

### 3. Define Node Schema And Statuses

Patch the master program, Phase 10a, and thesis governance to require a durable node record with:

- `node_id`;
- `parent_id`;
- `research_question`;
- `objective_class`;
- `hypothesis_worlds`;
- `witnesses`;
- `primitive_derivation_targets`;
- `diagnostic_tests`;
- `mod_candidate_links`;
- `thesis_value`;
- `uncertainty`;
- `dependency_unlock`;
- `implementation_unlock`;
- `cost`;
- `overclaim_risk`;
- `selection_score`;
- `round_budget: 3`;
- `rounds_used`;
- `max_depth`;
- `children`;
- `backpropagation_notes`;
- `status`.

Allowed statuses:

- `frontier`;
- `selected`;
- `admitted_local`;
- `admitted_chapter_package`;
- `expanded`;
- `pruned`;
- `blocked_after_research_attempts`;
- `requeued_with_updated_score`;
- `requires_human_decision`;
- `true_veto`;
- `scope_invalid`.

Status taxonomy and transitions must be explicit:

- nonterminal statuses: `frontier`, `selected`, `expanded`, `requeued_with_updated_score`;
- terminal research statuses: `admitted_local`, `admitted_chapter_package`, `pruned`,
  `blocked_after_research_attempts`;
- human/safety terminal statuses: `requires_human_decision`, `true_veto`, `scope_invalid`;
- a node may move from `frontier` to `selected`;
- a selected node may not move to `expanded`, `admitted_local`, `admitted_chapter_package`,
  `pruned`, `blocked_after_research_attempts`, or `requeued_with_updated_score` until rounds 1-3
  are complete, unless a `true_veto`, `requires_human_decision`, or `scope_invalid` certificate is
  written;
- child nodes discovered during rounds 1-2 may be drafted as provisional children, but they are not
  admitted to the frontier and the parent is not marked `expanded` until round 3 disposition.

Formal controller transition table:

| State | Allowed successors | Forbidden shortcuts |
| --- | --- | --- |
| `frontier` | `selected` | direct terminal status without selection |
| `selected` | `round_1_running` | direct `expanded`, `blocked`, `admitted`, or final stop |
| `round_1_running` | `round_1_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | final answer or parent disposition |
| `round_1_complete` | `round_2_running` | direct parent disposition without early-stop certificate |
| `round_2_running` | `round_2_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | final answer or parent disposition |
| `round_2_complete` | `round_3_running` | direct parent disposition without early-stop certificate |
| `round_3_running` | `round_3_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | final answer without disposition |
| `round_3_complete` | `admitted_local`, `admitted_chapter_package`, `expanded`, `pruned`, `blocked_after_research_attempts`, `requeued_with_updated_score` | stopping without frontier update |
| `expanded` | child nodes added to `frontier` with scores | treating parent expansion as chapter admission |
| `requeued_with_updated_score` | node returns to `frontier` | hiding unresolved node from frontier |
| `admitted_local` | ancestor/backpropagation update | thesis-grade promotion without chapter gate |
| `admitted_chapter_package` | ancestor/backpropagation update | implementation-readiness promotion without implementation gate |
| `pruned` | ancestor/backpropagation update | deletion without rejection evidence |
| `blocked_after_research_attempts` | ancestor/backpropagation update | blocked status without three rounds or early-stop certificate |
| `true_veto`, `requires_human_decision`, `scope_invalid` | stop certificate or user decision docket | silent continuation or unsupported final claim |

Terminal stop states are only `true_veto`, `requires_human_decision`, `scope_invalid`, frontier
empty, declared run budget exhausted with honest synthesis, or thesis gates passed. All other
states require another controller tick.

### 4. Add UCB-Like Selection Rule

Patch the governing files to include a selection formula such as:

```text
selection_score =
  thesis_value
  + exploration_weight * uncertainty
  + dependency_unlock
  + implementation_unlock
  - cost
  - overclaim_risk
```

The exact weights may be recorded per run, but the selected node must justify why its score is
higher value than local prose polishing or premature final assembly.

### 5. Replace Global Budget Bias With Local Node Budgets

Patch Phase 10a and the monograph plan so that global budgets are not the primary research unit.
Each selected node gets exactly three substantive research-review rounds unless a `true_veto`,
`requires_human_decision`, or `scope_invalid` certificate is written:

1. evidence and hypothesis construction;
2. derivation and diagnostic testing;
3. dossier/chapter packet writing plus critic review.

After three rounds, the node must be admitted, pruned, precisely blocked, requeued with a changed
score, or expanded into child nodes. A high-value expanded child returns to the frontier with
updated uncertainty and score. A one-round or two-round "recommend next action" stop is invalid
unless the early-stop certificate proves a true veto, human-gated permission boundary, or scope
invalidity.

The controller state machine must be recorded as:

```text
frontier_snapshot
-> select_highest_score_node
-> run_node_round_1_evidence_hypotheses
-> run_node_round_2_derivations_diagnostics
-> run_node_round_3_dossier_critic
-> disposition_node
-> create_or_update_children
-> backpropagate_to_ancestors
-> update_frontier_scores
-> next_tick_or_stop_certificate
```

Every controller tick must produce an artifact with the selected node, score inputs, round
outputs, disposition, created children, ancestor updates, and next frontier snapshot.

### 6. Add Depth And Expansion Rules

Patch the plans to require:

- default max depth recorded per run;
- deeper expansion for high-thesis-value/high-uncertainty nodes;
- expansion rather than terminal blocking when safe child research actions exist;
- pruning when a hypothesis world is rejected by evidence, algebra, diagnostics, or overclaim risk;
- backpropagation to update ancestor confidence, chapter readiness, and implementation readiness.

Every relevant governing file must state that safe admissible child nodes force `expanded` or
`requeued_with_updated_score`, not terminal blocking. A parent may be terminally blocked only after
mandatory node rounds or a valid early-stop certificate prove that no safe admissible child remains.

### 7. Make `.mod` Candidate Portfolio An Explicit Diagnostic Requirement

Patch Phase 5, Phase 10a, Phase 10, thesis governance, and monograph plan with this rule:

```text
A Dynare `.mod` file is not a correctness claim. It is a diagnostic artifact for an explicit
hypothesis world.
```

Lack of a final corrected model must not block `.mod` candidate creation. When a candidate world is
sufficiently specified, the agent should create a diagnostic `.mod` candidate or write a no-mod
certificate only if no honest diagnostic candidate can be created.

Each `.mod` candidate must be ranked by:

- completeness;
- soundness;
- diagnostic performance;
- uncertainty;
- overclaim risk.

The candidate portfolio must document:

- branch/world represented;
- included and excluded equations;
- explicit assumptions and closures;
- pros and cons;
- source/witness support;
- diagnostics passed, failed, and blocked;
- next tests;
- promotion status.

Frontier-governed `.mod` review rule:

- Every selected node that touches model closure, Dynare diagnostics, implementation status, or
  Phase 5/10 candidate portfolios must evaluate whether one or more diagnostic `.mod` candidates
  can be honestly created.
- Candidate creation, no-mod certificates, and ranking updates are reviewed at node disposition,
  not deferred to final prose.
- The controller tick artifact must cite the `.mod` candidate path, no-mod certificate, or reason
  the node is not `.mod`-relevant.
- Every governing file that touches `.mod` workflow must state this node-disposition review rule.

The selected-node `.mod` disposition rule must be patched explicitly into these governing files:

| File | Required `.mod` governance text |
| --- | --- |
| `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md` | diagnostic `.mod` candidates are hypothesis artifacts selected and reviewed through node disposition |
| `docs/plans/dynaremcp_bgs_real_test_phase_4_corrected_annotated_model_spec_2026-05-14.md` | candidate-world branches must declare whether a diagnostic `.mod` node is possible before Phase 5 |
| `docs/plans/dynaremcp_bgs_real_test_phase_5_dynare_prototype_2026-05-14.md` | every selected branch node must create/rank a `.mod` candidate or no-mod certificate at disposition |
| `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md` | process logs must record `.mod` candidate/no-mod decisions as controller artifacts |
| `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md` | dossiers touching implementation must include node-disposition `.mod` portfolio evidence |
| `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md` | final synthesis must cite `.mod` disposition artifacts and candidate rankings |
| `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md` | thesis gates must distinguish diagnostic `.mod` evidence from implementation readiness |
| `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md` | monograph chapters must cite `.mod` node-disposition artifacts, rankings, and no-mod certificates |
| `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md` | audit must reject missing node-disposition `.mod` portfolio governance |

Allowed `.mod` statuses:

- `diagnostic_hypothesis_artifact`;
- `weak_diagnostic_candidate`;
- `reduced_candidate`;
- `source_parity_candidate`;
- `prototype_candidate`;
- `implementation_ready_candidate`;
- `blocked_no_honest_candidate`.

### 8. Tighten Anti-Drift Rules

Patch the plans so agents cannot stop by saying "next best move" while frontier nodes and budget
remain. They must execute the next selected node unless a valid stop certificate exists.

The stop certificate must prove one of:

- active node budget exhausted and no admissible child/frontier node remains under scope;
- declared run budget exhausted after assembling the strongest honest candidate artifact;
- every remaining node is unsafe, outside permission, or requires private/large evidence;
- a final claim would overstate evidence;
- explicit user pause.

The stop certificate must include:

- current frontier snapshot;
- active node and rounds used;
- child nodes created or proof that no admissible child exists;
- unsafe/out-of-scope proof for any skipped child;
- no-admissible-node justification when stopping before thesis completion;
- chosen output label and why stronger labels are forbidden.

If stopping before thesis gates pass, the certificate must enumerate every unresolved frontier node
and every provisional child node with one of these proofs:

- unsafe under current permissions;
- outside current scope;
- requires private, large, destructive, or runtime evidence not approved;
- would require unsupported final claim;
- already pruned by cited evidence/test;
- already blocked after mandatory node rounds;
- postponed only because declared run budget is exhausted and the current output label is honestly
  demoted.

Final stop/review frontier-wide proof rule:

- The final stop or final review artifact must enumerate every queued frontier node and every
  provisional child node present at the time of stopping.
- Each row must include node id, parent id, depth, status, rounds used, disposition proof, citation
  lines, and whether a `.mod` candidate/no-mod certificate is required.
- Omission of any queued frontier node or provisional child is an automatic review reject.
- Phase 10 final review and any final review template/artifact must include this same
  frontier-wide table. Generic stop/review wording is insufficient.
- This modification plan is a `modification_plan`, not an `execution_plan`. Its closure must include
  a role-scoped compliance row for every file in `Files Expected To Change`, with file path,
  declared file role, role-scoped required checks, status, citation lines, and whether `.mod`
  candidate/no-mod certificate governance is applicable by role. Omission of any expected file is
  an automatic review reject. A `learning_note`, `review_record`, or `audit_plan` row may pass by
  citing the canonical review-role law instead of reproducing the full execution controller.

### 9. Update Consistency Audit

Patch the consistency audit so the new plan set is rejected if it still permits:

- linear phase gating to terminal-block unresolved research;
- global broad budgets without node-level depth;
- `.mod` absence as a synonym for no implementable path;
- candidate `.mod` files without hypothesis, completeness, soundness, and uncertainty ratings;
- final assembly from frontier maps without admitted or precisely blocked nodes;
- Claude label acceptance being treated as thesis acceptance.

### 10. Add Required Artifact-Class Distinction Matrix

Patch the governing files to include a distinction matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| diagnostic `.mod` candidate | one hypothesis world is syntactically/testably represented under explicit assumptions | corrected model, steady state, determinacy, production readiness | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | separate implementation gates passed for a specified branch | thesis-grade report, paper correctness, TFP readiness | `implementation_ready_candidate` |
| partial thesis candidate | coherent scholarly synthesis exists with explicit blocked sections | thesis-grade completion, corrected model, implementation readiness | `partial_thesis_candidate` |
| thesis-grade report | all thesis gates and critic review pass | production runtime claims unless separate gates pass | `thesis_grade_candidate` |

This matrix is binding for files that govern output labels, implementation candidates, or final
synthesis. For this `modification_plan`, the matrix is binding as an acceptance criterion for the
intended plan changes, not as a demand that this file become an execution controller. The plan
reviewer must reject any implementation of this plan, and any role-scoped review of this
modification plan, that collapses these artifact classes or treats one class as evidence for another
without the named review target. In particular:

- a diagnostic `.mod` candidate is a hypothesis instrument, not implementation readiness;
- an implementation-ready `.mod` candidate needs separate implementation gates and does not imply a
  thesis-grade report;
- a partial thesis candidate may be useful and reader-facing while still failing thesis-grade gates;
- a thesis-grade report requires all chapter package gates and final critic gates, and still does not
  prove production runtime/data/likelihood/TFP claims without separate gates.

Claude acceptance of a plan label, blocked dossier, diagnostic `.mod`, or partial synthesis cannot
promote an artifact into another class. The final review must enforce this distinction in every
file whose role governs the relevant artifact class, and must use N/A-with-citation for roles where
the artifact class is not governed locally.

### 11. Require Final Role-Scoped File-Level Compliance Review

The final Claude review loop must inspect every modified governing file directly. The review target
is `role_scoped_plan_governance`. The review artifact must include a file-by-file compliance table
with citation lines and the exact required columns:

| File | File role | Tree controller present or inherited/N/A | Mandatory 3-round node budget present or inherited/N/A | UCB/scoring present or inherited/N/A | Status transitions present or inherited/N/A | No pre-round-3 shortcut path remains or N/A | `.mod` portfolio governance present or N/A | Stop certificate/frontier proof present or N/A | Artifact-class distinction present or N/A | Verdict | Citation lines |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

This table header is the authoritative exact final-review contract. The final review may not replace
these columns with broader criteria, omit any listed column, rename any listed column, or accept a
file without one role-scoped row covering these exact columns.

For `execution_plan` and `final_review_plan` rows, the row must pass/fail the following criteria:

- research-tree controller present;
- mandatory three-round node budget present;
- UCB-like scoring and uncertainty present;
- status taxonomy, allowed transitions, child expansion/requeue, and backpropagation present;
- `.mod` candidate portfolio ranking present;
- artifact-class distinction matrix present;
- stop certificate with frontier snapshot present;
- no pre-round-3 admit/block/prune/expand/requeue shortcut path remains;
- no path remains for linear terminal blocking of safe research nodes.

For `audit_plan`, `learning_note`, `review_record`, and `modification_plan` rows, criteria that do
not apply by role may be marked `N/A-with-citation` if the row cites the canonical review-role law
and explains why local reproduction would be recursive or out of role. These files still fail if
they make unsupported execution claims, collapse artifact classes, or contradict the canonical
governance.

Each `execution_plan` or `final_review_plan` row must cite the exact text in that file forbidding
admit, block, prune, expand, or requeue before round 3 unless a `true_veto`,
`requires_human_decision`, or `scope_invalid` certificate is written. A bare PASS without citation
is an automatic reject.

Each relevant `execution_plan` or `final_review_plan` row must also cite the exact text requiring
safe admissible child nodes to force expansion or requeue rather than terminal blocking. A file that
still permits terminal blocking while safe child research nodes exist fails the final review.

The final review must include one checklist row for every file listed in `Files Expected To Change`
below. Omission of any listed file is an automatic reject. The row may mark a criterion
`N/A-with-citation` only when the file role truly does not govern that area, and the citation must
prove why.

Required per-file compliance rows:

| File | File role | Required in final compliance checklist |
| --- | --- | --- |
| `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md` | `execution_plan` | yes |
| `docs/plans/dynaremcp_bgs_real_test_phase_4_corrected_annotated_model_spec_2026-05-14.md` | `execution_plan` | yes |
| `docs/plans/dynaremcp_bgs_real_test_phase_5_dynare_prototype_2026-05-14.md` | `execution_plan` | yes |
| `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md` | `execution_plan` | yes |
| `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md` | `execution_plan` | yes |
| `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md` | `final_review_plan` | yes |
| `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md` | `final_review_plan` | yes |
| `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md` | `final_review_plan` | yes |
| `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md` | `audit_plan` | yes |
| `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md` | `learning_note` | yes |
| `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md` | `learning_note` | yes |
| `docs/AIpostdoc/learning_notes/forensic_model_tree_search_notes_2026-05-15.md` | `learning_note` | yes |

## Files Expected To Change

- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_4_corrected_annotated_model_spec_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_5_dynare_prototype_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/forensic_model_tree_search_notes_2026-05-15.md`

## Claude Plan-Review Acceptance Criteria

Claude should reject this plan if it does not force:

- node-level three-round depth;
- MCTS-style frontier selection and backpropagation;
- explicit uncertainty and branch value;
- child-node expansion instead of terminal blockers;
- diagnostic `.mod` portfolio creation and ranking;
- clear distinction between diagnostic `.mod`, implementation-ready `.mod`, partial thesis, and
  thesis-grade report;
- valid stop certificates;
- role-scoped file-level final review of the modified governing files.

Claude must not reject this plan merely because a `learning_note`, `review_record`, `audit_plan`,
or this `modification_plan` cites the canonical review-role law rather than reproducing the full
execution controller locally. That objection is valid only if the file is being used as an
`execution_plan` or `final_review_plan`, or if the file contradicts canonical governance.
