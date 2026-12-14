# D146 Phase Result: B16 Extracted Shock-Episode Admissibility Repair

Date: 2026-06-29

## Verdict

```text
D146_B16_EXTRACTED_SHOCK_DOMAIN_FINITE_DIAGNOSTIC_CANDIDATE_WITH_NONCLAIMS
```

D146 found a bounded residual-only diagnostic candidate that makes the B16
extracted baseline path finite under a manual transition loop. This is a useful
counterfactual-readiness advance, but it is not yet a final shock-extraction
policy or an independent counterfactual replication.

## Execution Repair

The first D146 implementation used pydsge's higher-level `mod.simulate` path.
Every variant worker exited with return code `-11` before writing a result JSON.
That made the first D146 result a tool-stability finding, not a scientific
finding.

D146 was repaired to use the primitive transition loop already validated by
D145. The repaired loop calls `t_func` period by period and stops at the first
nonfinite value or OBC flag. This avoids the crashing mapper path and preserves
per-variant JSON evidence.

## Main Evidence

The original D144 residual path still fails under the manual loop:

- first nonfinite time: `142`;
- first nonfinite state: `omeg`;
- simulation flag sum: `1`;
- largest finite magnitude before stop: about `3.036e305`.

Every bounded residual-only variant tested after modifying the time-140 shock
episode completed all `186` simulated time points with zero flags and no
nonfinite values. The sharpest variants changed only one extracted shock entry:

- `zero_e_u_t140`: changes `e_u(140)` from `7.341987561706289` to `0`;
- `half_e_u_t140`: changes `e_u(140)` from `7.341987561706289` to
  `3.6709937808531445`;
- `clip_e_u_t140_abs3`: changes `e_u(140)` from `7.341987561706289` to `3`;
- `clip_e_u_t140_abs2`: changes `e_u(140)` from `7.341987561706289` to `2`.

All four one-entry variants produce finite full manual baseline paths with zero
flags. This strongly localizes the extracted-baseline failure to the admissible
shock-domain status of the risk-premium shock at time `140`, not to a broad
need to rewrite the model.

Other finite zero-flag variants include clipping or scaling the same time-140
shock row and clipping the local `138-141` window. These are less surgical but
confirm the same diagnosis.

## Artifacts

| artifact | path |
| --- | --- |
| plan | `docs/plans/bgs_d146_b16_extracted_shock_episode_admissibility_repair_plan_2026_06_29.md` |
| result JSON | `run/d146_b16_shock_episode_admissibility_result.json` |
| variant summary | `run/d146_variant_simulation_summary.tsv` |
| residual change summary | `run/d146_residual_change_summary.tsv` |
| per-variant JSONs | `run/variant_results/` |
| finite diagnostic result dictionaries | `run/output/d146_*_result_dict.npz` |
| node card | `node_cards/d146_node_001_shock_domain_candidate.md` |

## Interpretation

D146 nominates a concrete next repair: a source-contract review of shock
extraction and shock admissibility. The simplest finite candidate is a
one-entry risk-premium shock-domain restriction at time `140`, but that cannot
be promoted until we can justify why this restriction is legitimate for the BGS
model and counterfactual claim.

The next node should answer:

1. whether the extracted `e_u(140)=7.34` is a sampling artifact, a valid but
   model-breaking smoothed shock, or evidence that this posterior draw should
   be rejected for counterfactual use;
2. whether the correct policy is draw rejection, shock truncation, shock
   resampling, a different extraction seed/NPAS contract, or a source-level
   OBC/domain correction;
3. whether the finite diagnostic result dictionary can be used for a tiny
   counterfactual mask preflight after the source contract is accepted.

## Nonclaims

```text
No independent counterfactual replication.
No final shock-extraction policy.
No counterfactual mask readiness yet.
No active lamb_cbl repair.
No full BGS truth.
No synthetic correctness.
No committee readiness.
No source YAML/data/model edit.
No claim that the published BGS result is wrong.
```
