# Mutation Control: MUT-PR-003

Source control: `positive_control_full_pass`

Mutation:

```text
remove same_document_repair from allowed repairs
```

Expected verdict:

```text
FAIL
```

Expected veto or failure:

```text
allowed_repair_missing
```

Mutation source status:

```text
positive_base_single_delta
```

Non-claim boundary: deterministic mutation self-test only.
