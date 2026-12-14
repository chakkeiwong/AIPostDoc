# BGS D128 Final Restricted Package Validation Plan

Date: 2026-06-27

## Objective

D128 validates that the D127 final restricted report is backed by actual
package-local code, posterior, and rendered-report artifacts. It does not change
the model, run new MCMC, or alter the D127 claim class.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do the D127 final restricted report references resolve to real code/posterior/report artifacts with the stated machine-readable evidence? |
| baseline | D127 final restricted report and W55 next endpoint choice record. |
| primary criterion | All required code/report/posterior artifacts exist; D125 HDF backends have `iteration=8192`, finite log probabilities, 64 walkers, 45 dimensions; D125 comparison JSON reports restricted gate pass. |
| veto | missing artifacts, HDF iteration mismatch, nonfinite log probabilities, wrong dimension, comparison verdict not pass, or readable PDF missing. |
| not concluded | No active `lamb_cbl` repair, no full-54 model, no strong convergence, no shock/counterfactual readiness, no unique BGS truth. |
| artifact | D128 validation script, JSON/TSV outputs, validation report, and master-program row. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| artifact-only progress | This is explicitly a validation pass after D127; it cannot broaden claims. |
| proxy metric promotion | HDF and JSON checks verify artifact truthfulness only, not posterior convergence or BGS truth. |
| hidden runtime branch | No new MCMC or optimizer runtime is allowed. |
| stale paths | Validator resolves paths relative to the D127 package and repo root. |
| final-goal overclaim | D128 can certify restricted-package integrity only; W55 remains pending unless PI accepts the restricted endpoint. |

Audit verdict:

```text
D128_PLAN_AUDITED_FINAL_RESTRICTED_PACKAGE_VALIDATION_ONLY
```

## Required Work

1. Create D128 package directory.
2. Write package-local validator.
3. Validate D127 code paths, D125 HDF backends, D125 comparison JSON, and
   D127 readable PDF.
4. Write validation report.
5. Patch master program with D128 result.

## Close Conditions

```text
D128_FINAL_RESTRICTED_PACKAGE_VALIDATED
D128_FINAL_RESTRICTED_PACKAGE_VALIDATION_BLOCKED_WITH_EXACT_MISSING_ARTIFACTS
```
