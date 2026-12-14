# D82 Node 001: `lambda_CBL=0` Source/Code Ambiguity

Date: 2026-06-23

Question: does setting `lamb_cbl=0` in the current code implement the paper's
statement that liquidity injections have no effect?

Source evidence:

- BGS text around the estimation discussion says the wide prior reflects
  agnosticism about liquidity programs, that `lambda_CBL=0` means liquidity
  injections have no effect, and that the reported estimate `0.149` is low.
- BGS text also notes the CBL steady state is zero and CBL is an absolute
  deviation.
- BGS appendix discussion says a later exercise excludes `lambda_cbl` because
  it lacks independent identification.

Code evidence:

- YAML bank incentive row uses `(lamb_cbl+NU_CBL)*cbl`.
- YAML calibration defines
  `NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU))`.
- Therefore the current-code coefficient on `cbl` may remain nonzero when
  `lamb_cbl=0` because `NU_CBL` still contains `OM*R`.

Execution rule:

First test only the mechanical current-code candidate with `lamb_cbl=0`.
Do not call it a paper-zero-effect candidate unless a separate source/code
repair node removes or justifies the residual `NU_CBL` channel.

Verdict:

```text
D82_MECHANICAL_ZERO_CANDIDATE_REQUIRED_BEFORE_PAPER_ZERO_EFFECT_CLAIM
```
