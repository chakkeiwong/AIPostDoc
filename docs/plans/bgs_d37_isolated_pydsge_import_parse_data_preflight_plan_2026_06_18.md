# BGS D37 Isolated pydsge Import/Parse/Data Preflight Plan

Date: 2026-06-18

Master-program row: `0.859DY`

## Objective

Use the isolated `bgs-pydsge-preflight` environment to run the first
endpoint-relevant executable-semantics preflight: package imports, BGS YAML
parse via `DSGE.read`, data loading, observable contract, and lower-bound
handling.

No posterior, MCMC, counterfactual, shock extraction, long estimation, or
candidate pruning is allowed.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the local BGS YAML and data be loaded under pydsge semantics in an isolated environment? |
| exact baseline/comparator | BGS replication YAML and data from the durable corpus; D36 executable surface inventory. |
| primary criterion | imports succeed, pydsge version/path recorded, `DSGE.read(local_yaml)` succeeds or fails with actionable error, local data loads with observables and FFR lower-bound handling inspected. |
| veto diagnostics | installing into `tfgpu`; running MCMC/posterior/counterfactual; editing source YAML/data; claiming pydsge validation from parse/load; ignoring parse errors. |
| explanatory diagnostics | package versions, parse traceback, model observables, model parameters if accessible, data shape/date range/missingness, adjusted FFR min/max. |
| not concluded | no final BGS model, no branch truth, no pydsge validation beyond preflight, no posterior/counterfactual replication, no headline QE claim. |
| preserving artifact | D37 package files and master-program row update. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | Controlled: uses original local BGS replication YAML/data, not Dynare-translated candidates. |
| proxy metric risk | Controlled: parse/load success is preflight only. |
| missing stop condition | Controlled: stop before long runs and record parse/import/data blocker. |
| unfair comparison risk | Controlled: no candidate-family comparison or pruning. |
| hidden assumption risk | Controlled: isolated env and package versions are recorded. |
| artifact-answer mismatch | PASS: artifacts answer executable preflight, not final BGS replication. |

Execution may proceed after this audit.

## Continuation Patch: Historical Compatibility Comparator

Date: 2026-06-18

Initial D37 execution in `bgs-pydsge-preflight` reached the endpoint-relevant
parser with in-process compatibility shims, loaded the local data, and then
failed at `DSGE.read(local_bgs_yaml)` with:

```text
ValueError: e_p(True) is not in list
```

This is not yet a BGS model verdict. The failure may be caused by modern
Python/SymPy/package API drift, because the BGS-tagged pydsge stack already
required compatibility shims for `grgrlib.core`, `grgrlib.njitted.mvn_logpdf`,
and `pydsge.symbols.TSymbol.date`.

### Added Objective

Run the same D37 preflight under a historically closer isolated environment
`bgs-pydsge-py38` with Python 3.8 and older NumPy/SciPy/Pandas/SymPy pins.

### Added Evidence Contract

| field | contract |
| --- | --- |
| question | Does the local BGS YAML parse under a historically closer pydsge environment, or does the same `e_p(True)` failure persist? |
| exact baseline/comparator | Existing D37 Python 3.10 preflight result in `bgs-pydsge-preflight`. |
| primary criterion | BGS-tagged packages install/import in `bgs-pydsge-py38`; the tagged D37 script preserves version, shim, parse, data, and observable artifacts; compare parse outcome to Python 3.10. |
| veto diagnostics | installing into `tfgpu`; editing source YAML/data; running posterior/MCMC/counterfactual; treating parser success as scientific validation; treating parser failure as model falsification without compatibility triage. |
| explanatory diagnostics | Python/package versions, shim differences, parse traceback, data contract, observable contract if parse succeeds. |
| not concluded | no final BGS model, no branch truth, no pydsge validation beyond import/parse/data preflight, no posterior or headline QE claim. |
| preserving artifact | Tagged D37 run outputs plus D37 result/close records. |

### Added Skeptical Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | Controlled: comparator is the original local BGS YAML/data and the already-recorded D37 Python 3.10 run. |
| proxy metric risk | Controlled: parse/load remains a preflight only. |
| hidden assumption risk | Controlled: package versions, shims, and env names are recorded. |
| environment mismatch risk | Reduced: historical Python 3.8 comparator directly tests whether the current failure is modern-stack drift. |
| artifact-answer mismatch | PASS: artifacts answer compatibility-vs-parser-blocker, not BGS correctness. |

Execution may continue with package installation in `bgs-pydsge-py38`, tagged
preflight reruns, result synthesis, and master-program status update.
