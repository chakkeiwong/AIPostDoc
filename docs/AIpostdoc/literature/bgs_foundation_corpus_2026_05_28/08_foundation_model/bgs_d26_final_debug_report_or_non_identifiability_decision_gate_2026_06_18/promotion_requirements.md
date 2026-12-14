# Promotion Requirements Beyond D26

Date: 2026-06-18

The current evidence supports a documented planning-leading candidate with a
retained finite comparator family. Promotion beyond that requires more.

## To Promote To Final BGS Model

Required:

```text
resolve L64-C source-boundary timing/identity hazard;
state a source/economic argument selecting L64-A over L64-B/L64-C;
state a source/economic argument selecting L68-A over L68-B;
state a source/economic argument selecting EQ8-A over EQ8-B;
validate OBC/ZLB method semantics beyond the diagnostic adapter;
validate QE/CBL measurement and transmission conventions;
align final `.mod`/code artifact with the documented candidate and source map;
run any final parser/runtime checks required by the final model claim.
```

## To Promote To Policy Or QE/CBL Validation

Required:

```text
separate policy/OBC validation plan;
method-specific OBC/ZLB semantics check;
observable/unit measurement contract;
QE/CBL transmission target and comparator;
evidence that diagnostics answer the policy/transmission question rather than only path behavior.
```

## To Promote To Empirical Or Replication Readiness

Required:

```text
data/observable mapping;
measurement equations and units;
estimation or simulation contract;
pydsge/Dynare implementation-readiness check;
likelihood/posterior or replication evidence if claimed.
```

## Current Allowed Claim

```text
The repository contains a documented planning-leading BGS candidate,
`cand_l64a_l68a_eq8a`, and a retained finite comparator family. D17-D24 map the
main branch-sensitive diagnostic behavior, but unresolved source and validation
gaps prevent a final BGS model claim.
```
