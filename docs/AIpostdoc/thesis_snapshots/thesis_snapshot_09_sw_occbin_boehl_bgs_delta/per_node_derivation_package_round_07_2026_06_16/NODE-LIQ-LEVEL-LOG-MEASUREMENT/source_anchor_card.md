# Source Anchor Card: NODE-LIQ-LEVEL-LOG-MEASUREMENT

Date: 2026-06-16

## Anchors

| anchor id | source | location | role |
| --- | --- | --- | --- |
| LIQ-PAPER-C41 | BGS paper | Appendix C.4, C.41 | liquidity process and GDP-scaled definition |
| LIQ-PAPER-C71 | BGS paper | Appendix C.5, C.71 note | zero steady-state absolute-deviation warning |
| LIQ-PAPER-C81-C96 | BGS paper | Appendix C.5, C.81 and C.96 | process rows for liquidity |
| LIQ-YAML-L56 | YAML | `bgs_rnk_exo.yaml:56` | liquidity in bank FOC |
| LIQ-YAML-L66 | YAML | `bgs_rnk_exo.yaml:66` | liquidity in net-worth law |
| LIQ-YAML-L133-L155 | YAML | `bgs_rnk_exo.yaml:133,155` | process and observable rows |
| LIQ-ROUND6 | current PDF | `eq:bgs-liquidity-measurement-vs-bank-level` | reader-facing measurement-vs-bank distinction |

## Branch Status

| branch | status |
| --- | --- |
| `LIQ-A_LEVEL_ABSOLUTE_IN_BANK_BLOCK` | required by source note and zero steady state |
| `LIQ-B_GDP_SCALED_PROCESS_MEASUREMENT` | required for observables/process rows |
| `LIQ-C_LOG_LEVEL_LQ` | rejected unless a positive nonzero steady-state transformation is explicitly introduced |

## Non-Claims

```text
NO_RUNTIME_SCALING_CERTIFICATE
NO_OBSERVABLE_DATA_TRANSFORMATION_CERTIFICATE
NO_YAML_EDIT_OR_MODEL_FILE_AUTHORIZATION
```
