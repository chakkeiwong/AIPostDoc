# BGS Master/Subplan Revision Plan: AI-Postdoc Thesis Gates

Date: 2026-05-17
Project root: `/home/chakwong/python/DynareMCP`
Status: planning artifact; no execution of revised BGS research work yet

## Purpose

Revise the BGS real-life pilot master program and subplans so the next execution cannot repeat the
Trial-1 failure mode:

- the review target was wrong;
- logs and ledgers were compiled instead of research being done;
- local completion was rewarded;
- `blocked dossier accepted` became a finish line;
- no chapter-level gate controlled final LaTeX entry;
- the report generator behaved mechanically;
- the agent did not consistently research until substance existed.

This plan is about revising the governing program. It is not a plan to repair BGS, debug pydsge, or
produce the thesis itself.

## Controlling Evidence

Read before revising any plan:

- `docs/AIpostdoc/reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`
- `docs/AIpostdoc/reviews/ai_postdoc_record_audit/convergence_report.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/AIpostdoc/templates/research_agent_template_postdoc_behavior_2026-05-16.md`

The revision must preserve the central Trial-1 conclusion:

> Governance/documentation success is not research success. A blocked dossier accepted under a
> limited review target is not thesis-grade progress.

## Files To Revise

Primary governing files:

- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`

Secondary phase plans to patch only if they contain weaker language:

- Phase 3c/3d hypothesis-validation plans;
- Phase 4 annotated spec plan;
- Phase 5 Dynare prototype plan;
- Phase 6 data contract plan;
- Phase 7 likelihood readiness plan;
- Phase 8 TFP plan.

## Design Principle

The master program must become a chapter-first AI-postdoc experiment.

The default loop is:

```text
choose narrow chapter block
-> collect source witnesses
-> define notation/timing
-> derive from primitives
-> form competing worlds
-> test/reject/survive worlds
-> write proposition/proof packet
-> create diagnostic implementation artifact if justified
-> write chapter package
-> adversarial thesis review
-> revise through research, not polish
-> admit chapter or block with exact missing substance
```

Final monograph assembly is allowed only after admitted chapter packages exist. A blocked dossier is
an evidence docket, not an accepted chapter.

## Global Invariants To Add To The Plan Set

Every revised governing plan must inherit these invariants explicitly.

### Invariant 1: Research Until Substance Exists

No downstream phase may treat blockage, reviewability, readability, evidence preservation, or
assembly readiness as a substitute for missing chapter substance.

If a required chapter element is missing, the next action is research/write/audit work unless a true
veto fires. A phase may close as blocked only after it records the safe research actions attempted,
the local subclaims admitted, and the exact remaining missing substance.

### Invariant 2: Local Completion Does Not Promote

Every phase-end audit must answer:

```text
What thesis-grade substance was added?
```

Allowed answers include:

- new source witness packet;
- new notation/timing dictionary;
- new primitive derivation;
- new proposition/proof;
- rejected or surviving hypothesis world with test;
- diagnostic branch evidence tied to a chapter claim;
- chapter-specific scholarly prose accepted by critic.

If the answer is "none", the phase receives status `local_completion_only` and cannot promote work
to the next thesis gate. A locally defensible atlas, audit, table, PDF build, or refreshed dossier
is not enough.

### Invariant 3: Chapter Admission Is All-Or-Blocked

A chapter package is not admissible if any required field is replaced by:

- placeholder text;
- TODOs;
- "future work" in place of current derivation or proof;
- citation without explaining the claim's role;
- diagnostic artifact without explaining its limitations;
- implementation artifact in place of mathematical derivation;
- blocked statement without research attempts.

Implementation artifacts cannot compensate for missing derivation/proof substance. A `.mod` file,
symbol table, residual check, or branch scorecard may support implementation implications, but it
cannot make an unproved model equation academically admitted.

### Invariant 4: Scholarly Synthesis Beats Markdown Import

The LaTeX main text must contain synthesized claims, argument flow, definitions, proofs, and
chapter-specific prose. Markdown fragments, logs, ledgers, tables, branch reports, and review notes
may be cited or placed in appendices only after their role in the main argument is explained.

Reject any main-text chapter that promotes appendix material into the narrative without scholarly
rewriting.

### Invariant 5: Reviewer Must Inspect Governing Files

Claude Code must audit the actual revised governing files, not only summaries, patch notes,
convergence reports, or status memos. A review based only on compiled status reports is invalid and
must be labelled `critic_scope_invalid`.

## Failure-To-Plan Patch Matrix

| Trial-1 failure | Master/subplan patch | Acceptance test |
| --- | --- | --- |
| Review target was wrong | Every review prompt must declare target class: `evidence_docket`, `blocked_dossier`, `chapter_package_candidate`, `thesis_grade_candidate`, or `plan_governance`. Review acceptance is valid only within that class. | Search plans for critic/review instructions; every review has target-class and overpromotion rule. |
| Logs compiled instead of research | Phase 10a becomes mandatory before Phase 10 and must produce research artifacts, not only admission decisions. | Phase 10 refuses to assemble if a chapter lacks source witness, derivation/proof, hypothesis tree, and chapter package status. |
| Local completion rewarded | Each phase/subphase must include global objective check: did this add research substance or only a local artifact? | Phase completion template includes governance/research/tool-design outcome lanes. |
| Blocked dossier became finish line | `blocked_dossier_accepted` means governance pass and thesis failure. It triggers research/chapter queue unless a true veto fires. | No plan may use blocked dossier acceptance as final success. |
| No chapter-level gate | Add chapter gate contract from the Trial-1 experiment record to Phase 10a and Phase 10. | Every substantive chapter requires model background, notation, assumptions, derivation, proposition/proof, evidence, hypotheses, rejected worlds, and implementation implications. |
| Generator too mechanical | Monograph plan must forbid importing markdown fragments as main narrative unless synthesized into chapter prose with claim/proof/citation support. | LaTeX generation phase includes synthesis standard and appendix/main-text separation. |
| No research-until-substance phase | Phase 10a must require attempted research before blocked status: evidence search, primitive derivation, hypothesis tree, diagnostic branch where admissible. | Blocked status schema includes research attempts, local subclaims, remaining missing substance. |

## Revision Phases

### Phase R0: Baseline Audit

Goal: identify every place where the current plans still permit the old failure mode.

Instructions:

1. Read all primary governing files.
2. Search for phrases that can overpromote weak artifacts:
   - `accepted with limitations`;
   - `final report`;
   - `complete`;
   - `blocked dossier`;
   - `review debt`;
   - `builds cleanly`;
   - `summary`;
   - `assemble`;
   - `synthesize phase outputs`.
3. Record whether each phrase is safe, unsafe, or ambiguous.
4. Create a patch checklist mapping each unsafe/ambiguous phrase to one of the Trial-1 failures.

Outputs:

- `docs/plans/dynaremcp_bgs_plan_revision_audit_2026-05-17.md`

Success criteria:

- Every primary plan has been audited.
- Every old-failure mode has at least one planned patch.

### Phase R1: Master Program Patch

Goal: make the master program itself impossible to misread as a linear run ending in a blocked
dossier.

Required edits:

1. Add a controlling section: `Trial-2 AI-Postdoc Chapter-First Revision`.
2. Link to the canonical Trial-1 experiment record.
3. Define outcome lanes:
   - governance;
   - research;
   - tool-design.
4. Declare that the master objective is to validate the AI-postdoc workflow by producing at least
   one admitted chapter package before any final monograph attempt.
5. Add review target class law.
6. Add blocked-dossier demotion law.
7. Add safe-action/research-until-substance law.
8. Add final assembly veto:
   - no admitted chapter package, no final monograph.
9. Add `local_completion_only` veto as a master-program status.
10. Add requirement that every subplan explicitly inherits the five global invariants in this
    revision plan.

Tests:

- `rg -n "Trial-2 AI-Postdoc|review target|blocked_dossier|chapter package|governance.*research.*tool" <master>`
- Manual audit verifies that blocked dossier acceptance cannot be read as completion.

### Phase R2: Phase 9 Patch

Goal: make Phase 9 prepare research-writing substrate, not just process logs.

Required edits:

1. Add a mandatory `failure_remedy_outcome_update` output.
2. Require Phase 9 to classify every artifact as:
   - raw evidence;
   - witness packet;
   - research substance;
   - appendix material;
   - chapter input;
   - blocked-work docket.
3. Require a `chapter_seed_packet` for every candidate chapter.
4. Require local-completion warnings:
   - atlas-only is not a chapter;
   - witness table is not a proof;
   - build success is not thesis success;
   - critic acceptance under wrong target is invalid.
5. Add an explicit handoff to Phase 10a, not Phase 10.

Tests:

- Phase 9 success criteria mention chapter seed packets, failure/remedy updates, and Phase 10a
  handoff.
- Phase 9 cannot directly feed final monograph assembly.

### Phase R3: Phase 10a Patch

Goal: make Phase 10a the research-until-substance engine.

Required edits:

1. Add the Trial-2 chapter gate contract from the canonical experiment record.
2. Add a required `chapter_package_candidate` artifact with:
   - model background;
   - notation table;
   - assumptions;
   - equation derivation;
   - proposition/proof;
   - evidence citations;
   - competing hypotheses;
   - rejected worlds;
   - implementation implications.
3. Add a `minimum research attempts before blocked` rule:
   - evidence witness packet;
   - notation/timing tree;
   - primitive derivation attempt;
   - hypothesis test;
   - local proposition/proof packet where possible.
4. Make critic target `chapter_package_candidate`, not `blocked_dossier`.
5. Add a counted-round rule: a revision round counts only when it adds research substance.
6. Add status outcomes:
   - `chapter_package_accepted`;
   - `chapter_package_rejected`;
   - `blocked_dossier_accepted_as_governance_only`;
   - `blocked_after_research_attempts`;
   - `needs_more_research`.
7. Add chapter admission vetoes:
   - placeholders/TODOs/future-work substitutions;
   - citations without exposition;
   - implementation artifact substituted for derivation;
   - blocked statements without attempted research;
   - missing critic review scoped to `chapter_package_candidate`.

Tests:

- The subplan explicitly forbids accepting a blocked dossier as a chapter.
- The subplan requires research attempts before blocked status.
- The critic target class is visible in the review instructions.

### Phase R4: Phase 10 And Monograph Patch

Goal: prevent mechanical LaTeX assembly.

Required edits:

1. Phase 10 is an assembler only after Phase 10a admits chapters.
2. The LaTeX generator must be instructed to synthesize narrative chapters, not import markdown as
   the main argument.
3. Main text/appendix separation:
   - ledgers, branch tables, raw reviews, and logs go to appendices unless rewritten into
     exposition.
4. Final review target must be `thesis_grade_candidate`.
5. Claude/critic must be asked to reject any artifact that is only a blocked dossier, even if
   readable.
6. The final status labels must be:
   - `evidence_docket`;
   - `blocked_thesis_dossier`;
   - `chapter_package_accepted`;
   - `thesis_grade_candidate`;
   - `thesis_grade_rejected`.
7. Remove or override language that suggests ten rounds are sufficient by themselves. Ten rounds
   are necessary only if each is substantive; gates must still pass.
8. Add mechanical-LaTeX rejection test:
   - the main narrative must be synthesized scholarly prose;
   - appendix material cannot be promoted into main text without rewriting;
   - every table or ledger in the main text must be introduced by an argument and followed by an
     interpretation;
   - chapters that are stitched fragments receive status `mechanical_assembly_rejected`.

Tests:

- `rg -n "markdown|appendix|thesis_grade_candidate|blocked_thesis_dossier|chapter_package_accepted" <phase10> <monograph>`
- Manual audit verifies no “accepted with limitations” can satisfy thesis gate.

### Phase R5: Consistency Audit Patch

Goal: make the consistency audit catch the exact Trial-1 failures.

Required edits:

1. Add an audit checklist with one row for each failure in the failure-to-plan patch matrix.
2. Require the auditor to inspect review target classes.
3. Require the auditor to inspect whether Phase 10a is mandatory before Phase 10.
4. Require the auditor to inspect whether blocked dossier acceptance is demoted.
5. Require the auditor to inspect whether chapter gates are executable.
6. Require the auditor to inspect whether tool-design objective remains central.

Tests:

- Consistency audit contains the seven Trial-1 failure modes as explicit veto checks.

### Phase R6: Claude Critical Review Loop

Goal: ensure the revised plans are accepted by Claude Code before any future execution.

Reviewer role:

Claude Code acts as a skeptical program-design reviewer and dissertation-process examiner.

Review target:

`plan_governance`, not `blocked_dossier`, not `report`.

File-level review rule:

- Claude must inspect the actual revised governing files listed in this plan.
- Claude must not base acceptance only on patch summaries, convergence reports, or the author's
  description of edits.
- If Claude cannot inspect the files, the review status is `critic_scope_invalid` and the loop has
  not converged.

Claude prompt must ask:

```text
Do the revised master program and subplans prevent the known Trial-1 failures:
wrong review target, log compilation instead of research, local completion rewards,
blocked dossier finish line, missing chapter gate, mechanical LaTeX generation,
and lack of research-until-substance behavior?
Return ACCEPT or REJECT. Reject if any plan could still allow a blocked dossier,
artifact bundle, or locally defensible audit to masquerade as thesis-grade progress.
```

Loop:

1. Run Claude review.
2. Save review under:
   `docs/AIpostdoc/reviews/bgs_ai_postdoc_plan_revision/round_NN_claude_review.md`.
3. Patch valid concerns.
4. Save Codex response under:
   `docs/AIpostdoc/reviews/bgs_ai_postdoc_plan_revision/round_NN_codex_response.md`.
5. Save a round-close checklist under:
   `docs/AIpostdoc/reviews/bgs_ai_postdoc_plan_revision/round_NN_round_close.md`.
6. Repeat until Claude accepts or five rounds are reached.

Each round-close checklist must state:

```text
round:
claude_verdict:
live_failure_modes:
new_failure_modes_introduced:
concrete_diffs_made:
which_failure_matrix_rows_the_diffs_close:
remaining_blockers:
is_review_file_level:
is_repeated_unchanged_objection:
continue_or_block:
```

Convergence rule:

- A rejection is resolved only by concrete file diffs against the failure-to-plan patch matrix or
  by a cited file-level demonstration that the requirement is already satisfied.
- Repeated unchanged objections are non-convergence evidence. If an objection appears unchanged in
  two consecutive Claude reviews, Codex must either patch the governing file directly or mark the
  program `blocked_pending_plan_governance_acceptance`.
- Rebuttal-only responses do not count.

Acceptance:

- Claude returns `ACCEPT`.
- Remaining risks are non-blocking and recorded.
- If Claude rejects after round 5, stop and mark:
  `blocked_pending_plan_governance_acceptance`.

## Execution Order

1. R0 baseline audit.
2. R1 master program patch.
3. R2 Phase 9 patch.
4. R3 Phase 10a patch.
5. R4 Phase 10 and monograph patch.
6. R5 consistency audit patch.
7. R6 Claude critical review loop.
8. Stage only the plan/review files touched.

## Success Criteria

This revision program succeeds only if:

- the master program declares chapter-first AI-postdoc validation as the next objective;
- the plan set distinguishes governance success, research success, and tool-design success;
- every review target class is explicit;
- Phase 10a is mandatory before Phase 10 final assembly;
- blocked dossier acceptance cannot be a finish line;
- chapter-level admission gates are explicit and executable;
- LaTeX generation is governed as scholarly synthesis, not artifact import;
- every local completion artifact must be tested against global research/substance gates;
- every phase-end audit has a `What thesis-grade substance was added?` answer;
- `local_completion_only` is a veto status in the patched plan set;
- chapter admission rejects placeholders, future-work substitutions, citation-only placeholders,
  and implementation artifacts standing in for derivation;
- Phase 10 contains a mechanical-LaTeX rejection test;
- Claude's review is file-level, not summary-level;
- Claude accepts the revised plan set or all blockers are recorded after five review rounds.

## Non-Goals

- Do not execute new BGS research.
- Do not regenerate the monograph.
- Do not edit source code.
- Do not clone, install, run pydsge, or execute numerical jobs.
- Do not claim the current PDF is thesis grade.

## Recommended Next Prompt

```text
Execute docs/AIpostdoc/plans/dynaremcp_bgs_master_subplan_revision_plan_ai_postdoc_thesis_gates_2026-05-17.md.
Revise only the BGS master/subplan governance files. Do not run new BGS research or regenerate the
monograph. Use Claude Code as critical reviewer of the plan-governance target. Loop until Claude
accepts or five rounds are reached. Stop if a revision would require changing the research objective
or claiming the current blocked dossier is thesis grade.
```
