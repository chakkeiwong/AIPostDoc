# DATA-SG300-165: Observable Name-Index Boundary

Date: 2026-05-20
Operation id: `OP-165`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

What can an observable-index check certify, and what must remain blocked?

## Boundary

The local pydsge documentation states that `DSGE.oix(observables)` returns indices for a list of
observables (`pydsge_modules.html:843-846`). This can support a name-order consistency check once
the YAML observable list and data columns are known.

It cannot certify:

- solved-state ordering;
- helper expansion into state variables;
- lead/expectation handling;
- measurement covariance;
- likelihood readiness.

## BGS Observable Order

The YAML observable block (`bgs_rnk_exo.yaml:146-157`) lists:

`GDP`, `Cons`, `Inv`, `Lab`, `Infl`, `Wage`, `FFR`, `CB_Bonds_10Y`, `CBL`, `CB_Loans`,
`GZSpread`.

## Claim Delta

The data chapter can include a finite name-order gate:

```text
YAML observable names -> final CSV columns -> pydsge oix name indices
```

but that gate is explicitly below production observation-matrix readiness.

## Next Test

After source-code execution becomes allowed, call `oix` on the eleven YAML names and compare against
the intended diagnostic order. That test should be a name-index badge only.
