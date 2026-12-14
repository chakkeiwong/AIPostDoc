# D44 Local Check Record

Date: 2026-06-19

## Plan Check

| check | status | evidence |
| --- | --- | --- |
| D44 plan exists | `PASS` | `docs/plans/bgs_d44_pydsge_executable_semantics_audit_plan_2026_06_19.md` |
| evidence contract present | `PASS` | plan includes question, baseline, primary criterion, vetoes, non-claims, artifact |
| skeptical plan audit present | `PASS` | plan audit passes with YAML-as-witness limits |
| no new runtime planned | `PASS` | plan forbids MCMC/posterior/counterfactual/runtime |

## Artifact Check

| artifact | status |
| --- | --- |
| `pydsge_executable_semantics_audit.md` | `PASS` |
| `yaml_anchor_semantics_table.tsv` | `PASS` |
| `branch_world_implication_table.tsv` | `PASS` |
| `author_script_divergence_table.tsv` | `PASS` |
| `d44_local_check_record.md` | `PASS` |

## Coverage Check

| required scope | status | evidence |
| --- | --- | --- |
| macro/SW backbone | `PASS` | `YAML-SW-001`, `YAML-HH-001`, `YAML-FLEX-001` |
| bank block | `PASS` | `YAML-BANK-001` |
| L64 | `PASS` | `YAML-L64-001`; branch table |
| L68 | `PASS` | `YAML-L68-001`; branch table |
| EQ8 | `PASS` | `YAML-SW-001`, `YAML-FLEX-001`; branch table |
| OBC/ZLB | `PASS` | `YAML-OBC-001`; branch table |
| QE/CBL | `PASS` | `YAML-QE-001`, `YAML-SHOCK-001`; branch table |
| observables/data | `PASS` | `YAML-OBS-001`; author-script divergence table |
| priors/sampler boundary | `PASS` | `YAML-PRIOR-001`; author-script divergence table |
| D43 claim ladder | `PASS` | main audit report |

## No-Run And Non-Claim Check

| forbidden item | status |
| --- | --- |
| new MCMC/posterior/counterfactual runtime | `NOT_RUN` |
| source YAML/data/model edit | `NOT_DONE` |
| branch truth claim | `NOT_CLAIMED` |
| final BGS model claim | `NOT_CLAIMED` |
| D43 treated as posterior validity | `NOT_CLAIMED` |
| YAML treated as oracle | `NOT_CLAIMED` |

## Local Verdict

`PASS_WITH_LIMITS_D44_PYDSGE_EXECUTABLE_SEMANTICS_AUDIT`

The audit answers what D43 sampled at the row/branch level and identifies a
material semantic mismatch: D43's official pydsge YAML lane uses L68-B, while the
current planning-leading Dynare candidate uses L68-A.
