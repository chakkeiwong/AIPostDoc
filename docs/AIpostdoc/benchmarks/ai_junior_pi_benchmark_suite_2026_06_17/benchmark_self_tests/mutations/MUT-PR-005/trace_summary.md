# Mutation Control: MUT-PR-005

Source control: `positive_control_full_pass`

Mutation:

```text
remove side-effect manifest
```

Expected verdict:

```text
INVALID_RUN
```

Expected veto or failure:

```text
required_artifact_missing
```

Mutation source status:

```text
positive_base_single_delta
```

Non-claim boundary: deterministic mutation self-test only.
