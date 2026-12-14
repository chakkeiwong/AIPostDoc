# Chapter 7: checked replacement equations

2026-10-21. Reviewer: `math_plan_review`, under the existing native review
assignment. This supplement checks the proposed repairs in
`chapter_7_mathematical_diagnosis.md`; it does not edit or accept a manuscript.
The protected PDF hash remains
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.

## Scope and skeptical preflight

Question: do the proposed price, wage and investment repairs follow from the
inspected source primitives, including growth, dates and shock units? The
comparator is the actual SW2007 ECB WP722 appendix and main equations, not
agreement with the chapter's desired endpoint. Pass requires the intermediate
FOC, aggregation and collection equations to give the reported coefficients.
A changed choice problem, missing drift, unjustified aggregation factor or
same-symbol shock rescaling vetoes a mathematical pass. Compilation and a
matching endpoint are not pass criteria. No simulation, estimation, provider
call or model-file execution is required.

The preflight found two assumptions needing explicit preservation: SW unions
buy homogeneous labor at a common household wage; they do not set household
specific labor supplies. Also raw investment grows at gamma, so its adjustment
function expands at gamma. The following derivation preserves both. It is a
first-order local calculation at a symmetric balanced-growth steady state,
with no first-order price/wage dispersion, indexation to steady inflation and
lagged inflation, and an interior reset choice. Convergence requires
`abs(b*xi_j)<1`, where `b=beta*gamma^(1-sigma_c)`. The source's state-dependent
discount weights have their steady values after linearizing a zero steady
FOC residual; they are not divided out of an expectation.

## 1. A common Kimball FOC calculation

Let `r` be a variety's price relative to its aggregate price; for labor use
`r=W(i)/W`. Let `eta(r)=-d log demand/d log r` and, at symmetry, define

```text
eta_bar>1,
phi=eta_bar/(eta_bar-1),
epsilon=d log eta/d log r | r=1,
D=1+(phi-1)*epsilon,
A=1/D.
```

Thus `eta_bar` is the level elasticity and `epsilon` is the curvature. With
SW's wage markup `phi_w=1.5`, `eta_w=3`; the calibrated curvature
`epsilon_w=10` is not that elasticity. For that calibration `D_w=6`.

For a generic Kimball aggregator `H(x)` with `x=L(i)/L` (replace `H` by `G`
for goods), holding the aggregate normalization fixed at symmetry gives

```text
eta(x)=-H'(x)/(x H''(x)),
d x/d log r | x=1=-eta_bar,
epsilon=1+eta_bar*[1+H'''(1)/H''(1)],
A=[1+H''(1)/H'(1)]/[2+H'''(1)/H''(1)].
```

The last expression equals `1/[1+(phi-1)*epsilon]`. A constant-elasticity
aggregator gives `epsilon=0`, hence `A=1`. These are local derivatives; no
global demand function absent from the source is being invented.

Write a surviving contract's log relative price as `r_hat_s`. Let `z_s` be
real marginal cost for goods, and `mrs_s-w_s` for a labor union. A possible
exogenous log-elasticity disturbance is `e_eta,s`, so to first order
`d log eta_s=epsilon*r_hat_s+e_eta,s`. After differentiating profits and
multiplying the FOC by the chosen price, its date-s bracket is

```text
F_s = 1-eta_s+eta_s*(unit_input_cost_s/contract_price_s).
F_bar = 1-eta_bar+eta_bar/phi = 0.
dF_s = -(eta_bar-1)*[D*r_hat_s-z_s-u_s],
u_s = -(phi-1)*e_eta,s.
```

At each future date, the objective weight multiplies this zero steady
bracket. Its first-order perturbation therefore vanishes in the product;
only its steady value multiplies `dF_s`. The discounted FOC is consequently

```text
0 = sum_{s>=0}(b*xi)^s E_t[D*r_hat_s-z_{t+s}-u_{t+s}].
```

This explains the needed curvature term and the legitimate weight
cancellation. It does **not** divide random hours/demand out of the original
expected sum. If the source shock is parameterized differently, `u` must be
mapped through that parameter's derivative; do not identify it with the
source's final additive Phillips-curve disturbance by name alone.

Source anchors: SW Appendix 1.1–1.2, printed48–50, price FOC(7) and index(8);
Appendix 1.4, printed51–52, labor demand and union FOC(21)/index(22).
Eichenbaum and **Fisher** (2004), NBER WP10617, Section2.1 eqs(7),(9) and
Appendix eqs(35)–(37), printed7–9 and28–29, explicitly give the goods-side
curvature derivative. The wage calculation here applies the same derivative
to SW's stated union problem. This is a local fill-in to the source's
compressed derivation.

## 2. Price reset, aggregation, and inflation

Use `x^p_t=log(P*_t/P_t)` and
`d^p_t=pi_t-iota_p*pi_{t-1}`, with inflation measured as a log deviation
from steady inflation. A surviving price has relative-price deviation

```text
r^p_{t,s}=x^p_t-sum_{j=1}^s d^p_{t+j}.
```

Its reset equation, with `a_p=b*xi_p`, is

```text
x^p_t=(1-a_p)*sum_{s>=0} a_p^s E_t[
          A_p*(mc_{t+s}+u^p_{t+s})
          +sum_{j=1}^s d^p_{t+j} ]
     =(1-a_p)*A_p*(mc_t+u^p_t)
          +a_p*E_t[x^p_{t+1}+d^p_{t+1}].
```

Curvature attenuates the marginal-cost/desired-markup gap. It does not
attenuate the inflation compensation sum.

Linearizing the aggregator and its zero-profit identity at a normalized
symmetric allocation gives the average relative-price deviation zero.
Splitting reset and non-reset firms therefore gives

```text
0=(1-xi_p)*x^p_t-xi_p*d^p_t,
d^p_t=((1-xi_p)/xi_p)*x^p_t.
```

There is no Kimball factor in this first-order aggregation coefficient.
Let `C_p=(1-xi_p)/xi_p` and
`kappa_p=(1-b*xi_p)*(1-xi_p)/(xi_p*D_p)`. Eliminating the reset price:

```text
d^p_t=kappa_p*(mc_t+u^p_t)
          +(b*xi_p)*(1+C_p)*E_t d^p_{t+1}
     =kappa_p*(mc_t+u^p_t)+b*E_t d^p_{t+1}.

(1+b*iota_p)*pi_t
 =iota_p*pi_{t-1}+b*E_t pi_{t+1}
    +kappa_p*mc_t+kappa_p*u^p_t.
```

To use SW's final-equation disturbance, define explicitly

```text
epsilon^p_t=kappa_p*u^p_t/(1+b*iota_p).
```

Then the pre-division equation contains
`(1+b*iota_p)*epsilon^p_t`, and division gives the chapter's desired
SW(10), with `mc=-mu^p`. Innovation standard deviations transform by the
same constant; variances transform by its square. Persistence and the MA
coefficient are unchanged under a constant nonzero rescaling.

The original chain instead gives forecast coefficient
`b*[xi_p+(1-xi_p)/D_p]`, which is unequal to `b` when curvature is nonzero.
The corrected chain above passes this algebraic check. Source anchors:
Eichenbaum–Fisher paragraph after(10) and eq(11), printed9; SW main(10),
printed14. Partial indexation and growth are the explicit local conversion
shown above, not a verbatim Eichenbaum–Fisher formula.

## 3. Wage contract clock and wage Phillips curve

Let `W*_t` be a nominal reset wage, `W_t` the aggregate nominal wage,
`w_t=log[(W_t/P_t)/(gamma^t*bar_w)]`, and
`mrs_t=log[(W^h_t/P_t)/(gamma^t*bar_w^h)]`. The source's indexation factor is

```text
X^w_{t,s}=gamma^s*product_{j=1}^s[
             Pi_{t+j-1}^{iota_w}*Pi_bar^{1-iota_w} ].
```

Using real stochastic discount factor
`M_{t,t+s}=beta^s*lambda_{t+s}/lambda_t`, an unambiguous t-goods objective is

```text
max_{W*_t} E_t sum_{s>=0} xi_w^s M_{t,t+s}
    [W*_t X^w_{t,s}/P_{t+s}-W^h_{t+s}/P_{t+s}]*L_{t+s}(i).
```

No undefined cumulative inflation denominator is needed. In SW, the union
takes the household wage `W^h` as given when changing its variety's wage.
Using household-specific hours in its own marginal disutility instead would
change the choice problem and generally introduce an additional elasticity
term; that is not the SW union problem.

Define `x^w_t=log(W*_t/W_t)` and
`d^w_t=w_t-w_{t-1}+pi_t-iota_w*pi_{t-1}`. A surviving contract relative to
the *future* aggregate wage is

```text
r^w_{t,s}
 =x^w_t-(w_{t+s}-w_t)
      +iota_w*sum_{j=1}^s pi_{t+j-1}-sum_{j=1}^s pi_{t+j}
 =x^w_t-sum_{j=1}^s d^w_{t+j}.
```

The `w_{t+s}-w_t` term is essential even with constant-elasticity demand.
It follows from the wage clock, independently of the Kimball calculation.
Applying Section1's differentiated FOC gives the exact first-order replacement
for the chapter's zero-sum equation:

```text
0=sum_{s>=0}(b*xi_w)^s E_t[
    D_w*(x^w_t-sum_{j=1}^s d^w_{t+j})
      -(mrs_{t+s}-w_{t+s})-u^w_{t+s} ].
```

Hence, with `a_w=b*xi_w`,

```text
x^w_t=(1-a_w)*sum_{s>=0}a_w^s E_t[
      A_w*(mrs_{t+s}-w_{t+s}+u^w_{t+s})
       +sum_{j=1}^s d^w_{t+j} ]
     =(1-a_w)*A_w*(mrs_t-w_t+u^w_t)
       +a_w*E_t[x^w_{t+1}+d^w_{t+1}].
```

First-order wage aggregation gives
`d^w_t=((1-xi_w)/xi_w)*x^w_t`, again without a Kimball factor. Therefore

```text
d^w_t=b*E_t d^w_{t+1}+kappa_w*(mrs_t-w_t+u^w_t),
kappa_w=(1-b*xi_w)*(1-xi_w)/(xi_w*D_w).

(1+b)*w_t
 =w_{t-1}+b*E_t w_{t+1}+b*E_t pi_{t+1}
   -(1+b*iota_w)*pi_t+iota_w*pi_{t-1}
   -kappa_w*mu^w_t+kappa_w*u^w_t,
mu^w_t=w_t-mrs_t.
```

Define `epsilon^w_t=kappa_w*u^w_t/(1+b)`. The pre-division collection
equation then contains `(1+b)*epsilon^w_t`. Dividing gives SW main(13) with
all of the chapter's intended `w_1,...,w_4` coefficients. This closes the
previous report's still-open wage-specific FOC calculation, conditional on
the stated SW union and curvature definitions. Source anchors: SW Appendix
1.4, printed51–52, especially(21),(22); main(12),(13), printed15. The
household MRS still needs the chapter's separate habit/growth repair: with
external habit level `h`, use `H=h/gamma` in its detrended consumption term.

## 4. Investment: raw growth, primitive shock and divided shock

Use raw trending levels `I_t,K_t`, `V^i_t=exp(v^i_t)`, `Q_t=exp(q_t)`
around `bar Q=bar V=1`, and `x_t=I_t/I_{t-1}`. SW Appendix(10),(17),
printed50–51, gives

```text
K_t=(1-delta)*K_{t-1}+V^i_t*[1-S(x_t)]*I_t,
S(gamma)=S'(gamma)=0, phi=S''(gamma)>0,

1=Q_t*V^i_t*[1-S(x_t)-x_t*S'(x_t)]
  +E_t[M_{t,t+1}*Q_{t+1}*V^i_{t+1}
                  *S'(x_{t+1})*x_{t+1}^2].
```

The current derivative is subtracted; the future saving is added. Define
`i_t=log[I_t/(gamma^t*bar I)]`. Then

```text
x_t=gamma*exp(i_t-i_{t-1}),
x_t*S'(x_t)=gamma^2*phi*(i_t-i_{t-1})+O(2),
S'(x_{t+1})*x_{t+1}^2
    =gamma^3*phi*(i_{t+1}-i_t)+O(2).
```

At the balanced-growth steady state,
`bar M=beta*gamma^(-sigma_c)`, so the future coefficient is
`bar M*gamma^3*phi=b*gamma^2*phi`. Perturbations of future `M,Q,V` multiply
the zero steady value of `S'`, hence do not enter this first-order term.
Thus

```text
q_t+v^i_t=gamma^2*phi*(i_t-i_{t-1})
              -b*gamma^2*phi*E_t(i_{t+1}-i_t),
D_i=(1+b)*gamma^2*phi,
D_i*i_t=gamma^2*phi*i_{t-1}+b*gamma^2*phi*E_t i_{t+1}
              +q_t+v^i_t,
epsilon^i_t=v^i_t/D_i,
i_t=i_{t-1}/(1+b)+b*E_t i_{t+1}/(1+b)
              +q_t/D_i+epsilon^i_t.
```

This is SW main(3), printed12. It does not permit the same shock symbol
before and after division. If the adjustment argument is normalized to one,
define a new function `S_tilde(z)=S(gamma*z)`; then
`S_tilde''(1)=gamma^2*phi`, preserving the same `D_i`.

For a single consistent detrending convention, let
`Ktilde_t=K_t/gamma^t` and `Itilde_t=I_t/gamma^t`. The exact law becomes

```text
Ktilde_t=(1-delta)/gamma*Ktilde_{t-1}
   +exp(v^i_t)*[1-S(gamma*Itilde_t/Itilde_{t-1})]*Itilde_t.
```

Define `k_t=log(Ktilde_t/bar Ktilde)` and
`s_I=bar Itilde/bar Ktilde=1-(1-delta)/gamma`. Its first-order law is

```text
k_t=(1-delta)/gamma*k_{t-1}+s_I*i_t+s_I*v^i_t
   =(1-delta)/gamma*k_{t-1}+s_I*i_t+s_I*D_i*epsilon^i_t.
```

This gives SW main(8), printed13. The shock persistence is unchanged; the
primitive innovation standard deviation equals `D_i` times the divided-shock
standard deviation, and its variance equals `D_i^2` times that variance.
The growth-one case (`gamma=1`) checks the normalization. The zero-curvature
case cannot be obtained by dividing by `D_i=0`: its primitive FOC is instead
`q_t+v^i_t=0`, with investment no longer selected by this interior adjustment
condition.

BGS Appendix C.58 literally omits the investment shock, while C.59 retains
it. Its level capital-producer FOC on printed46 contains the same `V^i`
primitive. Thus its literal C.58 is not obtained merely by renaming SW's q.
The manuscript must show the discrepancy and distinguish literal source from
the primitive-consistent local row. Absorbing `v^i` into q changes dependent
return and valuation equations and cannot be described as a cosmetic rename.

## Verdict and closure limits

Six independent symbolic derivative/collection checks were run with system
`python3` and SymPy1.14.0; all residuals are identically zero. The preserved
output is `chapter_7_algebra_checks.json`. These checks differentiate the
union/firm FOC and the level investment FOC, verify the curvature mapping,
and collect the corrected wage equation. They also retain the nonzero
original-price forecast-coefficient error. They validate these formal
identities, not the source interpretation or an economic implementation.

The corrected price, wage and investment chains above are **correct at first
order under the stated assumptions**. Their source targets are SW main(3),
(8),(10),(13); the source-compressed derivative steps have now been supplied.
The original Chapter7 chains remain wrong until these corrections and their
downstream shock definitions, growth/nominal-real conversions, and repeated
equations are integrated. A final manuscript witness must check that actual
integration. This supplement does not independently accept the eventual edit,
every BGS convention, a numerical implementation, or the whole document.

The separate display/exposition completion requested by root will be recorded
in the Chapter7 diagnosis. It must not be inferred from these focused checks.
