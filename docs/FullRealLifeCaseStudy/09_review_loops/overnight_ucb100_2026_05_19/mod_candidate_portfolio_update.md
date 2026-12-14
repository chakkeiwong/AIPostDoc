# Diagnostic `.mod` Candidate Portfolio Update: Overnight UCB100

Date: 2026-05-19
Target class: `mod_candidate_promotion`

## Inventory

```text
branch_reports: 17
diagnostic_candidate_mod_files: 14
implementation_ready_mod_files: 0
```

## Leading Candidate Update

| Candidate | Current status | New UCB100 evidence | Promotion status |
| --- | --- | --- | --- |
| `bgs-branch-iter07-b` | lead broad diagnostic branch | steady-state badge specified as blocked by placeholder parameters and no admitted branch-specific steady state | diagnostic only |
| `bgs-branch-iter05-a` | financial/QE closure slice | not selected for new proof; remains useful reduced mechanism witness | diagnostic only |
| `bgs-branch-iter03-a` | banking sign/asset-base branch | supported by C.75/C.77/C.71/C.76 child evidence | diagnostic only |
| `bgs-branch-iter06-c` | real-side frontier branch | investment/Calvo/utilization child packets clarify proof debt | diagnostic only |
| `bgs-branch-iter09-obc-*` | OBC fixtures | typed contract and translation alternatives clarify product/max/placeholder roles | fixture only |

## Badge Ledger

| Badge | UCB100 status | Evidence | Claim limit | Next child |
| --- | --- | --- | --- | --- |
| parse | `pass/static` for many existing candidates | existing candidate files and branch reports | static diagnostic only | schema-backed parse audit |
| count | `pass/static` for `iter07-b` 75/75 | branch report | source count, not closure proof | equation-count schema |
| timing | `pass/static` for `iter07-b` | branch report and atlas | static timing only | Dynare incidence audit |
| residual | `blocked/unsupported` for lead branch | branch report: 73 ok, 2 unsupported | zero-placeholder diagnostic only | AR(2) residual support |
| steady_state | `blocked` | placeholder parameters and zero initvals not calibrated | no solve/determinacy claim | `CH-DYN-SS-01a` |
| determinacy | `blocked` | no admitted steady state or solution | no implementation readiness | `CH-DYN-DET-01` |
| OBC_runtime | `blocked` | typed OBC contract not runtime validated | no lower-bound runtime claim | `CH-OBC-RUNTIME-01` |
| data_contract | `blocked` | state-observable order and covariance not instantiated | no empirical likelihood claim | `CH-DATA-STATE-ORDER-01` |
| likelihood_readiness | `blocked` | no solved state-space/reference likelihood | no TFP/filter readiness | `CH-TFP-STATE-SPACE-01` |

## Decision

No candidate is promoted to `implementation_ready_candidate`. No new `.mod` file is required in
this run because the existing candidate portfolio is sufficient for diagnostic work and the current
frontier is badge execution, not branch proliferation.

