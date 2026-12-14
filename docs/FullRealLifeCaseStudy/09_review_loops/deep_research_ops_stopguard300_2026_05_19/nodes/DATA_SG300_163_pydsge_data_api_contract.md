# DATA-SG300-163: pydsge Data API Contract

Date: 2026-05-20
Operation id: `OP-163`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data, measurement, and likelihood boundary
Review target: `chapter_package`

## Research Question

What does the local pydsge documentation imply about the boundary between data loading and
observation-function readiness?

## Source Witnesses

| Object | Local witness | Contract implication |
| --- | --- | --- |
| `DSGE.get_data(df,start,end)` | `pydsge_modules.html:592-604` | reads a `pandas.DataFrame` using YAML observables and optional sample bounds |
| `DSGE.load_data(df,start,end)` | `pydsge_modules.html:714-724` | same documented load-and-prepare role |
| `DSGE.o_func(state,covs,pars)` | `pydsge_modules.html:818-827` | maps state arrays to observables and optionally intervals |
| `DSGE.obs(state,covs,pars)` | `pydsge_modules.html:830-841` | observation extraction from state representation |
| `DSGE.oix(observables)` | `pydsge_modules.html:843-846` | maps observable names to indices |

## Contract

`get_data` and `load_data` are data-frame readers/preparers; they do not by themselves establish a
production observation matrix. A production observation matrix requires at least:

- a solved-state vector and ordering;
- an observation function mapping solved states/helpers/lags/leads to YAML observables;
- covariance semantics for the optional interval path;
- a likelihood/filter context.

## Claim Delta

The data chapter can cite a concrete API distinction: local CSV/YAML agreement supports diagnostic
data loading, while observation-function and likelihood readiness remain blocked until solved-state
and observation-function evidence exist.

## Forbidden Claims

- Do not claim production observation matrix readiness from `get_data` or `load_data`.
- Do not claim likelihood readiness from the existence of YAML observables.
- Do not claim covariance readiness from YAML shock covariance rows alone.
