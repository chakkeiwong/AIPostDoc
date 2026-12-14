# Source Anchor Card: NODE-C62-CAPITAL-RETURN

Date: 2026-06-16

## Anchors

| anchor id | source | location | role |
| --- | --- | --- | --- |
| C62-PAPER-C61-C63 | BGS paper | Appendix C.5, C.61-C.63 | marginal product, return, and effective-capital rows |
| C62-PAPER-C55 | BGS paper | Appendix C.5, C.55 | direct capital-holding row using expected capital return |
| C62-PAPER-C72 | BGS paper | Appendix C.5, C.72 | bank capital shadow-value row |
| C62-YAML-L25 | YAML | `bgs_rnk_exo.yaml:25` | model-file capital-return row using effective capital |
| C62-YAML-L90-L91 | YAML | `bgs_rnk_exo.yaml:90-91` | frictionless counterpart |
| C62-ROUND5 | current PDF | `eq:bgs-capital-return-derived` | same-TeX derivation already added |

## Branch Status

| branch | status |
| --- | --- |
| `C62-A_EFFECTIVE_CAPITAL_TIMING` | planning branch supported by derivation and YAML |
| `C62-B_PRINTED_K_AS_INSTALLED_CAPITAL_LITERAL` | retained as notation hazard, not preferred |
| `C62-C_PRICE_TIMING_SHIFT` | rejected unless source/code witness explicitly supports it |

## Non-Claims

```text
NO_C62_EXECUTABLE_TIMING_CERTIFICATE
NO_FULL_BANK_BLOCK_RUNTIME_CERTIFICATE
NO_YAML_EDIT_OR_MODEL_FILE_AUTHORIZATION
```
