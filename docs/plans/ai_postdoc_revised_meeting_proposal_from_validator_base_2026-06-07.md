# AI-PostDoc Revised Meeting Proposal From Validator Base

Date: 2026-06-07
Status: execution plan

## Objective

Produce one revised rendered AI-PostDoc Workbench proposal PDF good enough to serve as the main
artifact for a PI/junior-postdoc meeting.

The meeting artifact must be a proposal, not a governance packet, architecture homework map, or
appendix inventory. It should preserve the persuasive force of the stronger validator-evidence
proposal while adding the meeting-grade panel-dossier layer required by the master program.

## Inputs

Primary base:

```text
docs/AIpostdoc/reviews/revised_draft_pdf_after_validator_evidence_2026_06_07/rendered_artifact/ai_postdoc_workbench_validator_evidence_proposal.tex
```

Do not use as base:

```text
docs/AIpostdoc/reviews/meeting_grade_proposal_pdf_after_panel_architecture_2026_06_07/rendered_artifact/ai_postdoc_workbench_meeting_proposal.tex
```

The later meeting proposal is useful as a source for status, meeting decisions, and Russian-doll
architecture language only. It is weaker as a proposal.

Motivation source:

```text
docs/AIpostdoc/reports/humorous_bgs_industrial_design_retrospective_2026_05_29/humorous_bgs_industrial_design_retrospective_2026_05_29.tex
```

Supporting sidecar:

```text
docs/AIpostdoc/reviews/meeting_grade_panel_architecture_pdf_2026_06_07/rendered_artifact/ai_postdoc_panel_architecture_packet.pdf
```

Output directory:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/
```

## Evidence Contract

Question:

```text
Can the stronger validator-evidence proposal be revised into a meeting-grade proposal that is
persuasive enough to center a PI/junior-postdoc discussion, while honestly stopping short of panel,
funding, product-capability, readiness, or implementation claims?
```

Comparator:

```text
primary comparator: prior validator-evidence proposal
negative comparator: weaker meeting proposal after architecture packet
```

Primary pass criterion:

```text
The rendered proposal remains recognizably stronger than the validator-evidence base in meeting
usefulness without losing the base draft's buyer pain, why-now, product thesis, proof exhibit,
next demo, positive offer, and direct ask.
```

Meeting-substance criterion:

```text
The proposal contains roughly 3-5 pages or more of non-governance, non-filler, human-facing
proposal substance likely to be discussed in the meeting.
```

Diagnostics that can veto:

- proposal became a meeting memo rather than a proposal;
- architecture packet or layer map substituted for the proposal;
- meeting core pages below the substance floor;
- prior persuasive sections were deleted or diluted;
- proposal implies panel readiness, funding readiness, product acceptance, product capability,
  implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
  authorization, monograph completion, or unsupervised autonomy;
- no explicit stop-for-PI-discussion boundary.

Explanatory diagnostics:

- PDF page count;
- PDF-derived text word count;
- source comparison against prior base;
- Claude or persona comments about persuasiveness and meeting usefulness.

Non-claims:

```text
A pass does not certify panel readiness, funding readiness, proposal acceptance, approval
probability, product capability, implementation readiness, production readiness, thesis progress,
BGS correctness, Snapshot authorization, monograph completion, or unsupervised autonomy.
```

Artifact that preserves result:

```text
rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.tex
rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.pdf
rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.txt
proposal_meeting_substance_self_review.md
meeting_grade_panel_proposal_pdf_review_prompt.md
meeting_grade_panel_proposal_pdf_claude_review.md
close_record.md
```

## Skeptical Plan Audit

Wrong baseline risk:

```text
Material risk found and corrected. The latest meeting proposal is not the best base because it is
less motivating and less persuasive than the earlier validator-evidence proposal. Use the stronger
validator-evidence proposal as the base, and graft in only the compact meeting layer.
```

Proxy metric risk:

```text
Page count, PDF existence, architecture sidecars, and review acceptance are not promotion criteria.
The promotion criterion is reader-facing meeting usefulness of the proposal body.
```

Missing stop condition:

```text
Stop after one revised rendered proposal, text extraction, self-review, fresh review, and close
record. Do not proceed into full panel-dossier scaling, implementation specification, approval
probability, product capability, or readiness claims.
```

Unfair comparison risk:

```text
The revised artifact must be compared against both the strong base and the weaker meeting memo.
It cannot pass merely because it is newer or more architecture-complete.
```

Hidden assumption:

```text
Assumption: a PI/postdoc meeting needs a substantial proposal discussion object, not a fully
fundable dossier. This follows the installed meeting-grade lane and the user's correction.
```

Environment mismatch:

```text
Use local LaTeX build and PDF-derived text only. No GPU, web, or long scientific run is involved.
Claude review, if available, is read-only and bounded.
```

Artifact-answer check:

```text
The generated PDF itself must answer the stated meeting question. Sidecars only preserve evidence.
```

Audit verdict:

```text
PASS_TO_EXECUTE_AFTER_BASELINE_CORRECTION
```

## Execution Steps

1. Create a fresh review/output directory.
2. Copy the strong validator-evidence proposal into the new rendered artifact path.
3. Patch the TeX so it:
   - preserves the strong opening, buyer pain, why-now, product thesis, proof exhibit, next demo,
     positive offer, and direct ask;
   - adds honest current status: understandable, real progress, not funding-panel ready;
   - adds a compact PI/postdoc meeting decision layer;
   - adds a short Russian-doll path with layers and due-diligence role;
   - names the architecture packet as a sidecar only;
   - states evidence needed before full dossier scaling;
   - preserves explicit non-claims.
4. Build the PDF with `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
5. Extract PDF text with `pdftotext`.
6. Run a self-review against meeting-substance and overclaim vetoes.
7. Run one read-only Claude review using `meeting_grade_panel_proposal_pdf_review` and
   `panel_russian_doll_proposal_architecture_review`.
8. Write a close record with verdict, artifact paths, reviews, limitations, and next step.

## Stop Condition

Stop after the close record. The next human-facing step is a PI/junior-postdoc meeting using the
updated proposal PDF as the main object.
