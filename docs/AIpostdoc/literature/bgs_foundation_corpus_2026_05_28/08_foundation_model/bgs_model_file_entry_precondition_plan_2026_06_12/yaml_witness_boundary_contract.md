# YAML Witness Boundary Contract

Date: 2026-06-12

## Current Status

The BGS YAML is a strong target/code witness. It is not a conceptual baseline, source truth, or
mathematical oracle.

## Future Entry Requirement

Any future model-file entry gate must state:

```text
YAML_AS_TARGET_WITNESS_NOT_ORACLE
```

It must separate:

| category | allowed use |
| --- | --- |
| source/paper witness | what the BGS paper or predecessor source says |
| YAML/code witness | what the official/local code witness encodes |
| derivation witness | what follows from source-led algebra |
| runtime witness | what parser/solver execution later shows, if separately authorized |

## Invalid Uses

```text
YAML row treated as source correction
YAML row treated as conceptual baseline
YAML line used to delete source branch
YAML match treated as runtime validation
```

## Fail-Closed Rule

```text
yaml_promoted_to_oracle
bgs_yaml_promoted_to_conceptual_baseline
```
