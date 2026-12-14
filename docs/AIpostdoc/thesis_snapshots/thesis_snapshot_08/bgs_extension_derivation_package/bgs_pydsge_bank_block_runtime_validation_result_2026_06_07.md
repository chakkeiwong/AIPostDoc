# BGS pydsge Bank-Block Runtime Validation Result

Date: 2026-06-07

Plan:

```text
docs/plans/bgs_pydsge_bank_block_runtime_validation_plan_2026_06_07.md
```

Post-result status update:

```text
PYDSGE_RUNTIME_GATE_DEFERRED_PENDING_PREDECESSOR_BASELINE_MODEL
HISTORICAL_FORENSIC_PREDECESSOR_GATE_ACTIVE
NO_SINGLETON_BGS_MODEL_YET
```

## Workbench Restart Block

Status:

```text
TRIAL_A_WORKBENCH_RESTART_BOUNDARY_ATTACHED_TO_SOURCE_MEMO
```

Trial A Workbench sidecar package:

```text
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/generated_package/
```

Trial A close record:

```text
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/close_record.md
```

Validation:

```text
validation_status: accepted
validation_errors: []
```

Allowed restart:

```text
historical_predecessor_and_closest_executable_baseline_selection
```

Do not resume from:

```text
pydsge_installation
pydsge_runtime_ladder
runtime_debugging
obc_validation
likelihood_validation
posterior_validation
counterfactual_validation
bgs_correctness_claim
thesis_progress_claim
product_capability_claim
implementation_spec
approval_probability
```

Interpretation:

```text
The Gate 0 static diagnostics and line-68 mismatch below are audit evidence only. Trial A validated
the restart boundary for this memo: a future agent must resume from historical predecessor forensics
and closest executable baseline selection before any pydsge installation, runtime/debugging plan, OBC
validation, likelihood/posterior/counterfactual validation, BGS correctness claim, thesis-progress
claim, product-capability claim, implementation spec, or approval-probability work.
```

Non-claims:

```text
This Workbench restart block does not certify BGS correctness, pydsge runtime validation, OBC
validation, likelihood/posterior/counterfactual validation, thesis progress, product capability,
implementation readiness, production readiness, funding readiness, panel readiness, proposal
acceptance, or unsupervised AI-PostDoc autonomy.
```

The Gate 0 static diagnostics below remain useful as audit evidence, especially for the line-68
source/code mismatch. They should not be used as the next action selector. The current next action
is the historical predecessor and closest executable `.mod` baseline plan, not pydsge installation
or runtime debugging.

## Decision Summary

| decision | status |
| --- | --- |
| Gate 0 static preflight | `PASS_WITH_PYDSGE_AWARE_PARSER_NOTE` |
| Gate 1 pydsge environment | `BLOCKED_MISSING_PYDSGE_STACK` |
| Gate 2 parser/runtime preflight | `NOT_RUN_BLOCKED_BY_GATE_1` |
| Gate 3 bank residual/cheap solution diagnostics | `NOT_RUN_BLOCKED_BY_GATE_1` |
| Gate 4 long runtime ladder | `NOT_RUN_BLOCKED_BY_GATE_1` |

Narrow verdict:

```text
BGS_BANK_BLOCK_GATE0_STATIC_PREFLIGHT_PASS
BGS_PYDSGE_RUNTIME_LADDER_BLOCKED_MISSING_PYDSGE_STACK
STANDARD_PYYAML_NOT_VALID_FOR_PYDSGE_EQUATION_SYNTAX
LINE68_DIAGNOSTIC_DIFFERENCE_NUMERICALLY_NONZERO_WHEN_TOTAL_AND_BANK_HOLDINGS_DIFFER
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION
NO_LIKELIHOOD_POSTERIOR_MCMC_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
NO_THESIS_PROGRESS_CLAIM
```

## Environment Manifest

| field | value |
| --- | --- |
| workspace | `/home/chakwong/python/DynareMCP` |
| active Python | `/home/chakwong/miniconda3/envs/tfgpu/bin/python3` |
| Python version | `3.11.15` |
| conda env | `tfgpu` |
| `pydsge` | missing |
| `grgrlib` | missing |
| `econsieve` | missing |
| `emcwrap` | missing |
| `yaml` | present |
| `numpy` | present |
| `pandas` | present |
| `sympy` | present |

Existing conda environments inspected:

```text
base
mathdevmcp-backends
mathdevmcp-clean-smoke
neutra-optuna
tfgpu
```

No local `pydsge` checkout was found under `/home/chakwong` in the bounded search.

## Commands Run

```text
python3 -c "import sys, importlib.util; ..."
conda env list
find /home/chakwong -maxdepth 4 -type d -iname '*pydsge*' -o -type f -iname '*pydsge*'
python3 -m pip show pydsge grgrlib econsieve emcwrap
python3 -m pip list | rg -n "pydsge|grgrlib|econsieve|emcwrap|..."
python3 static parser/calibration/line-68 diagnostic snippet
```

The first standard PyYAML parse attempt failed. This is not interpreted as a model failure because
the local file uses pydsge-style equation rows beginning with unquoted `~`, which standard PyYAML
interprets as YAML null syntax. A conservative static parser was then used only for line/block
inspection and calibration formula evaluation.

## Static Gate 0 Results

| diagnostic | result |
| --- | --- |
| static line/block parse | `PASS` |
| standard PyYAML parse | `FAIL_EXPECTED_FOR_PYDSGE_SYNTAX` |
| model equation count | `74` |
| constraint count | `1` |
| observable count | `11` |
| variable count | `75` |
| bank equation count by static token filter | `9` |
| calibration formulas evaluated | `58 of 58` |
| unresolved calibration formulas | none |

Key evaluated calibration values:

| symbol | value |
| --- | ---: |
| `QB` | `1.1210338967034474` |
| `BB_Y` | `0.788` |
| `KB_Y` | `2.2947658769981367` |
| `N_Y` | `1.5890702938002268` |
| `D_Y` | `1.5890702938002268` |
| `N_O` | `1.534905775409035` |
| `N_N` | `0.05416451839119185` |
| `omega` | `0.017113100318064414` |
| `asset_growth` | `1.02515335143963` |
| `OM` | `1.4488467655213344` |
| `NU_N` | `1.4488467655213344` |
| `NU_B` | `0.0028367744181112633` |
| `NU_K` | `0.011079938157625122` |
| `LAMB_K` | `0.9243600413738225` |
| `lamb_b` | `0.2366620536314954` |
| `MU` | `0.012132026219126126` |
| `NU_CBL` | `1.3367324072529754` |
| `R` | `1.00870634747542` |
| `RB` | `1.0106813474754202` |
| `RK` | `1.01642034747542` |
| `RCBL` | `0.9945548124020986` |
| `Y` | `0.22837800918817242` |
| `LEV` | `2.0` |
| `theta` | `0.95` |
| `gamma` | `1.004123` |
| `lamb_cbl` | `2.0` |
| `rho_cbl` | `0.5` |

Calibration identity residuals:

| identity | residual |
| --- | ---: |
| `N_Y - (KB_Y + QB*BB_Y)/LEV` | `0.0` |
| `D_Y - (KB_Y + QB*BB_Y)*(1 - 1/LEV)` | `0.0` |
| `N_N - (N_Y - N_O)` | `0.0` |
| `omega - N_N/(KB_Y/gamma + QB*BB_Y/gamma)` | `0.0` |
| `MU - NU_K/(LAMB_K - NU_K)` | `0.0` |

## Line-68 Diagnostic

Original YAML line 68:

```text
nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
```

Source-led diagnostic variant implied by BGS C.25/C.77:

```text
nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))
```

Static difference:

```text
original_minus_diagnostic =
omega/gamma * (KB_Y*(k-kb) + QB*BB_Y*(b-bb))
```

Evaluated coefficients:

| coefficient | value |
| --- | ---: |
| `omega/gamma` | `0.017042832718764944` |
| coefficient on `k-kb` | `0.03910931097040918` |
| coefficient on `b-bb` | `0.015055207420782677` |

Representative scenario differences:

| scenario | difference |
| --- | ---: |
| total equals bank holdings | `0.0` |
| total capital only | `0.03910931097040918` |
| bank capital only | `-0.03910931097040918` |
| total bonds only | `0.015055207420782675` |
| bank bonds only | `-0.015055207420782675` |
| mixed total-vs-bank | `0.030846061050791598` |

Interpretation:

```text
The candidate line-68 mismatch is not merely cosmetic under the static linearized expression. It is
zero only when total and bank holdings move identically. Because the YAML separately models total
assets, bank holdings, household holdings, and QE wedges, a future runtime plan must test original
line 68 against the bank-holdings diagnostic variant before any local claim relies on that row.
```

## Runtime Blocker

Gate 1 cannot start in the current environment:

```text
pydsge missing
grgrlib missing
econsieve missing
emcwrap missing
```

This is an environment blocker, not evidence against the BGS model. The BGS replication README
recommends installing pydsge, grgrlib, and econsieve from the `bgs_version` tags. The local
estimation script also imports `emcwrap`.

Previously recommended environment action, now deferred:

```text
create an isolated conda environment for BGS/pydsge, not the active `tfgpu` environment
install:
  pip install git+https://github.com/gboehl/pydsge.git@bgs_version
  pip install git+https://github.com/gboehl/grgrlib.git@bgs_version
  pip install git+https://github.com/gboehl/econsieve.git@bgs_version
  plus `emcwrap` if needed for estimation scripts, though bank-block parse/solve may not need it
```

Current next action:

```text
Run the historical predecessor/closest executable baseline plan first. Only after a
predecessor-derived BGS candidate model and explicit BGS delta contract exist should the pydsge
environment plan be revived.
```

## Decision Table

| decision | primary criterion status | veto status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| Gate 0 static preflight | `pass_as_static_audit_evidence_only` | no model veto; standard PyYAML parser is inappropriate | pydsge parser behavior still unknown | execute historical predecessor/closest executable baseline plan | no runtime validation |
| Long runtime ladder | `deferred` | predecessor baseline missing; pydsge stack also missing | package install/version compatibility remains later risk | do not install/debug pydsge until predecessor-derived candidate and delta contract exist | no OBC validation, no empirical claim |
| Line-68 issue | `material_static_difference` | not resolved | author-code intent and parser/runtime consequence | carry into controlled BGS delta contract after predecessor baseline | no code edit, no correction claim |

## Non-Claims

```text
NO_FULL_BGS_EXTENSION_DERIVATION_CLOSURE
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION
NO_LIKELIHOOD_POSTERIOR_MCMC_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
NO_THESIS_PROGRESS_CLAIM
NO_NEW_PDF_AUTHORIZED_BY_RUNTIME_PREFLIGHT_ONLY
```
