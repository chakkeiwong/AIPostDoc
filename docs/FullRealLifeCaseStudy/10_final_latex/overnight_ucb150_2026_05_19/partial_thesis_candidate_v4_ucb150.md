# Partial Thesis Candidate V4: UCB150 Addendum

Date: 2026-05-19
Label: `partial_thesis_candidate`

## Status

This is not a thesis-grade final monograph. It is a reader-facing addendum summarizing the
substantive progress from the UCB150 artifact-producing run.

## What Changed

The UCB150 run corrected the earlier tick-accounting failure. The counted research budget now comes
from six BGS domain nodes, each with 25 artifact-producing deltas:

1. Dynare diagnostic portfolio;
2. banking/QE mechanism;
3. household block;
4. real-side coefficient frontier;
5. OBC/lower-bound semantics;
6. measurement/data contract.

Tool-design rows were preserved separately and not counted as BGS substantive research.

## Main Research Additions

The Dynare chapter now has a sharper badge ladder: parse, count, and timing can pass as static
diagnostic badges, while residual, steady state, determinacy, OBC runtime, data contract, and
likelihood readiness remain blocked or partial.

The banking chapter is stronger but still partial. The C.75 sign world is ranked by the
deposit-return identity, C.76 leading-factor disagreement is narrowed to the tested sub-block, and
C.77 generic aggregate-vs-bank-held equivalence is rejected unless restrictive conditions are
declared.

The household chapter is reorganized into RANK, H2M, aggregate, C.57 typo, and C.57 normalization
worlds. The final typo claim remains blocked. The household SDF is promoted to a child proof node
because banking C.75 depends on it.

The real-side chapter now has a structured coefficient frontier: investment Euler, capital
accumulation, utilization/MPK, resource/production, price Calvo, wage Calvo, and normalization.
Diagnostic branch parsing is explicitly rejected as a substitute for coefficient proof.

The OBC chapter now has a typed contract: constrained variable `r`, shadow policy object `rn`,
lower-bound object `x_bar`, equality/complementarity alternatives, required inequalities, and
runtime gate. Runtime validation remains blocked.

The data chapter now has a concrete observable contract. The final CSV is semicolon-delimited, has
187 data rows plus header, and contains 17 fields. YAML uses 11 observables; the remaining columns
are index or auxiliary/variant pending further evidence.

## Why This Is Still Partial

The following gates remain open:

- no branch-specific steady-state vector;
- no determinacy badge;
- no implementation-ready `.mod`;
- no OBC runtime validation;
- no raw-source data parity;
- no measurement covariance/state-order implementation;
- no coefficient-level proof for real-side Calvo/investment equations;
- no complete C.71 or full C.76 banking derivation;
- no full household Euler/labor/SDF chapter proof.

## Next Thesis Work

The next batch should go deeper into child proof nodes rather than widening the frontier. Highest
priority nodes are:

- `CH-DYN-SS-01a-PARAMFUNC-PARITY`;
- `CH-BANK-C71-PROOF-01`;
- `CH-BANK-C76-OLD-BANKER-01`;
- `CH-HH-EULER-01`;
- `CH-HH-SDF-01`;
- `CH-REAL-INVESTMENT-FOC-01`;
- `CH-REAL-CALVO-PRICE-01`;
- `CH-OBC-INSPECTOR-01`;
- `CH-DATA-COV-IMPLEMENT-01`.

