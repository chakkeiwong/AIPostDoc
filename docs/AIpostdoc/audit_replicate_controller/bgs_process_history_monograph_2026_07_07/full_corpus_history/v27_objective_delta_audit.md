# V27 Objective-Delta Audit

Date: 2026-07-08

Baseline:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v26.tex
```

Current:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.tex
```

## Verdict

```text
PASS_DESIGN_DEPTH_DELTA_WITH_LONGFORM_COMPLETENESS_LIMIT
```

V27 is not merely a rebuild of V26. It preserves the V26 high-level book arc,
but materially rewrites the design part and front matter to address the new
critique: V26 fixed structure but left the proposed-fix/design chapters too
handwavy.

## Quantitative Delta

| Artifact | Lines | Words |
| --- | ---: | ---: |
| V26 TeX | 1,404 | 10,538 |
| V27 TeX | 2,010 | 13,691 |
| V26 PDF text | 1,517 | 12,039 |
| V27 PDF text | 2,342 | 16,932 |

PDF page count:

```text
V27 = 73 pages
```

## Body Delta

V27 adds or materially rewrites:

- front-matter explanation that V26 fixed structure but not design depth;
- failure-mode register sidecar;
- V27 failure-mode preflight;
- a new design chapter, `The Failure Register As Design Input`;
- a rewritten endpoint/invalid-stop mechanism with state fields, algorithm,
  verdicts, and kill tests;
- a rewritten objective-delta/report-readiness mechanism;
- a rewritten foundation/source gate mechanism;
- a rewritten candidate-tree/best-reconstruction mechanism;
- a rewritten evidence-class/validation-rung mechanism;
- a rewritten review-scope/reader-veto mechanism;
- a rewritten protected-action/safe-continuation mechanism;
- a one-command tool state-machine chapter with run-directory contract and
  minimum test suite;
- explicit residual-risk sections across the design part.

## Veto Checks

| Veto | Result |
| --- | --- |
| Metadata-only or PDF-only change | Pass: substantial body text added and rewritten. |
| V27 hides V26 failure | Pass: V26 is explicitly named as a useful but insufficient checkpoint. |
| Design remains slogans | Pass with implementation limit: mechanisms now specify contracts and tests; code implementation remains future work. |
| Raw artifact/page filler | Pass: no raw appendix filler added. |
| Product or final-truth overclaim | Pass: nonclaims preserved. |
| Final longform completion overclaim | Pass: V27 states it is not the final 100--200 page memoir. |

## Decision

V27 should replace V26 as the current process-history/tool-design checkpoint
because it repairs the specific V26 design-depth failure. It should not be
described as the final memoir or as implemented audit-replicate product
capability.
