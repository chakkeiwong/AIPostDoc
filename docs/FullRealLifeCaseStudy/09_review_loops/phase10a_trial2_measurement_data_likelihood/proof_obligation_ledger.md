# Trial-2 Measurement/Data/Likelihood Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence/proof | Remaining limitation |
| --- | --- | --- | --- | --- |
| `DATA-P1` | The final CSV is a concrete final-data witness with stable hash, row count, columns, dates, and no literal blanks/NaNs. | `proved_by_artifact_check` | direct Python semicolon parse in this iteration | does not prove raw-source parity |
| `DATA-P2` | The CSV delimiter is semicolon, not comma. | `proved_by_artifact_check` | direct parser and corrected observable contract | prevents recurrence of Round 4 collapsed-column bug |
| `DATA-P3` | The YAML observable block maps only a subset of final CSV columns. | `proved_by_witness_mapping` | YAML observables and final CSV header | extra columns need variant/exclusion decision |
| `DATA-P4` | Final CSV observation does not imply raw-source transform reproduction. | `proved_by_logic` | final output vs pipeline distinction; script uses external sources and transforms | raw-source parity remains blocked |
| `DATA-P5` | Zero literal blanks in final CSV do not prove no missing-data transformations occurred. | `proved_by_script_witness` | script uses `fillmissing` and `rmmissing` before output | missingness policy remains blocked |
| `DATA-P6` | Likelihood/filter readiness remains blocked. | `blocked_by_model_and_data_gates` | no solved state vector, observation matrix, covariance, missingness policy, or reference likelihood | future model-world-specific gate required |

## Direct Artifact Check

```text
sha256 bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
rows_including_header 188
columns 17
first_data 1-apr-73
last_data 01-Oct-2019
blank_by_col all zero
```

## Non-Implication Proofs

### Final CSV Does Not Prove Raw-Source Parity

Let `T(raw, policy)` be the transformation pipeline and `Y` be the final CSV. Observing `Y` proves
only that the artifact exists with measured properties. Production parity requires verifying:

```text
T(raw, policy) = Y
```

under declared raw sources, vintages, units, dates, frequency conversions, missingness rules, and
row drops. The current package observes `Y` and statically inspects `T`, but does not execute or
validate the equality.

### Zero Final Blanks Does Not Prove No Missingness

The static script witness includes `fillmissing` and `rmmissing`. Therefore missing raw/source
values may have been filled or removed before the final table was written. The proposition:

```text
zero final blanks -> no missing-data policy needed
```

is invalid.

## Tool Requirement

DynareMCP and a future DataMCP need strict data contracts with:

- raw-source identifiers and vintages;
- transformation graph;
- row/column order;
- date/frequency semantics;
- missing-data policy;
- observable subset/variant selection;
- measurement covariance;
- state-space observable matrix.
