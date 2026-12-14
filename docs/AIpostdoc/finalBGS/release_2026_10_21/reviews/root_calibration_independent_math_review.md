# Independent mathematical review of the calibration repairs

Reviewer: native Codex `math_plan_review`. Date: 2026-10-21.
Reviewed: `root_calibration_working.md` and `root_calibration_checks.json`.
Target: proposed replacement mathematics for original (1.23)–(1.24), the
introductory reset-price linearization and bank illustration, and original
(7.5)/(7.10)/(7.55). This reviewer did not author those proposed repairs.
No manuscript acceptance is implied: the candidate text and its renders
must still implement the conditions below.

## Verdict and skeptical preflight

**The proposed equations are correct under the stated conventions, with the
integration conditions below.** They repair the identified targets instead
of merely changing an endpoint. The baseline is the August PDF with SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.

The review distinguishes exact CES differentiation, first-order equilibrium
approximations, and the explicitly simplified hard-cap bank. Symbolic residuals
are supporting algebra checks, not a release criterion or validation of the
whole DSGE model. No source reconstruction, model execution, data comparison,
or numerical experiment is required for this bounded review. The stopping
condition is a checked derivation for each proposed repair and a list of
conditions to verify in the candidate. Rendered visual acceptance is separate.

## Original (1.23) to (1.24)

With atomistic price setting, the aggregate price index, aggregate demand and
factor prices are fixed when the firm chooses its own reset price. For the
chapter's constant unit marginal cost, or equivalently its CRS variable-cost
function with fixed overhead accounted for separately,

```text
Y_f = (P*/P)^(-epsilon) Y,
dY_f/dP* = -epsilon Y_f/P*,
d[(P*-MC^n)Y_f]/dP*
 = (Y_f/P*)[(1-epsilon)P*+epsilon MC^n].
```

The claimed transition follows only after the product derivative includes
both the increased revenue per unit and the lost demand. Multiplying the
conditional expected FOC by the common, date-t-measurable reset price and
dividing by `1-epsilon` yields

```text
E_t sum_j (beta theta)^j D(t,t+j)Y_f(t+j)
 [P*_t-epsilon/(epsilon-1)MC^n(t+j)] = 0.
```

The proposed intermediate line is correct. It supplies the missing argument.
The reader must see `epsilon>1`, positive prices, an interior optimum, and
conditions permitting differentiation under the discounted sum. `MC^n` and
its factor-price inputs must be nominal. When beta is already outside,
`D=[u'(C_(t+j))/u'(C_t)] P_t/P_(t+j)` must not contain another beta factor.
This is a necessary FOC; no global-optimum theorem is being added here.

## Further reset-price linearization

At the symmetric no-indexation zero-inflation reference point,
`Pbar=mu MCbar^n`. Consequently every first-order movement in the discount
or quantity weight multiplies zero steady markup error. Retaining the
first-order error gives

```text
sum_j a^j E_t(z_t-n_(t+j)) = 0,
z_t = (1-a) sum_j a^j E_t n_(t+j),
z_t = (1-a)n_t+a E_t z_(t+1),       a=beta theta<1.
```

The recursion follows by splitting the first term and using iterated
expectations. With `x=z-p` and **real** marginal cost `mc=n-p`,

```text
x_t=(1-a)mc_t+a E_t[x_(t+1)+pi_(t+1)].
```

The independent check is to substitute the CES aggregation relation
`x_t=theta pi_t/(1-theta)`. The coefficient on expected inflation becomes
`a/theta=beta`, and that on marginal cost becomes
`(1-theta)(1-beta theta)/theta`, as proposed. This calculation requires
`0<theta<1`. The fully flexible endpoint must be read from the undivided
price-setting primitive.

Random nonreset selection preserves the cross-sectional old price-power
average. It does not make every inherited individual price equal to the
aggregate old price. The proposed explanation makes this distinction
correctly. Positive trend inflation, indexation or Kimball demand require
their own linearizations; this introductory result must stay within its
stated CES no-indexation setting.

## Hard-cap bank illustration

For `kappa>0`, `phi N>=0`, and `0<=G<=S`, the conditions

```text
A<=phi N, H=kappa s, S=G+H+A,
s>=0, (phi N-A)>=0, s(phi N-A)=0
```

have exactly the proposed binding and slack branches:

```text
s=max(0,(S-G-phi N)/kappa),
H=max(0,S-G-phi N),
A=min(S-G,phi N).
```

If `S-G>phi N`, capacity binds and households hold the residual. Otherwise
the scarcity spread is zero and banks hold `S-G`. With the proposed numbers,
G=0,20,40,60 gives `(s,H,A)=(4,40,80),(2,20,80),(0,0,80),(0,0,60)`.
Each satisfies clearing, nonnegativity, capacity and complementarity.

The spread is the capacity-scarcity component after ordinary risk
compensation; its measurement unit must be given, with kappa in compatible
holdings-per-spread units. `ds/dG=-1/kappa` and `ds/dN=-phi/kappa` apply
strictly inside the binding region, with one-sided derivatives at the kink.
This illustration is not a derivation of the richer GK/BGS bank FOCs. The
old soft-pressure formula cannot remain as a simultaneous law for this same
hard-cap economy.

## Original resource-account hats

For `Y=C+I+G+a(U)Kprev`, `Ubar=1` and `a(1)=0`, the total first-order
difference is

```text
Ybar*yhat=Cbar*chat+Ibar*ihat+Gbar*ghat
           +a'(1)Kprevbar*uhat.
```

The capital-stock term is zero because its derivative is `a(1)`. The
utilization term remains because its derivative is `a'(1)Kprevbar`. Thus
`z_y=a'(1)Kprevbar/Ybar` is a derivative coefficient, not a steady spending
share. The relevant rental is the real service rental from the utilization
FOC, not the total gross holding return on installed capital.

Define hats as log deviations from dated deterministic reference paths
before the display. Define `Kprevbar` as the inherited stock's reference
level at that same production date; otherwise growth factors can move
between the capital/output ratio and the coefficient. If the final resource
row gives the government disturbance coefficient one, set
`epsilon_g=g_y*ghat`, or state an equivalent output-scaled spending
deviation. Carry that definition through its shock process. `g_y` is a
positive spending/output reference share in this log formulation;
`c_y+i_y+g_y=1` relies on zero reference utilization cost.

## Original productivity (7.5) to MPL (7.10)

The repair `A_t=exp(epsilon_a_t)` is correct for a zero-centered log
productivity shock. Retaining the manuscript's deterministic trend, the
level labor derivative is

```text
MPL_t=(1-alpha)exp(epsilon_a_t)(Ks_t)^alpha
      gamma^[t(1-alpha)] L_t^(-alpha).
```

At a fixed date, or after consistent detrending, taking deviations from the
reference MPL yields

```text
mpl_t=epsilon_a_t+alpha(ks_t-l_t).
```

This displayed derivative and log step should accompany the change to
(7.5), because it answers the user's precise dependency complaint.
For net output with fixed overhead, `Ygross=Y+F` at the reference date, so

```text
y=phi_p[epsilon_a+alpha ks+(1-alpha)l],
phi_p=(Ybar+F)/Ybar.
```

The log process belongs to `epsilon_a=log A`, with A positive and reference
A=1. Reusing the same epsilon as a zero-centered multiplicative level would
reintroduce the original contradiction.

## Diagram checks and review limits

The two proposed diagram functions are algebraically consistent. At L=4,
`K=4/L` and its proposed tangent `K=2-L/4` both equal1 and both have
slope−1/4. The proposed quadratic and line have the same value1.5 and
slope0.2 at x=4.5. This does not accept their rendered positions, captions,
arrow directions, axis units or repeated uses. Fresh Chapter7 inspection
independently confirms a tangent defect in the old PDF118 visual.

| Decision | Criterion status | Veto status | Main remaining uncertainty | Next justified action | What is not concluded |
|---|---|---|---|---|---|
| Use the proposed calibration mathematics | Derivations and branches checked | No remaining algebra veto within the stated assumptions | Whether each convention is actually inserted and propagated through the candidate | Patch the manuscript and independently inspect the changed chains and renders | Whole-document correctness, release readiness or human acceptance |

No new scientific assumption is promoted here. The CES and hard-cap settings
remain explicitly restricted examples; their exact and first-order results
must not be generalized to the medium-scale BGS model without a separate
derivation.
