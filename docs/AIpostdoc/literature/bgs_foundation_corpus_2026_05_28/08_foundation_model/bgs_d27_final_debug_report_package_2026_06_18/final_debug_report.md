# BGS Reconstruction Debug Report

Date: 2026-06-18

## Executive Summary

The current BGS reconstruction endpoint is:

```text
BGS_DOCUMENTED_PLANNING_LEADING_CANDIDATE_WITH_FINITE_COMPARATOR_FAMILY
```

The planning-leading candidate is:

```text
cand_l64a_l68a_eq8a
```

This is not a final BGS model. The current evidence supports a documented
planning-leading candidate plus a retained finite comparator family. It does
not support branch truth, a singleton corrected model, policy IRF validation,
QE/CBL transmission validation, pydsge validation, empirical replication, or
BGS correctness.

The useful thing we now have is a controlled finite-family reconstruction:
eight executable finite candidates, one source-favored planning lead, seven
retained comparators/stress branches, a non-executable L64-C source-boundary
problem, and a D17-D24 diagnostic map showing which branch ambiguities matter
under monetary, investment, lambda-k/QE/CBL, and policy-binding shocks.

## Source And Branch Hierarchy

The planning-leading branch vector is:

```text
L64-A: official-code/Euler negative lagged deposit-return banker SDF branch
L68-A: source-favored bank-held new-bank asset base
EQ8-A: BGS/YAML capital-law investment-shock factor branch
```

The retained finite alternatives are:

```text
L64-B: printed-source positive/deposit-return stress branch
L68-B: QE/asset-base comparator branch
EQ8-B: investment-channel comparator branch
```

The non-executable boundary item is:

```text
L64-C_C75_IDENTITY_TIMING_HAZARD
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
```

L64-C is not a ninth finite `.mod` candidate. It remains a source-boundary
timing/identity hazard until a precise executable equation contract exists.

The source hierarchy favors `cand_l64a_l68a_eq8a`, but the runtime diagnostics
do not turn that favoring into branch truth. The correct use of the lead is
planning, reporting, and future validation, not final-model certification.

## Candidate Family

All eight finite candidates remain live:

| candidate | D27 role | current interpretation |
| --- | --- | --- |
| `cand_l64a_l68a_eq8a` | planning-leading, not final | source-favored branch vector and current reporting lead |
| `cand_l64a_l68a_eq8b` | retained EQ8 investment comparator | EQ8-B is observable under direct investment shocks |
| `cand_l64a_l68b_eq8a` | retained L68 comparator | L68-B gives modest but real financial/mechanism effects |
| `cand_l64a_l68b_eq8b` | retained combined comparator | L68-B plus EQ8-B reserve corner |
| `cand_l64b_l68a_eq8a` | retained L64 stress comparator | L64-B produces the large financial stress signature |
| `cand_l64b_l68a_eq8b` | retained combined comparator | L64-B stress plus EQ8-B investment branch |
| `cand_l64b_l68b_eq8a` | retained combined comparator | L64-B stress plus L68-B mechanism branch |
| `cand_l64b_l68b_eq8b` | retained all-comparator survivor | all three finite alternatives combined |

The key discipline is:

```text
NO_CANDIDATE_FAMILY_PRUNING
```

D17-D24 did not justify deleting any finite branch. They clarified roles.

## Runtime And Diagnostic Evidence Map

D17 transferred the OccBin diagnostic adapter to the planning-leading candidate
plus three one-branch-away comparators. All parser and runtime checks passed.
The lower-bound binding counts matched across those candidates. The important
signal was not a binding-count difference; it was the financial response. L64-B
produced a much larger financial/intermediary stress signature, L68-B produced
a smaller but visible shift, and EQ8-B was silent under the `e_r` monetary-only
diagnostic.

D18 explained the L64 result. L64-A preserves a deposit-Euler timing-complement
pattern, while L64-B loses that complement and amplifies the financial stress
path. This strengthens L64-A as planning lead but does not certify it as true.
L64-B remains a mandatory stress comparator, and L64-C remains a source-boundary
problem.

D19 ran the all-eight finite-candidate monetary interaction ladder. All parser
and runtime checks passed. The L64-B stress signature persisted across L68/EQ8
corners with unchanged binding counts. EQ8 remained silent under the `e_r`-only
ladder, so the correct conclusion was not that EQ8 is irrelevant. The correct
conclusion was that the shock design did not excite EQ8.

D20 targeted EQ8 with direct investment shocks. All parser and runtime checks
passed. EQ8-A and EQ8-B separated cleanly under `e_i` shocks, and all candidates
remained nonbinding under the small investment-shock ladder. This reclassified
the earlier EQ8 silence as a shock-design limitation and kept EQ8-B as an
investment-channel comparator.

D21 targeted lambda-k, QE-bond, QE-capital, and CBL mechanism shocks. All 64
parser preflights passed. One first-pass run failed with a wrapper-style
workspace issue, but the same isolated file retried successfully; effective
runtime and extraction status was 64 of 64. The mechanism shocks were
nonbinding for all candidates. L64 and L68 affected financial/mechanism
signatures, especially in the QE-capital/lambda-k and QE-bond/QE-capital
directions. EQ8 was silent under these mechanism shocks.

D22 synthesized the branch evidence. It preserved all eight finite candidates,
selected the planning lead plus three one-branch comparators for the next
policy-binding ladder, and reserved the combined corners rather than pruning
them.

D23 ran the policy-binding/OBC ladder for the planning lead and one-branch
comparators. All 24 parser, runtime, and extraction checks passed. The binding
transition was branch-invariant in the selected set:

```text
m130, m140: nonbinding
m145, m150: one-period binding at period 2
m175, m200: three-period binding starting at period 1
```

L64-B still produced the large financial stress signature. L68-B remained
modest but visible. EQ8-B remained silent under the policy-binding monetary
ladder.

D24 checked the reserve combined corners. All 12 parser, runtime, and
extraction checks passed. The reserve corners matched the D23 binding pattern
for the essential subset:

```text
m140: nonbinding
m145: one-period binding at period 2
m175: three-period binding starting at period 1
```

No combined-corner exception to the diagnostic policy-binding threshold pattern
was found.

D25-D26 converted the diagnostic evidence into a report posture. D25 wrote the
finite-family synthesis. D26 decided that the correct deliverable is a
documented planning-leading candidate with retained finite comparator family,
not a final model and not an undifferentiated non-identifiability report.

## What The Evidence Supports

The evidence supports the following limited claims:

```text
the repository has a coherent finite candidate family for the covered branch ambiguities;
`cand_l64a_l68a_eq8a` is the current planning-leading candidate;
all eight finite candidates parse and run under the covered isolated diagnostics;
L64-B is a major financial stress comparator;
L68-B is a material but smaller QE/asset-base comparator;
EQ8-B is an investment-channel comparator, not dead code;
the covered diagnostic OBC threshold pattern is branch-invariant across the finite family;
L64-C remains a source-boundary issue rather than an executable candidate.
```

This is useful progress because it replaces an unstructured reconstruction
search with a finite family, an explicit lead, branch-specific diagnostic
roles, and promotion requirements.

## What The Evidence Does Not Support

The evidence does not support:

```text
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BGS_CORRECTNESS_CLAIM
```

The lower-bound ladder is diagnostic, not a policy-validation exercise. The
mechanism shocks show observability and branch sensitivity, not validated QE or
CBL transmission. Runtime success shows the candidates can be evaluated under
the covered diagnostics; it does not prove the printed paper's intended model.

## Remaining Promotion Blockers

The main blockers before a final BGS model claim are:

1. Resolve L64-C or explicitly exclude it with a source/economic argument.
2. Choose L64-A over L64-B/L64-C using source and economic evidence, not only
   runtime stress signatures.
3. Choose L68-A over L68-B using source and economic evidence.
4. Choose EQ8-A over EQ8-B using source and economic evidence.
5. Validate OBC/ZLB semantics beyond the diagnostic adapter.
6. Validate QE/CBL measurement, units, and transmission conventions.
7. Align the final `.mod` or code artifact with the selected candidate and
   source map.
8. Run final parser/runtime checks appropriate to the promoted claim.
9. Add data, observable, measurement, likelihood/posterior, or replication
   evidence if any empirical or replication-ready claim is made.

These blockers are not paperwork. They are the difference between a useful
debugged candidate family and a final scientific model claim.

## Recommended Next Work

The next autonomous debug block should not be another broad runtime ladder
unless it answers one of the promotion blockers above.

The highest-value next block is a branch-promotion blocker triage:

```text
BGS_D28_BRANCH_PROMOTION_BLOCKER_TRIAGE
```

That block should start from the final endpoint and work backward. It should
ask whether any of L64, L68, EQ8, or L64-C can be promoted by source/economic
evidence alone, whether a narrow new diagnostic is needed, or whether the honest
endpoint must remain finite-family non-identifiability. The output should be a
decision table, not another generic artifact pile.

## Final D27 Verdict

```text
CLOSED_PASS_WITH_LIMITS_D27_FINAL_DEBUG_REPORT_PACKAGE
```

The final debug report package is complete as a planning-leading finite-family
debug endpoint. It is not a final BGS model.
