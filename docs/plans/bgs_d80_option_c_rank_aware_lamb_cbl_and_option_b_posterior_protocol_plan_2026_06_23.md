# BGS D80 Option C Rank-Aware `lamb_cbl` And Option B Posterior Protocol Plan

## Objective

Run a supervised, bounded D80 debugging phase after D78/D79:

1. First pursue Option C: classify whether active `lamb_cbl` is a repairable
   active-estimation problem, a boundary/semidefinite curvature problem, or an
   undefined/nonfinite-surface problem.
2. Then work out Option B from the best surviving candidate: either a repaired
   active-`lamb_cbl` candidate if it passes gates, or the D75-D fixed-low
   `lamb_cbl=0.149` restricted candidate if active `lamb_cbl` remains blocked.
3. Produce a senior-PI-readable D80 report, package-local code artifacts, and a
   precise posterior protocol or blocked report.

This phase must not claim final BGS truth, posterior convergence, shock
counterfactual readiness, or QE/CBL headline replication unless the explicit
gates below pass.

## Entry Conditions

- D78 completed a restricted D75-D decision packet.
- User selected a new path: debug issues from Option C first, then work out
  Option B so the project has reasonable code and documentation.
- D75-D is the current leading restricted candidate:
  active `phi_y`, `LEV`, `pac`, `theta`; fixed `lamb_cbl=0.149`;
  45 estimated dimensions; finite/PD covariance; bounded MH mechanics pass.
- Active `lamb_cbl` has repeatedly failed:
  D75 active retest moved `lamb_cbl` to about `1e-6` and produced a nonfinite
  Hessian row/column localized to `lamb_cbl`.

## Evidence Contract

Question:
: Can active `lamb_cbl` be made scientifically and numerically usable through
  rank-aware covariance diagnostics, source-backed profiling, or a narrow
  parameterization repair; and if not, what posterior protocol is defensible for
  the D75-D restricted candidate?

Baseline/comparators:
: D75-D fixed-low candidate, D75 active-`lamb_cbl` failed retest, D60/D62/D64
  predecessor active-`lamb_cbl` failures, and the BGS source statement that
  `lambda_CBL=0` means liquidity injections have no effect while the paper
  estimate is `0.149`.

Primary pass/fail criteria:
: Option C passes only if an active-`lamb_cbl` package-local candidate has finite
  mode vector and either finite/PD covariance or a rank-aware semidefinite
  covariance certificate with finite matrix entries, clear deficient direction,
  and a justified sampling/reporting treatment. Option B passes only if the
  chosen candidate has runnable package-local code, documented mapping, and a
  posterior protocol with chain budget, diagnostics, seeds, nonclaims, and stop
  rules.

Veto diagnostics:
: Nonfinite Hessian/covariance entries veto SVD-as-solution; SVD may diagnose
  but cannot certify sampling from an undefined matrix. A profile grid that
  shows objective flatness or boundary dominance supports nonidentification but
  does not create an active posterior claim. Any new runtime branch without
  source/code/delta rationale is vetoed as blind optimizer branching.

Explanatory diagnostics:
: Eigen/SVD loadings, leave-one-out submatrices, fixed-`lamb_cbl` profile
  objectives, pydsge/Dynare objective accounting, and bounded MH mechanics.

Nonclaims even if diagnostics pass:
: No unique BGS truth, no fully active 54-row model unless all restored rows pass
  their own gates, no posterior convergence without real chain diagnostics, no
  shock extraction/counterfactuals, and no QE headline replication.

Artifact preserving result:
: Package directory
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d80_option_c_rank_aware_lamb_cbl_and_option_b_posterior_protocol_2026_06_23/`
  with scripts, diagnostic tables, node cards, phase result, senior-PI readout,
  final report, and rendered PDF if possible.

## Skeptical Plan Audit

Wrong-baseline risk:
: Do not compare active `lamb_cbl` against an obsolete D63/D64-only endpoint.
  Use D75-D as the leading restricted baseline and D75 active failure as the
  active-estimation failure baseline.

Proxy-metric risk:
: MH200 finite mechanics, SVD rank, or profile smoothness cannot certify
  posterior validity. They can only nominate a candidate/protocol or diagnose a
  blocker.

Hidden-assumption risk:
: Treat Cholesky failure and nonfinite Hessian failure separately. Cholesky may
  be over-strict for semidefinite curvature; nonfinite rows mean the local
  objective or transformation is undefined and cannot be repaired by SVD alone.

Environment mismatch risk:
: Reuse package-local copies and bounded scripts. Do not edit source YAML, data,
  source `.mod`, or original package artifacts.

Stop-condition risk:
: This phase must not stop after a single table if multiple source-backed nodes
  remain. It stops only with a final D80 report/protocol, a genuine senior-PI
  intervention blocker, or timeout.

Audit verdict:
: PASS to execute bounded package-local diagnostics. The plan directly answers
  the stated endpoint: Option C classification first, then Option B posterior
  protocol from the best surviving candidate.

## Execution Ladder

1. Build a package-local rank-aware Hessian diagnostic script.
2. Apply it to D75 active `lamb_cbl`, D75-D fixed-low, and D60/D62 predecessor
   active/fixed artifacts.
3. Write an Option C node card classifying SVD/Semidefinite vs nonfinite-surface
   status.
4. Build and run a bounded fixed-`lamb_cbl` profile grid around the source
   values `0`, `0.05`, `0.149`, `0.5`, `1`, `2`, and `3`, using the D75-D
   matched code as baseline and no MCMC.
5. If profile or rank diagnostics justify one narrow active repair, run only
   that package-local branch; otherwise stop Option C as source-backed blocked.
6. Work out Option B from the best candidate:
   - if active candidate passes, use it;
   - otherwise use D75-D fixed-low `0.149`.
7. Create posterior protocol artifacts:
   chain budget ladder, seeds, convergence diagnostics, acceptance diagnostics,
   pydsge/Dynare matching scope, nonclaims, and stop rules.
8. Produce D80 senior-PI-readable report and compile a PDF when the toolchain is
   available.

## Allowed

- Package-local copies, variants, and scripts.
- Bounded Dynare/pydsge diagnostics.
- Rank-aware covariance diagnostics and profile likelihood/log posterior
  diagnostics.
- Node cards, progress ledger, close record, senior-PI readout.
- Claude read-only review if needed for a material ambiguity.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth, QE headline, posterior-convergence, or full-54 claims unless
  explicit gates pass.
- Blind optimizer branching without source/code/delta rationale.

## Close Conditions

At phase close, produce one of:

- `D80_ACTIVE_LAMB_CBL_REPAIRED_AND_OPTION_B_PROTOCOL_READY`
- `D80_ACTIVE_LAMB_CBL_RANK_AWARE_BOUNDARY_CLASSIFIED_D75D_OPTION_B_READY`
- `D80_BLOCKED_WITH_EXACT_REMAINING_SOURCE_OR_RUNTIME_BLOCKERS`

The close record must state that a D80 phase close is not overall project
completion unless final code and final document gates pass.
