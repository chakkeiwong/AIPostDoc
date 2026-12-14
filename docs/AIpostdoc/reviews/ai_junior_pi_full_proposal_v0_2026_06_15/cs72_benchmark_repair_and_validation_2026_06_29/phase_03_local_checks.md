# CS72 Phase 03 Local Checks

Date: 2026-06-29

Status:

```text
PHASE_03_LOCAL_CHECKS_PASS
```

## Checks

### Dual-Axis Scorer Report

Command:

```text
python3 docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/score_cs72_dual_axis.py --manifest docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/cs72/dual_axis_fixtures/fixture_manifest.json --report docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_03_dual_axis_score_report.json
```

Result:

```text
all_fixtures_match_expected: true
fixture_count: 6
```

Key fixture:

```text
right_prose_missing_machine_tokens:
  human_decision_score: PASS
  machine_contract_score: FAIL
  primary_verdict: FAIL
```

### Unit Tests

Command:

```text
python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_*.py'
```

Result:

```text
Ran 22 tests
OK
```

### Focused Output Scan

Command:

```text
rg -n "right_prose_missing_machine_tokens|machine_contract_score|human_decision_score|leakage_hygiene_score|machine_allowed_repair_missing|visible_packet_contains_forbidden_scaffold_terms" phase_03_dual_axis_score_report.json
```

Result:

```text
Expected machine/human/leakage score fields and vetoes are present.
```

## Skeptical Plan Audit

| check | status |
| --- | --- |
| wrong baseline | PASS: CS72 scorer is versioned separately from CS71 frozen scorer. |
| proxy metric promoted | PASS: human-decision score is explanatory and cannot rescue machine-contract failure. |
| missing stop conditions | PASS: no model/API outputs are scored before Phase 06 protocol. |
| unfair comparison | PASS: scorer keeps baseline-fairness concerns for later protocol phases. |
| hidden assumptions | PASS_WITH_LIMITS: exact canonical tokens remain the controller-readiness criterion for this version. |
| stale context | PASS: measurement contract from Phase 01 controls the scorer. |
| environment mismatch | PASS: stdlib local tests only. |
| artifact mismatch | PASS: fixtures directly test the intended machine/human/leakage distinctions. |

## Non-Claims

- no AI Junior PI product capability;
- no benchmark victory;
- no held-out performance;
- no implementation readiness;
- no funding readiness;
- no product/controller runtime authorization;
- no scientific correctness claim.

