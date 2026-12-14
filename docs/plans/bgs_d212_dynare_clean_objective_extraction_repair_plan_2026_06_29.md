# BGS D212 Dynare Clean Objective Extraction Repair Plan

## Objective

Repair or classify the D208 Dynare teardown blocker for the selected-point
synthetic replay. D208 showed that the full Dynare `estimation(...)` command
prints the D198 objective `5902.2236` but exits with return code `-11` before a
post-Dynare Octave marker. D212 tests whether the same objective can be
extracted through Dynare's lower-level initialization and likelihood routines
with a clean process exit.

This is a package-local runtime repair only. It must not edit source YAML,
source data, source model files, or Dynare installation files.

## Skeptical Plan Audit

Audit verdict: pass for a bounded repair diagnostic.

Risk checks:

- Wrong baseline: the baseline is the D208/D198 seed `19603`
  scale-consistent truth replay, objective `5902.2236`, not an earlier
  misdeclared synthetic run.
- Proxy metric drift: a clean objective extraction does not prove posterior
  validity, synthetic recovery, final BGS truth, or committee submission
  readiness.
- Hidden assumption: lower-level Dynare calls may omit side effects of
  `dynare_estimation`; D212 must compare the objective to the D208 printed
  objective before treating the route as usable.
- Environment mismatch: use the same package-local `.mod`, CSV, mode file, and
  Dynare/Octave installation as D208.
- Artifact mismatch: preserve the generated initialization script, Octave
  stdout/stderr, objective rows, result JSON, phase result, node card, and
  senior-PI readout.
- Stop condition: stop after the declared lower-level routes and fallback
  full-estimation replay. Do not expand into posterior/MCMC.

## Evidence Contract

Question: Can the selected-point Dynare objective used in the synthetic
validation evidence be extracted through a clean-return package-local Dynare
path?

Baseline: D208 full `estimation(...)` replay for D198 seed `19603`, objective
`5902.2236`, return code `-11`.

Primary promotion criterion:

- D212 may classify the Dynare automation row as repaired for this selected
  objective only if a package-local lower-level route returns code `0` and
  reproduces the baseline objective within `1e-3` log-posterior units.

Veto diagnostics:

- generated initialization script fails before Dynare structures exist;
- direct objective call returns nonfinite values or a positive Dynare `info`
  code;
- direct objective differs from D208 by more than `1e-3`;
- all direct routes fail and only the dirty `estimation(...)` route prints the
  objective.

Explanatory diagnostics:

- direct `dsge_likelihood` objective and prior split;
- public `evaluate_likelihood` / `evaluate_posterior_kernel` cross-check when
  available;
- return code and stdout/stderr fingerprints for each route;
- whether Dynare structures, dataset, mode vector, and bounds were created.

Nonclaims:

- no posterior/MCMC validity;
- no final BGS candidate selection;
- no full independent Dynare replication;
- no publication-grade synthetic recovery;
- no committee-submission readiness.

## Required Artifacts

- `run/d212_dynare_clean_objective_extraction_repair.py`
- `run/d212_dynare_objective_routes.tsv`
- `run/d212_dynare_clean_objective_extraction_repair_result.json`
- `local_inputs/d212_base_copy.mod`
- `local_inputs/d212_init_only.m`
- `run/logs/*`
- `d212_phase_result.md`
- `d212_gap_ledger_update.md`
- `senior_pi_readout_d212.md`
- `node_cards/d212_node_001_clean_dynare_objective_extraction.md`
- master-program update

## Stop Conditions

Stop after the bounded route matrix finishes or times out. Do not run posterior
or MCMC. If no clean route is found, write a runtime-limitation certificate and
leave the Dynare automation row partial.
