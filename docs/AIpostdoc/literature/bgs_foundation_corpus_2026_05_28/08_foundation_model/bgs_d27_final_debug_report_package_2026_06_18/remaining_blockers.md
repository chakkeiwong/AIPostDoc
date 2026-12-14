# D27 Remaining Blockers

Date: 2026-06-18

## Blockers Before A Final BGS Model Claim

1. `L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE`

   L64-C remains a timing/identity hazard tied to the C.75-style source
   boundary. It is not a ninth finite `.mod` candidate until a precise
   executable equation contract exists.

2. Source/economic branch truth is unresolved.

   Runtime diagnostics can show stress signatures, observability, and
   branch-invariant threshold patterns under covered shocks. They cannot prove
   that L64-A, L68-A, or EQ8-A is the true BGS interpretation.

3. Policy/OBC validity is not established.

   D23-D24 establish a diagnostic lower-bound binding threshold pattern. They
   do not validate policy IRFs, policy economics, or method semantics for a
   final BGS replication.

4. QE/CBL transmission validity is not established.

   D21 shows direct mechanism observability and branch sensitivity under
   lambda-k/QE/CBL shocks. It does not validate the measurement, units,
   transmission target, or policy interpretation of QE/CBL mechanisms.

5. Final implementation and replication readiness are not established.

   A final claim would still require a final `.mod` or code artifact aligned to
   the selected candidate and source map, with parser/runtime checks appropriate
   to the final claim, plus measurement/data/estimation evidence if empirical
   replication is claimed.

## Promotion Requirements

Promotion beyond D27 requires a separate plan that states which target is being
promoted:

| target | required next evidence |
| --- | --- |
| final BGS model | resolve L64-C or explicitly exclude it with source/economic justification; choose L64/L68/EQ8 branches with source/economic argument; align final code; rerun final model checks |
| policy or OBC validation | method-specific OBC/ZLB semantics check, policy target, comparator, and diagnostics that answer policy behavior rather than only path behavior |
| QE/CBL validation | measurement/unit contract, QE/CBL transmission comparator, mechanism target, and evidence that direct shocks correspond to the intended economic object |
| empirical or replication readiness | observables, data units, measurement equations, pydsge/Dynare implementation-readiness, and likelihood/posterior or replication evidence if claimed |

## Preserved Non-Claims

```text
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
