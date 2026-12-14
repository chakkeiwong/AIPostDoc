# Snapshot 08 Equation Dependency Graph

Date: 2026-06-05

This is a prose graph rather than an audit table. It records what a later agent must preserve when
expanding Chapter 1.

```text
Household utility/budget
  -> marginal utility u_C
  -> labor FOC
  -> safe Euler
  -> household SDF Lambda

Household SDF Lambda
  -> private-security return pricing baseline
  -> long-bond return pricing baseline
  -> bank augmented SDF after multiplying by Omega
  -> household direct-holding FOCs
  -> capital-producer objective

Bank balance sheet and net worth
  -> banker value V
  -> incentive constraint
  -> marginal values nu^k, nu^b, eta
  -> spread FOCs
  -> adjusted leverage phi
  -> aggregate bank capacity

Aggregate bank capacity
  -> central-bank asset purchase substitution
  -> purchase-effect inequality
  -> household direct-holding netting
  -> modified QE potency condition

Spread FOCs
  -> relative spread relation
  -> long-yield wedge Psi
  -> capital-claim price Q and investment channel

Production and capital producer
  -> capital payoff R^k
  -> Tobin Q investment FOC
  -> private-security supply
  -> resource constraint

CES/Calvo retail block
  -> nominal rigidity
  -> policy real effects
  -> inflation/output-gap Taylor rule channel

Policy and clearing
  -> Fisher relation safe real return
  -> LSAP purchase shares
  -> goods, securities, bonds, and labor market clearing
```

The graph forbids a future chapter from presenting LSAPs as a standalone policy rule. In GK2013,
LSAP potency depends on the chain:

```text
bank net worth -> incentive constraint -> spread FOCs -> asset prices
-> central-bank reallocation not undone by households -> macro closure
```
