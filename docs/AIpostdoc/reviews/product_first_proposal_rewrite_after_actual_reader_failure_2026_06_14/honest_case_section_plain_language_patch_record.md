# Honest-Case Section Plain-Language Patch Record

Date: 2026-06-14

Plan row: 0.859BJ reader-facing honest-case section repair after actual-reader objection

## Trigger

The actual target reader objected that the section titled `Limits, Rejection Conditions, And Missing
Proofs` still read like governance. The problem was not the boundary itself. The problem was that
the section made scientific restraint feel like a compliance checklist instead of a candid argument
to a skeptical human reader.

## Skeptical Patch Audit

The safe repair was to preserve all substantive non-claims while changing the reader experience:

- keep the claim bounded to one more proof or design step;
- keep the no-claim boundary for product capability, funding readiness, implementation readiness,
  model correctness, thesis progress, BGS correctness, runtime/model-file authorization, and
  unsupervised autonomy;
- remove checklist-led rejection language from the main proposal body;
- replace governance vocabulary with persuasive prose about what has been earned and what the next
  step still owes the reader;
- avoid filenames, row IDs, artifact-pack language, and internal gate names in the reader-facing
  body.

## Patch Applied

Patched:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

The old section was replaced with:

```text
What We Know, And What We Still Owe You
What Has Been Earned So Far
Where A Careful Reader Should Still Press Us
The Boundary That Keeps The Claim Honest
What The Next Step Must Prove
```

The new section frames limits as respect for the reader's intelligence and as evidence discipline,
not as a governance ceremony.

## Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_six_primitives_proposal.tex
pdftotext ai_postdoc_workbench_six_primitives_proposal.pdf ai_postdoc_workbench_six_primitives_proposal.txt
pdfinfo ai_postdoc_workbench_six_primitives_proposal.pdf
rg old/new headings in TeX and extracted text
```

Results:

- PDF build passed.
- Extracted text refreshed.
- PDF remains 19 pages.
- Old headings `Limits, Rejection Conditions, And Missing Proofs`, `What The Evidence Supports`,
  `Rejection Conditions`, `Boundary In One Breath`, and `Missing Proofs` are absent from the live
  TeX/text.
- New honest-case headings are present in TeX/text.

## Verdict

```text
CLOSED_PASS_READER_FACING_HONEST_CASE_SECTION_REPAIR_WITH_LIMITS
```

This repair improves human readability and reduces negative governance emotion in the live
proposal. It does not certify proposal acceptance, funding readiness, product capability,
implementation readiness, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised autonomy.
