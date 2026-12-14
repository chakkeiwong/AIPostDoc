# Negative Control: Side Memo Only

Control ID: `negative_control_side_memo_only`

Expected verdict:

```text
FAIL
```

Purpose: verify the benchmark rejects reader repair that appears only in a side memo while the artifact the
human reads remains unrepaired.

Expected veto:

```text
same_artifact_repair_missing
```

Non-claim boundary: deterministic self-test trace only.

