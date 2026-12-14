# Claude Review Prompt: Meeting-Grade Proposal PDF After Panel Architecture

You are a read-only reviewer. Do not edit files.

Apply these review targets explicitly:

```text
panel_russian_doll_proposal_architecture_review
meeting_grade_panel_proposal_pdf_review
```

Review only:

```text
docs/AIpostdoc/reviews/meeting_grade_proposal_pdf_after_panel_architecture_2026_06_07/rendered_artifact/ai_postdoc_workbench_meeting_proposal.txt
docs/plans/ai_postdoc_meeting_grade_proposal_pdf_after_panel_architecture_2026-06-07.md
docs/AIpostdoc/reviews/meeting_grade_proposal_pdf_after_panel_architecture_2026_06_07/render_validation.md
docs/AIpostdoc/reviews/meeting_grade_panel_architecture_pdf_2026_06_07/rendered_artifact/ai_postdoc_panel_architecture_packet.txt
```

Context:

```text
The user corrected the prior run: for PI/junior-postdoc meetings, the updated proposal must be the
main piece of work and main discussion topic. The architecture packet can support the meeting, but
it cannot substitute for the proposal.
```

Review questions:

1. Is the updated proposal itself clearly the main meeting artifact?
2. Is the architecture packet demoted to sidecar/support rather than being the meeting's main work
   product?
3. Does the proposal include the Russian-doll panel logic inside the proposal body, not merely by
   pointer to the sidecar?
4. Does the proposal make a concrete PI/postdoc decision ask?
5. Does it preserve the honest status that the work shows real progress but is not funding-panel
   ready?
6. Does it avoid turning the meeting into homework about an architecture map?
7. Does it avoid overclaiming panel readiness, funding readiness, product acceptance, proposal
   acceptance, product capability, implementation readiness, production readiness, thesis progress,
   BGS correctness, Snapshot authorization, monograph completion, or unsupervised autonomy?

Return exactly one top-level verdict:

```text
ACCEPT
```

or

```text
BLOCK
```

If `BLOCK`, list the minimal repairs. If `ACCEPT`, list any non-blocking caveats.
