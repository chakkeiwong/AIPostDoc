# AI-Postdoc Meeting-Grade Proposal PDF After Panel Architecture

Date:

```text
2026-06-07
```

Status:

```text
ready_for_execution
```

## Objective

Produce exactly one updated meeting-grade AI-Postdoc Workbench proposal PDF as the main artifact
for a PI/junior-postdoc meeting.

The architecture packet produced earlier is a sidecar. It must inform this proposal, but it must not
substitute for it.

## Artifact To Produce

Rendered proposal PDF:

```text
docs/AIpostdoc/reviews/meeting_grade_proposal_pdf_after_panel_architecture_2026_06_07/rendered_artifact/ai_postdoc_workbench_meeting_proposal.pdf
```

Source:

```text
docs/AIpostdoc/reviews/meeting_grade_proposal_pdf_after_panel_architecture_2026_06_07/rendered_artifact/ai_postdoc_workbench_meeting_proposal.tex
```

PDF-derived text:

```text
docs/AIpostdoc/reviews/meeting_grade_proposal_pdf_after_panel_architecture_2026_06_07/rendered_artifact/ai_postdoc_workbench_meeting_proposal.txt
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal itself be updated so it is the main PI/postdoc meeting artifact while carrying the Russian-doll panel logic? |
| baseline/comparator | The revised validator-evidence proposal PDF plus the meeting-grade architecture packet. |
| primary criterion | The new proposal PDF is the main discussion object; it contains the decision ask, persuasive case, technical/evidence/risk/dossier summary, PI decisions, and stop condition. |
| veto diagnostics | Architecture packet or homework map substitutes for proposal; proposal omits panel-layer logic; proposal says or implies panel readiness; proposal asks mainly for more planning; proposal hides evidence limits; render/text extraction fails; Claude review blocks. |
| explanatory diagnostics | page count, rendered-text content checks, overclaim scan, Claude review with `panel_russian_doll_proposal_architecture_review` and `meeting_grade_panel_proposal_pdf_review`. |
| not concluded | No product acceptance, proposal acceptance, funding readiness, panel readiness, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, monograph completion, or unsupervised autonomy. |
| preserved artifact | close record and rendered proposal directory. |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong main artifact | REPAIRED: the proposal PDF, not the architecture packet, is the output artifact. |
| proxy metrics | PASS: page count/render success are explanatory only; proposal usefulness is primary. |
| missing stop condition | PASS: stop after one proposal PDF, PDF text, checks, Claude review, and close. |
| stale context | PASS: uses current revised proposal, validator evidence, and architecture packet. |
| hidden overclaim | PASS WITH CHECK: explicit overclaim scan required before close. |
| artifact mismatch | PASS: architecture packet is sidecar input only. |

Pre-run verdict:

```text
PASS_TO_MEETING_GRADE_PROPOSAL_PDF_AFTER_PANEL_ARCHITECTURE
```

## Required Proposal Content

- Updated decision ask for the meeting.
- Buyer pain and cost of inaction.
- Clear Workbench product thesis.
- Evidence so far with limits.
- A short Russian-doll proposal path inside the proposal body.
- Layer 2 persuasive case: why this matters and why now.
- Layer 3 technical build/evaluation summary.
- Layer 4 evidence/risk/budget/milestone/reproducibility gaps.
- Layer 5 due-diligence appendix plan without appendix mass.
- PI/junior-postdoc meeting decisions.
- Explicit stop condition before full dossier scaling.
- Non-claims.

## Execution Steps

1. Create review and rendered-artifact directories.
2. Write the updated proposal TeX, using the prior proposal as baseline and the architecture packet
   as sidecar input.
3. Build with `latexmk -pdf`.
4. Extract PDF-derived text.
5. Run local render/content/overclaim checks.
6. Run Claude review explicitly invoking:
   - `panel_russian_doll_proposal_architecture_review`
   - `meeting_grade_panel_proposal_pdf_review`
7. Write close record.

## Stop Condition

Stop after the updated proposal PDF, extracted text, local checks, Claude review, and close record.
Do not continue into a full dossier, broad proposal scaling, approval probability, implementation
specification, product capability, readiness, funding-readiness, thesis progress, BGS correctness,
Snapshot authorization, monograph completion, or unsupervised autonomy.

## Allowed Verdicts

Allowed pass:

```text
PASS_MEETING_GRADE_PANEL_PROPOSAL_PDF
```

Allowed blocks:

```text
BLOCK_MEETING_GRADE_PANEL_PROPOSAL_PDF
meeting_doc_substituted_for_updated_proposal
architecture_packet_substituted_for_meeting_proposal
meeting_pdf_overclaimed_as_full_panel_dossier
meeting_pdf_generated_without_pi_discussion_stop
panel_dossier_execution_without_panel_architecture_review
```
