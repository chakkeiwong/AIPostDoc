# BGS Real Test Master/Subplan Consistency Audit

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Status: planning audit

Review role: `audit_plan`.

This consistency audit is an `audit_plan` under the canonical review-role law in
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It audits whether execution and final-review plans satisfy canonical MCTS/tree-search,
diagnostic `.mod` portfolio, artifact-class, and stop-certificate governance. It does not itself
execute research-tree nodes and must not be rejected merely for not reproducing every controller
table locally when it cites the canonical standard and audits the required criteria.

Plan-governance revision update (2026-05-17):

- The consistency audit now also inherits
  `docs/AIpostdoc/plans/dynaremcp_bgs_master_subplan_revision_plan_ai_postdoc_thesis_gates_2026-05-17.md`.
- The audit target is `plan_governance`.
- Claude Code final review must inspect the actual governing files, not only summaries, patch
  notes, or convergence reports.
- A review based on summary-level material is `critic_scope_invalid`.

Post-Phase-3a update:

- Phase 3a completed only raw-YAML intake and worklist construction.
- A new Phase 3b subplan now gates manual transcription and reviewed comparison before any
  world reconstruction or Dynare test-harness work.
- Downstream phases 4 and 5 were tightened so they cannot treat the Phase 3a worklist as a reviewed
  implementable model specification.

Post-Phase-3b/3c update:

- The user clarified that the key experiment is how far the three-MCP stack can proceed without
  human involvement.
- A new Phase 3c subplan adds automatic evidence triangulation and hypothesis testing.
- The new rule is to assume the author is correct, enumerate plausible interpretations, and call a
  candidate author error only when all plausible author-correct hypotheses fail under recorded
  tests.

Post-Phase-3d forensic reconstruction update:

- The user clarified that the real-life objective is not replication engineering. It is forensic
  model reconstruction from a possibly wrong paper and possibly wrong/non-running implementation.
- The master program and subplans now treat paper, YAML/pydsge code, metadata, and related
  literature as noisy witnesses.
- Implementation is delayed until a closed surviving reconstructed world or deliberately reduced
  closed world exists.
- A new governing procedure is recorded in
  `docs/plans/dynaremcp_bgs_forensic_reconstruction_procedure_2026-05-15.md`.

Post-Phase-5 tree-search update:

- The user clarified that real research often proceeds as bounded tree search rather than linear
  phase gates.
- The master program now includes a forensic model-tree-search loop: unresolved problem cards become
  branch nodes, branches combine hypotheses across nodes, diagnostic `.mod` files are evidence
  instruments, and results flow back into problem cards and branch ledgers.
- Phase 4 now supports branch formulation when no single closed world exists.
- Phase 5 now supports diagnostic branch testing and parallel branch agents when explicitly
  requested by the user. A diagnostic candidate `.mod` is not a final implementation.
- The consistency condition is now: Phase 5 can proceed with a closed world, approved reduced world,
  or declared diagnostic branch set. Claims of final Dynare readiness still require a dominant
  surviving closed world.

Post-Phase-10 thesis-governance update:

- The user clarified that the previous LaTeX report still failed the standard. It was a
  machine-friendly dossier or improved draft, not a thesis-grade academic monograph.
- The plan set now distinguishes the LaTeX monograph program from a narrow `.mod` appendix update.
  The `.mod` candidate portfolio is required, but final-report adequacy also requires model atlas,
  notation dictionary, claim registry, proof-obligation ledger, source/citation audit,
  equation-status table, data/measurement chapter, likelihood/TFP readiness, human-decision docket,
  tool-design lessons, critic review, and thesis-gate review.
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md` controls acceptance labels.
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md` controls the
  LaTeX/reporting execution path.
- Phase 10 cannot begin with prose smoothing. It must first run a monograph-dossier readiness audit
  and create the claim/proof/source/chapter/candidate maps. Missing safe substance becomes queued
  work, not prettier prose.
- The latest governance update makes the critic a hard veto gate and makes audit an admission
  control step, not a post-hoc failure label. A vetoed chapter must return to
  research/proof/evidence work or become a precise blocked-work docket.
- Thesis-grade acceptance now requires at least ten substantive author/critic revision-audit rounds.
  The round count is a floor; after round 10 the loop continues until gates pass or a true stop
  condition fires.
- Thin substantive chapters are invalid. If a chapter has only a few pages of label-driven prose,
  the plans must force expansion through chapter work packages or reclassify it as front matter,
  an index, or a blocked docket.
- The latest meta-governance update requires a Claude Code review loop at the end of execution.
  Claude reviews the master program, Phase 9, Phase 10, thesis governance, monograph plan, and
  completion standard. Codex must audit Claude's review, patch valid concerns, and rerun until
  Claude accepts or ten iterations are exhausted.
- Phase 10a has been added as the missing research-dossier construction phase. It prevents Phase 10
  from trying to research, derive, collect evidence, write, audit, and synthesize all at once.
  Phase 10 now consumes admitted or precisely blocked research dossiers.
- The frontier-monograph loop is now a required intermediate pattern after a Phase 10a budget is
  exhausted while Phase 10 remains blocked:
  `frontier_monograph_candidate -> Claude chapter-depth audit -> governed Phase 10a queue ->
  research execution -> reassemble -> reaudit`.
- The current accepted queue has fifteen nodes under
  `docs/plans/reviews/bgs_frontier_monograph_loop/`. It is a research-execution plan, not a final
  monograph acceptance.
- The candidate-thesis output ladder is now part of the plan set. Full thesis gates control the
  `thesis_grade_candidate` label, not whether Phase 10 should assemble a useful partial scholarly
  candidate after a bounded research budget. Valid output labels are `thesis_grade_candidate`,
  `partial_thesis_candidate`, `frontier_monograph_candidate`, and `blocked_dossier`.

MCTS-style governance update (2026-05-18):

- The master program and subplans must now be rejected if they allow linear phase gating to
  terminally block unresolved research while safe child nodes remain.
- Each selected research node requires exactly three substantive rounds unless a `true_veto`,
  `requires_human_decision`, or `scope_invalid` certificate exists. Any governing file that permits
  admit, block, expand, prune, or requeue before round 3 without such a certificate fails audit.
- Every relevant file must state that safe admissible child nodes force expansion or requeue rather
  than terminal blocking.
- Every relevant file must include or inherit the canonical ordinal UCB-style scorecard from
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`, including exploitation
  terms, epistemic exploration bonus, evidence availability, expected cost, overclaim risk, local
  completion risk, `raw_value`, `ucb_bonus`, `selection_score`, `node_visits`, `parent_visits`, and
  one-sentence justifications.
- Every relevant execution/final-review file must include or inherit the anti-drilling budget law:
  no chapter/problem family above 40 percent of research operations without a concentration
  certificate, at least 25 percent of serious-run operations for safe underexplored nodes with
  plausible chapter value, and frontier recomputation with an exploration pick every five
  operations unless no safe high-uncertainty node remains.
- Every relevant file must include or inherit allowed transitions:
  `frontier -> selected -> round_1_complete -> round_2_complete -> round_3_complete ->
  admitted_local | admitted_chapter_package | expanded | pruned | blocked_after_research_attempts |
  requeued_with_updated_score`, with early terminal transitions only to `true_veto`,
  `requires_human_decision`, or `scope_invalid`.
- Missing node-disposition `.mod` portfolio governance is a veto. Candidate `.mod` files must be
  diagnostic hypothesis artifacts ranked by completeness, soundness, diagnostics, uncertainty, and
  overclaim risk, or replaced by a no-mod certificate.
- Phase 10 and final review artifacts must include a frontier-wide table enumerating every queued
  frontier node and provisional child node with disposition proof and citation lines.
- This consistency audit is an `audit_plan`, not an execution controller. Its audit closure must
  include a role-scoped compliance statement covering every plan/subplan file under review: file
  path, declared file role, role-scoped review status, citation lines, and whether the file requires
  a `.mod` candidate/no-mod certificate check. Omission of any reviewed governing file is automatic
  audit failure. The audit must verify full controller/frontier-proof requirements in
  `execution_plan` and `final_review_plan` files, but may cite the canonical review-role law for
  `audit_plan`, `learning_note`, `review_record`, and `modification_plan` files instead of forcing
  them to reproduce execution-controller tables.
- The final Claude review must include a file-by-file compliance table with one row per modified
  governing file and an explicit "no pre-round-3 shortcut" citation for every `execution_plan` or
  `final_review_plan` row.
- The final Claude review must reject any file that lacks artifact-class distinction among
  documented candidate model, diagnostic `.mod`, implementation-ready `.mod`, partial thesis
  candidate, and thesis-grade report when those classes are relevant to the file.
- Artifact-class distinction required by this audit:
  - `documented_candidate_model`: proves only that one explicit hypothesis world is coherent,
    bounded, ranked, testable, falsifiable, and worth committing to the candidate-model portfolio;
    it does not prove corrected-model, diagnostic `.mod`, implementation, likelihood, TFP, or
    thesis-grade readiness;
  - diagnostic `.mod` candidate: proves only that a declared hypothesis world has a diagnostic
    Dynare representation under explicit assumptions;
  - implementation-ready `.mod` candidate: requires separate implementation gates and does not
    prove paper correctness, thesis-grade reporting, likelihood readiness, or TFP readiness;
  - `partial_thesis_candidate`: reader-facing partial scholarly synthesis with explicit blocked
    sections and forbidden claims;
  - `thesis_grade_candidate`: all thesis gates and critic review pass, but production runtime,
    likelihood/filter, posterior, and TFP claims still require separate gates.

Post-overnight chapter-completion audit update (2026-05-18):

- The audit must now reject any governing file that allows selected-node completion to substitute
  for chapter-package completion.
- Execution and final-review plans must require the chapter-readiness fields:
  `target_chapter`, `chapter_completion_impact`, `chapter_package_requirements_advanced`,
  `chapter_package_requirements_missing`, `chapter_readiness_before`, and
  `chapter_readiness_after`.
- Safe high-value child nodes must inherit `local_round_budget: 3`, depth, max depth,
  parent-chapter-gap, and selection score. A stop certificate must say why chapter gaps remain and
  why remaining child nodes were not selected in the current run.
- Serious-run stop certificates must distinguish `budget_exhausted_frontier_open` from safe
  frontier exhaustion. A declared-operation-budget overnight run can stop on budget exhaustion only
  if the operation budget was honestly spent or the unspent portion is precisely justified. It must
  preserve the scored frontier and next child-node queue rather than implying the research program
  is done.
- The audit must reject fake tick accounting. A serious-run plan must require a valid-tick ledger
  where every tick cites a concrete research artifact and at least one research delta. A plan that
  permits `20 nodes * 5 summarized rounds = 100 ticks` without five artifact-producing actions per
  node fails audit. Serious-run governance must default to at most five primary nodes unless the
  declared operation budget and breadth certificate justify wider selection, and must require
  Claude review target `research_depth_and_duration` or `postdoc_substance` in addition to
  honest-label review.
- The audit must also reject atomized packet-row substitution. A serious-run plan must require a
  `research_operation_manifest` as the budget ledger and treat tick rows as subordinate evidence.
  A plan that permits `6 node packets * 25 packet rows = 150 ticks` to claim a serious overnight run
  without distinct sustained operations fails audit.
- The consistency audit must verify that neither tick-row counts nor elapsed wall-clock time alone
  can certify serious research. Complete ledgers, clean manifests, and honest labels are necessary
  audit evidence only; they cannot establish `research_depth_and_duration`, `postdoc_substance`,
  chapter-package readiness, or thesis-useful substance.
- Stop-certificate rules must be deterministic: thin, atomized, or not-honestly-spent operation
  evidence requires `atomized_packet_batch`, `substance_shortfall`, or
  `budget_not_honestly_spent`, and forbids `budget_exhausted_frontier_open`.
- The audit must now reject any execution or final-review plan that lacks the canonical
  stop-reasonableness and master-drift guard. Required terms include
  `stopping_is_invalid_until_proven_valid`, `controller_stop_validity_and_master_drift`,
  `invalid_premature_under_spend`, `safe_next_operation_available`,
  `next_safe_operation_if_not_stopping`, `stop_validity`, and `required_controller_action`.
- The audit must reject any plan that treats `budget_not_honestly_spent` as valid final closeout
  when declared budget remains, safe frontier is open, no catastrophic blocker fires, and no
  explicit user pause exists.
- The audit must reject summary-only "next best move" handoff. If a safe concrete next operation
  can add chapter readiness, evidence/derivation, `.mod` badge evidence, hypothesis pruning, or
  tool-design requirements, the governing plan must require one of
  `continue_current_node`, `split_node`, or `switch_to_higher_value_node`, not `valid_stop`.
- The audit must reject Claude artifact-quality or honest-label acceptance as a substitute for
  `controller_stop_validity_and_master_drift`. The critic must inspect the controller's intention:
  whether stopping, continuing, splitting, switching, or synthesizing serves the master program.
- The audit must reject local artifact optimization without a drift response. Two consecutive
  controller intervals with no chapter-readiness, `.mod` badge, hypothesis-pruning, or tool-design
  delta must force split, switch, or precise prune/park.
- The audit must reject thesis-trajectory drift. Execution and final-review plans must require a
  `thesis_snapshot_NN` package every 50 valid research operations, including updated current best
  thesis-shaped `.tex`, compiled PDF, chapter gap matrix, claim-registry delta,
  thesis-readiness audit, `thesis_trajectory_review`, scoring feedback, and build log.
- The audit must reject any plan whose drift checks omit the question:
  `Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?`
- The audit must reject any plan that allows research-operation ledgers, candidate-model
  acceptance, diagnostic `.mod` acceptance, honest labels, or stop certificates to substitute for
  thesis trajectory progress.
- The audit must verify that thesis checkpoint verdicts feed back into MCTS/UCB scoring through
  `thesis_trajectory_feedback`, and that two consecutive weak snapshots force score-policy,
  branch-selection, or depth/breadth reconsideration before continued execution.
- The audit must check for a tool-design requirement assigning a future MCP/orchestrator validator
  for `research_operation_manifest`, operation-to-tick mapping, packet-row-substitution checks, and
  a regression fixture that fails the UCB150 pattern.
- The audit must check for a tool-design requirement assigning a future cross-MCP
  `controller_reasonableness_validator` with a regression fixture where 34 valid operations out of
  a declared 150-operation budget, safe frontier open, safe next operation available, no
  catastrophic blocker, and no explicit user pause must return `invalid_premature_under_spend`.
- Audit target classes are non-transferable:
  `documented_candidate_model_ACCEPT != diagnostic_candidate_mod_ACCEPT`,
  `node_execution_ACCEPT != chapter_package_ACCEPT`,
  `chapter_package_ACCEPT != final_thesis_artifact_ACCEPT`, and
  `mod_candidate_promotion_ACCEPT != thesis_grade_ACCEPT`.
- `.mod` candidate promotion must be governed by badge evidence for parse, count, timing,
  residual, steady-state, determinacy, OBC runtime, data contract, and likelihood readiness. Each
  badge must carry status, evidence path, claim limit, and child-node consequence if not passed.
- No-mod certificates are valid only when no honest diagnostic candidate world is sufficiently
  specified and must list missing equations, closures, assumptions, normalizations,
  data/measurement objects, and child nodes needed.
- Tool gaps must become executable requirements with `owner_mcp_or_skill`, `schema_or_api_need`,
  `motivating_case_artifact`, and `proposed_acceptance_test`. A process note that merely says
  "tool gap exists" fails audit.

The audit closure table for this revision must include one row for every modified governing file
and these checks: file role, chapter-completion controller present/inherited, target-class
non-transferability present/inherited, `.mod` promotion badges present/N/A, stop
certificate/frontier proof present/inherited, stop-reasonableness/master-drift guard
present/inherited, `controller_stop_validity_and_master_drift` review present/inherited,
tool-design harvesting present/inherited, and citation lines.

## Audit Stance

Pretend to be another developer asked to execute the pilot without drifting into unsupported claims
or unsafe external execution.

## Trial-1 Failure Veto Checklist

The revised plan set must be rejected if any of these paths remain open:

| Failure mode | Veto check | Required safe condition |
| --- | --- | --- |
| Wrong review target | Any critic prompt can accept a lower target as higher success | Every review declares target class and acceptance is valid only for that class |
| Logs compiled instead of research | Phase 10 can assemble from logs/ledgers without Phase 10a chapter packages | Phase 10a is mandatory and Phase 10 consumes admitted or precisely blocked dossiers only |
| Local completion rewarded | A clean atlas/audit/build/refreshed dossier can promote without substance | Every phase asks `What thesis-grade substance was added?`; none means `local_completion_only` |
| Blocked dossier finish line | `blocked_dossier_accepted` can be final success | Blocked dossier is governance-only and failed thesis gate |
| Frontier candidate finish line | `frontier_monograph_candidate` can be treated as final prose | Frontier candidate is critique-target-only and must feed chapter-depth audit plus research queue |
| Full-thesis failure suppresses synthesis | Phase 10 can stop with no candidate because `thesis_grade_candidate` failed | Failed thesis gates demote the label; after budget exhaustion Phase 10 assembles the strongest truthful candidate or writes a no-synthesis stop certificate |
| Missing chapter gate | Chapters can enter PDF without complete package | Chapter gate requires model background, notation, assumptions, derivation, proposition/proof, evidence, hypotheses, rejected worlds, and implementation implications |
| Mechanical LaTeX generation | Main text can stitch markdown/log fragments | Mechanical assembly is `mechanical_assembly_rejected`; ledgers and logs are appendix material unless rewritten |
| Blocked before research | Agent can document blocker before attempting safe research | Blocked status requires source/evidence, notation/timing, derivation, hypothesis/test, and local proposition attempts when feasible |
| Node completion as chapter completion | Node dossiers or accepted node reviews can feed final prose as chapter packages | Chapter readiness fields, chapter-package gates, and `node_execution_ACCEPT != chapter_package_ACCEPT` are mandatory |
| Role-scoped acceptance inflated | Claude accepts role-scoped execution and that is treated as thesis success | Target-class review law forbids cross-promotion and final artifact review must inspect the assembled document |
| Diagnostic `.mod` overpromotion | A parse/count/timing artifact is described as implementation-ready | Promotion badge table is required and failed/blocked badges create child work packages |
| Tool gaps remain prose | Tool friction is listed without owner/schema/test | Tool-design harvesting law requires executable requirement records with acceptance tests |

## Coverage Check

| Master phase | Subplan | Status |
| --- | --- | --- |
| Phase 0 baseline, permissions, scope | `dynaremcp_bgs_real_test_phase_0_baseline_permissions_scope_2026-05-14.md` | Covered |
| Phase 1 literature intake | `dynaremcp_bgs_real_test_phase_1_literature_intake_2026-05-14.md` | Covered |
| Phase 2 replication-code/data triage | `dynaremcp_bgs_real_test_phase_2_replication_code_data_triage_2026-05-14.md` | Covered |
| Phase 3 equation/assumption ledger | `dynaremcp_bgs_real_test_phase_3_equation_assumption_ledger_2026-05-14.md` | Covered |
| Phase 3b manual transcription/review gate | `dynaremcp_bgs_real_test_phase_3b_manual_transcription_review_2026-05-14.md` | Covered |
| Phase 3c automatic hypothesis frontier | `dynaremcp_bgs_real_test_phase_3c_auto_hypothesis_frontier_2026-05-15.md` | Covered |
| Phase 3d mathematical hypothesis validation | `dynaremcp_bgs_real_test_phase_3d_math_hypothesis_validation_2026-05-15.md` | Covered |
| Phase 4 reconstructed annotated model spec | `dynaremcp_bgs_real_test_phase_4_corrected_annotated_model_spec_2026-05-14.md` | Covered |
| Phase 5 Dynare reconstruction test harness | `dynaremcp_bgs_real_test_phase_5_dynare_prototype_2026-05-14.md` | Covered |
| Phase 6 data/measurement contract | `dynaremcp_bgs_real_test_phase_6_data_measurement_contract_2026-05-14.md` | Covered |
| Phase 7 state-space/likelihood readiness | `dynaremcp_bgs_real_test_phase_7_state_space_likelihood_readiness_2026-05-14.md` | Covered |
| Phase 8 TFP porting plan | `dynaremcp_bgs_real_test_phase_8_tfp_porting_plan_2026-05-14.md` | Covered |
| Phase 9 process recording/backlog | `dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md` | Covered |
| Phase 10a research dossier construction | `dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md` | Covered |
| Phase 10 final review/decision | `dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md` | Covered |
| Thesis-standard governance | `dynaremcp_bgs_thesis_standard_governance_2026-05-16.md` | Controls final-report acceptance |
| Thesis-grade monograph execution | `dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md` | Controls LaTeX/reporting work |

## Consistency Findings

- The subplans preserve the master principle that every claim carries provenance and status.
- ResearchAssistant owns paper intake and evidence export, not mathematical correctness.
- MathDevMCP owns derivation/document audits with explicit certification boundaries, not arbitrary
  proof of the paper.
- DynareMCP owns model construction, data contracts, Dynare diagnostics, and TFP readiness, not
  posterior/HMC claims.
- External source cloning, PDF/code downloads, package installation, and pydsge runtime use are all
  gated by human approval.
- The plan starts safely with Phases 0 and 1 only.
- The pilot workspace remains under `/tmp/dynaremcp_bgs_real_test`; repo commits require a later
  separate plan.
- Phase 3c preserves the no-clone/no-install/no-runtime scope while replacing guessed human-intent
  decisions with explicit competing hypothesis tests.
- Phase 3d extends this into mathematical validation of competing worlds.
- Phase 4/5 are now reconstruction/test-harness phases, not direct implementation phases.
- Phase 4/5 are now also tree-search phases when linear progress blocks: Phase 4 formulates
  branches, Phase 5 tests/prunes branches, and failures loop back to Phase 4.
- Phase 10 is now a monograph production phase, not a final prose polish. It requires a
  monograph-dossier readiness audit, claim registry, proof-obligation ledger, source-to-chapter map,
  model-atlas status file, `.mod` candidate-to-chapter map, chapter acceptance matrix, and
  thesis-gate review.
- Phase 10 also requires chapter admission records, a hard-veto independent critic loop, at least
  ten substantive author/critic rounds, and a record of all vetoes and author responses before a
  thesis-grade claim.
- Phase 10 also requires a separate Claude Code plan meta-review loop before plan readiness or
  completion-standard acceptance can be claimed.
- Phase 10a now owns the research/write/audit loop. Phase 10 owns final assembly, decision, and
  completion gates. This separation closes the earlier failure mode where a report was generated
  from logs and partial ledgers without admitted research dossiers.
- Blocked Phase 10a dossiers can only feed `blocked_docket_only` integration. They cannot satisfy
  admission for a substantive chapter body.
- The final LaTeX report must be self-contained for an academic reader. Raw labels, branch IDs, and
  JSON/problem-card terminology must be translated into economic objects, mathematical statements,
  evidence, and implementation consequences.
- Phase 10 closure must select and defend an output label. If all thesis gates pass, the label can
  be `thesis_grade_candidate`. If coherent partial research exists but some gates fail, the label
  should normally be `partial_thesis_candidate`. If the artifact is mainly a critique target and
  frontier map, the label is `frontier_monograph_candidate`. If the material is too thin for
  reader-facing synthesis, the label is `blocked_dossier`.

## Missing Gaps Found

Two gaps were found and addressed:

- After Phase 3a, the original plan did not distinguish a raw paper-vs-YAML worklist from a
  reviewed equation ledger strongly enough. Phase 3b and patched Phase 4/5 gates close that gap.
- After Phase 3b, the plan still leaned too quickly on human review. Phase 3c closes that gap by
  making ResearchAssistant-led evidence triangulation and explicit hypothesis rejection the next
  step before any human review or implementation.
- After Phase 3d, the plan still retained too much "corrected implementation" language. The
  forensic reconstruction procedure and patched Phase 4-8 subplans close that gap.

Remaining execution risks are represented:

- poor PDF/equation extraction quality,
- ambiguous paper notation,
- unapproved economic timing/sign/normalization choices,
- old external package dependencies,
- data transformation and missing-data ambiguity,
- overclaiming finite likelihood as posterior readiness,
- failing to record process friction.
- treating `.mod` candidate documentation as sufficient for thesis-grade reporting,
- smoothing prose instead of creating missing derivations, citations, or model-atlas content,
- accepting unreviewed chapters or chapters with material review debt,
- relying on LaTeX build success as scholarly adequacy.
- treating critic review as advisory rather than a binding veto,
- stopping after a failed audit instead of looping back into proof/evidence work,
- counting thin substantive chapters as accepted thesis chapters,
- satisfying a ten-round loop with empty or cosmetic review rounds.
- treating Claude Code plan review as optional or advisory,
- failing to patch valid Claude critiques before claiming the master program or completion standard
  is ready.
- counting author/critic rounds or Claude meta-review iterations that only restate, rebut, or
  copyedit without closing gates, adding evidence, patching plans, or converting ambiguity into
  work packages.
- allowing Phase 10 monograph production to drift into `local_bgs_repair` work that does not
  advance tool-design learning or the research-salvage decision.
- bypassing Phase 10a by writing final prose directly from logs, branch ledgers, or partial
  extraction artifacts.
- treating Phase 9 narrative fragments as alternate chapter inputs that bypass Phase 10a dossier
  admission.

## Execution Readiness

Ready for a governed continuation, not for unconditional execution of all remaining phases.
Recommended launch:

1. Treat Phases 0, 1, 2, and 3a as already completed unless evidence is missing.
2. Treat Phase 3b as completed when its artifacts exist.
3. Execute Phase 3c under the existing narrow no-clone/no-install/no-runtime scope.
4. Execute Phase 3d mathematical validation before treating Phase 3c worlds as reconstruction
   evidence.
5. Continue automatically into Phase 4 if Phase 3c/3d identify a surviving reconstructed world,
   tightly scoped surviving subset, or bounded candidate-world/diagnostic-branch set. Hidden
   assumptions are not a stop by themselves; they must become explicit assumption nodes and review
   debt unless they are untraceable or would force an overclaim.
6. Continue automatically into Phase 5 only if Phase 4 explicitly records a closed surviving world,
   deliberately reduced closed world, or diagnostic branch cards with assumptions, exclusions,
   closures, tests, and pruning criteria.
7. Run Phases 6-10 as contract/readiness/report phases even when production claims are blocked.
   Ordinary human-review needs become review debt; only production claims, unsafe execution, or
   unsupported public claims require stopping.
8. For Phase 10, first execute the monograph-dossier readiness audit. Do not write or integrate the
   final LaTeX report until the claim registry, proof-obligation ledger, source-to-chapter map,
   model-atlas status, candidate `.mod` map, and chapter outline exist.
9. Run chapter admission control before drafting. Any chapter missing model exposition, proof
   targets, citation packets, equation/status coverage, alternative-world obligations, or
   implementation implications is `not_admitted` and must become a work package.
10. Continue through safe missing-substance work packages before prose polishing. If the critic
    vetoes, treat the veto as binding and loop back to author work. If the thesis gates still fail,
    produce a `draft_with_review_debt` or `blocked_thesis_dossier` with exact missing work, not a
    report called final.
11. Complete at least ten substantive author/critic revision-audit rounds before any
    `thesis_grade_candidate` label. Continue beyond ten rounds when gates still fail.
12. At Phase 10 closure, run the Claude Code meta-review loop over the master program, Phase 9,
    Phase 10, thesis governance, monograph plan, consistency audit, and completion standard. Codex
    must audit Claude's review, patch valid concerns, and rerun until Claude accepts or iteration 10
    is exhausted.
13. Before Phase 10 assembly, execute Phase 10a. Every substantive chapter must map to an admitted
    or precisely blocked research dossier. If a dossier is missing, return to Phase 10a rather than
    writing around the gap.
14. If a dossier is blocked, require target chapter(s), integration mode `blocked_docket_only`, and
    exact missing chapter-package elements. Blocked dossiers may only populate blocked sections,
    blocked-work dockets, or appendices.
15. Treat Phase 9 handoff prose as preparatory substrate for Phase 10a, not as an alternate route
    into Phase 10 assembly.
16. Count author/critic rounds and Claude meta-review iterations only when they produce measurable
    delta: gate closure, new proof/evidence/diagnostic artifact, concrete blocked/work-package
    decision, tested world rejection, readiness-status change, concrete plan patch, or cited
    evidence that a concern is already satisfied.
17. Require every Phase 9/10 work package and review response to declare
    `objective_class: tool_design | research_salvage | local_bgs_repair`. Do not execute
    `local_bgs_repair`-only work without separate user approval.

Do not start with code cloning or model implementation.

## Veto Summary

Stop and request human direction only if:

- a repo is in unresolved merge state,
- public PDF/code access is not approved and no local witness substitute exists,
- PDF extraction/page evidence lacks usable equation provenance after allowed extraction/page-image
  attempts,
- source clone/download is needed rather than bounded public evidence inspection,
- a correction would need to be claimed as economically intended or definitive,
- a diagnostic branch would require untraceable hidden closure assumptions,
- the branch/iteration budget expands without pruning,
- data semantics would need production approval rather than exploratory assumption nodes,
- runtime work requires old package installation,
- a tool output cannot be traced to evidence,
- final claims would expose restricted artifacts or overstate proof/model readiness.
- Phase 10 would need to call an unreviewed, label-only, or log-like report thesis grade.
- A chapter would be accepted with material review debt or without independent critic review.
- A final report would omit the model atlas, proof-obligation ledger, data/measurement explanation,
  implementation-candidate portfolio, TFP/likelihood readiness, or tool-design lessons.
- A critic veto would be ignored, downgraded to optional advice, or bypassed by the author.
- A substantive chapter shorter than the minimum package would be accepted as thesis material.
- A thesis-grade claim would be made before ten substantive author/critic rounds are logged.
- Claude Code does not accept the governing plan set and completion standard after ten
  meta-review iterations.
- A round/iteration is counted despite being copyediting-only, restatement-only, or rebuttal-only.
- Phase 10 would execute local BGS repair for its own sake without separate user approval.
- Phase 10 would assemble a substantive chapter without an admitted or precisely blocked Phase 10a
  research dossier.
- Phase 10 would use a blocked dossier as a full chapter input instead of `blocked_docket_only`.
- Phase 10 would treat Phase 9 prose as equivalent to an admitted Phase 10a dossier.
- Phase 10 would skip all candidate synthesis solely because the `thesis_grade_candidate` label is
  not justified, despite coherent partial research and an exhausted budget.

Do not stop merely because human review will eventually be needed. Record review debt and continue
with the highest-value allowed forensic action.
