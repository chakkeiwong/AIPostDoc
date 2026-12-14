# D373 Phase Result: Appendix K Posterior-Geometry Report Integration

Date: 2026-07-03 HKT

Verdict: `D373_APPENDIX_K_POSTERIOR_GEOMETRY_INTEGRATED_PDF_COMPILED`

D373 integrated the D363--D372 Appendix K debugging evidence into the
committee-facing monograph and master program. This is a report-integration
phase, not a posterior or replication phase.

## What Changed

The monograph now states that Appendix K is no longer merely a failed seed or
pre-sampler object. After the root-gap proposal repair, bounded full-54 sampler
mechanics can run and remain source-root safe. The same prose also states the
blocking fact: the all-at-once full-54 sampler passes the split-chain proxy for
only `8/54` parameters, the family-block sampler passes only `1/54`, and the
replay/profile audit points to mixed local-mode and ridge/source-model
geometry.

The report now names the relevant dimensions in committee prose:
central-bank liquidity, leverage, labor mean, price indexation,
discount/growth transform, government-technology persistence,
portfolio-adjustment cost, shock/measurement directions, and guarded QE root
coordinates.

## Verification

| check | result |
| --- | --- |
| plan exists | `docs/plans/bgs_d373_appendix_k_posterior_geometry_report_integration_plan_2026_07_03.md` |
| committee insert exists | `appendix_k_committee_insert_d363_d372.md` |
| monograph TeX body patched | yes |
| master program patched | yes |
| PDF compile | pass |
| compiled PDF pages | `282` |
| PDF sha256 | `a9ae30091ba34b9ecb78b3ed6bc840350414fdcd9d7e0ad695094d109df1dcb2` |
| PDF text contains new Appendix K status | pass: found `bounded runnable posterior-mechanics object`, `full-54 sampler mechanics`, and `not a same-object Appendix K posterior replication` |

## Decision

The Appendix K status is now:

```text
bounded_full54_mechanics_runnable_but_posterior_geometry_blocked
```

This narrows the committee blocker. It does not close it. The next legitimate
debugging branch is a focused source/model identification audit of the flat and
sharp source-anchored blocks, followed only then by a bounded mode/refinement
or sampler branch if a source-backed hypothesis nominates it.

## Nonclaims

No Appendix K posterior convergence. No Appendix K same-object posterior
replication. No final BGS truth. No paper-error proof. No final committee gate
pass.

