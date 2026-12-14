# D84 Phase Result

Date: 2026-06-24

Verdict:

```text
D84_PAPER_ZERO_MODE_PASS_REPLAY_BLOCKED_EXACT
D84B_REPLAY_SAVE_PROBE_BLOCKED
```

D84 repaired the D83-D86 H2/H3 generated-code and process-control problems.
Both source-backed paper-zero variants now have finite/PD 45-parameter mode
artifacts. Both matched replay variants print posterior/Laplace output but exit
`-11` before writing standard `results.mat`; D84B manual-save probes also fail
to reach post-estimation markers.

Next frontier:

```text
D85_REPLAY_RESULTS_MAT_SAVE_EXIT_MINUS_11_REPAIR
```

No posterior/economic comparison, shock/counterfactual work, final BGS truth, or
overall project completion is claimed.
