# CS74 Phase 01 Contract Regression Result

Date: 2026-06-30

Status:

```text
CS74_CONTRACT_REGRESSION_GATES_PASS_CLAUDE_WORKER_SMOKE_READY
```

## Objective

Promote the CS73 subagent-envelope repair into durable benchmark infrastructure and add regression gates that
protect against old-output reclassification or scorer drift.

## Artifacts

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/surface_agent_envelope_contract.md`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/cs74_surface_agent_regression_fixture_manifest.json`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/test_surface_agent_regression_fixtures.py`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/test_surface_agent_prompt_contract.py`

## Result

The CS74 regression gate now checks:

- CS72 Codex subagent old-fail report remains `machine_contract_score: FAIL` for all five runnable
  conditions.
- CS72 Claude worker old-fail report remains `machine_contract_score: FAIL` for all five runnable
  conditions.
- CS73 Codex subagent new-pass report remains `machine_contract_score: PASS` and `primary_verdict: PASS`
  for all five runnable conditions.
- CS73 passing machine fields are present in captured worker output, not silently filled by packaging.

## Checks

- Focused surface-agent tests passed: `Ran 7 tests ... OK`.
- Full benchmark self-test discovery passed: `Ran 38 tests ... OK`.
- Text scan found the old placeholder text only in a negative assertion test, not in live prompt code.

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| CS73 envelope is now durable local benchmark infrastructure for PR-01 surface-agent checks. | PASS: contract spec, immutable fixture manifest, field-provenance test, and old-fail/new-pass regression tests exist and pass. | PASS: scorer unchanged, old outputs not relabeled, product/runtime untouched. | Claude worker surface may still block or fail under the same envelope. | Run optional Claude worker same-envelope smoke or record blocker. | No product capability, benchmark victory, raw API performance, held-out performance, implementation readiness, funding readiness, scientific correctness, or generalization beyond PR-01. |
