# Senior PI B16 Acceptance Packet D133

Date: 2026-06-28

## One-Sentence Verdict

Refresh the current BGS final report around B16 as the strongest current
report candidate, with explicit limits. Keep D125/D127 as the validated
restricted fallback.

## Why This Changes The Previous Endpoint

D127/D130 was an honest restricted endpoint. D132 adds stronger evidence: B16,
the D115/D117-nominated full/shock candidate, now has two independent long
replicates that pass the report-candidate diagnostic gate.

## B16 Evidence

| seed  | steps | acceptance | min steps/(50 tau) | best log prob |
| ----- | ----- | ---------- | ------------------ | ------------- |
| 13221 | 12288 | 0.1864     | 0.8176             | -1027.7427    |
| 13222 | 12288 | 0.1882     | 0.8725             | -1027.8706    |

| gate | value |
| --- | --- |
| D132 verdict | `D132_B16_LONG_REPLICATES_SUPPORT_REPORT_CANDIDATE_WITH_LIMITS` |
| B16 report support | `True` |
| best log-prob spread | `0.1278` |
| worst watched spread/sd | `0.0790` |
| tau reportable | `True` |
| tau strong/convergence | `False` |

## Restricted Fallback

| item | status |
| --- | --- |
| D125 verdict | `D125_TWO_LONG_REPLICATE_RESTRICTED_REPORT_GATE_PASS_WITH_NONCLAIMS` |
| restricted report candidate | `True` |
| restricted tau reportable | `True` |
| D127/D130 report | validated earlier, retained as fallback |

## Recommendation

Use D132/B16 as the current strongest report candidate with limits. The final
reader-facing document should say that the project has moved beyond the earlier
restricted-only endpoint, but it should also keep the restricted endpoint as the
fallback and preserve all active-CBL/full-truth nonclaims.

## Remaining Blockers

| blocker | status |
| --- | --- |
| active `lamb_cbl` | blocked by the five-object CBL contract |
| full Section 5/full 54 | not claimed |
| posterior convergence | not established; D132 tau-strong failed |
| shock extraction | not authorized |
| counterfactual readiness | not authorized |
| QE/CBL headline replication | blocked |
| unique BGS truth | not claimed |

## Required Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```

## Next Action

Write or refresh the final senior-PI-readable report/PDF so its lead candidate
is B16-with-limits, and then validate every referenced path and nonclaim before
any overall completion claim.
