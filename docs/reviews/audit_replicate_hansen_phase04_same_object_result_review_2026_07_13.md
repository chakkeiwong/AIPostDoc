# Hansen Phase 04 Same-Object Result Review

Date: 2026-07-13

Target: Hansen (1985) generated-copy Dynare 5 same-object cross-check

Reviewer role: independent read-only Codex material reviewer

## Verdict

```text
AGREE
```

No material scientific, code, or reproducibility finding remains.

## Independently Checked

- The generated `.mod` provenance and declared transformations are exact.
- Dynare determinacy, `simult_` shock timing, log-level representation, and
  `T+1` capital indexing are correct.
- All 1,000 Phase 04 rows align with Phase 03; the maximum stored-moment
  discrepancy is `1.81e-13`.
- All 12 timing rows align within `5.61e-15`; all ten batch contrasts are
  negative.
- HP residuals, pooled summaries, bootstrap intervals, and
  `SAME_OBJECT_SUPPORT` follow the preregistered evidence contract.
- The helper failure is correctly isolated as an explanatory Dynare 5 version
  incompatibility rather than a scientific veto.
- Two fresh executions match on all 9 core scientific payloads; the comparison
  certificate is covered by the 13-artifact run manifest.
- The reviewed Phase 03 comparator and exact Phase 04 harness/test hashes are
  pinned and verified.
- All 14 focused Phase 04 tests pass.

## Claim Boundary

The review supports the Phase 04 conclusion under the modern first-order,
generated-copy Dynare 5 contract. It does not establish Hansen's original
finite-neighborhood algorithm, original random-number stream or initialization,
author-runtime identity, Dynare 7.1 identity, exact replication, a paper error,
final scientific truth, universal controller capability, product readiness, or
publication authority.

The reviewer is an evidence witness, not scientific or execution authority.
