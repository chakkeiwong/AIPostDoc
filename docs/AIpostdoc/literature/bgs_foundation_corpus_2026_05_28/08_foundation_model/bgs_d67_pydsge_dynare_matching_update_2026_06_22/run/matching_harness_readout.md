# D67 Matching Harness Readout

Date: 2026-06-22

## Verdict

```text
D67_METADATA_MATCHING_PASS_WITH_EQUIVALENCE_NONCERTIFICATE
```

D67 updates the D56D matching harness for the current D63 and D64 finite-family
candidate code artifacts. Both candidates preserve the pydsge observable/data
contract at the name/column/row-count level, and both contain the D56F-style
dynamic-parafunc bridge in the Dynare model equations. However, neither
candidate certifies pydsge-Dynare likelihood or posterior equivalence.

## Core Diagnostics

| item | D63 | D64 |
| --- | --- | --- |
| estimated row count | 43 | 43 |
| pydsge YAML prior count | 54 | 54 |
| all observables/data columns matched | True | True |
| candidate data rows | 187 | 187 |
| pydsge data rows | 187 | 187 |
| finite mode vector | 43/43 | 43/43 |
| finite Hessian/covariance | 1849/1849 | 1849/1849 |
| Cholesky check | pass | pass |
| dynamic-parafunc bridge present | True | True |

## Interpretation

D67 improves the D66 mapping status from `PARTIAL` to a precise
metadata-level pass with an equivalence non-certificate:

- D63 and D64 use the same 11 observable names as the pydsge YAML.
- D63 and D64 data copies each have the matched observable columns and 187 rows.
- D63 and D64 include D56F-style `DYN_*` model-local derived quantities, so the
  old D56D parafunc concern is partially mitigated on the Dynare candidate side.
- D63 and D64 are restricted candidate families with 43 estimated rows, while
  the pydsge YAML prior surface has 54 prior rows.
- No pydsge likelihood/filter parity run has been performed for these
  restricted surfaces.

## Preserved Nonclaims

```text
No pydsge-Dynare likelihood/posterior equivalence.
No posterior validity.
No convergence.
No final BGS truth.
No shock extraction or counterfactual readiness.
```
