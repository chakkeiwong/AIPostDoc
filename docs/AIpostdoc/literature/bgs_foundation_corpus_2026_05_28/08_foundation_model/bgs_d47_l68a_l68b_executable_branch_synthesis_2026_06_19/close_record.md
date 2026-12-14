# D47 Close Record

Date: 2026-06-19

Work order ID: `BGS-D47-L68A-L68B-EXECUTABLE-BRANCH-SYNTHESIS`

Supervisor: Codex

Worker: Codex local bounded worker

## Verdict

```text
CLOSED_PASS_WITH_LIMITS_D47_MATCHED_L68_PYDSGE_COMPARATOR
```

## Objective Status

Achieved within scope. D47 created a package-local matched L68-A/L68-B pydsge
comparator and ran bounded setup/common-start/5-step branch diagnostics. D47
does not finalize the BGS model.

## Artifact Manifest

| artifact | role | status |
| --- | --- | --- |
| `work_order.md` | supervised worker contract | present |
| `docs/plans/bgs_d47_l68a_l68b_executable_branch_synthesis_plan_2026_06_19.md` | D47 plan/evidence contract | present |
| `local_inputs/bgs_rnk_exo_l68b_official_copy.yaml` | package-local L68-B comparator copy | present |
| `local_inputs/bgs_rnk_exo_l68a_variant.yaml` | package-local L68-A variant | present |
| `local_inputs/BGS_est_data_copy.csv` | package-local data copy | present |
| `source_copy_hash_audit.tsv` | source/local hash audit | present |
| `l68a_variant_diff.md` | exact one-row YAML variant diff | present |
| `run/d47_matched_l68_comparator.py` | bounded runner | present |
| `run/d47_matched_l68_comparator_result.json` | result manifest | accepted |
| `run/d47_common_start_logprob_table.tsv` | common finite-start log-prob table | present |
| `run/d47_rejected_common_start_table.tsv` | rejected common-start table | present |
| `run/d47_branch_backend_summary.tsv` | branch backend summary | accepted |
| `run/output/d47_l68a_5step_sampler.h5` | L68-A backend | accepted |
| `run/output/d47_l68b_5step_sampler.h5` | L68-B backend | accepted |
| `branch_synthesis.md` | evidence synthesis | present |
| `supervisor_review.md` | supervisor review | present |
| `senior_pi_readout.md` | senior PI readout | present |
| `close_record.md` | close record | present |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| accept matched L68-A/L68-B pydsge mechanics comparison | PASS | PASS: source hashes unchanged; one-row variant; common starts; finite backends; nonzero accepts | source authority still cannot demote L68-B; branch truth remains unresolved | D48 policy/QE/CBL validation contract after D47 | no final BGS model, branch truth, posterior validity, convergence, pydsge-Dynare equivalence, policy/QE/CBL validation, shock/counterfactual/headline claim |

## Key Diagnostics

| diagnostic | value |
| --- | --- |
| contract pass | true |
| common finite starts | 108 after 133 attempts |
| rejected common starts | 25 |
| source YAML unchanged | true |
| source data unchanged | true |
| L68-A chain shape | `5 x 108 x 54` |
| L68-B chain shape | `5 x 108 x 54` |
| L68-A finite log-probs | `540 / 540` |
| L68-B finite log-probs | `540 / 540` |
| L68-A accepted moves | 95 |
| L68-B accepted moves | 93 |
| L68-A runtime | 274.098023 seconds |
| L68-B runtime | 273.856252 seconds |
| wall time | 745.773505 seconds |

## Boundary And Non-Claim Check

| item | status |
| --- | --- |
| source/model edits avoided | PASS |
| external disclosure avoided | PASS |
| bounded runtime respected | PASS |
| branch truth/final-model claims avoided | PASS |
| L68-B retained as comparator | PASS |
| no posterior/convergence claim | PASS |

## Exact Next Frontier

```text
BGS_D48_POLICY_QE_CBL_VALIDATION_CONTRACT_AFTER_D47_MATCHED_L68_COMPARATOR
```

D48 should not begin as runtime. It should first define the policy/QE/CBL
validation target, expected signs/variables, shock paths, measurement anchors,
and veto diagnostics.
