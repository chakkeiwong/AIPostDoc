# BGS cand_l64a_l68a_eq8a D3-D4 Residual-Only Plan

Date: 2026-06-17

Master-program row: `0.859CJ`

## Objective

Execute the next bounded runtime ladder for planning-leading candidate:

```text
cand_l64a_l68a_eq8a
```

Allowed scope:

```text
D3 static residual at declared zero init
D4 same-candidate artificial residual probes for L64/L68/EQ8/guard sensitivity
```

This plan is residual-only. It must not run `steady`, `check`, `model_diagnostics`, any solver,
OBC/ZLB method runs, simulation, estimation, likelihood/posterior work, MCMC/HMC, YAML edits,
source `.mod` edits, branch demotion, or full eight-candidate comparator reruns.

## Input Artifacts

| role | path |
| --- | --- |
| D0-D2 close record | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/close_record.md` |
| D0-D2 isolated copy | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/run/cand_l64a_l68a_eq8a.mod` |
| debug contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_planning_leading_candidate_debug_contract_2026_06_17/runtime_evidence_ladder_contract.md` |
| guard checklist | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_planning_leading_candidate_debug_contract_2026_06_17/guard_and_convention_checklist.md` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_2026_06_17/
```

Required artifacts:

```text
runbook.md
input_manifest.md
residual_only_transform_record.md
probe_contract.md
d3_zero_residual_result.md
d4_probe_residual_result.md
residual_signature_matrix.md
run_manifest.md
local_check_record.md
close_record.md
next_boundary.md
```

## Skeptical Plan Audit

| risk | audit verdict | repair in this plan |
| --- | --- | --- |
| Wrong baseline | PASS WITH LIMITS | Starts from the D0-D2 isolated copy and hash, not from an older residual package. |
| Proxy metric promoted | PASS WITH HARD GUARD | Zero residuals and probe signatures are mechanical residual evidence only; they cannot certify steady state, dynamic validity, branch truth, or BGS correctness. |
| Missing stop condition | PASS | Stop after D3-D4 residual artifacts and local checks; D5-D8 require separate authorization. |
| Unfair comparison | PASS WITH LIMITS | This is same-candidate residual/probe evidence. It does not compare or demote the seven retained alternatives. |
| Hidden source-file hazard | PASS WITH REQUIRED REPAIR | The source `.mod` ends with `resid(1); steady; check; model_diagnostics;`; create isolated residual-only copies whose only active final diagnostic is `resid(1);`. |
| Hidden init assumption | PASS WITH GUARD | Zero initvals are already present and treated as mechanical deviation-form baseline only. |
| Environment mismatch | PASS WITH DIAGNOSTIC | Record Octave/Dynare route, path, version, exit codes, warnings, and generated logs. |
| Commands would not answer question | PASS | Octave/Dynare residual-only runs answer runtime entry/residual signatures; parser-only would not. |
| Scope creep | FAIL IF TAKEN | Any `steady`, `check`, `model_diagnostics`, solver, simulation, estimation, YAML/source edit, candidate generation, or branch demotion fails the block. |

Skeptical audit result:

```text
PLAN_PASSES_FOR_D3_D4_RESIDUAL_ONLY_WITH_ISOLATED_TRANSFORM
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the D0-D2 parser-accepted planning-leading candidate enter a residual-only Octave/Dynare runtime diagnostic, and what same-candidate artificial residual signatures appear for L64/L68/EQ8/guard probes? |
| exact baseline/comparator | Baseline is the D0-D2 isolated candidate copy with hash `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c`; comparator is not another candidate but the same candidate under artificial initval probes. |
| primary pass criterion | Residual-only zero run exits 0, the active `.mod` diagnostic is only `resid(1);`, residual table/logs are saved, and D4 probe runs either produce classified residual signatures or a named residual-only blocker. |
| veto diagnostics | Any `steady`, `check`, `model_diagnostics`, solver, simulation, estimation, likelihood/posterior, MCMC/HMC, OBC/ZLB method, YAML edit, source `.mod` edit, undocumented equation edit, candidate generation, branch demotion, or BGS correctness claim. |
| explanatory diagnostics | Residual exit codes, nonzero residual rows, max absolute residual, row tags for affected equations, Octave/Dynare warnings, generated files. |
| non-conclusions | No steady-state validity, no determinacy, no dynamic correctness, no branch truth, no singleton corrected model, no BGS correctness, no OBC/ZLB validation, no simulation/estimation validity, no executable/runtime readiness. |
| artifact preserving result | D3-D4 output package listed above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Target candidate `cand_l64a_l68a_eq8a` | 0.859BE/0.859CE/0.859CG/0.859CI | planning-leading only; D0-D2 parser accepted | overclaiming as final model | non-claim rows and retained-family boundary | planning hypothesis |
| Zero initvals | source candidate contains explicit zero `initval` for 75 endogenous and 11 exogenous variables | first residual diagnostic for linear/deviation-form draft | zero residuals misread as steady-state truth | D3 interpretation note | mechanical baseline |
| Residual-only transform | D0-D2 identified embedded `steady/check/model_diagnostics` hazard | prevents accidental unauthorized commands | transform accidentally changes equations | hash, forbidden-command scan, diff summary | required safety repair |
| Artificial L64 probe | prior branch-stress pattern | `rd = 0.01` exposes line-64 SDF residual sensitivity | static residual timing may understate dynamic issue | label static/probe-only and record affected rows | explanatory only |
| Artificial L68 probe | prior branch-stress pattern | `k = 0.01`, `b = 0.02`, `kb = 0`, `bb = 0` probes entrant asset-base sensitivity | could be mistaken for data/state | label artificial init perturbation | explanatory only |
| Artificial EQ8 probe | prior branch-stress pattern | `eps_i = 0.01` probes capital-law rows | coefficient residuals misread as branch truth | row-tag classification only | explanatory only |
| Artificial guard probe | prior branch-stress pattern | `eps_qe_b = 0.01`, `eps_qe_k = 0.02`, `cbl = 0.03` probes guard/QE/CBL surface | guard residuals misread as OBC/QE validation | non-claim and guard label | explanatory only |
| Octave/Dynare route | prior residual packages | shell `dynare` may not be available; Octave route used before | environment warning misread as model failure | capture stdout/stderr and version lines | reviewed command route |

## Probe Families

| run id | artificial initval changes | expected interpretation |
| --- | --- | --- |
| `zero` | inherited zero initvals only | D3 static residual baseline |
| `probe_l64` | `rd = 0.01` | line-64 SDF and connected rate rows may show residual sensitivity |
| `probe_l68` | `k = 0.01`, `b = 0.02`, `kb = 0`, `bb = 0` | L68/new-bank net-worth and market-clearing/effective-capital rows may show sensitivity |
| `probe_eq8` | `eps_i = 0.01` | sticky/flex capital-law and investment-shock rows may show sensitivity |
| `probe_guard` | `eps_qe_b = 0.01`, `eps_qe_k = 0.02`, `cbl = 0.03` | guard/QE/CBL rows may show sensitivity |

These probes are artificial residual diagnostics only. They are not states, simulations, shocks in
a stochastic experiment, empirical moments, branch truth, or policy results.

## Execution Steps

1. Create package directories and run logs directory.
2. Copy the D0-D2 isolated `.mod` into the D3-D4 package as source evidence.
3. Create residual-only run files:
   - remove/disable source-file `steady;`, `check;`, and `model_diagnostics;`;
   - keep exactly one active final diagnostic command, `resid(1);`;
   - for D4 probe files, alter only declared initval assignments.
4. Record hashes, transform summary, and forbidden-command scan.
5. Run parser checks on residual-only files.
6. Run Octave/Dynare residual-only commands:

```bash
timeout 90 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d3-d4-runtime'); addpath('/usr/lib/dynare/matlab'); dynare <file>.mod noclearall nograph nointeractive"
```

7. Capture stdout/stderr, generated `.log` files, command exits, and residual tables.
8. Summarize residual signatures by tagged equation rows.
9. Write local checks, close record, and next boundary.

## Forbidden Commands And Actions

```text
NO_STEADY
NO_CHECK
NO_MODEL_DIAGNOSTICS
NO_SOLVER_BEYOND_RESID_ONLY_DYNARE_ENTRY
NO_OBC_OR_ZLB_METHOD_RUN
NO_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_UNDOCUMENTED_EQUATION_EDIT
NO_CANDIDATE_GENERATION
NO_BRANCH_DEMOTION
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_D5_D8_AUTHORIZATION
```

## Stop Conditions

Stop successfully after D3-D4 artifacts and close record are written.

Stop as blocked if the residual-only transform cannot remove the embedded unauthorized statements
without changing equations, if any parser/residual command exits nonzero, if logs cannot be
captured, or if the result would require source/YAML/model-equation edits.

## Next Boundary

If D3-D4 pass, the next possible frontier is a separate D5 steady/check/model-diagnostics
authorization plan or a D6 full eight-candidate comparator rerun plan. This D3-D4 plan does not
authorize either.
