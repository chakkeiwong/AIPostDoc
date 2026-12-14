# BGS D358 Plan: Integrate D352-D357 Appendix I/K Evidence And Reopen The Next Debug Frontier

Date: 2026-07-02

## Objective

Refresh the committee-facing BGS report so that its Appendix I--L discussion,
final gate matrix, and package-completion audit reflect the latest D352--D357
evidence. Then decide the next source-backed debugging frontier from the updated
blocker state.

This is a report-and-gate phase, not a posterior, covariance, MCMC,
counterfactual, or final-replication phase.

## Starting Evidence

- D352 classifies Appendix I as needing source-anchor projection before more
  runtime and Appendix K as eligible only for tight source-guarded continuation.
- D353 finds finite source-root projected Appendix I variants, but Appendix I
  remains pre-sampler blocked. Its initial Appendix K failure is not final
  evidence because the later D355 audit found a guard-default artifact.
- D355 repairs the Appendix K root-gap default-argument bug and finds finite
  source-root projected Appendix K variants, still locally improvable.
- D356 improves Appendix K substantially under source-root and positivity
  guards, but leaves a source-guarded pre-sampler blocker.
- D357 continues Appendix K under the same guards, improves the kernel again,
  and classifies the remaining blocker as persistent `sig_cbl`/persistence
  slope pressure.

## Evidence Contract

Question: Does the committee report currently state the latest Appendix I/K
evidence correctly, and what debugging frontier remains legitimate afterward?

Baseline/comparator: The current D176 committee report and the July 1 package
completion audit, compared against D352--D357 phase results.

Pass criterion:

- The report names the D352--D357 evidence in reader-facing prose.
- D354's old Appendix K failure is not treated as final evidence after D355.
- Appendix I is stated as source-root-projected but still pre-sampler blocked.
- Appendix K is stated as source-root-guarded and improved but still blocked by
  persistent CBL/persistence slopes.
- The final gate matrix and unsupported-claims section no longer stop at D341
  for Appendix I/K.
- The package-completion audit no longer says the July 1 package is fully
  satisfied without noting the later D352--D357 addendum state.
- The PDF rebuild succeeds and a refreshed text extract exists.

Veto diagnostics:

- Any stale claim that Appendix I/K are sampler-ready modes, covariance-ready,
  posterior-ready, or same-object replicated.
- Any reliance on D354 as final Appendix K evidence after the D355
  default-argument repair.
- Any artifact-count-only progress claim without a reader-facing report delta.
- Any final BGS truth, paper-error, posterior-convergence, or committee
  submission claim beyond the explicitly supported gate state.

Explanatory diagnostics:

- Exact log-posterior gains and cloud-improvement rates from D352--D357.
- Whether remaining top directions are CBL/liquidity, persistence, or ordinary
  interior parameters.

Nonclaims:

- This phase does not prove a posterior mode, covariance, sampler readiness,
  Appendix I/K table or figure replication, final BGS recovery, or paper error.

Preserved artifact:

- Patched TeX report and rebuilt PDF under
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/`.
- D358 phase result under the foundation corpus.

## Skeptical Plan Audit

Wrong-baseline risk: The handoff initially pointed to thesis-snapshot paths for
D352--D357, but the actual evidence lives under the durable foundation corpus.
Mitigation: cite the real paths found by `rg --files`.

Proxy-metric risk: Cloud improvement rates and log-kernel gains are not
promotion criteria for posterior readiness. Mitigation: use them only to
explain the blocker and retain the pre-sampler classification.

Missing-stop-condition risk: This phase could drift into another optimizer run.
Mitigation: stop after report integration, PDF build, text refresh, and D358
result; choose the next frontier separately.

Unfair-comparison risk: Appendix K's D353 no-finite result was partly a guard
artifact. Mitigation: explicitly supersede D354/D353-K failure with D355 where
the default-argument bug is repaired.

Hidden-assumption risk: A finite pydsge seed could be mistaken for a posterior
object. Mitigation: repeat the nonclaim in the report and gate matrix.

Artifact-answer risk: Editing only the audit note would not change what the PI
reads. Mitigation: patch the TeX body and rebuild the PDF.

Audit verdict: pass after the above corrections. Execution is allowed only for
report integration and build verification.

## Planned Steps

1. Patch the Appendix I--L narrative, final blocker table, final verdict, and
   gate matrix in the D176 TeX report.
2. Patch the July 1 package-completion audit into an addendum-aware audit.
3. Rebuild the PDF with `latexmk`.
4. Refresh the text extract with `pdftotext -layout`.
5. Read the changed text windows for human readability and stale claims.
6. Write a D358 phase result with exact remaining blockers and the next
   source-backed debugging action.

## Stop Conditions

- Stop if the PDF cannot compile after focused repair attempts and write a
  compile blocker.
- Stop if the report still contains a stale sampler-ready or final-replication
  claim after focused search/repair.
- Stop after D358 integration closes; do not launch posterior/MCMC/runtime from
  this plan.
