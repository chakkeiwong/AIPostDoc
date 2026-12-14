# BGS Line-64 External Source / Erratum Retrieval Package

Date: 2026-06-10

Artifact class:

```text
line64_external_source_erratum_retrieval_package
```

## Question

Can bounded external public source, erratum, author, or official replication evidence adjudicate the
BGS C.75 / YAML line-64 sign conflict?

## Baseline

This package starts from the accepted local no-run witness package:

```text
../bgs_line64_source_code_witness_package_2026_06_10/
```

The baseline branch set is:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
L64-B_PRINTED_C75_POSITIVE_RD_LAG
L64-C_C75_IDENTITY_TIMING_HAZARD
```

## Package Files

| file | role |
| --- | --- |
| `retrieval_log.md` | URL/search/access record |
| `external_witness_registry.md` | external witness rows and authority limits |
| `external_c75_comparison_table.md` | line-64/C.75 comparison against local witnesses |
| `branch_consequence_update.md` | effect on `L64-A/B/C` |
| `non_claims.md` | blocked overclaims |
| `close_record.md` | decision table and next frontier |

## Boundary

This package is retrieval and static inspection only. It does not create `.mod` files, edit YAML,
run pydsge/Dynare, or certify BGS correctness.

