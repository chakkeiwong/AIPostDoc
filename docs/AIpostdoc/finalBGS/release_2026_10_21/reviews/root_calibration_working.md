# Calibration working for the release repair

Baseline: August PDF SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
This is proposed mathematical repair evidence, not a repaired manuscript or
independent acceptance. Chapter 7's source-led investment and Kimball working
is preserved separately in `chapter_7_algebra_supplement.md`.

## Reset-price first-order condition: original (1.23) to (1.24)

The nominal-profit convention requires nominal unit cost `MC^n` and nominal
discount conversion `D(t,t+j)=[u'(C(t+j))/u'(C(t))]P(t)/P(t+j)` when beta^j
is outside the weight. The firm is atomistic: aggregate prices, consumption,
costs, and demand do not change with its own reset choice. With positive reset
price and CES elasticity epsilon>1,

```
Y_f(P*)=(P*/P)^(-epsilon)Y,
dY_f/dP*= -epsilon Y_f/P*,
d[(P*-MC^n)Y_f]/dP*
  = Y_f + (P*-MC^n)(-epsilon Y_f/P*)
  = (Y_f/P*)[(1-epsilon)P*+epsilon MC^n].
```

Provided differentiation may pass through the integrable discounted sum, the
interior first-order condition is its conditional expectation with weights
`(beta theta)^j D(t,t+j)`. Multiply by the positive current choice P* and
divide by `1-epsilon` to obtain

```
E_t sum_j (beta theta)^j D(t,t+j)Y_f(t+j)
  [P*_t-epsilon/(epsilon-1) MC^n(t+j)]=0.
```

The demand derivative alone does not show this collection. The repair must
display the intermediate derivative and the two algebraic operations in the
chapter. The cost formula earlier in that chapter must use nominal wages and
nominal rental prices if its output is to enter this nominal-profit expression.

## The further missing reset-price linearization

Use the symmetric zero-inflation, constant-output steady state of the
introductory no-indexation example. Let `a=beta theta<1`,
`p_t=log(P_t/Pbar)`, `n_t=log(MC^n_t/MCbar^n)`,
`z_t=log(P*_t/Pbar)`, and `mc_t=n_t-p_t`.
At the reference point `Pbar=mu MCbar^n`, so the markup error is zero.
First-order movements of D and Y therefore multiply a zero steady error;
only the first-order markup error remains. Dividing its steady positive weight
and using the geometric series yields

```
sum_j a^j E_t(z_t-n_(t+j))=0,
z_t=(1-a)sum_j a^j E_t n_(t+j),
z_t=(1-a)n_t+a E_t z_(t+1).
```

The last step splits j=0 and uses iterated expectations on the remaining sum.
Subtract `p_t` and write `z_(t+1)-p_t = (z_(t+1)-p_(t+1))+pi_(t+1)`:

```
x_t=(1-a)mc_t+a E_t[x_(t+1)+pi_(t+1)],
x_t=z_t-p_t.
```

Linearizing the CES price index, rather than assigning every nonresetter the
aggregate old price, gives `p_t=theta p_(t-1)+(1-theta)z_t` because random
nonreset selection preserves the old cross-sectional price-power average.
Hence `x_t=theta pi_t/(1-theta)`. Substitution gives the printed simple NKPC
with slope `(1-theta)(1-beta theta)/theta`. This requires `0<theta<1`; the
fully flexible endpoint is a separate limit, not substitution into a formula
with a zero denominator. The weight/convergence assumptions belong before the
linearization, and `mc=log[(MC^n/P)/(MCbar^n/Pbar)]` must replace the original
nominal-cost log definition.

## A feasible hard-cap bank example

Retain the chapter's stated capacity `A<=phi N`, limited household demand
`H=kappa s`, and clearing `S=G+H+A`. Define s as the capacity-scarcity return
after ordinary risk compensation. For nonnegative positions and 0<=G<=S,
complementarity is `s>=0`, `phi N-A>=0`, `s(phi N-A)=0`.
In the binding branch, `A=phi N`, so `s=(S-G-phi N)/kappa`; in the slack
branch `s=H=0`, `A=S-G`. Thus

```
s=max(0,(S-G-phi N)/kappa),
H=max(0,S-G-phi N),
A=min(S-G,phi N).
```

For S=120,N=20,phi=4,kappa=10, G=0 gives (s,H,A)=(4,40,80);
G=20 gives (2,20,80). Every row satisfies clearing and the hard cap.
Within the strictly binding region ds/dG=-1/kappa and ds/dN=-phi/kappa;
at the switch these are one-sided derivatives. G>=40 removes this scarcity
spread. The earlier soft pressure formula and its 2-to-1 example cannot remain
as another equation for this same hard-cap economy. The derived bank FOCs in
the source chapters are richer and must not be claimed to equal this toy rule.

## Resource-account convention behind original (7.55)

Start with `Y=C+I+G+a(U)Kprev`, `Ubar=1`, `a(1)=0`, and positive reference
C,I,G,Y,K. For hats defined as log deviations from their deterministic
reference paths, first-order differences satisfy

```
Ybar*Yhat = Cbar*Chat + Ibar*Ihat + Gbar*Ghat
             + a'(1)Kbar*Uhat.
```

The product's capital-stock derivative is zero because a(1)=0. Divide by
Ybar: `y=c_y c+i_y i+g_y Ghat+z_y u`, with
`z_y=a'(1)Kbar/Ybar`. This is a derivative coefficient, not a steady
expenditure share. If the source row has coefficient one on its government
disturbance, define that row's disturbance as `epsilon_g=g_y Ghat` (or its
explicit source-equivalent output-scaled spending deviation). The identities
`g_y=1-c_y-i_y` and `a'(1)=rentalbar` require precisely the zero-cost steady
state and utilization FOC. Changing the definition requires checking every
resource row and every shock-process coefficient using epsilon_g.

## Productivity level versus its logarithm: original (7.5)

With source shock epsilon_a a zero-centered log productivity deviation, level
production is `Y=exp(epsilon_a) Ks^alpha L^(1-alpha)-F`, not multiplication
by epsilon_a. Around epsilon_a=0 the former has unit productivity while the
latter has zero production before fixed costs. For net output Ybar>0 and
fixed F, first-order division by Ybar gives
`y=phi_p[epsilon_a+alpha ks+(1-alpha)l]`,
`phi_p=(Ybar+F)/Ybar`. Equivalently one can define a positive level process
A=exp(epsilon_a) and use A in the production function. The stochastic process
must then be identified as a process for log A, not a zero-centered level A.
