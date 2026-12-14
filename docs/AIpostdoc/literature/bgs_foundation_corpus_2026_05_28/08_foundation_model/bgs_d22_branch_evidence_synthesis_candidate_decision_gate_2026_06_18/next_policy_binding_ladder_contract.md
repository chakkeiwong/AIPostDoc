# D23 Policy-Binding/OBC Ladder Contract Draft

Date: 2026-06-18

## Objective

Run the next bounded runtime ladder on constrained-rate/OBC behavior, not only
mechanism observability. D23 should test whether branch choices change the
binding path when the policy-rate shock is deliberately placed near and beyond
the lower-bound threshold.

## Candidate Set

Selected:

```text
cand_l64a_l68a_eq8a
cand_l64b_l68a_eq8a
cand_l64a_l68b_eq8a
cand_l64a_l68a_eq8b
```

Reserve, not pruned:

```text
cand_l64b_l68b_eq8a
cand_l64a_l68b_eq8b
cand_l64b_l68a_eq8b
cand_l64b_l68b_eq8b
```

## Proposed Shock Ladder

Use the D14-D19 monetary scaling evidence and run a bounded policy shock ladder:

| label | `e_r` value | role |
| --- | ---: | --- |
| `m130` | -1.30 | nonbinding comparator below threshold |
| `m140` | -1.40 | near-threshold nonbinding comparator |
| `m145` | -1.45 | first-binding one-period comparator |
| `m150` | -1.50 | near-threshold binding robustness |
| `m175` | -1.75 | multi-period binding comparator |
| `m200` | -2.00 | stronger binding stress, still diagnostic |

The ladder should use isolated copies only, horizon/check-ahead 32, and the
same extraction field `oo_.occbin.simul.piecewise`.

## Evidence Contract For D23

| field | contract |
| --- | --- |
| question | Do source-favored and one-branch comparator candidates produce materially different constrained-rate binding paths and financial/QE/CBL signatures under a bounded monetary policy shock ladder? |
| baseline/comparator | `cand_l64a_l68a_eq8a` versus the three selected one-branch comparators. |
| primary criterion | parser/runtime success or classified blockers for 4 candidates x 6 shocks, plus binding-count/clamp/path signatures. |
| veto diagnostics | source/YAML edit, unplanned candidate equation edit, branch pruning, overclaiming policy validation, missing clamp check, missing extraction from `oo_.occbin.simul.piecewise`. |
| explanatory diagnostics | binding count, first binding period, max clamp error, policy/macro/financial/QE-CBL/capital maxima, L64/L68/EQ8 deltas. |
| not concluded | no policy IRF validation, no QE/CBL transmission validation, no empirical validity, no final BGS model, no branch truth. |

## Stop Conditions

Stop and write a blocker if:

```text
any required selected candidate cannot be generated as an isolated copy;
parser failure is not classifiable as a local package issue;
Dynare/OccBin failure repeats under same-file retry;
clamp extraction cannot verify binding periods;
the ladder would require source `.mod` or YAML edits;
```

## Non-Claims

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
