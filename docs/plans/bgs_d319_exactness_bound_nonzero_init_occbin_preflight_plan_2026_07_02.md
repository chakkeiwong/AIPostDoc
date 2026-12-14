# BGS D319 Exactness-Bound Nonzero-Init OccBin Preflight Plan

Date: 2026-07-02

## Phase Objective

Determine whether the D286 pydsge OBC extraction can be compared to the D318
Dynare/OccBin official-mask object after injecting the D286 nonzero pydsge
initial state into Dynare's `options_.occbin.simul.endo_init`.

This phase is an exactness-bound preflight. It may reopen a same-object
comparator path. It cannot by itself certify final BGS truth, paper-error
claims, structural QE/CBL effect sizes, or publication-grade posterior results.

## Entry Conditions

- D293 final committee gate matrix remains blocked.
- D318 established that the selected active-lambda Dynare surface can construct
  baseline and official-mask OccBin runs using D286 residual paths.
- D318 did not prove that pydsge residual shocks and Dynare surprise shocks are
  identical objects, and it used a zero/steady initial state.
- Dynare internals expose `options_.occbin.simul.endo_init` in declaration
  order through `+occbin/solve_one_constraint.m`.

## Evidence Contract

Question: Can the D286 nonzero pydsge initial state be mapped into the D318
Dynare endogenous declaration order and used in a bounded Dynare/OccBin run on
the same active-lambda surface?

Baseline/comparator: D318 baseline official-mask Dynare/OccBin preflight with
zero/steady initial state.

Primary pass criterion:

- pydsge state names and Dynare endogenous names are both exported;
- every D286 pydsge initial-state entry is either mapped to exactly one Dynare
  endogenous variable, mapped through a declared lag/auxiliary hypothesis, or
  recorded as an explicit unmapped state with reason;
- the mapped initial-state vector is injected before `occbin.solver`;
- bounded Dynare/OccBin run returns finite piecewise and linear paths;
- a zero-init vs nonzero-init delta table is written;
- shock names and residual matrix order match the declared Dynare shock order.

Veto diagnostics:

- pydsge cannot be inspected in the historical environment;
- pydsge and Dynare shock orders differ;
- mapped initial-state coverage is too thin to justify a same-object
  comparator;
- injected Dynare run fails or returns nonfinite paths;
- the driver patch does not demonstrably set `options_.occbin.simul.endo_init`
  before `occbin.solver`.

Explanatory diagnostics:

- number and names of pydsge states missing in Dynare;
- number and names of Dynare endogenous variables missing in pydsge;
- exact-name mapping versus lag-aware mapping coverage;
- norm and max-absolute value of zero-init vs nonzero-init Dynare paths;
- binding-count and clamp sanity for nonzero-init run;
- first ten largest mapped initial-state entries.

Nonclaims even if this passes:

- no final BGS replication;
- no published-paper error accusation;
- no structural QE/CBL effect-size validation;
- no proof that pydsge and Dynare implement identical OBC algorithms;
- no publication-grade posterior/convergence claim.

Preserved artifacts:

- plan file;
- runner script;
- pydsge/Dynare name export tables;
- initial-state mapping table;
- zero-init and nonzero-init run summaries;
- headline delta table;
- result JSON;
- phase result and senior-PI readout.

## Skeptical Plan Audit

Wrong-baseline risk: using D318's zero-init OccBin output as a scientific
baseline could overclaim exactness. Repair: D319 treats D318 as constructibility
only and tests the precise D286 nonzero-init gap.

Proxy-metric risk: finite Dynare/OccBin paths do not establish exact pydsge
equivalence. Repair: finite runtime is a preflight pass only; exactness still
requires mapping coverage, shock-order agreement, and later same-object error
bound.

Hidden assumption: pydsge `mod.vv` and Dynare `M_.endo_names` may share labels
but not necessarily the same scaling or state/control semantics. Repair: record
coverage and unmapped names; do not promote to exactness if coverage is thin.

Environment mismatch: current default Python lacks `pydsge`; historical
manifests show `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python`.
Repair: run pydsge inspection under that interpreter and record it.

Command artifact risk: a high-level Dynare `.mod` run cannot set nonzero init
unless the generated driver is patched before `occbin.solver`. Repair: create a
package-local generated driver patch and save the patched driver.

Audit verdict: passed after revisions. The plan now tests the exact remaining
D318 gap and has explicit nonclaim boundaries.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| active-lambda surface | D285/D286/D318 | current selected restricted surface | not full BGS | retain final-surface blocker | restricted baseline |
| D286 residual path | D286 fresh extraction | exact object needing comparator | residual units may differ | shock-order and sigma/unit inventory | hypothesis |
| pydsge state names from `mod.vv` | prior D150/D286 scripts | only available pydsge state naming witness | names may be state-vector rather than Dynare declaration semantics | mapping table and unmapped ledger | hypothesis |
| Dynare declaration order from `M_.endo_names` | generated D318 driver | required order for `endo_init` | declaration order may include observables/controls not in pydsge state vector | coverage table | reviewed default |
| nonzero-init injection in generated driver | Dynare `+occbin/solve_one_constraint.m` | documented hook for initial condition in declaration order | insertion after solver would be ineffective | patched-driver grep and run summary | reviewed default |
| bounded horizon 185/64 | D318 | matches D286 residual path and D318 constructibility | may not be enough for exactness | preserve as preflight only | baseline |
| lag-aware mapping | pydsge states such as `i_lag`; Dynare auxiliary metadata such as `AUX_ENDO_LAG_52_1` | pydsge carries explicit lag states that may correspond to Dynare initial conditions or generated auxiliaries | could conflate lagged economic state with current deviation if timing differs | run exact-name and lag-aware branches separately and keep nonclaims | hypothesis |

## Commands

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02/run/d319_exactness_bound_nonzero_init_occbin_preflight.py
```

The script may call bounded `dynare-preprocessor` and bounded `octave` commands
inside package-local generated directories.

## Stop Conditions

- Stop and write a blocker if pydsge inspection fails in the historical
  environment.
- Stop and write a blocker if shock order differs.
- Stop and write a blocker if driver patch/injection cannot be proved.
- Stop and write a blocker if the injected Dynare/OccBin run fails or is
  nonfinite.
- Continue to D293/report updates only if D319 materially changes the exact-OBC
  gate status or sharpens the named blocker.
