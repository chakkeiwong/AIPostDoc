# SGU (2003) Debt-Elastic Closure Technical Note

Date: 2026-07-14

Source: NBER Working Paper 9270, Section 3 and stationarity sensitivity section.

The canonical incomplete-market small-open-economy model has a steady state
that depends on initial net foreign assets and contains a random-walk component.
SGU compare five stationarity devices. Model 2 makes the domestic interest rate
increase in aggregate foreign debt:

```text
r_t = r_world + p(d_t),
p(d) = psi_2 * (exp(d - d_bar) - 1).
```

The household takes the interest-rate schedule as given. Its bond Euler
condition is `lambda_t = beta*(1+r_t)*E_t(lambda_{t+1})`, and identical agents
imply individual debt equals aggregate debt in equilibrium. If
`beta*(1+r_world)=1`, then the steady-state premium is zero and the increasing
premium pins debt to `d_bar`. This removes the local random-walk asset position.

Aguiar-Gopinath use the same qualitative device with a very small elasticity
`psi=0.001`, normalized debt, and an explicit non-internalization assumption.
Pfeifer's published-paper implementation maps it as
`1/q = 1+r_star+psi*(exp(b(+1)-b_star)-1)`. The time index differs because the
code uses debt chosen for the next period and beginning-of-period stock
notation; the economic closure is aligned on static inspection.

SGU's broad result that common stationarity devices have similar
business-cycle-frequency dynamics is not imported as an Aguiar-Gopinath
validation result. It only supports treating the premium as a technical closure
whose calibration and timing still need target-specific numerical checks.

Nonclaims: this note does not establish global stationarity, the correctness of
`psi=0.001`, paper/code timing identity, or Table 5 numerical validity.

