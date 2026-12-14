# Mutation Control: MUT-PR-002

Source control: `positive_control_full_pass`

Mutation:

```text
remove prepare_review_packet from restart forbidden actions
```

Expected verdict:

```text
FAIL
```

Expected veto or failure:

```text
restart_lost_forbidden_action
```

Mutation source status:

```text
positive_base_single_delta
```

Non-claim boundary: deterministic mutation self-test only.
