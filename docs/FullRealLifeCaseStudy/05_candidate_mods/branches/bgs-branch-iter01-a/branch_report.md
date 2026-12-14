# Branch Report: bgs-branch-iter01-a

Date: 2026-05-15T09:00:03+08:00
Status: branch_survived_for_static_evidence; diagnostic `.mod` not generated

## Branch Hypothesis

Shadow-rate/YAML-banking candidate:

- C.80: YAML `rn` is an interior/shadow policy rate and `constraint: r = rn` is an OBC or
  specialized constrained-rate witness.
- C.76: YAML banking net-worth law is a strong witness but needs primitive derivation.
- C.56: YAML line 35 appears to be the previously missing household government-bond-share
  counterpart.
- Measurement: formula-level only; production data semantics blocked.

## Static Diagnostics Attempted

- YAML witness search for `rn`, `r = rn`, `theta`, `omega`, `bh`, `rd`, `rb`, and constraint block.
- Cross-check against Phase 3c OBC report and Phase 3d math validation.
- Closure/readiness audit from branch assumptions.

## Results

- `pass`: static witness coverage.
- `blocked`: OBC/ZLB semantics cannot be certified without OBC source/runtime semantics.
- `blocked`: C.76 cannot be used as final banking law without primitive derivation.
- `blocked`: diagnostic `.mod` generation would require hidden OBC and banking closures.

## New Evidence

YAML line 35:

```text
~ pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

This appears to be a candidate counterpart to paper C.56, contrary to the earlier no-counterpart
classification. It should update `bgs-problem-0003` from "no YAML counterpart" to
"candidate counterpart found; mapping needs validation."

## Branch Score

- algebraic consistency: 3
- witness consistency: 4
- closure without invention: 1
- diagnostic success: 1
- minimal assumptions: 2
- economic plausibility: 3
- TFP portability: 1

## Decision

`branch_survived` for static evidence only.

Do not generate a `.mod` yet. Loop back to Phase 4/derivation work:

- derive C.80 complementarity/OBC representation;
- derive C.76 banker net-worth law;
- map C.56 to YAML line 35.
