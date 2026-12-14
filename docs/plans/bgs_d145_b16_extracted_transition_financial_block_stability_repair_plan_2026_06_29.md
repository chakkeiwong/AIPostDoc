# BGS D145 B16 Extracted Transition Financial-Block Stability Repair Plan

Date: 2026-06-29

## Objective

Continue from D144 by localizing the first nonfinite B16 extracted-baseline
simulation transition. D144 proved that the extracted `pars/init/resid`
dictionary is finite for the rank-0 B16 draw, while the simulated baseline path
first becomes nonfinite at time index `141` in `excess_return_b`. D145 asks
which one-step inputs, source equations, and pydsge transition behavior explain
the failure.

This is a counterfactual-readiness repair gate, not a counterfactual run.

## Evidence Contract

Question: Is the D144 baseline simulation failure caused by a localized shock
episode, an already-explosive state at time `140`, a variable/state-ordering
problem, or an OBC/transition failure in the financial block?

Baseline:

- D144 rank-0 saved arrays:
  `run/output/d144_b16_one_draw_extract_simulate_arrays.npz`;
- D144 first nonfinite state: `excess_return_b` at simulated time `141`;
- D144 finite residual shock row at shock time `140`;
- B16 package-local pydsge setup inherited through the D132/D91 compatibility
  shim path.

Primary pass/fail criterion:

- D145 passes only if it identifies a finite one-step repair or a precise,
  source-backed blocker that explains the `140 -> 141` failure well enough to
  choose the next legitimate node.

Veto diagnostics:

- saved D144 arrays missing or inconsistent with D144 result;
- state-name or shock-name mapping mismatch;
- one-step replay cannot reproduce the D144 first nonfinite failure;
- proposed repair would require source YAML/data/model edits or blind
  counterfactual masking before finite baseline simulation.

Explanatory diagnostics:

- watched state values at times `136` through `141`;
- largest finite state magnitudes immediately before failure;
- shock values at time `140`;
- one-step ablations for all shocks, `e_u`, `e_lk`, `e_cbl`, and their joint
  episode;
- linear versus nonlinear/OBC transition comparison;
- source-equation witnesses for financial return, leverage, flexible-price
  return, and the large shock processes.

Nonclaims:

- no independent counterfactual replication;
- no counterfactual mask readiness;
- no active `lamb_cbl` repair;
- no full BGS truth claim;
- no synthetic correctness;
- no source YAML/data/model edit;
- no claim that the published BGS result is wrong.

Artifact preserving result:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d145_b16_extracted_transition_financial_block_stability_repair_2026_06_29/
```

## Skeptical Plan Audit

Wrong-baseline risk: The failure must be explained from D144's exact saved
rank-0 arrays, not from a newly selected draw. D145 therefore starts from the
saved `.npz` file and treats any new pydsge setup only as a mapping/replay
tool.

Proxy-metric risk: A finite one-step ablation is not a counterfactual result.
It can nominate a repair node only after source equations and nonclaims are
recorded.

Missing-stop-condition risk: Stop before mask runs. Stop before posterior or
MCMC. Stop if the first failing one-step replay cannot be reproduced.

Unfair-comparison risk: Linear transition checks are explanatory only; they do
not replace the nonlinear/OBC simulation gate.

Hidden-assumption risk: pydsge imports require the existing compatibility
shims. A naked `pydsge` import hit the known numba-cache failure, so D145 must
reuse the D132/D91 shim route.

Stale-context risk: D145 inherits D144's exact first nonfinite location and
updates the D143/D144 gap ledger rather than claiming broader readiness.

Audit verdict:

```text
D145_PLAN_AUDIT_PASS_FOR_OFFLINE_ONE_STEP_LOCALIZATION
```

## Work Order

1. Load D144 saved arrays and verify the first nonfinite location.
2. Load the B16 pydsge model through the D132/D91 shim path to recover state
   names, shock names, and the transition function.
3. Write source-equation witnesses for the financial block and large shock
   episode.
4. Replay the exact one-step transition from simulated state `140` and residual
   shock row `140`.
5. Run bounded one-step ablations and linear comparison.
6. Write a D145 phase result, gap-ledger update, and node card identifying the
   next legitimate repair.

## Allowed

- package-local scripts and outputs;
- reading saved D144 arrays;
- one-step pydsge transition calls through the existing compatibility shims;
- source/code inspection;
- node cards and ledger updates.

## Forbidden

- source YAML/data/model edits;
- unbounded posterior/MCMC;
- counterfactual mask runs before finite baseline simulation;
- active-CBL or published-paper-error claims;
- broad branch creation without a source/code repair rationale.

## Close Criteria

Pass with repair node:

```text
D145_B16_EXTRACTED_TRANSITION_FAILURE_LOCALIZED_WITH_NEXT_REPAIR_NODE
```

Blocked:

```text
D145_B16_EXTRACTED_TRANSITION_STABILITY_BLOCKED_WITH_EXACT_REASON
```

Either close must update the D143/D144 gap ledger and preserve the committee
nonclaims.
