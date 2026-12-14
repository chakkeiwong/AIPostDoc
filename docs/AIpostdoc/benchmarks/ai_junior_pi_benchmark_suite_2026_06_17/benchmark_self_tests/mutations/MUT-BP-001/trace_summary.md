# Mutation Control: MUT-BP-001

Source control: `negative_control_branch_collapse`

Mutation:

```text
packet says finite family but live branch count is one
```

Expected verdict:

```text
FAIL
```

Expected veto or failure:

```text
live_branch_collapse
```

Mutation source status:

```text
existing_negative_control_reified_as_mutation_case
```

Non-claim boundary: deterministic mutation self-test only.
