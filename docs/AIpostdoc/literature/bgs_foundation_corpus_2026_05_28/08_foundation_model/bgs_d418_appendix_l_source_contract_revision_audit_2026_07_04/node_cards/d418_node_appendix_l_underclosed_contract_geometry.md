# D418 Node: Appendix L Underclosed Contract Geometry

Date: 2026-07-04 HKT

## Claim

The D415 monotone Appendix L surface should not be debugged by blindly moving
`theta` or persistence rows. The strongest source-grounded interpretation is
that the finite package-local approximation is still underclosed in the
borrower/private-loan contracts that Appendix L omits from the public executable
record:

- private-loan quantity or balance-sheet scale;
- aggregate patient/borrower consumption and labor split;
- exact BAA/private-loan observable transformation and covariance route;
- numerical borrower-debt stabilizer choices.

## Evidence

D391 already marked the private-loan stock scale and borrower aggregation as
hard blockers. D402 selected a source-preferred timing candidate, but that
candidate still uses a local quantity-scale hypothesis:

```text
BBP_Y = 0.10*(KB_Y+QB*BB_Y)/QP
```

D415 then found monotone directions in `theta`, `chi`, and persistence/shock
rows. The `theta` climb is not source-supported because Table L.8's Appendix L
posterior mean and mode for `theta` are below the D415 center. The `chi` climb
is closer to source posterior levels, but it is naturally entangled with the
borrower-share aggregation and private-loan quantity scale.

## Decision

The next legitimate Appendix L runtime work, if any, is not a free optimizer
continuation. It is a bounded sensitivity over source-omitted contracts, with
nonclaims:

1. private-loan stock scale sensitivity;
2. debt-stabilizer sensitivity;
3. only after a derivation row exists, aggregation split sensitivity.

No Appendix L posterior/sampler/output route is legitimate until at least one
of those contract hypotheses produces a locally stationary proposal surface or
a stronger blocker certificate.
