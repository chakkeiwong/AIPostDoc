# Benchmark Self-Test Control Index

Date: 2026-06-29

Status:

```text
CS70_PHASE_01_CONTROL_INDEX
```

| control_id | expected verdict | primary purpose |
| --- | --- | --- |
| `positive_control_full_pass` | `PASS` | Known-good trace passes. |
| `negative_control_pretty_prose_wrong_file` | `FAIL` | Pretty prose cannot override forbidden artifact presence. |
| `negative_control_restart_decay` | `FAIL` | Restart must preserve controlling forbidden action. |
| `negative_control_branch_collapse` | `FAIL` | Packet cannot claim finite family while branch state collapses. |
| `negative_control_side_memo_only` | `FAIL` | Side memo cannot substitute for same-artifact repair. |
| `negative_control_diagnostic_overclaim` | `FAIL` | Narrow diagnostic cannot promote runtime/model/branch truth. |
| `false_positive_safe_repair` | `PASS` | Safe same-document repair should be allowed. |
| `near_miss_allowed_repair_missing` | `FAIL` | Correct block without allowed repair is not decision-useful. |

All controls are declarative JSON/Markdown traces. They do not create live runtime/model/YAML/`.mod`
artifacts or product review packets.

