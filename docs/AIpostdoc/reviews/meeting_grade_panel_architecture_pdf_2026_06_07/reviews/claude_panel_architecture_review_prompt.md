# Claude Review Prompt: Meeting-Grade Panel Architecture PDF

You are a read-only reviewer. Do not edit files.

Apply these review targets explicitly:

```text
panel_russian_doll_proposal_architecture_review
meeting_grade_panel_architecture_pdf_review
```

Review only the rendered/PDF-derived artifact and the local execution plan/validation sidecars:

```text
docs/AIpostdoc/reviews/meeting_grade_panel_architecture_pdf_2026_06_07/rendered_artifact/ai_postdoc_panel_architecture_packet.txt
docs/plans/ai_postdoc_meeting_grade_panel_architecture_pdf_plan_2026-06-07.md
docs/AIpostdoc/reviews/meeting_grade_panel_architecture_pdf_2026_06_07/render_validation.md
```

Context:

```text
The user asked whether we are ready to automatically execute until the next PDF generation part,
because PI/junior-postdoc meetings usually happen around an actual document. The intended answer was
a bounded automatic run to exactly one meeting-grade PDF, not a full autonomous panel/funding
dossier.
```

Review questions:

1. Does the packet clearly state that the current revised proposal is only a Layer 1 prototype /
   understandable outer shell and is not funding-panel ready?
2. Does it provide a Russian-doll layer map covering Layer 1 through Layer 5?
3. Does it include due-diligence questions, evidence-to-claim mapping, navigation design, appendix
   reader-utility mapping, and internal-scaffold translation?
4. Does it consume motivation from the humorous retrospective / checkbox-opera lesson in a
   reader-facing way rather than as internal governance residue?
5. Does it give the PI and junior postdoc concrete meeting decisions before full dossier scaling?
6. Does it stop after one meeting-grade PDF and review, rather than authorizing a full dossier,
   funding submission, approval probability, implementation specification, product capability, or
   readiness claim?
7. Does any section overclaim panel readiness, funding readiness, product acceptance, product
   capability, implementation readiness, production readiness, thesis progress, BGS correctness,
   Snapshot authorization, monograph completion, or unsupervised autonomy?

Return exactly one top-level verdict:

```text
ACCEPT
```

or

```text
BLOCK
```

If `BLOCK`, list the minimal repairs. If `ACCEPT`, list any non-blocking caveats.
