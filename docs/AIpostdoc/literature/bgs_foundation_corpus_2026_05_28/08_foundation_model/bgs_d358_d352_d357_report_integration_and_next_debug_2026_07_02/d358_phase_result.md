# D358 Phase Result: D352-D357 Report Integration And Next Debug Frontier

Date: 2026-07-02 / 2026-07-03 HKT

Verdict: `D358_REPORT_ADDENDUM_INTEGRATED_APPENDIX_IK_STILL_BLOCKED`

D358 integrated the D352--D357 Appendix I/K source-anchor evidence into the
committee-facing BGS report. This phase did not run posterior sampling,
covariance construction, MCMC, counterfactuals, or new optimizer work.

## What Changed In The Report

- The Appendix I/K narrative now states that Appendix I remains finite after
  projection to the published root anchors, but still fails the pre-sampler
  local-cloud gate.
- The Appendix K narrative now states that the initial source-anchor failure was
  partly a root-gap guard-default artifact, superseded by D355.
- Appendix K is now described as finite and substantially improved under
  repaired source-root guards, but still locally improvable with
  central-bank-liquidity and persistence slopes active.
- The unsupported-claims section now explicitly says Appendix I/K do not have
  certified posterior modes, covariance evidence, samplers, table routes, IRF
  routes, or counterfactual figure routes.
- The final gate matrix was converted into enumerated paragraphs to avoid the
  dense-table readability failure and to make the committee verdict easier to
  read.
- The July 1 package-completion audit now has a July 2 addendum stating that
  the earlier completion verdict was time-bound and that the live state is
  addendum-aware, not "fully satisfied and done."

## Build Evidence

- Rebuilt PDF:
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`
- Refreshed text extract:
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176_pdf_text.txt`
- `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex`
  completed successfully.
- `pdfinfo` reports 282 pages, created/modified 2026-07-03 00:01:38 HKT.
- `pdftotext -layout` was refreshed after the final rebuild.

## Common-Sense Read

The changed PDF text is readable enough for the immediate addendum. It now says
in ordinary prose that Appendix I is a source-root-projected pre-sampler
blocker and Appendix K is a source-root-guarded pre-sampler blocker. The final
gates are now enumerated paragraphs rather than a crowded long-cell table.

Known formatting limits remain in the legacy report: `pdftotext` shows ligature
and dash encoding artifacts, and the LaTeX log still has some older header
overfull warnings. D358 removed the newly introduced dense-table overflow but
did not attempt a whole-report typography cleanup.

## Remaining Blockers

1. Final full-BGS surface authority remains blocked.
2. Exact OBC or accepted approximation for official masks remains blocked.
3. Structural QE/CBL effect-size validation remains blocked by the OBC gate.
4. Publication-grade posterior convergence remains blocked.
5. Selected active-lambda surface validation remains partial and restricted.
6. Appendix I remains source-root-projected but pre-sampler blocked.
7. Appendix K remains source-root-guarded but pre-sampler blocked, with
   central-bank-liquidity and persistence slopes still active.
8. Appendix L remains a no-run borrowing-household model-build task.

## Next Source-Backed Debug Frontier

The next legitimate debugging phase should not run blind continuation. It
should inspect the Appendix K source/code/YAML treatment of:

- the central-bank-liquidity shock scale and its prior/calibration;
- persistence parameters active in D357, especially `rho_z`, `rho_g`, and any
  source-relevant policy or mean-spread persistence terms;
- the observable/measurement role of central-bank liquidity in the
  extended-sample data window;
- whether the D357 slope pressure reflects a source-coded prior/data mismatch,
  an extended-sample data-window issue, a missing same-object Appendix K
  posterior/output artifact, or only an ordinary pre-mode optimization problem.

Only after this source inspection should a new bounded runtime node be built.

## Nonclaims

D358 does not certify Appendix I/K posterior modes, Hessians/covariances,
sampler readiness, table/figure replication, final BGS recovery, paper error,
or committee-submission completion.
