# BGS Committee-Report Package Completion Audit

Date: 2026-07-01

Addendum date: 2026-07-02

Addendum status: refreshed after D352--D357 Appendix I/K source-anchor and
source-guarded continuation evidence. The July 1 audit remains a valid audit of
the package as it existed then, but it is not by itself the live completion
verdict after the later Appendix I/K debugging phases.

Second addendum date: 2026-07-03

Second addendum status: refreshed after D377 Appendix K blocker integration and
D378 five-gap submission closure. The live package is a restricted
active-lambda forensic submission package with exact nonclaims. It is not a
final full-BGS replication package.

Third addendum date: 2026-07-05

Third addendum status: D427 corrected the OBC/effect-size language. The OBC
lane is no longer listed as an ordinary open debugging gap for the restricted
committee report. It is a documented accepted-method approximation boundary:
the public author-output path and OccBin-family comparison are usable as
approximation evidence, while exact structural OBC validation and independently
regenerated exact QE/CBL effect sizes remain explicit nonclaims.

## Scope

This audit checks the active goal:

> Produce a defensible BGS committee-report package that includes embedded
> main-paper replication figures, main table comparison or no-sampler
> certificate, Figures 4-5 status, appendix triage, OBC boundary, final
> candidate-surface statement, and a clear final verdict with explicit
> nonclaims, without treating the package as full publication-grade replication
> unless the remaining gates pass.

The audit does not certify full publication-grade replication. It checks
whether the current committee-report package visibly includes the requested
evidence, status statements, boundaries, and nonclaims.

## Current Report Artifact

- PDF:
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`
- TeX:
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex`
- Text extract:
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176_pdf_text.txt`

Build verification:

- July 1 baseline: `latexmk -pdf -interaction=nonstopmode -halt-on-error
  bgs_human_derivation_monograph_d176.tex` completed successfully.
- July 1 baseline: `pdfinfo` reported 249 pages, created/modified 2026-07-01
  04:07:36 HKT.
- July 1 baseline: `pdftotext -layout` was refreshed after the rebuild.
- July 2 addendum: D358 is responsible for rebuilding the PDF and refreshing
  the text extract after integrating D352--D357.

## Requirement Audit

| requirement | evidence inspected | status |
| --- | --- | --- |
| Embedded main-paper replication figures | LaTeX build log embeds Figure 1 on printed p. 218, Figure 2 on p. 220, Figure 3 on p. 221, Figure 4 on p. 224, and Figure 5 on p. 226. Figure 4 and Figure 5 pages were rendered and visually checked after the final rebuild. | satisfied for embedded author-path/bounded diagnostic artifacts |
| Main table comparison or no-sampler certificate | D266 `generated_tables/table1_table2_stored_draw_comparison.tsv` compares published Tables 1-2 to 2,000 stored parameter draws. D267 `no_sampler_certificate.md` records that `bgs_final0_sampler.h5` is absent and exact author `mcmc_summary()` regeneration is blocked. Chapter 12 states the same boundary. | satisfied |
| Figures 4-5 status | D267 `run/d267_main_paper_figure45_status.tsv` records generated Figure 4 and Figure 5 artifacts, draw counts, inputs, and nonclaims. Chapter 12 section "Figures 4 And 5: Impulse Responses" explains that these are bounded author-path diagnostics, not exact sampler-backed reproduction. | satisfied |
| Appendix triage | Chapter 13 "Paper And Appendix Issues" triages the appendix as compressed rather than self-executing and separately discusses C.52-C.68, C.71, C.75, C.77, C.79, and post-C.96 full-system commitments. D264 official-source audit records the official RES PDF anchors used for this triage. | satisfied |
| OBC boundary | Chapter 11 and Chapter 13 state that official policy masks have not passed exact lower-bound/OBC validation, that finite paths alone are not exact structural validation, and that the report therefore treats the author-output/OccBin-family route as accepted-method approximation evidence with exact structural validation as a nonclaim. The July 2 same-surface path audit is integrated: pydsge and timing-aware Dynare/OccBin align through the last standard non-periodic prefix, period 101, while the standard Dynare path fails at period 102 and the finite 185-period periodic-cycle diagnostic path is not promoted to exact structural validation. Chapter 12 carries the same OBC nonclaim for the counterfactual figures. | satisfied as accepted-approximation boundary |
| Final candidate-surface statement | Chapter 13 states that the live restricted surface-of-record is the active-lambda paper-shadow surface; D246 and limited B16 are predecessor restricted surfaces; no branch is promoted as final full-BGS. | satisfied |
| Clear final verdict with explicit nonclaims | Chapter 13 "Final Committee-Facing Verdict" says the report should not accuse the paper of being wrong and should not claim a final debugged BGS model. It states the supported claim as partial published-object replay plus restricted active-lambda cross-software coherence, with exact structural lower-bound validation an explicit nonclaim rather than an open ordinary debugging gap. | satisfied |
| Do not treat as full publication-grade replication | Chapter 12 and Chapter 13 explicitly say the report has partial published-object replay/comparison, not full paper replication. Remaining live gaps are final full-BGS surface authority, publication-grade posterior evidence, synthetic/recovery limits, appendix I-L same-object routes, and complete published-results dossier strength. The OBC lane is carried as an accepted-method approximation boundary with exact structural validation as a nonclaim. | satisfied |

## July 2 Appendix I/K Addendum

D352--D357 refine, but do not close, the Appendix I/K robustness frontier.

- Appendix I: D352 classifies the broad warm-start roots as far enough from the
  published bond and capital root anchors that further generic continuation is
  not legitimate. D353 projects the Appendix I seed back to published-root
  anchors and finds finite candidates, but the local cloud remains materially
  improvable. The live claim is source-root-projected pre-sampler blocker.
- Appendix K: D353/D354's initial source-anchor failure is superseded by D355,
  which repairs the old root-gap guard default-argument bug. D355 finds finite
  source-root-projected Appendix K candidates. D356--D357 continue them under
  source-root and positivity guards and improve the posterior kernel
  substantially, but the final cloud remains locally improvable, led by
  central-bank-liquidity and persistence directions. The live claim is
  source-root-guarded pre-sampler blocker.
- Nonclaim: none of D352--D357 supplies an Appendix I/K posterior mode,
  Hessian/covariance, sampler, parameter-table route, IRF route, historical
  decomposition, counterfactual figure route, paper-error proof, or final BGS
  replication certificate.

The July 2 TeX report has been patched to carry this addendum in reader-facing
prose, the unsupported-claims section, and the final gate matrix. The live
package-completion verdict is therefore addendum-aware: the committee report is
more precise than the July 1 package, but the Appendix I/K same-object
replication gate remains blocked.

## Evidence Package Pointers

- D264 official PDF source audit:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d264_official_res_pdf_source_integrity_and_runtime_report_patch_2026_06_30/d264_official_source_audit_note.md`
- D266 main-paper Figures 1-3 and Tables 1-2 stored-draw dossier:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/`
- D267 Figures 4-5 and no-sampler certificate package:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d267_main_paper_irf_and_sampler_closure_2026_07_01/`

## July 3 D378 Five-Gap Submission Addendum

D378 closes the current submission setup as a restricted active-lambda package,
not as full-BGS completion.

The D378 gate matrix is:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d378_submission_five_gap_closure_2026_07_03/run/d378_submission_gate_matrix.tsv`

The D378 code package index is:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d378_submission_five_gap_closure_2026_07_03/run/d378_code_package_index.tsv`

D378's five submission rows have the following live status:

1. Scope/surface: restricted closed. The active-lambda paper-shadow surface is
   the current report surface, supported by the D285 four-point pydsge--Dynare
   likelihood bridge. This is not final full-BGS recovery.
2. Code package: restricted closed. Package-local YAML, Dynare `.mod`, data,
   mode point, bridge script, and synthetic-validation script exist with hashes
   and rerun commands. This is not a source-edit or final full-BGS code claim.
3. OBC/effect size: accepted-approximation boundary with nonclaim. D286/D290/D294
   still reject exact structural OBC validation, so the current report cannot
   validate official QE/CBL headline effects as exact structural OBC effects.
   That result is no longer an ordinary open debugging gap for the restricted
   report.
4. Posterior: restricted diagnostic boundary. The captured author sampler
   supports bounded appendix-style diagnostics and table reproduction evidence,
   but publication-grade posterior convergence remains blocked.
5. Synthetic validation: restricted parity/ridge boundary. D296 same-surface
   generated-data likelihood parity passes, but D297--D302 show recovery/ridge
   limits, so clean known-truth recovery remains blocked.

Live D378 verdict:

```text
D378_RESTRICTED_ACTIVE_LAMBDA_PACKAGE_WITH_EXACT_NONCLAIMS
```

## Completion Verdict

The July 1 active goal was satisfied as a defensible committee-report package
with explicit nonclaims for the evidence available at that time. After D352--
D357, the live state is not "fully satisfied and done"; it is "addendum
integrated, with Appendix I/K still source-anchored pre-sampler blocked."

It is not a full publication-grade BGS replication. The package itself says
that the remaining publication-grade gates are still open. The July 2 OBC
update strengthens the boundary: prefix numerical alignment is positive code
evidence, full-path exact structural validation is not claimed, and the
restricted report treats the lane as accepted-method approximation evidence.

After D378 and the D427 correction, the live completion verdict is sharper: the
package can honestly be read as a restricted active-lambda forensic submission
with exact nonclaims. It still must not be described as final full-BGS
completion. Full-BGS replication remains unavailable because of final-surface
authority, publication-grade posterior convergence, clean synthetic known-truth
recovery, and same-object appendix-variant evidence. Exact structural
lower-bound/effect-size validation remains a nonclaim, not an ordinary open
debugging gap for the restricted report.

## July 3 D379-D381 Proper-Submission Hardening Addendum

D379-D381 hardens, but does not expand, the D378 verdict. The target class is
proper restricted submission: a restricted active-lambda forensic
reconstruction that a committee can read without mistaking it for final
full-BGS replication.

The D379-D381 package lives at:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/`

The lane matrix is:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/run/d379_d381_lane_matrix.tsv`

The live hardening result is:

1. OBC/effect size: accepted-approximation boundary with nonclaim. D338 removes
   the old input-object/shock-unit caveat, and D339 accepts limited h101/h102
   evidence, but the h185 full path fails the declared exact-structural upgrade
   gate. The report must not claim exact structural QE/CBL effect-size
   validation.
2. Posterior/synthetic: restricted evidence only. D289 remains diagnostic
   rather than publication-grade posterior convergence. D296 synthetic
   likelihood parity passes with worst residual about `3.83e-11`, but D298-D302
   keep clean known-DGP recovery and actual-data posterior validation blocked.
3. Submission package: hardened with a reading guide, manifest, git-tracking
   review, PDF phrase verification, and no-overclaim audit. The package should
   be submitted only with the restricted active-lambda nonclaim ledger intact.

The report has been patched with a D379-D381 addendum in the final verdict
chapter. The exact final status is determined by the refreshed PDF/text build
and the D381 no-overclaim audit after rebuild.

## July 5 D428 Whole-Master Committee Submission Closure Addendum

D428 resolves the post-D427 control question. The master program should not
stop after a phase-one inventory, but it also should not confuse final
full-BGS replication with restricted committee submission.

The D428 target class is:

```text
restricted active-lambda forensic committee submission
```

Under that target class, the report may be submitted as a careful scientific
reconstruction if it contains the evidence package and exact nonclaims. It must
not be described as final full-BGS replication.

D428 patches the report to rename the old "remaining committee blockers"
framing as final-replication upgrade paths and restricted-report nonclaims.
The key distinction is:

1. Restricted active-lambda surface and package-local pydsge--Dynare bridge:
   closed for the restricted report, not final full-BGS.
2. Posterior evidence: bounded mechanics and ridge/nonidentification
   certificate, not publication-grade convergence.
3. Synthetic evidence: same-surface likelihood parity plus ridge/recovery
   limits, not clean known-DGP recovery.
4. Published results: main-paper and selected appendix objects have
   documented author-path or sampler-backed replay/comparison, but not full
   coordinate/pixel identity or all appendix same-object reproduction.
5. Appendix I--L: route-map and no-overclaim certificates, not same-object
   replication.
6. OBC/effect size: accepted-method approximation boundary with exact
   structural validation as a nonclaim, not an ordinary open debugging gap.

The D428 package passed that closure check on 2026-07-05:

- `latexmk -pdf -interaction=nonstopmode -halt-on-error
  bgs_human_derivation_monograph_d176.tex` completed successfully.
- `pdftotext -layout bgs_human_derivation_monograph_d176.pdf
  bgs_human_derivation_monograph_d176_pdf_text.txt` refreshed the text
  extract.
- `pdfinfo` reports `293` pages, file size `6459955` bytes, and modification
  time `2026-07-05 04:30:41 HKT`.
- The rendered text contains the new section title
  "Final-Replication Upgrade Paths And Restricted-Report Nonclaims".
- The rendered text says the report is "ready for committee review as a
  careful restricted reconstruction".
- The live report, audit, and master program do not contain the old section
  title "The Remaining Committee Blockers" or the stale exact-OBC blocker
  phrases as current-report claims. Historical result notes still contain older
  phrases as preserved evidence and are not the current report surface.

Final D428 audit verdict:

```text
D428_RESTRICTED_COMMITTEE_SUBMISSION_REPORT_PASS_WITH_EXACT_NONCLAIMS
```

This verdict means the restricted committee-submission report is now coherent
as a submission object. It does not mean final full-BGS replication is complete.
