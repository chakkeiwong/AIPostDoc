# BGS pydsge Bank-Block Runtime Validation Plan

Date: 2026-06-07

Status:

```text
DEFERRED_BY_HISTORICAL_FORENSIC_PREDECESSOR_GATE
DO_NOT_EXECUTE_PYDSGE_RUNTIME_LADDER_UNTIL_PREDECESSOR_BASELINE_MODEL_EXISTS
```

Superseding plan:

```text
docs/plans/bgs_historical_predecessor_baseline_and_mod_selection_plan_2026_06_07.md
```

Workspace:

```text
/home/chakwong/python/DynareMCP
```

## Objective

This plan was created as a bank-block runtime validation plan after the source-led scaling bundle.
After the user's 2026-06-07 correction, it is no longer the active frontier. The correct academic
sequence is historical/predecessor forensics, closest executable baseline selection, predecessor
derivation, and only then controlled BGS deltas and runtime diagnostics.

The pydsge bank-block runtime ladder may be revived only after a predecessor-derived candidate BGS
model and explicit BGS delta contract exist. Until then, pydsge installation/debugging would answer
an environment/parser question before the project has a trustworthy candidate model.

## Skeptical Pre-Run Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | material flaw found: original local BGS YAML is an audit witness, not the correct conceptual baseline before predecessor forensics |
| proxy metrics | successful import/parse does not imply correct economics; residual and diagnostic comparisons decide |
| missing stop condition | stop before long solve/estimation if pydsge is missing, YAML parse fails, calibration fails, or bank-block residuals are uninterpretable |
| unfair comparison | compare original YAML with one diagnostic line-68 variant only; do not tune many variants |
| hidden assumptions | pydsge parser scaling for `cbl` and total-vs-bank holdings in line 68 are open questions |
| stale context | source-led bank scaling bundle records C.71/C.76/C.77 and the line-68 mismatch |
| environment mismatch | active environment lacks `pydsge`, `grgrlib`, `econsieve`, and `emcwrap`; use isolated environment if installation is authorized |
| artifacts answer question | runtime artifacts would not answer the current scholarly question because no predecessor-derived BGS candidate model exists |

Skeptical audit verdict:

```text
MATERIAL_PLAN_FLAW_FOUND_WRONG_BASELINE_LAYER
PYDSGE_RUNTIME_DEBUGGING_PREMATURE
HISTORICAL_FORENSIC_PREDECESSOR_GATE_REQUIRED_FIRST
```

## Evidence Contract

Inactive historical contract. This contract records what the runtime plan would have tested if it
were still the active frontier. It is not active until
`bgs_historical_predecessor_baseline_and_mod_selection_plan_2026_06_07.md` produces a
predecessor-derived candidate model and BGS delta contract.

| field | value |
| --- | --- |
| question | Inactive: does the BGS YAML bank block pass static calibration/parser/runtime preflight, and does line 68's total `k/b` versus bank `kb/bb` choice matter? |
| baseline | inactive runtime baseline: original BGS YAML; current conceptual baseline remains undecided pending predecessor forensics |
| comparator | inactive diagnostic copy with YAML line 68 using `kb(-1)` and `bb(-1)` in the new-bankers law |
| primary criterion | not active; runtime criterion may be restated only after predecessor-derived candidate and delta contract exist |
| veto diagnostics | immediate veto: predecessor lineage and closest executable baseline missing; later runtime vetoes would include missing pydsge environment, parse failure, calibration failure, line-68 materiality, or `cbl` ambiguity |
| explanatory diagnostics | evaluated calibration ratios, symbolic/static residuals, import/package versions, parser logs, timing or variable lists |
| not concluded even if pass | no corrected BGS model, posterior, likelihood, MCMC, counterfactual, empirical QE sign, ZLB/OBC policy validation, or thesis progress |
| artifact preserving result | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md` |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| original YAML as inactive runtime witness | BGS replication package | preserves author/code evidence for later audit | source-code mismatch or parser convention could masquerade as model structure | predecessor-lineage matrix before runtime | audit witness |
| one line-68 diagnostic variant | scaling bundle | isolates the candidate C.77 mismatch if runtime is later revived | variant may not be parser-equivalent | compare residuals/parse logs after baseline gate | deferred hypothesis |
| isolated environment | active `tfgpu` lacks pydsge and is fragile | would avoid contaminating TensorFlow/GPU env if runtime is later authorized | install may fail or distract before model exists | do not install until predecessor gate passes | deferred reviewed default |
| cheap preflight before long run | repo research policy | would prevent hours of uninterpretable runtime | preflight too weak to catch solve issue and premature without model baseline | predecessor-baseline gate first | deferred reviewed default |
| no posterior/MCMC | evidence contract | bank-block runtime validation does not need estimation | no empirical claim possible | non-claim labels | boundary |

## Execution Ladder

### Gate 0: Current Environment And Static Preflight

Deferred. If revived later, run in the existing environment:

```text
python3 -c import checks for pydsge/grgrlib/econsieve/emcwrap
parse YAML with PyYAML
evaluate calibration `parafunc` formulas needed by bank block
compute symbolic line-68 original-vs-diagnostic difference under representative perturbations
```

Pass condition:

```text
YAML parses; required calibration ratios evaluate; pydsge missing is recorded as environment blocker,
not as model failure.
```

### Gate 1: Isolated pydsge Environment

Deferred. Only if predecessor-baseline gates pass and installation is approved or an existing pydsge
environment is found:

```text
create isolated env outside `tfgpu`
install BGS-recommended packages: pydsge, grgrlib, econsieve at `bgs_version`
record package versions and import paths
```

Pass condition:

```text
DSGE.read is importable and can attempt to parse the original YAML.
```

### Gate 2: Parser And Calibration Runtime Preflight

Deferred. If revived later, run:

```text
DSGE.read(original_yaml)
DSGE.read(line68_diagnostic_yaml)
extract/evaluate bank calibration parameters if pydsge exposes them
record parser errors, warnings, variable/equation lists, and constrained-rate metadata
```

Pass condition:

```text
Both original and diagnostic variant parse, or the parse failure is specific and actionable.
```

### Gate 3: Bank-Block Residual / Cheap Solution Diagnostics

Deferred. If revived later, run only if Gate 2 passes:

```text
zero-shock steady/baseline residual diagnostic for bank equations if available
cheap solve/prep diagnostic without posterior sampling
compare original versus line-68 diagnostic variant logs and residuals
```

Pass condition:

```text
No unexplained bank residual failure; line-68 variant either immaterial under parser semantics or
material enough to block the original YAML for local claims pending source/code authority.
```

### Gate 4: Long Runtime Ladder

Deferred. If revived later, run only if Gates 0-3 pass:

```text
bounded runtime smoke under original and diagnostic variant
time limit and manifest required
no MCMC, posterior, counterfactual, shock decomposition, or empirical claim
```

Pass condition:

```text
runtime completes within budget and produces logs that answer the bank-block parser/scaling question.
```

## Stop Conditions

Stop and record a blocked result if:

- historical predecessor lineage and closest executable baseline selection have not passed;
- no predecessor-derived candidate BGS model and explicit BGS delta contract exist;
- no pydsge environment is available and installation is not approved;
- package installation fails;
- YAML parse fails before bank-block diagnostics;
- pydsge APIs cannot expose any residual/solve diagnostic relevant to the bank-block question;
- line-68 or `cbl` scaling ambiguity prevents interpretation.

## Result Note Requirements

The result note must include:

- git status for touched files;
- command manifest;
- environment manifest;
- package versions or missing-package report;
- static calibration values;
- original-versus-line-68 diagnostic;
- decision table;
- explicit non-claims.

## Non-Claims

```text
NO_FULL_BGS_EXTENSION_DERIVATION_CLOSURE
NO_OBC_OR_PYDSGE_RUNTIME_VALIDATION_UNTIL_GATE_PASSES
NO_LIKELIHOOD_POSTERIOR_MCMC_COUNTERFACTUAL_OR_EMPIRICAL_VALIDATION
NO_THESIS_PROGRESS_CLAIM
NO_NEW_PDF_AUTHORIZED_BY_RUNTIME_PREFLIGHT_ONLY
NO_RUNTIME_DEBUGGING_BEFORE_PREDECESSOR_BASELINE_MODEL
```

## Plan Verdict

```text
PYDSGE_RUNTIME_GATE_DEFERRED_PENDING_PREDECESSOR_BASELINE_MODEL
HISTORICAL_FORENSIC_PREDECESSOR_GATE_ACTIVE
NO_SINGLETON_BGS_MODEL_YET_PORTFOLIO_CONSOLIDATION_REQUIRED
ACTIVE_ENVIRONMENT_PYDSGE_MISSING_AT_PLAN_TIME
```
