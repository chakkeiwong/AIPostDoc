# BGS Colleague-Feedback Bounded Reader Repair

Date: 2026-08-06

## Reader Contract

- Primary reader: an educated public reader willing to learn macro-finance, but
  not already fluent in DSGE notation.
- Immediate task: understand the BGS puzzle, follow the first mechanism, and
  see why the next model object is needed.
- Secondary reader: a technically trained reviewer checking source, equation,
  and claim boundaries.
- Genre: source-grounded forensic research monograph.
- Bounded unit: the introduction plus the first Chapter 1 mechanism slice,
  from the chapter opening through the two-date household, multiplier, and
  uncertain-payoff setup (the rendered opening and approximately pages 3--12
  of the main report; source units `forensic_introduction.tex`,
  `concept_first_part_i.tex`, `sme_scene_introduction.tex`, and the visual
  catalog entries used by that slice).
- Protected boundary: the August 1/2 trees and the existing 522-page successor
  baseline are comparators, not edit targets.

## Evidence Contract

The question is whether a bounded reader-facing repair can make the opening
accumulate rather than stop and restart, and make visual notes visibly
secondary to the argument. The comparator is the current successor
`bgs_forensic_opening_repaired_successor_2026_08_06.tex` and its PDF. The
primary pass criterion is a changed rendered slice in which each inspected
boundary states why the next object is necessary and important interpretation
appears in body prose before or after the visual. A caption restyle, page count,
or clean build alone cannot pass the criterion.

Hard vetoes are: TeX failure, removed or altered equations/numbers/citations,
changed source or scientific claim boundaries, or a visual note that is still
the only place a material interpretation appears. Surface warnings and page
movement are explanatory diagnostics only.

This pass does not conclude whole-document readability, exact replication,
structural validity of the full BGS model, or independent-reader/PI acceptance.
The artifact preserving the result is the repaired successor PDF, this plan,
and the companion confusion map.

## Skeptical Preflight

The existing 815 paragraph revisions optimized local wording and did not test
section necessity or visual grammar. Repeating that operation would answer the
wrong question. The present slice is small enough to inspect continuously, and
the edits preserve the protected successor as a comparator. The main risks are
generic bridge prose, moving a claim out of a caption without a body anchor, and
global macro changes that alter technical pages. Therefore the repair uses
explicit boundary paragraphs, local caption text changes in the opening slice,
and a caption macro whose typography is distinct but semantically modest.

## Run Manifest

| Field | Value |
|---|---|
| Git commit | recorded at execution time |
| Command/environment | local `pdflatex`/`latexmk`, CPU-only document build |
| Baseline TeX | `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_2026_08_06.tex` |
| Baseline PDF | `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_2026_08_06.pdf` |
| Seed | N/A |
| Planned output | same isolated successor namespace with a dated repaired entry/PDF |
| Review status | partial independent-reader evidence; full acceptance pending |

