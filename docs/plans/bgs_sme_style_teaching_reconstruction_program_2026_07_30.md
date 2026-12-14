# BGS SME-Style Teaching Reconstruction Program

Date: 2026-07-30

Status: `complete_candidate_independent_human_reader_pending`

## Problem

The 425-page expanded candidate repaired a known deletion regression, but it
did not materially change the teaching behavior of the full report.  Its net
increase over the protected original was only 553 extracted words, and many
main-route transitions still move from terminology to formalism before a
chemistry/physics reader has a concrete question to answer.  The candidate is
therefore not an SME Wallet-style reconstruction.

The first execution pass did not clear this problem. It placed one short scene
at each major boundary, but the scenes were only 224--716 source words and the
inherited prose resumed immediately afterward. The resulting PDF was 435 pages
and 182,373 extracted words, only 5,538 words above the protected 423-page
reader rewrite. Those counts do not measure readability; they show that the
promised whole-body recomposition did not occur. A label such as ``teaching
scene'' cannot turn a short insertion into a sustained teaching sequence.

## Human Contract

The target reader is a chemistry or physics panel member with calculus and
elementary probability but no assumed DSGE, macroeconomics, Bayesian
estimation, Dynare, or pydsge background.  The reader must be able to explain,
without searching ahead:

- why QE is an interesting problem when the short-rate lever reaches its stop;
- why changing the holder of an asset can change its price and required return;
- how a bank constraint transmits that change to investment, capital services,
  marginal cost, inflation, and consumption;
- why a lower-bound solution is a path problem rather than a clipped rate;
- what each BGS branch changes and which equation first detects it;
- what the paper and code evidence actually establish; and
- why the final restricted verdict follows.

## SME Wallet Teaching Standard

Every major main-route chapter must contain real reader-facing scenes, not
generic recaps:

1. A concrete object or decision in the running twenty-unit purchase.
2. A tempting explanation or competing world.
3. A worked numerical, timing, or balance-sheet example.
4. Ordinary-language motivation before notation.
5. A displayed equation whose terms are interpreted in that example.
6. One limiting case, counterexample, or small visual reveal.
7. A plain statement of what the result does not establish.
8. A transition that makes the next section necessary.

This is the unit grammar used by the SME Wallet Draft 11 units: a balance is
shown before its identity, two worlds are compared before a decomposition, a
score is explained before a choice probability, and a record is distinguished
from the mechanism it is asked to identify.  Tables may summarize only after
the reader has learned their objects.  Every visual must pose a question before
it appears and interpret the reveal afterward.

## Scope And Preservation

- Protected originals and the 425-page candidate are not edited.
- The new candidate is copied into
  `docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction_2026_07_30/`.
- The new PDF is
  `docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction.pdf`.
- The source-led archive, numerical evidence, figures, citations, and
  mathematical branches remain available.
- No technical premise is deleted because it is difficult; a repeated passage
  may be moved only with a named destination.

## Chapter Repairs

The live route will receive dedicated teaching scenes at these boundaries:

- Introduction and Chapter 1: a two-balance-sheet QE puzzle, two competing
  worlds, a two-period saving example, and the reason a model is needed.
- Household and bank chapters: an explicit one-unit asset purchase, a
  term-by-term household FOC, a binding/slack bank capacity example, and a
  twenty-unit holder swap.
- Macro transmission: separate consumption and investment goods, a one-unit
  capital clock, a marginal-cost calculation, and the three-sign reveal.
- Lower-bound chapters: a one-period and two-period path, a failed clipped-rate
  intuition, and the regime inequalities read back into the example.
- BGS candidate chapter: a branch card for each ambiguity, an explicit first
  downstream receiver, and a small numerical comparison of surviving worlds.
- Computational chapters: hidden state versus observation, one filter update,
  one likelihood contribution, and a clear distinction among replay, parity,
  posterior exploration, and exact regime validation.
- Error synthesis: four causal stories with a repeated purchase, not a warning
  catalogue; each finding gets a mechanism, an affected object, and a repair
  implication.
- Conclusion: return to the same twenty units, answer the panel's original
  question, and state what evidence would change the answer.

## Revised Unit Of Work After The Failed Pass

The implementation unit is now a complete mechanism-bearing chapter arc, not
an inserted box. Each core arc must contain, in the live reader route:

1. a concrete decision or observable object before terminology;
2. two plausible worlds that the current evidence cannot yet distinguish;
3. a worked numerical example with units and dates;
4. the primitive choice, accounting identity, or physical constraint;
5. a derivation with every non-obvious algebraic step shown;
6. a term-by-term reading back into the numerical example;
7. a limiting case or failed tempting explanation;
8. the exact conclusion earned and the mistaken inference it prevents; and
9. a transition created by a remaining scientific question.

The implementation will proceed in four substantive batches:

- Batch A: household saving, bank promise-keeping, the multiplier, capacity,
  and the asset-purchase comparison.
- Batch B: goods accounting, the capital clock, investment, marginal cost,
  inflation, consumption, and the full three-sign mechanism.
- Batch C: one- and two-period lower-bound solutions, efficient spell maps,
  branch ambiguities, and their first downstream receivers.
- Batch D: hidden state and observation, a numerical likelihood contribution,
  posterior ridge interpretation, causal error synthesis, and the conclusion.

After each batch the adjacent inherited prose must be reread for duplication,
abrupt return to source order, terminology drift, and unsupported mathematical
claims. The repair may replace or merge redundant prose, but useful scientific
content may not disappear; every substantive removal needs a named destination
or a documented redundancy reason.

## Execution Sequence

1. Copy the 425-page candidate to the new directory and rename the master.
2. Add shared SME-style macros and a reader-facing teaching-scenes file with
   unique labels and native TikZ visuals.
3. Insert the scenes at the corresponding live chapter boundaries, preserving
   the existing detailed prose and equations.
4. Add chapter-specific bridge paragraphs where a scene hands off to existing
   derivations; do not hide the scene in the Verification Record.
5. Compile the new candidate and repair all build/reference issues.
6. Inspect the rendered scenes and the full main-route contact sheet at normal
   navigation resolution.
7. Compare the protected original, the 425-page candidate, and the SME-style
   candidate by pages, words, labels, displayed mathematics, figures, and
   source retention.
8. Write a passage-disposition and final comparison record.  End as
   `complete_candidate_independent_human_reader_pending` unless a human reader
   accepts the document.

## Skeptical Preflight

- Page count is not the success criterion; every added scene has a named
  scientific teaching function.
- A generic transition, recap, or box does not count as a scene.
- New equations are permitted only when they stage an existing BGS object or
  derive a local consequence needed by the reader.
- New visuals must reduce mental simulation and have text interpretation.
- The previous 425-page candidate remains a comparison baseline, not a source
  to overwrite.
- The committee report (`bgs_final_committee_report_d447.pdf`, currently 311
  pages and 136,283 extracted words) and the protected 423-page reader rewrite
  are different baselines. Both must be named in the comparison; neither may
  be silently relabeled ``the original.''
- A large net addition can establish only that the edit is not microscopic. It
  cannot establish teaching quality. Retention, mathematical fidelity, and
  reader comprehension are separate ledgers; no one ledger certifies another.
- A clean build, source coverage, and another model's approval cannot clear
  the independent human-reader boundary.

Preflight verdict:
`FIRST_PASS_FAILED; REVISED_PROGRAM_EXECUTED_WITH_SUBSTANTIAL_BODY_RECOMPOSITION`.

Execution record: the final candidate is 453 pages and 190,238 extracted words.
The protected 423-page reader rewrite and the previous 425-page candidate are
unchanged. The new candidate preserves all 843 protected compiled labels and
all 894 previous-candidate compiled labels, retains all 27 external figure
routes, and builds without undefined references, duplicate labels, overfull
boxes, or fatal errors. Sixteen inherited underfull warnings remain in the
technical record. The independent human-reader boundary remains pending.
