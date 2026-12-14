# BGS D149 B16 Extraction Reproducibility And Source-Faithful Preflight Plan

Date: 2026-06-29

## Objective

Continue from D148 by resolving the next concrete blocker before any
counterfactual claim: extraction reproducibility and extraction-branch
legitimacy. D148 proved that the D144 live path is Kalman linear inversion and
that the saved rank-0 Kalman residuals are not nonlinear/OBC-admissible without
diagnostic shock-domain repair. It also exposed a possible reproducibility
surface: fresh ranked-draw extractions under new seeds did not exactly match the
saved D144 rank-0 nonlinear failure profile.

D149 asks three questions:

1. Are D144 saved rank-0 arrays reproducible from the same raw draw under
   controlled Kalman extraction seeds?
2. Did D145-D148 manual `t_func` diagnostics evaluate the residual path under
   the same parameter vector that generated the extracted shocks?
3. Can an author-default nonlinear/TEnKF extraction preflight run on the same
   B16 draw and produce residuals that survive the nonlinear/OBC manual
   simulation?

## Evidence Contract

Question: Is the B16 shock-extraction/counterfactual blocker a reproducibility
problem, a Kalman-versus-nonlinear extraction branch problem, or a deeper model
simulation/domain problem?

Baseline and comparators:

- D144 saved rank-0 arrays and simulation result;
- D148 Kalman branch audit;
- legacy D145-D148 manual-loop behavior before any explicit `set_par`;
- corrected manual-loop behavior after explicit `set_par` to the D144 saved
  parameter vector;
- fresh Kalman extractions for the same raw rank-0 draw under controlled seeds;
- source-faithful default `prep_estim(N=350, seed=0, verbose=False)` using
  TEnKF/non-reduced extraction when possible;
- author scripts that use default `prep_estim(...)` and `mod.extract(...,
  bound_sigma=6)`.

Primary criteria:

- Reproducibility criterion: same setup and seed should reproduce D144 arrays or
  the discrepancy must be explained and recorded as an extraction-contract
  blocker.
- Parameter-state criterion: any manual transition diagnostic is authoritative
  only if it sets the model parameters to the same vector stored in the
  extraction dictionary before calling `t_func`, or if it exactly reproduces the
  pydsge high-level `simulate` semantics.
- Source-faithful preflight criterion: default/TEnKF extraction must complete
  with finite residuals and zero extraction flags, then the manual nonlinear
  simulation must be finite with zero flags before it can nominate a nonfinal
  counterfactual preflight lane.

Veto diagnostics:

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- treating fresh TEnKF extraction as final author replication when it uses the
  local B16 repaired parameter surface and local data window;
- treating diagnostic clipping as source-faithful extraction;
- ignoring a reproducibility mismatch between D144 arrays and fresh extraction.
- treating D146-D148 finite clipped paths as evidence if they were computed
  under the wrong model parameter state.

Explanatory diagnostics:

- exact raw parameter equality check for D144 rank-0;
- max absolute difference between saved and fresh `pars`, `init`, and `resid`;
- corrected versus legacy manual-loop comparison for original and D148 finite
  candidates;
- Kalman fresh-extraction finite/nonfinite simulation summary across seeds;
- TEnKF setup/filter metadata, extraction flags, wall time, shock-domain
  exceedances, and manual simulation result;
- bounded fallback settings if TEnKF extraction is slow or fails.

Nonclaims:

- no final shock-extraction policy;
- no independent counterfactual replication;
- no posterior validity claim;
- no committee readiness;
- no paper-error claim.

## Skeptical Plan Audit

Wrong-baseline risk: D149 uses the exact D144 rank-0 raw draw and D132/D91 B16
surface. It does not silently switch to another candidate.

Proxy-metric risk: Finite simulation remains a preflight diagnostic only. It
does not certify counterfactual replication or economic correctness.

Parameter-state risk: D146-D148 manual loops may have reused the model object
without resetting it to the D144 selected parameter vector. D149 fails any
downstream clipped-path claim that does not survive the corrected parameter
state.

Missing-stop-condition risk: Stop after reproducibility table, source-faithful
TEnKF preflight result, phase result, gap ledger, and senior-PI readout.

Unfair-comparison risk: Kalman and TEnKF extractions are different contracts.
D149 must not declare one "correct" solely by finite simulation.

Hidden-assumption risk: Author code uses `start='1998Q1'` in the current QE BGS
script while the local parity branch has used the 1973-2019 window. D149 must
record the window/filter difference and treat it as a possible source-faithful
fork, not silently merge them.

Environment mismatch risk: The installed BGS py38 package is not guaranteed to
be the author's exact environment. Any successful local TEnKF path is a
candidate lane only.

Artifact-answer mismatch risk: A source-faithful extraction preflight must
actually run the default nonlinear extraction branch or explicitly fail with an
exact blocker. More clipping of Kalman residuals would not answer D149.

Audit verdict:

```text
D149_PLAN_AUDIT_PASS_FOR_REPRODUCIBILITY_AND_SOURCE_FAITHFUL_EXTRACTION_PREFLIGHT
```

## Work Order

1. Load D144 saved arrays and selected raw rank-0 draw.
2. Reconstruct the current B16 wrapper and run fresh Kalman extraction under
   seed 144 and a small seed set; compare arrays and manual nonlinear
   simulation results.
3. Re-run original and D148 candidate manual simulations under both legacy
   no-explicit-set-par and corrected explicit-set-par contracts; demote any
   prior finite claim that fails corrected simulation.
4. Build a package-local source-faithful setup lane with default
   `prep_estim(..., linear=False)` on the B16 local YAML/data surface.
5. Attempt bounded TEnKF/NPAS extraction for the rank-0 draw with
   `bound_sigma=6`, reduced attempts, and explicit timeout guards when possible.
6. If TEnKF extraction completes, run the same manual nonlinear simulation and
   shock-domain audit.
7. Write D149 result, node card, gap ledger update, and senior-PI readout.

## Allowed

- package-local scripts and outputs;
- bounded pydsge extraction diagnostics;
- source/code inspection;
- manual nonlinear simulation checks;
- exact blocker records.

## Forbidden

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- branch deletion;
- final BGS truth, paper-error, or committee-readiness claims;
- publication-grade counterfactual claims from D149 alone.

## Close Criteria

Pass with source-faithful preflight lane:

```text
D149_SOURCE_FAITHFUL_EXTRACTION_PREFLIGHT_NOMINATED_WITH_NONCLAIMS
```

Blocked with exact reason:

```text
D149_EXTRACTION_REPRODUCIBILITY_OR_SOURCE_FAITHFUL_PREFLIGHT_BLOCKED_WITH_EXACT_NEXT_NODES
```
