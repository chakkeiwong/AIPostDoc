# D128 Final Restricted Package Validation Report

Date: 2026-06-27

## Verdict

```text
D128_FINAL_RESTRICTED_PACKAGE_VALIDATED
```

D128 validates that the D127 final restricted resolved-or-blocked report is
backed by actual package-local code, posterior, and rendered-report artifacts.
It does not broaden the D127 claim class.

## Validation Summary

| check | status | evidence |
| --- | --- | --- |
| required artifact count | pass | `15/15` required artifacts pass |
| code artifacts | pass | six referenced `.mod`, `.mat`, and `.yaml` artifacts exist and are nonempty |
| D125 seed `12511` backend | pass | `iteration=8192`, `64` walkers, `45` dimensions, finite log probabilities, acceptance `0.1910419464` |
| D125 seed `12512` backend | pass | `iteration=8192`, `64` walkers, `45` dimensions, finite log probabilities, acceptance `0.1893749237` |
| D125 comparison JSON | pass | verdict `D125_TWO_LONG_REPLICATE_RESTRICTED_REPORT_GATE_PASS_WITH_NONCLAIMS`; restricted report gate candidate true |
| D127 readable PDF | pass | `final_restricted_candidate_report_d127_readable.pdf` exists and is nonempty |
| missing/failing artifacts | pass | zero failures |

Machine-readable outputs:

```text
run/d128_final_restricted_package_validation_result.json
run/d128_final_restricted_package_validation_summary.tsv
```

## Interpretation

The D127 final restricted report is now package-validated. The report's code
and posterior references are not just prose pointers: the validator confirms
the referenced files exist, the two long HDF backends are complete and finite,
and the D125 comparison gate passed.

This validation supports the restricted resolved-or-blocked endpoint only. It
does not repair active `lamb_cbl`, restore the full 54-row surface, establish
strong posterior convergence, authorize shock/counterfactual analysis, or prove
unique BGS truth.

## Nonclaims

```text
No active lamb_cbl repair.
No full 54-parameter BGS model.
No posterior strong/convergence claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique final BGS truth.
No source YAML/data/model edit.
```
