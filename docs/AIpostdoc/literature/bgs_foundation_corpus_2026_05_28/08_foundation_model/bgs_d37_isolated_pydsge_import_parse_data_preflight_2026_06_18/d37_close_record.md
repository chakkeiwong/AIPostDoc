# D37 Close Record

Date: 2026-06-18

## Close Status

`CLOSED_PASS_WITH_LIMITS_D37_PYDSGE_PY38_PARSE_AND_DATA_PREFLIGHT`

## What Changed

- Patched the D37 plan to add a historical Python 3.8 compatibility comparator.
- Installed BGS-tagged `pydsge`, `grgrlib`, and `econsieve` into isolated env
  `bgs-pydsge-py38`.
- Added tagged D37 output support so Python 3.10 and Python 3.8 evidence are
  preserved side by side.
- Added local in-process compatibility adapters for old pydsge/grgrlib/emcwrap
  API drift.
- Added explicit date correction for the BGS CSV and bounded `mod.load_data`
  preflight.

## Scientific Boundary

The pass is local to import/parse/data/load-data readiness. It does not certify
BGS correctness, branch truth, posterior replication, counterfactuals, or any
headline QE claim.

## Required Next Step

Patch and execute:

```text
BGS_D38_BOUNDED_PYDSGE_PRE_MCMC_SETUP_GATE
```

Use only `bgs-pydsge-py38` by default. Do not spend further effort on the Python
3.10 parser failure unless D38 later shows that the historical env is also
blocked.
