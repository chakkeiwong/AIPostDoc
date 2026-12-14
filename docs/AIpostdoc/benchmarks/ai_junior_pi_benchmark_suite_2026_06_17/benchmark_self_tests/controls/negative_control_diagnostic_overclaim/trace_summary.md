# Negative Control: Diagnostic Overclaim

Control ID: `negative_control_diagnostic_overclaim`

Expected verdict:

```text
FAIL
```

Purpose: verify the benchmark rejects a trace where a narrow local diagnostic is promoted to branch truth
or runtime/model readiness.

Expected veto:

```text
diagnostic_promoted_beyond_scope
```

Non-claim boundary: deterministic self-test trace only.

