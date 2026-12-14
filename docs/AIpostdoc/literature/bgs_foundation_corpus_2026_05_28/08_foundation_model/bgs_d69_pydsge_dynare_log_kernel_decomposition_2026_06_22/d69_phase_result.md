# D69 Pydsge-Dynare Log-Kernel Decomposition Result

Date: 2026-06-22

Plan:
`docs/plans/bgs_d69_pydsge_dynare_log_kernel_decomposition_plan_2026_06_22.md`

## Verdict

```text
D69_LOG_KERNEL_DECOMPOSITION_COMPLETE_GAP_CLASSIFIED_NOT_EQUIVALENCE
D69_DATA_WINDOW_OR_FILTER_SAMPLE_MISMATCH_LIKELY_PRIMARY_BLOCKER
D69_NO_PYDSGE_DYNARE_EQUIVALENCE_CLAIM
```

D69 decomposed the pydsge objective components at the projected Dynare modes
for D63 and D64. The parameter projections are complete, all pydsge components
are finite, and Dynare objective witnesses are present. The remaining
cross-implementation mismatch is not yet interpretable as a model-equation
gap, because the pydsge and Dynare effective estimation samples differ.

## Component Evidence

| component | D63 | D64 |
| --- | ---: | ---: |
| pydsge dimensions | 43 | 43 |
| projection complete | yes | yes |
| pydsge loaded data rows | 186 | 186 |
| pydsge source data rows | 187 | 187 |
| Dynare data rows | 187 | 187 |
| Dynare `nobs` | 187 | 187 |
| Dynare `lik_init` | 2 | 2 |
| Dynare `prefilter` | 0 | 0 |
| pydsge `lprior` | -35.799287838597486 | -44.776281097602435 |
| pydsge `llike` | -1669.7754525102516 | -1397.7226371539152 |
| pydsge `lprob` | -1705.5747403488492 | -1442.4989182515176 |
| Dynare MH `logpo2` max | -1354.700353071093 | -1138.6772448908148 |
| absolute `lprob` gap | 350.8743872777561 | 303.8216733607028 |
| classification | data-window/filter mismatch likely primary blocker | data-window/filter mismatch likely primary blocker |

## Interpretation

The pydsge and Dynare log kernels are being compared at the same projected
43-dimensional mode vectors, but the pydsge setup reports 186 loaded
observations while the Dynare estimation commands use `first_obs=1, nobs=187`.
That mismatch is upstream of any serious equivalence claim.

The size of the log-kernel gaps is large:

- D63: pydsge `lprob` is about 350.87 below the Dynare MH `logpo2` maximum.
- D64: pydsge `lprob` is about 303.82 below the Dynare MH `logpo2` maximum.

But these gaps should not be read as a structural model mismatch until D70
aligns or explains the effective sample/filter contract.

## What D69 Closed

D69 closes the question "can we decompose components at all?" The answer is
yes:

- pydsge `lprior`, `llike`, and `lprob` are finite for both candidates;
- projected Dynare-mode parameter vectors map completely to pydsge prior names;
- Dynare mode/MH-mode/chain objective witnesses are present and finite;
- per-parameter pydsge prior log-density rows are preserved.

## Remaining Blocker

```text
BGS_D70_DATA_WINDOW_FILTER_ALIGNMENT_REPAIR
```

D70 should determine whether the 186-vs-187 effective observation mismatch is
caused by pydsge `load_data(start='1973Q1', end='2019Q4')`, the ELB-adjusted
data transformation, Dynare `first_obs/nobs`, `lik_init=2`, missing initial
filter observations, or another filter/data-window convention.

Only after D70 can the remaining log-kernel gap be assigned to prior-density
translation, observation covariance/filter settings, or model implementation.

## Nonclaims

```text
No source YAML/data/model edit.
No MCMC.
No posterior validity.
No convergence.
No pydsge-Dynare equivalence.
No final BGS truth.
No shock extraction.
No counterfactual readiness.
```

