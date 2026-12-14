# Senior PI Readout: D132 B16 Full/Shock Long-Replicate Gate

Date: 2026-06-28

## One-Sentence Verdict

D132 nominates B16 as the strongest current report candidate, with explicit limits. It still does not repair active lamb_cbl, full Section 5 BGS truth, posterior convergence, shock extraction, counterfactuals, or QE/CBL headline replication.

## What Was Tested

D132 tested B16, the strongest surviving source/comparator-backed full/shock
candidate, against the same class of long-replicate evidence that made the
D125 restricted endpoint reportable.

## D132 Diagnostics

| label                         | seed  | steps | walkers | finite | acceptance | max tau  | min steps/(50 tau) | best log prob |
| ----------------------------- | ----- | ----- | ------- | ------ | ---------- | -------- | ------------------ | ------------- |
| d132_b16_tau_ext1_64w12288_4p | 13221 | 12288 | 64      | True   | 0.1864     | 300.5922 | 0.8176             | -1027.7427    |
| d132_b16_tau_ext2_64w12288_4p | 13222 | 12288 | 64      | True   | 0.1882     | 281.6845 | 0.8725             | -1027.8706    |

## Gate Result

| gate                     | status | evidence                                  |
| ------------------------ | ------ | ----------------------------------------- |
| replicate count >= 2     | pass   | 2                                         |
| finite and moving        | pass   | True                                      |
| acceptance above floor   | pass   | True                                      |
| tau reportable           | pass   | True                                      |
| best log-prob spread     | pass   | 0.1278                                    |
| watched-parameter spread | pass   | 0.0790                                    |
| tau strong/convergence   | fail   | explanatory only; not a convergence claim |

## How This Changes The Board

| issue | status after D132 |
| --- | --- |
| B16 full/shock report candidate | `D132_B16_FULL_SHOCK_REPORT_CANDIDATE_WITH_LIMITS` |
| D125/D127 restricted endpoint | remains the validated fallback and current honest endpoint unless B16 is accepted in a refreshed report |
| active `lamb_cbl` | still blocked as a separate model-design issue |
| no-CBL Appendix-J branch | robustness-only, not main BGS completion |
| posterior convergence | not claimed |
| shock/counterfactual/QE headline replication | not authorized |

## Decision Needed Later

The next senior-PI decision is not whether D132 proves unique BGS truth. It is
whether the final report should remain the D127 restricted endpoint or be
refreshed to name B16 as the strongest current report candidate with the same
explicit nonclaims.
