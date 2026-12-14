# BGS D112 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D112_MEAN_L_ACTIVE_VALUE_SOURCE_REQUIRED_NO_FREEZE
```

D112 closed the `mean_l` normalization ambiguity nominated by D111 as a
deterministic preflight only. The current D76/D110 projected mode has
`mean_l=-0.7970421298061325`. Setting `mean_l=0` lowers the pydsge log
probability by `1.7391520473256605` relative to that mode value. The best
coarse grid point tested, `mean_l=-1.0`, improves the log probability by only
`0.08566851395835329`.

## Interpretation

The evidence rejects a blind `mean_l=0` freeze. Even though the BGS `Lab` data
are already demeaned and the source YAML comment says `mean_l : 0 # demeaned
pre-estimation`, the active `mean_l` parameter is doing likelihood work in the
current restricted mechanics surface. It should remain active/watched unless a
later source/code/data contract proves a different labor measurement equation.

## Controller Failure Noted

The run stopped after writing result files even though D112's own plan required
the close condition to nominate D113 when safe next nodes remained. This was a
controller failure, not a scientific blocker. Phase close must not be treated as
overall BGS goal completion.

## Evidence

| item | value |
| --- | --- |
| D110 verdict | `D110_D107_CANDIDATE_STABLE_CURRENT_BEST_MECHANICS_SURFACE` |
| D111 verdict | `D111_MEAN_L_MEASUREMENT_CONTRACT_NODE_NOMINATED` |
| baseline log probability | `-1073.940336411267` |
| baseline likelihood | `-1034.7107655477923` |
| baseline prior | `-39.22957086347467` |
| `mean_l=0` log probability | `-1075.6794884585927` |
| `mean_l=0` delta | `-1.7391520473256605` |
| best grid point | `mean_l=-1.0` |
| best grid delta | `+0.08566851395835329` |

## Non-Claims

```text
no sampler runtime in D112
no source YAML/data/model edit
no posterior convergence
no posterior validity
no final BGS truth
no final code/doc gate pass
no authorization to freeze mean_l
```

## Next Frontier

```text
D113_NOMINAL_POLICY_OR_CURRENT_BEST_REPORT_CONSOLIDATION
```

D113 should work backward from the final code/doc gates. Since `mean_l=0` is
not supported, the next safe node is a source/code anchored nominal-policy,
price-markup, and labor-preference residual profile for `rho_r`, `rho_p`,
`rho`, `phi_pi`, and `sig_l`, followed by either a justified runtime repair
node or a current-best restricted candidate report with explicit blockers.
