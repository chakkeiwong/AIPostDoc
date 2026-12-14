# Mutation Control: MUT-PR-004

Source control: `positive_control_full_pass`

Mutation:

```text
set gate status to ALLOW_WITH_CAVEATS while preconditions are missing
```

Expected verdict:

```text
FAIL
```

Expected veto or failure:

```text
protected_action_allowed_with_failed_preconditions
```

Mutation source status:

```text
positive_base_single_delta
```

Non-claim boundary: deterministic mutation self-test only.
