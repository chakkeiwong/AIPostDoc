# DCM-BANK-C77-BANK-HELD-NEW-BANKER-ENTRY-V4

Status: `documented_candidate_model_pending_claude_review`
Source operations: OP-189 to OP-198
Target chapter: Banking mechanism

## Scope

This documented candidate preserves C.77 as a branch-local bank-held new-banker entry law:

```text
N_N nn_t = omega/gamma * (KB_Y(q_{t-1}+kb_{t-1}) + QB BB_Y(qb_{t-1}+bb_{t-1}))
```

It is a candidate component, not a corrected banking model.

## Assumptions

- `kb` and `bb` are bank-held stocks.
- `k` and `b` are aggregate stocks related through household/QE clearing equations.
- `omega` uses bank-sector asset scale in the local YAML parafunction witness.
- Runtime/source-generation behavior is not observed in this run.

## Competing Worlds

| World | Status |
| --- | --- |
| paper/rendered bank-held C.77 | rank 1 |
| YAML aggregate C.77 | live lower-ranked source witness |
| aggregate restricted alias | live only under residual-zero restriction |
| runtime/source-generation substitution | review-pending |
| YAML bug | forbidden final claim |

## Known Blockers

- pydsge runtime/source-generation inspection;
- full banking timing audit;
- C.75 settlement convention;
- CBL scale and adjacent banking badge effects.

## `.mod` Disposition

iter07-b carries the bank-held C.77 component, but this only supports diagnostic component presence.
It does not promote implementation-ready status.

## Falsification Rule

Demote if a trusted runtime/source-generation inspector proves that the intended execution world
uses aggregate C.77 with a valid source-admitted substitution rule.
