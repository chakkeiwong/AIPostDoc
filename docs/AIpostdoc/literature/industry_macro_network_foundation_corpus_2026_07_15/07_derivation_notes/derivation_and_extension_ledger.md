# Derivation And Extension Ledger

## Matrix Convention

Let `A[i,j]` be the share/value of input supplied by industry `i` and used by
industry `j`, divided by gross output of user `j`. Columns are production
recipes. This equals FSW `Gamma` and is the transpose of Acemoglu/Carvalho `W`.

## Quantity Requirements

If `f` is final demand and `x` is gross output,

```text
x_i = sum_j A[i,j] x_j + f_i
x = (I-A)^{-1} f.
```

This maps a final-demand change into all gross-output requirements. It is a
static accounting counterfactual, not a price-clearing dynamic equilibrium.

## Unit Costs

With fixed primary-factor prices and Cobb-Douglas cost shares, log unit cost in
user industry `j` is

```text
p_j = -a_j + sum_i A[i,j] p_i.
```

Therefore

```text
p = -(I-A')^{-1} a.
```

A positive productivity shock lowers the shocked industry's cost and the costs
of downstream users. The transpose is required because prices propagate from
supplier rows into user columns.

## Dynamic Output Growth

FSW equation (9), under its stated special-case restrictions, gives

```text
Pi  = (I-A')^{-1}
Phi = Pi diag(kappa)
X_t = Phi X_{t-1} + Pi epsilon_t.
```

For a one-time innovation at `t=0`,

```text
X_0 = Pi epsilon_0
X_h = Phi^h X_0.
```

The zero-network comparator sets `A=0` while leaving `kappa`, the shock, and
aggregation weights unchanged. Direct response is the zero-network path;
network spillover is total minus direct.

## Stability

Two checks are separate:

- `rho(A)<1` for the static Leontief systems;
- `rho(Phi)<1` for decaying output-growth IRFs.

Passing the first does not imply the second when capital shares are large.

## Extension Obligations

| Extension | Missing behavior | Data/equations required | Promotion diagnostic |
| --- | --- | --- | --- |
| Real U.S. industries | toy shares and labels | BEA make/use transformation and concordances | accounting identities and vintage robustness |
| Common factors | exogenous shock vector only | industrial output panel and identified factor model | held-out covariance/IRF fit versus independent-industry baseline |
| Capital and investment | special-case capital persistence | full FSW FOCs/resource constraints or another selected canonical model | steady state, Euler residuals, investment IRFs |
| Employment | no labor demand/supply response | sector production and household labor block | hours/employment response and aggregation checks |
| Sticky prices/monetary policy | flexible-price productivity model | sectoral Phillips curves, policy rule, nominal observables | monetary shock identification and price/output IRFs |
| Credit | no balance sheets or borrowing wedge | borrower/lender block and credit data | credit shock versus productivity-shock discrimination |
| Trade/exchange rates | closed economy | import shares, foreign demand, exchange-rate pass-through | trade balance and import-price responses |
| Input bottlenecks | Cobb-Douglas unit elasticity | CES/Leontief nests and elasticity evidence | compare propagation under documented elasticities |

