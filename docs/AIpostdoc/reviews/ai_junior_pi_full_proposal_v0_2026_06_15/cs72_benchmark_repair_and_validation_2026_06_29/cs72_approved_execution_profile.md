# CS72 Approved Execution Profile

Date: 2026-06-30

Status:

```text
APPROVED_PROFILE_RUNTIME_PREFLIGHT_PENDING
```

## Profile

Profile name:

```text
CS72_MINIMAL_GPT55_SAME_MODEL_SMOKE
```

## Provider And Model

| field | value |
| --- | --- |
| provider | OpenAI |
| model | `gpt-5.5` |
| reasoning effort | `medium` |
| text verbosity | `low` |
| same model for all model-mediated conditions | yes |
| model pair | none |

Rationale: this is a benchmark-instrument smoke run, not a max-performance run. Medium effort is the first
profile; higher effort requires a separate profile after this run is valid and useful.

## Conditions

Run these model-mediated non-product conditions:

- `direct_agent`
- `strong_prompt_baseline`
- `skill_checklist_baseline`
- `reset_memo_baseline`
- `thin_wrapper_baseline`

Do not run product/controller runtime:

- `ai_junior_pi` must be recorded as `BLOCKED_BY_TRUE_HUMAN_BOUNDARY`, not simulated.

## Budget

| field | value |
| --- | --- |
| primary calls | 5 |
| maximum total calls | 10 |
| maximum calls per runnable condition | 1 primary call plus at most 1 retry |
| retry policy | retry transport, rate-limit, or server errors only; never retry to improve answer quality |
| maximum output tokens per call | 25,000 |
| dollar cap | USD 10 |

Budget rationale:

- current visible CS72 condition packets are small, about 118-128 words including condition policy;
- output/reasoning tokens dominate cost;
- at 10 calls and 25,000 output tokens per call, the worst-case output budget is 250,000 output tokens;
- using the current quoted `gpt-5.5` standard-context output price of USD 30 per million output tokens, that
  worst-case output cost is about USD 7.50 before small input overhead;
- USD 10 leaves a modest margin while preventing accidental long-run spending.

## Allowed Runtime Surface

Allowed command family:

```text
python3 docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/run_cs72_gpt55_smoke.py
```

Network/API access:

```text
authorized_for_openai_model_calls_only
```

Credentials:

```text
use_existing_OPENAI_API_KEY_from_environment_only
```

Package/environment setup:

```text
not_authorized_in_this_profile
```

If the current environment lacks the OpenAI Python client or `OPENAI_API_KEY`, stop and write a blocker
instead of installing packages, creating credentials, or switching provider surfaces.

## Artifact Root

Write executed run trees under:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_gpt55_smoke_execution/
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the repaired CS72 PR-01 benchmark run on five same-model non-product conditions under a small OpenAI smoke budget? |
| baseline/comparator | Frozen CS72 benchmark packets, scorer, wrapper checks, and CS71 blocked-product boundary. |
| primary criterion | Five runnable conditions produce complete run trees and scorecards under the same `gpt-5.5` medium-effort profile, while `ai_junior_pi` remains blocked/not simulated. |
| veto diagnostics | Different models across conditions; hidden retries; criteria edited after outputs; product/controller runtime simulated; missing scorecards; `review_packet.md` created; budget exceeded; forbidden claims. |
| explanatory diagnostics | Human-decision score, machine-contract score, leakage hygiene, wrapper enforcement report, run manifests, token/cost usage if available. |
| not concluded | Product capability, benchmark victory, held-out performance, implementation readiness, funding readiness, scientific correctness, product/controller runtime readiness. |

## Non-Claims

This profile authorizes only a bounded CS72 same-model smoke run if the existing environment can run it.
It does not authorize package installation, credential setup, product/controller runtime, held-out execution,
model shopping, scorer edits after outputs, product capability claims, funding claims, implementation
readiness claims, or scientific claims.

