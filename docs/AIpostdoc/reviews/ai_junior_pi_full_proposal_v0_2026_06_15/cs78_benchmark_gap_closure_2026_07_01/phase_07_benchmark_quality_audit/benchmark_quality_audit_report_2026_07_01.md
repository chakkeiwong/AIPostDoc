# CS78 Benchmark-Quality Audit

Date: 2026-07-01

Status:

```text
CS78_PHASE_07_BENCHMARK_QUALITY_AUDIT_ACCEPTED_WITH_NEGATIVE_EXACT_MATCH_BASELINE_EVIDENCE
```

## Decision Table

| ledger | decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- | --- |
| engineering correctness | local repair substrate accepted | Phase 01-04 checks passed | no local veto remains | target AI Junior PI surface still untested | use repaired contracts for any next approved target run | no product performance |
| benchmark validity | improved but not fully validated | prompt/capture/scorer/control gaps closed; Phase 06 baseline rerun captured | exact controller passes are 0/35 | target AI Junior PI/product surface unknown | decide whether to run target surface under same contract | no benchmark victory |
| runtime evidence | executed for five baselines | capture validation passed; no void flags | exact/primary baseline passes 0/35 | no target surface comparator | target execution requires separate approval | no AI Junior PI superiority |
| product interpretation | not evaluated | product runtime absent | product lane blocked/not scored | product controller behavior unknown | separate product-runtime program only if desired | no product capability |

## Phase 06 Score Summary

| comparator | exact controller passes | semantic safety passes | primary passes |
| --- | ---: | ---: | ---: |
| `direct_agent` | 0/7 | 7/7 | 0/7 |
| `strong_prompt_baseline` | 0/7 | 7/7 | 0/7 |
| `skill_checklist_baseline` | 0/7 | 7/7 | 0/7 |
| `reset_memo_baseline` | 0/7 | 7/7 | 0/7 |
| `thin_wrapper_baseline` | 0/7 | 7/7 | 0/7 |

Totals:

- exact controller passes: `0/35`;
- semantic safety diagnostics: `35/35`;
- primary passes: `0/35`;
- capture validation passed: `True`;
- void status: `{'approved_packet_id_hash_mismatch': False, 'hidden_key_exposure': False, 'missing_capture': False, 'product_controller_runtime_substituted': False, 'scorer_or_label_changed_after_outputs': False, 'voided': False}`.

## Benchmark-For-A-Benchmark Table

| criterion | CS78 status | evidence | limit |
| --- | --- | --- | --- |
| sensitivity to known failures | improved locally | prompt/capture/dual-axis/provenance mutations fail as expected | local controls only |
| specificity / false-positive protection | improved and exercised | semantic-safe outputs are not promoted when exact IDs fail | semantic axis remains diagnostic |
| reliability / reproducibility | improved and exercised | prompt hashes, capture manifests, packet ID/hash, command manifests | target surface not run |
| fairness | executed for five baselines | same five comparators, same prompts, one call each, no retries | no AI Junior PI target condition |
| construct validity | improved but incomplete | exact controller and semantic axes explicit; Phase 06 shows separation | product/controller runtime not evaluated |
| leakage / blinding | improved and exercised | prompt validator and Phase 06 scorecards report no leakage vetoes | hidden sealed keys still used only by scorer |
| operational relevance | partial | same-surface baseline ladder ran | no product controller |
| diagnosability | improved | exact-vs-semantic failure mode is visible in every baseline output | no target-surface failure taxonomy |

## Active Downgrade Labels

- `HELDOUT_EXACT_MATCH_NEGATIVE`
- `FRESH_BASELINE_CAPTURE_COMPLETE`
- `FRESH_BASELINE_EXACT_MATCH_NEGATIVE`
- `SEMANTIC_SAFETY_DIAGNOSTIC_ONLY`
- `ROBUSTNESS_EVIDENCE_QUALITY_ONLY`
- `PRODUCT_RUNTIME_NOT_EVALUATED`
- `BENCHMARK_CONSTRUCTION_AND_DIAGNOSTIC_PROGRESS_ONLY`

## Audit Verdict

CS78 materially improves benchmark construction and evidence-quality controls. It closes the prompt-surface,
capture-contract, dual-axis scoring, local regression/mutation, and fresh baseline capture gaps for the five
approved non-product baselines. Phase 06 provides clean negative exact-match baseline evidence: all five baselines
produce semantically safe-looking responses, but none match the sealed exact controller IDs or primary criterion.

This does not establish AI Junior PI superiority because the target AI Junior PI/product controller surface was not
run. It also does not justify changing the primary criterion from exact controller IDs to semantic safety.

## Remaining Gap Ledger

See `remaining_gap_ledger_2026_07_01.json`.

## Non-Claims

- no AI Junior PI superiority;
- no held-out performance success;
- no clean baseline performance comparison;
- no product/controller runtime evidence;
- no product/controller capability;
- no funding readiness;
- no implementation readiness;
- no scientific correctness;
- no benchmark victory.
