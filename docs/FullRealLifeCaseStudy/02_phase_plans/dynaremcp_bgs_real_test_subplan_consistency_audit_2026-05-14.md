# BGS Real Test Master/Subplan Consistency Audit

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Status: planning audit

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

## Audit Stance

Pretend to be another developer asked to execute the pilot without drifting into unsupported claims
or unsafe external execution.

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

Do not stop merely because human review will eventually be needed. Record review debt and continue
with the highest-value allowed forensic action.
