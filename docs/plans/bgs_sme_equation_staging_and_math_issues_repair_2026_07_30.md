# BGS Equation Staging And Mathematical-Issues Repair

Date: 2026-07-30

Status: `complete_candidate_independent_human_reader_pending`

## Scope

This is a focused second pass on the non-overwriting candidate
`bgs_sme_style_teaching_reconstruction_2026_07_30/`. Protected BGS versions and
other agents' active files are out of scope.

The target reader remains a chemistry or physics panel member with calculus and
elementary probability but no assumed DSGE, macroeconomics, Dynare, or pydsge
background. The starting artifact was the complete 453-page candidate, with
special attention to its 149-page reader-facing route through the conclusion.

## Reader Contract For This Pass

After this pass the reader should be able to:

- read every mechanism-bearing long display as a sequence of already-motivated
  relations rather than one unexplained block;
- identify the role, dates, units, assumptions, and downstream receiver of each
  term in a long equation;
- follow equation 4.30 from the bank balance sheet to the excess-return
  decomposition without holding all terms in memory at once;
- locate, in one reader-facing chapter, the mathematical problems and missing
  specifications in the BGS paper and Appendix C, with explicit pointers to the
  mechanism chapters that derive them and the evidence chapters that test them;
- distinguish a paper/appendix mathematical issue from a pydsge implementation
  or runtime issue; and
- understand which repaired finding changes the final QE verdict and which
  finding only limits a computational interpretation.

## Whole-Document Audit Before Editing

The equation audit is literal, not a count-based proxy. It inventories every
Part, chapter, section, subsection, and displayed equation in the candidate's
main route and records for each mechanism-bearing display:

1. the concrete question immediately before it;
2. equation role and equality status;
3. definitions, units, dimensions, and timing;
4. the derivation step or source anchor;
5. term grouping and plain-language interpretation;
6. a numerical, limiting, counterexample, or visual check;
7. the next consequence and transition; and
8. the repair or explicit no-repair disposition.

The audit must flag, at minimum:

- displays with more than three additive or multiplicative mechanism terms;
- displays containing both current and future dates without a timing sentence;
- displays introducing a vector, matrix, multiplier, or expectation without a
  preceding verbal definition;
- multi-line equations whose terms are not grouped by economic job;
- equations referenced later but not read back locally; and
- any paper/appendix issue that lacks a chapter pointer.

Counts and automated warnings are discovery aids only. They cannot clear the
equation or reader ledgers.

## Repair Batches

### Batch A: Equation 4.30 And Bank-Valuation Neighbors

Repair equation 4.30 (`eq:reader-p23-net-worth-decomposition`) by staging the
bank balance-sheet substitution over three displays:

1. write the deposit funding identity alone;
2. substitute it into next-period net worth with underbraces for asset payoffs,
   deposit repayment, and retained bank funds; and
3. collect the two excess-return terms and the net-worth term in a final compact
   equation.

Add a small two-column flow diagram or timeline showing one additional asset
unit, the additional deposit, the payoff, and the repayment. Read the collected
equation back into the opening 60/50-unit purchase example. Then audit the
neighboring recursive value, augmented discount factor, Lagrangian, KKT, and
portfolio FOC displays with the same ladder. Do not duplicate the full source
derivation; make the existing derivation locally reconstructible.

### Batch B: Other Long Mechanism Displays

In the reader route, repair long displays in the macro, lower-bound, efficient
OBC, BGS-candidate, and computational scenes. A display receives a local
derivation ladder when it has more than three conceptual terms or mixes levels,
expectations, and measurement objects. Use:

`question -> verbal relation -> notation legend -> grouped equation -> worked
case or limiting check -> consequence`.

Use diagrams only when they remove timing or state-transition simulation. Do not
replace equations with decorative boxes or add equations merely to increase
length.

### Batch C: Restore The Paper-And-Appendix Mathematical-Issues Chapter

Create a reader-facing chapter immediately after the BGS candidate
reconstruction and before the pydsge bugs chapter. It must contain sections,
subsections, and subsubsections rather than a dense table. Organize findings by
the economic object they change:

1. capital clock and C.75/C.76 timing;
2. bank valuation, C.77 entrant base, survival, and continuation value;
3. investment shock and C.79 normalization/receiver;
4. long-bond payoff, price/yield, and unit conventions;
5. liquidity level, zero steady state, and post-C.96 measurement/transition
   omissions;
6. wage and observation receiver ownership;
7. Appendix J/K/L source-boundary and model-definition gaps; and
8. how these issues re-enter the QE causal chain.

Every finding must state:

- what the paper or appendix writes or omits;
- why that is mathematically or economically consequential;
- the first equation or receiver affected;
- the detailed chapter where the derivation appears;
- the computational/evidence chapter where it is tested; and
- what the available evidence does and does not establish.

The chapter must explicitly distinguish paper/appendix mathematics from the
following pydsge chapter. The existing `errors_and_gaps_reader_chapter.tex`
is source material, not a drop-in replacement: reuse its findings with
reader-facing recomposition and explicit current chapter pointers.

### Batch D: Regression And Final Audit

After each batch:

- rebuild the candidate;
- inspect changed pages at normal resolution;
- run equation/reference and typography checks;
- verify no protected file changed;
- compare compiled labels and graphics routes against the previous candidate;
- check that no paper/appendix finding is duplicated as an unexplained second
  verdict; and
- reread the transition into and out of the repaired chapter.

The final audit must include the complete main route, not only changed pages.
It must record unresolved long-equation rows rather than claiming all equations
are easy. Human-panel acceptance remains pending.

## Skeptical Plan Audit

The plan passes the skeptical preflight with these constraints:

- Baseline: the current 453-page candidate, not the 311-page committee report
  or the protected 423-page rewrite.
- Primary criteria: equation-reader reconstruction and restored scientific
  synthesis in the live route. Page count, word count, label count, and build
  success are supporting diagnostics only.
- Stop condition: stop a batch if its repair changes a source claim, timing,
  target, or equation without a checked derivation/source anchor. Record the
  unresolved row and continue only after repairing the local evidence.
- Retention veto: any missing protected compiled label, figure route, source
  equation family, or named finding blocks completion.
- Language veto: no internal orchestration or governance vocabulary in the new
  reader-facing chapter; use economics, finance, statistics, and mathematics.
- Regression veto: do not call the document improved if the restored chapter is
  only a sidecar, if the main route becomes shorter by deleting useful content,
  or if long displays remain unexplained at their first occurrence.

Preflight verdict: `PASS_WITH_FOCUSED_EQUATION_AND_SYNTHESIS_REPAIR_REQUIRED`.

## Execution Result

All four batches were executed on the non-overwriting candidate. Protected BGS
versions and unrelated agents' files were not edited.

### Batch A: completed

- Equation 4.30 retains its number and is now preceded by the deposit-funding
  identity, named market-value positions, and a date-$t$ to date-$t+1$ flow
  diagram.
- Its substitution is grouped into capital excess payoff, bond excess payoff,
  and the return on the bank's own funds.
- The following recursion and derivative block uses explicit one-dollar
  experiments, limiting cases, and a continuation-value interpretation.
- The applied BGS net-worth block repeats the staging only where BGS notation,
  liquidity, or timing changes the reader's burden.

### Batch B: completed

- Consumption and investment equations were checked from level FOC through
  expansion, collection, final receiver, interpretation, and limiting case.
  They already met the standard after the preceding reconstruction, so the
  final audit records explicit no-change dispositions rather than padding them.
- The lower-bound block was checked through scalar one- and two-period
  solutions, numerical sign verification, named New Keynesian rows, matrix
  stacking, backward substitution, and forward path verification.
- The efficient-OBC block was expanded through scalar and matrix geometric
  sums, the telescoping identity, inverse condition, terminal manifold,
  duration map, and spell inequalities.
- The Appendix C household Lagrangian and the Kalman/likelihood block were
  staged through their prerequisite constraints and intermediate calculations.

### Batch C: completed

- `paper_appendix_mathematical_issues_reader_chapter.tex` is included in the
  live route as Chapter 11 after the candidate-family chapters and immediately
  before the pydsge issues chapter.
- Its printed pages 114--121 separately explain capital timing, investment
  normalization, C.75, C.77, C.79, liquidity, rate ownership, wage and
  observation ownership, post-C.96 closure, and Appendices I--L.
- Each finding explains why it changes the economics or statistics, points to
  the detailed derivation/evidence route, and states the inference the available
  evidence cannot support.
- The final section returns all findings to the QE causal chain and distinguishes
  paper/Appendix mathematics from pydsge implementation failures.

### Batch D: completed with human-reader boundary open

- Final candidate: 463 pages and 194,884 words under the documented common PDF
  extraction command.
- Compiled unique labels: 974; missing protected 843-label baseline labels: 0;
  missing 894-label predecessor labels: 0; duplicate labels: 0.
- External figure routes: 27 of 27 retained.
- Undefined references/citations: 0; overfull boxes: 0; fatal errors: 0.
- Sixteen inherited underfull lines remain in narrow technical tables.
- Normal-resolution inspection covered the bank decomposition, lower-bound
  backward rules, efficient-OBC duration derivation, BGS bank and Appendix C
  blocks, restored mathematics chapter, discount-factor branches, likelihood,
  and final diagnosis.
- Reader-facing register drift was removed from the repaired route. Software
  vocabulary remains only where actual software or model-to-data implementation
  is discussed.

### Independent issues Part: completed

- Part V, `Mathematical, Theoretical, And pydsge Issues`, now contains a
  reader map followed by Chapter 11 on the paper and appendices and Chapter 12
  on pydsge and the executable reconstruction.
- The map states where to look for each problem class and why evidence about
  one class cannot substitute for evidence about the other.
- The pydsge chapter is rendered from its authoritative source exactly once;
  the later specialist supplement begins with the Dynare and numerical detail.
- Part VI now contains computational evidence and Part VII contains the report
  conclusion. Live navigation prose was reconciled to those numbers.

The final audit is
`docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction_2026_07_30/equation_staging_and_math_issues_audit_2026_07_30.md`.
The second-pass comparison is
`docs/AIpostdoc/finalBGS/bgs_sme_style_teaching_reconstruction_2026_07_30/second_pass_comparison_and_changes_2026_07_30.md`.

Completion verdict:
`COMPLETE_CANDIDATE_INDEPENDENT_HUMAN_READER_PENDING`.

This verdict means that the requested authoring and preservation work is
complete. It does not mean that a chemistry or physics panel reader has accepted
the 463-page report, that every optional verification-record page is pleasant
to read, or that the BGS source ambiguities have been scientifically resolved.
