# D48-A Close Record

Date: 2026-06-19

Work order ID: `BGS-D48A-ACTIVATED-QE-PYDSGE-PREFLIGHT-AFTER-D47`

Supervisor: Codex

Worker: Codex local bounded worker

## Verdict

```text
CLOSED_PASS_WITH_LIMITS_D48A_ACTIVATED_QE_PYDSGE_PREFLIGHT
```

## Objective Status

Achieved. D48-A created package-local activated-QE pydsge variants for L68-A
and L68-B, verified declared diffs after a fixable checker repair, loaded all
four benchmark/activated lanes, and collected finite likelihood smoke evidence.

## Artifact Manifest

| artifact | role | status |
| --- | --- | --- |
| `work_order.md` | D48-A continuation contract | present |
| `docs/plans/bgs_d48_policy_qe_cbl_validation_after_d47_plan_2026_06_19.md` | D48 plan/evidence contract | present |
| `run/d48a_activated_qe_pydsge_preflight.py` | bounded no-MCMC runner | present |
| `run/d48a_activated_qe_pydsge_preflight_result.json` | result manifest | accepted |
| `run/d48a_activated_qe_logprob_table.tsv` | likelihood smoke table | present |
| `d48a_declared_variant_diffs.md` | package-local diff evidence | present |
| `source_copy_hash_audit.tsv` | source/local hash audit | present |
| `node_cards/node_d48a_001_declared_diff_order_checker.md` | checker repair node card | accepted |
| `d48a_result.md` | readable result | present |
| `d48a_close_record.md` | close record | present |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| accept activated-QE pydsge setup/loglike preflight | PASS_WITH_LIMITS | PASS: source hashes unchanged, declared diffs only, setup contract matches, 64 common finite starts found, no MCMC | no activated pydsge runtime yet; no posterior/counterfactual/headline validation | D48B activated-QE pydsge bounded runtime protocol | no benchmark endogenous QE validation, no QE transmission validation, no posterior/convergence/counterfactual, no pydsge-Dynare equivalence, no branch truth, no final BGS model |

## Key Diagnostics

| diagnostic | value |
| --- | --- |
| contract pass | true |
| source YAML unchanged | true |
| source data unchanged | true |
| setup dimensions | 54 for all four lanes |
| observables | 11 for all four lanes |
| activation contract | benchmark lanes `0.0/0.0`; activated lanes `0.5/0.5` |
| common finite starts | 64 after 83 attempts |
| D48A-NODE-001 | `EXPAND_NOW`; checker repaired and rerun |
| wall time for accepted rerun | 209.163519 seconds |

## Boundary And Non-Claim Check

| item | status |
| --- | --- |
| source/model edits avoided | PASS |
| external disclosure avoided | PASS |
| no MCMC/posterior/counterfactual | PASS |
| activated variants labeled non-benchmark | PASS |
| no branch truth/final-model claim | PASS |

## Exact Next Frontier

```text
BGS_D48B_ACTIVATED_QE_PYDSGE_BOUNDED_RUNTIME_PROTOCOL
```

D48B should be planned before runtime and should not exceed a 3-step or 5-step
mechanics pilot unless separately authorized.
