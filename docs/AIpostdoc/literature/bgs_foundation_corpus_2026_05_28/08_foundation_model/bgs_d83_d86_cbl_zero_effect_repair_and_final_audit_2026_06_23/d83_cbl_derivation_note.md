# D83 CBL Derivation Note

Date: 2026-06-23

## Implemented Coefficients

The D75-D `.mod` carries the CBL mechanism in three places.

### Contemporaneous Incentive/Loan-Supply Row

The package-local D75-D row corresponding to YAML line 56 is:

```text
(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k
  = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B)
    + NU_N*N_Y*(nu_n+n)
    + (lamb_cbl+NU_CBL)*cbl
```

The CBL coefficient is therefore:

```text
C_incentive = lamb_cbl + NU_CBL
```

The current calibration formula is:

```text
NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl + OM*R)
         / (1 - betabar*theta*rho_cbl*(1+MU))
```

Therefore:

```text
C_incentive(lambda_CBL=0)
  = betabar*theta*rho_cbl*(OM*R)
    / (1 - betabar*theta*rho_cbl*(1+MU))
```

which is generally nonzero. Setting only `lamb_cbl=0` is not the same as
zeroing the implemented incentive-row liquidity coefficient.

### Lagged Net-Worth/Cashflow Row

The D75-D old-bank net-worth row contains:

```text
+ (R-RCBL)/Y*cbl(-1)
```

Because the source assumes central-bank liquidity is lent at a zero nominal
interest rate, this term represents a funding-cost or cashflow support channel
whenever the deposit/gross return differs from the CBL rate. This channel is
not directly controlled by `lambda_CBL`.

### Observable/Process Accounting

The CBL state and measurement equations are:

```text
cbl = rho_cbl*cbl(-1) + e_cbl
CBL = cbl
```

The observed CBL series can remain in the state-space even if a structural
zero-effect variant removes CBL from bank equilibrium dynamics.

## Interpretation

The BGS paper contains three statements that do not collapse to one clean code
operation:

1. `lambda_CBL` relaxes the bank incentive constraint.
2. CBL also enters the bank balance sheet/net-worth law because liquidity is a
   funding source with a specified rate.
3. The estimation prose says `lambda_CBL=0` means liquidity injections have no
   effect.

The current code implements (1) and (2), but setting only `lamb_cbl=0` does not
produce the prose statement because `NU_CBL` remains nonzero and the lagged
net-worth channel remains.

## Source-Backed Variant Logic

The D83 runtime is allowed to build:

- H2: zero the total contemporaneous incentive channel by setting
  `lamb_cbl=0` and `NU_CBL=0`, while retaining the lagged net-worth channel.
- H3: zero both the contemporaneous incentive channel and lagged net-worth CBL
  cashflow, while retaining the CBL process and measurement for data accounting.

H2 tests whether the main estimated `lambda_CBL` channel is the source-relevant
"effect". H3 tests the stricter reading of the prose that liquidity injections
have no effect on bank equilibrium dynamics.

Both are hypotheses, not paper truth. If neither clears the code gate, D83-D86
must report that the zero-effect candidate remains blocked and that the only
runnable restricted candidate is the positive `0.149` anchor.
