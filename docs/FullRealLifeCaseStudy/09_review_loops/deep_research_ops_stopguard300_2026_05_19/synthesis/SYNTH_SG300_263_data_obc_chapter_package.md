# SYNTH-SG300-263: Data, Measurement, And OBC Chapter Package

Date: 2026-05-20
Operation id: `OP-263`
Operation type: `chapter_writing_operation`
Review target: `chapter_package`

## Chapter Claim

The data and OBC block is a diagnostic contract, not a likelihood-ready state-space system.

## Admitted Content

- Eleven YAML observables are mapped to final CSV columns at the name-contract level.
- Helper, lag, and lead dependencies are recorded.
- `GZSpread` requires lead/expectation policy.
- Structural covariance rows are separated from measurement/filter covariance.
- OBC C.40/C.80 semantics are mapped, and product-zero shortcut is rejected.

## Proposition

The data/OBC package can support a partial thesis chapter about measurement boundaries and
diagnostic contracts. It cannot support production likelihood, filter, OBC runtime, or TFP claims.

## Rejected Worlds

- data loading as likelihood readiness;
- CSV/YAML subset as observation matrix;
- structural shock covariance as measurement covariance;
- product-zero or placeholder OBC as runtime policy validation.

## Next Tests

1. Solved-state manifest extractor.
2. Helper expansion resolver.
3. Observation matrix generator.
4. Covariance role badge builder.
5. OBC runtime inspector.
