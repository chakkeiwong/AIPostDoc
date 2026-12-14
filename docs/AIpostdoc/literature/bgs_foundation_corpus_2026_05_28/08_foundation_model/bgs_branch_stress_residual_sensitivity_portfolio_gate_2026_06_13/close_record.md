# Close Record

Date: 2026-06-13

## Objective

```text
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE
```

## Close Verdict

```text
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_CLASSIFIED_WITH_LIMITS
```

## Completed Artifacts

```text
runbook.md
input_manifest.md
comparator_authoring_manifest.md
parser_result_matrix.md
residual_run_matrix.md
residual_signature_matrix.md
l64c_source_blocker_record.md
branch_stress_verdict.md
local_review.md
senior_pi_readout.md
close_record.md
run/generated_branch_stress_files.tsv
run/command_results.tsv
run/raw_residuals.tsv
run/logs/
```

## Run Manifest

| field | value |
| --- | --- |
| git commit | not recorded as immutable commit; worktree has uncommitted plan/package changes |
| plan file | `docs/plans/bgs_branch_stress_residual_sensitivity_portfolio_gate_plan_2026_06_13.md` |
| package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_branch_stress_residual_sensitivity_portfolio_gate_2026_06_13/` |
| baseline file | `../bgs_first_residual_only_runtime_entry_2026_06_13/run/bgs_resid.mod` |
| baseline sha256 | `553f27c302772277b5617107fa4c2744534b065688d1367791c0a62f9a5b9cf4` |
| generated `.mod` files | 20 |
| parser command class | `dynare-preprocessor <file> onlyjson json=parse notime` |
| residual command class | Octave/Dynare executing `.mod` files with active `resid(1);` only |
| Dynare version | 5.0 |
| CPU/GPU | CPU/Octave; GPU not relevant |
| data version | N/A: no empirical data used |
| random seeds | N/A: deterministic parser/residual diagnostics |
| wall time | short residual-only batch; no long solver/simulation |
| output logs | `run/logs/` |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| Close branch-stress gate as classified | `PASS`: authorable comparators have parser/residual/probe evidence; L64C has precise source blocker | `PASS`: no forbidden runtime or branch-truth promotion | static residual probes do not establish dynamic validity or source truth | `BGS_BRANCH_STRESS_INTERPRETATION_AND_NEXT_RUNTIME_GATE_SELECTION` | branch truth, BGS correctness, steady/check/determinacy, simulation, empirical replication, runtime readiness |

## Key Evidence

| item | result |
| --- | --- |
| parser runs | 20/20 exit 0 |
| residual-only runs | 20/20 exit 0 |
| zero baseline | all 4 branch vectors print zero residuals at all-zero initvals |
| L64 targeted signature | `BASE-A` NRP-015 `+0.014488`; `L64-B` NRP-015 `-0.014488` under `l64` probe |
| L68 targeted signature | `BASE-A` NRP-017 `0`; `L68-B` NRP-017 `-0.0006922` under `l68` probe |
| EQ8 targeted signature | `BASE-A` NRP-009 `-0.0035012`; `EQ8-B` NRP-009 `-0.0017546` under `eq8` probe |
| L64C | blocked as fallback boundary, not fake-authored |

## Post-Run Red-Team Note

The strongest alternative explanation is that the probes are simply artificial perturbations of a
linear static system. That explanation is true and is part of the result. The probes show branch
mechanical distinguishability, not model truth. A later `check` or solver result could overturn the
usefulness of one or more branch vectors if dynamic determinacy or numerical structure fails, but
that has not been tested here.

## Next Frontier

```text
BGS_BRANCH_STRESS_INTERPRETATION_AND_NEXT_RUNTIME_GATE_SELECTION
```

This next frontier should patch the master program if pursued. It should not immediately start a
broad Dynare debugging campaign.

## Non-Claims

```text
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_SINGLETON_OR_CORRECTED_MODEL_CLAIM
NO_STEADY_RUN
NO_CHECK_RUN
NO_SOLVER_RUN
NO_SIMULATION_RUN
NO_EMPIRICAL_CODE
NO_YAML_EDIT
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
```
