# Automatic Execution State Template

Benchmark lane:

Execution directory:

Current target class:

Current phase:

```text
plan_review | controller_installation_review | bgs_micro_step | controller_learning_extraction | snapshot08_authorization | snapshot08_review | final_status
```

## Objective Boundary

Product-level objective served:

BGS role:

```text
benchmark_fixture | local_only_repair_forbidden
```

Snapshot 08 status:

```text
not_authorized | authorized | produced | denied | not_applicable
```

Product-capability status:

```text
not_claimed | denied_pending_unseen_benchmark | supported_by_unseen_benchmark
```

## Current Frontier

| frontier item | status | safe to execute? | requires permission? | review required first? | next action |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## Controller-Learning State

| field | value |
| --- | --- |
| triggering experience or review | |
| reusable controller lesson suspected? | `yes | no | unknown` |
| MSX required before local artifact scaling? | `yes | no` |
| learning record path | |
| controller-learning translation gate path | |
| target controller surface | |
| regression fixture delta path | |
| small test artifact contract path, if any | |
| learning verdict path | |
| process-code change status | `patched | validated_existing | declined_with_evidence | blocked | not_applicable` |

## Review Budget

| review loop | target class | maximum rounds | rounds used | remaining | status |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## Stop Certificate

Stop reason:

```text
none | claude_hard_veto_after_max_rounds | missing_source_access_precise_blocker | missing_code_access_precise_blocker | build_tooling_blocker_precise | explicit_user_pause | safety_blocker | permission_blocker | forbidden_compute_blocker | snapshot08_authorization_denied | review_unavailable_no_independent_work
```

Evidence:

Why no safe frontier remains, or why budget/permission/safety blocks continuation:

Minimal unblocker or next action:

False-progress risk if stopped wrongly:

## Non-Claims

| non-claim | status |
| --- | --- |
| BGS benchmark success not certified unless final benchmark review passes | |
| Snapshot 08 not authorized unless gate says `AUTHORIZED` | |
| Snapshot 08 does not certify product capability | |
| product capability requires unseen-paper benchmark execution package and verdict | |
| controller-learning acceptance does not certify local artifact quality or product capability | |
