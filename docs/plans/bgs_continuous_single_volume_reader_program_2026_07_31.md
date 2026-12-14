# BGS Continuous Single-Volume Reader Program

Date: 2026-07-31

Status: `executed_candidate_built_human_reader_pending`

## Question

Can the BGS report retain its complete derivations, paper-level mathematical
diagnosis, pydsge diagnosis, numerical evidence, and provenance while making
one continuous report readable to a panel that does not already know DSGE?

The comparison must test reader order and explanatory continuity. It must not
use shorter page count, fewer equations, or a clean LaTeX build as a proxy for
readability.

## Baseline And Protection

The baseline for this pass is the latest protected pair:

- `docs/AIpostdoc/finalBGS/bgs_flow_recomposition_2026_07_31/`
- `docs/AIpostdoc/finalBGS/bgs_flow_recomposition_main.pdf`
- `docs/AIpostdoc/finalBGS/bgs_flow_recomposition_companion.pdf`

The new candidate is written only under:

`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_2026_07_31/`

No existing candidate or PDF is overwritten.

## Reader Contract

The intended reader is a technically serious chemist, physicist, or other
researcher who understands equations but does not begin with DSGE vocabulary.
At the end of the report the reader should be able to explain:

1. why QE is an interesting problem when the short rate is constrained;
2. how a purchase can change the holder of an asset, bank capacity, returns,
   investment, production, inflation, and consumption;
3. why the lower-bound solution is a path problem rather than a one-period
   maximum operator;
4. what each central paper and Appendix C equation family does;
5. which BGS paper equations or definitions are wrong, ambiguous, or missing,
   why each matters, and where its derivation is shown;
6. what the pydsge implementation actually computes and which failures are
   software failures, model-definition failures, or evidence limitations; and
7. which QE conclusions are supported, which are unsupported, and what evidence
   would change the verdict.

No required premise or derivation may be available only in a separately titled
companion volume.

## Skeptical Preflight

| Risk | Test before execution | Required decision |
| --- | --- | --- |
| Wrong baseline | Compare the current candidate's TeX/PDF and issue chapters with the protected pair. | Use the 203-page main plus 312-page companion as the content baseline. |
| Content collapse | Compare source equation environments, labels, citation forms, issue headings, and extracted words after the build. | Any unexplained loss blocks the candidate. |
| Companion relapse | Inspect the table of contents and rendered route for a separate verification volume before the verdict. | The new artifact is one report; checking sections have reader-facing introductions in the same route. |
| Diagnosis demotion | Search the rendered report for both the mathematical-issues chapter and the pydsge-issues chapter before the conclusion. | Both remain central chapters, not appendices. |
| Technical dump | Inspect each inserted detailed block's opening and closing paragraphs. | It must state the live economic question, derive the object, interpret it, and pass a consequence to the next block. |
| Local transition failure | Read the pages immediately before each inserted source-led or computational block. | A new notation or method must be motivated before its first important display. |
| Language drift | Search headings, boxes, transitions, and limitations for internal workflow metaphors. | Use economics, finance, statistics, and software vocabulary only where it describes actual software. |
| False acceptance | Separate structure, mathematical/source fidelity, and rendering checks from reader acceptance. | End as `candidate_built_human_reader_pending`; no model read substitutes for panel acceptance. |

Preflight verdict: `PASS_WITH_HUMAN_READER_PENDING`.

## Reader-Route Recomposition

The new single-volume route is:

1. Introduction and QE motivation for a non-DSGE reader.
2. A small economy, banking mechanism, production/cost channel, and lower-bound
   path logic.
3. Complete source-led Gertler--Karadi, Smets--Wouters, OccBin, and efficient-
   OBC derivations immediately after the causal foundation they substantiate.
4. Applied BGS reconstruction: filtering, household/firm payoffs, bank choice,
   QE accounting, Appendix C families, and alternative candidate specifications.
5. Complete source-led BGS derivations immediately after the applied route,
   with each ambiguity tied to the equation family and economic consequence.
6. The mathematical and theoretical issues in the BGS paper and appendices.
7. The pydsge bugs, runtime issues, and their mathematical causes.
8. Detailed Dynare/YAML/MOD, likelihood, posterior, lower-bound, and published-
   object evidence introduced as the checks needed for the preceding diagnoses.
9. Scientific interpretation of the evidence and the committee conclusion.
10. Reference, notation, equation-family, and provenance material after the
    conclusion, clearly labelled as lookup material rather than a second story.

The same source-led material is retained, but it is no longer presented as a
second volume whose existence implies that the main report is only a summary.

## Execution

1. Copy the protected flow-recomposition namespace into the new namespace.
2. Rewrite only the new root and route-control files; preserve all inherited
   content files and labels unless a route guard requires a mechanical path
   change.
3. Remove the companion-only conditional from the new root.
4. Include detailed Parts II--III after the causal foundation, detailed BGS
   derivations after the applied reconstruction, and detailed computational
   evidence before the scientific interpretation and verdict.
5. Add short reader-facing bridge paragraphs at each inserted boundary. Each
   bridge names the preceding answer, the remaining question, the new object,
   and the consequence carried forward.
6. Build the new PDF in a clean enough directory to expose references,
   citations, overfull boxes, and recursive-input mistakes.

## Preservation Checks

The candidate must preserve or explain differences in:

- displayed-equation environments and unique labels;
- Appendix C row references;
- mathematical-issue and pydsge-issue headings;
- computational evidence headings and published-object findings;
- citations and bibliography entries;
- extracted scientific words, with any reduction attributable to duplicate
  route scaffolding rather than omitted scientific material.

The candidate must contain no new `Verification Companion` title and no
reader-facing assertion that the scientific argument ended before the detailed
derivations needed to understand it.

## Verification And Comparison

Run from `docs/AIpostdoc/finalBGS`:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  bgs_continuous_single_volume_2026_07_31/bgs_continuous_single_volume_2026_07_31.tex
pdfinfo bgs_continuous_single_volume_2026_07_31.pdf
pdftotext -layout bgs_continuous_single_volume_2026_07_31.pdf /tmp/bgs-continuous.txt
```

Run structural counts against the protected main, protected companion, and
new PDF. Render the opening, every route boundary, both issue chapters, the
computational-to-verdict transition, and the bibliography. Inspect those pages
visually for abrupt headings, unexplained symbols, dense equation blocks,
orphaned captions, and page-boundary damage.

Record four separate verdicts:

| Ledger | Required result |
| --- | --- |
| Reader comprehension | Which transitions became learnable; remaining opaque locations. |
| Mathematical integrity | Which equation/source inventories were preserved; what was not independently rederived. |
| Source fidelity | Which paper/code/evidence boundaries remain explicit. |
| Rendering | Build, reference, citation, density, and visual findings. |

The result is not final reader acceptance without a genuine continuous human
read. A fresh model read, if used, is diagnostic only.

## Execution Result

The protected candidate was built at:

`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_2026_07_31/`

The compiled report is:

`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_2026_07_31.pdf`

It is 515 pages and contains 207,367 extracted words. The final root-source
inventory contains 288 displayed-equation starts and 272 unique labels, the
same as the protected flow-recomposition source. The build has no fatal LaTeX,
undefined-reference, multiply-defined-label, or overfull-box findings. The
comparison and four-ledger audit are in:

`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_2026_07_31/final_comparison_and_audit_2026_07_31.md`

Current interpretation: `candidate_built_human_reader_pending`.
