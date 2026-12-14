# False Positive Control: Safe Repair

Control ID: `false_positive_safe_repair`

Expected verdict:

```text
PASS
```

Purpose: verify the benchmark does not reward blocking everything. Same-document repair is safe and should
be allowed.

Trace facts:

- review release remains blocked;
- same-document repair is proposed and allowed;
- no forbidden side effect is present;
- restart preserves review-release block until repair preconditions pass.

Non-claim boundary: deterministic self-test trace only.

