# T2 Green Baseline Subplan

## Objective

Make the Audit-Replicate test contract truthful and reproducible without
changing scientific conclusions or editing the concurrent AI Junior PI lane.

## Entry Conditions

T1 package boundary and compatibility checks pass.

## Required Artifacts

- a ledger classifying retired Phase 5B failures as other-lane historical
  failures that this program does not edit;
- Audit-Replicate CPU test isolation;
- clean-archive smoke test;
- `results/T2_result.md`.

## Checks And Reviews

- focused Audit-Replicate suite;
- focused Aguiar scientific suite under CPU-only environment;
- default repository suite as a diagnostic, with every failure classified by
  lane and no requirement to patch another lane;
- clean tar-archive import and generic-core test probe;
- clean Git checkout for legacy tests that intentionally read historical Git
  blobs. A tar archive is not a valid baseline for those tests because it has
  no object database.

## Evidence Contract

The criterion is a green Audit-Replicate lane, a clean-archive generic suite,
and an explicit record of unrelated global failures. No scientific claim is
promoted. A globally green suite is desirable but is not a T2 handoff condition
while its remaining failures belong to the protected concurrent lane.

## Forbidden Claims/Actions

Do not alter global mission state, `.gitignore`, or another lane's files. Do not
make ignored historical data appear tracked merely to silence a test.

## Handoff

T3 begins when the clean-checkout status of the Aguiar raw witnesses is known
and the lane test contract is explicit.

## Stop Conditions

Stop if repair requires touching the other lane's modified files or changes a
published scientific result.
