# Final independent regression review: recurrence candidate

Date: 2026-10-22  
Review type: bounded, read-only regression review  
Candidate: `recurrence_exec_v4`  
Comparator: frozen `monograph_v7`

## Verdict

**One material reader-path wording defect; otherwise pass for the bounded regressions inspected.** Chapter 20 attributes its 8/10/9 scalar filter example to Chapter 2, whose worked example instead uses a prediction of 0.8, observation of 1.4, and update to 1.1. The 8/10/9 arithmetic in Chapter 20 is correct. This is a wording or placement repair; it does not call for another source or mathematical check.

Chapter 18 and Chapter 19 make the problem, mechanism, required change or diagnostic, and current status clear in the inspected passages. I found no additional blocking gap in those transitions. One optional local precision edit would prevent a Chapter 18 holder-swap sentence from implying that the 10-to-8 entrant calculation measures the entire effect on future bank capacity.

## Frozen artifact bindings

The candidate PDF hash and page count match its manifest: `recurrence_exec_v4`, 531 pages, SHA256 `ea6c337bf5d48d542d77224824b3461bc3449ab677d826cfa388564bf263f15b`. The comparator is the frozen `monograph_v7`, 529 pages, SHA256 `75986b7f9a149f68f8e670cabea61106e655e25502f77251055a4149d68a2578`. I independently recomputed both PDF hashes and page counts.

The v4 build manifest records these relevant source hashes:

| Active source | v7 SHA256 | v4 SHA256 |
|---|---|---|
| `paper_appendix_mathematical_issues_reader_chapter.tex` | `bf4e4a5094c70db1ca63c90bb8c7e8b9ed9ec1b22c00f362516d0cb5cb06cc5e` | `1d8fff635862cd2e2bfb1470e79e79b642f6c0e6426f6b4476b47b189b272cb4` |
| `bgs_mathematical_economic_teaching_reconstruction.tex` | `88a4ff5549db9ea744de4bba879d91b939cde75c27c1c1b9a3e6afe500172367` | `08763025bf07d0578d30f7ac1371e18adddf17074e72021e4e65a7203a4a3204` |
| `parts_v_vi_scientific_reader_route.tex` | `87c8491a12a3da7291a31c744bc4d32259a95baa75b1b8cfb6f29ccbca33c96a` | `2642f92f78712fa0f3d771df5f29ccb7bdf66699cf33084aaf9c5e6f8418cfbd` |

The tree comparison shows five changed active TeX files, all documented in the execution plan. The v4 PDF and frozen v7/v16 trees were not edited during this review.

## Findings

### Material: Chapter 20 misattributes its worked example

On printed p. 339 (physical PDF p. 354), the preface says “Recall the scalar update from Chapter 2,” then gives a Gaussian prediction with mean 8, variances 0.08, observation 10, and updated estimate 9. Chapter 2’s actual worked update on printed p. 33 (physical p. 48) uses a prediction of 0.8, survey observation 1.4, and updated estimate 1.1. Chapter 20 derives the 8/10/9 example immediately afterward on printed pp. 340–341 (physical pp. 355–356).

The scalar filter logic is the same, and the Chapter 20 calculation is internally correct; the specific example is not a recall from Chapter 2. Revise the callback to identify the shared filtering logic without attributing these numbers to Chapter 2, or move the 8/10/9 reminder after the Chapter 20 derivation as a bridge to the vector filter. This is a **wording/placement repair only**. The rendered preface and following opening page have no clipping or material layout defect.

### Optional precision: Chapter 18 holder-swap scope

The opening of Chapter 18 (printed p. 311, physical p. 326) correctly calls the 10-to-8 change a direct entrant-wealth effect and says it is not the total equilibrium response of bank net worth or capacity. In the later holder-swap discussion (printed pp. 316–317, physical pp. 331–332), one sentence says the bank-held reading lets a holder swap “reduce future bank capacity.” The nearby explanation does establish a change in entrant wealth, but the sentence would be locally more precise as “reduce future bank capacity through the entrant component,” with other channels held fixed.

This is an **optional wording clarification**, not a contradiction that blocks the candidate. It needs no additional source or mathematics check because the opening passage already states the scope correctly and the 10-to-8 arithmetic was checked in the prior bounded review.

### Chapter 18–19 issue-to-status transitions

In the bounded Chapter 18–19 read, each primary issue is linked to its mechanism and an explicit change or diagnostic, with status stated either in the Chapter 18 summary table (printed p. 312) or Chapter 19 summary table (printed p. 328), and elaborated in the following sections.

Chapter 18 distinguishes the principal outcomes: C.75’s product-rule and conditional-sign correction is derived in the manuscript, while the full stochastic corrected model remains unrun; the C.25/C.77 entrant discrepancy with the YAML hybrid is established, while historical runs keep their original equations; C.79’s exposition is corrected and inspected YAML already has the positive payoff form; C.38 and the YAML helper remain different formulas without a tested common implementation. The chapter separately identifies capital timing, zero-baseline liquidity units, rate mapping, wage definition, observations, and appendix closure as reconstruction requirements, without asserting that each is an observed code defect. Appendix J retains both endpoint candidates pending source evidence; Appendix L remains underclosed pending specified economic and measurement relations.

Chapter 19’s status table and detail preserve the distinction between local repair and scientific validation. Loader shims enabled the recorded author-output replay but did not patch upstream pydsge; matched-point objective accounting explains most of one posterior-kernel gap while full function agreement remains unproved; recomputation of derived constants is required but region-wide bridge validation is incomplete; a finite proposal covariance is not an identified or converged posterior; single-coefficient liquidity tests do not establish zero effect; and flagged lower-bound paths remain unresolved after the wider search. The later sections give the corresponding interface, density, perturbation, derivative, liquidity-channel, or regime-margin checks.

**No further issue → mechanism → change/diagnostic → status transition is missing in the bounded Chapter 18–19 review.** Their unresolved items are named as unresolved rather than presented as completed repairs. I found no separate Chapter 18–19 wording or layout defect requiring another source/math check.

## Other bounded regression observations

The prior source and rendered-page checks recorded in `central_plan_review.md` and the execution record cover the Chapter 14 examples and dependency map, Chapter 16 entrant timing and settlement, Chapter 18 corrections, Chapter 19 curvature illustration, and Chapter 20 filter passage. The checked arithmetic and the key source/code distinctions remain intact in v4. The v4 Chapter 14 clarification distinguishes household direct holdings from investment and next-period capital services. The Chapter 16 entrant example remains scoped to the entrant component and does not claim a full-equilibrium QE response.

## Scope limit

This is a focused regression review of changed reader-facing material and the Chapter 18–20 transition discussed above. It is **not** a complete-Chapter regression, cumulative Part regression, continuous whole-book read, v16-to-v7 deletion audit, or human acceptance verdict. The execution plan correctly leaves those tasks pending. No new build was needed for this wording finding; the bound v4 rendered pages were inspected directly.
