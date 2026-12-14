# BGS Mathematical and Economic Teaching Reconstruction

Date: 2026-07-31

Status: `candidate_built_human_reader_pending`

## Purpose

Repair the reader's path through the mathematical and economic-modeling body of
the BGS report. The target is a scientifically trained chemistry or physics
reader who knows calculus and elementary probability but does not know DSGE,
New Keynesian economics, Dynare, pydsge, or occasionally binding constraints.

The repair must preserve the full report. It is not a summary, an introduction
patch, a terminology pass, or a replacement of derivations by diagrams. The
finished candidate should let the reader follow one accumulating question:

```text
why can a QE holder switch matter?
-> what household prices the payoff?
-> what bank constraint makes the holder matter?
-> how does the spread reach investment and inflation?
-> why does the lower bound make the path forward-looking?
-> how are the hidden states inferred?
-> which paper and code equations actually implement that story?
```

## Reader Standard

For every mechanism-bearing equation, the surrounding text must provide, in
the order needed by the reader:

1. the concrete economic question and the insufficiency of the preceding
   explanation;
2. the actors, timing, units, and verbal relation;
3. the assumptions and equality status (identity, choice condition,
   approximation, estimator, or source-reported relation);
4. the displayed equation;
5. the nontrivial algebra that connects the preceding relation to the display;
6. a term-group interpretation in the running QE example;
7. a limiting case, sign check, dimension check, or small numerical example;
8. the conclusion earned and any limitation needed to prevent a plausible
   stronger but unsupported inference; and
9. the next question created by the result.

This is a teaching standard, not a requirement to repeat a fixed box or
heading. The prose must sound like economics, finance, statistics, and
mathematics. Software terminology appears only when actual code, data, or
numerical computation is being discussed.

## Protected Baseline and New Candidate

Protected baseline TeX:

`docs/AIpostdoc/finalBGS/bgs_natural_economics_prose_reconstruction_2026_07_31/`

Protected baseline PDF:

`docs/AIpostdoc/finalBGS/bgs_natural_economics_prose_reconstruction_2026_07_31.pdf`

New candidate (never overwrite the baseline):

`docs/AIpostdoc/finalBGS/bgs_mathematical_economic_teaching_reconstruction_2026_07_31/`

## Skeptical Plan Audit

The plan was reviewed before execution against the failure diagnosis.

| Risk | Audit question | Required response |
|---|---|---|
| Wrong baseline | Are we repairing the current 511-page candidate rather than an old report? | Yes. The path above is the July 31 natural-prose candidate. |
| Front-matter regression | Could the work stop after adding an introduction? | No. The source-led archive, Appendix C reconstruction, OBC chapters, and computational bridge are explicit repair units. |
| Proxy promotion | Could page count, word count, diagrams, or compilation be treated as readability? | No. They are preservation or typography diagnostics only. Body passages and equation bridges must change. |
| Local optimization | Could readable SME scenes remain islands inside an unchanged archive? | No. At least the nine load-bearing technical files must receive reader-facing changes, and unchanged core files are a stop condition. |
| Content collapse | Could derivations, equations, labels, figures, or findings disappear? | No. Compare source inventories and normalized inherited bodies before and after. Any unexplained loss stops execution. |
| Mathematical drift | Could a pedagogical rewrite silently change the model? | No. Additions are explanatory or source-labeled fill-ins. Every new algebraic relation is checked against its parent equation and assumptions. |
| Register drift | Could governance language return as ordinary exposition? | No. Review headings and limitations use domain-native language; workflow notes stay in sidecars. |
| Review overclaim | Could a fresh model read be called acceptance? | No. A fresh model is diagnostic only; human panel acceptance remains pending. |
| Scope inflation | Could this become a new authoring runtime or governance system? | No. One plan, one candidate, bounded source edits, and one consolidated comparison record. |

Audit verdict: `PASS_WITH_MATERIAL_BODY_REPAIR_REQUIRED`.

## Repair Units

### Unit 1: Reader state and notation bridge

Add a compact notation-and-timing bridge at the start of the detailed route.
Introduce the actors, dates, stocks, flows, prices, returns, expectations,
states, controls, and observables using the 20-unit QE example. Explain which
objects are economic primitives and which are later statistical or numerical
objects.

### Unit 2: Household pricing

Rewrite the household Euler/SDF passage so the budget experiment, Lagrangian,
derivative, real-return conversion, stochastic discount factor, and limiting
case appear sequentially. Map each term to consumption, inflation, and the
actual lower-bound rate.

### Unit 3: Bank balance sheet and incentive constraint

Expand the bank value recursion, net-worth decomposition, one-dollar portfolio
experiments, multiplier, Kuhn--Tucker conditions, and adjusted-capacity result.
Use one numerical balance sheet and state explicitly where a partial derivative
holds prices fixed and where general equilibrium later lets prices move.

### Unit 4: QE holder switch and macroeconomic transmission

Stage market clearing, bank-capacity release, asset pricing, Tobin's q,
investment, installed capital, capital services, marginal cost, Phillips curve,
and consumption. Reuse the same purchase and expose the different dates and
units rather than presenting the three headline signs as one shortcut.

### Unit 5: Lower-bound economics

Before matrix notation, derive the scalar forward-looking two-regime example.
Show one-period and two-period spells, backward substitution, the terminal
condition, and the forward sign check. State explicitly why a max operator does
not solve an expected path.

### Unit 6: Efficient OBC representation

Retain the source matrices but add dimensions, state/control ownership,
scalar-to-matrix derivation, finite geometric sum, inverse condition, terminal
manifold, QL/rank interpretation, and a worked `(l,k)` sign example. Map matrix
blocks back to household, firm, bank, and policy rows.

### Unit 7: Filtering and BGS bridge

Introduce hidden states and observations with a scalar predict--observe--correct
example before the EnKF display. Define ensemble dimensions and covariance
products. Then map the generic transition and measurement objects to BGS
variables and explain why filtering cannot repair an incorrectly specified
economic equation.

### Unit 8: Source-led Appendix C reconstruction

Keep the complete source-order record, but add local “why this row exists,”
“what supplies this term,” and “what changes in BGS” passages before each
family: C.1--C.21, C.22--C.38, C.39--C.51, C.52--C.68, C.69--C.85, and
C.86--C.96. Expand selected representative rows rather than pretending that a
single opening paragraph teaches all 96 equations.

### Unit 9: Issue and evidence route

At the mathematical-issues, pydsge, Dynare, and evidence chapters, add bridges
that connect each software or numerical finding to the economic quantity it
changes: target equation, computed quantity, changed inference, and location of
the full derivation. Preserve direct classifications and all technical detail.

## Execution Sequence

1. Copy the current candidate into the new namespace and bind the baseline
   hashes and inventories.
2. Edit Units 1--3 in the detailed reader route and bank/household derivation
   files; compile and inspect the changed pages.
3. Edit Units 4--7 in the causal, OBC, efficient representation, and BGS
   reader-route files; compile and inspect the changed pages.
4. Edit Unit 8 in the source-led archive and Appendix C family files. Preserve
   every inherited equation and label; add explanatory prose around the rows.
5. Edit Unit 9 in the issue/evidence route and computational chapters, keeping
   implementation language only where it describes software or data.
6. Build the complete candidate and perform a rendered-order read of the
   changed units plus all chapter boundaries.
7. Run preservation comparisons: equation environments, labels, citations,
   figures, headings, source anchors, and normalized inherited bodies.
8. Run a fresh bounded model read as a diagnostic. Record interruptions and
   repair confirmed issues in the candidate, not only in a memo.
9. Write a difference report against the protected baseline and retain human
   acceptance as `pending`.

## Stop Conditions

Stop and investigate rather than report completion if:

- the source-led mathematical files remain byte-identical;
- the candidate loses an inherited equation, label, citation, figure, finding,
  assumption, or source boundary without an explicit technical disposition;
- the main body changes only in headings, boxes, or global word replacement;
- a new equation cannot be traced to a checked parent relation;
- the build fails or leaves unresolved references;
- the report becomes shorter through deletion rather than removal of verified
  duplication; or
- the remaining evidence supports only author/model review while the human
  reader boundary is described as passed.

## Evidence Record

The candidate will contain a final comparison and repair record. It will report
the actual line and word deltas, changed files, added derivation bridges,
preserved inventories, build diagnostics, and unresolved human-reader status.
No percentage or page increase will be treated as a quality score.

## Execution Result

Executed in the separate candidate namespace. The final comparison and audit
are in:

`docs/AIpostdoc/finalBGS/bgs_mathematical_economic_teaching_reconstruction_2026_07_31/final_comparison_and_repair_audit_2026_07_31.md`

The candidate builds to 519 pages with 207,962 extracted words. The protected
baseline was 511 pages with 204,562 extracted words. The candidate adds staged
derivations and local source-family explanations while preserving inherited
equations, labels, citations, figures, and technical records. Human reader
acceptance remains pending. No independent Claude or second-model reading was
run; the completed review evidence is local rendered inspection plus structural
preservation checks.
