# D142 Continuation Checkpoint: Human Derivation Monograph

Date: 2026-06-29 HKT

Scope: interim checkpoint inside the active five-hour D142 monograph expansion
goal. This is not an overall BGS project-completion claim.

## 2026-06-29 Executable-Evidence Readability Repair

PI correction: the reader-facing chapters still contained internal run
language such as "package-local copies for B16, D75/D76, D139A, and D140" and
dense tables that made the report read like an evidence inventory rather than
a human-readable monograph.

Status label:

```text
EXECUTABLE_EVIDENCE_READABILITY_REPAIR_PASS_WITH_TYPESSETTING_WARNINGS
```

Plan/body repairs completed:

- Patched the D142 plan with an executable-evidence readability repair gate.
- Rewrote the pydsge repair-boundary table into enumerated paragraphs about
  source witnesses, historical runtime compatibility, working copies, and
  Dynare translations.
- Rewrote the pydsge-object map into enumerated paragraphs explaining model
  equations, steady-state formulas, transforms/bounds, priors, observables,
  and stored author-output objects.
- Rewrote the active-liquidity variants into explanatory prose instead of a
  compact H1/H2/H3 table.
- Rewrote the Dynare implementation-object and observable-mapping tables into
  step-by-step paragraphs for a fresh student.
- Rewrote the numerical claim ladder, same-surface objective accounting, MCMC
  mechanics discussion, author-output headline values, and final verdict table
  into enumerated reader-facing paragraphs.
- Removed reader-facing internal run labels from the executable-evidence
  chapters and adjacent cross-check narrative.

Current PDF after this update:

- PDF: `bgs_final_human_derivation_monograph_d142.pdf`
- TeX: `bgs_final_human_derivation_monograph_d142.tex`
- Current length: 197 pages
- Build command: `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_final_human_derivation_monograph_d142.tex`
- Text extraction command: `pdftotext bgs_final_human_derivation_monograph_d142.pdf pdf_text_extract.txt`

Checks:

- `latexmk` succeeded.
- `pdfinfo` reports 197 pages.
- Rendered-text scan returned no hits for `package-local`, `D75`, `D76`,
  `D139A`, `D140`, `D63`, `D56`, `D57`, `D83`, `D86`, `D137`, `D138`,
  `D141`, `B16`, `Alias`, `Current status`, `Claim & Verdict`,
  `Rung & Question`, `What it contains`, `Why a student needs it`,
  `Published target`, `Reconstructed value`, or `Author-output replay`.
- Rendered text confirms the rewritten sections now appear as reader-facing
  prose: "Local Reconstruction Boundary", "The implementation layer has four
  families of files", "The numerical evidence must be read as a ladder",
  "The objective accounting was as follows", and "The headline results were".
- Log scan still shows overfull hbox warnings from the committee-readiness
  preface sentence, one existing bold paragraph heading, long running headers
  for Chapters 9 and 11, and one tiny prose overfull in Chapter 9. The large
  decimal-number overfull warnings introduced during the rewrite were removed.

Nonclaim:

This repair improves human readability and removes internal evidence-ID
leakage. It does not change the scientific status: the report remains a
bounded reconstruction draft, not a committee-ready publication-grade
replication report.

## 2026-06-29 Committee-Readiness Boundary Update

PI correction: if the empirical and computational results are not
publication-grade, the project remains far from a review-committee submission.
The D142 PDF is therefore labeled as a human-readable reconstruction draft with
bounded computational evidence, not a committee-ready final report.

Status label:

```text
NOT_COMMITTEE_READY_PUBLICATION_GRADE_RESULTS_MISSING
```

Plan/body repairs completed:

- Patched the D142 plan with a committee-submission gate and publication-grade
  evidence contract.
- Added an explicit preface warning that the monograph is not yet a committee
  submission report.
- Added Chapter 11 section "Why This Is Not Yet Committee-Ready".
- Expanded the evidence-upgrade section from a short four-item list to a
  publication-grade package: final candidate selection, same-surface tracked
  pydsge/Dynare code, broader cross-software checks, active-liquidity decision,
  posterior diagnostics, known-truth or equivalent correctness test, and
  independent counterfactual regeneration.

Current PDF after this update:

- PDF: `bgs_final_human_derivation_monograph_d142.pdf`
- TeX: `bgs_final_human_derivation_monograph_d142.tex`
- Current length: 197 pages
- Build command: `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_final_human_derivation_monograph_d142.tex`
- Text extraction command: `pdftotext bgs_final_human_derivation_monograph_d142.pdf pdf_text_extract.txt`

Checks:

- `latexmk` succeeded.
- `pdfinfo` reports 197 pages.
- Rendered text confirms the new "Why This Is Not Yet Committee-Ready" and
  "What Would Upgrade The Evidence" sections appear.
- Rendered text confirms the document states that it is a serious draft, not a
  submission-ready verdict.
- Rendered text confirms the document does not claim final BGS truth, full-54
  certification, active-liquidity repair, publication-grade posterior
  convergence, or an independent Dynare counterfactual replication.
- Log scan shows remaining overfull hbox warnings, mostly long running headers
  for Chapters 9 and 11 plus two small prose overfulls. These are typesetting
  issues, not scientific-claim blockers, but they should be cleaned before any
  polished distribution.

Publication-grade gaps that still block committee submission:

- No selected final candidate model with active-liquidity inclusion/exclusion
  settled at publication standard.
- No tracked pydsge and Dynare implementation pair shown to agree beyond a
  local raw-mode surface.
- No publication-grade posterior protocol with convergence diagnostics and
  posterior economic moments.
- No accepted known-truth synthetic-data recovery or equivalent correctness
  test for the selected final candidate.
- No independent regeneration of the paper's counterfactual from model, data,
  estimated posterior objects, shocks, and policy masks.
- No final reader-facing report that integrates those publication-grade results
  into a committee-submission narrative.

## Current PDF

- PDF: `bgs_final_human_derivation_monograph_d142.pdf`
- TeX: `bgs_final_human_derivation_monograph_d142.tex`
- Current length: 182 pages
- Build command: `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_final_human_derivation_monograph_d142.tex`
- Text extraction command: `pdftotext bgs_final_human_derivation_monograph_d142.pdf pdf_text_extract.txt`

## Body Changes In This Continuation

- Repaired the wide SW coefficient diagnostic display that previously caused an overfull hbox.
- Added a BGS lower-bound spell-validation section that ties C.80 to the notional rule, actual constrained rate, OccBin/Boehl spell inequalities, FFR measurement, and endogenous QE response rules.
- Added a worked binding-period transmission accounting section following the shadow-rate shortfall through deposit returns, spreads, QE purchase impulses, GDP-scaled purchase residuals, asset clearing, and the bank leverage surface.
- Added three local lower-bound candidate diagnostics for shadow-rate private pricing, observed-shadow-rate measurement, and QE-scaling feedback errors.
- Added a coupled C.75/C.77 perturbation test showing how SDF branch choices and entrant asset-base branch choices propagate to shadow values, entrant net worth, aggregate net worth, asset clearing, and the leverage surface.
- Added C.79/liquidity propagation diagnostics showing how long-bond return conventions move the bond shadow value, GZ-style spread, and fiscal row, and how liquidity unit conventions move the incentive constraint, retained earnings, and liquidity shadow value.
- Added a human scientific claim-class ladder distinguishing derivation lineage, local pydsge-Dynare computational consistency, author-output reproduction, unresolved liquidity model-design boundaries, and the unmet bar for a published-paper-error accusation.
- Added a front-door DSGE grammar chapter section for a first-year PhD reader: state/control/shock/observable roles, level versus log versus absolute deviations, how to read linearized rows, expectations/timing, and measurement versus structural equations.
- Added roadmap scaffolding for the SW, OccBin, efficient OBC, and applied ZLB chapters so the foundation material reads as one framework rather than disconnected notes.
- Added explicit C.52--C.68 and C.69--C.77 reader maps before the dense BGS ladders, including row families, dependency graphs, scale conventions, and branch discipline.
- Added a plain-language candidate-tree section in Chapter 6 explaining how predecessor spine plus BGS deltas plus branch choices produce a candidate surface.
- Added a Chapter 7 software-comparison primer distinguishing equations, observables, parameter maps, priors, likelihoods, posterior kernels, mode/covariance objects, posterior samples, and counterfactual paths.
- Repaired the C.52--C.68 and C.69--C.77 guide sections to follow an original-paper-first exposition standard: first restate what the BGS paper says, then explain whether it is compressed, ambiguous, or problematic, then point to the derivation and candidate consequence.
- Removed the cryptic "wall of symbols" and label-first language from those guide sections.
- Repaired the Chapter 6 candidate and ambiguity sections after the PI objection that phrases like "C.72, C.73, and the leverage surface move with the C.75 choice" are not human-readable.
- Replaced row-label-first and branch-board-first language with original-paper/economic-object-first prose: bank discount factor, new-bank capitalization, long-bond payoff, liquidity units, capital-return timing, and investment-shock scaling are now named before Appendix C row addresses.
- Rewrote the candidate-family explanation so the rendered PDF describes the eight candidate combinations as economic readings rather than visible `L64/L68/EQ8` shorthand.
- Rewrote the final ambiguity table so the "why it matters" column explains economic consequences first: productive capital, capital-claim payoff, bank valuation of future net worth, entrant net worth, government-bond payoff, and liquidity domain.
- Replaced visible `line-64`, `line-68`, and `EQ8` shorthand in the rendered prose with reader-facing descriptions.
- Split the long bank-discount-factor display to remove the large overfull equation warning.

## Checks

- `latexmk` succeeded.
- `pdfinfo` reports 182 pages.
- Log scan for `Overfull|Underfull|undefined|Warning|Fatal|Error` found one minor overfull hbox warning around the bold paragraph heading "The bank's discount factor and the deposit-return term"; the prior large overfull equation warning is gone.
- Rendered-text leakage scan for governance/artifact/process terms returned no hits.
- Rendered text spot-check confirmed the new DSGE grammar, original-paper-first C.52--C.68 map, original-paper-first C.69--C.77 map, candidate-tree section, and software-comparison primer appear in the PDF.
- Rendered text scan confirmed the old cryptic phrases `wall of symbols`, `C.52--C.68 block is where`, and `financial block is the most forensic` no longer appear.
- Rendered text scan for `C.72, C.73`, `leverage surface move`, `Branch question`, `Main downstream consequence`, `Line 64`, `Line 68`, `line-64`, `line-68`, `L64`, `L68`, `EQ8`, `branch board`, `Codex`, `debugger`, `downstream rows`, `C.62 feeds`, `C.79 feeds`, and `C.75 feeds` returned no hits.

## Remaining Reader-Facing Gaps

- The monograph is materially more teachable but still below the roughly 200-page mature target.
- The original-paper-first standard has been propagated through the most visible Chapter 6 candidate and issue sections, but the full mature draft should still apply the same standard line-by-line to every remaining BGS issue paragraph.
- The next high-payoff expansion is deeper local algebra inside the BGS ladders rather than more global roadmaps: C.52 habit/Euler decomposition, C.58--C.62 investment-to-capital-return mechanics, C.71 liquidity/balance-sheet scale accounting, and C.75--C.77 net-worth propagation.
- The active liquidity and `lamb_cbl` design boundary still needs a fuller reader-facing section that separates mathematical domain issues, numerical covariance problems, and defensible model-design alternatives.
- The final scientific verdict chapter should eventually be rewritten as a complete human-readable argument with a compact verdict table, after the remaining BGS algebra expansion.
- A fresh first-year PhD common-sense read should still ask whether any page requires opening BGS, GK, SW, OccBin, Boehl, or the code to understand the claim being made.
- The remaining small overfull heading/prose warning should be cleaned in a later typesetting pass, though it is not the substantive human-readability failure addressed here.

## Nonclaim

This checkpoint shows a cleaner and larger human-readable derivation draft. It
does not claim a final BGS truth, final code/report completion, or that the
published paper is wrong.
