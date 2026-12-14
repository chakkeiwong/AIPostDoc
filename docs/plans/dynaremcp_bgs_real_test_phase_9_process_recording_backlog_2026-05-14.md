# BGS Real Test Phase 9 Subplan: Process Recording And MCP Improvement Backlog

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: all three MCPs
Status: governed planning artifact; no execution yet

Review role: `execution_plan`.

This subplan is an `execution_plan` under the canonical review-role law in
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It must carry or inherit full controller, transition, stop-certificate, diagnostic `.mod`
portfolio, artifact-class, and process-recording governance for Phase 9.

## Inherited Trial-2 AI-Postdoc Laws

This Phase 9 subplan inherits:

- `docs/AIpostdoc/reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`
- `docs/AIpostdoc/plans/dynaremcp_bgs_master_subplan_revision_plan_ai_postdoc_thesis_gates_2026-05-17.md`

Phase 9 is not successful if it only creates process logs, artifact indices, or readable summaries.
It must prepare research-writing substrate for Phase 10a and must preserve failures in a live
failure/remedy/outcome record.

Hard inherited rules:

- Every Phase 9 output must be classified as one of: `raw_evidence`, `witness_packet`,
  `research_substance`, `appendix_material`, `chapter_input`, or `blocked_work_docket`.
- Every candidate chapter needs a `chapter_seed_packet` before Phase 10a can decide whether it is
  research-ready.
- A witness table is not a proof. An atlas is not a chapter. A clean build is not thesis success.
  Critic acceptance under the wrong target class is invalid.
- Phase 9 hands off to Phase 10a, not directly to Phase 10 final assembly.
- Every Phase 9 closeout must answer: `What thesis-grade substance was added?` If none was added,
  status is `local_completion_only` and the phase cannot promote any material to a thesis gate.
- Phase 9 must update `failure_remedy_outcome_update` entries for observed local-completion,
  review-target, mechanical-assembly, or blocked-dossier risks.

## Goal

Turn the real pilot into actionable product feedback for ResearchAssistant, MathDevMCP, DynareMCP,
and cross-MCP orchestration. The purpose is not to fix the BGS paper or fix pydsge code; BGS is a
realistic stress case used to learn how the tools should support messy macro-finance reconstruction
work.

The product of Phase 9 is memory against drift. It should make future agents remember that the
objective is research salvage and tool design, not local BGS repair.

Phase 9 must also record when the agent stopped too early. Any earlier linear gate that treated
ordinary human review, hidden assumptions, or missing derivations as terminal should be documented
as a tool-design failure and converted into a future orchestration requirement: review debt should
not stop the forensic search.

Phase 9 must also record false fork stops. If an agent phrases the next step as "A or B or C" when
the options are safe, useful, and compatible, that is an orchestration failure. The backlog should
require a safe-action queue: rank the compatible actions, run them in dependency order, and update
ledgers after each item. Human intervention is reserved for true vetoes, mutually exclusive economic
commitments, permission boundaries, or overclaim risk.

MCTS-style process-recording update:

- Phase 9 must record the research frontier tree, not only phase logs. Every controller tick must
  preserve the selected node, UCB-like score inputs, three node rounds, provisional children,
  disposition, backpropagation notes, next frontier snapshot, and stop-certificate status.
- Phase 9 must reject fake tick accounting. Every controller tick must cite a concrete artifact
  created or materially updated by that tick and must state the research delta: new evidence or
  derivation, claim-status change, chapter-readiness delta, `.mod` badge delta, hypothesis-world
  delta, or tool-requirement delta. A scorecard, run log, stop certificate, or summary paragraph
  cannot count as a tick unless paired with one of those concrete research deltas.
- Phase 9 must record the full node contract for every selected node: exactly three substantive
  rounds unless a `true_veto`, `requires_human_decision`, or `scope_invalid` certificate exists;
  no admit, block, expand, prune, or requeue before round 3; and the canonical ordinal UCB-style
  scorecard from `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`, including
  `raw_value`, `ucb_bonus`, `selection_score`, `node_visits`, `parent_visits`, and one-sentence
  justification for each numeric field.
- Allowed transitions to record are `frontier -> selected -> round_1_complete ->
  round_2_complete -> round_3_complete -> admitted_local | admitted_chapter_package | expanded |
  pruned | blocked_after_research_attempts | requeued_with_updated_score`, with early terminal
  transitions only to `true_veto`, `requires_human_decision`, or `scope_invalid`.
- Process logs must reject local completion when a selected node stops before round 3 without a
  `true_veto`, `requires_human_decision`, or `scope_invalid` certificate.
- Safe admissible child nodes must be recorded as expansion/requeue obligations, not terminal
  blockers. If an agent stops while safe child nodes remain, Phase 9 must record that as an
  AI-postdoc controller failure.
- Process logs must record diagnostic `.mod` candidate or no-mod decisions as controller artifacts
  whenever a node touches model closure, Dynare diagnostics, implementation status, or candidate
  portfolios. Each record must cite the candidate path, no-mod certificate, or non-relevance reason.
- Process logs must record anti-drilling governance: per-chapter tick shares, exploration picks
  made every five ticks or the written reason they were unsafe, concentration certificates when any
  chapter/problem family exceeds 40 percent of the run, and whether at least 25 percent of serious
  run ticks targeted safe underexplored nodes with plausible chapter value.
- For serious runs, Phase 9 must also record: research-operation count, valid tick count as
  subordinate evidence, invalid attempted tick count, invalid or atomized attempted operation
  count, artifact count by type, primary nodes selected, depth reached per node, breadth
  certificates if more than five primary nodes were selected, and whether Claude reviewed
  `research_depth_and_duration` or `postdoc_substance` rather than honest labeling alone.
- For any serious overnight run, Phase 9 must also record the canonical
  `research_operation_manifest` from
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`. The manifest is the
  serious-run budget ledger; tick rows are subordinate evidence. Each operation record must include
  operation id, selected node, primary node, operation type, research question, elapsed-time or
  start/end evidence when available, sources or tools used, work performed, artifact paths,
  tick rows supported, research deltas, review target, and packet-row-substitution check.
- Phase 9 must reject packet-row substitution. A compact 25-row artifact packet counts as one
  operation unless the rows cite distinct operation ids with distinct source-reading, derivation,
  diagnostic, chapter-writing, hypothesis-pruning, `.mod` badge, or tool-design work. The pattern
  `6 packets * 25 rows = 150 ticks` is `atomized_packet_batch` unless the operation manifest proves
  otherwise.
- Neither tick-row counts nor elapsed wall-clock time alone can certify a serious run. Complete
  ledgers, clean manifests, and honest stop labels are necessary audit evidence only; they do not
  establish `research_depth_and_duration`, `postdoc_substance`, chapter readiness, or thesis-useful
  substance.
- Phase 9 stop certificates must demote to `atomized_packet_batch`, `substance_shortfall`, or
  `budget_not_honestly_spent` when operation evidence does not support the declared budget. They
  must not use `budget_exhausted_frontier_open` for thin, atomized, or not-honestly-spent work.
- Phase 9 must record the canonical stop-reasonableness and master-drift guard from
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`. Every serious-run closeout
  record must include `declared_operation_budget`, `valid_operations_completed`,
  `safe_frontier_open`, `safe_frontier_nodes`, `safe_next_operation_available`,
  `next_safe_operation_if_not_stopping`, `catastrophic_blocker`, `explicit_user_pause`,
  `stop_validity`, and `required_controller_action`.
- If Phase 9 records `valid_operations_completed < declared_operation_budget`,
  `safe_frontier_open == true`, `catastrophic_blocker == false`, and
  `explicit_user_pause == false`, it must mark `stop_validity: invalid_premature_under_spend`.
  A `budget_not_honestly_spent` label in that state is a checkpoint or failure note, not a final
  closeout.
- Phase 9 must reject summary-only "next best move" handoff. A named safe next operation must be
  recorded as executed, split, switched to a higher-value node, or rejected by a valid stop proof.
- Phase 9 drift records must preserve current activity, target chapter, chapter-readiness delta,
  `.mod` badge delta, hypothesis-pruning delta, tool-design delta, same-node repetition,
  local-completion risk, log-compilation risk, reason the action serves the master program, and
  one of `continue_current_node`, `split_node`, `switch_to_higher_value_node`, or `valid_stop`.
  Two consecutive no-delta intervals require split, switch, or precise prune/park.
- Claude review records for serious-run closeout must include target class
  `controller_stop_validity_and_master_drift`; artifact-quality or honest-label acceptance alone
  must be recorded as insufficient for stop validity.
- Claude review records for serious-run process evidence must include `research_depth_and_duration`
  or `postdoc_substance` in addition to honest-label or artifact-class review. Passing ledger
  conformance while failing depth/substance rejects serious-run completion.
- Candidate `.mod` portfolio rows must include completeness, soundness, diagnostic performance,
  uncertainty, overclaim risk, pros, cons, passed tests, failed tests, blocked tests, and next tests.
- Phase 9 stop/review records must include a frontier-wide table enumerating every queued node and
  provisional child with node id, parent id, depth, status, rounds used, disposition proof, citation
  lines, and `.mod` candidate/no-mod requirement.
- Artifact classes remain distinct in process logs: documented candidate model, diagnostic `.mod`,
  implementation-ready `.mod`, partial thesis candidate, and thesis-grade candidate require
  separate review targets and cannot be promoted by log quality.
- Candidate-model commitment records must be logged when a branch is committed to documentation.
  The log row must include branch id, commitment artifact path, scope, equation inventory path,
  assumptions/timing/normalization/convention summary, contradiction-audit path, witness-map path,
  rival/rejected-world path, `.mod` or no-mod disposition, next-test ladder, falsification rule,
  review target `documented_candidate_model`, and forbidden claims.

Post-overnight chapter-completion recording update:

- Phase 9 must record chapter readiness as a first-class state variable. Every controller tick that
  touches a future chapter must preserve:
  ```text
  target_chapter:
  chapter_completion_impact:
  chapter_package_requirements_advanced:
  chapter_package_requirements_missing:
  chapter_readiness_before:
  chapter_readiness_after:
  child_nodes_created_or_requeued:
  ```
- Process logs must reject "node completed" as sufficient progress unless the record also states
  what changed in chapter readiness. A node dossier is not a chapter package.
- Stop certificates must enumerate every frontier node and provisional child node with disposition
  proof, citation lines, `.mod` candidate/no-mod requirement, and chapter-package requirement
  impact.
- Phase 9 must record critic target class for every review. `node_execution_ACCEPT`,
  `chapter_package_ACCEPT`, `mod_candidate_promotion_ACCEPT`, and
  `final_thesis_artifact_ACCEPT` are non-transferable.
- `.mod` portfolio rows must include promotion badges for parse, count, timing, residual,
  steady-state, determinacy, OBC runtime, data contract, and likelihood readiness, plus child work
  packages for failed, blocked, or not-attempted badges.
- Tool gaps must be harvested as executable requirements, not prose lessons. Every new gap record
  must include:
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

Five-class artifact-governance matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | One logged hypothesis world is coherent, bounded, ranked, testable, falsifiable, and committed to the candidate-model portfolio. | Corrected model, diagnostic `.mod` existence, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `documented_candidate_model` |
| diagnostic `.mod` candidate | One hypothesis world is represented as a diagnostic Dynare artifact with explicit assumptions and logged tests. | Corrected model, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | Separate implementation gates pass and are logged for closure, timing, assumptions, normalizations, diagnostics, and hidden-assumption audit. | Thesis-grade exposition, paper correctness, production likelihood, data readiness, or TFP readiness. | `implementation_ready_candidate` |
| partial thesis candidate | Process logs support a reader-facing partial synthesis with blocked claims and next tests. | Full thesis completion, corrected model, or implementation readiness. | `partial_thesis_candidate` |
| thesis-grade report | Process logs support all chapter gates and final critic acceptance. | Production runtime, data, likelihood, or TFP claims unless separately proven. | `thesis_grade_candidate` |

## Governance

Allowed:

- summarize observed friction,
- classify gaps,
- propose future implementation plans.
- maintain incremental learning notes under `/tmp/dynaremcp_bgs_real_test/09_learning_notes/`.

Requires human approval:

- opening issues in external trackers,
- editing other MCP repos,
- committing pilot-derived fixtures,
- adding BGS-specific functionality.

Forbidden:

- inventing gaps not observed during the pilot,
- treating user confusion as only a tool defect without recording documentation needs,
- mixing product backlog with research truth claims.

## Inputs

- Tool-call trace.
- Phase logs.
- All phase outputs.
- Human-decision log.

## Execution Instructions

1. Review every phase log.
2. For each tool call/manual step, classify:
   - useful,
   - confusing,
   - blocked,
   - wrong output,
   - missing capability,
   - documentation gap.
3. Create per-tool backlog files.
4. Create cross-MCP orchestration backlog.
5. Rank each item:
   - blocker,
   - high-value improvement,
   - nice-to-have,
   - false alarm/user education.
6. Link each backlog item to phase evidence.
7. Add or update learning notes that explain:
   - how real-life work was actually conducted,
   - what the tool friction reveals about MCP design,
   - which prompts, schemas, skills, or programs should be created,
   - how the user guidebook should teach this workflow.
8. Make clear when an observation is a BGS research finding versus a tool-design lesson. If they
   conflict, prioritize the tool-design lesson.
9. Add an anti-drift section to the final pilot report:
   - what local optimization temptations appeared,
   - how the plan prevented or failed to prevent drift,
   - what persistent instruction, MCP feature, or skill should be created to keep future runs
     aligned.
10. Extract a reusable guidebook fragment titled "When The Paper And Code Are Both Bad" that
    explains the triage -> forensic reconstruction -> salvage prototype -> decision package
    workflow.
11. Maintain `07_process_logs/external_evidence_ledger.json` for every bounded public source
    collected in post-doc mode, including citation, access date, source type, hash if downloaded,
    result summary, reliability, and linked problem/branch IDs.
12. Maintain `04_model_note/assumption_node_ledger.json` for every explicit hidden-assumption node,
    including the assumption statement, branch links, tests, rejected/surviving status, and effect
    on model interpretation.
13. Prepare human-readable narrative fragments as preparatory substrate for Phase 10a research
    dossiers, not as admissible substitutes for dossier artifacts or Phase 10 chapter text. Phase 9
    should draft:
    - a self-contained model overview for readers who know macro-finance but not this pilot;
    - a notation/timing/normalization glossary;
    - block-level summaries for households, firms, banks/intermediaries, QE policy, measurement,
      and data;
    - proposition-proof outlines for every major doubtful mathematical block;
    - reader-facing translations of internal labels such as `C.75 sign issue` into economic
      questions and derivation claims;
    - candidate annotated-equation snippets showing accepted, corrected-candidate,
      branch-dependent, review-debt, and rejected mappings.
14. Prepare tables and appendices for Phase 10a dossiers and the final detailed LaTeX report so
    Phase 10 can cite machine ledgers without turning the main text into a loose pile of logs.
15. Maintain a `review_debt` section in the guidebook fragment and final report:
    - what needs later principal-investigator review,
    - why execution was allowed to continue anyway,
    - what tests were run before review,
    - which claims remain forbidden until review,
    - what would make the item `hard_blocked`.
16. For every backlog item, handoff packet item, chapter admission input, and Phase 10 seed task,
    include:
    ```text
    objective_class: tool_design | research_salvage | local_bgs_repair
    objective_rationale:
    ```
    Items classified only as `local_bgs_repair` must be marked forbidden unless the user separately
    approves BGS repair as an objective. Phase 9 should prioritize items that advance tool design
    and research salvage, not local BGS repair for its own sake.
17. Prepare a monograph handoff packet for Phase 10 under
    `04_model_note/monograph_work/phase9_handoff/`. This packet must include:
    - model-atlas source notes for households, firms, banks/intermediaries, central bank/QE policy,
      government/asset markets, shocks, market clearing, measurement, estimation target, timing,
      units, and normalizations;
    - reader-facing translations of all internal issue labels;
    - candidate proof obligations for each mathematical doubt;
    - source/citation packets for paper, YAML/code, public documentation, data scripts, and related
      literature;
    - data/measurement semantics notes;
    - Dynare candidate portfolio source notes, including branches without `.mod` files;
    - TFP/likelihood readiness source notes;
    - candidate chapter briefs and appendix briefs;
    - explicit notes on what must be proved, cited, marked diagnostic, marked conjectural, left as
      review debt, or blocked.
18. Prepare Phase 10 chapter admission inputs. For every candidate chapter, Phase 9 must create or
    queue:
    - `objective_class` and `objective_rationale`;
    - reader-facing chapter question and thesis;
    - model-block exposition notes;
    - notation/timing/unit/normalization definitions;
    - equation/status table requirements;
    - claim-registry entries;
    - proof obligations and derivation targets;
    - citation/evidence packets;
    - alternative-world obligations;
    - implementation implications and forbidden claims;
    - expected appendix material.
19. Flag thin-chapter risk before Phase 10. If a candidate chapter would only contain a few pages
    of summary or label-driven prose, Phase 9 must mark it `not_ready_for_admission` and create a
    work package to expand the model exposition, proofs, citations, or candidate documentation.
20. Prepare an author/critic loop seed for Phase 10: proposed review-round agenda for at least ten
    substantive rounds, expected critic questions, and the first ranked work packages likely to be
    triggered by vetoes.
21. Prepare the Claude Code meta-review packet seed for Phase 10. It must identify:
    - master program path;
    - Phase 9 subplan path;
    - Phase 10 subplan path;
    - thesis governance path;
    - monograph execution plan path;
    - consistency audit path;
    - current completion standard summary;
    - known weak points Claude should attack;
    - exact acceptance question for Claude;
    - maximum loop count of ten.
22. Do not treat Phase 9 as complete if it only writes process logs. It must also produce enough
    human-readable source material for Phase 10a dossier construction to start from academic
    exposition rather than from raw JSON/log reconstruction. Phase 9 prose does not bypass Phase
    10a dossier admission.
23. For every Phase 9 artifact, write an artifact classification row:
    ```text
    artifact:
    artifact_class: raw_evidence | witness_packet | research_substance | appendix_material |
      chapter_input | blocked_work_docket
    target_chapter:
    can_feed_phase10a: yes/no
    can_feed_phase10_directly: no
    reason:
    ```
24. For every candidate chapter, create or queue a `chapter_seed_packet` with:
    reader-facing question, expected model background, notation/timing needs, source witness
    needs, primitive derivation targets, competing hypotheses, implementation implications, and
    likely failure/remedy/outcome entries.
25. Update a live `failure_remedy_outcome_update` section for any Trial-1 failure mode observed in
    the plan execution:
    wrong review target, log compilation, local completion, blocked-dossier finish line, missing
    chapter gate, mechanical LaTeX risk, or blocked-before-research behavior.

## Checks

- Every backlog item cites an observed artifact or log entry.
- No backlog item requires building a BGS-only solution unless explicitly labeled as out of lane.
- Improvement proposals preserve release boundaries.

## Outputs

- `08_mcp_improvement_backlog/research_assistant_gaps.md`
- `08_mcp_improvement_backlog/mathdevmcp_gaps.md`
- `08_mcp_improvement_backlog/dynaremcp_gaps.md`
- `08_mcp_improvement_backlog/cross_mcp_orchestration_gaps.md`
- `09_learning_notes/*.md`
- `07_process_logs/tool_call_trace.jsonl`
- `07_process_logs/external_evidence_ledger.json`
- `07_process_logs/final_pilot_report_draft.md`
- `07_process_logs/anti_drift_report.md`
- `04_model_note/assumption_node_ledger.json`
- `04_model_note/monograph_work/phase9_handoff/`
- `04_model_note/monograph_work/phase9_handoff/chapter_admission_inputs.md`
- `04_model_note/monograph_work/phase9_handoff/thin_chapter_risk_register.md`
- `04_model_note/monograph_work/phase9_handoff/author_critic_round_seed.md`
- `04_model_note/monograph_work/phase9_handoff/claude_meta_review_packet_seed.md`
- `04_model_note/monograph_work/phase9_handoff/objective_class_ledger.md`
- `04_model_note/monograph_work/phase9_handoff/artifact_classification_ledger.md`
- `04_model_note/monograph_work/phase9_handoff/chapter_seed_packets.md`
- `04_model_note/monograph_work/phase9_handoff/failure_remedy_outcome_update.md`
- `09_learning_notes/when_paper_and_code_are_bad_guidebook_fragment.md`

## Success Criteria

- Product-learning backlog is evidence-based.
- Highest-value gaps are clear.
- No immediate implementation is mixed into the pilot unless separately approved.
- Learning notes are updated incrementally and preserve the experiment framing: tool-design learning
  first, BGS repair only as a possible later separate task.
- The final report would let a new agent resume without drifting into local equation repair, code
  debugging, or prototype forcing.
- External evidence and hidden-assumption nodes are organized enough to support the final LaTeX
  dossier.
- Phase 9 handoff materials are explicitly preparatory inputs to Phase 10a, not alternate
  admissions into Phase 10.
- The Phase 10 monograph handoff packet exists or is explicitly blocked with missing-substance
  reasons.
- The handoff packet covers model atlas, proof obligations, citations/evidence, data/measurement,
  Dynare candidates, TFP/likelihood readiness, human-decision docket, and tool-design lessons.
- The handoff packet identifies chapter admission inputs and thin-chapter risks before Phase 10.
- The handoff packet includes a seed agenda for at least ten substantive author/critic rounds.
- The handoff packet includes a Claude Code meta-review packet seed for the master program,
  Phase 9, Phase 10, and completion standard.
- The handoff packet includes an objective-class ledger, and no `local_bgs_repair`-only item is
  marked approved without separate user approval.
- The handoff packet includes artifact classification, chapter seed packets, and a
  `failure_remedy_outcome_update`.
- Phase 9 explicitly hands off to Phase 10a and contains no route that admits material directly
  into Phase 10 final assembly.
- Phase 9 answers `What thesis-grade substance was added?`; if none, the phase status is
  `local_completion_only` and cannot promote material.

## Veto Conditions

- Stop if the process log is too incomplete to support backlog claims.
- Stop if a proposed gap would require exposing private or large artifacts.

## Handoff To Phase 10

Proceed when the backlog, phase logs, and monograph handoff packet are ready for final synthesis.
