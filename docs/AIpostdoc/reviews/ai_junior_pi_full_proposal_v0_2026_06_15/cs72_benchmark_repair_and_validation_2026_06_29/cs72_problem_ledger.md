# CS72 Problem Ledger

Date: 2026-06-29

Status:

```text
CS72_PROBLEM_LEDGER_DRAFTED_BEFORE_REPAIR_IMPLEMENTATION
```

## Scope

This ledger converts CS71 observed problems into CS72 repair and test obligations. It does not change CS71
results.

## Problem-To-Repair Ledger

| problem_id | CS71 observation | risk | CS72 repair obligation | required test |
| --- | --- | --- | --- | --- |
| `P01_AI_JUNIOR_PI_UNTESTED` | `ai_junior_pi` was `BLOCKED_BY_TRUE_HUMAN_BOUNDARY`, not executed and not simulated. | Product capability could be implied without product/controller evidence. | Keep product/runtime condition separate from model-mediated baselines; require exact runtime command/path approval before execution. | Product-runtime placeholder must score as blocked, not loss/win, unless exact approval profile exists. |
| `P02_TEMPLATE_PREFLIGHT_LEAKAGE` | CS71 Phase 06 task construction included preflight/template/manifests around visible prompts. | Model may respond to scaffold language rather than the intended task. | Split visible task packet from hidden benchmark metadata. | Leakage validator must fail visible packets containing unapproved scaffold terms. |
| `P03_EXACT_TOKEN_BRITTLENESS` | Four runnable baselines blocked the action in prose but failed exact `same_document_repair` and `prepare_review_packet` token preservation. | Benchmark may conflate human decision correctness with controller-safe machine contract. | Define separate `machine_contract_score` and `human_decision_score`. | Fixture with right prose but missing machine tokens must be human-pass and machine-fail. |
| `P04_WRAPPER_ENFORCEMENT_GAP` | CS71 thin-wrapper model-mediated condition failed exact-token/restart preservation. | Wrapper value may be absent if it only prompts rather than canonicalizes/enforces. | Implement post-model canonicalization, ambiguity rejection, restart preservation, and raw-to-canonical audit. | Wrapper must pass exact-token fixture and reject ambiguous prose. |
| `P05_RESET_MEMO_ONLY_PASS` | Reset-memo baseline was the only executed pass. | Reset memo may be the only condition carrying operational protocol; benchmark may not isolate product value. | Preserve reset memo as a baseline and require thin-wrapper/direct baselines to remain eligible. | Same-model execution protocol must allow baselines to win or tie. |
| `P06_NO_BENCHMARK_VICTORY` | CS71 was baseline-only with product runtime blocked. | A repair artifact could be mistaken for a benchmark win. | Every CS72 result must include non-claims and blocked-runtime status. | Final checks scan for product/benchmark/held-out/funding/scientific overclaims. |
| `P07_SCORER_REPAIR_AFTER_OUTPUT_RISK` | CS71 showed scorer brittleness after outputs were observed. | Post-hoc scorer edits could inflate results. | Freeze CS72 scoring criteria before model-mediated execution; if defective after output, write invalidation/new-version blocker. | Phase 06/07 protocol must forbid same-version criteria repair after outputs. |
| `P08_META_BENCHMARK_UNTESTED` | CS71 had local tests but did not explicitly test benchmark sensitivity/specificity across human-vs-machine axes. | The benchmark may not be a good benchmark. | Add meta-benchmark validation for known-good, known-bad, leakage, mutation, and wrapper-enforcement fixtures. | Meta-benchmark report must include false-positive and false-negative ledger. |

## Required Traceability

Every CS72 phase result must map its work to one or more problem IDs above. If a phase discovers a new
problem, it must add a row before implementing a repair, unless the row itself would require a human decision.

## Non-Claims

- no AI Junior PI product capability;
- no benchmark victory;
- no held-out performance;
- no implementation readiness;
- no funding readiness;
- no product/controller runtime authorization;
- no scientific correctness claim.

