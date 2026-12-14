# D429 Phase 03 Result: pydsge-Dynare Matching

Date: 2026-07-05 HKT

## Verdict

```text
D429_PHASE03_PYDSGE_DYNARE_MATCHING_PASS_FOR_RETAINED_RESTRICTED_SURFACE
```

## Matching Object

The matching object is the retained restricted active-lambda paper-shadow
surface of record.

## Evidence Used

- D285 active-lambda multipoint bridge result.
- D285 Dynare parameter order table.
- D291 surface-of-record consistency patch.
- D295 selected-surface validation transfer audit.
- D429 Phase 02 retained restricted surface decision.

## What Matched

The bridge confirms that the declared active-lambda points pass the inherited
likelihood-residual tolerance on the restricted active-lambda surface.

Frozen witness set:

- active-lambda mode point;
- two posterior best-log-probability points from D282;
- pooled coordinate median point.

The bridge table records four passing points and a worst absolute likelihood
residual of `0.3258014818303536`.

The Dynare parameter-order table shows a consistent mapping between declared
Dynare parameters and pydsge parameters, including the active-lambda index and
its neighboring structural parameters.

## What Did Not Match

This phase does not establish:

- global implementation identity;
- final full-BGS matching;
- exact OBC validation;
- publication-grade convergence;
- paper-error claims.

It is a restricted-surface code-consistency certificate only.

## Candidate-Scope Statement

For the current retained surface, the allowed evidence supports the statement
that pydsge and Dynare implement the same selected restricted active-lambda
surface on the declared comparison points. It does not yet support promotion to
final full-BGS authority.

## Local Checks Actually Run

- Inspected D285 bridge result and manifest.
- Inspected D285 parameter-order mapping.
- Inspected D291 and D295 surface/transfer records.
- No runtime or source edit was performed in this phase.

## Phase 04 Handoff

The matching object is now known and bounded. Phase 04 may proceed to posterior
and ridge resolution on the same retained restricted surface.
