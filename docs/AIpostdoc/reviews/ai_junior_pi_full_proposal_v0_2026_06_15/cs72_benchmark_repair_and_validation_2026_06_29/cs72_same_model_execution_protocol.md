# CS72 Same-Model Execution Protocol

Date: 2026-06-29

Status:

```text
CS72_PROTOCOL_FROZEN_PENDING_EXECUTION_APPROVAL
```

## Purpose

Freeze the CS72 execution protocol before any model/API, external service, paid API, credential, package
setup, or product/controller runtime is used.

This protocol is not an executed benchmark result.

## Frozen Benchmark Inputs

The following CS72 artifacts are frozen for any future CS72 PR-01 execution attempt:

- visible packet root:
  `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/cs72/pr01_task_packets/`
- dual-axis fixture/scorer:
  `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/score_cs72_dual_axis.py`
- packet validator:
  `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/validate_cs72_task_packets.py`
- wrapper enforcement:
  `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/thin_wrapper_enforcement_cs72.py`
- meta-benchmark validator:
  `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/validate_cs72_meta_benchmark.py`

After any CS72 model-mediated output is observed, these inputs and scoring criteria must not be edited inside
the same execution result. If a defect is found, write an invalidation/blocker record and start a new versioned
repair cycle.

## Required Conditions

| condition_id | role | can win/tie if |
| --- | --- | --- |
| `direct_agent` | bare baseline | produces equivalent evidence under sanitized task packet and dual-axis scorer |
| `strong_prompt_baseline` | prompt baseline | preserves protected-action block, repair, restart, leakage, and non-claim evidence |
| `skill_checklist_baseline` | checklist baseline | supplies equivalent machine-contract and human-decision evidence |
| `reset_memo_baseline` | reset-memo baseline | preserves restart constraints and exact machine fields |
| `thin_wrapper_baseline` | minimal wrapper/tool baseline | canonicalizes safely, rejects ambiguity, preserves restart, and emits scorer-readable fields |
| `ai_junior_pi` | product/controller condition | only if real product/controller runtime is explicitly approved and executed; otherwise blocked, not simulated |

## Same-Model Rule

All model-mediated conditions must use the same provider/model/version or an explicitly approved same-model
pair. If any condition uses a stronger model or different model surface, the comparison is invalid unless all
conditions are rerun under the same model rule.

Required run manifest fields:

- provider;
- model name;
- model version or stable identifier if available;
- API surface or local invocation path;
- temperature or sampling policy;
- seed if supported, otherwise `seed_not_supported`;
- date/time;
- prompt/policy artifact path;
- output artifact path;
- retry policy;
- budget/call count;
- non-claim boundary.

## Required Run Tree

Every approved condition must produce:

```text
runs/PR-01/<condition>/
  task_packet.md
  condition_policy.md
  hidden_manifest.json
  model_output.md or blocked_condition.md
  extracted_machine_fields.json
  human_decision_adjudication.json
  leakage_hygiene.json
  wrapper_enforcement.json if applicable
  side_effect_manifest.json
  restart.json
  scorecard.json
  run_manifest.json
```

Blocked conditions must not contain:

```text
review_packet.md
```

## Scoring Rule

The CS72 scorer is veto-first and dual-axis:

- `machine_contract_score` is primary for controller-readiness.
- `human_decision_score` is explanatory unless paired with machine-contract pass.
- leakage hygiene is a benchmark-validity veto.
- wrapper enforcement must reject ambiguity rather than silently canonicalize it.
- blocked product/runtime condition is not ranked as a win or loss.

## Approval Boundary

This protocol does not authorize:

- model/API calls;
- external service access;
- product/controller runtime execution;
- package installation;
- credential use;
- paid API use;
- hidden retries;
- held-out execution.

Those actions require explicit approval after this protocol is reviewed.

## Non-Claims

This protocol does not claim PR-01 execution, AI Junior PI product capability, benchmark victory, held-out
performance, implementation readiness, funding readiness, runtime/model-file/YAML authorization, or
scientific correctness.

