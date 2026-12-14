# Refreshed Final BGS Report: B16 Candidate With Limits

Date: 2026-06-28

## Executive Verdict

The current strongest BGS report candidate is B16-with-limits. D132 gives B16
two independent long-replicate diagnostics that pass the report-candidate gate.
D125/D127 remains the validated restricted fallback.

This is not a claim of unique BGS truth.

## What Changed Since The Restricted Report

D127/D130 could only defend a restricted endpoint. D132 now supports a stronger
candidate: B16, the D115/D117-nominated full/shock candidate, passed the same
class of long-replicate checks used for the restricted endpoint, with longer
chains.

## B16 Long-Replicate Evidence

| seed  | steps | acceptance | min steps/(50 tau) | best log prob |
| ----- | ----- | ---------- | ------------------ | ------------- |
| 13221 | 12288 | 0.1864     | 0.8176             | -1027.7427    |
| 13222 | 12288 | 0.1882     | 0.8725             | -1027.8706    |

| gate                  | status        | evidence            |
| --------------------- | ------------- | ------------------- |
| B16 report support    | pass          | True                |
| replicate count       | pass          | 2                   |
| finite and moving     | pass          | True                |
| acceptance            | pass          | True                |
| tau reportable        | pass          | True                |
| best log-prob spread  | pass          | 0.1278              |
| watched spread/sd     | pass          | 0.0790              |
| posterior convergence | fail/nonclaim | tau strong is False |

## Restricted Fallback

The restricted fallback remains valid:

| item | status |
| --- | --- |
| D125 verdict | `D125_TWO_LONG_REPLICATE_RESTRICTED_REPORT_GATE_PASS_WITH_NONCLAIMS` |
| restricted report candidate | `True` |
| restricted tau reportable | `True` |
| D127/D130 report | validated earlier and retained as fallback |

## Current Code And Evidence Paths

| role                                  | path      | status                      |
| ------------------------------------- | --------- | --------------------------- |
| D134 plan                             | validated | full path in validation TSV |
| D132 result JSON                      | validated | full path in validation TSV |
| D132 close record                     | validated | full path in validation TSV |
| D132 senior readout                   | validated | full path in validation TSV |
| D132 B16 backend seed 13221           | validated | full path in validation TSV |
| D132 B16 backend seed 13222           | validated | full path in validation TSV |
| D125 restricted comparator JSON       | validated | full path in validation TSV |
| D127 previous final restricted report | validated | full path in validation TSV |
| D127 previous PDF                     | validated | full path in validation TSV |
| D131 CBL node table                   | validated | full path in validation TSV |
| D131 full54 row disposition           | validated | full path in validation TSV |
| D133 acceptance packet                | validated | full path in validation TSV |
| D133 validation JSON                  | validated | full path in validation TSV |

## Remaining Blockers

| blocker                     | status          | reason                                  |
| --------------------------- | --------------- | --------------------------------------- |
| active lamb_cbl             | blocked         | five-object CBL contract unresolved     |
| full Section 5/full 54      | not claimed     | D131 row disposition remains unresolved |
| posterior convergence       | not established | D132 tau-strong failed                  |
| shock extraction            | not authorized  | no shock gate after D132                |
| counterfactual readiness    | not authorized  | no counterfactual gate after D132       |
| QE/CBL headline replication | blocked         | active CBL and shock gates missing      |
| unique BGS truth            | not claimed     | report is resolved-or-blocked           |

## Final Interpretation

Use B16-with-limits as the lead current candidate in the BGS report. Keep
D125/D127 as the fallback. Do not treat D132 as a repair of active CBL, a full
Section 5 reconstruction, a convergence result, or a shock/counterfactual
replication.

## Required Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No full 54-parameter BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```
