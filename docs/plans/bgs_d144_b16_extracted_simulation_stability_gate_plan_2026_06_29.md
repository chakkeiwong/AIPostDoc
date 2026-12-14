# BGS D144 B16 Extracted-Simulation Stability Gate Plan

Date: 2026-06-29

## Objective

Repair or precisely localize the D143 independent-counterfactual blocker:
B16-local extraction succeeds for one posterior draw, but baseline simulation
from the extracted `pars/init/resid` dictionary is nonfinite.

D144 asks the smallest necessary question before any counterfactual mask run:
where does the extracted baseline simulation first become nonfinite, and is the
failure due to the selected posterior draw, extracted initial state, extracted
shock path, variable/state ordering, or B16 transition/OBC flag behavior?

## Evidence Contract

Question: Can a package-local B16 extracted result dictionary produce a finite
baseline simulation for at least one selected posterior draw?

Baseline:

- D143 one-draw extracted preflight;
- D136 B16 posterior chains;
- public author counterfactual path from D140 as method witness only.

Promotion criterion:

- one selected B16 posterior draw extracts `pars/init/resid` with zero
  extraction flags and simulates a finite baseline state path with zero
  simulation flags.

Veto diagnostics:

- extraction fails;
- simulated state path contains nonfinite values;
- OBC flag is nonzero;
- variable/state order cannot be mapped;
- selected draw violates a known support/transition condition.

Explanatory diagnostics:

- first nonfinite sample/time/state index;
- state name when available;
- selected raw parameter vector;
- extracted initial-state finite summary;
- extracted residual finite summary;
- local shock row around failure;
- simulation flag value.

Nonclaims:

- no counterfactual replication;
- no active `lamb_cbl` repair;
- no full BGS truth;
- no synthetic correctness;
- no committee readiness.

## Skeptical Plan Audit

Wrong-baseline risk: It would be wrong to run author counterfactual masks before
finite baseline simulation. D144 forbids mask runs until the baseline passes.

Proxy-metric risk: Successful extraction alone is not enough; D143 already
showed extraction can pass while simulation is nonfinite.

Hidden-assumption risk: The selected posterior draw is a top-log-prob draw; it
may be dynamically fragile. D144 should record the draw and, if needed, test a
small ladder of selected draws rather than concluding all B16 draws fail from
one draw.

Environment risk: pydsge extraction can segfault when run through the default
pool path. D144 uses serial/debug mode and writes attempt manifests before
fragile calls.

Audit verdict:

```text
D144_PLAN_AUDIT_PASS_FOR_BOUNDED_SIMULATION_LOCALIZATION
```

## Work Order

1. Copy or extend the D143 extraction preflight into D144.
2. Save the selected raw parameter vector, extracted initial state, extracted
   residual path, simulation array, OBC flags, and first nonfinite location.
3. Run one-draw serial/debug baseline simulation.
4. If it fails, inspect the first nonfinite location and classify the blocker.
5. If it passes, scale only to a tiny finite ladder, then decide whether a
   bounded author-mask counterfactual preflight is justified.

## Allowed

- package-local scripts and outputs;
- bounded pydsge extraction/simulation diagnostics;
- small selected-draw ladder if the first draw fails;
- source/code inspection.

## Forbidden

- source YAML/data/model edits;
- unbounded posterior/MCMC;
- counterfactual headline claims;
- active-CBL or published-paper-error claims;
- author-mask runs before finite baseline simulation.

## Close Criteria

Pass:

```text
D144_B16_EXTRACTED_BASELINE_SIMULATION_FINITE_PREFLIGHT_PASS_WITH_LIMITS
```

Blocked:

```text
D144_B16_EXTRACTED_BASELINE_SIMULATION_BLOCKED_WITH_FIRST_NONFINITE_LOCATION
```

Either close must update the D143/D144 gap ledger.
