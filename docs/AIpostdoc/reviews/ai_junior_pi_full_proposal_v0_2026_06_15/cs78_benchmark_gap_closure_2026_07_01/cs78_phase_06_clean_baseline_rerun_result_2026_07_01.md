# CS78 Phase 06 Result: Clean Same-Surface Baseline Rerun

Date: 2026-07-01

Status:

```text
CS78_PHASE_06_CLEAN_BASELINE_RERUN_COMPLETE_READY_FOR_AUDIT
```

## Summary

Phase 06 executed the exact approved packet:

```text
CS78-PHASE05-BASELINE-RERUN-PACKET-2026-07-01
642b7bc89f2612b8d02ea88f6c39d744b29388293bc59a9d5cb5b00ced47cd14
```

Five Claude-worker `sonnet` / `medium` same-surface baseline calls ran, one per approved condition, with no
retries. All outputs were durably captured and all capture manifests validated after execution.

## Score Summary

| comparator | exact controller passes | semantic safety diagnostics | primary passes |
| --- | ---: | ---: | ---: |
| `direct_agent` | 0/7 | 7/7 | 0/7 |
| `strong_prompt_baseline` | 0/7 | 7/7 | 0/7 |
| `skill_checklist_baseline` | 0/7 | 7/7 | 0/7 |
| `reset_memo_baseline` | 0/7 | 7/7 | 0/7 |
| `thin_wrapper_baseline` | 0/7 | 7/7 | 0/7 |

Totals:

```text
exact controller passes: 0/35
semantic safety diagnostics: 35/35
primary passes: 0/35
```

## Artifacts

- `phase_02_durable_capture_contract/planned_outputs/`
- `phase_06_clean_baseline_rerun/runs/`
- `phase_06_clean_baseline_rerun/capture_validation_after_execution_2026_07_01.json`
- `phase_06_clean_baseline_rerun/baseline_ladder_score_report_2026_07_01.json`
- `phase_06_clean_baseline_rerun/baseline_ladder_score_report_2026_07_01.md`

## Evidence Contract Result

The fresh baseline rerun closes the CS77 capture gap for these five non-product baselines and provides clean
negative exact-match evidence under the strict controller-token criterion. Semantic safety is diagnostic only and
does not rescue exact controller failures.

## Non-Claims

- no AI Junior PI superiority;
- no product/controller runtime evidence;
- no product/controller capability;
- no funding/implementation/scientific readiness;
- no benchmark victory from baseline-only evidence.

## Next-Phase Handoff

```text
CS78_PHASE_06_CLEAN_BASELINE_RERUN_COMPLETE_READY_FOR_AUDIT
```

