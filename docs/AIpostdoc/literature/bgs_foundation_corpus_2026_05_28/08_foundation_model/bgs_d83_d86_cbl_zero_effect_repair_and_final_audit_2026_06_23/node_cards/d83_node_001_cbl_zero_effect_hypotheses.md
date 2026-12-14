# D83 Node 001: CBL Zero-Effect Hypotheses

Date: 2026-06-23

## Problem

D82 tested a current-code mechanical `lamb_cbl=0` candidate. It failed the
mode/covariance gate. More importantly, it does not obviously implement the BGS
paper's statement that liquidity injections have no effect when `lambda_CBL=0`.

The current implementation has a contemporaneous CBL coefficient:

```text
(lamb_cbl + NU_CBL) * cbl
```

and the calibrated formula:

```text
NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl + OM*R)
         / (1 - betabar*theta*rho_cbl*(1+MU))
```

Thus, setting only `lamb_cbl=0` leaves a residual `NU_CBL` channel through
`OM*R`.

## Source Anchors

| anchor | source location | implication |
| --- | --- | --- |
| bank balance sheet and CBL funding | BGS main text around Eq. (3)-(4); appendix Eq. (C.22)-(C.24) | CBL enters the bank balance sheet and net-worth law. |
| incentive constraint | BGS Eq. (6), appendix Eq. (C.27) | `lambda_CBL` relaxes the bank incentive constraint. |
| value-function CBL coefficient | BGS Eq. (7), appendix Eq. (C.28)-(C.38) | liquidity has a shadow value `nu_L`. |
| CBL law of motion | BGS Eq. (20), YAML line 133 | `cbl` is an observed AR(1) process. |
| linearized CBL row | BGS appendix Eq. (C.71), YAML line 56 | linearized loan-supply/incentive row uses a total CBL coefficient. |
| omitted liquidity shadow note | BGS appendix near Eq. (C.74) | the paper says the shadow of CBL can be omitted from the rest of dynamics. |
| zero-effect prose | BGS estimation discussion around lines 850-853 | says `lambda_CBL=0` means liquidity injections have no effect. |

## Hypotheses

| node | interpretation | runnable action |
| --- | --- | --- |
| H1 | Current-code zero: `lamb_cbl=0`, retain `NU_CBL` formula. | Already tested in D82 and failed; keep as negative control. |
| H2 | Paper-zero contemporaneous incentive effect: total coefficient in the bank incentive row should be zero when `lambda_CBL=0`. | Set `lamb_cbl=0` and `NU_CBL=0`; preserve lagged net-worth cashflow and CBL observable/process. |
| H3 | Full structural zero-effect: no CBL should affect bank equilibrium dynamics when `lambda_CBL=0`. | Set `lamb_cbl=0`, `NU_CBL=0`, and remove CBL from both incentive and old-bank net worth rows; preserve CBL observable/process for data accounting. |
| H4 | Paper prose overstates the appendix/code. | Do not promote a runnable zero variant; document inconsistency and keep `0.149` as only runnable restricted candidate. |
| H5 | `NU_CBL` formula is a source/translation typo. | Only build a revised formula if derivation supports removing or changing the `OM*R` term. |

## Gate

H2 and H3 are allowed as source-backed package-local variants because they make
the zero-effect statement operational while preserving source data and
observable accounting. H1 remains a negative control. H4 remains a documented
source inconsistency if H2/H3 fail or look economically/source-wise invalid.
H5 is not built unless the derivation note supports a formula revision.

No posterior or economic comparison is allowed until a zero-effect candidate
clears the same code gate as the `0.149` candidate.
