# Aguiar-Gopinath Decision-Rule Extraction And Point-Moment Execution Plan

Date: 2026-07-15

Status: `READY_FOR_REVIEW_NO_MODEL_EXECUTION_ROUTE`

Milestone:
`arc_milestone_14_aguiar_gopinath_decision_rule_extraction_and_point_moment_comparison`

This plan executes the planning frontier recorded in
`audit_replicate_aguiar_gopinath_decision_rule_extraction_and_point_moment_comparison_2026_07_15.md`.
It preserves that file as the planning record and replaces its unresolved
runtime branch with a source-bound no-model-execution route.

## Objective

Extract the paper-primary first-order Dynare decision rule already preserved
in the accepted `full_v3` result, map it without re-solving the model into the
validated Milestone 13 spectral operator, and report all ten Mexico Table 5
panel A specification-1 theoretical point moments and their differences from
the published point values.

This phase does not run Dynare, Octave, MATLAB, a generated `.mod` file, or a
simulation. It reads an already accepted MAT result and performs deterministic
CPU-only Python extraction, validation, spectral integration, and reporting.

## Entry Conditions And Bound Inputs

- Milestone 13 closed as
  `IMPLEMENTATION_VALIDATED_MODEL_EXTRACTION_PLAN_REQUIRED`.
- The Milestone 13 operator and tests remain bound to SHA-256 values
  `f7953bbbec5696f766a133bde2e40d28435a39eaf2dc73bb475bd5ccfc51e553`
  and `7b9f84defa6da112a11b5a0260f5aa73e49f95803caae9c38a1c629d02a3f714`.
- The exact paper-beta decision-rule source is the accepted first preflight
  result:

  ```text
  docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/
    08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/full_v3/
      preflight/paper_beta_0p98__seed_2026071401/
        Aguiar_Gopinath_2007/Output/Aguiar_Gopinath_2007_results.mat
  ```

  with SHA-256
  `84d8591ceaf79dcf8e7ab9fe93b7031b00f2f92eddb80f8ffec260720f90b77a`.
- Its generated-copy model and validation record have SHA-256 values
  `f0ca0b86aa8865527a14ffe4dac199732ec1aab6beb2a2c25084e6bda8925851`
  and `464047d6260598847346c5180c4e0de43e91bcabfeacbf578babc2bea5a3f52c`.
- The accepted `full_v3` result contains ten paper-beta MAT results. Static
  inspection established that their `ghx`, `ghu`, `order_var`, `state_var`,
  steady state, `Sigma_e`, and parameter vectors are exactly identical.
- The fresh output directory
  `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/decision_rule_v1`
  must be absent before the evidence command.

## Skeptical Plan Audit

### Baseline, comparator, and proxy audit

The accepted `full_v3` finite simulation is not the scientific baseline: it is
a different finite-sample estimator. Published-target proximity is not an
engineering pass criterion because an ordering or timing defect could be tuned
to look close. The engineering baseline is the exact Dynare first-order
recurrence plus independent covariance identities. The published ten-row table
is disclosed only after all extraction and numerical vetoes pass.

Test counts, review agreement, compatible-row counts, finite-simulation
agreement, and wall time are explanatory only. No proxy can override a source,
ordering, recurrence, stability, covariance, observable, or convergence veto.

### Exact decision-rule representation

The stored Dynare 5 decision rule is, in decision-rule row order,

```text
y_t - y_bar = ghx (x_(t-1) - x_bar) + ghu eps_t.
```

For this model, `ghx` is `21 x 5`, `ghu` is `21 x 2`, and the five state names
are `[b, z, k, y, g]`. Because observables have contemporaneous shock
feed-through through `ghu`, using only five state loadings would be wrong. The
exact input to the existing operator is therefore the augmented state

```text
w_t = [x_(t-1); eps_t],
w_t = A_aug w_(t-1) + B_aug eps_t,
A_aug = [[Gx, Gu], [0, 0]],
B_aug = [[0], [I]],
```

where `Gx` and `Gu` are the five state rows of `ghx` and `ghu`. Each observable
loading is its full `[ghx_row, ghu_row]`. This preserves the contemporaneous
shock effect instead of silently shifting it by one period.

### Default and assumption audit

| Choice | Provenance/status | Justification | Failure mode | Earliest diagnostic |
| --- | --- | --- | --- | --- |
| Paper branch `beta=0.98` | Paper Table 3 and bound `full_v3` branch | Required primary specification | Code-beta branch substituted | Parameter and model-text anchor checks |
| `mu_g=log(1.0066)` | Pfeifer code and accepted reconstruction; transfer hypothesis | Only already-solved paper-beta candidate | Called an uncontested specification-1 fact | Manifest label and nonclaim |
| No `mu_g` sensitivity execution | Existing MAT contains only the nominal rule | A changed `mu_g` changes steady state and rule | Reuse nominal rule for false sensitivities | Exact branch inventory veto |
| Dynare rows use `order_var` | Dynare 5 result and local `simult_.m` | `ghx/ghu` rows are decision-rule ordered | Declaration rows selected directly | Exact name-to-row permutation tests |
| State columns are `[b,z,k,y,g]` | `M_.nstatic`, `M_.nspred`, `order_var`, `state_var` | Matches stored recurrence | `state_var` treated as DR rows or reordered | Metadata identity plus recurrence replay |
| Shock order `[eps_z,eps_g]` | `M_.exo_names` | Matches `ghu` and `Sigma_e` columns | Shock SDs swapped | Name, diagonal covariance, and recurrence tests |
| Augmented state `[x_(t-1),eps_t]` | Algebra above and Dynare `simult_.m` | Preserves direct shock feed-through | Shock shifted or omitted | Stored-path recurrence replay over 99,999 observable transitions |
| Observable rows `log_y,log_c,log_i,nx,g` | Source model and operator map | Exact Table 5 definitions | Levels, ratios, or declaration-order rows substituted | Exact row-name assertions |
| Two-sided HP lambda 1600 | Paper and Milestone 13 contract | Correct point-moment operator | Simulation HP or another lambda substituted | Operator manifest and tests |
| Grid start/tolerance/confirmation `512/1e-6/1` | Reviewed Milestone 13 contract | Keeps operator contract unchanged | Target-driven numerical tuning | Hash check and convergence ledger |
| Published values are outcomes | Paper target matrix | Required scientific comparison | Target proximity used to repair mapping | Comparison occurs only after veto status is accepted |

### Environment audit

The existing Python environment already imports NumPy and SciPy. The route
uses SciPy `loadmat` only. It starts no subprocess and imports no Dynare,
Octave, MATLAB, GPU framework, network client, or package installer. Set
`CUDA_VISIBLE_DEVICES=-1` before Python starts so the artifact records an
intentional CPU-only run.

### Pre-mortem

The run could pass while misleading us if the row permutation is internally
consistent but historically wrong. Therefore the extracted recurrence must
reproduce the 99,999 transitions observable between adjacent columns of stored
`oo_.endo_simul` using the aligned rows of `oo_.exo_simul` at machine precision,
and the code must assert the exact endogenous, state, shock, parameter, and
observable names. It could also pass one seed whose output was corrupted;
therefore all ten paper-beta decision-rule payloads must match the bound first
seed exactly. It could fail from spectral quadrature rather than model
extraction; the grid ledger must distinguish numerical non-convergence from an
identity veto. It could appear to recover the paper while relying on the
unresolved mean-growth transfer; the result must keep `mu_g` explicit and
cannot generalize beyond the nominal candidate.

### Audit verdict

The plan passes skeptical preflight. The preserved MAT file contains every
matrix and ordering field required to answer the milestone question; the
stored simulation provides an exact recurrence check; the augmented-state
mapping resolves contemporaneous shock feed-through; and the commands remain
within standing Tier A/Tier B authority. Fresh model execution is unnecessary,
so no Tier C runtime authority is required.

## Evidence Contract

| Item | Contract |
| --- | --- |
| Scientific question | Under the paper-beta, nominal-`mu_g` accepted decision rule, what are the ten source-defined population point moments, and how do they compare with Table 5 panel A specification 1? |
| Engineering baseline | Exact Dynare recurrence reconstructed from the bound MAT file and independently checked over all 99,999 transitions observable between adjacent columns of its stored 100,000-period endogenous path |
| Numerical baseline | Milestone 13 analytical/Lyapunov-tested spectral operator, unchanged and hash-bound |
| Scientific comparator | Ten published Table 5 point values; `sigma_y` and `sigma_c_over_sigma_y` remain fitted calibration checks, while eight rows are diagnostics |
| Primary validity criterion | Every source/hash/parameter/order/timing/shock/recurrence/cross-seed/stability/covariance/observable/operator/grid veto clears |
| Scientific outcome | Report full-precision and two-decimal values, signed/absolute differences, and printed-cell agreement without tuning any hidden choice |
| Explanatory only | `full_v3` simulation means, compatible-row counts, runtime, review verdict, and code-beta branch |
| Not concluded | Complete printed Table 5 replication, delta-method standard errors, specification-1 `mu_g` provenance resolution, historical author-runtime identity, GMM/data replication, paper correctness, publication readiness, universal capability, or product readiness |
| Durable artifact | Extraction module, tests, mapping ledger, decision-rule manifest, validation, convergence ledger, ten-row result/comparison, run manifest, review record, and consolidated result note |

## Implementation Surface

Create only:

```text
docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/
  07_derivation_notes/table5_decision_rule_extraction_map.md
  08_foundation_model/theoretical_moments/
    aguiar_gopinath_table5_decision_rule.py
    test_aguiar_gopinath_table5_decision_rule.py
  08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/
    decision_rule_v1/
      decision_rule_manifest.json
      extraction_validation.json
      grid_convergence_ledger.json
      table5_point_moments.json
      table5_point_comparison.csv
      run_manifest.json
docs/reviews/
  audit_replicate_aguiar_gopinath_decision_rule_execution_plan_review_2026_07_15.md
docs/AIpostdoc/results/
  audit_replicate_aguiar_gopinath_decision_rule_point_moment_comparison_2026_07_15.md
```

The extraction module must expose pure functions for MAT parsing, metadata and
hash validation, Dynare-to-augmented-state mapping, stored-path recurrence
validation, cross-seed identity validation, Table 5 computation, and durable
evidence writing. Importing the module must have no side effects.

## Required Veto Checks

1. Bound MAT, generated `.mod`, runtime validation, spectral operator, and
   focused operator-test hashes match.
2. `M_.dynare_version` identifies the preserved producer as Dynare 5.0 and the exact endogenous,
   exogenous, parameter, `order_var`, `state_var`, and dimension inventories
   match the accepted model.
3. `beta=0.98`, `mu_g=log(1.0066)`, `rho_z=0.95`, `rho_g=0.01`, and the Mexico
   shock covariance `diag(0.0048^2,0.0281^2)` match by name, not position alone.
4. The state names are exactly `[b,z,k,y,g]`; shocks are exactly
   `[eps_z,eps_g]`; observables are exactly `[log_y,log_c,log_i,nx,g]`.
5. The extracted first-order recurrence reproduces all 99,999 transitions
   observable between adjacent columns of the stored 100,000-period endogenous
   path, using shock row `t` to predict endogenous column `t`, to absolute
   tolerance `1e-12`. The unretained pre-simulation initial state prevents an
   independent check of the first stored column and must not be counted.
6. All ten paper-beta seeds have exactly identical decision-rule matrices,
   ordering, steady state, covariance, and parameter vector.
7. The augmented transition is stable, real, finite, and dimensionally exact;
   its state covariance agrees with an independent discrete-Lyapunov solution.
8. Milestone 13 focused tests still pass and its grid contract remains
   unchanged.
9. The model-connected grid ladder reaches one passing delta plus one
   confirmation with every absolute row delta below `1e-6`.
10. The result contains exactly ten ordered rows; only after checks 1-9 pass
    may published values and differences be written.
11. Static source inspection finds no subprocess, network, GPU, model-writing,
    Dynare/Octave/MATLAB launch, random simulation, or empirical-data surface.

## Exact Commands

Focused tests, CPU-only and expected under 15 minutes:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q \
  docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/theoretical_moments/test_aguiar_gopinath_table5_spectral.py \
  docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/theoretical_moments/test_aguiar_gopinath_table5_decision_rule.py
```

One deterministic no-model evidence process:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/theoretical_moments/aguiar_gopinath_table5_decision_rule.py \
  --output-dir docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/decision_rule_v1
```

Regression and control-plane checks:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q tests/test_audit_replicate*.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
git diff --check
```

## Review And Repair

Before implementation, perform a bounded read-only Claude Opus max-effort
review of this plan, the operator map, the Milestone 13 operator interface, the
Dynare recurrence excerpt from local `simult_.m`, and the exact augmented-state
construction. Ask specifically whether row ordering, state timing,
contemporaneous shocks, comparator separation, vetoes, or claims are wrong or
incomplete. Claude is advisory and cannot authorize execution or claims.

Patch a material finding visibly in this plan and rerun the focused review.
During implementation, repair only defects while the scientific question,
bound MAT file, augmented-state algebra, published targets, grid contract, and
nonclaims remain unchanged. A need to solve a new decision rule, change
`mu_g`, write/run a model, install a dependency, or weaken a veto stops the
phase for a new decision.

Execution repair note: the first evidence invocation passed every scientific
veto and wrote the five planned pre-manifest artifacts, then failed while
formatting the final command because a relative CLI output path was compared
to an absolute repository root. The repair resolves relative output paths
against the repository root and permits one resume only when the directory
contains exactly the five accepted pre-manifest artifacts and no
`run_manifest.json`. The final manifest must record their pre-repair hashes.
Foreign, empty, rejected, or completed directories still fail closed. This
repair changes no source, parameter, ordering, timing, operator, comparator,
grid rule, tolerance, target, or nonclaim.

## Result Contract

The consolidated result must include the actual commands, git commit at run,
environment and CPU-only status, input and output hashes, wall time, exact
state/shock/observable maps, recurrence and cross-seed errors, eigenvalue and
Lyapunov diagnostics, grid ledger, ten-row comparison, fitted-versus-diagnostic
roles, decision table, separate engineering/numerical/scientific ledgers,
negative-result classification if needed, and a post-run red team.

Close as one of:

- `POINT_MOMENT_COMPARISON_COMPLETE_WITH_LIMITS` when all validity vetoes pass,
  regardless of target proximity. The result must separately classify each row
  by signed difference and two-decimal printed-cell agreement without turning
  either into a validity threshold;
- `DECISION_RULE_EXTRACTION_BLOCKED` for source/hash/order/recurrence or
  cross-seed identity failure;
- `POINT_MOMENT_NUMERICAL_BLOCKED` for stability, covariance, operator, or
  grid failure; or
- no separate discrepancy verdict is allowed without a preregistered
  scientific materiality threshold. Large or mixed differences remain
  scientific outcomes inside the complete-with-limits verdict, not
  implementation failures.

Milestone 14 may close after the result record and material result review. No
automatic successor milestone is inferred.

## Stop Conditions And Forbidden Actions

Stop before writing scientific comparison output on any failed veto. Stop for
human direction if fresh decision-rule solution, new generated model
execution, a changed `mu_g` branch, dependency installation, or a claim/default
promotion becomes necessary.

Forbidden in this plan:

- creating, editing, preprocessing, or executing any `.mod` file;
- starting Dynare, Octave, MATLAB, simulation, network, GPU, install, broad
  sweep, or empirical-data process;
- mutating `full_v1`, `full_v2`, `full_v3`, retrieved originals, or the
  Milestone 13 static evidence;
- tuning order, timing, parameters, observables, grid rules, or tolerances to
  improve target agreement;
- approximating or claiming the blocked delta-method standard errors;
- publication, commit/push, destructive action, or claim/default/product
  promotion; and
- calling a third-party reconstruction the historical author runtime or exact
  complete Table 5 replication.
