# BGS Reader Visual-Aids Pass

Date: 2026-07-30

Status: `complete_candidate_independent_human_reader_pending`

## Reader And Scope

The target remains a chemistry or physics panel member with calculus and
elementary probability but no assumed DSGE, Dynare, or pydsge knowledge. The
canonical candidate is the 463-page SME-style reconstruction. This pass changes
only the live reader route and its records; it does not shorten, delete, or
alter the scientific conclusions.

## Evidence Contract

Question: can analytical visuals reduce mental simulation in the derivation,
issue, computation, and conclusion chapters without replacing equations or
turning the report into decorative slides?

Baseline: 11 native TikZ teaching diagrams in the main route. They are
concentrated in the introduction and early mechanism chapters. Chapters 11--16
contain no native teaching diagrams even though they ask the reader to track
paper-versus-code diagnoses, several liquidity channels, filtering stages,
parameter transformations, posterior ridges, and four linked break families.

Pass criterion: add ten locally motivated visuals whose question, one main
message, labels, and interpretation appear in the same reader sequence.

Vetoes:

- deletion or compression of useful prose, derivations, equations, or findings;
- decorative figures or diagrams that merely repeat a nearby list;
- more than four new conceptual burdens in one visual;
- scientific claims, directions, timing, or evidence classes changed by a
  drawing convention;
- floating figures that detach from the question they answer;
- missing labels, figures, references, or equations after the build;
- visual density, clipping, overfull boxes, or illegible text.

This pass will not claim human acceptance. Compilation and a larger figure
count are typography and preservation evidence only.

## Visual Repairs

1. Lower-bound chapter: draw the one-period and two-period spell timelines so
   the same current actual rate can imply different current choices.
2. Efficient-OBC chapter: draw the meaning of the start-duration pair `(l,k)`
   before the matrix product.
3. Independent issues Part: draw the split between paper/appendix mathematics
   and pydsge execution, with the declared candidate as their meeting point.
4. Paper-mathematics chapter: contrast the correct and impossible capital
   clocks.
5. Paper-mathematics chapter: draw the three surviving liquidity channels to
   show why one coefficient is not a master switch.
6. pydsge chapter: turn the four-layer text into a diagnostic stack from source
   equations to computed output.
7. Computation chapter: draw the predict-observe-surprise-update-score cycle of
   the state-space likelihood.
8. Computation chapter: draw the parameter-coordinate chain from sampler
   coordinate through structural parameter and derived coefficients to the
   likelihood, with density and covariance travelling with it.
9. Results chapter: draw a schematic posterior ridge and explain why a local
   covariance ellipse can fail without proving the economic mechanism false.
10. Final diagnosis chapter: place the four break families on the same QE
    causal route before the detailed sections begin.

## Skeptical Preflight

The baseline is the current 463-page candidate, not the original committee
report. The metric is not figure count: every addition is tied to an existing
reader burden and must survive normal-resolution inspection. Existing early
figures are not duplicated. The additions use native TikZ because these are
timelines, flows, state transitions, and schematic geometry; bitmap generation
would add no explanatory value. The pass stops if a diagram changes the
mathematical object or cannot be made legible without becoming a full-page
technical chart.

Preflight verdict: `PASS_WITH_TEN_BOUNDED_ANALYTICAL_VISUALS`.

## Execution Result

All ten visuals were added to the live reader route. They answer the questions
listed above; none replaces an equation, derivation, finding, qualification, or
external figure. The two diagrams that initially failed rendered inspection
were repaired before publication: the capital-clock error path was moved below
the physical timeline, and redundant arrow labels were removed from the
parameter-coordinate chain. The Part V candidate box and the pydsge output box
were also widened, and Chapter 13 received a shorter running head.

Published candidate:

`docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction_visual_aids_2026_07_30.pdf`

The 463-page baseline PDF remains unchanged at
`docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction.pdf`.

## Final Audit

- The candidate is 465 pages and 195,525 consistently extracted words, versus
  463 pages and 194,884 words in the pre-visual baseline.
- Ten new explanatory visuals appear once each in the live PDF.
- All 974 pre-pass compiled labels remain; duplicate labels: 0.
- All 27 pre-pass external figure routes remain.
- Undefined references or citations: 0.
- Overfull boxes and fatal errors: 0.
- Sixteen inherited underfull warnings remain in narrow technical tables.
- Equation 4.30 remains on printed page 40, equation 8.31 on printed page 87,
  and likelihood equation 13.18 on printed page 136.

Normal-resolution inspection covered all ten additions at PDF pages 72, 81,
124, 126, 129, 134, 145, 148, 154, and 162. Labels, arrows, captions, and
running heads are legible without overlap or clipping.

Final TeX SHA-256:
`ce9106819ca9ce8a2972c8116126300c6a9829081927d5934d1303f647d2fc48`.

Final PDF SHA-256:
`a8be134fd25eddd7081f928730beb74c9856e07ffa980f20847904fad411ee8a`.

Final verdict: the visual-aids pass satisfies its bounded explanatory and
preservation criteria. It does not establish that the full report is easy or
pleasurable for the target panel. That judgment remains with an independent
human reader of the finished candidate.
