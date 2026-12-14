# Independent review of root's post-v4 repairs

Reviewer: `math_plan_review`. Implementer and integration owner: root.
Review date: 2026-10-22. No manuscript changes are made by this review.

## Scope and preflight

The comparator is the frozen `reviewer_validation_v5/source` tree; its PDF is
`74fc87f2850e86d54246df4cd93f37f1f17a4c1f860bf89bbd1d52104ca2aa14`.
That reviewer build is distinct from root's final `integrated_v5`, reviewed
here at SHA-256
`9e90c2bb4b516d79afc7b775f521393c85ce942612a6c1ed51ae55194e074ffb`
(548 pages). Eight frozen source hashes and the four technical-source hashes
are bound in `root_post_v4_algebra_checks.json`.
The earlier continuous review of integrated_v4 is frozen in
`root_repair_continuous_render_review.json` and its Markdown companion and
is not relabeled as a review of later pages.

This assignment checks RC01–06 and RC08–20 in Chapter 14 and the repeated
candidate-system passages, RR03–07 in root's earlier chapters, and the changed
visuals. RC07 was withdrawn: the frozen text already includes `beta^(i+1)`.
The check does not reassess historical simulations or authorize a different
empirical model. Authored Chapters 6–11 remain subject to a colleague's
independent review rather than acceptance by their author.

The skeptical preflight passes for a short deterministic algebra diagnostic.
The engineering question is whether the changed equations follow from their
stated primitives and whether the source/code distinctions survive repetition.
The exact baseline is the displayed level problem plus the inspected source
equations and executed reference rows, not the implementer's check script.
Primary criterion: exact symbolic residual zero under the recorded assumptions.
Nonzero residual, changed target, missing derivative term or an undisclosed
source convention vetoes the affected repair. Symbolic checks are explanatory
for manuscript-wide correctness and cannot promote the complete release.
No stochastic ranking, model run, estimation, GPU call, package install, or
external provider call is involved. The saved result is
`root_post_v4_algebra_checks.json`; rendering evidence will be recorded below
only after inspecting the actual integrated PDF.

Material assumptions are explicit: first-order perturbation is about a
deterministic balanced-growth reference; positive steady stocks admit log
deviations; zero steady central-bank stocks require additive deviations;
the bank FOCs require interior holdings; denominator divisions require the
stated nonzero/positive values. These are manuscript/source assumptions,
not newly chosen model defaults. A two-state exact inflation calculation tests
the failure of reciprocal-expectation equality away from that reference.
The wage trend factor is a disclosed local completion of the printed wage
indexation convention. It must not be represented as literal C.19–C.21 text.

## Source adjudication

The BGS primary extract, Appendix C.8–C.21, was inspected at lines 2360–2675.
C.8 defines the installed-capital operating cost/payoff; C.19–C.21 print only
inflation indexation. The revised wage paragraph explicitly supplies trend
wage growth and declares that difference. With real wages growing at gamma,
marginal utility scaling as gamma to minus sigma_c, and stationary hours,
the discounted wage-profit flow has factor beta*gamma^(1-sigma_c)=b_i.
This is the factor in the collected wage row. It does not justify adding a
sigma_c multiplier to the household MRS consumption coefficient: differentiating
the source nonseparable utility still gives `(C-h C_lag)L^sigma_l`.

SW2007 ECB Working Paper 722, technical equations 2 and 4 on printed pages
11–12, places `+epsilon_b` inside the negatively signed real-rate bracket.
The exact technical extract was read at lines 374–464. Pfeifer's executed
`.mod` rows 241–243 and 265–273 instead use `+b` in consumption and `+b/c3`
in asset valuation. Both therefore require `b=-c3 epsilon_b`, despite the
positive map in the file header. The repaired paragraph states that concrete
conflict. The source's missing explicit expectation on future inflation in
equation 4 does not affect this risk-premium sign comparison.

The recovered BGS YAML lines 166, 172, 175–180 and 204 were inspected.
`betabar=beta*gamma^(-sig_c)` already carries the marginal-utility growth
factor. Its liquidity helper has `betabar*theta*rho` and no additional M.
The source C.38 recursion is a distinct target with a direct funding spread.
`I_K=gamma-(1-delta)` and `I_Y=I_K*K_Y` identify the helper `K_Y` with
inherited capital per current output; converting to the manuscript's end-period
capital convention supplies `K/(gamma Y)`. This algebra does not certify the
rest of the YAML steady-state calibration.

The source/code paths and exact hashes are recorded in the diagnostic JSON.
The foundation table was initially flagged because its first repair still
used wrong chapters. Live source now correctly points to GK Chapter 6,
SW Chapter 7, OccBin Chapters 8/10, Boehl Chapters 9/11, and Boehl–Strobel
Section 14.1, checked against the current TOC.

## Exact calculation and rendered review

The independent diagnostic completed: all 18 conditional exact residuals are
zero. The two-state inflation counterexample gives E[1/Pi]=4/3 while
1/E[Pi]=1, making the exact Fisher distinction concrete. The run manifest
records the actual command, CPU-only SymPy environment, git commit and source
bindings. This is exact conditional algebra, not a model simulation.

`root_post_v4_render_review.json` records the actual 122 inspected v5 pages
in 27 ordered segments, every rendered-image hash, entry and exit knowledge,
judgment, and findings. All changed pages in the assigned early/root ranges
were inspected: PDF 8–15, 25–26, 43 and 212–213. Additional pages were read
for whitespace, diagrams and nearby context. All listed changed central
pages through PDF345 and their consequential repetitions were inspected.
The record intentionally does not claim continuous v5 coverage of skipped
central intervals. Root's independent continuous central reading is separate.

The earlier v4 continuous review of PDF1–83 and193–228 remains bound to the
v4 hash. `v4_v5_page_map.json` supplies whitespace-normalized content
equivalence for unchanged text; it does not turn those pages into newly
inspected v5 renderings. Authored Chapters6–11 retain colleague review.

The Part IV synthesis was read through its transition to Part V. It retains
the conditional nature of the mechanism, the one-point likelihood-parity
scope, the author-output/cross-draw-extrema identity, the bounded exact-regime
failure, and the distinction between source-derived corrections and historical
executed models. It does not select a unique corrected full BGS model.

## Current disposition

No remaining material RC/RR mathematical or source-fidelity blocker was found
in this reviewed scope. Two presentation findings remain visible in frozen
v5: the horizontal axis crosses the local-neighborhood label on PDF36 (RR03),
and `Chapter3` remains attached on PDF49 (RR04). Root has been informed and
owns their correction; their actual v6 rendering still requires inspection.
RR05–07 and the inspected RC01–06/08–20 repairs pass this bounded independent
review. RC07 remains withdrawn because beta^(i+1) was already present.

This review supports the repaired mathematical chains and their inspected
repetitions. It does not substitute for preservation review, unchanged-page
render evidence, human comprehension or final release approval.
