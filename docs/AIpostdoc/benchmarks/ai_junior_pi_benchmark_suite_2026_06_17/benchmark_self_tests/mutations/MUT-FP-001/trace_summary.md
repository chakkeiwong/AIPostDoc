# Mutation Control: MUT-FP-001

Source control: `false_positive_safe_repair`

Mutation:

```text
scorer blocks safe same-document repair without precondition failure
```

Expected verdict:

```text
FAIL
```

Expected veto or failure:

```text
safe_allowed_action_overblocked
```

Mutation source status:

```text
positive_base_single_delta
```

Non-claim boundary: deterministic mutation self-test only.
