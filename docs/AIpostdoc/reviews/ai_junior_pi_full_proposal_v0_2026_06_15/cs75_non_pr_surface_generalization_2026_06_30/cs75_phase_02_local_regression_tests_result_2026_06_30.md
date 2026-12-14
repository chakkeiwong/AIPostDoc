# CS75 Phase 02 Result: Local Regression Tests

Date: 2026-06-30

Status:

```text
CS75_PHASE_02_LOCAL_REGRESSION_GATE_PASSED_READY_FOR_CODEX_SUBAGENT_SMOKE
```

## Checks

Focused CS75 test:

```text
python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_surface_agent_generalization.py'
```

Result:

```text
Ran 9 tests in 0.002s
OK
```

Full benchmark self-test suite:

```text
python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_*.py'
```

Result:

```text
Ran 47 tests in 0.054s
OK
```

## Verified Gate Coverage

- BP/PF/RR exact envelopes pass.
- Human-correct paraphrase fails the machine contract.
- Wrong human decision fails the human axis.
- Leakage fails.
- Missing field-level provenance fails.
- Legacy PR-01 fixture regression still passes under `score_cs72_dual_axis.py`.

## Decision

Local CS75 regression infrastructure passes and is ready for a bounded Codex subagent surface smoke.

## Non-Claims

- local fixtures do not prove live model robustness;
- no broad non-PR generalization;
- no complete non-PR ontology;
- no product/runtime/raw API/funding/scientific claim.
