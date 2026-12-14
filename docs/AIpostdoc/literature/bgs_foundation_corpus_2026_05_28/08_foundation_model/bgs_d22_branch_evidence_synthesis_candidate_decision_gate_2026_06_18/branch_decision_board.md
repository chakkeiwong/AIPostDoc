# D22 Branch Decision Board

Date: 2026-06-18

## Decision

D22 preserves the planning-leading candidate:

```text
cand_l64a_l68a_eq8a
```

It does not certify that candidate as the final BGS model. It says only that
the next policy-binding/OBC ladder should start from the source-favored branch
vector and include one-branch stress comparators for the branch dimensions that
D17-D21 showed are dynamically relevant.

## Branch Evidence Summary

| branch | source status | D17-D21 runtime status | D22 decision |
| --- | --- | --- | --- |
| L64-A | planning-leading source/code-witness branch | baseline side of the largest monetary-shock financial hotspot | keep as planning-leading |
| L64-B | printed-source stress branch | large financial/intermediary stress signature; D21 max L64 financial delta 2.92608963104 | mandatory stress comparator |
| L64-C | C.75 identity/timing source boundary | not executable as a finite candidate | retain as source-boundary blocker |
| L68-A | source-favored bank-held asset-base branch | baseline side of D21 L68 mechanism deltas | keep as planning-leading |
| L68-B | YAML-total asset-base comparator | material QE-bond/QE-capital financial comparator; D21 max L68 `mu_p1` delta 1.57893356747 | mandatory stress comparator |
| EQ8-A | BGS/YAML capital-law factor branch | D20-observable investment branch; D21 silent under mechanism shocks | keep as planning-leading |
| EQ8-B | SW/Pfeifer no-factor comparator | observable under direct investment shocks, not under D21 mechanism shocks | lower-priority investment-channel comparator |

## Candidate Decision Board

| candidate | D22 status | reason |
| --- | --- | --- |
| `cand_l64a_l68a_eq8a` | SELECT | planning-leading source-favored candidate |
| `cand_l64b_l68a_eq8a` | SELECT | isolates mandatory L64-B stress branch |
| `cand_l64a_l68b_eq8a` | SELECT | isolates mandatory L68-B comparator branch |
| `cand_l64a_l68a_eq8b` | SELECT | isolates EQ8-B investment-channel comparator |
| `cand_l64b_l68b_eq8a` | RESERVE | combined L64/L68 stress if isolated stress rows disagree |
| `cand_l64a_l68b_eq8b` | RESERVE | combined L68/EQ8 comparator if policy ladder suggests EQ8 interaction |
| `cand_l64b_l68a_eq8b` | RESERVE | combined L64/EQ8 comparator if policy ladder suggests EQ8 interaction |
| `cand_l64b_l68b_eq8b` | RESERVE | all-comparator stress corner |

## Why This Is The Right Next Move

D17-D21 answered different pieces of the branch map:

- D17/D19: L64-B is the main monetary-shock financial stress branch; binding
  counts stay matched, but `mu` and `n` signatures move sharply.
- D18: L64-A remains the planning lead because its timing-complement logic is
  source/code-witness favored; L64-B remains a printed-source stress branch.
- D20: EQ8 matters when directly hit by investment shocks, so EQ8-B cannot be
  erased merely because it is silent under monetary shocks.
- D21: L64 and L68 matter for lambda-k/QE/CBL mechanism signatures; EQ8 is
  silent for those mechanism shocks.

Therefore D23 should not run only the planning-leading candidate. It should run
the planning lead plus one-branch isolated comparators, so that a policy-binding
result can be interpreted if L64, L68, or EQ8 changes the constrained-rate path.

## Non-Claims

```text
NO_CANDIDATE_FAMILY_PRUNING
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BGS_CORRECTNESS_CLAIM
```
