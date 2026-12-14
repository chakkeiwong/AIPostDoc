# Table 5 Specification 1 Frozen Runtime Evidence Contract

Date: 2026-07-14

Status: `FROZEN_DESIGN_RUNTIME_NOT_AUTHORIZED`

## Question

Under the installed CPU-only Dynare 5.0/Octave 6.4 surface, does a controlled
multi-seed execution of Pfeifer's published-paper model provide a numerically
valid simulated reconstruction of Mexico Table 5 specification 1, and how much
do Monte Carlo noise and the paper/code beta difference explain cell-level
discrepancies?

## Exact Comparator And Roles

Paper values are in
`06_equation_inventory/table5_specification1_target_matrix.md`. The two fitted
rows are calibration checks. The remaining eight rows are diagnostics. The
third-party simulation is a comparator to the paper's theoretical moments, not
the same numerical object.

## Process Graph

- branches: `paper_beta_0p98`, `code_beta_1_over_1p02`;
- paired seeds: integers `2026071401` through `2026071410`;
- exactly 20 model processes, one at a time;
- two-process first-seed preflight, then 18 processes only if both pass;
- 100,000 periods, order 1, HP lambda 1600, Mexico, specification-1 shocks;
- 180-second timeout per process;
- CPU-only: `CUDA_VISIBLE_DEVICES=-1` before Octave starts.

## Required Vetoes

Stop on the first source hash, generated-copy allowlist, preprocess, exit,
timeout, steady-state, residual, determinacy, finite-value, moment inventory,
seed identity, beta identity, country identity, transformation, or output-path
failure. Do not rank or interpret moment distances after a veto.

## Uncertainty And Interpretation

For every row/branch retain ten seed values and report mean, SD, SE, and a
Student-t 95% interval for the Monte Carlo mean. Compare against the paper's
two-decimal rounding interval. Report paired beta deltas and their paired 95%
interval. Classify rows as compatible, discrepant, or Monte-Carlo-inconclusive;
the classification is evidence, not a numerical veto.

One-seed differences are preflight diagnostics only. Fitted-row agreement is
not independent validation. Interval overlap is not proof of exact replication.

## Generated-Copy Allowlist

After explicit authority, generated copies may only select beta, inject
Octave-native RNG states immediately before the Table 5 simulation, suppress
out-of-scope IRF/plot work, and emit structured evidence. Retrieved originals
remain unchanged. Any other equation, parameter, shock, period, filter,
definition, or target change invalidates the run.

## Frozen Harness And Invocation

Future harness:

```text
docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/generated_dynare5/aguiar_gopinath_table5_runtime.py
```

After explicit authority, implement the harness, run no-model static allowlist
and focused synthetic checks, verify that `full_v1` is absent, and invoke:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/generated_dynare5/aguiar_gopinath_table5_runtime.py \
  --mode full \
  --execute-models \
  --output-dir docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/full_v1
```

This command owns exactly 20 possible model processes: two preflight processes
and, only if both clear every veto, 18 remaining processes. It must run one
process at a time with a 180-second per-process timeout. No retry, extra seed,
branch, country, specification, or changed harness may be inferred.

## Not Concluded

No GMM re-estimation, parameter uncertainty, delta-method standard errors,
J-test, data replication, Solow-residual decomposition, Figure 5/6 result,
author-runtime identity, exact analytical-moment replication, paper error,
universal capability, or product readiness can be concluded.

## Authorization Boundary

Creating generated scientific model copies and executing the 20 processes are
Tier C actions and remain locked pending an explicit human authorization that
names this contract and its source/plan hashes.
