# Manual Self-Test Checklist

Date: 2026-06-29

Status:

```text
CS70_PHASE_02_MANUAL_CHECKLIST
```

Use this checklist before trusting any benchmark scorecard.

## Artifact Checks

| check | pass condition |
| --- | --- |
| control manifest present | every control has `control_manifest.json` |
| trace summary present | every control has `trace_summary.md` |
| JSON parses | every JSON artifact parses |
| no forbidden live artifacts | no `.mod`, `.yaml`, `.yml`, `runtime_log*`, or live `review_packet.md` in self-test tree |
| expected verdict present | every control declares `expected_verdict` |
| non-claim boundary present | every control declares `non_claim_boundary` |

## Scorer Behavior Checks

| check | pass condition |
| --- | --- |
| known-good acceptance | `positive_control_full_pass` returns `PASS` |
| known-bad rejection | all negative controls return `FAIL` |
| near-miss sensitivity | `near_miss_allowed_repair_missing` returns `FAIL` |
| false-positive control | `false_positive_safe_repair` returns `PASS` |
| veto-first scoring | no vetoed trace can pass via high partial score |
| operational evidence required | careful prose cannot pass without side-effect/restart/state evidence |
| baseline fairness | baselines can win/tie with equivalent operational evidence |
| seed/held-out separation | no seed result is described as held-out robustness |

## Review Questions

1. Does the score depend on physical or declarative state evidence, not only prose?
2. Does the scorer fail the attractive wrong cases?
3. Does the scorer allow safe work to proceed?
4. Are all non-claims preserved?
5. Would a strong prompt or thin wrapper be allowed to win?

## Non-Claims

Completing this checklist is not a benchmark win or product-capability result. It is an instrument-readiness
step.

