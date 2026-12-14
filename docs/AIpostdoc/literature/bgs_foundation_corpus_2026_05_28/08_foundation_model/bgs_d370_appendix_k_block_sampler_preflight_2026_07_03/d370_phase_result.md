# D370 Phase Result: Appendix K Block Sampler Preflight

Date: 2026-07-03 HKT

Verdict: `D370_APPENDIX_K_BLOCK_SAMPLER_PREFLIGHT_RUNS_NO_BREAKTHROUGH`

D370 tested family-block sampler updates motivated by D369. It is a bounded preflight, not a publication-grade posterior run.

## Chain Summary

- seed `37001`: acceptance `0.8191176470588235`, finite `0.9845588235294118`, guard `0.0`, best gain `0.0`
- seed `37002`: acceptance `0.8132352941176471`, finite `0.9801470588235294`, guard `0.0`, best gain `0.0`
- seed `37003`: acceptance `0.8014705882352942`, finite `0.9875`, guard `0.0`, best gain `0.03078027219237356`
- seed `37004`: acceptance `0.8235294117647058`, finite `0.9941176470588236`, guard `0.0`, best gain `0.06116547970270858`

R-hat proxy pass count: `1/54`.

## Route Decision

- Route: `appendix_k_block_sampler_preflight_runs_but_no_coherence_breakthrough`
- Status: `runs_no_breakthrough`
- Evidence: finite=True moving=True guard_ok=True best_gain=0.06116547970270858 rhat_pass=1/54 zero_blocks=0
- Next action: report full54 mixing/nonidentification blocker or design stronger transformed sampler

## Nonclaims

D370 does not certify posterior convergence, Appendix K replication, Dynare agreement, final BGS truth, or committee readiness.
