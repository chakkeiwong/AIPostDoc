# Phase 10a Round 5 Page Witness Packet

Date: 2026-05-16T23:07:38+05:00
Status: extracted text witnesses from the durable BGS PDF fixture.

Source PDF: `docs/FullRealLifeCaseStudy/00_sources/qe_bgs.pdf`
Source text: `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt`

These witnesses are not treated as ground truth. They are page-level source objects that later
ResearchAssistant tooling should replace with rendered page crops plus OCR-aligned equation boxes.

## banking_primitives_pages_49_52

- Pages: 49, 50, 51, 52
- Objects: bank balance sheet C.22, old-banker net worth law C.24, new-banker net worth C.25, aggregate net worth C.26, incentive constraint C.27, value-function guess C.28, banking FOCs C.29-C.31, continuation value and SDF C.33-C.38

### Extracted page 49

```text
own net worth Nt – use these funds to purchase capital securities from intermediate good
producers, Kb,t , and purchase government bonds Bb,t . Given these financial operations, the
balance sheet of a representative bank then follows as
Qt Kb,t + Qbt Bb,t = Nt + Dt + Ltq ,

(C.22)

where Ltq denotes exogenous emergency liquidity injections by the Federal Reserve. For
simplicity, we assume that central bank liquidity is lent at a zero nominal interest rate (i.e.
their real rate equals RtL = 1/Πt+1 , where Πt denotes gross inflation). Banks retain their
earnings and add it to their current net worth.
Bankers continue accumulating their net worth until they (involuntarily) exit the business, which occurs randomly with exogenous probability, 1 − θ. Conversely, bankers
continue their operations with probability θ. Draws from this lottery are i.i.d. and do not
depend on the banker’s history. When a banker leaves the sector, she adds her terminal
wealth, Vt , to the wealth of the household she is member of. Therefore, bankers seek to
maximize the expected discounted terminal value of their wealth
Vt = max Et

∞
X

(1 − θ)θi βi+1

i=0

= max Et β

Λt+1+i
Nt+1+i ,
Λt

Λt+1
[(1 − θ)Nt+1 + θVt+1 ] ,
Λt

(C.23)

where Λt denotes the household’s Lagrangian multiplier with respect to the budget constraint.
For the fraction, θ, of banks, which survives the exit lottery and continues to operate
their business, this gives rise to the following law of motion for their aggregate net worth
Ne,t = θ[Rkt Qt−1 Kb,t−1 + Rbt Qbt−1 Bb,t−1
q
L
−Rdt−1 Dt−1 − Rt−1
Lt−1
].

(C.24)

Note that while the interest rate on deposits raised in period t − 1 is determined in the same
period, the return of assets is risky and only determined after the realization of shocks at
the beginning of period t.
Each period new bankers enter the financial intermediation business. As in Gertler and
Karadi (2011), their starting capital makes up a share, ω, of last periods asset holdings of
the banking sector. The net worth of new banks is therefore
Nn,t = ω[Qt−1 Kb,t−1 + Qbt−1 Bb,t−1 ]

49

(C.25)
```

### Extracted page 50

```text
Combined, the aggregate net worth of the financial intermediation sector is
Nt = Ne,t + Nn,t .

(C.26)

Banks operate under perfect competition. If financial intermediation was frictionless,
the risk adjusted return on the bank’s asset should equal the return on deposits. As in
Gertler and Karadi (2013), however, bankers can divert a fraction of their assets and transfer it to their respective households. If they do so, their depositors will withdraw their
remaining funds and force the bank into bankruptcy. This moral hazard/costly enforcement problem creates an endogenous limit to the amount of deposits that households are
willing to supply. While the latter ensures that bankers earn a strictly positive excess return, it also creates limits to arbitrage, as bankers can not scale-up their balance sheet to
arbitrage away any price differences. In order to prevent a banker from diverting a fraction
of assets, households keep their deposits at a bank only as long as the bank’s continuation value is higher or equal to the amount that the bank can divert. Formally, the latter
condition is given by the following incentive compatibility constraint of the bank
Vt ≥ λk,t Qt Kb,t + λb Qbt Bb,t − λcbl Ltq ,

(C.27)

where λ j for j ∈ {k, b} denotes the respective fraction of capital claims or government
bonds that the bank can diverted. Following Dedola et al. (2013) and Gelain and Ilbas
(2017), we allow λk,t to be time-varying, formally following an AR(1) process in logs with
mean λk . Ultimately, this shock triggers variations in the divertibility of capital assets and
can be interpreted as variations in the trust depositors have in the quality of banks’ capital
assets.
To solve the bank problem, let an initial guess of the value function be of the form
Vt = νk,t Qt Kb,t + νb,t Qbt Bb,t + νn,t Nt + νL,t Ltq ,

(C.28)

where νk,t , νb,t , νd,t , and νL,t are time-varying coefficients. Maximizing (C.28) with respect
to Kb,t andBb,t subject to (C.27) yields the following first order conditions for capital claims,
governments bonds, and µt , the Lagrangian multiplier on the incentive compatibility constraint
µt
,
1 + µt
µt
,
νb,t = λb
1 + µt
νn,t Nt + (λcbl + νL,t )Ltq = (λk,t − νk,t )Qt Kb,t + (λb − νb,t )Qbt Bb,t .
νk,t = λk,t

50

(C.29)
(C.30)
(C.31)
```

### Extracted page 51

```text
Given that the incentive compatibility constraint binds32 , we can rewrite the last equation
above as
Qt Kb,t =

νL,t + λL q
νn,t
νb,t − λb b
Qt Bb,t +
Lt +
Nt .
λk,t − νk,t
λk,t − νkt
λk,t − νk,t

(C.32)

Intuitively, (C.32) states that banks’ demand for capital claims decreases in λ j for j ∈ {k, b},
which regulate the tightness of the incentive constraint with respect to capital claims and
government bonds. Central bank liquidity injections Ltq , on other hand, support the demand
for capital claims.
Substituting the demand for capital claims into (C.28), and combining the result with (C.29)
one can write the terminal value of the banker as a function of its net worth
Vt = (1 + µt )νnt Nt + [(1 + µt )νL,t + µt λL ]Ltq

(C.33)

A higher continuation value, Vt , is associated with a higher shadow value of holding an additional marginal unit of assets, or put differently, with a higher shadow value of marginally
relaxing the incentive compatibility constraint. Then, define the bank’s stochastic discount
factor as

Λt 
(1 − θ) + θ(1 + µt )νn,t ,
(C.34)
Ωt ≡
Λt−1
and substitute (C.33) into the Bellman equation (C.23). Using the law of motion for net
worth (C.24), one can then write the value function as


Vt =βEt Ωt+1 ((Rkt+1 − Rdt )Qt Kb,t + (Rbt+1 − Rdt )Qbt Bb,t + (Rdt − RL,t )Ltq + Rdt Nt )

Λ
t+1
q
θ[(1 + µt+1 )νL,t+1 + µt+1 λL ]Lt+1
+ βEt
Λt
Finally, verifying the initial guess for the value function yields
νk,t = βEt Ωt+1 (Rkt+1 − Rdt ),
νb,t = βEt Ωt+1 (Rbt+1 − Rdt ),
νn,t = βEt Ωt+1 Rdt


Λt+1
νL,t = βEt Ωt+1 (Rdt − RtL ) + θρcbl
[(1 + µt+1 )νL,t+1 + µt+1 λL ] ,
Λt
32

(C.35)
(C.36)
(C.37)
(C.38)

The constraint binds in the neighborhood of the steady state. For convenience, we make the assumption
that it is binding throughout all experiments.

51
```

### Extracted page 52

```text
where the last equality follows from the fact that Ltq follows an AR(1) in logs with persistence parameter ρcbl .
Appendix C.4 Policy and market clearing
The policy makers in our model are the central bank as conductor of interest rate policy
and QE, and the government sector.
Monetary Policy
We model conventional monetary policy as a standard reaction function with the central bank responding to deviations of inflation from its target, the output gap its growth
rate and the credit spread
s ρ 
Rts  Rt−1
Πt ϕπ  Yt ϕy   Yt ϕdy  Et [Rkt+1 ]/Rdt −ϕs 1−ρ
=
∆ ∗
vr,t ,
Rn
Rn
Π
Yt∗
Yt
Rk /Rd

(C.39)

with the ZLB constraint
o
n
Rnt = max R̄, Rts ,

(C.40)

where we refer to the unconstrained nominal rate Rts as the notional (or shadow) rate.

Yt∗ denotes the potential output and ∆ YY∗t denotes the growth in the output gap. The
t
parameter ρR expresses an interest rate smoothing motive by the central bank over the
notional rate and ϕπ , ϕy , ϕdy , and ϕ s are feedback coefficients. The max-operator in (C.40)
reflects the zero lower bound (ZLB) on the nominal interest rate Rnt , which we take into
account in our estimation procedure. For this purpose, R̄ denotes the exact level at which
the ZLB binds.33 When the economy is away from the ZLB, the stochastic process vr,t
– which follows an AR(1) in logs – represents a regular interest rate shock. However,
when the nominal interest rate is zero, vr,t may not directly affect the level of the nominal
interest rate. Instead, vr,t affects the expected path of the notional rate, first through its own
persistence and second through the persistence in the notional rate, and therefore alter the
expected duration of the lower bound spell. At the ZLB, it can hence be viewed as a
forward guidance shock.
We capture emergency liquidity injections with as an exogenous variable that eases
banks’ incentive compatibility constraint (C.27) and thereby stimulates lending. In our
estimation, we feed these liquidity injections into the model and assume they follow AR(1)
33

Given that, empirically, the Federal Funds rate remained strictly above zero, we choose R̄ to be slightly
above one in our estimation. Moreover, due to the fact that the Fed never implemented negative rates, we
use the term “zero lower bound” and “effective lower bound” interchangeably.

52
```

## linearized_banking_pages_56_57

- Pages: 56, 57
- Objects: linearized FOCs C.69-C.70, linearized incentive-constraint FOC C.71, shadow values C.72-C.74, banker SDF C.75, old/new banker laws C.76-C.77, lower bound C.80

### Extracted page 56

```text
Equation (C.67) is the New Keynesian Phillips curve. The last term in parenthesis corresponds to the marginal cost of production. As we employ the Kimball aggregator, the
sensitivity of inflation to fluctuations in marginal cost is affected by the market power of
firms, represented by the steady state price markup, (Φ − 1).34 Furthermore, the curvature
of the Kimball aggregator, ϵ p , affects the adjustment of prices to marginal cost, since a
higher ϵ p implies a higher degree of strategic complementarity in price setting and dampens the price adjustment to shocks.
wt =

1
1 + βγ

(wt−1 + ıw πt−1 ) +
+

βγ

Et [wt+1 + πt+1 ] −

1 + βγ
(1 − ζw βγ)(1 − ζw )

1 + ıw βγ
1 + βγ

(1 + βγ)ζw ((λw − 1)ϵw + 1)

πt
(C.68)

(wht − wt )

Equation (C.68) is the Wage Phillips curve. wht is the wage that would prevail in the
absence of market power by unions. Therefore, (wt − wht ) is the wage markup. Analogous
to Equation (C.67), the terms λw and ϵw represent the steady state wage markup and the
curvature of the Kimball aggregator for labor services.
The financial sector
The variable µt is the Lagrangian multiplier on the incentive constraint of financial
intermediaries.
Linearizing the banks’ first order conditions for capital assets and bonds yields
λk
(ν̂k,t − λ̂k,t ) = µ̂t ,
λk − νk
ν̂b,t = ν̂k,t − λ̂k,t ,

(C.69)
(C.70)

The first order condition for the Lagrangian multiplier of the incentive constraint can
be linearized as
(λ̂k,t − ν̂kt )Kb + (λk − νk )Kb (qt + kb,t )
=Qb Bb (νb ν̂b,t + (νb − λb )(qbt + bb,t )) + (νL + λL )Ltq + νn N(ν̂n,t + nt )

(C.71)

Note: as the steady state of central bank liquidity injections is zero, Ltq denotes absolute
deviations instead of log-deviations.
34

Note, that in equilibrium, the fixed cost parameter is related to the steady state price markup by a zero
profit condition.

56
```

### Extracted page 57

```text
The shadow value of capital assets, government bonds and net worth for financial
intermediaries are
k
νk ν̂k,t = βΩEt (Ω̂t+1 (Rk − Rd ) + Rk rt+1
− Rd rtd )

(C.72)

b
νb ν̂b,t = βΩEt (Ω̂t+1 (Rb − Rd ) + Rb rt+1
− Rd rtd )

(C.73)

ν̂n,t = Et Ω̂t+1 + rtd

(C.74)

Note, that we can omit the shadow of central bank liquidity injections for financial intermediaries as it does not affect the rest of the equilibrium dynamics.
Acknowledging that ΛΛt−1t Rdt = 1, we can linearize the stochastic discount factor of
financial intermediaries as
d
+ θ((1 + µ)νn ν̂n,t + νn µµ̂t )
ΩΩ̂t = Ωrt−1

(C.75)

The remaining equations are the linearized law of motion of bankers, and the linearized
equation, defining the starting capital that new bankers have, when they enter the sector
Nnt = γθ [(Rk − R)Kb (qt−1 + kb,t−1 ) + Rk Kb rtk + (Rb − R)Qb Bb (qbt−1 + bb,t−1 ) + Qb Bb Rb rtb
q

d + Rd Nn ] + Nn ,
+(R − RL )Lt−1 − Rd Drt−1
t−1
n,t

(C.76)

ω
(Kb (qt−1 + kb,t−1 ) + Qb Bb (qbt−1 + bb,t−1 )))
γ

(C.77)

and
Nn nn,t =

Policy and exogenous processes
The fiscal sector can be summarized by the linearized budget constraint, which already
entails the tax rule (C.78), and the linearized return on long-term bonds, (C.79).
Rb Qb B b
B
(rt + qbt−1 + bt−1 ) ∗ Ggt − κτ bt−1 = Qb B(qbt + bt ),
γ
γ

(C.78)

−Rb (rtb + qbt−1 ) = κτ qbt

(C.79)

Equation (C.80) is the linearized Taylor rule in terms of the shadow interest rate.
rtn = max{0, rts },

(C.80)

L̃t = ρcbl L̃t−1 + ϵCBL,t ,

(C.81)

57
```

## household_real_pages_54_55

- Pages: 54, 55
- Objects: consumption Euler C.52, deposit and Fisher equations C.53-C.54, portfolio adjustment FOCs C.55-C.56, wage/marginal-rate condition C.57, investment and capital block C.58-C.68

### Extracted page 54

```text
As for market clearing, the aggregate resource constraint in real terms reads
Yt = Ct + It + Gt + a(Ut )Kt−1 ,

(C.49)

where the last term on the right hand side of the equation marks the resource costs of
adjusting the utilization of installed capital. Finally, in the asset market we have
Kt = Kb,t + Kh,t + Kcb,t ,
Bt = Bb,t + Bh,t + Bcb,t .

(C.50)
(C.51)

Appendix C.5 Linearized Equilibrium conditions
This subsection briefly presents the linearized equilibrium conditions. Small letters
denote the log-deviation of the corresponding variable from its steady state value.
Non-financial part of the economy
With the exception of Equations (C.55), (C.56), and the equation for the return on
capital, the equations in this subsections are identical to those of the model by Smets and
Wouters (2007).
Equation (C.52 is the Euler equation for consumption. The presence of habit formation
justifies the presence of lagged consumption in the equation.
ct =

h/γ
1
(σc − 1)(W h L/C)
ct−1 +
Et [ct+1 ] +
(lt − Et [lt+1 ])...
(1 + h/γ)
1 + h/γ
σc (1 + h/γ)
(1 − h/γ) n
(r − Et [πt+1 ] + vu,t ),
−
(1 + h/γ)σc t

(C.52)

The deposit rate is given by
rtd = rrt + vu,t ,

(C.53)

and the relationship between the real and the nominal interest rate is given by the Fisher
equation
rrt = rtn − Et [πt+1 ].
(C.54)
The linearized conditions that relate to the households’ choices of capital assets and
government bonds are
Rk k
rt+1 − rtd ),
R
Rb b
κBh bh,t =
r − rtd ).
R t+1

κKh kh,t =

54

(C.55)
(C.56)
```

### Extracted page 55

```text
The efficient wage equals the marginal rate of substitution between consumption and
leisure and reads
1
wht =
(ct − hγct−1 ) + σl lt .
(C.57)
(1 − hγ)
Equation (C.58) is the linearized first order condition for investment
it =

1
1+β

[it−1 ] +

β
1+β

Et [it+1 ] +

1
(1 + β)γ2 S ′′

qkt

(C.58)

where β = βγ(1−σc ) . The dynamics of investment are governed by Tobins q. S ′′ is the
steady state value of the second derivative of the investment adjustment cost function. The
accumulation equation of physical capital reads
kt = (1 − δ)/γkt−1 + (1 − (1 − δ)/γ)ît + (1 − (1 − δ)/γ)(1 + β)γ2 S ′′ vi,t .

(C.59)

The marginal cost of the firms and the marginal product of capital are given by (C.60) and
(C.61), while (C.62) is the equation for the return on capital.
mct = wt − zt + α(lt − kt )

(C.60)

mpkt = wt − kt + lt

(C.61)

Rk rtk = MC ∗ MPK(mct + yt − kt ) + (1 − δ)qt − Rk qt−1 .

(C.62)

The relation between physical capital and effective capital is given by (C.63). Here, parameter ψ is the elasticity of the capital utilization adjustment cost function and normalized
to be between zero and one.
kt = ut + kt−1 .
(C.63)
1−ψ
ut =
mpkt .
(C.64)
ψ
(C.65) is the aggregate production function, and (C.66) is the aggregate resource constraint.
yt = Φ(αkt + (1 − α)lt + zt )
(C.65)
yt =
πt =

β
1 + ıpβ

Et πt+1 +

ıp
1 + ıpβ

G
C
I
Rk K
gt + ct + it +
ut
Y
Y
Y
Y

πt−1 +

(1 − ζ p β)(1 − ζ p )
(1 + βı p )ζ p ((Φ − 1)ϵ p + 1)

(C.66)
(wt − zt + αlt − αkt )
(C.67)

55
```
