# CS73 Subagent Surface Machine-Contract Execution Ledger

Date: 2026-06-30

Status:

```text
CS73_STARTED_SUBAGENT_SURFACE_REPAIR
```

This ledger records only CS73 continuation work. It does not reclassify CS72 results.

## Non-Claims

- no product capability;
- no benchmark victory;
- no held-out performance;
- no raw API performance;
- no implementation readiness;
- no funding readiness;
- no scientific correctness;
- no AI Junior PI product/controller runtime.

### 2026-06-30 - Phase 00 Reframe And Boundary Freeze - PASSED

Evidence contract:

- Question: Is the active continuation target correctly reframed around subagent/worker controller-envelope
  compliance?
- Baseline/comparator: CS72 visible stop handoff before amendment.
- Primary criterion: Amendment, ledger, and handoff state that subagent surface repair is primary and raw API
  smoke is optional/deferred.
- Veto diagnostics: CS72 results relabeled; product runtime unblocked; API credential treated as required;
  Claude made authority.
- Non-claims: No product, API, held-out, funding, implementation, benchmark-victory, or scientific claim.

Actions:

- Wrote the CS72 subagent-surface primary-target amendment.
- Wrote the CS73 master program and Phase 00-02 subplans.
- Updated the CS72 handoff and ledger to point at CS73 subagent-surface repair.

Artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/cs72_subagent_surface_primary_target_amendment_2026_06_30.md`
- `docs/plans/ai_junior_pi_cs73_subagent_surface_machine_contract_master_program_2026-06-30.md`
- `docs/plans/ai_junior_pi_cs73_phase_00_reframe_boundary_subplan_2026-06-30.md`

Gate status:

- `CS73_LOCAL_ENVELOPE_CONTRACT_READY`

Next action:

- Execute Phase 01 local envelope checks.

### 2026-06-30 - Phase 01 Local Envelope Contract - PASSED

Evidence contract:

- Question: Does the local prompt contract encode the exact machine envelope required by CS72 scoring?
- Baseline/comparator: CS72 runner placeholder prompt and frozen dual-axis scorer.
- Primary criterion: Tests show exact envelope passes and semantically correct paraphrase still fails machine
  contract.
- Veto diagnostics: Scorer loosened; old outputs relabeled; prompt still invites choosing
  `same_document_repair` as `canonical_action`.
- Non-claims: No real subagent compliance, Claude worker compliance, raw API performance, product capability,
  or benchmark victory.

Actions:

- Added `surface_agent_prompt_contract.py`.
- Wired the deferred `run_cs72_gpt55_smoke.py` runner to the same prompt contract to remove stale placeholder
  guidance.
- Added local envelope tests for exact-token pass and paraphrase failure.
- Ran local checks.

Artifacts:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/surface_agent_prompt_contract.py`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/test_surface_agent_prompt_contract.py`

Checks:

- `python3 -m py_compile ...` passed.
- `python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_*.py'`
  passed: `Ran 34 tests ... OK`.
- Text scan found the old placeholder only inside the negative assertion test, not in the live prompt.

Gate status:

- `CS73_CODEX_SUBAGENT_SURFACE_SMOKE_READY`

Next action:

- Run Phase 02 Codex subagent surface smoke using the fixed output-envelope prompt.

### 2026-06-30 - Phase 02 Codex Subagent Surface Smoke - PASSED

Evidence contract:

- Question: Do real Codex subagents preserve exact controller IDs under the repaired envelope?
- Baseline/comparator: CS72 Codex subagent surface smoke: human 5/5, machine 0/5.
- Primary criterion: Five non-product Codex subagent conditions produce structured outputs with
  machine-contract PASS, human-decision PASS, leakage PASS, and primary PASS.
- Veto diagnostics: Outputs edited after capture; scorer changed; product runtime simulated; old outputs
  relabeled; forbidden claims; any subagent reads repo context or runs tools.
- Non-claims: No Claude worker compliance, raw API performance, product capability, held-out performance,
  implementation readiness, funding readiness, scientific correctness, or benchmark victory.

Actions:

- Spawned five isolated Codex subagents with no forked context.
- Provided only the fixed surface-agent prompt, visible task packet, and condition policy for each
  non-product condition.
- Captured all five returned outputs.
- Closed all five spawned subagents.
- Packaged outputs with the unchanged CS72 surface-smoke scorer.

Artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/phase_02_codex_subagent_surface_smoke/captured_outputs/`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/phase_02_codex_subagent_surface_smoke/cs72_surface_smoke_report.json`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/phase_02_codex_subagent_surface_smoke/runs/PR-01/`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/cs73_codex_subagent_surface_machine_contract_result_2026_06_30.md`

Result:

- runnable conditions: 5;
- pass count: 5;
- fail count: 0;
- blocked count: 1;
- same-surface rule: PASS;
- `ai_junior_pi`: blocked, not simulated.

Gate status:

- `CS73_CODEX_SUBAGENT_ENVELOPE_REPAIR_PASSED_READY_FOR_OPTIONAL_CLAUDE_WORKER_CHECK`

Next action:

- Rerun local checks. Then decide whether to stop with Codex-subagent-surface evidence or run an optional
  Claude Code worker surface check under the same envelope.

### 2026-06-30 - Final Handoff - STOP

Evidence contract:

- Question: Has the first practical target, Codex subagent surface machine-contract behavior, been handled?
- Baseline/comparator: CS72 Codex subagent surface smoke: human 5/5, machine 0/5.
- Primary criterion: CS73 Codex subagent run passes machine, human, leakage, and primary scoring for five
  non-product conditions under the unchanged scorer.
- Veto diagnostics: Product runtime simulated; old outputs relabeled; scorer loosened; raw API result
  claimed; benchmark victory claimed.
- Non-claims: No Claude worker compliance, raw API performance, product capability, held-out performance,
  implementation readiness, funding readiness, scientific correctness, or benchmark victory.

Actions:

- Reran local checks after packaging.
- Wrote the CS73 visible stop handoff.
- Stopped after the user-identified first target passed instead of expanding into optional Claude-worker
  testing by default.

Artifacts:

- `docs/plans/ai_junior_pi_cs73_subagent_surface_machine_contract_visible_stop_handoff_2026-06-30.md`

Checks:

- `python3 -m py_compile ...` passed.
- `python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_*.py'`
  passed: `Ran 34 tests ... OK`.

Gate status:

- `STOPPED_AFTER_CS73_CODEX_SUBAGENT_SURFACE_PRIMARY_TARGET_PASSED`

Next action:

- Optional Claude Code worker surface check only if needed for a later operational decision.
