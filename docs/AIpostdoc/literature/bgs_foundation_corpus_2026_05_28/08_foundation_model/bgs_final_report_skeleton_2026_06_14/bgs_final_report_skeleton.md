# BGS Reconstruction Report Skeleton

Date: 2026-06-14

Status:

```text
REPORT_SKELETON_NOT_FINAL_REPORT
```

## Executive Decision Box

The current reconstruction has one planning-leading executable survivor:

```text
cand_l64a_l68a_eq8a
```

This candidate uses:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
L68-A_BANK_HELD_KB_BB
EQ8-A_BGS_SOURCE_YAML_FACTOR
```

It should lead the next debug or exposition pass, but it is not certified as the true or final BGS
model. The honest final report must retain all 8 finite first-ladder survivors and the non-executable
`L64-C` source-boundary unless new evidence resolves those branches.

The senior decision is:

```text
Either debug/write around the planning-leading candidate while carrying the retained family,
or write the report as a finite-family non-identifiability result.
```

## 1. Reconstruction Objective

The BGS paper and code record contain enough typos, omissions, and source/code conflicts that a
single guessed model would be poor scientific practice. The reconstruction objective is therefore
not "force a corrected BGS model." The objective is to produce one of two honest endpoints:

```text
final_debugged_candidate_model
honest_non_identifiability_report_with_finite_candidate_family
```

The current evidence does not yet justify the first endpoint. It does justify a planning-leading
candidate and a finite candidate board.

## 2. Foundation Lineage

The reconstruction should be read against the historical foundation path already established:

```text
Smets-Wouters/Pfeifer macro executable spine
Gertler-Karadi bank/QE mechanism
BGS target paper and official/public YAML witnesses
```

This lineage matters because the right academic reconstruction method is forensic and historical:
start from closest known models and executable code, then add BGS-specific breaks only where the
source evidence demands them.

## 3. Current Candidate Board

The finite executable family is:

```text
L64 A/B x L68 A/B x EQ8 A/B = 8 candidates
```

All 8 passed the first executable ladder:

```text
parser -> resid(1) -> steady -> check -> model_diagnostics
```

The report-leading board is:

| class | candidate | branch vector |
| --- | --- | --- |
| planning-leading | `cand_l64a_l68a_eq8a` | L64-A / L68-A / EQ8-A |
| high-rank retained | `cand_l64a_l68a_eq8b` | L64-A / L68-A / EQ8-B |
| high-rank retained | `cand_l64a_l68b_eq8a` | L64-A / L68-B / EQ8-A |
| high-rank retained | `cand_l64b_l68a_eq8a` | L64-B / L68-A / EQ8-A |
| retained comparator | `cand_l64a_l68b_eq8b` | L64-A / L68-B / EQ8-B |
| retained comparator | `cand_l64b_l68a_eq8b` | L64-B / L68-A / EQ8-B |
| retained comparator | `cand_l64b_l68b_eq8a` | L64-B / L68-B / EQ8-A |
| retained comparator | `cand_l64b_l68b_eq8b` | L64-B / L68-B / EQ8-B |

`L64-C` remains a source-boundary item rather than an executable ninth candidate.

## 4. Why The Planning-Leading Candidate Leads

`cand_l64a_l68a_eq8a` leads because each branch has the strongest current planning evidence.

| branch | evidence | limit |
| --- | --- | --- |
| L64-A | official/public YAML line 64 uses the negative lagged deposit-rate term; Euler/timing evidence supports it as a planning branch | printed C.75 and timing/source ambiguity keep L64-B and L64-C live |
| L68-A | source-static C.25/C.77 evidence favors new-bankers net worth using bank-held `kb,bb` | YAML total `k,b` comparator remains live |
| EQ8-A | BGS source/YAML factor branch is favored for the BGS target | SW/Pfeifer no-factor executable comparator remains live |

The planning-leading candidate is therefore the best next object for debugging or exposition, not a
certified corrected model.

## 5. Why The Alternatives Remain

The alternatives are not noise. They are evidence-preserving controls.

L64-B remains because the printed C.75 witness appears to support the positive lagged deposit-rate
branch. L64-C remains because the source/timing identity around C.75 has not been resolved into a
precise source equation. L68-B remains because the YAML total-asset form is a real code witness.
EQ8-B remains because the SW/Pfeifer no-factor law is a real executable comparator.

Removing these alternatives now would make the report easier to read but less honest.

## 6. Executable Evidence

The executable evidence now has two layers.

First, branch-stress residual probes show that the retained branches are not merely labels:

| branch family | diagnostic signature |
| --- | --- |
| L64 | L64-A NRP-015 probe `+0.014488`; L64-B NRP-015 probe `-0.014488` |
| L68 | L68-A NRP-017 probe `0`; L68-B NRP-017 probe `-0.0006922` |
| EQ8 | EQ8-A NRP-009 probe `-0.0035012`; EQ8-B NRP-009 probe `-0.0017546` |

Second, all 8 finite candidates pass the first Dynare/Octave ladder with zero static residuals,
steady output, verified rank condition, and no obvious `model_diagnostics` problems.

This executable evidence is useful but narrow. It does not prove model correctness, because the
first ladder is evaluated around a homogeneous zero baseline and does not include simulation,
estimation, empirical validation, or OBC/ZLB solution semantics.

## 7. Remaining Guard Boundaries

The report cannot claim final model readiness until these boundaries are resolved or explicitly
carried into a non-identifiability endpoint:

| boundary | current status |
| --- | --- |
| L64-C | source/timing ambiguity; not a precise executable equation |
| CBL | source-static mapping exists; executable level/GDP-ratio convention remains unresolved |
| OBC/ZLB | method/runtime semantics are not specified |
| QE observables | measurement contract remains separate from structural correctness |
| YAML | strong target/code witness, not an oracle |

## 8. Next Scientific Decision

The next decision should be one of two paths.

Path A:

```text
BGS_PLANNING_LEADING_CANDIDATE_DEBUG_CONTRACT
```

Use `cand_l64a_l68a_eq8a` as the next debugging/exposition object while keeping the retained family
visible. This is appropriate if the goal is to make a working planning-leading candidate more
substantive.

Path B:

```text
BGS_FINITE_FAMILY_NON_IDENTIFIABILITY_REPORT
```

Write the report as an honest finite-family reconstruction result. This is appropriate if the goal
is a senior-readable scientific deliverable now, without pretending the source record supports a
unique corrected BGS model.

## 9. Non-Claims

This report skeleton does not claim:

```text
final debugged BGS model
branch truth
singleton corrected model
BGS correctness
simulation validity
empirical replication
executable readiness
runtime readiness
thesis progress
```

## 10. Draft Conclusion

The reconstruction has moved from open-ended candidate searching to a bounded board. The best
current planning candidate is `cand_l64a_l68a_eq8a`, but the honest scientific object is still a
candidate family. That is progress because it tells the next researcher exactly where to work and
what not to overclaim.

