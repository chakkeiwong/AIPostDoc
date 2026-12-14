# AI Junior PI Proposal Canonical Anchor

## December 2026 working revision

Read the [short guide](ai_junior_pi_reuse_guide.pdf) for the first three pairs of questions. Page 7 shows how the [seven-pair bank](../../../tests/reuse/README.md) distinguishes a search failure from a bad interpretation. The [revised proposal v1](ai_junior_pi_full_proposal_v1.pdf) integrates the same survey on pages 1–8 and revisits the benchmark and software choices. See the [source review](../literature/ai_research_evaluation_2026_12_14/README.md) for implementation links, evidence and limitations. The original v0 remains the pinned historical reference.

Both [v1](ai_junior_pi_full_proposal_v1.tex) and the [guide](ai_junior_pi_reuse_guide.tex) include the [same survey](ai_junior_pi_reuse_survey_2026_12_14.tex). From this directory build them with

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_reuse_guide.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v1.tex
```

## Historical anchor

Status:

```text
CANONICAL_AI_JUNIOR_PI_FULL_PROPOSAL_V0_ANCHOR
```

This folder is the formal proposal anchor for the AI Junior PI lane. Future agents should treat this folder as the
first source of truth before benchmark plans, review folders, packet indexes, reset memos, or generated evidence
trees.

## Canonical Artifacts

- `ai_junior_pi_full_proposal_v0.tex`
- `ai_junior_pi_full_proposal_v0.pdf`
- `proposal_manifest.json`

The PDF has 159 pages. The TeX source includes local `\input{...}` fragments copied into this folder so the proposal
source is not buried behind the old review path.

## Legacy Source

The proposal was promoted from:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/
```

That legacy folder may preserve historical build products and review context, but it is not the canonical agent anchor.

## Agent Rule

Any AI Junior PI build, benchmark, product-controller, or proposal-readiness lane must first answer:

```text
How does this step implement, test, or protect the 159-page proposal's requested six-month rough-prototype program?
```

If the answer is unclear, the lane is drifting.
