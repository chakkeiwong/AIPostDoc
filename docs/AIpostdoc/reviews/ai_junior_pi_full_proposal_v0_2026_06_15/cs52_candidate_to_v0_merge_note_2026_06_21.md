# CS52 Candidate-To-v0 Merge Note

Date: 2026-06-21

## Question

Should the 49-page final main proposal candidate be merged into the 94-page v0?

## Decision

Yes, selectively. The 49-page candidate is not the new base. The canonical proposal base remains
`rendered_artifact/ai_junior_pi_full_proposal_v0.tex/pdf`, because it contains the richer
Russian-doll structure: prior art, benchmark contract, tool-integration proof, build plan,
evidence drawers, roadmap, adoption path, and proof boundaries.

The 49-page candidate is a patch source for material that is sharper than v0:

- `The Failure Laboratory`;
- `The First Physical Difference`;
- the wrong-file-absent proof;
- reader discomfort as operational state;
- the BGS/proposal-writing shared mechanism;
- physical side-effect absence as the first proof that the product is more than a prompt.

## Merge Performed

Patched:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Inserted an early `The Failure Laboratory` section after `The Human Problem` and before `Product
Definition`, with subsections:

- `Failure Laboratory 1: BGS And The Bad Paper`;
- `Failure Laboratory 2: This Proposal`;
- `The Shared Mechanism`;
- `The First Physical Difference`.

Also strengthened `The First Build` with the first physical proof:

```text
The product has begun when the missing evidence changes what the system can create. The first proof
is that the wrong file is absent.
```

## Verification

Rebuilt:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

Result:

```text
ai_junior_pi_full_proposal_v0.pdf: 96 pages
```

Final log marker scan found no warning/error/overfull/underfull/undefined/citation/multiply-defined
or fatal markers.

Rendered-text marker check confirmed:

```text
Failure Laboratory
First Physical Difference
wrong file is absent
reader discomfort is state
The Shared Mechanism
```

## Non-Claims

This merge does not claim final proposal status, external review, funding readiness, product
capability, benchmark win, AI Junior PI superiority, BGS correctness, thesis progress, runtime or
model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy.

## Next Frontier

The next frontier is not another short candidate. It is:

```text
CS53_UPDATED_V0_TARGET_READER_REVIEW_AND_RUSSIAN_DOLL_EXPANSION_PLAN
```

That frontier should read the updated 96-page v0 as a skeptical senior academic-industrial
reviewer, then create a multi-hour phase/subplan program for the deeper mechanism autopsy and
100-150+ page Russian-doll proposal expansion.
