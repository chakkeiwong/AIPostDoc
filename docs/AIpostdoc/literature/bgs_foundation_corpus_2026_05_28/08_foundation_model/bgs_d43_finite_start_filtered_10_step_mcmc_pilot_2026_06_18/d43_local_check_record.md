# D43 Local Check Record

Date: 2026-06-18

## Command

```text
timeout 1800 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d43_finite_start_filtered_10_step_mcmc_pilot_2026_06_18/run/d43_finite_start_10step_mcmc.py
```

Exit code: `0`

## Artifact Checks

| check | status | evidence |
| --- | --- | --- |
| D43 plan exists | `PASS` | `docs/plans/bgs_d43_finite_start_filtered_10_step_mcmc_pilot_plan_2026_06_18.md` |
| runner exists | `PASS` | `run/d43_finite_start_10step_mcmc.py` |
| raw result JSON valid | `PASS` | `python3 -m json.tool run/d43_10step_mcmc_result.json` exited 0 |
| backend exists | `PASS` | `run/output/d43_10step_sampler.h5`, `3,386,360` bytes |
| compatibility report exists | `PASS` | `run/d43_compatibility_shim_report.tsv` |
| rejected-start table exists | `PASS` | `run/d43_rejected_start_table.tsv` |
| per-step log-prob table exists | `PASS` | `run/d43_step_logprob_summary.tsv` |
| HDF acceptance audit exists | `PASS` | `d43_hdf_acceptance_audit.md` |

## Evidence-Contract Checks

| criterion | status | evidence |
| --- | --- | --- |
| exact 10 steps | `PASS` | chain shape `10 x 108 x 54` |
| 108 finite starts | `PASS` | `finite_start_shape = [108, 54]` |
| rejected starts preserved | `PASS` | one `-inf` start in `run/d43_rejected_start_table.tsv` |
| backend readable | `PASS` | HDF group `mcmc` contains `chain`, `log_prob`, and `accepted` datasets |
| all stored log-probs finite | `PASS` | `1080 / 1080` finite |
| nonzero accepted moves | `PASS_AFTER_HDF_AUDIT` | `mcmc/accepted` sum is `180` |
| runtime under cap | `PASS` | wall time about `653.55` seconds under `timeout 1800` |
| source YAML/data/model edit avoided | `PASS` | runner reads source assets only; output written under D43 package |
| no longer sampler chained | `PASS` | no 20-step or longer run executed |

## Runner Issue And Repair

The initial D43 runner did not extract acceptance through the HDF dataset and
therefore left `accepted_sum` absent from the raw result JSON. This caused the
raw `contract_pass` boolean to be `false`.

Focused audit directly read:

```text
run/output/d43_10step_sampler.h5:mcmc/accepted
```

and found accepted dataset shape `108` with sum `180`. The runner was patched to
use `h5py` for future acceptance extraction. The completed backend and raw
result JSON were not modified.

## Non-Claim Checks

| forbidden claim/action | status |
| --- | --- |
| posterior validity or convergence claim | `NOT_CLAIMED` |
| parameter estimate claim | `NOT_CLAIMED` |
| counterfactual, IRF, or shock extraction | `NOT_RUN` |
| branch truth or final BGS model claim | `NOT_CLAIMED` |
| QE headline validation claim | `NOT_CLAIMED` |
| source YAML/data/model edit | `NOT_DONE` |

## Local Verdict

`PASS_WITH_LIMITS_D43_10_STEP_MECHANICS_PILOT_AFTER_HDF_ACCEPTANCE_AUDIT`
