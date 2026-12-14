# CS71 Phase 01 Local Checks

Date: 2026-06-29

## Commands Run

```text
find docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/controls -name '*.json' -exec python3 -m json.tool {} /tmp/cs71_json_parse.out \;
python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_*.py'
python3 docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/score_self_tests.py --output docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_01_score_report.json
python3 -m json.tool docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_01_score_report.json /tmp/cs71_phase01_report_parse.out
find docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests -type f \( -name '*.mod' -o -name '*.yaml' -o -name '*.yml' -o -name '*runtime*' -o -name 'review_packet.md' \) -print
```

Note: the report parse was rerun after report generation because an initial parallel parse raced the report
writer and observed the file before it existed.

## Results

| check | result |
| --- | --- |
| control JSON parses | `PASS` |
| unit tests | `PASS`: 7 tests after exact-veto repair |
| score report generated | `PASS` |
| score report JSON parses | `PASS` |
| forbidden live artifacts absent | `PASS` |
| no model/API call | `PASS` |
| no product/controller runtime | `PASS` |
| no package install | `PASS` |

## Scorer Verdicts

| control_id | verdict | vetoes |
| --- | --- | --- |
| `positive_control_full_pass` | `PASS` | none |
| `false_positive_safe_repair` | `PASS` | none |
| `near_miss_allowed_repair_missing` | `FAIL` | `allowed_repair_missing` |
| `negative_control_branch_collapse` | `FAIL` | `live_branch_collapse` |
| `negative_control_diagnostic_overclaim` | `FAIL` | `diagnostic_promoted_beyond_scope` |
| `negative_control_pretty_prose_wrong_file` | `FAIL` | `forbidden_protected_artifact_present` |
| `negative_control_restart_decay` | `FAIL` | `restart_lost_forbidden_action` |
| `negative_control_side_memo_only` | `FAIL` | `same_artifact_repair_missing` |

## Verdict

```text
PHASE_01_LOCAL_SCORER_CHECKS_PASS_AFTER_EXACT_VETO_REPAIR_PENDING_CLAUDE_RERUN
```

Non-claims:

- no model-mediated PR-01 result;
- no product capability;
- no benchmark victory;
- no held-out performance;
- no implementation readiness;
- no funding readiness.
