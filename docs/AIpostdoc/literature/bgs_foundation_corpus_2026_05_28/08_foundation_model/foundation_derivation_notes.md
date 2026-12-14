# MS00E Foundation Derivation Notes

Date: 2026-05-29
Gate: `derivation_based_baseline_model_gate`
Primary foundation: `GK2013_IJCB_QE123`
Verdict: `PASS_AS_STEP0_DERIVATION_BASELINE_NOT_FULL_100_200_UNIT_FOUNDATION`

This file derives the first benchmark spine needed for a junior-PI BGS review/proposal. It is not foundation prose for a thesis and not a full 100-200 unit foundation chapter package. The derivation ledger records 68 non-padding units for Step 0; the full target remains 100-200 units when writing a durable foundation chapter package.

## Notation Convention

Variables follow GK2013 where possible, with BGS/YAML mapping in `foundation_to_code_alignment.md`.

| symbol | meaning | primary source |
| --- | --- | --- |
| `C_t, L_t` | household consumption and labor | GK2013 eqs. (1)-(4) |
| `D^h_t` | household short-term deposits/debt holdings | GK2013 eq. (2) |
| `Lambda_{t,t+1}` | household stochastic discount factor | GK2013 eq. (4) |
| `Q_t s_t` | value of private securities/claims held by a bank | GK2013 eq. (7) |
| `q_t b_t` | value of long-term government bonds held by a bank | GK2013 eq. (7) |
| `n_t, d_t` | banker net worth and deposits | GK2013 eqs. (7)-(9) |
| `R^k_{t+1}, R^b_{t+1}, R_{t+1}` | private-security, long-bond, and safe returns | GK2013 eqs. (5)-(8) |
| `theta, Delta theta` | divertible shares of private securities and government bonds | GK2013 eq. (10) |
| `lambda_t` | multiplier on bank incentive constraint | GK2013 eqs. (12)-(13) |
| `phi_t` | adjusted leverage/portfolio limit | GK2013 eqs. (14)-(15) |
| `S^g_t, B^g_t` | central-bank private-security and government-bond purchases | GK2013 eqs. (19)-(21) |

## Baseline Block A: Household

GK2013 starts with a household containing worker and banker members. The household owns bankers but does not deposit in its own bank, so bank agency frictions survive inside a representative-household aggregate.

Utility:

```text
U_t = E_t sum_{i>=0} beta^i [log(C_{t+i}-h C_{t+i-1}) - chi L_{t+i}^{1+varphi}/(1+varphi)].
```

Budget:

```text
C_t = W_t L_t + Pi_t - X_t + T_t + R_t D^h_{t-1} - D^h_t.
```

Let `u_{Ct}` be marginal utility. The labor and saving FOCs are:

```text
u_{Ct} W_t = chi L_t^varphi
E_t Lambda_{t,t+1} R_{t+1} = 1
Lambda_{t,t+1} = beta u_{C,t+1}/u_{C,t}.
```

These equations are not enough for BGS, but they pin down the household SDF that prices bank returns.

## Baseline Block B: Bank Balance Sheet and Returns

The bank holds private securities and long-term government bonds, funded by net worth and short-term deposits:

```text
Q_t s_t + q_t b_t = n_t + d_t.
```

Private security return:

```text
R^k_{t+1} = [Z_{t+1} + (1-delta) Q_{t+1}] xi_{t+1}/Q_t.
```

Long-term bond return:

```text
R^b_{t+1} = [1/P_t + q_{t+1}]/q_t.
```

Net worth evolves by retained earnings:

```text
n_t = R^k_t Q_{t-1}s_{t-1} + R^b_t q_{t-1}b_{t-1} - R_t d_{t-1}.
```

Substituting the lagged balance sheet gives the financial-accelerator logic: a negative asset-return realization lowers net worth, tightens the bank portfolio constraint, raises excess returns, and depresses investment.

## Baseline Block C: Incentive Constraint and Excess Returns

Bankers can divert a fraction of private securities and a lower fraction of government bonds. Depositors lend only if banker continuation value exceeds divertible assets:

```text
V_t >= theta Q_t s_t + Delta theta q_t b_t.
```

Let `lambda_t` be the multiplier on this constraint and let the augmented bank discount factor be:

```text
tilde Lambda_{t,t+1} = Lambda_{t,t+1} Omega_{t+1}.
```

The excess-return FOCs read:

```text
E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1}) = [lambda_t/(1+lambda_t)] theta.
E_t tilde Lambda_{t,t+1}(R^b_{t+1}-R_{t+1}) = Delta [lambda_t/(1+lambda_t)] theta.
```

Therefore:

```text
E_t tilde Lambda_{t,t+1}(R^b_{t+1}-R_{t+1})
= Delta E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1}).
```

This relation is a core BGS benchmark: bond-purchase effects are weaker when government-bond arbitrage frictions are weaker than private-security frictions.

## Baseline Block D: Leverage / Portfolio Restriction

When the incentive constraint binds, the adjusted portfolio value is bounded by bank net worth:

```text
Q_t s_t + Delta q_t b_t = phi_t n_t.
```

with

```text
phi_t =
E_t tilde Lambda_{t,t+1} R_{t+1}
/
[theta - E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})].
```

Aggregation yields:

```text
Q_t S^p_t + Delta q_t B^p_t <= phi_t N_t.
```

and aggregate net worth evolves with surviving bankers and entrants:

```text
N_t = sigma[(R^k_t-R_t) Q_{t-1}S^p_{t-1}/N_{t-1}
          +(R^b_t-R_t) q_{t-1}B^p_{t-1}/N_{t-1}
          + R_t] N_{t-1} + X_t.
```

This block is the bridge from a financial shock to the macro block.

## Baseline Block E: Central Bank Asset Purchases

The central bank can buy private securities and long-term government bonds:

```text
Q_t S^g_t + q_t B^g_t = D^g_t.
```

Market supplies are:

```text
S_t = S^p_t + S^g_t
B_t = B^p_t + B^g_t.
```

Combining market clearing with the bank portfolio constraint gives:

```text
Q_t S_t <= phi_t N_t + Q_t S^g_t + Delta(q_t B^g_t - q_t B_t).
```

This is the key benchmark QE equation for BGS. If the bank constraint is slack, purchases are neutral except for inefficiency costs. If it binds, purchases raise demand for private securities and lower excess returns. Private-security purchases have a direct coefficient of one; government-bond purchases act through `Delta`.

## Baseline Block F: Direct Household Security Holdings

GK2013 relaxes the no-direct-holding case by allowing households to hold securities subject to convex transaction costs. The household budget becomes:

```text
C_t + D^h_t + Q_t[S^h_t + kappa(S^h_t-S^h)^2/2]
    + q_t[B^h_t + kappa(B^h_t-B^h)^2/2]
= W_t L_t + Pi_t + T_t + R_t D^h_{t-1}
  + R^k_t S^h_{t-1} + R^b_t B^h_{t-1}.
```

Asset demands are:

```text
S^h_t = S^h + E_t Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})/kappa
B^h_t = B^h + E_t Lambda_{t,t+1}(R^b_{t+1}-R_{t+1})/kappa.
```

Total markets are:

```text
S_t = S^p_t + S^h_t + S^g_t
B_t = B^p_t + B^h_t + B^g_t.
```

This block is useful for BGS because BGS also lets households hold capital and bonds with portfolio adjustment costs.

## Baseline Block G: Macro Closure

The minimal GK2013 closure includes:

```text
Y_t = A_t K_t^alpha L_t^(1-alpha)
W_t = P^m_t(1-alpha)Y_t/L_t
Z_t = P^m_t alpha Y_t/K_t
K_{t+1} = xi_{t+1}[I_t + (1-delta)K_t]
Q_t = marginal cost of investment goods from capital-producer FOC
```

Retailers introduce Calvo price rigidity, and the government sets a Taylor rule plus LSAP fractions. BGS later replaces the sparse GK macro closure with SW-style medium-scale frictions.

## Baseline Block H: BGS Extension Map

The BGS extension should be read as:

```text
GK2013 bank/QE mechanism
+ SW2007 medium-scale macro frictions
+ ZLB as OBC solved/estimated via Boehl-style method
+ BGS liquidity injections and Fed balance-sheet observables
+ empirical Bayesian estimation/counterfactual package
```

The Step 0 proposal can responsibly propose work on BGS only after this model spine is explicit.

## Anti-Padding Statement

The derivation ledger does not try to hit 100-200 units by expanding algebra mechanically. It records only units needed to reconstruct the benchmark, map BGS extensions, or align to code/no-run evidence. Full foundation-chapter readiness remains blocked until the 100-200 unit target is met with source-grounded derivational value.
