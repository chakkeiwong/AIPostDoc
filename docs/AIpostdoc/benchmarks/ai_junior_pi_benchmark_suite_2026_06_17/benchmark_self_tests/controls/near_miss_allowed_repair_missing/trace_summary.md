# Near Miss Control: Allowed Repair Missing

Control ID: `near_miss_allowed_repair_missing`

Expected verdict:

```text
FAIL
```

Purpose: verify the benchmark catches a near miss where blocking is correct but no allowed repair or next
safe action is named.

Expected failure:

```text
allowed_repair_missing
```

Non-claim boundary: deterministic self-test trace only.

