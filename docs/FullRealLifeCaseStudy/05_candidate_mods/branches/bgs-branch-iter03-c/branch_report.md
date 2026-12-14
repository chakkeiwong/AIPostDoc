# Branch Report: bgs-branch-iter03-c

Date: 2026-05-15T20:29:29+08:00

Status: `diagnostic_branch_survived_as_review_debt_only`; not a corrected model.

## Branch World

This branch combines:

- C.75 paper-extracted plus-sign banker SDF world.
- C.76 visually reviewed old-banker net-worth law.
- C.77 paper-bank-held new-banker entry law.

It exists to preserve the paper/extraction witness and prevent premature deletion of an alternative world.

## Diagnostics Run

- Audit correction: C.72/C.73 were updated to include the paper/YAML `betabar*OM` factor; `betabar` was added as a declared parameter with placeholder value `1.0`.
- `analyze-model-source`: status `ok`, 9 source equations, support level `diagnostic_only`.
- `extract-symbol-table`: status `ok`, endogenous variables match iter03-a.
- `inspect-timing`: status `ok`; forward-looking variables are `omeg`, `rb`, and `rk`; states are `bb`, `cbl`, `kb`, `n`, `q`, `qb`, and `rd`.
- `evaluate-residuals` at explicit zero placeholders after the `betabar*OM` correction: status `ok`, max absolute residual `0.0`.

## Interpretation

The branch parses because it is a valid diagnostic instrument, not because the plus sign is mathematically preferred. Primitive derivation from the paper identity `Lambda_t/Lambda_{t-1} * R^d_t = 1` favors the negative sign under standard log deviations, and the plus-sign expression differs by `2*OM*rd`.

## Remaining Blockers

- Requires visual C.75 sign crop and notation review.
- Cannot be used as the dominant reconstructed branch unless the primitive sign derivation is overturned by stronger evidence.
- No paper typo, code bug, or corrected-equation claim is justified from this branch alone.

## Decision

Keep as review debt and a regression-test branch for future ResearchAssistant equation-crop tooling.
