# BREAK-L64 Banker-SDF Timing Derivation Package

Date: 2026-06-07

Block ID:

```text
MS00C3G_BREAK_L64_BANKER_SDF_TIMING_DERIVATION
```

Parent package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/
```

## Purpose

Audit the source-static timing status of `BREAK-L64-001`, the BGS/YAML line-64 banker stochastic
discount factor row:

```text
omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
```

The preceding static diagnostic package left line 64 unresolved because C.75 is a linearized banker
SDF relation and the timing depends on deposit contracts, household SDF timing, and the BGS
linearization convention.

## Evidence Contract

| field | value |
| --- | --- |
| question | Does source timing certify, reject, or only make plausible YAML line 64's lagged `rd(-1)` deposit-rate term in the banker-SDF equation? |
| baseline/comparator | BGS C.24, C.34, C.37, C.75; GK2011/GK2013 bank-SDF ancestry; YAML lines 58, 60, 62, 64, 66 |
| primary criterion | classify YAML line 64 as source-consistent, source-inconsistent, or source-unresolved with explicit no-runtime certificate |
| veto diagnostics | any `.mod` generation, YAML edit, pydsge/Dynare run, singleton/corrected BGS claim, or thesis/PDF claim |
| explanatory diagnostics | GK predecessor timing support; adjacent YAML rows; printed C.75 sign/text hazard |
| non-claims | no executable model, no full BGS correction, no runtime validation, no posterior/empirical claim, no thesis progress |
| artifact location | this directory |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | passed: the derivation starts from BGS C.24/C.34/C.37/C.75 and uses GK only as predecessor support |
| proxy metric promoted | passed: this is source-timing evidence only, not runtime or correctness evidence |
| hidden assumption | explicit: linearized variables are deviations/log-deviations and the household Euler identity is used only for timing/sign of the deposit-rate contribution |
| stale context | passed: the current candidate-world and static diagnostic packages were read before execution |
| artifact mismatch | passed: the package answers the named line-64 timing question and does not create model code |

## Artifacts

| artifact | role |
| --- | --- |
| `source_timing_anchor_table.md` | exact source/code anchors for the timing derivation |
| `c24_c34_c37_c75_timing_derivation.md` | source-led derivation of the lagged deposit-rate term |
| `yaml_line64_timing_alignment.md` | alignment of the derived timing to YAML line 64 and adjacent rows |
| `timing_derivation_verdict.md` | decision table, non-claims, and next frontier |

## Review-Adjusted Package Verdict

Claude review round 01 rejected the first version because it overclaimed source consistency from a
hazardous C.75 witness. This package is therefore downgraded to an unresolved no-runtime timing
certificate:

```text
BREAK_L64_SOURCE_TIMING_AUDIT_PACKAGE_CREATED
YAML_LINE64_RD_LAG_PLAUSIBLE_FROM_C24_C34_C37_AND_YAML_CONTEXT
YAML_LINE64_RD_LAG_NOT_CERTIFIED_BY_C75
PRINTED_C75_SIGN_OR_TEXT_HAZARD_RECORDED
BREAK_L64_TIMING_REMAINS_UNRESOLVED_WITH_NO_RUNTIME_CERTIFICATE
NO_MODEL_FILE_CREATED
NO_RUNTIME_OR_THESIS_PROGRESS_AUTHORIZED
```
