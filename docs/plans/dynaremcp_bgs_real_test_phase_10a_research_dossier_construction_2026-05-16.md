# BGS Real Test Phase 10a Subplan: Research Dossier Construction

Date: 2026-05-16
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: ResearchAssistant, MathDevMCP, DynareMCP, independent critic
Status: governed planning artifact; no execution yet

Review role: `execution_plan`.

This subplan is an `execution_plan` under the canonical review-role law in
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It must carry or inherit full research-tree controller, status-transition, stop-certificate,
diagnostic `.mod` portfolio, and artifact-class governance for Phase 10a research dossier work.

## Inherited Trial-2 AI-Postdoc Laws

This Phase 10a subplan inherits:

- `docs/AIpostdoc/reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`
- `docs/AIpostdoc/plans/dynaremcp_bgs_master_subplan_revision_plan_ai_postdoc_thesis_gates_2026-05-17.md`

Phase 10a is the research-until-substance engine. A dossier cannot be marked complete merely
because it is readable, auditable, or accepted as a blocked dossier.

Required critic target:

```text
chapter_package_candidate
```

The critic may also accept a dossier as `blocked_dossier_accepted_as_governance_only`, but that is
not chapter acceptance and cannot feed Phase 10 as main-text thesis material.

Allowed status outcomes:

- `chapter_package_accepted`;
- `chapter_package_rejected`;
- `blocked_dossier_accepted_as_governance_only`;
- `blocked_after_research_attempts`;
- `needs_more_research`;
- `local_completion_only`.

Every Phase 10a closeout must answer:

```text
What thesis-grade substance was added?
```

Every serious Phase 10a run and every 50-operation checkpoint must also answer:

```text
Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
```

If the answer is none, the dossier is `local_completion_only` and cannot promote to Phase 10.

## Motivation

The previous final report failed because Phase 10 tried to research, think, derive, collect
evidence, write, audit, and synthesize at the same time. That collapses into a polished scaffold or
blocked dossier. A thesis-grade monograph cannot be generated directly from logs and partial
ledgers. It must be assembled from admitted research dossiers.

Phase 10a is the missing middle stage. It converts raw phase artifacts into chapter-ready research
dossiers through a repeated loop:

```text
research -> think -> collect evidence -> derive -> write dossier -> audit -> revise
```

Important correction after the first Phase 10a execution: this phase is not primarily an admission
gate. It is a research phase. The gate exists to prevent overclaiming, but the default behavior must
be post-doc research behavior: when a dossier is thin, missing, ambiguous, or blocked, the agent must
try to make progress by building atlases, forming hypotheses, deriving candidate primitives, running
allowed tests, and writing proposition packets. A blocked decision is allowed only after the agent
has exhausted the safe research actions available under the current scope, or after a true veto
condition fires.

Phase 10 may only assemble the final monograph from dossiers that have passed Phase 10a admission
or from explicitly blocked dossiers whose blockers are precise.

MCTS-style research-node governance:

- Phase 10a now operates as a bounded research-tree controller. Dossiers are produced by selected
  research nodes, not by a broad global queue alone.
- Each node record must include `node_id`, `parent_id`, research question, objective class,
  hypothesis worlds, witnesses, primitive derivation targets, diagnostic tests, `.mod` candidate
  links, thesis value, uncertainty, dependency unlock, implementation unlock, cost, overclaim risk,
  selection score, `round_budget: 3`, rounds used, max depth, children, backpropagation notes, and
  status.
- Node selection must use the canonical ordinal UCB-style score in
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`. Every selected node must
  record `raw_value`, `ucb_bonus`, `selection_score`, `node_visits`, `parent_visits`, and
  one-sentence justification for every scorecard field. The record must explain why the node
  outranks prose polishing, premature Phase 10 assembly, and same-area over-drilling.
- A selected node must run exactly three substantive rounds unless a `true_veto`,
  `requires_human_decision`, or `scope_invalid` certificate is written: evidence/hypotheses,
  derivation/diagnostics, and dossier/chapter packet plus critic review.
- No selected node may be admitted, blocked, expanded, pruned, or requeued before round 3 unless
  the early-stop certificate proves `true_veto`, `requires_human_decision`, or `scope_invalid`.
- Allowed transitions are `frontier -> selected -> round_1_complete -> round_2_complete ->
  round_3_complete -> admitted_local | admitted_chapter_package | expanded | pruned |
  blocked_after_research_attempts | requeued_with_updated_score`, with early terminal transitions
  only to `true_veto`, `requires_human_decision`, or `scope_invalid`.
- Safe admissible child nodes force `expanded` or `requeued_with_updated_score`, not terminal
  blocking. A parent dossier can remain blocked from singleton promotion while its child nodes
  continue the search.
- Dossiers touching implementation must include node-disposition `.mod` portfolio evidence:
  diagnostic `.mod` candidate path, no-mod certificate, or reason the node is not `.mod`-relevant.
  Candidate ranking must include completeness, soundness, diagnostic performance, uncertainty, and
  overclaim risk.
- Phase 10a stop certificates must enumerate every queued frontier node and provisional child node
  with node id, parent id, depth, status, rounds used, disposition proof, citation lines, and `.mod`
  candidate/no-mod requirement.
- Phase 10a artifact classes are separate and cannot promote into one another by implication:
  - documented candidate model: a coherent, bounded, ranked, testable, falsifiable hypothesis world
    committed to the candidate-model portfolio under explicit claim limits;
  - diagnostic `.mod` candidate: a hypothesis-world test instrument only;
  - implementation-ready `.mod` candidate: a branch that has passed separate implementation gates,
    not a thesis-grade claim;
  - `partial_thesis_candidate`: a coherent partial scholarly synthesis with explicit blocked
    sections, not a corrected model or implementation-ready result;
  - `thesis_grade_candidate`: all thesis gates and critic review pass, still separate from
    production runtime or TFP readiness unless those gates pass.

Five-class artifact-governance matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | One dossier-linked hypothesis world is coherent, bounded, ranked, testable, falsifiable, and worth documenting in the candidate-model portfolio. | Corrected model, diagnostic `.mod` existence, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `documented_candidate_model` |
| diagnostic `.mod` candidate | One dossier-linked hypothesis world has a syntactic/testable Dynare representation under stated assumptions. | Corrected model, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | The branch passes separate implementation gates for closure, timing, assumptions, normalizations, diagnostics, and hidden-assumption audit. | Thesis-grade exposition, paper correctness, production likelihood, data readiness, or TFP readiness. | `implementation_ready_candidate` |
| partial thesis candidate | Admitted or precisely blocked dossiers support a coherent reader-facing partial synthesis. | Full thesis completion, corrected model, or implementation readiness. | `partial_thesis_candidate` |
| thesis-grade report | All chapter package gates and final critic gates pass. | Production runtime, data, likelihood, or TFP claims unless separately proven. | `thesis_grade_candidate` |

Post-overnight chapter-completion controller:

- Phase 10a now optimizes for `chapter_package` acceptance, not selected-node disposition. A node
  dossier is not a chapter package, and `node_execution_ACCEPT != chapter_package_ACCEPT`.
- Every selected node that can affect a monograph chapter must add these fields to its controller
  record:
  ```text
  target_chapter:
  chapter_completion_impact:
  chapter_package_requirements_advanced:
  chapter_package_requirements_missing:
  chapter_readiness_before:
  chapter_readiness_after:
  ```
- Node results must backpropagate into `chapter_readiness_after`. If a local node is admitted but
  required chapter-package elements remain missing, Phase 10a must create or requeue child nodes
  instead of closing the chapter.
- Every safe high-value child node inherits:
  ```text
  depth:
  max_depth:
  local_round_budget: 3
  parent_chapter_gap:
  selection_score:
  ```
  Recursive child exploration continues until chapter-package acceptance, declared max depth with
  stop certificate, a `true_veto`, `requires_human_decision`, `scope_invalid`, or safe frontier
  exhaustion.
- The controller selection score must include thesis value, chapter completion impact, dependency
  unlock, `.mod` unlock, uncertainty reduction, capped exploration bonus, evidence availability,
  expected cost, overclaim risk, and local completion risk. Phase 10a must treat epistemic
  frontier value as positive value: underexplored, stale, multi-world, novel, high-pruning nodes
  should be selected when safe, even if a familiar branch has a higher local completion probability.
- Phase 10a serious runs must declare a research-operation budget and may keep a subordinate tick
  ledger. They must enforce the canonical anti-drilling law over research operations: no
  chapter/problem family above 40 percent of operations without a concentration certificate, at
  least 25 percent of operations for safe underexplored nodes with plausible chapter value, and
  frontier recomputation with an exploration pick every five operations unless no safe
  high-uncertainty node remains.
- Phase 10a must enforce the canonical artifact-producing tick law. A tick counts only when it
  creates or materially updates a concrete research artifact: source witness packet,
  derivation/proof packet, MathDevMCP proof result, diagnostic result, `.mod` badge/no-mod
  artifact, hypothesis-world ledger, chapter section, data contract, or tool requirement. A
  summarized five-round node report cannot claim five ticks unless it cites five distinct
  artifact-producing actions. Serious Phase 10a runs default to at most five primary nodes unless
  the operation budget and breadth certificate justify wider selection.
- Phase 10a must also enforce the canonical research-operation budget law. In serious overnight
  runs, the budget unit is a sustained `research_operation`, not a `tick_row`. A selected node may
  produce many tick rows, but those rows do not count as multiple operations unless each row maps to
  a distinct operation id with separate source-reading, derivation/proof, diagnostic, chapter
  writing, hypothesis-world pruning, `.mod` badge, data-contract, or tool-design work.
- Every serious Phase 10a run must write a `research_operation_manifest` with operation ids,
  operation types, research questions, sources/tools used, work performed, artifact paths, tick rows
  supported, research deltas, review target, and packet-row-substitution check. The manifest must
  be linked from the stop certificate and from any chapter readiness matrix.
- The UCB150 failure pattern `6 node packets * 25 packet rows = 150 ticks` is invalid as a serious
  research budget unless the operation manifest proves distinct sustained operations. A compact
  packet table counts as one packet operation by default.
- Neither elapsed wall-clock time nor tick-row count alone can certify serious Phase 10a work.
  Complete ledgers, clean manifests, and honest labels are necessary but insufficient; serious-run
  acceptance requires `research_depth_and_duration` or `postdoc_substance` review.
- If Phase 10a exhausts time or context after producing only summaries, it must label the result
  `thin_synthesis_batch` and write a redo prompt. It must not claim `serious_research_run` or
  `budget_exhausted_frontier_open` unless the valid tick count and artifact ledger support it.
- If Phase 10a produces thin, atomized, or not-honestly-spent operation evidence, it must demote to
  `atomized_packet_batch`, `substance_shortfall`, or `budget_not_honestly_spent` and may not use
  `budget_exhausted_frontier_open`.
- Phase 10a must enforce the canonical stop-reasonableness and master-drift guard. Before any
  Phase 10a closeout or Phase 10 handoff, the controller must ask:
  `stopping_is_invalid_until_proven_valid`
  `If I were not allowed to stop, what concrete safe operation would I execute next?`
  If such an operation can add `chapter_readiness_delta`, `mod_badge_delta`,
  `hypothesis_pruning_delta`, `tool_design_delta`, or new source/derivation evidence, Phase 10a
  must execute, split, or switch to that work rather than stop.
- Phase 10a stop validity is `invalid_premature_under_spend` when
  `valid_operations_completed < declared_operation_budget`, safe frontier remains open, no
  catastrophic blocker fires, and the user has not explicitly paused the run. In that state
  `budget_not_honestly_spent` is only a checkpoint/failure state, not a valid final closeout or
  automatic Phase 10 trigger.
- Phase 10a must run a master-goal drift check every five to ten operations and before closeout.
  Two consecutive intervals with no chapter-readiness, `.mod` badge, hypothesis-pruning, or
  tool-design delta force `split_node`, `switch_to_higher_value_node`, or precise prune/park. A
  local dossier, scorecard, label, or Claude artifact-quality acceptance does not count unless it
  changes one of those deltas.
- Phase 10a must also run the canonical thesis-trajectory checkpoint every 50 valid research
  operations. The checkpoint directory must contain `thesis_snapshot_NN.tex`,
  `thesis_snapshot_NN.pdf`, `diff_against_previous_snapshot.md`, `chapter_gap_matrix.md`,
  `claim_registry_delta.md`, `thesis_readiness_audit.md`, `thesis_trajectory_review.md`,
  `scoring_feedback.md`, and `build_log.txt`.
- The thesis snapshot must update the current best thesis-shaped LaTeX draft. A summarized
  dossier, node packet, ledger appendix, or newly written report-like synthesis does not count
  unless it improves, blocks, or creates exact child work for the current thesis draft.
- Phase 10a must classify every checkpoint as exactly one of `thesis_progress_snapshot`,
  `baseline_only_no_material_thesis_delta`, `checkpoint_failed_no_material_thesis_delta`, or
  `objective_delta_blocked_pending_named_research`. Only `thesis_progress_snapshot` counts as
  thesis trajectory progress. The hard veto is: no material thesis-body delta means no
  thesis-progress credit.
- `diff_against_previous_snapshot.md` must record separate TeX and PDF inspection evidence:
  metadata/body classification, changed sections, page impact where available, reader-facing
  concepts newly explained, and thesis-blocking gaps closed or narrowed. A compiled PDF without
  body delta is build evidence only.
- The checkpoint review target is `thesis_trajectory_review`. The critic must answer whether the
  work can become a self-contained academic monograph for a macro-finance reader with no pilot
  history, what the reader can understand now that they could not understand before, which
  pages/sections changed, and which named thesis-blocking gap was closed or narrowed.
- The next MCTS/UCB scorecard must include `thesis_trajectory_feedback`. Branches that improved
  the thesis draft, closed a named thesis-blocking gap, or created exact child work for thesis
  improvement gain value. Branches that produced only local artifacts, labels, or ledgers lose
  value.
- After `baseline_only_no_material_thesis_delta`, Phase 10a must select thesis integration from
  existing artifacts as the next default controller action. Another broad research run requires an
  `objective_delta_blocked_pending_named_research` certificate proving why integration cannot
  honestly improve the thesis yet.
- Two consecutive weak thesis snapshots force `thesis_trajectory_failed_twice_recompute_scoring`;
  Phase 10a must recompute branch scores, split or switch nodes, alter depth/breadth policy, park
  thesis-weak work, or request a human PI decision before continuing.
- Phase 10a closeout review must include target class
  `controller_stop_validity_and_master_drift` in addition to `research_depth_and_duration`,
  `postdoc_substance`, `node_execution`, `chapter_package`, or `mod_candidate_promotion` as
  relevant. Acceptance under those artifact/research targets cannot substitute for stop-validity
  acceptance.
- Blocked status requires proof that safe research, derivation, hypothesis, or diagnostic child
  work was attempted or was impossible under scope. "Useful node completed" is not a valid chapter
  stop certificate.
- Critic target classes are non-transferable:
  ```text
  documented_candidate_model_ACCEPT != diagnostic_candidate_mod_ACCEPT
  node_execution_ACCEPT != chapter_package_ACCEPT
  chapter_package_ACCEPT != final_thesis_artifact_ACCEPT
  mod_candidate_promotion_ACCEPT != thesis_grade_ACCEPT
  ```

## Scope

Allowed:

- collect bounded public evidence needed for the research-salvage and tool-design objective;
- use ResearchAssistant to build source/citation/page/witness packets;
- use MathDevMCP to derive, check, and document propositions;
- use DynareMCP to classify diagnostic candidates, model closure, timing, equation counts, and
  readiness gates;
- write research dossiers and chapter packages under `/tmp/dynaremcp_bgs_real_test`;
- run independent critic reviews on dossiers.

Forbidden unless separately approved:

- clone external repositories;
- install packages;
- run pydsge or production replication code;
- run MCMC, posterior, HMC, or long numerical jobs;
- claim a definitive paper correction;
- claim production Dynare, data, likelihood, or TFP readiness;
- execute `local_bgs_repair`-only work.

## Dossier Units

Create one research dossier per economic block or major disputed object. Initial required dossiers:

1. Original-model atlas and economic mechanism.
2. Notation, timing, units, normalizations, and measurement dictionary.
3. Household block C.52-C.57.
4. Real-side block C.58-C.68.
5. Banking/intermediary block including C.71, C.75, C.76, and C.77.
6. Policy/QE/OBC/lower-bound block including C.80.
7. Measurement/data/likelihood target including Appendix A.
8. Annotated candidate specification and equation-status table.
9. Alternative-world tree and branch-pruning evidence.
10. Dynare `.mod` candidate portfolio and promotion ladder.
11. TFP/state-space/likelihood readiness contract.
12. Tool-design lessons and MCP requirements.

## Required Dossier Schema

Each dossier must contain:

```text
dossier_id:
title:
objective_class: tool_design | research_salvage | local_bgs_repair
objective_rationale:
research_question:
economic_object:
reader_prerequisites:
source_witnesses:
  - paper/page/equation witness
  - YAML/code witness
  - data/documentation witness
  - related-literature witness
target_chapter:
chapter_completion_impact:
chapter_package_requirements_advanced:
chapter_package_requirements_missing:
chapter_readiness_before:
chapter_readiness_after:
notation_and_timing:
equation_inventory:
primitive_assumptions:
competing_hypotheses:
derivation_targets:
propositions_and_proofs:
diagnostic_tests:
rejected_worlds:
surviving_worlds:
implementation_implications:
forbidden_claims:
human_decisions_needed:
tool_design_lessons:
tool_design_requirements:
  - original_failure:
    attempted_remedy:
    result_of_remedy:
    remaining_failure:
    owner_mcp_or_skill:
    schema_or_api_need:
    motivating_case_artifact:
    proposed_acceptance_test:
critic_reviews:
author_responses:
candidate_model_documentation:
  status: not_applicable | candidate | documented_candidate_model | rejected | needs_more_research
  scope:
  equation_inventory_path:
  assumptions_timing_normalization_conventions:
  contradiction_audit:
  source_witness_map:
  competing_and_rejected_worlds:
  mod_or_no_mod_disposition:
  next_test_ladder:
  falsification_or_pruning_rule:
  review_target: documented_candidate_model
admission_status: admitted | revise | blocked_pending_derivation | blocked_pending_evidence |
  blocked_pending_human_judgment | forbidden_local_bgs_repair
target_chapters:
allowed_integration_mode: full_chapter_input | blocked_docket_only
unmet_chapter_package_requirements:
```

## Trial-2 Chapter Package Gate Contract

Every `chapter_package_candidate` must contain:

- model background and economic mechanism;
- notation, timing, unit, and normalization table;
- primitive assumptions;
- equation inventory and equation status table;
- equation derivation or proof obligations;
- proposition/proof packet for mathematical claims;
- evidence citations and witness packets;
- competing hypotheses/worlds;
- rejected worlds with rejection tests;
- surviving worlds with limitations;
- implementation implications and forbidden claims;
- critic review scoped to `chapter_package_candidate`;
- failure/remedy/outcome update.

Admission vetoes:

- placeholder text, TODOs, or "future work" replacing a required element;
- citation-only placeholders without explaining the claim's role;
- diagnostic evidence without stated limitation;
- implementation artifact substituted for derivation/proof substance;
- blocked status without attempted research;
- critic review scoped to `blocked_dossier` when chapter admission is requested.

Implementation artifacts cannot compensate for missing derivation/proof substance. A diagnostic
`.mod`, branch scorecard, symbol table, or residual check may support implementation implications,
but it cannot admit an unproved equation or model block as thesis-grade scholarship.

Minimum research attempts before `blocked_after_research_attempts`:

1. source/equation witness packet or explicit reason no witness can be obtained;
2. notation/timing hypothesis tree;
3. primitive derivation attempt or explicit missing primitive;
4. hypothesis test or explicit missing discriminating evidence;
5. local proposition/proof packet where feasible;
6. failure/remedy/outcome entry describing what succeeded and what still failed.

## Research/Write/Audit Loop

For each dossier:

1. **Research plan**
   - State the research question and objective class.
   - Identify the economic object, required witnesses, and expected proof obligations.
   - If the task is `local_bgs_repair` only, stop unless separately approved.
   - State the research budget for this dossier: at least one branch-conditioned atlas, hypothesis
     tree, primitive-derivation attempt, or diagnostic/proposition packet must be attempted before
     a blocked status can be accepted, unless a veto condition fires immediately.

2. **Evidence collection**
   - Build a source packet with page references, hashes/paths, line witnesses, and reliability
     grades.
   - Use external public evidence in post-doc mode when it is needed and allowed, citing every
     source.
   - Record missing evidence explicitly.
   - If candidate `.mod` files, YAML blocks, problem cards, branch reports, or data contracts
     already exist, use them to build a branch-conditioned evidence object instead of declaring
     "evidence missing."

3. **Thinking and hypothesis formation**
   - Form competing worlds without guessing author intent.
   - Write assumptions as explicit assumption nodes.
   - Define tests that can reject or preserve worlds.
   - Treat notation, timing, scaling, and normalization alternatives as tree nodes. Do not block
     merely because several conventions survive. Build parallel candidate worlds and derive/test
     each feasible world.

4. **Derivation and tests**
   - Derive from primitives where possible.
   - Use MathDevMCP for algebra/sign/timing/log-linearization checks when available.
   - Use DynareMCP for timing, equation inventory, diagnostic `.mod`, and implementation-gate
     checks when relevant.
   - Record failed tests, blocked tests, and what they do or do not prove.
   - For standard DSGE blocks, attempt a candidate primitive derivation using cited textbook or
     literature templates before declaring `blocked_pending_derivation`. Examples include
     household FOCs, portfolio adjustment-cost FOCs, investment adjustment costs, capital
     accumulation, Calvo price/wage Phillips curves, banker balance sheets, market clearing, and
     measurement equations.
   - Use web/public literature evidence in post-doc mode when a standard derivation template is
     needed and network/source permissions allow it. Cite the source and mark the result as
     literature-supported candidate derivation, not paper truth.
   - If the full derivation is too large, derive a reduced candidate or proposition packet and keep
     the parent dossier blocked with admitted local subclaims.

5. **Dossier writing**
   - Write a human-readable dossier, not a log summary.
   - Include model exposition before issue labels.
   - Include propositions/proofs, citations, alternatives, and implementation implications.
   - Every blocked dossier must include a "research attempted" section that explains what was
     tried, what evidence was collected, which hypotheses were tested, which local subclaims were
     admitted, and why further safe progress is not possible in this pass.

6. **Independent critic audit**
   - Critic reviews the dossier as a dissertation chapter admission reviewer.
   - A veto is binding and creates research/evidence/proof work, not prose smoothing.
   - The critic must veto "thin blocked dossiers" when safe research actions remain. A critic veto
     should normally produce another research loop, not immediate stoppage.

7. **Revision loop**
   - Continue until the dossier is `admitted` or precisely blocked.
   - A counted revision must add evidence/proof/diagnostic material, close a gate, reject a world,
     or convert ambiguity into a blocked decision.
   - A dossier may have admitted local subclaims while the parent dossier remains blocked. This is
     the preferred outcome when partial research succeeds but the full chapter gate remains open.
   - A revision that only improves formatting, restates existing blockers, or refreshes a table is
     `local_completion_only` and does not count.

## Research-Agent Default Behavior

Phase 10a agents should behave like entrepreneurial forensic research post-docs, not passive
validators. The default behavior is:

1. Build what can be built from existing artifacts. If candidate `.mod` files exist, create a
   branch-conditioned model atlas rather than blocking the atlas. The atlas must list variables,
   equations, source witnesses, branch membership, timing, excluded equations, closure gaps, and
   promotion status. It may be incomplete, but it should exist as an evidence object.
2. Convert ambiguity into a tree. If notation/timing/normalization is ambiguous, create competing
   nodes and derive/test multiple versions. Do not wait for a single convention before making
   progress.
3. Try standard derivations. Household, real-side, Calvo, banker, market-clearing, and measurement
   derivations are standard enough to attempt as candidate worlds using MathDevMCP and cited
   literature/templates.
4. Score worlds against witnesses. Compare candidate derivations against paper equations, rendered
   page crops, YAML, diagnostic `.mod` files, branch reports, data scripts, and related literature.
5. Admit local propositions. If a full dossier is not ready, admit proved/cited/diagnostic local
   subclaims and keep the parent blocked.
6. Block only after effort. `blocked_pending_derivation` or `blocked_pending_evidence` must mean
   "safe research actions under the current scope were attempted and the remaining work needs new
   evidence, runtime permission, private material, or genuine expert judgment." It must not mean
   "the agent noticed uncertainty."

## Automatic Iteration Budget And Continuation Rule

Phase 10a is not complete after a single useful dossier unless the explicit budget is exhausted or
a true veto fires. The default computation budget is ten substantive research iterations per run
unless the prompt states a different bound. A substantive iteration is one that adds a source
witness packet, notation/timing dictionary, candidate-world tree, derivation/proof packet,
diagnostic implication, rejection test, surviving-world ranking, or critic-reviewed chapter package.

After each iteration, the agent must choose and execute the next highest-value safe research action
without stopping for a handoff. Phrases such as "next best move," "recommended next action," or
"preferred next target" are execution decisions inside the loop, not final answers. The agent may
stop before the budget only when one of the veto conditions below fires, when every remaining action
requires disallowed work, or when the user explicitly asks for status only.

Stop reasonableness is a hard gate on this continuation rule. If the agent can name a safe concrete
next operation that would add evidence, derivation, chapter readiness, `.mod` badge evidence,
hypothesis pruning, or a tool-design requirement, it must not close the run by summarizing that
operation. It must record `required_controller_action` as `continue_current_node`, `split_node`, or
`switch_to_higher_value_node` and then execute the chosen action unless a valid stop proof exists.

If Phase 10 remains blocked, Phase 10a should continue building candidate-world portfolios. A
blocked parent dossier means blocked from singleton final promotion, not blocked from further
forensic research. The closeout for every Phase 10a iteration must record:

- iteration number and remaining iteration budget;
- the next selected research action;
- why the action is safe under scope;
- why it is more valuable than jumping to Phase 10;
- whether the budget requires automatic continuation.

## Frontier Candidate And Fifteen-Node Escalation Rule

When a Phase 10a run reaches its declared budget but Phase 10 remains blocked, the next safe action
is not final thesis assembly. The required escalation loop is:

```text
assemble frontier_monograph_candidate
-> run Claude chapter-depth audit
-> convert every thesis-gate failure into a governed research queue
-> execute the next bounded Phase 10a research budget
-> reassemble and reaudit
```

The current accepted escalation artifacts are:

- `docs/FullRealLifeCaseStudy/10_final_latex/frontier_monograph_candidate_v0.md`;
- `docs/plans/reviews/bgs_frontier_monograph_loop/chapter_depth_audit_matrix.md`;
- `docs/plans/reviews/bgs_frontier_monograph_loop/phase10a_15_round_research_queue.md`;
- `docs/plans/reviews/bgs_frontier_monograph_loop/phase10a_15_round_research_queue.json`.

For the next escalation, the budget is fifteen nodes. The agent must execute all fifteen nodes
unless a true veto fires. A "frontier candidate accepted" result is critique-target acceptance
only; it cannot feed Phase 10 as thesis prose. Merged research nodes must preserve explicit
sub-deliverables and blocker-level acceptance tracing.

## Required Research Attempts Before Blocking

These attempts are required unless unsafe, impossible under permissions, or irrelevant to the
dossier:

- **Model atlas:** build a branch-conditioned atlas from candidate `.mod` files, YAML blocks,
  problem cards, branch ledgers, and scorecards. The atlas may be partial and branch-labeled.
- **Notation/timing/measurement:** build a notation/timing hypothesis tree. Include at least
  beta/gamma conventions, effective-capital conventions, C.57 habit-growth readings, C.75 sign
  worlds, C.77 aggregate-versus-bank-held worlds, and C.80 OBC worlds when relevant.
- **Household block:** attempt primitive household FOCs from utility, budget constraint, habit,
  deposits, and portfolio adjustment costs. If full FOCs are too large, produce proposition packets
  for each FOC or contested normalization.
- **Real-side block:** attempt candidate derivations for investment adjustment costs, capital
  accumulation, utilization, production, resource constraints, and Calvo price/wage Phillips curves
  using standard DSGE references.
- **Banking block:** attempt banker SDF, incentive constraint, old-banker law, new-banker entry,
  aggregation, and market-clearing derivations. Keep paper/YAML/code variants as branch nodes.
- **Policy/OBC block:** derive max/complementarity semantics, source-level placeholder semantics,
  and typed runtime requirements. Do not treat runtime validation as complete unless actually run.
- **Measurement/data/likelihood:** build final-data, static-script, raw-source, missingness,
  observable-order, covariance, and reference-likelihood gates as separate evidence objects.
- **TFP readiness:** attempt a typed state-space contract only after model/data gates have enough
  structure; otherwise record the exact missing model/data objects.

## Blocked-Status Standard

A blocked dossier must state:

- the safe research actions attempted;
- the hypothesis/tree nodes considered;
- the candidate derivations or proposition packets produced;
- tests run and tests blocked;
- admitted local subclaims, if any;
- why remaining work cannot safely proceed in the current pass;
- what additional evidence, tool capability, runtime permission, or expert judgment is needed.

If this information is absent, the critic must classify the dossier as `revise`, not blocked.

## Admission Criteria

A dossier is `admitted` only if:

- it is self-contained for a macro-finance reader;
- all substantive claims are proved, cited, diagnostic, conjectural, review debt, or blocked;
- every mathematical claim has a proposition/proof or an explicit blocked proof obligation;
- every source claim has a witness packet;
- alternative worlds are explicit;
- implementation implications and forbidden claims are stated;
- objective class and objective rationale are present;
- no `local_bgs_repair`-only work was executed without approval;
- critic veto is resolved.

If a dossier cannot pass, it must be labelled with the precise blocked status and a work package for
what would be needed to admit it.

A blocked dossier cannot become a nominal substantive chapter. It may only support a constrained
summary section, blocked-work docket, or appendix entry. The blocked dossier must state exactly
which minimum chapter-package elements are absent: model exposition, notation, equation/status
coverage, proof, citation packet, alternative-world tests, implementation implications, objective
alignment, critic acceptance, or human decision.

## Outputs

- `04_model_note/research_dossiers/dossier_index.md`
- `04_model_note/research_dossiers/<dossier_id>/research_plan.md`
- `04_model_note/research_dossiers/<dossier_id>/source_packet.md`
- `04_model_note/research_dossiers/<dossier_id>/hypothesis_tree.md`
- `04_model_note/research_dossiers/<dossier_id>/derivation_report.md`
- `04_model_note/research_dossiers/<dossier_id>/diagnostic_report.md`
- `04_model_note/research_dossiers/<dossier_id>/chapter_dossier.tex`
- `04_model_note/research_dossiers/<dossier_id>/critic_review.md`
- `04_model_note/research_dossiers/<dossier_id>/author_response.md`
- `04_model_note/research_dossiers/<dossier_id>/admission_decision.md`
- `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`

The acceptance matrix must include one row per dossier with:

- dossier id;
- target chapter(s);
- admission status;
- allowed integration mode: `full_chapter_input` or `blocked_docket_only`;
- exact unmet chapter-package requirements if blocked;
- critic decision;
- next research/proof/evidence action.

## Success Criteria

- Every planned monograph chapter maps to one admitted or precisely blocked dossier.
- Every blocked dossier is marked `blocked_docket_only` and lists exact missing chapter-package
  elements.
- Phase 10 has enough admitted dossiers to assemble a thesis-grade candidate, or the missing
  dossiers are blocked with exact evidence/proof/human-decision requirements.
- If the declared Phase 10a budget is exhausted before thesis-grade readiness, the handoff must
  still say whether Phase 10 should assemble a `partial_thesis_candidate`,
  `frontier_monograph_candidate`, or `blocked_dossier`.
- Every required 50-operation `thesis_snapshot_NN` exists, has a compiled PDF, and has a
  `thesis_trajectory_review`; missing snapshots block Phase 10 handoff unless a valid
  `no_current_thesis_base_certificate` and explicit interim-synthesis instruction exist.
- No final prose is written directly from raw logs when a research dossier is missing.
- The tool-design objective remains central through objective-class governance.
- The independent critic accepts the dossier admission decision or records a binding veto.

## Veto Conditions

- A dossier would require private/restricted evidence.
- A dossier would require unapproved local BGS repair.
- A claim would require definitive paper-correction judgment without enough evidence.
- A proof/test requires unsafe runtime, package installation, or external code execution.
- The critic vetoes and no allowed research/evidence/proof action remains.

## Handoff To Phase 10

Proceed to Phase 10 only when:

- `research_dossier_acceptance_matrix.md` exists;
- every Phase 10 chapter has an admitted or precisely blocked research dossier;
- the critic has accepted the admission status, or the blocked status is exact;
- the monograph assembly plan consumes dossiers, not raw logs.

Proceed to Phase 10 after budget exhaustion even when `thesis_grade_candidate` is not justified if
the handoff identifies enough coherent material for a truthful partial synthesis. In that case,
Phase 10 must choose the strongest defensible output class:

- `partial_thesis_candidate` when at least one coherent block, local proposition family, candidate
  world portfolio, or implementation-diagnostic portfolio can be explained to an academic reader;
- `frontier_monograph_candidate` when the best product is a state-of-frontier synthesis plus a
  research queue;
- `blocked_dossier` when the material remains auditable but not yet reader-facing.

This handoff must include the reason for the label, the chapters/sections that can be written now,
the chapters that remain blocked, and the next research nodes.

This handoff is forbidden unless the current frontier passes
`controller_stop_validity_and_master_drift` and `required_controller_action: valid_stop` for the
handoff decision. If `safe_next_operation_available == true`, the next research nodes are execution
obligations, not a sufficient summary handoff: Phase 10a must return
`continue_current_node`, `split_node`, or `switch_to_higher_value_node` and execute the chosen work
unless a valid stop proof or explicit user-requested interim synthesis exists.

Summary-only next research nodes are not a Phase 10 handoff. A handoff packet that lists next nodes
without proving why they are not safe/in-scope to execute now must be marked
`invalid_premature_under_spend` or `controller_stop_validity_rejected` and returned to Phase 10a
execution.

## Research Corpus Integration Handoff Gate

Phase 10a handoff must prepare research-corpus integration evidence, not only dossiers and frontier
nodes. For every thesis chapter affected by the run, the handoff must include:

```text
research_corpus_integration_delta:
  prior_best_artifact_path:
  source_artifact_path:
  finding_integrated:
  target_chapter:
  claim_status_change:
  reader_facing_value:
  remaining_blocker:
  best_prior_substance_preserved_or_superseded:
  supersession_rationale:
```

If Phase 10a creates chapter-package, node, or synthesis artifacts but does not route them into
specific thesis chapters, the handoff is incomplete. Phase 10 must reject it as
`synthesis_failure_research_corpus_not_integrated` unless a precise blocker explains why the
corpus cannot yet be integrated.

The handoff must also state, per affected chapter, whether the new material preserves or explicitly
supersedes the best prior thesis substance. A handoff that integrates new research-corpus findings
while silently dropping earlier household, banking, real-side, OBC, data, Dynare, or tool-design
substance is incomplete and must be returned for thesis anti-regression repair before Phase 10
assembly.

## Artifact-Disposition Snapshot And Handoff Gate

After a large research corpus exists, this gate applies to every post-corpus
thesis snapshot, every Phase 10a handoff that could support Phase 10 synthesis,
and every candidate labeled `partial_thesis_candidate`,
`frontier_monograph_candidate`, or `thesis_grade_candidate`.

Such snapshots, handoffs, or candidates must produce:

```text
research_artifact_disposition_ledger.md
disposition_fulfillment_audit.md, if a thesis snapshot was written
quantitative_substance_delta_gate.md, if a thesis snapshot was written
human_disagreement_docket.md, if Codex and Claude disagree
final_dominance_verdict.md
```

Default floors for a thesis-synthesis handoff:

```text
N = 200 artifacts reviewed, or all relevant artifacts if fewer than 200 exist
M = 20 artifacts integrated into thesis body
minimum visible thesis-body deltas = 20
minimum new math/proof/table units = 10
minimum new or materially strengthened propositions/negative results = 5
```

Category floors:

```text
banking >= 5
household >= 4
real side >= 3
data/OBC/likelihood >= 3
Dynare/mod >= 2
tool design >= 2
```

Each artifact must receive one disposition:
`integrate_now`, `reject_not_useful_this_round`, `defer_blocked`,
`duplicate_or_superseded`, or `disputed_needs_human_decision`. Batch rejection
or defer decisions are invalid. An `integrate_now` decision is not fulfilled
until the thesis body changes at an exact TeX location. If the quantitative
gate fails, Phase 10a must label the handoff
`failed_substantive_thesis_dominance_or_only_marginal_reauthorship` unless a
human PI explicitly overrides the gate.

`final_dominance_verdict.md` must state quantitative gate verdict,
corpus-integration verdict, objective-output-contract verdict, human override
status, final label, blocking rationale, and next required action. Unmet
category floors fail closed unless there is an explicit written human PI
override. Missing objective-output contract satisfaction blocks
progress-bearing certification. Missing `final_dominance_verdict.md` blocks
progress-bearing synthesis.
