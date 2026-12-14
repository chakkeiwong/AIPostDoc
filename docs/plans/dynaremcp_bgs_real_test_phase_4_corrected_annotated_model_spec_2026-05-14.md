# BGS Real Test Phase 4 Subplan: Reconstructed Annotated Model Specification

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tool: MathDevMCP
Status: governed planning artifact; no execution yet

Review role: `execution_plan`.

This subplan is an `execution_plan` under the canonical review-role law in
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It must carry or inherit full controller, transition, stop-certificate, diagnostic `.mod`
candidate, and artifact-class governance for Phase 4 branch/specification work.

## Goal

Turn the equation/world ledger into a coherent annotated reconstruction packet that can guide later
Dynare testing and TFP porting. The output is a tested model-world specification, not a claim that
the paper or pydsge code is correct.

Revised tree-search framing:

- Phase 4 is also responsible for formulating candidate branches when no single closed world is
  established.
- A branch is a candidate forensic guess: a combination of choices across unresolved problem cards,
  assumptions, exclusions, and closures.
- The Phase 4 output may therefore be either a reconstructed model-world specification or a branch
  ledger for Phase 5 diagnostic testing.

MCTS-style node governance for Phase 4:

- Phase 4 branch formulation is now governed by research-tree nodes, not by a one-pass branch list.
  Each unresolved reconstruction issue becomes a node with hypothesis worlds, witnesses,
  derivation targets, diagnostics, `.mod` relevance, thesis value, uncertainty, dependency unlock,
  implementation unlock, cost, overclaim risk, selection score, depth, children, and status.
- Selected Phase 4 nodes run exactly three rounds unless a `true_veto`,
  `requires_human_decision`, or `scope_invalid` certificate is written: evidence/hypotheses,
  derivation/diagnostics, then branch packet plus critic review.
- No Phase 4 node may be admitted, blocked, expanded, pruned, or requeued before round 3 unless the
  early-stop certificate proves `true_veto`, `requires_human_decision`, or `scope_invalid`.
- Allowed transitions are `frontier -> selected -> round_1_complete -> round_2_complete ->
  round_3_complete -> admitted_local | expanded | pruned | blocked_after_research_attempts |
  requeued_with_updated_score`, with early terminal transitions only to `true_veto`,
  `requires_human_decision`, or `scope_invalid`.
- Safe admissible child nodes force `expanded` or `requeued_with_updated_score`, not terminal
  blocking. If a reconstruction branch is not closed but has testable child worlds, Phase 4 must
  expand or requeue those worlds rather than stop.
- Node selection must use the canonical ordinal UCB-style score in
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`. Phase 4 branch cards must
  record `raw_value`, `ucb_bonus`, `selection_score`, `node_visits`, `parent_visits`, and
  one-sentence justification for every scorecard field, including `chapter_completion_impact`,
  `mod_candidate_unlock`, `uncertainty_reduction`, `exploration_bonus_capped`,
  `evidence_availability`, `local_completion_risk`, and the standard cost/overclaim fields.
- Phase 4 must enforce the anti-drilling law: high-value means thesis/chapter/`.mod`/pruning/tool
  value plus epistemic frontier value. A familiar or easy reconstruction branch cannot monopolize
  the run without a concentration certificate, and safe underexplored reconstruction worlds must
  receive exploration picks when their expected chapter value is plausible.
- Candidate-world branches must declare whether a diagnostic `.mod` node is possible before Phase
  5. If possible, the branch card must include the candidate `.mod` hypothesis, assumptions,
  completeness and soundness expectations, expected diagnostics, and overclaim risks. If not
  possible, write a no-mod certificate with exact missing equations, closures, or witnesses.
- Phase 4 stop/review artifacts must include a frontier-wide table enumerating every queued
  reconstruction node and provisional child with node id, parent id, depth, status, rounds used,
  disposition proof, citation lines, and `.mod` candidate/no-mod requirement.
- Artifact classes remain distinct: a diagnostic `.mod` candidate is a test instrument; a Phase 4
  branch ledger is not a documented candidate model, implementation-ready model, partial thesis, or
  thesis-grade report unless the corresponding gate and critic target pass.
- Phase 4 may commit a branch to the candidate-model portfolio as `documented_candidate_model`
  only when the branch card contains declared scope, equation inventory, assumptions, timing,
  units, normalizations, convention choices, closure choices, source/witness map, competing and
  rejected worlds, contradiction audit, claim limits, uncertainty, `.mod`/no-mod disposition,
  next-test ladder, and falsification/pruning rule. This commit is branch-local and must create or
  preserve child nodes for remaining safe tests.

Post-overnight chapter-readiness handoff:

- Phase 4 branch/specification nodes must state how the candidate world advances a chapter package,
  not only whether it is testable in Dynare. Each branch/specification card must include:
  ```text
  target_chapter:
  chapter_completion_impact:
  chapter_package_requirements_advanced:
  chapter_package_requirements_missing:
  chapter_readiness_before:
  chapter_readiness_after:
  ```
- If a branch resolves a local equation mapping but leaves model background, notation, primitive
  derivation, witness citations, or implementation implications missing, it is `admitted_local`
  only. Phase 4 must create child nodes for the missing chapter requirements instead of presenting
  the branch as chapter-ready.
- Branch cards that are implementation-relevant must also declare `.mod` candidate implication:
  diagnostic candidate possible, no-mod certificate required, or not `.mod`-relevant. This
  disposition feeds Phase 5 and the monograph `.mod` chapter.
- Safe high-value child nodes inherit `local_round_budget: 3`, depth, max depth,
  parent-chapter-gap, and selection score. Phase 4 may stop only with a stop certificate showing
  chapter gaps, remaining child nodes, and why no safe child work remains in the current run.
- A Phase 4 critic review scoped to `node_execution` or branch formulation cannot certify
  `chapter_package` or final thesis quality.

Five-class artifact-governance matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | One Phase 4 hypothesis world is coherent, bounded, ranked, testable, falsifiable, and worth committing to the candidate-model portfolio. | Corrected model, diagnostic `.mod` existence, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `documented_candidate_model` |
| diagnostic `.mod` candidate | One explicit Phase 4 hypothesis world is specified enough for a Dynare diagnostic instrument or Phase 5 handoff. | Corrected model, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | A later Phase 5 branch passes separate implementation gates for closure, timing, assumptions, normalizations, diagnostics, and hidden-assumption audit. | Thesis-grade exposition, paper correctness, production likelihood, data readiness, or TFP readiness. | `implementation_ready_candidate` |
| partial thesis candidate | A reader-facing synthesis exists with proved/cited/diagnostic claims, conjectures, competing worlds, blocked claims, and next tests. | Full thesis completion, corrected model, or implementation readiness. | `partial_thesis_candidate` |
| thesis-grade report | All chapter package gates and final critic gates pass. | Production runtime, data, likelihood, or TFP claims unless separately proven. | `thesis_grade_candidate` |

Phase 4 must preserve the research-salvage objective. The question is whether a useful mechanism can
be reconstructed into a defensible model-world or reduced model-world for further evaluation, not
whether the original paper/code can be made to appear consistent.

Phase 4 is conditional. It must not run merely because Phase 3a produced a raw-YAML worklist or
because Phase 3b linked paper equations to YAML witnesses. Proceed only after Phase 3c/3d identify a
surviving reconstructed world, deliberately scoped surviving subset, or a bounded set of candidate
branches worth testing diagnostically.

Update after Phase 3c:

- Phase 3c may justify only a narrow automatic annotated-spec subset.
- Proceed without human involvement only for `auto_certified` or tightly scoped
  `auto_high_confidence` components recorded in
  `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3c_auto/hypothesis_issue_ledger.json`.
- Do not call this a full reconstructed model specification. The output must be labeled
  `Phase 4-auto-subset` and must explicitly exclude `auto_hypothesis`, `blocked_no_human`,
  `candidate_author_error`, data-semantics, OBC/ZLB, and full Dynare-readiness claims.

Forensic reconstruction update:

- For every block, separate paper witness, code/YAML witness, derived world, literature-supported
  world, rejected worlds, and surviving world.
- A "correction" is a reconstructed-world claim with tests, not a guess about author intent.

## Governance

Allowed:

- reorganize reviewed ledger entries into model blocks,
- write derivation explanations and correction notes,
- run MathDevMCP audits over labeled claims,
- build a local PDF if LaTeX tooling is available.

Requires later human review before correction, public claim, or final implementation:

- declaring a correction as economically intended or definitive,
- choosing a final model reduction when the full system is blocked,
- declaring a block ready for final Dynare implementation,
- promoting Phase 3c/3d partial worlds to a full reconstructed model.
- treating a diagnostic branch as the paper's intended model.

Does not require prior human approval:

- collecting bounded public external evidence needed for the witness/problem/branch ledger, provided
  the source is cited and summarized for later review;
- turning a hidden economic assumption into explicit assumption nodes, provided no assumption node
  is treated as truth without tests;
- marking a candidate issue as review debt;
- deriving a candidate primitive artifact;
- creating diagnostic branch cards or diagnostic `.mod` instruments when all assumptions and
  limitations are explicit;
- running local algebra, symbolic, timing, dimensional, closure, or witness-consistency checks.

Forbidden:

- burying unresolved choices in prose,
- presenting diagnostic MathDevMCP output as proof,
- editing the original paper/source package,
- treating paper or code witnesses as ground truth,
- smoothing over problem cards so that the annotated note looks more complete than the evidence
  supports,
- generating one neat branch while ignoring plausible alternatives that should be tested or pruned.

## Inputs

- Phase 3 issue ledger.
- Phase 3b manual transcription and reviewed comparison ledger.
- Annotated model note draft.
- Assumption manifest and temporal audits.
- Phase 3c/3d world hypothesis and mathematical validation ledgers.

## Execution Instructions

1. Organize `bgs_annotated_model_note.tex` into blocks:
   - households,
   - firms,
   - banking/intermediation/QE,
   - policy,
   - market clearing,
   - shocks,
   - measurement,
   - data transformations,
   - parameter definitions.
2. For each block include:
   - original paper expression,
   - code/YAML witness expression,
   - derived expression or derivation target,
   - related-literature analogue when available,
   - reconstructed expression for the surviving world,
   - surviving/rejected worlds,
   - evidence,
   - issue IDs,
   - Dynare notes,
   - TFP notes.
3. Run MathDevMCP label lookup/search/audit over the note.
4. Build a cross-world blocker checklist.
5. Optionally build the LaTeX note PDF.
6. For every unresolved or newly discovered problem, update the problem card rather than patching
   the prose locally.
7. Add a short "salvage decision" section:
   - useful economic point currently visible,
   - minimum defensible reconstructed world,
   - blockers to a working prototype,
   - whether continued evaluation is justified.

Automatic primitive-derivation continuation:

1. Treat "primitive derivation required" as an automatic Phase 4 work order, not as a stop condition.
2. For each such blocker, create or update a derivation task card linked to the problem card and any
   affected branch.
3. Continue automatically if the derivation can use existing witnesses and local reasoning only:
   - FOCs,
   - laws of motion,
   - balance sheets,
   - aggregation conditions,
   - complementarity/OBC systems,
   - measurement equations,
   - shock processes,
   - state-space maps,
   - likelihood/filter objects.
4. For each derivation task, formulate competing worlds, write explicit assumptions/mappings, and
   run allowed algebra, dimensional, timing, closure, or witness-consistency tests.
5. Update the problem card with `derived`, `rejected`, `surviving_world`, or
   `blocked_by_missing_evidence` status.
6. If external evidence is needed, collect bounded public evidence, cite it, and update the external
   evidence ledger rather than stopping.
7. If a hidden economic assumption is needed, create explicit assumption nodes and carry each
   plausible assumption set as a branch choice rather than stopping.
8. Mark the task blocked only if the local derivation/evidence frontier is exhausted or would
   require private sources, large downloads, external runtime execution, destructive repo actions,
   untraceable assumptions, or an overclaim.

Tree-search branch formulation instructions:

1. If no single closed world exists, select the top unresolved problem cards and generate a bounded
   branch set.
2. Default branch budget: 3-5 branches per iteration and 4-5 iterations total unless the user
   approves more.
3. Branches should combine plausible choices across nodes such as:
   - C.80 literal max/ZLB vs shadow-rate/OBC vs inactive/specialized constraint;
   - C.76 literal paper vs YAML witness vs derived banker-balance-sheet law vs reduced banking
     block;
   - C.56 required FOC vs redundant condition vs specialized away vs missing-code equation;
   - Appendix A formula-only vs YAML-observable vs standard macro-data convention.
4. For each branch, create a branch card with:
   - branch id and iteration;
   - problem-card choices;
   - included/excluded equations;
   - assumptions and closures;
   - assumption-node IDs for hidden economic choices;
   - witness support and contradictions;
   - primitive derivations required;
   - derivation task cards attempted or queued;
   - expected diagnostics and expected failure modes;
   - overclaim guardrails.
5. Mark branches as `candidate_world`, `documented_candidate_model_candidate`,
   `candidate_closed_world`, or `diagnostic_branch`.
6. A branch may be committed to the documentation portfolio as `documented_candidate_model` only
   after the candidate-model documentation gate passes. The commitment record must explain why
   further safe exploration is unlikely to change the branch's label, ranking, or claim boundary,
   and must list remaining child tests rather than hiding them.
7. A branch may go to Phase 5 if it is explicitly diagnostic and has enough closure assumptions for
   tests. This does not mean the model is corrected or implementation-ready.
8. If branch formulation reveals missing primitives, run the automatic primitive-derivation
   continuation before declaring Phase 5 blocked. Document both attempted derivations and remaining
   missing artifacts.

Phase 4-auto-subset instructions:

1. Read the Phase 3c hypothesis ledger.
2. Select only `phase4_eligible=true` items.
3. Create `04_model_note/phase4_auto_subset/bgs_auto_subset_annotated_note.tex`.
4. For each item, include:
   - paper expression,
   - YAML counterpart,
   - surviving hypotheses,
   - automatic status,
   - explicit exclusions.
5. Create `04_model_note/phase4_auto_subset/model_block_status.json`.
6. Create `04_model_note/phase4_auto_subset/phase5_readiness_decision.md` stating whether Phase 5 is
   justified. Under the current no-human/no-runtime pilot, Phase 5 should remain blocked unless the
   subset is sufficient to form a standalone prototype without undocumented closures. Under the
   revised tree-search mode, Phase 5 may instead proceed with `diagnostic_branch` cards if each
   branch declares its assumptions, exclusions, closures, and tests.

## Checks

- All reconstruction claims point back to issue/world IDs.
- All reconstruction claims point back to problem cards when they resolve or depend on an anomaly.
- All unresolved choices appear in `human_review_checklist.md` or a cross-world blocker checklist.
- The note can be used as a reconstruction packet without consulting hidden conversation context.
- Source quotes, YAML implementation conventions, pilot hypotheses, and reconstruction claims
  are visibly distinct.
- Paper witness, code witness, derived world, and surviving reconstruction are visibly distinct.
- No block is marked implementation-ready solely because a YAML counterpart exists.
- If tree-search mode is used, every Phase 5 branch has a branch card and problem-card links.

## Outputs

- `04_model_note/bgs_annotated_model_note.tex`
- `04_model_note/bgs_annotated_model_note.pdf` if built
- `04_model_note/model_block_status.json`
- `04_model_note/human_review_checklist.md`
- `02_mathdev/model_note_audit.json`
- `04_model_note/phase4_auto_subset/bgs_auto_subset_annotated_note.tex`
- `04_model_note/phase4_auto_subset/bgs_auto_subset_annotated_note.pdf` if built
- `04_model_note/phase4_auto_subset/model_block_status.json`
- `04_model_note/phase4_auto_subset/phase5_readiness_decision.md`
- `04_model_note/branch_ledger.json`
- `04_model_note/branch_iteration_plan.md`

## Success Criteria

- The annotated note specifies a surviving world or explicitly reduced surviving subset.
- The note explains how the surviving world supports a research-salvage decision.
- Major equations have witness/world/test statuses.
- No reconstruction is code-only.
- For Phase 4-auto-subset, the note is explicitly a partial annotated evidence packet, not a full
  reconstructed model. Phase 5 may proceed only as diagnostic branch testing unless a standalone
  prototype can be built without undocumented equations or closures.
- For tree-search mode, Phase 5 is justified only for diagnostic candidate branches, not final model
  implementation.

## Veto Conditions

- Do not stop merely because major equilibrium conditions remain ambiguous; first turn the ambiguity
  into problem cards, derivation task cards, explicit assumption nodes, and branch choices.
- Do not stop merely because a primitive derivation is required; first run the automatic
  primitive-derivation continuation.
- Stop if human review rejects a correction needed for final implementation. For exploratory
  branches, record the rejected world and continue with surviving worlds if any remain.
- Stop if the note cannot distinguish source quote from pilot correction.
- Do not stop merely because Phase 3c/3d did not identify a single surviving reconstructed
  subset/full path. Formulate bounded candidate worlds or diagnostic branches when enough witness
  evidence exists.
- Do not stop merely because Phase 3c does not identify `auto_certified` or scoped
  `auto_high_confidence` components. Continue with explicitly labeled hypotheses/review debt if
  they can be tested without overclaiming.
- Stop if the subset note would imply full Dynare implementability.
- Do not stop merely because candidate branches require hidden closures, unstated assumptions, or
  economic judgment; first make them explicit assumption nodes and test/prune them where possible.
  Stop only if the needed assumption cannot be made traceable or would support an overclaim.
- Stop if the branch budget is exploding without pruning criteria.

## Handoff To Phase 5

Proceed with either:

- a closed surviving reconstructed world;
- a deliberately reduced closed world; or
- a bounded set of `diagnostic_branch` cards for tree-search testing.

Do not hand off a branch as a corrected model. Hand it off as a diagnostic instrument for evidence
collection and pruning.
