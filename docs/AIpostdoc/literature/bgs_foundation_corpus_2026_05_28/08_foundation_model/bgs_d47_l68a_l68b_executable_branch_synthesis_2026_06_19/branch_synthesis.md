# D47 Branch Synthesis

Date: 2026-06-19

Plan:
`docs/plans/bgs_d47_l68a_l68b_executable_branch_synthesis_plan_2026_06_19.md`

Verdict:

```text
CLOSED_PASS_WITH_LIMITS_D47_MATCHED_L68_PYDSGE_COMPARATOR
```

## Decision

D47 supports the following updated posture:

```text
BGS_DOCUMENTED_PLANNING_LEADING_L68A_WITH_MATCHED_PYDSGE_EXECUTABLE_SUPPORT_AND_RETAINED_L68B_COMPARATOR
```

This is stronger than the pre-D46/D47 state because the source/Dynare
planning-leading L68-A lane now has matched pydsge executable-mechanics
evidence. It is not a final singleton BGS model and it does not demote L68-B.

## Matched Comparator Result

| diagnostic | L68-A package-local branch | L68-B official YAML branch |
| --- | ---: | ---: |
| setup status | `OK` | `OK` |
| dimensions | 54 | 54 |
| observables | 11 | 11 |
| common finite starts | 108 | 108 |
| common-start collection | 108 starts after 133 attempts | same starts |
| 5-step backend shape | `5 x 108 x 54` | `5 x 108 x 54` |
| finite backend log-probs | `540 / 540` | `540 / 540` |
| accepted moves | 95 | 93 |
| accepted fraction | 0.17592593 | 0.17222222 |
| backend mechanics gate | PASS | PASS |

Source YAML and data hashes were unchanged after the run.

## Likelihood Diagnostic

On the 108 common finite starts:

| statistic | L68-A | L68-B | L68-A minus L68-B |
| --- | ---: | ---: | ---: |
| median log probability | -47347.9978976422 | -47698.60563145498 | 125.3845586464704 |
| min log probability | -114673.31762640816 | -129840.75388699885 | -9422.324330019495 |
| max log probability | -23991.162790860624 | -23989.502522990788 | 15167.436260590694 |
| 5 percent quantile | -74160.37024518898 | -74390.67653730864 | -134.15227725575642 |
| 95 percent quantile | -30774.190636039286 | -31467.940284360713 | 2429.6720387480314 |

This diagnostic is not posterior evidence and is not a branch-truth criterion.
It is useful because it shows that, on a fair common finite-start set, L68-A is
not mechanically dominated or blocked by L68-B in the pydsge lane.

## Evidence Synthesis

| evidence family | current implication |
| --- | --- |
| Source/static branch map | L68-A remains source-static/planning-leading bank-held asset-base branch. |
| Official pydsge YAML | L68-B remains the official author-code YAML comparator. |
| Dynare D17-D24 | L68-B is dynamically visible but not a basic OBC threshold-pattern exception. |
| D29/D32 source authority | L68-B could not be demoted; singleton final model remains blocked by unresolved source authority. |
| D46 pydsge L68-A | L68-A package-local branch passes setup, finite-start filtering, and 5-step mechanics. |
| D47 matched pydsge comparator | L68-A and L68-B both pass the same setup/common-start/5-step mechanics contract. |

## Final-Candidate Gate

D47 does not justify `BGS_FINAL_MODEL`.

D47 does justify using `cand_l64a_l68a_eq8a` / `L64-A/L68-A/EQ8-A` as the
current documented planning-leading candidate with executable pydsge support,
while retaining L68-B as an official author-code executable comparator.

## Non-Claims

```text
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_CANDIDATE_FAMILY_PRUNING
NO_POSTERIOR_VALIDITY
NO_CONVERGENCE
NO_PARAMETER_ESTIMATE
NO_PYDSGE_DYNARE_EQUIVALENCE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_COUNTERFACTUAL_REPLICATION
NO_SHOCK_EXTRACTION
NO_HEADLINE_QE_CLAIM
```

## Next Frontier

The branch-promotion endpoint remains D32-style non-identifiability with a
planning-leading candidate. The next useful debugging work is not another
L68 mechanics ladder. It is:

```text
BGS_D48_POLICY_QE_CBL_VALIDATION_CONTRACT_AFTER_D47_MATCHED_L68_COMPARATOR
```

That next gate should turn the BGS policy/QE/CBL claims into explicit expected
variables, signs, shock paths, source anchors, and veto diagnostics before any
new policy-validation runtime.
