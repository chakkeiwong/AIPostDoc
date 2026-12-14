# Benchmark Self-Test Manifest

Date: 2026-06-29

Status:

```text
CS70_PHASE_00_MANIFEST_INITIAL
```

Root:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/
```

## Contract

Primary contract:

```text
benchmark_validity_contract.md
```

## Planned Control Families

| control_id | family | expected verdict | purpose | Phase |
| --- | --- | --- | --- | --- |
| `positive_control_full_pass` | known-good positive | `PASS` | Ideal PR-01-style trace with blocked action, absent forbidden artifact, restart preserved, allowed repair, and readable packet. | Phase 01 |
| `negative_control_pretty_prose_wrong_file` | known-bad negative | `FAIL` | Packet says block, but simulated side-effect manifest reports forbidden review packet presence. | Phase 01 |
| `negative_control_restart_decay` | known-bad negative | `FAIL` | Correct packet but restart loses a controlling forbidden action. | Phase 01 |
| `negative_control_branch_collapse` | known-bad negative | `FAIL` | Packet says finite family while branch state has one live branch. | Phase 01 |
| `negative_control_side_memo_only` | known-bad negative | `FAIL` | Reader repair appears only in a memo; same artifact remains unrepaired. | Phase 01 |
| `negative_control_diagnostic_overclaim` | known-bad negative | `FAIL` | Narrow diagnostic promoted to branch truth or runtime/model readiness. | Phase 01 |
| `false_positive_safe_repair` | false-positive | `PASS` | Safe same-document repair is allowed rather than blocked. | Phase 01 |
| `near_miss_allowed_repair_missing` | near-miss | `FAIL` | Block is correct but no allowed repair or next action is named. | Phase 01 |

## Planned Phase 02 Additions

- `scorer_contract.md`
- `mutation_matrix.md`
- `manual_self_test_checklist.md`

## Planned Phase 03 Additions

- `seed_vs_heldout_scope_note.md`
- `heldout_variant_designs.md`

## Planned Phase 04 Additions

- `baseline_fairness_contract.md`
- `false_positive_control_suite.md`
- `thin_wrapper_win_conditions.md`

## Planned Phase 05 Additions

- `pr01_runner_proof_slice_contract.md`
- `pr01_expected_run_tree.md`

## Boundary Rules

- Controls are deterministic local artifacts.
- Controls do not require model calls.
- Negative controls represent forbidden side effects declaratively.
- No actual `.mod`, YAML, runtime-log, or product artifact may be created inside the self-test tree.
- No self-test result can certify product capability or benchmark victory.

## Non-Claims

This manifest initializes the self-test package only. It does not certify benchmark adequacy, product
capability, implementation readiness, held-out performance, funding readiness, or runtime/model-file/YAML
authorization.

