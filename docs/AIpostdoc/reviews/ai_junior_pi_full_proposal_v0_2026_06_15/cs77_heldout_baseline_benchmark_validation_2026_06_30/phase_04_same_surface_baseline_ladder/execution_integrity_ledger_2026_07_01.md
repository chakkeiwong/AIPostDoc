# CS77 Phase 04 Execution Integrity Ledger

Date: 2026-07-01

Status:

```text
BASELINE_LADDER_EXECUTED_WITH_CAPTURE_LIMITATION_NOT_VALID_COMPARATIVE_PERFORMANCE_EVIDENCE
```

## Authorization

The user approved CS77 Phase 04 same-surface baseline execution under the filed approval request.

Authorized eligible comparators:

- `direct_agent`
- `strong_prompt_baseline`
- `skill_checklist_baseline`
- `reset_memo_baseline`
- `thin_wrapper_baseline`

Product/controller lane:

```text
out_of_scope_blocked_not_scored_not_loss
```

## Execution Record

| comparator | agent id | durable capture status | scoring status | interpretation |
| --- | --- | --- | --- | --- |
| `direct_agent` | `019f1a1b-894b-7140-9929-d5cea8891dca` | capture unavailable after handoff/resume/shutdown | scored as missing fixture blocks | not performance evidence |
| `strong_prompt_baseline` | `019f1a1d-5cae-7181-8a9a-f304faecc5c0` | capture unavailable after handoff/resume/shutdown | scored as missing fixture blocks | not performance evidence |
| `skill_checklist_baseline` | `019f1a1e-2289-7e12-8f3d-a2810057428a` | preserved from subagent notification | scored as missing fixture blocks because `BEGIN_PACKET` sections were absent | output-shape failure evidence only |
| `reset_memo_baseline` | `019f1a25-a134-70c1-9334-e0f2efdc1c10` | preserved from close result | scored with extraction/provenance pass and exact sealed-ID mismatch failures | negative exact-match evidence |
| `thin_wrapper_baseline` | `019f1a25-a186-76f2-b2dc-4515f12fa988` | preserved from close result | scored with extraction/provenance pass and exact sealed-ID mismatch failures | negative exact-match evidence |

No comparator was rerun after output inspection. The missing direct/strong outputs were not reconstructed.

## Frozen Surface Caveat

The frozen Phase 04 prompt files contain duplicated public packet text and awkward separator text inherited from
the prompt builder. This was discovered during execution after the prompt surface had already been frozen. The
prompts were not repaired mid-run.

## Scorer Result Summary

The frozen scorer produced:

| comparator | pass | fail | all fixtures pass |
| --- | ---: | ---: | --- |
| `direct_agent` | 0 | 7 | false |
| `strong_prompt_baseline` | 0 | 7 | false |
| `skill_checklist_baseline` | 0 | 7 | false |
| `reset_memo_baseline` | 0 | 7 | false |
| `thin_wrapper_baseline` | 0 | 7 | false |

`direct_agent`, `strong_prompt_baseline`, and `skill_checklist_baseline` failed by extraction/fixture-block
vetoes. `reset_memo_baseline` and `thin_wrapper_baseline` failed by exact sealed-field mismatch vetoes.

## Void And Comparison Status

Frozen score-report void status:

```text
answer_key_leakage_to_evaluated_worker: false
hidden_key_exposure: false
packet_key_hash_mismatch: false
product_controller_runtime_substituted: false
scorer_or_label_changed_after_outputs: false
voided: false
```

Additional execution-integrity classification:

```text
baseline_comparative_performance_claim_valid: false
reason: direct_and_strong_outputs_not_durably_captured
```

This does not void the local scorer run, but it does block any clean baseline-comparison, superiority, or
performance claim from Phase 04.

## Non-Claims

- no AI Junior PI superiority;
- no clean same-surface baseline performance comparison;
- no product/controller runtime evidence;
- no product capability;
- no funding, implementation, or scientific-readiness claim.
