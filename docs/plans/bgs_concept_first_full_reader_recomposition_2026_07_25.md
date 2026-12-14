# BGS Concept-First Full Reader Recomposition

Date: 2026-07-25

Status: `execution_authorized_in_progress`

## Purpose And Standard

The task is to make the complete BGS reconstruction teachable to a technically
trained committee member who may know no macroeconomics and no DSGE.  The
reader should meet quantitative easing as an interesting scientific problem,
construct the required model one necessity at a time, understand the physical
and economic meaning of the important equations, and reach the BGS verdict by
following the evidence rather than by accepting a compressed summary.

The document may grow.  There is no page-count or brevity target.  The complete
technical corpus, derivations, figures, tables, source qualifications, negative
results, and development evidence remain present.  A short route, glossary,
transition box, or synopsis cannot substitute for teaching.

The governing authoring order is:

```text
concrete event or decision
-> question created by that event
-> small numerical example
-> verbal mechanism
-> notation attached to familiar objects
-> staged derivation
-> physical and economic interpretation
-> sign or limiting case
-> return to the QE puzzle
-> next question earned by the result
```

No important formal object may enter merely because the next source chapter
uses it.  The reader must first see why the existing apparatus cannot answer
the open question.

## Frozen Artifacts And Boundaries

- Source candidate:
  `docs/AIpostdoc/finalBGS/bgs_expanded_panel_reader_edition_2026_07_25/bgs_expanded_panel_reader_edition.tex`
- Source TeX SHA256:
  `5d17f76e8340b4ebd7472a91866293769a371319ad4b7d8dc77e98aa04426241`
- Source PDF SHA256:
  `09072cd6f1ac67ddc100e13dbd3318fa4053073810a1f5d46c3e00ff3fce1d9f`
- Source PDF extent: 363 pages.
- New candidate directory:
  `docs/AIpostdoc/finalBGS/bgs_concept_first_reader_edition_2026_07_25/`

The source candidate remains unchanged as the comparison baseline.  The new
candidate inherits the complete source and replaces its introductory reader
path and first numbered Part by inclusion.  Existing later technical chapters
are retained, with only major-Part and major-chapter entry repairs where the
new teaching path changes what the reader can be assumed to know.

This is an editorial and pedagogical reconstruction.  It does not authorize a
new economic model, calibration, estimation, simulation, scientific claim,
publication decision, or deletion of unresolved branches.

## Reader-Belief Spine

The new path must produce the following cumulative change:

1. A lower-bound central bank needs another instrument, but an asset swap need
   not affect real activity.
2. The BGS sign pattern makes the transmission mechanism a genuine puzzle.
3. A household example establishes feasible choice before preferences,
   preferences before utility, deterministic discounting before marginal
   choice, and marginal choice before first-order conditions.
4. A constraint's shadow value is earned before a multiplier or Lagrangian is
   named.
5. A two-state payoff example establishes why expected payoff is insufficient
   before the stochastic discount factor is derived.
6. A firm example separates current production from investment and future
   capacity before Tobin's q and marginal cost enter.
7. A numerical bank balance sheet establishes why net worth is scarce before
   leverage, incentive constraints, spreads, and QE portfolio balance enter.
8. Market clearing joins the separate decisions before general equilibrium is
   named; inherited quantities, news, current choices, and data records are
   encountered before states, shocks, controls, and observables are classified.
9. Only after this construction is the acronym DSGE introduced.
10. A level comparison establishes the need for a steady state and local
    approximation before log-linear notation is taught.
11. A two-date policy example establishes why a lower bound is a regime-path
    problem before OccBin or efficient-OBC language appears.
12. The assembled sign chain creates the exact questions asked of BGS's
    equations, code, outputs, posterior objects, and policy masks.

## Execution Plan

### 1. Preserve and recompose the opening

Create a new candidate from the complete source.  Replace the existing front
reader route wholesale with a concept-first book-length opening.  Retain useful
facts and equations, but do not retain their old order merely to minimize the
diff.

### 2. Rebuild Part I as consolidation, not a glossary

Replace the terminology-first Chapter 1 with two reader-facing chapters.  The
first revisits the running economy to classify inherited objects, current
choices, news, expectations, data records, levels, deviations, and equilibrium
relations after the reader has met them.  The second states the reconstruction,
reproduction, and structural-validation questions and explains why the
predecessor literature appears in its chosen order.

The compact DSGE system notation is allowed only at the end, as a compression
of an already understood economy.

### 3. Repair the long-range handoffs

At each major Part, connect the current technical burden to the running QE
question.  The GK chapter inherits the household pricing and bank-capacity
examples; the SW chapter inherits the firm and consumption examples; the OBC
chapters inherit the two-date path example; the BGS chapters inherit the
candidate-question map; the computation chapters inherit the sequence of
scientific experiments; the conclusion must answer the opening puzzle.

This step changes entry logic, not the source-led order inside accepted
canonical derivations.

### 4. Audit prerequisite order and equation exposition

For every important display in the new opening and Part I, verify: need, symbol
definitions, units, timing, assumptions, derivation status, plain-language
meaning, sign or limiting case, and downstream use.  Search the later body for
references to replaced labels and retain label compatibility.

### 5. Preserve and build

Check that the new candidate still contains all later Parts, chapters, figures,
bibliography entries, and technical archive material from the source candidate.
Compile from `docs/AIpostdoc/finalBGS` so parent-relative figure paths resolve.
Treat page growth as descriptive only.

### 6. Read the rendered result as a learner

Inspect the rendered opening and every major Part boundary.  Test the local
interruption question: using only the preceding page and the new opening, can a
non-DSGE technical reader say why the new concept is needed and what its symbols
mean?  Repair failed transitions in the TeX, then rebuild.

Close with separate verdicts for reader comprehension, mathematical integrity,
source fidelity, and rendering.  Independent panel acceptance remains pending.

## Skeptical Plan Review

The first draft of this plan would have stopped after household asset pricing.
That was rejected because it would optimize one conspicuous transition while
leaving firms, banks, equilibrium, DSGE vocabulary, approximation, and the
lower bound to arrive by the old compressed route.

The revised plan passes preflight for these reasons:

- **Baseline:** it is the actual 363-page candidate, hash-bound above, not the
  rejected 36-page synopsis or a stale 119-page report.
- **Criterion:** the criterion is teachable conceptual order in the rendered
  artifact, not length, compilation, heading counts, or an author checklist.
- **Preservation:** the source candidate remains untouched and the complete
  technical body is inherited by the new candidate.
- **Stop condition:** compilation or a local good passage cannot close the
  task; the opening must reach the later Parts and the rendered entry points
  must be inspected.
- **Hidden assumptions:** the reader is assumed to know algebra, elementary
  calculus, probability, and scientific modeling, but not optimization jargon,
  macroeconomic institutions, DSGE conventions, or BGS history.
- **Environment:** the build runs from the parent `finalBGS` directory because
  retained figures use parent-relative paths.
- **No proxy promotion:** page count, TeX success, label checks, and preserved
  headings can veto defects but cannot certify readability.
- **No local optimization:** the execution unit spans the full conceptual
  ladder and major-Part handoffs, while leaving source-led technical derivation
  order intact.

The plan therefore proceeds to manuscript execution.
