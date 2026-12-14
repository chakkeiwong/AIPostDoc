# BGS D152 B16 Official Cumulative Mask Simulation Semantics Plan

Date: 2026-06-29

## Objective

Continue from D151 by auditing the exact counterfactual-mask simulation
semantics before treating D151 mask flags as final blockers. D151 showed that
default source-faithful TEnKF/NPAS extraction passed for four ranked B16 draws,
but many mask preflights failed under the strict manual diagnostic that stops at
the first OBC transition flag.

The author counterfactual script uses cumulative masks and package
`mod.simulate`, which continues through the path and returns a flag object. D152
asks whether the official cumulative mask sequence is mechanically runnable
under package semantics, and whether it nevertheless produces OBC flags that
block scientific counterfactual claims.

## Evidence Contract

Question: For the D151 accepted source-faithful extracted shock paths, do the
official cumulative masks run under author-style package `simulate`, and how do
their flags/finite status compare to strict and continue-through manual
simulation?

Baselines and comparators:

- D151 accepted default TEnKF/NPAS extracted paths for ranked B16 draws;
- official cumulative mask sequence from `projectlib_counterfactuals_raw.py`:
  baseline, no `e_r` from `2007Q4` forward, no `e_cbl`, no `e_cbl+e_qe_b`,
  and no `e_cbl+e_qe_b+e_qe_k`;
- strict manual stop-on-first-flag diagnostic;
- manual continue-through diagnostic;
- package `mod.simulate` diagnostic.

Primary runtime criterion:

- package `mod.simulate` returns finite arrays for baseline and official
  cumulative masks for each tested draw, without process crash.

Scientific veto diagnostic:

- any OBC transition flag in package or manual simulation prevents a final
  counterfactual replication/economic claim even if arrays are finite.

Other veto diagnostics:

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- changing mask semantics away from the official cumulative sequence without a
  separate diagnostic label;
- treating finite arrays with flags as publication-grade counterfactuals.

Explanatory diagnostics:

- mask date-index start row for `2007Q4`;
- finite status and flag status under package simulation;
- first flag time under manual continue-through simulation;
- max absolute finite state value;
- whether source variables needed for paper plots can be computed without NaN
  under package semantics.

Nonclaims:

- no final counterfactual replication;
- no economic effect-size interpretation;
- no posterior validity claim;
- no committee readiness;
- no paper-error claim.

## Skeptical Plan Audit

Wrong-baseline risk: D152 uses the D151 extracted paths and current B16 surface.
It does not change candidate model or extraction lane.

Proxy-metric risk: Finite package arrays are runtime evidence only. OBC flags
veto scientific counterfactual claims.

Hidden-assumption risk: The author script does not stop on flags before plotting.
D152 must separate "author-style code can run" from "counterfactual path is a
valid OBC solution".

Environment mismatch risk: The local py38 stack may differ from the author
runtime; results are local package-local feasibility evidence only.

Artifact-answer mismatch risk: D152 must use cumulative masks and package
`simulate` in addition to manual diagnostics. Reusing D151 single-shock masks
alone would not answer the question.

Audit verdict:

```text
D152_PLAN_AUDIT_PASS_FOR_OFFICIAL_CUMULATIVE_MASK_SIMULATION_SEMANTICS
```

## Work Order

1. Load D151 accepted extracted paths and reconstruct source-faithful B16 model.
2. Build official cumulative masks using `mod.mask` and the actual data index.
3. Run package `mod.simulate` for baseline and cumulative masks for each draw.
4. Run manual continue-through and strict-stop diagnostics for the same masks.
5. Record finite status, flags, first flag time, and plot-variable availability.
6. Write result JSON, semantics table, node card, gap ledger update, and
   senior-PI readout.

## Allowed

- package-local scripts and outputs;
- package `mod.simulate` runtime diagnostics;
- corrected manual transition diagnostics;
- source/code inspection.

## Forbidden

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- final BGS truth, paper-error, committee-readiness, or economic effect claims.

## Close Criteria

Runtime pass with scientific flags:

```text
D152_OFFICIAL_MASKS_RUNTIME_PASS_BUT_OBC_FLAGS_BLOCK_FINAL_COUNTERFACTUAL_CLAIMS
```

Runtime pass without flags:

```text
D152_OFFICIAL_MASKS_RUNTIME_AND_OBC_FLAG_PREFLIGHT_PASS_WITH_NONCLAIMS
```

Blocked:

```text
D152_OFFICIAL_MASK_SIMULATION_SEMANTICS_BLOCKED_WITH_EXACT_NEXT_NODES
```
