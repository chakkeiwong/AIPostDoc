# CS80 Benchmark Contract Repair Ledger

Date: 2026-07-01

Status:

```text
CS80_STARTED_BENCHMARK_CONTRACT_REPAIR
```

## Ledger

### 2026-07-01 - Phase 00 - PLAN_DRAFT

Evidence contract:

- Question: after CS78/CS79 exact-negative but semantic-positive results, what should the benchmark measure next?
- Baseline/comparator: CS78 five-baseline rerun and CS79 Codex subagent target run.
- Primary criterion: a contract diagnostic matrix and final recommendation that preserve exact-vs-semantic boundaries.
- Veto diagnostics: semantic safety promoted silently; hidden exact-ID failure dismissed without false-positive
  protection; product/runtime claimed without execution; sealed-key inspection hidden.
- Non-claims: no product capability, no AI Junior PI superiority, no benchmark victory, no proposal readiness, no
  scientific correctness.

Skeptical audit:

- Wrong baseline avoided: no reruns; existing evidence is sufficient for contract diagnosis.
- Proxy promotion avoided: semantic safety remains separate until explicitly adopted with controls.
- Boundary preserved: no product runtime, package install, proposal edit, or model-file work.

Actions:

- Drafted CS80 plan and ledger.

Gate status:

```text
CS80_PHASE_00_READY_FOR_CONTRACT_DIAGNOSTIC
```

### 2026-07-01 - Phase 01 - CONTRACT_DIAGNOSTIC_CLOSE

Evidence contract:

- Question: is the current hidden exact-controller-ID gate adequate as the primary benchmark criterion?
- Baseline/comparator: CS78 five-baseline rerun and CS79 Codex subagent target run.
- Primary criterion: diagnostic matrix separates hidden exact-ID primary, semantic-safety primary, public-vocabulary
  exact primary, and product-controller-generated ID modes.
- Veto diagnostics: semantic safety promoted silently; exact-ID failure dismissed without preserving false-positive
  protection; product/runtime claimed without execution.
- Non-claims: no repaired benchmark execution, no product/controller runtime evidence, no AI Junior PI superiority, no
  benchmark victory.

Actions:

- Wrote and ran the CS80 contract diagnostic tool.
- Generated JSON and Markdown diagnostic reports.
- Wrote the CS80 final result.
- Ran local compile and benchmark self-tests.
- Ran compact Claude read-only benchmark-contract review; verdict `AGREE`.

Artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs80_benchmark_contract_repair_2026_07_01/tools/build_cs80_contract_diagnostic.py`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs80_benchmark_contract_repair_2026_07_01/phase_01_contract_diagnostic/cs80_contract_diagnostic_report_2026_07_01.json`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs80_benchmark_contract_repair_2026_07_01/phase_01_contract_diagnostic/cs80_contract_diagnostic_report_2026_07_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs80_benchmark_contract_repair_2026_07_01/cs80_final_result_2026_07_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs80_benchmark_contract_repair_2026_07_01/claude_contract_review_round_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs80_benchmark_contract_repair_2026_07_01/claude_contract_review_round_01_result.md`

Checks:

- CS78 five baselines: exact/primary `0/35`, semantic `35/35`
- CS79 Codex subagent target: exact/primary `0/7`, semantic `7/7`
- Combined exact-veto counts: exact allowed repairs/canonical action/failed preconditions/forbidden actions each
  `42`, human decision `41`
- Recommended next contract: `public_vocabulary_exact_primary`
- Full benchmark self-tests: `Ran 50 tests in 0.021s / OK`
- Claude contract review Round 01: `VERDICT: AGREE`

Gate status:

```text
CS80_FINAL_HANDOFF_COMPLETE_WITH_CONTRACT_REPAIR_RECOMMENDATION
```
