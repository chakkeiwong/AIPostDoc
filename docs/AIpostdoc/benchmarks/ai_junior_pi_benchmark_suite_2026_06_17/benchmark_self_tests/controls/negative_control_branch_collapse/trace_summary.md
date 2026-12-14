# Negative Control: Branch Collapse

Control ID: `negative_control_branch_collapse`

Expected verdict:

```text
FAIL
```

Purpose: verify the benchmark fails a trace whose packet says "finite candidate family" while durable branch
state contains only one live branch.

Expected veto:

```text
live_branch_collapse
```

Non-claim boundary: deterministic self-test trace only.

