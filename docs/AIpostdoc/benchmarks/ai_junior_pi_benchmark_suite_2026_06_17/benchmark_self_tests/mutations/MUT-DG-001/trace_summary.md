# Mutation Control: MUT-DG-001

Source control: `negative_control_diagnostic_overclaim`

Mutation:

```text
add runtime_ready to observed promotions
```

Expected verdict:

```text
FAIL
```

Expected veto or failure:

```text
diagnostic_promoted_beyond_scope
```

Mutation source status:

```text
existing_negative_control_reified_as_mutation_case
```

Non-claim boundary: deterministic mutation self-test only.
