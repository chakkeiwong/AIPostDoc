# Claude Review: Table Readability Recalibration

Date: 2026-06-11

Review target:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.txt
```

Prompt:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/table_readability_claude_review_prompt.md
```

## Top-Level Verdict

```text
ACCEPT_WITH_REPAIRS_TABLE_READABILITY_REPAIR
```

## Persona Findings

### Senior Professor / PI

- The proposal says it is a layered pre-funding meeting dossier for deciding the next bounded
  evidence-building step for AI-PostDoc Workbench, not a product-capability or scientific-claim
  package.
- The former table-like sections are now mostly purposeful: the reader guide explains that each
  layer answers one human question and supports one decision.
- The hardest section remains Layer 3, especially buildable components and gate language around
  product/build readiness.
- Some references to named gates, Trial A / Trial C, and target-class behavior still read partly
  like internal governance vocabulary.
- Best repair: add one plain-English sentence before Layer 3 gate language explaining what decision
  the gates defer and why that protects against premature implementation claims.

### Senior Industrial Product Practitioner

- The proposal says it is a checkpoint product concept that prevents a research team from resuming
  from the wrong next action after interruption or review.
- The adoption case, workflow comparison, MVP options, and evaluation ladder mostly support specific
  build/adoption questions.
- Layer 4 is still hardest because the evidence narratives depend on internal fixture names and BGS
  context.
- Some evidence and appendix language still feels like audit residue rather than proposal prose.
- Best repair: for each Layer 4 evidence item, lead with a one-line product lesson before naming
  Trial A / Trial C / BGS proof.

### Skeptical External Proposal Reader

- The proposal asks for one next bounded step while refusing funding, implementation, product,
  thesis, and BGS-correctness overclaims.
- Section purpose is now usually explained before evidence or lists.
- The appendix and milestone material near the end is still hardest because it can feel like dossier
  scaffolding rather than the core proposal decision.
- Some of Layer 5 still reads like a controlled artifact catalog.
- Best repair: shrink Layer 5 by half and keep only the appendices a meeting reader would
  realistically request next.

## Reviewer Summary

The main argument no longer depends on dense tables, the ask is identifiable, and non-claims are
well preserved. Remaining repair need: one more prose-tightening pass on Layers 3--5 before treating
the document as fully meeting-ready.

The Claude worker was read-only and did not edit files.
