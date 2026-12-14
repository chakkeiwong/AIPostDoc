# D43 HDF Acceptance Audit

Date: 2026-06-18

## Why This Audit Exists

The D43 runner completed and read chain/log-probability diagnostics correctly,
but its first acceptance extractor was too narrow for the emcee HDF backend and
therefore left `accepted_sum` absent from `d43_10step_mcmc_result.json`. The
raw JSON consequently reports `contract_pass: false` even though the sampler run
itself completed and the HDF backend contains the required acceptance dataset.

This focused post-run audit reads the HDF backend directly. It does not rerun
MCMC, edit source YAML/data/model files, change sampler output, or create new
scientific evidence beyond backend inspection.

## Backend Readout

| diagnostic | value |
| --- | --- |
| backend path | `run/output/d43_10step_sampler.h5` |
| chain shape | `10 x 108 x 54` |
| log-prob shape | `10 x 108` |
| finite log-prob entries | `1080 / 1080` |
| all log-probs finite | `true` |
| accepted dataset shape | `108` |
| accepted move count | `180` |
| accepted move fraction over step-walker cells | `0.16666666666666666` |
| accepted min per walker | `0` |
| accepted max per walker | `5` |

## Verdict

`D43_HDF_ACCEPTANCE_AUDIT_PASS`

The D43 evidence contract is satisfied after direct HDF inspection:

- readable backend;
- chain shape `10 x 108 x 54`;
- log-prob shape `10 x 108`;
- all `1080` stored log-probability entries finite;
- nonzero accepted moves, with `180` accepted moves recorded.

## Runner Repair

The D43 runner was patched after the completed run to read
`mcmc/accepted` directly through `h5py` for any future rerun. The completed
backend was not modified.

## Non-Claims

This audit does not establish posterior validity, convergence, parameter
estimates, branch truth, final BGS model status, pydsge scientific validation,
Dynare alignment, counterfactual replication, shock extraction, or headline QE
claims.
