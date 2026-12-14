# BGS Real Test Phase 10 Subplan: Final Review And Decision

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: all three MCPs
Status: governed planning artifact; no execution yet

Governing standard:

- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- This governance file overrides any weaker wording below. A report is not acceptable merely
  because it is more readable than a log bundle, has chapters, or builds to PDF.

## Goal

End the pilot with explicit forensic reconstruction, research, and product decisions, plus a
human-readable LaTeX academic reconstruction that explains the model and the disputed mathematics
for principal-investigator review. The final report must be a scholarly exposition, not a bundle of
logs rendered into PDF. It may be long, and long is good when it preserves evidence, derivations,
alternative hypotheses, and auditability.

The existing Phase 10 generated PDF is a failed draft against the thesis standard unless and until
it passes the governance gates. Phase 10 completion is absolute-standard acceptance, not relative
improvement.

Phase 10 is not only a `.mod` portfolio update and not only a formatting pass. It is the final
execution of the thesis-grade monograph program: model atlas, notation dictionary, claim registry,
proof obligations, source/citation audit, alternative-world tree, Dynare candidate portfolio,
data/TFP/likelihood readiness, human-decision docket, and MCP/tool-design lessons.

Phase 10 is not the primary research phase. The missing research/write/audit work belongs to
Phase 10a:

- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`

Phase 10 may only assemble the final monograph from admitted Phase 10a research dossiers and
precisely blocked dossier summaries. If a substantive chapter lacks a dossier, Phase 10 must send
the work back to Phase 10a rather than summarizing logs.

Blocked dossier summaries do not satisfy admission for a substantive chapter. They may only appear
as constrained blocked sections, blocked-work dockets, or appendices, with exact missing
chapter-package elements.

## Governance

Allowed:

- synthesize phase outputs,
- classify final model status,
- recommend next research and MCP-development work.

Requires human approval:

- publishing or sharing the annotated note,
- committing pilot artifacts,
- declaring a paper correction as definitive,
- starting a new implementation phase.

Forbidden:

- presenting unreviewed corrections as final,
- claiming implementability beyond the evidence,
- treating MCP improvement suggestions as already implemented.
- reverting to paper/code-as-ground-truth framing.
- treating `review_debt` as chapter acceptance,
- treating LaTeX build success as scholarly adequacy,
- calling a report final without independent adversarial critic review.
- treating the critic as advisory when it has vetoed a chapter or global gate.
- presenting thin, label-driven, or two-page substantive chapters as completed thesis chapters.
- stopping after a failed audit instead of converting failures into research/proof/evidence work
  packages and rerunning the audit loop.
- declaring the master program, Phase 9/10 handoff, or completion standard ready before Claude Code
  accepts them in the bounded meta-review loop.

## Inputs

- All phase outputs.
- Phase 10a research dossiers.
- `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`.
- Issue ledger.
- Annotated model note.
- Dynare status.
- TFP port contract.
- MCP improvement backlog.

## Execution Instructions

1. Review phase outputs, issue ledger, branch ledgers, problem cards, derivation reports, data
   contracts, tool-design notes, and existing report drafts.
2. Review Phase 10a research dossiers and
   `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`.
3. Stop final monograph assembly if any substantive chapter lacks an admitted or precisely blocked
   research dossier. Convert that gap into Phase 10a research/write/audit work.
4. For each blocked dossier, verify that the acceptance matrix names target chapter(s), allowed
   integration mode `blocked_docket_only`, and exact unmet chapter-package requirements. Do not use
   a blocked dossier as `full_chapter_input`.
5. Execute the monograph dossier readiness audit from
   `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`.
6. Create or update:
   - `04_model_note/monograph_work/claim_registry.json`;
   - `04_model_note/monograph_work/proof_obligation_ledger.json`;
   - `04_model_note/monograph_work/source_to_chapter_map.md`;
   - `04_model_note/monograph_work/mod_candidate_to_chapter_map.md`;
   - `04_model_note/monograph_work/model_atlas_status.md`;
   - `04_model_note/monograph_work/chapter_outline.md`;
   - `04_model_note/monograph_work/chapter_acceptance_matrix.md`.
7. Do not draft or integrate final prose until every safe compatible missing-substance item is
   executed through Phase 10a or explicitly blocked.
8. Before drafting any chapter, execute chapter admission control from the monograph plan. Each
   substantive chapter needs a work package with model exposition, notation, equation/status
   coverage, claim map, proof obligations, citation packets, alternative worlds, implementation
   implications, objective class, objective rationale, critic admission review, and a backing
   Phase 10a research dossier.
9. Do not admit thin substantive chapters. If a chapter is only a few pages, the critic must veto
   unless it is front matter, an index, or an explicitly blocked-work docket.
10. Write `04_model_note/final_bgs_forensic_reconstruction_report.tex` by assembling admitted
   dossiers and precisely blocked dossier summaries.
11. Build `04_model_note/final_bgs_forensic_reconstruction_report.pdf` if LaTeX tooling is
   available.
11. The LaTeX report must be written for a human academic reader who is not familiar with the whole
   pilot history. It must not rely on raw labels such as "C.75 sign issue" without explaining the
   underlying economics and mathematics.
12. The report must not optimize for brevity. It should include every derivation, proof, witness
   comparison, alternative world, and blocked-test explanation needed for later detective work.
   Use a concise executive summary at the front, but allow the main text and appendices to become
   thesis-length if the evidence requires it.
13. The report must use a multi-chapter academic monograph structure rather than a flat operations
   report. Chapters should separate model background, notation, candidate reconstruction,
   proposition/proof analyses, alternative worlds, implementation status, and tool lessons.
14. Every substantive claim in the main text must be labeled or written so its support status is
   clear:
   - `proved`: derived in the report from stated assumptions;
   - `cited`: supported by cited paper/code/data/documentation/literature witness;
   - `diagnostic`: supported only as a bounded diagnostic artifact;
   - `conjecture`: plausible but not yet proved or cited strongly enough;
   - `review_debt`: needs human review before correction/implementation;
   - `blocked`: cannot advance under current evidence or permissions.
15. The main report body must include:
   - executive academic summary and salvage decision;
   - self-contained summary of the original paper's model and economic mechanism;
   - notation, timing, normalization, and measurement guide;
   - corrected annotated candidate specification, or an explicit statement that only a partial
     candidate frontier exists;
   - proposition-proof sections for each substantive doubtful block;
   - alternative-world sections when several mathematical interpretations remain possible;
   - rejected-world arguments with the exact algebra, timing, dimensional, or closure test that
     rejects each world;
   - Dynare `.mod` candidate portfolio: include every generated candidate file, every branch report
     without a `.mod` file, branch-world meaning, pros, cons, assumptions, diagnostics, blocked
     tests, next-phase tests, and further work required. Do not write "no workable Dynare path"
     without first documenting the candidate portfolio and explaining why each candidate remains
     diagnostic or blocked;
   - TFP and likelihood/filter readiness status;
   - precise human-intervention checklist;
   - MCP/tool-design lessons.
16. Each proposition-proof section must use this structure:
   - reader-facing title, not just an equation label;
   - economic object being studied;
   - original paper expression and source location;
   - code/YAML/literature/data witnesses where relevant;
   - assumptions and symbol mappings;
   - proposition statement;
   - proof or derivation with enough algebra to audit the claim;
   - alternative possible worlds, if any;
   - conclusion: accepted, corrected candidate, branch-dependent, review debt, or rejected mapping.
17. Machine-oriented materials must be appendices or cited source artifacts, not the narrative spine:
   - source/evidence provenance table;
   - external evidence ledger with citations;
   - paper/YAML/code/literature witness ledger;
   - equation and notation ledger;
   - all problem cards;
   - all derivation task cards;
   - all explicit assumption nodes;
   - all candidate worlds and branch cards;
   - full Dynare `.mod` candidate portfolio with one row per generated candidate;
   - next-phase test matrix for ranking, pruning, or promoting `.mod` candidates;
   - all tests and experiments attempted, including blocked tests;
   - review-debt ledger and next hypotheses.
18. Execute the independent critic loop with hard veto power:
   - create `04_model_note/monograph_work/review_rounds/round_01/` through at least `round_10/`;
   - in each round record critic review, author response, work performed, gate outcomes, and
     remaining blockers;
   - in each round classify every work item as
     `objective_class: tool_design | research_salvage | local_bgs_repair` and include
     `objective_rationale`;
   - treat `veto: yes` as binding, not advisory;
   - revise, add evidence, add derivations, demote claims, or block chapters until the critic
     withdraws the veto or a true stop condition fires;
   - do not call the artifact `thesis_grade_candidate` before at least ten substantive rounds have
     completed and all gates pass.
   - count a round as substantive only if it closes a failed gate, adds proof/evidence/diagnostic
     evidence, converts ambiguity into a work package or blocked decision, rejects a world by test,
     or changes implementation/data/TFP readiness with evidence.
19. Forbid `local_bgs_repair`-only work packages unless separately approved by the user. When
    multiple safe missing-substance tasks exist, prioritize tasks that advance both thesis gates and
    tool-design/research-salvage learning.
20. Write `07_process_logs/final_pilot_report.md`.
21. Write final decisions:
   - model reconstruction status,
   - surviving/rejected worlds,
   - paper-error/code-bug candidates,
   - Dynare implementability status,
   - TFP port readiness status,
   - unresolved economic decisions,
   - top MCP gaps.
22. Create final artifact index.
23. Recommend next action:
   - continue model implementation,
   - add missing MCP capabilities,
   - request human economic choices only for items that cannot be further tested as review debt,
   - stop due to insufficient evidence.
24. Before requesting human choices, audit whether the remaining choices are truly mutually
   exclusive. If they are compatible safe next actions, write them as a ranked follow-on action
   queue rather than as a user decision.
25. Before any final acceptance claim, run the thesis-standard governance review and write
    `04_model_note/monograph_work/thesis_gate_review.md`:
   - model atlas gate,
   - equation completeness gate,
   - proof/citation gate,
   - alternative-world gate,
   - implementation gate,
   - human-intervention precision gate,
   - adversarial-review gate,
   - review-debt gate,
   - research-dossier admission gate,
   - chapter-admission/thin-chapter gate,
   - ten-round author/critic loop gate,
   - objective-alignment gate.
26. If any gate fails, label the report `draft_with_review_debt` or `blocked_thesis_dossier`.
    Do not call it final. Convert missing substance into a ranked Phase 10a research dossier or
    proof/evidence work-package list and rerun the author/critic loop unless a true stop condition
    fires.
27. Run an independent Claude Code or equivalent critic as a dissertation examiner with veto power.
    If no independent critic is available, record the report as `unreviewed_draft`; it cannot pass
    Phase 10 as thesis grade.
28. After the Phase 10 content/gate work, run a separate Claude Code meta-review of the governing
    plan set and completion standard:
   - master program;
   - Phase 9 subplan;
   - Phase 10 subplan;
   - thesis-standard governance;
   - thesis-grade monograph plan;
   - consistency audit;
   - current completion standard.
29. Claude Code must review as a skeptical program-design/dissertation examiner and decide
    `accepted`, `revise`, or `blocked`. It must check whether the plan prevents local optimization,
    enforces hard vetoes, requires at least ten substantive author/critic rounds, blocks thin
    chapters, keeps the tool-design objective central, and gives Phase 9/10 executable completion
    criteria.
30. Save each Claude meta-review under
    `04_model_note/monograph_work/claude_plan_meta_review/iteration_NN/claude_review.md`.
31. Codex must audit each Claude review, patch valid or ambiguous concerns in the plan files, and
    save `codex_response.md` and `plan_patch_summary.md` in the same iteration directory.
32. A vetoed Claude iteration counts only if Codex produces a concrete plan-file patch or a cited
    demonstration that the requirement already exists. Rebuttal-only responses do not count.
33. Loop until Claude Code explicitly accepts or until iteration 10. If Claude has not accepted by
    iteration 10, mark Phase 10 `blocked_pending_claude_plan_acceptance` and do not claim the
    plan set, completion standard, or final report is accepted.
34. If Claude does not accept by iteration 10, write
    `04_model_note/monograph_work/claude_plan_meta_review/final_unresolved_meta_review_matrix.md`
    with every remaining Claude concern, attempted patch, cited evidence, current status, and exact
    reason acceptance failed.

## Checks

- Final claims cite artifacts.
- Research conclusions and product conclusions are separate.
- A claim registry, proof-obligation ledger, source-to-chapter map, model-atlas status file, and
  chapter acceptance matrix exist before any thesis-status claim.
- Phase 10a research dossiers and `research_dossier_acceptance_matrix.md` exist before any
  final-report status claim.
- Blocked dossiers are integrated only as `blocked_docket_only`, never as substantive accepted
  chapters.
- Every unresolved blocker has an owner or decision path.
- All assumption nodes and external evidence are included or explicitly excluded with a reason.
- The main report can be read as an academic note without opening JSON logs.
- The report teaches the original model before discussing anomalies.
- Every shorthand issue label is translated into reader-facing economic and mathematical language.
- Every substantive correction or doubt has a proposition/proof or explicit statement that such a
  proof is not yet available.
- Every substantive chapter is backed by an admitted or precisely blocked Phase 10a research
  dossier.
- Every blocked dossier lists target chapter(s), integration mode, and exact missing
  chapter-package elements.
- The report does not omit derivations, alternative worlds, or evidence merely to remain short.
- Every nontrivial claim is proved, cited, diagnostic-only, conjectural, review debt, or blocked.
- Every generated `.mod` candidate is documented with pros, cons, diagnostics, limitations, and
  next tests.
- Branch reports without `.mod` files are documented with the reason no `.mod` was generated.
- The report does not collapse "not implementation-ready" into "no `.mod` exists."
- Data/measurement and TFP/likelihood readiness are explained as separate chapters or sections, not
  as side comments in the Dynare section.
- Tool-design lessons are linked to observed pilot artifacts, not generic frustration.
- No chapter with material review debt is marked accepted.
- Independent critic review exists, has hard veto power, and all vetoes are resolved; otherwise the
  report is explicitly marked `unreviewed_draft`.
- At least ten substantive author/critic rounds are logged before any thesis-grade claim.
- Thin substantive chapters are vetoed or converted into work packages/blocked dockets.
- Every Phase 10 work package and review-round response has objective class/rationale; no
  `local_bgs_repair`-only task is approved without separate user approval.
- Claude Code plan meta-review accepts the master program, Phase 9, Phase 10, and completion
  standard, or Phase 10 is labelled `blocked_pending_claude_plan_acceptance`.
- The acceptance decision cites the thesis-standard rubric rather than relative improvement.

## Outputs

- `07_process_logs/final_pilot_report.md`
- `04_model_note/final_bgs_forensic_reconstruction_report.tex`
- `04_model_note/final_bgs_forensic_reconstruction_report.pdf` if LaTeX builds
- `04_model_note/final_bgs_annotated_model_note.tex`
- `04_model_note/monograph_work/claim_registry.json`
- `04_model_note/monograph_work/proof_obligation_ledger.json`
- `04_model_note/monograph_work/source_to_chapter_map.md`
- `04_model_note/monograph_work/mod_candidate_to_chapter_map.md`
- `04_model_note/monograph_work/model_atlas_status.md`
- `04_model_note/monograph_work/chapter_outline.md`
- `04_model_note/monograph_work/chapter_acceptance_matrix.md`
- `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`
- `04_model_note/monograph_work/thesis_gate_review.md`
- `04_model_note/monograph_work/review_rounds/round_01/` through at least `round_10/`
- `04_model_note/monograph_work/chapter_work_packages/`
- `04_model_note/monograph_work/claude_plan_meta_review/`
- `04_model_note/monograph_work/objective_class_ledger.md`
- `05_dynare_model/final_or_blocked_dynare_status.md`
- `06_tfp_contract/final_tfp_port_decision.md`
- `07_process_logs/final_artifact_index.md`

## Success Criteria

- Final decision is explicit.
- Next steps are ranked.
- Research claims remain conservative.
- The LaTeX report is detailed enough to reconstruct the model, the mathematical doubts, the
  candidate corrections, and the implementation blockers without the chat transcript or raw logs.
- A reader with macro-finance training but no pilot history can understand the original mechanism,
  the disputed equations, and the proposed next academic decisions.
- Long-form completeness is preferred over compactness whenever the extra material improves
  forensic review or later implementation.
- The report contains a complete model atlas or explicitly fails as `blocked_thesis_dossier`.
- The report contains an equation-by-equation status table for all implementation-relevant model
  equations or explicitly fails as `blocked_thesis_dossier`.
- All material review debt is converted into precise proof/evidence/human-decision work packages.
- Every missing research substrate is routed to Phase 10a rather than being patched by prose.
- The critic has no unresolved veto and the author response log shows at least ten substantive
  revision-audit rounds before acceptance.
- No thin substantive chapter is counted as accepted.
- Objective-alignment gate passes: Phase 10 did not drift into unapproved local BGS repair.
- Claude Code has explicitly accepted the governing plan set and completion standard after Codex
  audits and patches, or the phase is blocked with `blocked_pending_claude_plan_acceptance`.

## Veto Conditions

- Stop if final evidence is contradictory.
- Do not stop merely because human review is needed later; write the evidence and assumptions for
  review. Stop only if a core conclusion would require an unsupported definitive claim.
- Stop if final report would expose restricted or large artifacts.
- Stop final assembly if a substantive chapter lacks an admitted or precisely blocked Phase 10a
  research dossier.
- Stop finalization only if the critic vetoes after at least ten substantive rounds and no allowed
  proof/evidence/revision action remains. Before ten rounds, a veto is a work order, not a stopping
  reason.
- Stop finalization if the Claude Code meta-review loop reaches ten iterations without acceptance.
- Stop local BGS repair work unless the user separately approves BGS repair as an objective.

## Completion

After Phase 10, decide separately whether to create repo-local summaries, sanitized fixtures, or MCP
implementation plans.
