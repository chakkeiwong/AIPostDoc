# BGS D151 B16 Ranked Source-Faithful Extraction And Mask Preflight Plan

Date: 2026-06-29

## Objective

Continue from D150 by testing whether the source-faithful nonlinear
TEnKF/NPAS extraction lane is stable beyond one selected draw. D150 repaired the
D149 bad-optimizer-keyword blocker and showed that the default nonlinear
TEnKF/NPAS lane can extract the D144 rank-0 B16 draw and survive corrected
explicit-parameter nonlinear/OBC simulation.

D151 asks whether that result generalizes over a small bounded set of
posterior-ranked B16 draws, and whether source-style counterfactual mask
preflights are mechanically stable on the accepted extracted shock paths.

## Evidence Contract

Question: Does the default source-faithful TEnKF/NPAS extraction lane produce
finite zero-flag corrected simulations for a bounded ranked-draw sample, and do
the official counterfactual shock masks remain mechanically stable on those
paths?

Baseline and comparators:

- D150 default TEnKF/NPAS rank-0 pass;
- D149 corrected explicit-parameter simulation contract;
- D144 ranked-draw selection from the B16 backend;
- official source-style masks: policy-rate shock from 2007Q4 forward,
  `e_cbl`, `e_qe_b`, and `e_qe_k`.

Primary pass criterion:

- for every requested ranked draw, default TEnKF/NPAS extraction completes with
  finite residuals and zero extraction flags, and corrected explicit-parameter
  manual nonlinear simulation completes finite with zero transition flags.

Secondary mask criterion:

- on accepted extracted paths, source-style masks complete finite with zero
  transition flags under corrected explicit-parameter simulation.

Veto diagnostics:

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- using diagnostic `biject=True` lane as source-faithful default;
- final counterfactual/economic claims from mask stability alone;
- ignoring any draw-level extraction or simulation failure.

Explanatory diagnostics:

- rank, posterior log probability, backend step/walker;
- extraction wall time, extraction flags, residual finite status;
- shock-domain exceedance count/top exceedance;
- corrected baseline simulation status;
- mask simulation status for `e_r`, `e_cbl`, `e_qe_b`, `e_qe_k`, and combined
  QE/CBL mask;
- extracted path artifact paths for accepted draws.

Nonclaims:

- no final shock-extraction policy;
- no independent counterfactual replication;
- no posterior validity claim;
- no committee readiness;
- no paper-error claim;
- no economic effect-size interpretation.

## Skeptical Plan Audit

Wrong-baseline risk: D151 uses the same B16 backend ranked draws and local B16
surface as D144-D150. It does not switch candidate model.

Proxy-metric risk: Mechanical finite mask stability only clears a runtime gate.
It does not prove counterfactual correctness, posterior convergence, or
published-result replication.

Hidden-assumption risk: The sample is small and ranked by local B16 posterior
log probability. Passing D151 nominates a larger extraction/mask run; it does
not certify the full posterior.

Environment mismatch risk: The local py38 package may differ from the author's
environment. D151 validates local package-local feasibility and records this
boundary.

Artifact-answer mismatch risk: D151 must run source-faithful TEnKF/NPAS default
extraction. More Kalman clipping does not answer the question.

Audit verdict:

```text
D151_PLAN_AUDIT_PASS_FOR_RANKED_SOURCE_FAITHFUL_EXTRACTION_AND_MASK_PREFLIGHT
```

## Work Order

1. Reuse D149/D150 helpers and D144 ranked-draw selector.
2. Build one source-faithful nonlinear TEnKF setup and run default NPAS
   extraction for a bounded ranked-draw set.
3. For each draw, simulate baseline residuals with explicit `set_par`.
4. For accepted finite baseline paths, run source-style mask preflights under
   the same corrected parameter contract.
5. Write result JSON, ranked extraction table, mask table, exceedance table,
   node card, gap ledger update, and senior-PI readout.

## Allowed

- package-local scripts and outputs;
- bounded pydsge TEnKF/NPAS extraction diagnostics;
- corrected manual simulation and source-style masks;
- source/code inspection.

## Forbidden

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- final BGS truth, paper-error, or committee-readiness claims;
- publication-grade counterfactual/economic claims from D151 alone.

## Close Criteria

Pass with bounded source-faithful stability:

```text
D151_RANKED_SOURCE_FAITHFUL_EXTRACTION_AND_MASK_PREFLIGHT_PASS_WITH_NONCLAIMS
```

Blocked with exact reason:

```text
D151_RANKED_SOURCE_FAITHFUL_EXTRACTION_OR_MASK_PREFLIGHT_BLOCKED_WITH_EXACT_NEXT_NODES
```
