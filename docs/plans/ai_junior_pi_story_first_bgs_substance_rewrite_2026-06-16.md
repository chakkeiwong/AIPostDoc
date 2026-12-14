# AI Junior PI Story-First BGS Substance Rewrite Plan

Date: 2026-06-16

Master frontier:

```text
AI_JUNIOR_PI_STORY_FIRST_BGS_SUBSTANCE_REWRITE
```

Antecedent:

```text
0.859BV. completed AI Junior PI BGS failure archaeology and implementation-spine proposal repair
```

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Objective

Rewrite the opening of Capability 1 so it sells a serious research product to a human reviewer.
The repair should use the BGS case as a professional, source-grounded story of research judgment,
not as a dry list of internal artifacts or technical labels.

The section must be understandable to a reviewer who does not know BGS. It may cite and describe
the BGS paper, but the first reader path should not require insider knowledge of line numbers,
branch IDs, or previous repo history.

## Source Context

Use the local BGS corpus context:

```text
source_id: BGS_PRIMARY_PAPER
title: A Structural Investigation of Quantitative Easing
authors: Gregor Boehl, Gavin Goy, Felix Strobel
local source: docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/00_seed_papers/bgs_qe_primary.pdf
PI reading note: docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md
```

Human-readable paper description:

```text
The paper estimates a medium-scale macro-finance DSGE model with a zero lower bound and Fed
balance-sheet data to study quantitative easing. The model combines a Smets-Wouters-style macro
backbone, a Gertler-Karadi-style constrained-bank/QE mechanism, and occasionally binding
constraint/ZLB solution machinery.
```

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| explaining what we did instead of selling the product | `MATERIAL FLAW TO REPAIR`: Capability 1 currently starts too much like archaeology documentation |
| BGS details alienate non-insiders | `MATERIAL FLAW TO REPAIR`: line labels and acronyms need a plain-language bridge |
| story becomes empty marketing | `PASS_WITH_REQUIREMENT`: story must cite real paper context and lead to concrete mechanisms |
| technical substance disappears | `PASS_WITH_REQUIREMENT`: retain witness authority, finite family, diagnostic scope, guard ledger, and protected actions |
| claims overreach | `PASS`: no BGS correctness, product capability, implementation readiness, funding readiness, runtime/model-file authorization, or `.mod`/YAML authorization |

Audit verdict:

```text
PASS_FOR_STORY_FIRST_PROPOSAL_REPAIR
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can Capability 1 be rewritten so a non-BGS reviewer feels the research judgment problem before meeting the technical machinery? |
| baseline | 49-page proposal after 0.859BV |
| primary criterion | Capability 1 opens with a professional story-first BGS case, names the paper and research objective, explains the human failure mode, and then maps to product mechanisms |
| veto diagnostics | section reads like a filename/line-label dump; section becomes marketing without build substance; line 64/CBL/OBC/QE appear before the reader has a mental model; product or BGS correctness is claimed |
| explanatory diagnostics | rendered PDF/text section inspection; focused grep for paper title/authors, story bridge, seductive wrong move, finite-family endpoint, and product mechanisms |
| result artifact | patched TeX/PDF/text, local review, close record |

## Planned Patch

Patch Capability 1 in place:

- replace the generic `Why This Capability Matters` and `BGS-Style Founding Benchmark` opening
  with a story-first `Founding Case` sequence;
- cite the BGS paper in prose;
- explain the paper's research purpose in one readable paragraph;
- show the seductive wrong move: use code witness plus comforting diagnostic to draft a clean model;
- show the senior-PI discomfort: code is evidence, not author intent; diagnostics are narrow;
- explain the honest result: finite family and planning-leading candidate, not solved model;
- then introduce the product mechanisms as the professional answer.

## Verification

After patching:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "A Structural Investigation of Quantitative Easing|Gregor Boehl, Gavin Goy, Felix Strobel|seductive wrong move|code is evidence|finite family|witness authority|branch-family manager|guard ledger" ai_junior_pi_full_proposal_v0.txt
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
```

## Non-Claims

This plan authorizes proposal prose repair only. It does not claim BGS correctness, final model
recovery, product capability, implementation readiness, executable fixture existence, funding
readiness, proposal acceptance, thesis progress, runtime/model-file authorization, `.mod`/YAML
authorization, or unsupervised autonomy.
