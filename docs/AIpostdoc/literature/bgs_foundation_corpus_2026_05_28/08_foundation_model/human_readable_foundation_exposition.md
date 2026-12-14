# A Foundation Model For QE Through Constrained Banks

This note is a reader-facing foundation exposition for the BGS benchmark lane. It explains the
Gertler and Karadi (2013) two-asset LSAP model as the benchmark spine for BGS. It is not a thesis
snapshot, not an empirical replication, and not an executable validation.

## Why This Model Comes First

Large-scale asset purchases are not automatically powerful in a standard frictionless asset-pricing
model. If households and intermediaries can freely arbitrage across assets, a central bank swap of
short safe liabilities for long assets mostly changes who holds the assets, not the cost of
capital. The benchmark has to explain why that neutrality breaks.

Gertler and Karadi (2013) provide the closest foundation for the BGS case because they make QE
work through constrained intermediaries. Banks hold private securities and long-term government
bonds, but their ability to finance those assets is limited by an incentive constraint. When that
constraint binds, risky asset returns can exceed the safe return. Central-bank purchases then
matter because the central bank can absorb assets without facing the same private balance-sheet
constraint. BGS later embeds this mechanism in a richer Smets-Wouters-style empirical DSGE with
ZLB/OBC solution and estimation machinery; those are extensions, not the starting point.

## Households And The Pricing Kernel

The model begins with a representative household that contains workers and bankers. Workers supply
labor; bankers manage intermediaries and eventually transfer retained earnings back to the
household. Consumption is insured within the household, which keeps the aggregate side tractable
while still allowing banks to face financial frictions.

The household's saving decision defines the stochastic discount factor. In Gertler and Karadi
(2013, eq. 4),

```text
(eq:sdf)
E_t Lambda_{t,t+1} R_{t+1} = 1,
Lambda_{t,t+1} = beta u_{C,t+1}/u_{C,t}.
```

This equation is the safe-rate benchmark. It says that the safe gross real return is priced by the
household's marginal rate of substitution. The bank spread equations below are meaningful only
relative to this benchmark: a positive excess return is not inserted by assumption, but emerges
when bank balance sheets are constrained.

## Banks, Net Worth, And Franchise Value

A bank holds two long assets: claims on private capital and long-term government bonds. It funds
these assets with its own net worth and household deposits. Gertler and Karadi (2013, eqs. 7-8)
write the bank balance sheet and net-worth accumulation as

```text
(eq:bank-balance-net-worth)
Q_t s_t + q_t b_t = n_t + d_t,
n_t = R^k_t Q_{t-1}s_{t-1} + R^b_t q_{t-1}b_{t-1} - R_t d_{t-1}.
```

Here `Q_t s_t` is the value of private securities, `q_t b_t` is the value of long-term government
bonds, `n_t` is bank net worth, and `d_t` is deposits. The second line is the key timing object:
bank net worth rises when past asset returns exceed the cost of deposits and falls when asset
returns disappoint. A crisis is therefore not just a shock to returns; it is a shock to the future
capacity of the banking system to intermediate assets.

Bankers do not live forever as bankers. They survive with probability `sigma`; when they exit,
they pay retained earnings back to the household. Because financial frictions make retained net
worth useful for future intermediation, the banker values terminal net worth as in Gertler and
Karadi (2013, eq. 9):

```text
(eq:banker-value)
V_t = E_t sum_{i>=1} (1-sigma) sigma^{i-1} Lambda_{t,t+i} n_{t+i}.
```

The survival weights are part of the economics. A continuing banker values another unit of net
worth because it relaxes future balance-sheet constraints; an exiting banker simply transfers net
worth back to the household.

## The Incentive Constraint

The agency friction is simple and powerful. At the start of the period, a banker can divert a
fraction of assets. Private securities are easier to divert than government bonds, so the model
uses `theta` for the private-security diversion rate and `Delta theta` for government bonds, with
`0 <= Delta < 1`. Depositors fund the bank only if the banker's continuation value is at least the
divertible value of assets. Gertler and Karadi (2013, eq. 10) state the constraint as

```text
(eq:incentive)
V_t >= theta Q_t s_t + Delta theta q_t b_t.
```

This is the source of limits to arbitrage. If the bank expands its asset portfolio by issuing more
deposits, the gain from diversion rises. Depositors respond by limiting how much the bank can
borrow against a given amount of net worth.

## Spreads And The Bank-Adjusted Discount Factor

Let `lambda_t` be the multiplier on the incentive constraint. The bank prices risky assets using
the household discount factor multiplied by the shadow value of bank net worth. In Gertler and
Karadi (2013, eqs. 11 and 16),

```text
(eq:bank-sdf)
tilde Lambda_{t,t+1} = Lambda_{t,t+1} Omega_{t+1},
Omega_{t+1} = 1 - sigma + sigma partial V_{t+1}/partial n_{t+1}.
```

The term `Omega` says that a unit of future net worth is worth more when the bank continues and can
use it to expand intermediation. With this bank-adjusted stochastic discount factor, Gertler and
Karadi (2013, eqs. 12-13) characterize expected excess returns:

```text
(eq:spread-focs)
E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})
  = [lambda_t/(1+lambda_t)] theta,
E_t tilde Lambda_{t,t+1}(R^b_{t+1}-R_{t+1})
  = Delta [lambda_t/(1+lambda_t)] theta.
```

When the incentive constraint is slack, `lambda_t=0`, so discounted excess returns are zero. When
it binds, both excess returns become positive. The bond spread is smaller because the bond
diversion friction is weaker by the factor `Delta`. Combining the two first-order conditions gives
the asset-type relation emphasized by Gertler and Karadi (2013, eq. 22):

```text
(eq:relative-spreads)
E_t tilde Lambda_{t,t+1}(R^b_{t+1}-R_{t+1})
  = Delta E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1}).
```

This is already most of the intuition for QE 1 versus QE 2 in the benchmark. Purchases of assets
that relax the more severe private-security constraint have a stronger effect than purchases of
assets whose arbitrage friction is weaker.

## From Individual Banks To Aggregate Capacity

The same incentive constraint can be rewritten as a portfolio-capacity condition. When the
constraint binds, Gertler and Karadi (2013, eqs. 14-15) write

```text
(eq:leverage)
Q_t s_t + Delta q_t b_t = phi_t n_t,
phi_t =
E_t tilde Lambda_{t,t+1} R_{t+1}
/
[theta - E_t tilde Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})].
```

The left side is an adjusted measure of bank assets: government bonds receive the smaller weight
`Delta` because they are less exposed to the diversion friction. The right side says that adjusted
asset holdings cannot exceed a multiple of net worth. Aggregating across banks gives Gertler and
Karadi (2013, eq. 17):

```text
(eq:aggregate-bank-constraint)
Q_t S^p_t + Delta q_t B^p_t <= phi_t N_t.
```

Aggregate net worth evolves with surviving bankers' retained earnings and transfers to new
bankers. In Gertler and Karadi (2013, eq. 18),

```text
(eq:aggregate-net-worth)
N_t =
sigma[(R^k_t-R_t)Q_{t-1}S^p_{t-1}/N_{t-1}
     +(R^b_t-R_t)q_{t-1}B^p_{t-1}/N_{t-1}
     +R_t]N_{t-1}+X_t.
```

This is the financial accelerator in the benchmark. A fall in asset returns reduces `N_t`; lower
net worth tightens aggregate intermediary capacity; tighter capacity raises spreads; higher
spreads raise the cost of capital and depress investment.

## Central-Bank Purchases

The central bank can buy private securities and long-term government bonds. It finances these
purchases with short safe liabilities. Gertler and Karadi (2013, eqs. 19-20) write

```text
(eq:cb-balance-sheet)
Q_t S^g_t + q_t B^g_t = D^g_t,
S_t = S^p_t + S^g_t,
B_t = B^p_t + B^g_t.
```

Combining these market-clearing equations with the aggregate bank constraint gives the benchmark
purchase-effect inequality, Gertler and Karadi (2013, eq. 21):

```text
(eq:qe-inequality)
Q_t S_t <= phi_t N_t + Q_t S^g_t + Delta(q_t B^g_t - q_t B_t).
```

The inequality explains why QE is state-contingent. If the bank constraint is slack, private
intermediation adjusts and central-bank purchases are neutral asset swaps aside from resource
costs. If the constraint binds, central-bank purchases raise the effective demand for private
securities and push down the excess return on capital. Private-security purchases enter directly
through `Q_t S^g_t`; government-bond purchases enter through `Delta q_t B^g_t`, so they are weaker
when `Delta` is small.

## Household Arbitrage Limits

The benchmark also allows households to hold private securities and government bonds directly, but
with convex transaction costs. Gertler and Karadi (2013, eq. 23) imply household demands:

```text
(eq:household-asset-demands)
S^h_t = S^h + E_t Lambda_{t,t+1}(R^k_{t+1}-R_{t+1})/kappa,
B^h_t = B^h + E_t Lambda_{t,t+1}(R^b_{t+1}-R_{t+1})/kappa.
```

The parameter `kappa` controls how elastic household arbitrage is. As transaction costs fall,
households offset asset purchases more aggressively; as transaction costs rise, direct household
holdings become less responsive. With household holdings included, Gertler and Karadi (2013, eqs.
24-25) rewrite total asset markets and the bank constraint as

```text
(eq:household-market-clearing)
S_t = S^p_t + S^h_t + S^g_t,
B_t = B^p_t + B^h_t + B^g_t,
Q_t(S_t-S^h_t) <= phi_t N_t + Q_t S^g_t + Delta q_t[B^g_t-(B_t-B^h_t)].
```

This extension matters for interpretation. QE affects prices and returns only when arbitrage is
limited on both sides: banks must be balance-sheet constrained, and households must not fully undo
the central bank's portfolio shift.

## Minimal DSGE Closure

The model becomes a DSGE benchmark once the financial block is connected to production, investment,
pricing, policy, resource allocation, and market clearing. Gertler and Karadi (2013, eq. 32) use a
capital accumulation equation with a capital-quality shock:

```text
(eq:capital-accumulation)
K_{t+1}=xi_{t+1}[I_t+(1-delta)K_t].
```

Capital producers choose investment subject to adjustment costs, making the price of capital
`Q_t` the margin through which financial spreads affect investment. Retail firms introduce Calvo
price rigidity, so financial shocks can affect inflation and output dynamics rather than only real
asset returns. Policy is summarized by a Taylor rule and Fisher relation in normal times, while
crisis LSAP rules set central-bank purchases of private securities and government bonds. The
resource constraint and market-clearing conditions then close the benchmark economy.

For BGS, this is the right foundation order. GK2013 supplies the constrained-bank QE mechanism.
Smets and Wouters (2007) supply the richer macro backbone used later. BGS is the target extension:
it adds ZLB/OBC solution, balance-sheet observables, liquidity injections, and Bayesian estimation.
The methods and code evidence remain static/no-run witnesses until a separate executable plan
authorizes pydsge, Dynare, likelihood, posterior, MCMC, HMC, or long compute.

## What The Reader Should Take Away

The benchmark claim is not simply that central-bank purchases move yields. It is more specific:
central-bank purchases matter when private intermediation is constrained and when households do
not fully arbitrage away the portfolio shift. Bank net worth is the state variable that converts
asset-return shocks into intermediation capacity. The incentive constraint converts scarce net
worth into positive excess returns. The central bank matters because it can intermediate without
the same private balance-sheet constraint. The asset purchased matters because private securities
and government bonds relax the banking constraint with different strength.

That is the foundation BGS must build on. The later BGS apparatus should be read as an extension of
this mechanism, not as a substitute for explaining it.
