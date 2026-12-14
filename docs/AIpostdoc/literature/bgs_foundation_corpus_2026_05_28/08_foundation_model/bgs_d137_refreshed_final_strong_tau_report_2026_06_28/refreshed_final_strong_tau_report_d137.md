# Refreshed Final BGS Report: D136 Strong-Tau B16 Candidate

Date: 2026-06-28

## Executive Verdict

B16 is now the lead current BGS code/report candidate with explicit limits.
D136 appended 4096 package-local samples to each D132 B16 seed and both combined
chains passed the predeclared strong tau diagnostic gate.

This is stronger than D134, but it is still not a unique-BGS-truth claim.

## D136 Evidence

| seed  | old steps | new steps | combined steps | acceptance | min steps/(50 tau) | best log prob |
| ----- | --------- | --------- | -------------- | ---------- | ------------------ | ------------- |
| 13221 | 12288     | 4096      | 16384          | 0.1845     | 1.1242             | -1027.7427    |
| 13222 | 12288     | 4096      | 16384          | 0.1860     | 1.2742             | -1027.8623    |

| gate | status | evidence |
| --- | --- | --- |
| finite and moving | pass | `True` |
| acceptance | pass | `True` |
| strong tau | pass | `True` |
| best log-prob spread | pass | `0.1196` |
| watched spread/sd | pass | `0.0697` |

## What This Changes

D134 could only say B16 was a report candidate with a tau-strong limitation.
D136 removes that specific limitation under the project diagnostic contract:
the combined seed-specific chains now clear `min steps/(50 tau) >= 1.0`.

The D135 limited code/doc gate remains valid, but this D137 refresh supersedes
D134 as the reader-facing report candidate once validated.

## Restricted Fallback

The D125/D127 restricted endpoint remains the fallback. D125 verdict:
`D125_TWO_LONG_REPLICATE_RESTRICTED_REPORT_GATE_PASS_WITH_NONCLAIMS`. D135 limited endpoint pass:
`True`.

## Remaining Blockers

| blocker                                   | status         | reason                                              |
| ----------------------------------------- | -------------- | --------------------------------------------------- |
| active lamb_cbl                           | blocked        | five-object CBL contract unresolved                 |
| full Section 5/full 54                    | not claimed    | source-backed full-surface gate still absent        |
| posterior moments/economic interpretation | not claimed    | D136 is a diagnostic gate, not inference report     |
| shock extraction                          | not authorized | requires explicit shock gate                        |
| counterfactual readiness                  | not authorized | requires explicit counterfactual gate               |
| QE/CBL headline replication               | blocked        | requires active-CBL plus shock/counterfactual gates |
| unique BGS truth                          | not claimed    | report remains resolved-or-blocked with limits      |

## Required Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No full 54-parameter BGS truth.
No publication-grade posterior convergence claim.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```
