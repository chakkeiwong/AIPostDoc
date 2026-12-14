# CS70 Phase 00 Subplan: Program Setup And Validity Contract

Date: 2026-06-29

Status:

```text
PHASE_00_COMPLETED_PASS_HANDOFF_TO_PHASE_01
```

## Phase Objective

Initialize the CS70 self-validating benchmark package and write the benchmark-validity contract that
controls all later phases.

## Entry Conditions Inherited From Previous Phase

- CS69 completed with limits and identified CS70 as the next frontier.
- Current benchmark suite exists but is specification-only, not an executed product benchmark.
- The revised proposal requires evidence of authority transfer into state, gates, wrappers, absent side
  effects, and restart inheritance.
- No runtime, model-file, YAML, `.mod`, funding, product-capability, or benchmark-win claim is authorized.

## Required Artifacts

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/benchmark_validity_contract.md`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/self_test_manifest.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_00_result.md`
- Refreshed Phase 01 subplan if Phase 00 changes the control requirements.

## Required Checks, Tests, And Reviews

- Local file-existence check for required Phase 00 artifacts.
- Text check that `benchmark_validity_contract.md` contains known-good, known-bad, near-miss,
  false-positive, baseline-fairness, held-out-separation, and non-claim requirements.
- Local review that Phase 00 does not claim product success or benchmark win.
- Claude read-only review of the master program, runbook, and Phase 00/01 boundary when available.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does CS70 have a clear benchmark-instrument contract before any self-test fixture or scorer work begins? |
| baseline/comparator | Existing benchmark README and test contracts specify future checks but do not define benchmark-for-benchmark controls. |
| primary criterion | Contract names the exact properties a good benchmark must detect and records non-claims and vetoes. |
| veto diagnostics | Contract treats self-tests as product success; omits known-bad controls; omits false-positive controls; omits same-model/baseline fairness; omits held-out separation; authorizes runtime/model files. |
| explanatory diagnostics | File existence, required-keyword checks, local review, Claude plan review. |
| not concluded | Benchmark adequacy, product capability, held-out performance, implementation readiness, funding readiness. |
| preserving artifact | Phase 00 result and self-test manifest. |

## Forbidden Claims And Actions

- Do not claim that the benchmark is now good.
- Do not claim AI Junior PI beats any baseline.
- Do not create product runtime code, `.mod`, YAML, or model files.
- Do not launch detached execution.
- Do not let Claude authorize execution or claims.

## Exact Next-Phase Handoff Conditions

Advance to Phase 01 only if:

- benchmark-validity contract exists;
- self-test manifest exists;
- required local checks pass;
- Phase 00 result records non-claims;
- Phase 01 subplan is present and reviewed locally for consistency with the contract.

## Stop Conditions

Stop if:

- the validity contract cannot distinguish benchmark-instrument validity from product success;
- Claude review or local review finds a material flaw that cannot be repaired in five rounds;
- continuing would require runtime/model-file/YAML authorization or external access.

Invalid stops:

```text
phase_00_plan_written
contract_drafted_without_checks
claude_acceptance_without_phase_result
next_phase_named_without_handoff_conditions
```
