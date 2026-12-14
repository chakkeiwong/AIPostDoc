# Senior PI Readout: D67

Date: 2026-06-22

D67 answers the matching question for the current D63/D64 candidate families:

```text
The observable/data contract matches pydsge, but pydsge-Dynare likelihood
equivalence is still not certified.
```

Good news:

- D63 and D64 both use the same 11 observables as the pydsge YAML.
- D63/D64 data copies and the pydsge data copy each have 187 rows.
- D63/D64 both have finite/PD Dynare mode artifacts and bounded mechanics.
- D63/D64 include a D56F-style dynamic-parafunc bridge, which mitigates the old
  concern that derived parameters were static pre-estimation assignments.

Remaining hard boundary:

- D63 and D64 are 43-estimated-row restricted Dynare surfaces, while the pydsge
  YAML has 54 prior rows.
- No pydsge likelihood/filter parity diagnostic has been run for D63/D64.
- Active `lamb_cbl` is still blocked and fixed in both candidate families.

The next non-PI technical step is a bounded pydsge setup/loglike parity
preflight for package-local D63/D64-style YAML copies, if feasible. No MCMC or
counterfactuals should be run.

