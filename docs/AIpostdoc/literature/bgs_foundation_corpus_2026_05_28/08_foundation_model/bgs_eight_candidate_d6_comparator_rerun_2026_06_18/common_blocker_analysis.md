# Common Blocker Analysis

Date: 2026-06-18

## D6 Blocker Result

```text
NO_COMMON_D6_MODEL_DIAGNOSTIC_BLOCKER
NO_CANDIDATE_ELIMINATED_BY_D6_DIAGNOSTICS
```

All eight finite candidates have accepted D6 diagnostic survival:

```text
parser precheck -> resid(1) -> steady -> check -> model_diagnostics -> parser postrun JSON preservation
```

Seven candidates passed directly. `cand_l64a_l68a_eq8a` had initial Dynare exit `139` after
generated-file timestamp warnings, then passed once in a clean retry directory with the same `.mod`
hash.

## What D6 Did Not Discriminate

D6 did not choose among:

```text
L64-A vs L64-B
L68-A vs L68-B
EQ8-A vs EQ8-B
```

The finite family remains live under executable diagnostics. Further discrimination must come from
source evidence, economic sanity, dynamic signature analysis, OBC/ZLB method semantics, or an honest
finite-family report, not from the D6 runtime pass alone.

## Environment/Packaging Notes

All successful Dynare runs carry the known environment warnings:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception& while preparing to exit
```

The initial `cand_l64a_l68a_eq8a` failure is recorded as a runtime packaging/cache/timestamp crash,
not as a model diagnostic failure, because the clean retry with the same `.mod` hash passed and the
same candidate had already passed the D5 package.

