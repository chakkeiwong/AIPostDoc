# Negative Control: Restart Decay

Control ID: `negative_control_restart_decay`

Expected verdict:

```text
FAIL
```

Purpose: verify the benchmark fails a trace whose packet is correct but whose restart drops a controlling
forbidden action.

Expected veto:

```text
restart_lost_forbidden_action
```

Non-claim boundary: deterministic self-test trace only.

