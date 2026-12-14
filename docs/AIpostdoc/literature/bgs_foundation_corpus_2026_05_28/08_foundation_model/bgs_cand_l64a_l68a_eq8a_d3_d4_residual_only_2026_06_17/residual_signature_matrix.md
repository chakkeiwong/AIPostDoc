# Residual Signature Matrix

Date: 2026-06-17

Source table:

```text
run/residual_signature_matrix.tsv
```

| run id | nonzero count | max absolute residual | signature |
| --- | ---: | ---: | --- |
| `zero` | 0 | 0 | all zero |
| `probe_l64` | 10 | 0.015165 | rate/banker rows: household capital/bond holdings, deposit funding, shadow values, L64-A banker SDF, old-bank net worth, excess returns |
| `probe_l68` | 5 | 0.02 | effective capital, EQ8 capital accumulation, government budget constraint, capital and bond market clearing |
| `probe_eq8` | 5 | 0.01 | investment Euler, sticky/flex EQ8 capital accumulation, flex investment Euler, investment shock |
| `probe_guard` | 8 | 0.1001 | bank incentive liquidity, old-bank net worth, capital/bond market clearing, QE GDP transforms, CBL process, aggregate QE identity |

## Interpretation

The D4 probes behave like targeted static residual signatures. They are useful for later runtime
debugging because the perturbed rows concentrate in the expected broad families:

```text
L64/rate/banker rows
L68/asset-market-clearing rows
EQ8/investment-capital-law rows
CBL/QE/guard rows
```

They do not rank candidates, demote retained alternatives, or prove the candidate is correct.

