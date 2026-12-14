# AI Junior PI First Full-Draft Assembly Review Plan

Date: 2026-06-19

Frontier:

```text
FIRST_FULL_DRAFT_ASSEMBLY_REVIEW_AFTER_TOOL_INTEGRATION
```

Master-program row:

```text
0.859CS46 post-tool-integration first-draft closure frontier
```

## Purpose

Decide whether the current 92-page AI Junior PI proposal now reads as a coherent first full draft,
or whether it still feels like accumulated evidence artifacts. This step must patch the proposal
itself when the failure is reader-facing. A review memo alone is not progress.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| artifact accretion mistaken for proposal completion | `ACTIVE_RISK`: perform whole-draft assembly review, not another proof artifact |
| evidence drawers overwhelm the human reader | `ACTIVE_RISK`: add a front route map and evidence-role clarification if needed |
| product purpose gets buried under file names | `ACTIVE_RISK`: preserve the one-sentence product thesis and requested decision near the front |
| review memo substitutes for same-artifact repair | `REJECTED`: patch the proposal source and rebuild PDF/text |
| final-status overclaim | `PASS_WITH_LIMIT`: close only as first-draft candidate if the review supports it; do not claim final proposal |
| stale plan drift | `PASS`: CS46 already exists in the master plan; this dedicated plan binds the execution |

Audit verdict:

```text
PASS_FOR_LOCAL_FIRST_FULL_DRAFT_ASSEMBLY_REVIEW_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the current proposal read as one coherent, persuasive, buildable AI Junior PI proposal rather than a pile of artifacts? |
| comparator | The user's prior failure standard: a technically careful document that makes a senior reviewer want to reject it because it is hard to understand or feels like governance residue |
| primary criterion | Same-artifact proposal repairs make purpose, reading path, product substance, proof ladder, and evidence drawers easier to understand |
| veto diagnostics | reviewer cannot state requested decision; cannot tell what product is; cannot tell what is being built; evidence drawers feel like filler; proof ladder overclaims product capability |
| explanatory diagnostics | front matter, TOC, executive summary, capability sections, benchmark contract, evidence drawer section, proof boundaries |
| non-claims | not final proposal, not funding readiness, not proposal acceptance, not product capability, not benchmark completion |
| artifact targets | `rendered_artifact/ai_junior_pi_full_proposal_v0.tex`, `.pdf`, `.txt`; packet index; close record |

## Planned Work

1. Read the current rendered text and structure as a skeptical panel reviewer.
2. Write a concise assembly review with same-artifact repair actions.
3. Patch the proposal source where the reader path is weak.
4. Rebuild PDF and text.
5. Scan the LaTeX log and rendered text markers.
6. Patch master plan and close record with honest limits.

## Closure Standard

This frontier closes as:

```text
CLOSED_PASS_FIRST_FULL_DRAFT_ASSEMBLY_REPAIR_WITH_LIMITS
```

only if the proposal source is patched, the PDF rebuilds, rendered text confirms the new reader
route/assembly markers, and the close record states that this is a first-draft candidate rather than
the final proposal.

## Result

Closed on 2026-06-19 as:

```text
CLOSED_PASS_FIRST_FULL_DRAFT_ASSEMBLY_REPAIR_WITH_LIMITS
```

Same-artifact repairs:

- Added a front-page `How to read this draft` route map.
- Added a front-page `Current status` statement labeling v0 as a first full-draft candidate, not a
  final submission dossier.
- Added Section 15.11, `First-Draft Assembly Verdict`, explaining that the proof ladder is a
  feasibility witness for the supervision-interval claim and earns the right to build, not a claim
  that the product already exists.
- Updated the packet index with the first-draft candidate status.

Checks:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -q
pdfinfo ai_junior_pi_full_proposal_v0.pdf
```

Results:

| check | result |
| --- | --- |
| PDF rebuild | passed |
| PDF page count | 94 pages |
| text extraction | passed |
| log marker scan | no `Warning`, `Error`, `Overfull`, `Underfull`, `undefined`, `Citation`, or `multiply defined` matches after final build |
| focused tests | `48 passed` |
| rendered marker check | confirmed `How to read this draft`, `Current status`, `first full-draft candidate`, and `First-Draft Assembly Verdict` |

Review verdict:

```text
FIRST_FULL_DRAFT_CANDIDATE_AFTER_ASSEMBLY_REPAIR_WITH_LIMITS
```

Non-claims remain binding: not final proposal, not final submission dossier, not funding readiness,
not proposal acceptance, not product capability, not benchmark completion, not AI Junior PI win over
baselines, not BGS correctness, not thesis progress, not external disclosure, not runtime/model-file
authorization, and not unsupervised autonomy.
