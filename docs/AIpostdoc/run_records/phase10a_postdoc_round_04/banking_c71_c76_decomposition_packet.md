# Banking C.71/C.76 Decomposition Packet

Date: 2026-05-16T22:52:18+05:00
Dossier: `banking_c71_c75_c76_c77`
Status: candidate derivation decomposition; parent dossier remains blocked.

## Literature Template

Gertler and Karadi (2011, Journal of Monetary Economics, DOI `10.1016/j.jmoneco.2010.10.004`)
provides the relevant financial-intermediary template family: banker net worth, continuation
values, incentive constraints, survival, and unconventional policy balance-sheet channels. This is
not a BGS truth witness.

## Proposition B1: C.71 Is An Incentive-Constraint/Leverage Object

A generic intermediary incentive constraint is

```text
V_t >= lambda_t * A_t,
```

where `V_t` is banker continuation value, `A_t` is divertible assets, and `lambda_t` is a
divertibility/friction parameter. Linearization and aggregation usually produce a relation among
continuation-value components, net worth, asset prices, and leverage/spread terms.

Therefore C.71 should not be treated as an ordinary accounting equation. It must be derived from
the banker incentive constraint and page-reviewed before being used in a corrected model.

## Proposition B2: C.76 Old-Banker Net Worth Has Five Term Classes

The old-banker law should decompose into:

1. capital asset valuation on lagged bank-held capital;
2. bond asset valuation on lagged bank-held bonds;
3. return shocks on capital and bonds;
4. deposit repayment or liability-cost terms;
5. survival and growth normalization, plus new-banker aggregation.

The YAML line 66 witness has exactly these classes:

```text
theta/gamma * [
  RK*KB_Y*rk
  +(RK-R)*KB_Y*(q(-1)+kb(-1))
  +RB*QB*BB_Y*rb
  +(RB-R)*QB*BB_Y*(qb(-1)+bb(-1))
  +(R-RCBL)/Y*cbl(-1)
  -R*D_Y*rd(-1)
  +n(-1)*R*N_Y
] + nn*N_N
```

This term-class decomposition is stronger than the earlier leading-factor-only check. It suggests
YAML line 66 is structurally compatible with a survival/growth-normalized old-banker net-worth law.

## What Remains Blocked

The decomposition is not a full proof because it does not yet:

- derive every term from a banker balance sheet;
- verify the page-image expression for every C.76 term;
- prove timing for `q(-1)`, `kb(-1)`, `qb(-1)`, `bb(-1)`, `rd(-1)`, and `n(-1)`;
- reconcile paper text that may still show extraction artifacts.

## Dossier Decision

C.76 has moved from "leading-factor subclaim only" to "structurally compatible term-class
candidate." C.71 remains a high-priority page/primitive derivation task.
