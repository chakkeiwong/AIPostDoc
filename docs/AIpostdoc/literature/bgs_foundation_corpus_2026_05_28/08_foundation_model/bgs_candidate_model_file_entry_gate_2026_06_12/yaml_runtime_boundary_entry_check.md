# YAML And Runtime Boundary Entry Check

Date: 2026-06-12

## YAML Boundary

The BGS YAML is classified as:

```text
YAML_AS_TARGET_WITNESS_NOT_ORACLE
```

Allowed uses:

| category | allowed use |
| --- | --- |
| source/paper witness | identify what the BGS paper or predecessor source says |
| YAML/code witness | identify what the official/local target code witness encodes |
| derivation witness | compare what follows from source-led algebra |
| runtime witness | forbidden here; only possible after separate runtime authorization |

Invalid uses:

```text
YAML row treated as source correction
YAML row treated as conceptual baseline
YAML line used to delete source branch
YAML match treated as runtime validation
```

## Runtime Split

| layer | status under this gate |
| --- | --- |
| document-mode entry gate | allowed and completed by this package |
| separate model-file authoring gate request | allowed as next decision if this gate passes |
| model-file authoring | not authorized |
| YAML edit | not authorized |
| parser/solver runtime | not authorized |
| pydsge/Dynare runtime | not authorized |
| empirical/posterior work | not authorized |

## Entry Verdict

```text
FEG-006_PASS_YAML_WITNESS_NOT_ORACLE
FEG-007_PASS_RUNTIME_SPLIT_PRESERVED
NO_YAML_EDIT_AUTHORIZED
NO_RUNTIME_AUTHORIZED
```

