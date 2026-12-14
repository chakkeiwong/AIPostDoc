# Claude Review Prompt: Revised Meeting Proposal

You are a read-only fresh reviewer. Do not edit files. Review the artifact as a PI/postdoc meeting
proposal, not as a final funding-panel submission.

Artifact:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.pdf
```

PDF-derived text:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.txt
```

Primary base comparator:

```text
docs/AIpostdoc/reviews/revised_draft_pdf_after_validator_evidence_2026_06_07/rendered_artifact/ai_postdoc_workbench_validator_evidence_proposal.txt
```

Negative comparator:

```text
docs/AIpostdoc/reviews/meeting_grade_proposal_pdf_after_panel_architecture_2026_06_07/rendered_artifact/ai_postdoc_workbench_meeting_proposal.txt
```

Review targets:

```text
meeting_grade_panel_proposal_pdf_review
panel_russian_doll_proposal_architecture_review
```

Question:

```text
Is the revised proposal good enough to be the main discussion artifact for a PI/junior-postdoc
meeting, while honestly stopping short of funding-panel readiness, product capability,
implementation readiness, or full dossier scaling?
```

Apply these checks:

1. Does it remain a proposal rather than a meeting memo, architecture packet, governance packet, or
   homework map?
2. Does it preserve the stronger prior proposal's buyer pain, why-now, product thesis, proof exhibit,
   next demo, positive offer, and direct ask?
3. Does it contain roughly 3-5 pages or more of non-governance, non-filler, human-facing proposal
   substance that a serious PI is likely to discuss?
4. Does the Russian-doll panel-dossier layer make the next discussion better without claiming panel
   readiness?
5. Is the proposal persuasive enough to justify one supervised real-artifact trial?
6. What would you fix before showing it to a serious funding review panel?

Required output format:

```text
TOP_VERDICT: PASS_FOR_MEETING_USE | PASS_WITH_POLISH_LIMITATIONS | BLOCK

ONE_PARAGRAPH_READER_REACTION:

CHECK_RESULTS:
- proposal_not_memo:
- persuasion_preserved_from_prior:
- meeting_substance_floor:
- russian_doll_layer:
- no_overclaim:
- next_trial_decision_clarity:

FATAL_BLOCKERS:

POLISH_LIMITATIONS:

PANEL_DOSSIER_GAPS:

BOTTOM_LINE:
```

If you block, include the exact failure labels. If you pass, state the strongest caveat.
