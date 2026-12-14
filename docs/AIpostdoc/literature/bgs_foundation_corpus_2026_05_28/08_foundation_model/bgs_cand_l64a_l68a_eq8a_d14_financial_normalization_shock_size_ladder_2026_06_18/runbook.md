# D14 Runbook

Date: 2026-06-18

## Objective

Use existing D10/D11 saved Dynare OccBin results to classify the financial
normalization and shock-size behavior behind D12/D13, without running new
solvers or editing model/source files.

## Commands Executed

```bash
octave --quiet --eval "<extract D10 financial normalization ladder>"
octave --quiet --eval "<extract D11 horizon-32 financial normalization ladder>"
```

Both commands used `M_.endo_names` to find variables by name in
`oo_.occbin.simul.piecewise`.

## Generated Tables

```text
run/d10_financial_normalization_ladder.tsv
run/d11_h32_financial_normalization_ladder.tsv
```

## Extraction Warnings

Octave emitted Dynare saved-object class warnings for `dates` and `dseries`.
The target arrays were present and extracted.

## No New Runtime

D14 did not run `dynare`, `occbin_solver`, pydsge, simulation, estimation, or
model diagnostics. It only loaded existing saved `.mat` outputs from D10/D11.

