# BGS cand_l64a_l68a_eq8a D5 Steady/Check/Model-Diagnostics Plan

Date: 2026-06-18

Master-program row: `0.859CL`

## Objective

Execute the next bounded runtime ladder stage for planning-leading candidate:

```text
cand_l64a_l68a_eq8a
```

Allowed scope:

```text
D5 steady/check/model_diagnostics for the same isolated candidate
```

This plan authorizes only the Dynare diagnostic sequence already present in the D0-D2 isolated
candidate copy:

```text
resid(1);
steady;
check;
model_diagnostics;
```

It does not authorize OBC/ZLB method runs, simulation, estimation, likelihood/posterior work,
MCMC/HMC, YAML edits, source `.mod` edits, branch demotion, candidate repair, or full eight-candidate
comparator reruns.

## Input Artifacts

| role | path |
| --- | --- |
| D0-D2 close record | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/close_record.md` |
| D0-D2 isolated candidate copy | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/run/cand_l64a_l68a_eq8a.mod` |
| D3-D4 close record | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_2026_06_17/close_record.md` |
| D3-D4 next boundary | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_2026_06_17/next_boundary.md` |
| debug contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_planning_leading_candidate_debug_contract_2026_06_17/runtime_evidence_ladder_contract.md` |
| prior all-eight ladder context | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/candidate_ladder_matrix.md` |

The 2026-06-14 all-eight ladder is prior context only. It cannot substitute for this D0-D5 lineage
because the current evidence ladder restarted with explicit D0-D2 and D3-D4 packages, stronger
scope boundaries, and preserved non-claims.

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
isolated_d5_copy_record.md
d5_steady_check_model_diagnostics_result.md
run_manifest.md
local_check_record.md
close_record.md
next_boundary.md
run/command_results.tsv
run/d5_summary.tsv
run/logs/
```

## Skeptical Plan Audit

| risk | audit verdict | repair in this plan |
| --- | --- | --- |
| Wrong baseline | PASS WITH LIMITS | Starts from the D0-D2 isolated copy and records its hash; D3-D4 residual-only files are not used because they intentionally disabled D5 commands. |
| Proxy metric promoted | PASS WITH HARD GUARD | A D5 pass is only same-candidate diagnostic survival. It does not certify BGS correctness, branch truth, simulation validity, or empirical validity. |
| Missing stop condition | PASS | Stop after same-candidate D5 artifacts and local checks; D6-D8 require separate plans. |
| Unfair comparison | PASS WITH LIMITS | This is not a family comparator. It cannot demote or promote the other seven finite candidates. |
| Hidden source-file hazard | PASS WITH BOUNDARY | The D0-D2 source copy already contains active `resid(1); steady; check; model_diagnostics;`; D5 is the first package in this lineage that may execute them. |
| Inherited stale comments | PASS WITH DISCLOSURE | The copied file has older residual-only header comments. The active D5 plan and manifest define the current authorization; no equations or commands are changed just to repair comments. |
| Hidden init assumption | PASS WITH GUARD | Zero initvals are treated as the declared deviation-form baseline and as a starting point for diagnostics, not as an economic steady-state proof. |
| Environment mismatch | PASS WITH DIAGNOSTIC | Record Octave/Dynare route, versions when visible, exit codes, warnings, generated logs, and any malformed timing lines. |
| Commands would not answer question | PASS | Parser plus Octave/Dynare execution of `resid(1); steady; check; model_diagnostics;` answers D5 diagnostic survival. |
| Scope creep | FAIL IF TAKEN | Any OBC/ZLB method run, simulation, estimation, YAML/source edit, candidate repair, branch demotion, or D6 comparator work fails this block. |

Skeptical audit result:

```text
PLAN_PASSES_FOR_D5_SAME_CANDIDATE_DIAGNOSTICS_WITH_LIMITS
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Does the D0-D4 accepted planning-leading candidate survive the next Dynare diagnostic layer: residual print, steady, first-order check, and model diagnostics? |
| exact baseline/comparator | Baseline is the D0-D2 isolated candidate copy with hash `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c`; there is no comparator in D5. |
| primary pass criterion | Parser exits 0; Octave/Dynare exits 0; logs/artifacts are saved; steady, check, and model_diagnostics output is present or a named diagnostic blocker is recorded. |
| veto diagnostics | Hash mismatch; parser failure; Dynare nonzero exit; missing logs; unexpected active commands; OBC/ZLB method run; simulation; estimation; likelihood/posterior; MCMC/HMC; YAML edit; source `.mod` edit; candidate repair; branch demotion; or BGS correctness claim. |
| explanatory diagnostics | Residual row count/nonzero/max, steady output excerpts, eigenvalue/rank-condition output, model_diagnostics output, environment warnings, generated byproducts. |
| non-conclusions | No branch truth, no singleton corrected model, no final BGS model, no OBC/ZLB validation, no simulation validity, no estimation validity, no empirical replication, no executable readiness, no runtime readiness, no thesis progress. |
| artifact preserving result | D5 output package listed above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Target candidate `cand_l64a_l68a_eq8a` | 0.859CE/0.859CG/0.859CI/0.859CJ | planning-leading only after source-led candidate-delta work and D0-D4 lineage | mistaken as final branch choice | retained-family and non-claim rows | planning hypothesis |
| D0-D2 isolated copy | D0-D2 package | only copy in this lineage with active D5 commands intact | inherited stale header comments confuse authority | manifest disclosure and active-command scan | reviewed input |
| Zero initvals | source candidate and D3 zero run | deviation-form first diagnostic baseline | zero residuals misread as economic steady proof | D5 result wording | mechanical baseline |
| Dynare preprocessor route | D0-D2 package | verifies current isolated file still parses before execution | parser output silently missing | parser exit/log/json check | required precheck |
| Octave/Dynare route | D3-D4 and 2026-06-14 ladder | known local route for Dynare 5.0 diagnostics | environment warnings misread as model failure | capture stdout/stderr/log and exit code | reviewed command route |
| `model_diagnostics` availability | 2026-06-14 ladder context | Dynare route previously emitted model-diagnostics output | command availability changes by environment | output-presence classifier and named blocker | diagnostic hypothesis |
| Same-candidate only | D3-D4 next boundary | keeps D5 focused before any full comparator | accidental branch ranking | no candidate generation and no D6 rows | hard scope |

## Execution Steps

1. Create the D5 package and run directories.
2. Copy the D0-D2 isolated `.mod` into `run/cand_l64a_l68a_eq8a_d5.mod` without equation edits.
3. Record source and isolated hashes, command scope, and inherited-comment disclosure.
4. Run `dynare-preprocessor` parser check.
5. Run the bounded Octave/Dynare D5 command:

```bash
timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d5-runtime'); addpath('/usr/lib/dynare/matlab'); dynare cand_l64a_l68a_eq8a_d5.mod noclearall nograph nointeractive"
```

6. Capture stdout/stderr, generated `.log`, parser JSON, exit codes, and summary TSV.
7. Write result, run manifest, local check record, close record, and next boundary.
8. Update the master-program row from active to completed or blocked with the actual verdict.

## Forbidden Commands And Actions

```text
NO_OBC_OR_ZLB_METHOD_RUN
NO_SIMULATION
NO_STOCH_SIMUL
NO_PERFECT_FORESIGHT_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_UNDOCUMENTED_EQUATION_EDIT
NO_CANDIDATE_REPAIR
NO_CANDIDATE_GENERATION
NO_BRANCH_DEMOTION
NO_D6_EIGHT_CANDIDATE_COMPARATOR
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Stop Conditions

Stop successfully after D5 artifacts and close record are written.

Stop as blocked if parser or Dynare execution fails, if logs cannot be captured, if active commands
exceed the allowed diagnostic set, if the file hash does not match the copied input, or if the next
move would require source/YAML/model-equation edits.

## Next Boundary

If D5 passes, the next possible frontier is a separate D6 full eight-candidate comparable ladder or
a same-candidate source/economic sanity gate. This D5 plan does not authorize either.
