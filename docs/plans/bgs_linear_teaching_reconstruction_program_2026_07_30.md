# BGS Linear Teaching Reconstruction Program

Date: 2026-07-30

Status: `complete_candidate_independent_human_reader_pending`

Time box: 10 hours

Protected baseline TeX:
`docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex`

Protected baseline PDF:
`docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite.pdf`

New candidate directory:
`docs/AIpostdoc/finalBGS/bgs_linear_teaching_reconstruction_2026_07_30/`

## Objective

Create a separate, compiled BGS report in which a chemist or physicist with
calculus and elementary probability can follow the complete scientific
argument without already knowing DSGE macroeconomics.  The report must lead
the reader from the practical QE problem through household, firm, bank,
lower-bound, reconstruction, computational, and verdict objects in one
continuous teaching narrative.  It must preserve the protected report's
derivations, evidence, errors, qualifications, figures, source boundaries, and
reproducibility material without treating brevity as readability.

## Human Reader Contract

The reader must be able to explain, in order:

1. why asset purchases can matter when the short interest rate reaches its
   lower bound;
2. why changing an asset's holder can change its required return only under
   particular frictions;
3. how household saving, bank leverage, firm investment, marginal cost,
   inflation, and consumption connect;
4. why a lower-bound regime is an equilibrium path rather than a label;
5. which BGS equations and implementation choices are ambiguous, incomplete,
   inconsistent, or wrong relative to their stated targets;
6. what the pydsge, Dynare, posterior, replay, and lower-bound calculations
   actually establish; and
7. why the final verdict follows without relying on internal project history.

Every mechanism-bearing equation must be motivated, derived or source-anchored,
typed, timed, interpreted, checked in a limiting or numerical case, and used to
earn the next step.  No premise required now may be deferred to a later chapter
or technical appendix.

## Plot And Running Case

The running case is one recession, one lower-bound episode, one central-bank
purchase of twenty long-asset units, one constrained private banking system,
and one firm deciding whether to install another machine.  It accumulates
through the report:

```text
recession and lower bound
-> central bank buys a long asset
-> somebody must sell and hold the replacement asset
-> scarce bank capacity changes the required spread
-> capital value and investment move
-> productive capacity, marginal cost, inflation, and consumption respond
-> the proposed lower-bound path must verify its own inequalities
-> the paper and code must compute this same economic object
-> the evidence determines a restricted verdict
```

Each bounded unit follows:

```text
current belief
-> concrete obstacle
-> one new idea
-> visual or worked reveal
-> notation and formal equation
-> complete derivation where required
-> interpretation and limiting case
-> return to the running purchase
-> changed belief
-> unresolved next question
```

Four live conceptual items are a conservative scene budget.  This controls
staging, not document length or mathematical depth.

## Candidate Architecture

1. **The purchase that seems too small to matter.** Introduce the recession,
   lower bound, balance-sheet swap, BGS sign puzzle, and need for a model.
2. **How economists build a controlled economy.** Teach feasibility,
   preference, discounting, uncertainty, states, controls, shocks, and
   observables only when the running case requires them.
3. **The household lends one unit.** Derive the deterministic and stochastic
   Euler equations and establish the safe-return benchmark.
4. **A bank whose own promise limits its size.** Build the balance sheet,
   incentive constraint, value recursion, Lagrangian, FOCs, leverage, and
   excess returns from one bank and one purchase.
5. **The central bank changes who must carry the asset.** Derive market
   clearing, household arbitrage, QE reallocation, spread effects, long-bond
   duration, aggregation, and the cases in which QE becomes ineffective.
6. **The firm considers another machine.** Derive capital valuation,
   investment adjustment, productive services, marginal cost, price setting,
   inflation, wages, policy, and the lower-bound consumption response.
7. **A floor is a path, not a sticker.** Solve a small binding-duration problem
   before OccBin and efficient-OBC matrices; derive and verify the regime
   inequalities.
8. **The published rows meet the economy we have built.** Reconstruct BGS
   Appendix C, its measurement system, flexible-output closure, and candidate
   branches around the running mechanism.
9. **Six ambiguities that change the answer.** Teach capital timing, bank
   discounting, entrant assets, zero-baseline liquidity, long-bond returns, and
   missing closure as changes to already-familiar objects.
10. **What a computer can and cannot settle.** Build the transition,
    observation, filtering, likelihood, prior, posterior, and regime-validation
    objects before reporting numerical evidence.
11. **The paper, code, and released outputs answer different questions.** Give
    the pydsge, Dynare, replay, table, figure, posterior, and OBC evidence in
    scientific-question order rather than project chronology.
12. **All errors and gaps, reconstructed one last time.** Organize every paper
    and code issue in prose sections, with the error, reason, consequence,
    derivation location, and evidence location.
13. **Back to the purchase.** Reconstruct the entire sign chain, state the
    restricted verdict, identify what would overturn it, and close the opening
    question.
14. **Technical source and reproduction record.** Preserve exhaustive source
    equations, implementation details, figures, and provenance.  This layer may
    support verification but may not contain a premise needed to understand
    Chapters 1--13.

## Losslessness Contract

Before candidate completion, every protected substantive object must be
classified as retained, rewritten, expanded, moved, merged without loss,
temporarily repeated for teaching, or deleted with a concrete redundancy or
correctness reason.  Controlling preservation checks include compiled label
sets, bibliography keys, figures, tables, equation families, scientific
branches, numerical evidence, and section-level destination mapping.

The following vetoes fail the candidate:

- overwriting either protected baseline path;
- a reader-facing introduction followed by an unchanged technical body;
- deleting difficult derivations instead of teaching them;
- shrinking the document as a readability target;
- placing a needed definition or derivation only in the technical record;
- preserving content only through a claim that an inherited block exists;
- counting a build, inventory, review form, or model verdict as comprehension;
- using internal run identifiers or workflow vocabulary as the reader's
  organizing language; or
- claiming human acceptance without an actual human reading verdict.

## Execution Sequence

### Stage 1: Freeze And Diagnose

- Bind current TeX/PDF hashes and repository state.
- Initialize whole-document and hierarchical ledgers.
- Reuse prior exhaustive inventories only as preservation inputs; current
  reader dissatisfaction controls the comprehension verdict.
- Record a section-level confusion and destination map.

### Stage 2: Establish The Pilot Pattern

- Reconstruct the bank-constraint-to-spread unit completely.
- Include the bank objective, accounting, promise-keeping constraint,
  recursion, Lagrangian, FOCs, leverage, QE reallocation, spread, and
  ineffectiveness limits.
- Render and inspect it before applying the pattern elsewhere.

### Stage 3: Reconstruct The Whole Main Narrative

- Draft Chapters 1--13 in document order.
- Apply the scene-to-equation pattern to every mechanism-bearing unit.
- Use purposeful recurrence rather than restarts.
- Carry the running purchase and firm decision through every Part.
- Replace dense introductory tables with sequential visuals or worked cases;
  retain tables only after their objects have been taught.

### Stage 4: Preserve The Technical Depth

- Integrate exhaustive source, equation, implementation, numerical, figure,
  and provenance material after the concluded argument.
- Add precise forward references from the main narrative where verification
  detail is optional.
- Confirm that the main narrative remains independently reconstructible.

### Stage 5: Compile And Repair

- Build with `latexmk -pdf` from the new entry point.
- Fix undefined references, citations, malformed identifiers, overfull boxes,
  clipped displays, typography, and navigation defects.
- Inspect rendered pages at normal resolution as well as global contact sheets.

### Stage 6: Development Reader Probes

- Give bounded completed units to fresh model readers with only the reader
  profile and reconstruction questions.
- Treat their failures as repair triggers, never as acceptance.
- Patch the TeX at every reproducible interruption.

### Stage 7: Final Audits

- Recompute whole-document and hierarchical coverage against the exact final
  hashes.
- Reconcile protected content and justify every deletion.
- Audit notation, language, derivation staging, promise payoff, repeated
  introductions, chronology leakage, and conclusion-to-opening closure.
- Record reader-comprehension, mathematical-integrity, source-fidelity, and
  typography ledgers separately.
- End as `complete_candidate_independent_human_reader_pending` unless a human
  supplies the final verdict.

## Skeptical Preflight

The plan was audited before execution.

- **Wrong baseline:** avoided by binding the current dirty-worktree TeX/PDF
  bytes, not an older committed copy.
- **Proxy promotion:** builds, page counts, model reads, and inventories are
  diagnostic only.  They cannot establish readability.
- **Missing stop condition:** stop only for protected-path mutation, content
  loss without disposition, mathematical/source drift, an unbuildable
  candidate after focused repair, or the 10-hour frontier.  A failed local unit
  triggers repair rather than abandonment of the whole reconstruction.
- **Hidden assumption:** the protected report's scientific verdict and source
  boundaries remain fixed; the order and prose have no presumption of
  survival.
- **Environment mismatch:** the candidate uses the repository's existing
  LaTeX toolchain and relative evidence paths; no new package installation is
  planned.
- **Misleading success:** the final status explicitly reserves independent
  human acceptance.
- **Catastrophic compression risk:** the losslessness map, compiled-label and
  figure/citation checks, technical record, and deletion audit veto a repeat of
  the 300-page-to-36-page collapse.
- **Local-optimization risk:** completion requires an actual delta across all
  Chapters 1--13, not only a strong pilot or introduction.

Preflight verdict: `PASS_AFTER_WHOLE_DOCUMENT_DELIVERABLE_CLARIFICATION`.

## Execution Outcome

The program produced a separate 419-page candidate at
`docs/AIpostdoc/finalBGS/bgs_linear_teaching_reconstruction.pdf`.  Its final
SHA-256 is
`bb09826028da5851f17a5c55ce4779e49d4f78076d01083b94e14876f0642cb3`.
The protected 423-page TeX and PDF retain their task-start hashes.

The main narrative now runs through Chapters 1--14 before a separate
verification record.  Protected source-order derivations, implementation
history, figures, and numerical provenance remain available after the verdict;
no premise needed by the main argument is introduced there for the first time.
The final preservation comparison found zero missing protected compiled
labels, zero missing graphics routes, unchanged citation and bibliography
coverage, and a larger source-level displayed-mathematics inventory.

The final build has no undefined citations or references, duplicate labels,
or overfull boxes.  Its 16 underfull warnings are inherited specialist-table
cells also present in the protected build.  Normal-resolution inspection and a
main-route contact sheet found no clipping, malformed display, broken heading,
or conclusion-to-verification collision.

A fresh development reader passed Chapters 11--14 and the verification-record
landing with no high- or medium-severity findings.  Its two concrete wording
findings were repaired and rendered again against the final candidate.  This
is model-review evidence only.  Independent human reader acceptance remains
pending.

The exact-hash whole-document and hierarchy inventories remain deliberately
`not_reviewed`: they identify 266 structural units, 474 equation nodes, and 21
density candidates, but have not been populated with invented stock judgments.
Their validators therefore do not certify a whole-document human read.

Final program status:
`complete_candidate_independent_human_reader_pending`.
