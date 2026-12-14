# BGS Complete Visual Teaching Integration Program

Date: 2026-07-31

Status: `executed_author_review_complete_claude_review_blocked_human_reader_pending`

## Purpose

Integrate every positive decision in the section-by-section visual-aids audit
into a new, non-overwriting version of the BGS report.  The purpose is not to
maximize figure count.  It is to let a chemistry or physics panel reader see
the economic, temporal, algebraic, and evidentiary relations that the current
prose and equations otherwise require them to simulate mentally.

The governing audit is:

`docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction_2026_07_30/section_by_section_visual_aids_audit_2026_07_30.md`

It contains 306 `ADD` decisions.  Those decisions are editorial obligations,
not 306 independent drawings.  The execution begins by binding each decision
to a master visual, local variant, exact reuse, shared local placement,
existing scientific plot, or cross-reference.

## Reader And Teaching Contract

The primary reader is scientifically sophisticated but is not assumed to know
DSGE, New Keynesian macroeconomics, Bayesian estimation, Dynare, pydsge, or
occasionally binding constraint methods.

The completed report should let that reader explain, in order:

1. why QE is interesting when the short policy rate cannot move normally;
2. why changing an asset's holder can change its required return;
3. how the balance-sheet effect reaches investment, capital services,
   marginal cost, inflation, and consumption;
4. why a lower-bound solution is a path-consistency problem;
5. how the BGS equations assemble the household, firm, bank, policy,
   measurement, and shock blocks;
6. which mathematical ambiguities create genuinely different candidate
   economies;
7. which pydsge and numerical findings concern software, model definition,
   posterior geometry, replay, or exact regime validity; and
8. why the final restricted verdict follows.

Every new visual placement must have:

- a concrete question before the visual;
- one main relation or comparison;
- labels in the vocabulary already taught at that point;
- an interpretive caption rather than an inventory of marks;
- prose afterward that connects the visual to the local derivation or result;
- text and shape encodings that do not rely on color alone.

Visuals supplement equations and derivations.  They never replace them.

## Baseline And Output

Protected source baseline:

`docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction_2026_07_30/`

Protected PDF baseline:

`docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction_visual_aids_2026_07_30.pdf`

Baseline TeX SHA-256:

`ce9106819ca9ce8a2972c8116126300c6a9829081927d5934d1303f647d2fc48`

Baseline PDF SHA-256:

`a8be134fd25eddd7081f928730beb74c9856e07ffa980f20847904fad411ee8a`

New source candidate:

`docs/AIpostdoc/finalBGS/bgs_complete_visual_teaching_reconstruction_2026_07_31/`

New PDF candidate:

`docs/AIpostdoc/finalBGS/bgs_complete_visual_teaching_reconstruction_2026_07_31.pdf`

The baseline is never overwritten.  Existing equations, derivations, source
boundaries, external scientific figures, and substantive qualifications are
preserved unless an exact duplicated passage is removed with a named retained
location.

## Visual System

The report will use a stable grammar:

- time runs from left to right;
- households, firms, banks, the central bank, policy, and observations keep
  stable colors and shapes;
- solid arrows show physical, accounting, or mathematical dependence;
- dashed arrows show expectations, counterfactuals, or candidate alternatives;
- red marks an actual contradiction or failed inequality, not importance;
- an outlined or hatched block marks an absent or fixed model component;
- repeated visual families preserve geometry while labels become more precise.

The expected families include physical clocks, balance sheets, payoff trees,
capacity geometry, QE holder swaps, macro propagation, price and wage vintages,
rate and regime paths, substitution ladders, state/control maps, equation-family
maps, liquidity feedback, candidate trees, measurement transformations,
parameter transformations, generated-truth routes, posterior geometry,
published-object provenance, restricted-model silhouettes, and code/model
translation.

## Decision Ledger

Before TeX insertion, create a complete ledger with one row for each of the 306
`ADD` decisions.  Each row records:

- audit decision number and heading;
- priority;
- reader question and main message;
- master visual ID and family;
- first-use section;
- disposition: new master, adapted variant, exact reuse, shared placement,
  retained existing visual, or cross-reference;
- rendered placement ID when applicable;
- source file and local insertion anchor;
- whether surrounding bridge prose is required;
- completion and rendered-inspection state.

The ledger must reconcile exactly to 306 decisions.  Master-design count,
variant count, placement count, shared-decision count, retained-existing count,
and cross-reference count must reconcile to the same total without double
counting.

## Implementation Batches

### Batch 1: Entry Economics And Reader Toolkit

Cover Chapters 1--3: the small economy, saving, uncertainty, capital, bank
capacity, equilibrium, timing, linearization, lower-bound paths, equation
roles, units, reconstruction, and candidate propagation.

### Batch 2: QE Mechanism And Lower-Bound Logic

Cover Chapters 4--7: asset payoffs, bank funding and capacity, the three-sign
macro propagation, notional/actual/observed rates, guess-solve-verify, scalar
backward solution, closed-form spells, and rank-revealing preprocessing.

### Batch 3: BGS Assembly, Branches, And Issue Chapters

Cover Chapters 8--16: state-space motivation, BGS equation families, liquidity,
candidate branches, experiments, mathematical issues, pydsge issues, evidence
objects, the four break families, and the return to the purchase.

### Batch 4: Source-Led Foundation And Complete Derivations

Cover Chapters 17--21: GK bank recursion, QE ownership, long bonds, SW macro
carrier, price and wage setting, OccBin, efficient OBC, and source-order BGS
derivations.  These visuals must stage long equations and expose the origin of
terms without replacing source-led algebra.

### Batch 5: Candidate, Evidence, Implementation, And Technical Record

Cover Chapters 22--29 and the reference guide: candidate propagation,
cross-checks, YAML/MOD translation, posterior geometry, published objects,
official-mask evidence, restricted-model surfaces, belief updates, and final
cross-reference maps.

### Batch 6: Part Transitions And Purposeful Recurrence

Insert only the deduplicated Part-transition and scene-title recurrences that
are locally necessary.  A recurrence must retrieve, re-express, deepen, or
apply an earlier visual.  Verbatim repetition without a new payoff is rejected.

## Verification After Every Batch

1. Compile the new master with the repository's normal LaTeX route.
2. Reject fatal errors, undefined citations or references, duplicate labels,
   overfull boxes, clipped diagrams, and illegible labels.
3. Inspect each changed visual with the preceding question, following
   derivation, caption, page break, and next transition at normal resolution.
4. Read the complete affected chapter to detect a decorative insertion,
   abrupt return to inherited prose, notation drift, or duplicated teaching.
5. Confirm that no displayed equation, derivation, external scientific figure,
   or substantive qualification disappeared.
6. Update the decision ledger with actual placement and inspection evidence.

After every two Parts, inspect the cumulative reader route.  At the end,
perform one complete-document structural and rendered regression and one fresh
model-reader review.  The model reader may identify interruption points but
cannot certify human acceptance.

## Skeptical Plan Audit

### Wrong-baseline risk

The baseline is the 465-page July 30 visual-aids candidate, not the 311-page
committee report, the 423-page reader rewrite, or the earlier 453-page teaching
candidate.  Hashes and paths above freeze the comparator.

### Proxy-metric risk

Neither 306 resolved rows, 120 named visual concepts, 248 rendered placements,
page growth, compilation, nor a fresh-model pass is a readability criterion.
They establish coverage, production, preservation, rendering, or an
independent diagnostic only.  The final audited reconciliation is 248
placements, 22 linked recalls, 35 decisions satisfied by a shared placement,
and one conditional omission; this replaces both the rejected early estimate
of roughly 180 placements and the intermediate 246-placement reconciliation.
The final correction was necessary because the matched-model checklist had
been misclassified as a shock-receiver picture, while the bank-exit branch and
the result-to-question map had no genuine earlier placement to share.

### Local-optimization risk

Figures are not inserted into unchanged prose mechanically.  A placement that
lacks a motivating question or interpretive bridge triggers local prose repair.
The whole affected chapter is reread after each batch.

### Content-collapse risk

The new candidate is a copy.  Baseline hashes remain frozen.  Equation,
external-figure, label, word, and page comparisons are rerun.  No useful
derivation is deleted for space; the report is allowed to grow.

### Duplication risk

Chapter-scale decisions, child-section decisions, scene-title reconciliation,
and later technical recurrences may refer to one master or one placement.
The ledger resolves these before insertion.  A decision does not automatically
create a figure.

### Mathematical-drift risk

New diagrams explain relations already present in checked prose and equations.
If the intended arrow, sign, timing, or unit cannot be supported from the local
derivation or source-bound finding, the visual is held unresolved rather than
invented.

### Environment risk

The baseline currently compiles with `latexmk -pdf`.  The copied source keeps
the same LaTeX dependencies and external figure paths.  Compilation is tested
immediately after establishing the copy and after each batch.

### Stop and repair conditions

Execution pauses for local repair if a batch changes the scientific target,
removes useful content, creates an unreadable page, breaks references, or
cannot reconcile its ledger rows.  A difficult diagram is simplified, split,
or rejected; it is not allowed to become a dense poster.

Preflight verdict:

`PASS_AFTER_REPLACING_FIXED_FIGURE_QUOTA_WITH_EXACT_DECISION_LEDGER`

The plan answers the stated problem because it binds all 306 decisions to the
actual report, prevents 306-figure overproduction, preserves the scientific
body, and requires each rendered visual to participate in the local teaching
sequence.

## Completion Boundary

The execution can establish:

- all 306 positive audit decisions have an explicit disposition;
- the deduplicated visual system is present in the new TeX/PDF;
- the report's scientific content is preserved;
- the candidate compiles and the inserted visuals are legible;
- a fresh model reader can or cannot reconstruct the intended local chains.

It cannot establish final panel acceptance.  Final status remains
`independent_human_reader_pending` until the finished draft is tested by its
actual audience.
