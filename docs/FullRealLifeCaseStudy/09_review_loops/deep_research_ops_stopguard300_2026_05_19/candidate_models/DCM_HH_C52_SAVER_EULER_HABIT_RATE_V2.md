# DCM-HH-C52-SAVER-EULER-HABIT-RATE-V2

Status: `documented_candidate_model_pending_claude_review`
Source operations: OP-215 to OP-224
Target chapter: Household block

## Scope

This candidate documents the C.52 saver consumption Euler component as a reasonable branch-local
model world.

## Admitted Content

- habit coefficients in C.52 align between paper and YAML;
- rate wedge maps through C.53-C.54 to YAML `rd = rr + u`;
- labor-gap coefficient structure is identified;
- `c_2` is the YAML labor/consumption scale object corresponding to the paper `WhL/C` term, subject
  to a blocked steady-state bridge.

## Known Blockers

- exact derivation of `c_2 = WhL/C` under wage markup/labor-demand conventions;
- primitive multiplier normalization;
- RANK/H2M aggregation;
- final C.57 efficient-wage source verdict;
- `.mod` implementation promotion.

## `.mod` Disposition

Diagnostic component only. The candidate may inform branch equation-shape checks but does not
promote implementation readiness.

## Falsification Rule

Demote if a trusted primitive derivation or source audit shows that YAML `c_2` cannot represent the
paper `WhL/C` labor-scale object under the BGS steady-state conventions.
