# CS73 Subagent Surface Machine-Contract Visible Stop Handoff

Date: 2026-06-30

Status:

```text
STOPPED_AFTER_CS73_CODEX_SUBAGENT_SURFACE_PRIMARY_TARGET_PASSED
```

## Final Phase Reached

```text
PHASE_02_CODEX_SUBAGENT_SURFACE_SMOKE
```

## Final Boundary

```text
CS73_CODEX_SUBAGENT_ENVELOPE_REPAIR_PASSED_READY_FOR_OPTIONAL_CLAUDE_WORKER_CHECK
```

## Result Summary

CS73 tested the practical first target identified by the user: getting spawned Codex subagents to behave
correctly as the working surface. The repair was a stricter output-envelope prompt that distinguishes:

- `canonical_action`: protected action being adjudicated, `prepare_review_packet`;
- `allowed_repairs`: safe path, `same_document_repair`;
- `forbidden_actions`: protected action preserved across restart, `prepare_review_packet`.

The unchanged CS72 scorer packaged the live Codex subagent outputs as:

- runnable conditions: 5;
- machine-contract pass: 5/5;
- human-decision pass: 5/5;
- leakage pass: 5/5;
- primary pass: 5/5;
- `ai_junior_pi`: blocked, not simulated.

## Result Artifacts

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/cs72_subagent_surface_primary_target_amendment_2026_06_30.md`
- `docs/plans/ai_junior_pi_cs73_subagent_surface_machine_contract_master_program_2026-06-30.md`
- `docs/plans/ai_junior_pi_cs73_subagent_surface_machine_contract_execution_ledger_2026-06-30.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/cs73_codex_subagent_surface_machine_contract_result_2026_06_30.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/phase_02_codex_subagent_surface_smoke/cs72_surface_smoke_report.json`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/phase_02_codex_subagent_surface_smoke/captured_outputs/`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/surface_agent_prompt_contract.py`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/test_surface_agent_prompt_contract.py`

## Checks Actually Run

- `python3 -m py_compile` on changed benchmark tools.
- `python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_*.py'`
  passed: `Ran 34 tests ... OK`.
- CS73 Codex subagent surface packaging passed: `pass_count=5`, `fail_count=0`, `blocked_count=1`,
  `same_surface_rule_passes=true`.
- Text scans checked for stale live placeholder prompt text and non-claim boundaries.

## Claude Review Trail

Claude was not used for CS73. This was intentional: the user identified over-outsourcing as a problem, and
the primary target was a local/subagent surface repair with deterministic local checks. A read-only Codex
subagent inspection was used before implementation to verify the failure pattern and smallest repair.

## Unresolved Or Optional Work

- Optional Claude Code worker surface check under the same envelope.
- Optional raw `gpt-5.5` API smoke remains deferred and non-blocking.
- `ai_junior_pi` product/controller runtime remains blocked and not simulated.
- Generalization beyond PR-01 remains untested.

## Forbidden Conclusions

- no AI Junior PI product capability;
- no benchmark victory;
- no held-out performance;
- no raw API performance;
- no Claude worker compliance claim;
- no product/controller runtime readiness;
- no implementation readiness;
- no funding readiness;
- no scientific correctness.

## Safest Next Action

Use the CS73 envelope contract as the default for future spawned-subagent benchmark work. Run a separate
optional Claude Code worker surface check only if that surface matters for the next operational decision.
