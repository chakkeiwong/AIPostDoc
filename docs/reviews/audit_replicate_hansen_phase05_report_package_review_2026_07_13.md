# Hansen Phase 05 Reader Report And Package Review

Date: 2026-07-13

Target: Hansen (1985) reader-facing replication note and local reproduction
package

Reviewer role: independent read-only Codex material reviewer

## Verdict

```text
AGREE
```

No material scientific, report, code-package, or reproducibility finding
remains.

## Findings And Repairs

The review found three material candidate defects before convergence:

1. The verifier claimed absolute `1e-14` comparisons but left
   `math.isclose`'s default relative tolerance active. Both Phase 03 and Phase
   04 timing-vector comparisons now use `rel_tol=0.0` and `abs_tol=1e-14`.
   Validation records both tolerances, maximum observed absolute drift, and a
   probe that default behavior accepts but the strict package contract rejects.
2. The report said timing changed correlation but not filtered capital
   volatility. The repaired report states that the measures are adjacent
   115-point windows of one 116-point path and reports their small measured
   volatility differences.
3. The source-model section omitted most calibration values required by the
   report contract. It now reports `beta=0.99`, `delta=0.025`, `theta=0.36`,
   `A=2`, `gamma=0.95`, innovation standard deviation `0.00712`, and rounded
   `h0=0.53`, while retaining the positive-level versus centered-log shock-law
   boundary.

No source, model, scientific run, displayed correlation, confidence interval,
classifier, or scientific interpretation changed during repair.

## Independently Checked

- The repaired TeX, six-page PDF, extracted text, and reader readback contain
  the source calibration, timing map, qualified volatility claim, results,
  numerical vetoes, falsifier, and exact nonclaims.
- The 31-entry manifest resolves without a missing, extra, or mismatched file.
- Phase 03 and Phase 04 nested manifests cover 10 and 13 artifacts.
- All unrounded pooled timing values pass the strict absolute-only tolerance;
  maximum observed drift is `0.0` for Phase 03 and `5.05e-15` for Phase 04.
- The strict probe rejects a `1e-10` drift that Python's default relative
  tolerance would accept near `0.358`.
- All ten Phase 04 batch timing losses remain negative.
- Phase 03 focused tests pass 10/10, Phase 04 focused tests pass 14/14, and the
  current three-file Audit-Replicate regression group passes 444 tests.
- The final TeX build is warning-free and the repaired pages were visually
  inspected.

## Reviewed Candidate Binding

- verifier SHA-256: `e84c29257e4837322e1e1138196fb1a288bafc0ace2be6f74072fee075abd0f3`;
- TeX SHA-256: `23022ec4d4ef2fdf6a1071fd9085d0de1087e48cc5da8b29c106d13739ee6d46`;
- PDF SHA-256: `994c82365d8a261c88eda4a43e19193b51d8584115ebcd18104d6dd3c565dbaf`;
- candidate manifest SHA-256:
  `0ebb7493f815eda12162a9d98bca4af6de1cb4b78f7b3353330b6a1841193af7`.

The package readback status may be advanced from pending review to reviewed
complete with limits. That administrative closeout changes only the readback
and manifest hashes; it does not reopen the scientific review.

Final post-review readback SHA-256:
`4e497f74c4b6965b682af54f8525089e02936eb04b2f2ee90a9d33f55630cec2`.
Final post-review manifest SHA-256:
`f09def77430cb739a60f97aef0f1a2153d48f1b5760be642b2c983d4dd9889f3`.

## Claim Boundary

The review supports a reader-facing best available reconstruction with modern
first-order same-source-object support. It does not establish Hansen's original
finite-neighborhood algorithm, original random stream or initialization,
author-runtime identity, Dynare 7.1 identity, exact replication, a paper or code
error as final truth, universal Audit-Replicate capability, product readiness,
publication acceptance, or Tier C authority.

The reviewer is an evidence witness, not execution or publication authority.
