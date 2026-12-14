# Senior PI Readout: D82

Date: 2026-06-23

Short answer: not ready for economic interpretation.

D82 tried the requested fair comparison between `lambda_CBL=0` and
`lambda_CBL=0.149`. The comparison failed at the first real gate because the
zero candidate is not currently runnable under the same restricted D75-D
infrastructure.

What we learned:

| point | evidence |
| --- | --- |
| `lambda_CBL=0` current-code zero is blocked | parser passes, Dynare return `-11`, no mode file; warm-start replay also no `results.mat` |
| `lambda_CBL=0.149` remains the current runnable restricted candidate | 45-parameter finite/PD mode/covariance, Cholesky pass |
| `0.149` posterior is not converged | MH400 mechanics finite, but split R-hat max `4.1873` |
| paper-zero is not the same as code-zero | `NU_CBL` still contains `OM*R` when `lamb_cbl=0` |

Recommended next step:

Create a D83 source/code repair node for the paper-zero-effect interpretation:
derive the CBL coefficient, decide whether zero-effect requires setting only
`lamb_cbl=0` or also changing/zeroing `NU_CBL`, and only then build a new
package-local candidate. Do not run shock/counterfactual or economic analysis
yet.

Main report:

`final_report_d82.md`
