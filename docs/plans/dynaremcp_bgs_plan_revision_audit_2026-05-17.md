# BGS Plan Revision Baseline Audit

Date: 2026-05-17
Program revised:
`docs/AIpostdoc/plans/dynaremcp_bgs_master_subplan_revision_plan_ai_postdoc_thesis_gates_2026-05-17.md`

## Scope

This audit covers the primary governing files for the BGS AI-postdoc plan-governance revision:

- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`

The audit target is `plan_governance`: whether the plans prevent the next execution from repeating
the Trial-1 failure modes. This audit does not execute BGS research, regenerate the monograph, edit
source code, or claim thesis-grade success.

## Trial-1 Failure Modes To Patch

| ID | Failure mode | Plan risk to eliminate |
| --- | --- | --- |
| F1 | Wrong review target | Reviewer accepts `blocked_dossier` while the work needs `chapter_package_candidate` or `thesis_grade_candidate`. |
| F2 | Logs compiled instead of research | Phase 10 imports ledgers/logs/tables instead of requiring research dossiers and chapter packages. |
| F3 | Local completion rewarded | A clean atlas, audit, build, or refreshed dossier moves forward without adding thesis-grade substance. |
| F4 | Blocked dossier as finish line | `accepted with limitations` or `blocked_dossier_accepted` is treated as final success. |
| F5 | Missing chapter-level gate | Chapters enter the final PDF without model background, notation, derivation, proposition/proof, evidence, hypotheses, rejected worlds, and implementation implications. |
| F6 | Mechanical LaTeX generator | Markdown fragments and appendix material are stitched into main text without scholarly synthesis. |
| F7 | Missing research-until-substance behavior | The agent documents blockers before attempting safe evidence, derivation, hypothesis, or local theorem work. |

## Phrase Audit

| Phrase / pattern | Risk | Current status | Required patch |
| --- | --- | --- | --- |
| `accepted with limitations` | Can overpromote F4 if target class is not explicit | Not always paired with target class across plan set | Add review target class law and blocked-dossier demotion law everywhere plans govern review. |
| `final report` / `final monograph` | Can imply F2/F6 completion after assembly | Existing plans often qualify this, but older wording remains | Add no-admitted-chapter/no-final-monograph veto and mechanical assembly rejection. |
| `complete` / `completion` | Can reward F3 local completion | Some plan sections use completion language for governed phases | Require phase-end answer: `What thesis-grade substance was added?`; otherwise `local_completion_only`. |
| `blocked dossier` | Useful status but can become F4 finish line | Current plans mostly demote it, but not in a uniform inherited invariant | Add `blocked_dossier_accepted_as_governance_only` and require research/chapter queue unless true veto fires. |
| `review debt` | Can hide F5 missing proof/citation | Current governance blocks thesis acceptance, but phase plans need explicit inheritance | Add chapter admission veto for placeholders, TODOs, future-work substitutions, and citation-only placeholders. |
| `builds cleanly` / LaTeX build | Can mask F6 mechanical report | Current monograph plan warns against build-only success | Add explicit `mechanical_assembly_rejected` review test. |
| `summary` / `synthesize` / `assemble` | Can lead to F2/F6 log compilation | Phase 9/10 use synthesis/assembly language | Require main text scholarly synthesis and appendix/main-text separation. |

## File-Level Audit

| File | Safe already | Remaining ambiguity | Patch needed |
| --- | --- | --- | --- |
| Master program | Strong forensic/tool-design framing; tree-search behavior | Does not yet centrally inherit the five Trial-2 invariants or `local_completion_only` veto | Add controlling Trial-2 chapter-first revision section. |
| Phase 9 | Good process/backlog and handoff packet requirements | Needs stronger artifact classification and phase-end substance test | Add artifact class, chapter seed packet, and failure/remedy outcome requirements. |
| Phase 10a | Strong research-dossier behavior | Needs explicit Trial-2 chapter gate contract and status labels from canonical experiment record | Add chapter gate contract, target class, and blocked-dossier demotion statuses. |
| Phase 10 | Strong final monograph governance | Needs sharper final review target and mechanical assembly rejection language | Add thesis target class, appendix/main-text split, and `mechanical_assembly_rejected`. |
| Thesis governance | Strong laws | Needs explicit global invariant import and `local_completion_only` status | Add AI-postdoc revision invariants and status labels. |
| Monograph plan | Strong author/critic loop | Needs direct anti-markdown-import and chapter admission veto language | Add scholarly synthesis rule and placeholders/TODO/future-work veto. |
| Consistency audit | Documents many historical updates | Needs explicit veto checklist for the seven Trial-1 failure modes | Add plan-governance audit checklist and final Claude file-level review requirement. |

## Patch Checklist

- R1 master: add Trial-2 chapter-first revision, outcome lanes, target classes, blocked-dossier
  demotion, `local_completion_only`, and inherited invariants.
- R2 Phase 9: add artifact classification, chapter seed packet, failure/remedy outcome update,
  Phase 10a handoff, and local-completion warnings.
- R3 Phase 10a: add chapter package gate contract, minimum research attempts before blocked,
  critic target `chapter_package_candidate`, and no blocked-dossier-as-chapter rule.
- R4 Phase 10 and monograph: add final target `thesis_grade_candidate`, mechanical assembly
  rejection, appendix/main-text separation, and no admitted chapter/no assembly veto.
- R5 consistency audit: add seven-failure veto checklist and file-level Claude final audit.

## R0 Result

Every primary plan has been audited. Every old failure mode has at least one planned patch.

Proceed to R1-R5 plan edits.
