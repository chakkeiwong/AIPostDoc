# Independent review of the added mathematics

Reviewer: /root/math_plan_review. Date: 2026-10-22.

## Verdict and scope

**PASS for the 29 local mathematical additions identified below.** The
calculations preserve their stated level equations, dates, units and
first-order conventions. One date-description ambiguity was reported and
repaired: the lower-bound example now says “whose first slack date is
t+1,” rather than “ends at t+1.” A second wording repair now calls the installation expression the
“next-date derivative,” since it is a first derivative of next period's
installation, not a second-order derivative. Both repairs were inspected.

This is a review of specified new transformations, examples and intermediate
steps against frozen integrated_v16. It does not certify the entire book,
continuous reader comprehension, the original papers' completeness, every
source/code assertion, new simulations, or human release acceptance. Existing
historical numerical results retain their original status. Relocated
derivations were not counted as new algebra.

The protected comparator is the integrated_v16 PDF, 554 pages, SHA256
b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0.
Its hash and all eight comparator source hashes were checked. The first
review used the immutable copies in
/tmp/bgs_added_math_review_2026_10_22; subsequent source deltas were read
separately. The source-binding table at the end identifies these boundaries.

## Skeptical preflight and method

The main risks were using the wrong active chapter after section moves,
mistaking a changed normalization for an algebraic correction, removing a
conditional expectation, overlooking a trend factor, and accepting a numeric
example as evidence of a full equilibrium. The review compared distinct
additions with v16 and then reconstructed each calculation from its immediate
premises. Snapshot-to-current diffs were inspected before closing.

The primary criterion was equality to the stated relation, to the stated
order, with valid dimensions and information sets. A sign, coefficient,
date, normalization or missing-assumption defect would block that addition.
Finite arithmetic checks only verify the displayed examples; they do not
promote the economic model. No economic model, estimator, sampler, GPU job,
external review service or manuscript build was run. Only source reads,
hash/diff checks and small standard-library exact-arithmetic checks were used.

Locations below refer to the review snapshot unless marked “current
addition”; equation labels and quoted openings are more durable than line
numbers after subsequent edits. The manuscript sources are under
../../source relative to this record.

## Calculation-by-calculation findings

### M01 — Balance-sheet product rule and shares: PASS

Source: concept_first_part_i.tex:188–217,
eq:reader-level-balance-sheet and eq:reader-linear-balance-sheet.

At a positive steady state, d(QK_b)=K_b dQ+Q dK_b
=QK_b(q+k_b). Applying that rule to each asset and differentiating funding
gives QK_b(q+k_b)+Q^bB_b(q^b+b_b)=Nn+Dd. Division by
A=QK_b+Q^bB_b=N+D gives exactly the four shares in the text.
The two asset shares sum to one, as do the two funding shares; the four
shares together are not supposed to sum to one. The positive-steady-state
qualification and the separate treatment of zero-steady-state liquidity
are present.

### M02 — Calvo infinite tail and conditional expectation: PASS

Source: concept_first_frontmatter.tex:866–878,
eq:panel-reset-price-recursion.

Let a=beta*vartheta_p. Removing j=0 from
p*_t=(1-a) sum_{j>=0} a^j E_t[p_{t+j}+mc_{t+j}] leaves
a(1-a) sum_{h>=0} a^h E_t[p_{t+1+h}+mc_{t+1+h}].
Applying E_t to the next-date reset-price formula gives this same tail
by E_t E_{t+1} X=E_t X. Thus
p*_t=(1-a)(p_t+mc_t)+a E_t p*_{t+1}.
Subtract p_t and use
p*_{t+1}-p_t=(p*_{t+1}-p_{t+1})+pi_{t+1}; the displayed reset recursion
follows with the positive expected-inflation term.

The text explicitly places a in (0,1) and assumes convergent discounted
continuation. The manipulation uses the usual integrable/summable local
solution; a discount factor alone would not justify arbitrary divergent
paths. The addition makes no claim about such paths.

### M03 — Price-index differential: PASS

Source: concept_first_frontmatter.tex:889–905,
eq:panel-price-index-linear.

Differentiating P^(1-epsilon) at the common positive steady price gives
(1-epsilon)Pbar^(1-epsilon) p for every group. Cancelling this common
nonzero factor gives
p_t=vartheta_p p_{t-1}+(1-vartheta_p)p*_t.
Subtracting p_t from the right-hand weighted expression yields
vartheta_p(p_t-p_{t-1})=(1-vartheta_p)(p*_t-p_t).
Consequently pi_t=(1-vartheta_p)*tilde_p_t/vartheta_p.
The calculation is for the interior Calvo case, as used in the preceding
reset problem; the all-reset limit is treated as a different limiting case.

### M04 — Kimball profit-bracket differential: PASS

Source: bgs_mathematical_economic_teaching_reconstruction.tex:5596–5619.

For F=1-eta+eta*m/r, rbar=1 and mbar=(etabar-1)/etabar,
dF=(mbar-1)deta+etabar*mbar*(hat_m-hat_r).
Insert deta=etabar*(epsilon_p*hat_r+e_eta). Since
etabar*(mbar-1)=-1 and etabar*mbar=etabar-1,

    dF=(etabar-1)mc-[(etabar-1)+epsilon_p]hat_r-e_eta.

Writing n=etabar-1, D_p=1+epsilon_p/n and u^p=-e_eta/n makes this
-n[D_p*hat_r-mc-u^p], exactly as displayed. In particular, the sign of
the elasticity perturbation is negative before this normalization.
The zero steady profit bracket also justifies dropping first-order
perturbations of its multiplicative weights.

### M05 — Indexed-price contract drift: PASS

Source: main reconstruction:5627–5636,
eq:sw-reset-price-recursion.

With d^p_{t+1}=pi_{t+1}-iota_p*pi_t, a surviving price has next-date
relative log price tilde_p_t+iota_p*pi_t-pi_{t+1}
=tilde_p_t-d^p_{t+1}. Two periods subtract the two successive drifts;
the general sum follows by iteration. No future inflation date is shifted.

### M06 — Indexed-wage contract drift: PASS

Source: main reconstruction:5918–5941,
eq:sw-main-wage-reset-linear-zero-sum.

The surviving wage receives lagged inflation indexation and trend growth.
After removing the balanced-growth path, its one-period relative movement
is tilde_w_t-(w_{t+1}-w_t)+iota_w*pi_t-pi_{t+1}
=tilde_w_t-d^w_{t+1}.
Summing d^w_{t+j} telescopes the real-wage changes to w_{t+s}-w_t.
The displayed finite-horizon formula is therefore correct and retains the
aggregate real-wage drift that a price-only calculation would miss.

### M07 — Collecting the wage equation: PASS

Source: main reconstruction:5975–5996, eq:sw-wage-collect.

Expand d^w_t=b_w E_t d^w_{t+1}
+kappa_w(mrs_t-w_t+u^w_t).
The continuation contains -b_w*w_t-b_w*iota_w*pi_t.
Moving the wage term left produces (1+b_w)w_t; moving current inflation
produces -(1+b_w*iota_w)pi_t. The remaining terms are
w_{t-1}+b_w E_t w_{t+1}+b_w E_t pi_{t+1}
+iota_w*pi_{t-1}-kappa_w*mu^w_t+kappa_w*u^w_t.
Using epsilon^w=kappa_w*u^w/(1+b_w) gives the printed equation.

There is no missing kappa_w*w_t on the left: the text deliberately retains
mu^w_t=w_t-mrs_t as a single markup gap on the right. Expanding and moving
that gap would produce a different, equivalent collected form.

### M08 — Two-variable state/control matrix: PASS

Source: main reconstruction:7473–7496, eq:boehl-state-control.

For x_t=(s_{t-1},c_t)', P=diag(1,b), M=[[rho,a],[0,1]],
h=(0,d)' and m=(0,phi), the first matrix row is
E_t s_t=rho*s_{t-1}+a*c_t. The stated law makes s_t measurable at t,
so it is the original state equation. The second row is
b E_t c_{t+1}=c_t+d max(phi*c_t,rbar), which rearranges to the original
control equation with the negative payoff term. b!=0 makes P invertible
in this illustration. It does not by itself establish an equilibrium.
There is no future variable inside the maximum, so p=0 is correct.

### M09 — C.52 trend conversion, marginal utility and Euler collection: PASS

Source: chapter_7_source_led_archive.tex:2702–2780,
eq:bgs-c52-habit-stock-linear through eq:bgs-c52-derived-ladder.

Writing C_t=gamma^t*Ctilde_t gives
X_t=gamma^t(Ctilde_t-H*Ctilde_{t-1}), H=h/gamma.
Its stationary steady value is Cbar(1-H), hence
hat_X_t=(c_t-H*c_{t-1})/(1-H).
The log derivative of the stated multiplier is
-sigma_c*hat_X_t+(sigma_c-1)L^(1+sigma_l)l_t.
The stated labor FOC gives
L^(1+sigma_l)=W^h L/[C(1-H)], reproducing its labor coefficient.

Substitution into 0=E_t(hat_Lambda_{t+1}-hat_Lambda_t)+r^d_t gives

    0=-sigma_c/(1-H)[E_t c_{t+1}-(1+H)c_t+Hc_{t-1}]
      +(sigma_c-1)A_L/(1-H)[E_t l_{t+1}-l_t]+r^d_t.

Multiplying by (1-H)/sigma_c and solving yields the manuscript's
labor term (sigma_c-1)A_L*(l_t-E_t l_{t+1})/sigma_c and rate term
-(1-H)r^d_t/sigma_c. Division by 1+H gives every final coefficient.
This uses positive stationary surplus (H<1), nonzero sigma_c and the
declared first-order Fisher/wedge convention. The deterministic trend
in marginal utility belongs in the steady Euler relation; it does not
reappear as a log deviation.

### M10 — Ensemble centering and gain: PASS

Source: chapter_7_reader_route.tex:218–263, eq:reader-bgs-enkf.

Centering subtracts each row's mean across J members. Consequently
C_xz=Xbar*Zbar'/(J-1) has dimensions n_x by n_z, and
C_zz=Zbar*Zbar'/(J-1) has dimensions n_z by n_z.
In C_xz*C_zz^{-1} the common normalization cancels; multiplying by
z_t*1'-Z gives an n_x by J correction. The predicted-observation
ensemble already contains the measurement-error draws, so no extra R
is required in this written sample covariance.

Centered anomalies have rank at most J-1. The text correctly states that
J>n_z is necessary and full row rank is also required for the displayed
inverse. It expressly separates exact linear-Gaussian conditioning from
finite-ensemble approximation.

### M11 — Investment-shock normalization and capital-law difference: PASS

Source: paper_appendix_mathematical_issues_reader_chapter.tex:145–205.

The declared substitution is v_i=(1+b_i)gamma^2 S'' epsilon_i.
Subtracting the two written capital laws cancels inherited stock and
investment and leaves (1-a_K)b_i gamma^2 S'' epsilon_i.
For beta=.99, gamma=1, delta=.025, S''=1 and epsilon_i=.1,
the two contributions are exactly .004975 and .0025; their difference
is .002475. These are fixed-innovation comparisons.

If epsilon_alt=(1+b_i)epsilon, its innovation standard deviation is
multiplied by the same positive factor and its variance by the square.
The substitution must be made in both receiving equations, as the text
states; changing only one coefficient is not equivalent normalization.

### M12 — C.75 product rule: PASS

Source: paper-issues chapter:242–260, eq:repair-c75-product.

For H=(1-theta)+theta(1+mu)nu_n,
dH=theta[(1+mu)dnu_n+nu_n dmu]
=theta*nu_n[(1+mu)hat_nu_n+mu*hat_mu].
With Omega=M*H, dOmega=H dM+M dH
=Omega*hat_M+M dH. This gives the displayed steady factor M on the
continuation term. All hats require the positive steady values stated
in the passage. The product rule does not allow M to be dropped unless
an additional M=1 normalization is imposed.

### M13 — C.75 safe-return Euler mean and realized news: PASS

Source: paper-issues chapter:261–307, eq:repair-c75-corrected.

For the expressly safe real return known at t-1,
1=beta*R^d_{t-1}E_{t-1}M_t. Expand about
1=beta*R^d*M: 0=r^d_{t-1}+E_{t-1}hat_M_t.
Defining eta^M_t=hat_M_t+r^d_{t-1} then gives zero conditional mean.
Substituting hat_M_t=-r^d_{t-1}+eta^M_t in M12 produces both the
negative return coefficient and the retained realized news term.

The passage correctly avoids replacing a conditional-mean relation
with a pathwise identity. A nominal contract requires inflation conversion;
that restriction is stated. The +/- .02 illustration with Omega=1 and
suppressed news checks the sign only. This review does not establish
which convention historical bank code implements.

### M14 — Entrant trend factor and asset-value derivatives: PASS

Source: paper-issues chapter:319–377, eq:repair-entrant-bank-law.

Divide N_{n,t}=omega[Q_{t-1}K_{b,t-1}+Q^b_{t-1}B_{b,t-1}]
by gamma^t while the two lagged quantities contain gamma^(t-1).
The coefficient is omega/gamma. Applying the product rule with steady
Q=1 yields K_b(q_{t-1}+k_{b,t-1}) for capital and
Q^b B_b(q^b_{t-1}+b_{b,t-1}) for bonds. There is no return multiplier
in this starting law from which one could derive an additional R^d.

The fixed-price numerical comparison is exact: .1*100=10,
.1*80=8, and .1*170=17. It distinguishes ownership-sensitive bank
holdings from the total-asset and hybrid alternatives, without claiming
that a finite twenty-unit transfer is a log-linear simulation.

### M15 — Long-bond payoff differential: PASS

Source: paper-issues chapter:397–430, eq:repair-c79-corrected.

From R_t Q_{t-1}=xi+kappa_b Q_t, the first-order increment is
R Q(r_t+q_{t-1})=kappa_b Q q_t.
The cross-product r_t*q_{t-1} is second order. Cancelling positive Q
gives R(r_t+q_{t-1})=kappa_b q_t. Hence the current-price coefficient
is positive and the acquisition-price coefficient negative.
The decay parameter is kappa_b from the level law, not a fiscal
feedback parameter. The passage also correctly distinguishes this
realized payoff from an expected t+1 return spread.

### M16 — Likelihood factorization and posterior arithmetic: PASS

Source: main reconstruction:8456–8498,
sec:repair-posterior-accounting.

The probability chain rule gives the product of predictive conditional
densities; logarithms give their sum. A structural-coordinate posterior
kernel is ell+pi, while a minimization objective may be its negative.
The recorded differences obey the exact decimal identity
1.8231292=.0534862+1.7696430.
That arithmetic locates the larger recorded component in the prior; it
does not establish functional equality away from the matched point.
The text retains that boundary.

### M17 — Coordinate change and density Jacobian: PASS

Source: main reconstruction:8581–8601, eq:repair-density-transform.

For the declared one-to-one differentiable map with nonsingular Jacobian,
probability preservation gives p_z(z)=p_theta(T(z))*abs(det J).
Thus the log density on z is ell(T(z))+pi(T(z))+log abs(det J).
The passage correctly distinguishes transforming a density from merely
composing an optimization objective, and from specifying a prior directly
on z. No Jacobian is added twice under those distinctions.

### M18 — Logistic density example: PASS

Source: main reconstruction:8603–8615.

rho=(1+exp(-z))^{-1} has rho'=rho(1-rho).
A unit-density uniform prior on (0,1) therefore induces
p_z=rho(1-rho). At z=0 this is 1/4; at z=log(9) it is
(9/10)(1/10)=.09. The comparison concerns equally small intervals in z,
as required for a density, not equal intervals in rho.

### M19 — Hessian chain rule and logistic curvature: PASS

Source: main reconstruction:8652–8683, eq:repair-hessian-transform.

For f_z=f_theta(T)+g, differentiating
f'_z=f'_theta(T)T'+g' gives
f''_z=f''_theta(T)(T')^2+f'_theta(T)T''+g''.
For the logistic map, T''=rho(1-rho)(1-2rho),
g'=1-2rho and g''=-2rho(1-rho).
The multivariate counterpart is
J'H_theta J+sum_i(f_theta_i H_z T_i)+H_z g.
Only the middle term necessarily vanishes at a stationary structural
coordinate point; the log-Jacobian term generally remains.

As a concrete check, a uniform structural prior has zero structural
Hessian, but its logistic-coordinate log density has curvature -.5 at
z=0. The displayed covariance delta-method relation is correctly
qualified as local approximation and is not substituted for this
density-Hessian identity.

### M20 — Dated lower-bound margin example: PASS after wording repair

Source: main reconstruction, original snapshot:8713–8722,
sec:repair-obc-path; current text says “whose first slack date is t+1.”

max([-0.02,-0.01,.005],0)=[0,0,.005].
A proposed first slack date t+1 fails its nonnegative notional-rate
test because -.01<0. Binding through t+1 and exiting at t+2 passes
this particular exit test because .005>0. The example does not purport
to verify other equations or the infinite continuation.

The original “ends at t+1” was ambiguous between last binding date and
first slack date. This was reported to the editor and its replacement
was inspected. The numerical and date inference is now unambiguous.

### M21 — Consol one- and two-step payoff substitution: PASS

Source: parts_ii_iii_causal_reader_route.tex:687–712,
eq:reader-p23-consol-price.

R_{t+1}=(1+p_{t+1})/p_t implies
p_t=1/R_{t+1}+p_{t+1}/R_{t+1}.
Substitute p_{t+1}=(1+p_{t+2})/R_{t+2} to get the two coupon
terms plus terminal resale. Repeated substitution yields the finite
H-period identity. Taking conditional expectations is valid with the
stated integrability and vanishing expected terminal condition.
The passage retains E_t of the reciprocal product and expressly avoids
replacing it by a reciprocal of expected returns.

### M22 — Utilization cancellation in the capital payoff: PASS

Current addition: chapter_7_source_led_archive.tex, paragraph beginning
“To apply the utilization FOC,” before eq:bgs-marginal-product-payoff-linear.

The total differential is
d[UJ-Psi(U)]=(J-Psi'(U))dU+U dJ.
At the stated utilization FOC J=Psi'(U), the direct dU term cancels;
the variation of J itself remains. At U=1 and Psi(1)=0,
A=MC*J, so dA/A=mc+j. The immediately preceding production mapping
gives j=f-k^s, including gross output rather than silently substituting
net output. The added line therefore yields mc+f-k^s, as required.
The cancellation is an equilibrium/envelope statement, not an assertion
that J is constant or that utilization has no indirect effect.

### M23 — Two candidate Boehl spell dates: PASS

Current addition: main reconstruction, example beginning “set k*=2 and
compare k=1,” immediately after eq:boehl-transitory.

With immediate binding and k denoting the number of constrained periods,
k*=2 binds at t and t+1 and first becomes slack at t+2.
k=1 binds at t and first becomes slack at t+1.
Thus at the common date t+1, the longer candidate's notional index
must be below the floor and the shorter candidate's index at or above
it. The example correctly compares two distinct conditional paths.
This check supports the displayed dates; original-paper and code
attributions remain the responsibility of their existing source audit.

### M24 — Bank versus frictionless capital pricing: PASS

Source: parts_ii_iii_causal_reader_route.tex:993–1012,
following eq:reader-p23-q-level.

The earlier Chapter 4 Lagrangian derivative gives
(1+lambda_t)nu^k_t-lambda_t*theta=0, with
nu^k_t=E_t[M_{t,t+1}Omega_{t+1}(R^K_{t+1}-R_{t+1})].
Solving gives exactly the newly repeated bank condition. The return
definition divides the same rental-plus-resale payoff by its date-t
acquisition price. The positive wedge requires the positive multiplier,
positive divertibility and interior asset holding used in that derivation.

For comparison, the frictionless pricing identity implies
E_t[M R^K]=1. The text treats these as alternative pricing restrictions
under their different economic premises; it does not impose the
frictionless relation simultaneously on the constrained bank.
It also identifies the local GK multiplier and the later SW installation
multiplier separately.

### M25 — Both installation derivatives and the complete FOC: PASS

Source: parts_ii_iii_causal_reader_route.tex:1061–1102,
eq:reader-p23-investment-collection.

For G_t=exp(v_t)[1-S(g_t)]I_t and g_t=I_t/I_{t-1},
dg_t/dI_t=1/I_{t-1}, giving
dG_t/dI_t=exp(v_t)[1-S(g_t)-g_t S'(g_t)].
For g_{t+1}=I_{t+1}/I_t,
dg_{t+1}/dI_t=-I_{t+1}/I_t^2; multiplying this by
-exp(v_{t+1})I_{t+1}S'(g_{t+1}) gives the positive
exp(v_{t+1})g_{t+1}^2 S'(g_{t+1}) term.
The installation FOC therefore includes both dated derivatives with
the stated next-date discount and shadow value.

At g=gamma, S=S'=0 and
dS'=gamma S''(i_t-i_{t-1}). The current derivative contributes
v_t-gamma^2 S''(i_t-i_{t-1}).
The next-date derivative contributes
gamma^3 S'' E_t(i_{t+1}-i_t), multiplied by the steady shadow-value
ratio beta*gamma^(-sigma_c).
Their product is b_i*gamma^2 S'', where
b_i=beta*gamma^(1-sigma_c). With Q=mu/lambda, collecting the FOC
therefore gives exactly the displayed q+v relation.
The editor replaced “second derivative” with “next-date derivative”;
the inspected final wording now identifies its order and date correctly.

### M26 — Scalar prediction and observation covariance: PASS

Current addition: parts_v_vi_scientific_reader_route.tex, after
eq:reader-p5-state-prediction-moments; prerequisite:
sme_scene_computation.tex, eq:sme-computation-measurement.

The earlier scalar observation is y_t=n_t+eta_t, so H=1.
With independent innovations,
P^-=.8^2*.10+.016=.064+.016=.08.
Adding R=.08 gives S=.16, matching the earlier filter example.
Measurement noise is not itself carried by the economic transition;
its effect on posterior state uncertainty can nevertheless affect the
next prediction. The prose's distinction is valid under the declared
independent measurement-error model.

### M27 — Scalar affine forward values and limit: PASS

Current addition: parts_ii_iii_causal_reader_route.tex,
after eq:reader-p23-scalar-geometric-spell.

For x_{j+1}=.8x_j+1 and x_t=0, successive values are exactly
1, 1.8 and 2.44. For |n|<1,
sum_{j=0}^{k-1}n^j d converges to d/(1-n); if n=0 only the most
recent constant forcing survives. These are forward propagation examples,
not regime-admissibility checks.

### M28 — Terminal-conditioned initial controls: PASS

Current addition: parts_ii_iii_causal_reader_route.tex,
paragraph beginning “The earlier values 1,1.8,2.44.”

Imposing x_{t+k}=0 on the same law gives
x_t=-sum_{j=0}^{k-1}.8^j/.8^k.
For k=1,2,3 the exact values are -5/4, -45/16 and -305/64,
or -1.25, -2.8125 and -4.765625. Substituting each into its own
k-period law gives zero. The text distinguishes these unknown initial
controls from M27's forward states and retains the need for regime tests.

### M29 — Redundant versus inconsistent equations: PASS

Current addition: parts_ii_iii_causal_reader_route.tex,
eq:sme-efficient-inconsistent-rows.

Subtracting c_t-s_{t-1}=0 from c_t-s_{t-1}=1 gives 0=1.
The coefficient and augmented matrices therefore have different ranks.
Invertible coordinate or row transformations preserve the absence of
solutions. This differs from the earlier proportional-row example,
which has one independent restriction and is consistent. No inversion
or preprocessing method can remove this contradiction while preserving
the original system's solutions.

## Verification record and remaining boundary

Two short Python standard-library Fraction checks independently verified
the decimal shock contributions, posterior-gap sum, logistic values,
entrant example, dated floor, scalar covariance, affine forward values
and terminal-conditioned controls. Both completed with all assertions
passing. The general verdicts above rely on the displayed derivations,
not on those finite examples.

The additions were checked in TeX with their neighboring definitions.
No rendered-page verdict is made here. The root review retains
responsibility for compilation, equation numbering, prose integration,
continuous reading and release acceptance. Changes to a reviewed
formula or one of its required premises after the binding below require
a focused delta review.

## Source binding

Current source binding taken at 2026-10-22T07:59:12.544326+00:00.

| File | v16 SHA256 | Initial review snapshot SHA256 | Current reviewed source SHA256 |
| --- | --- | --- | --- |
| concept_first_frontmatter.tex | bd6595b61b296d73de776343a38ae89c8d308952e23b092630cc8788337c4873 | 837f3fb7acf91f3484228000856e9493594b2bf435926ab2d3da83af97ce55c9 | 837f3fb7acf91f3484228000856e9493594b2bf435926ab2d3da83af97ce55c9 |
| concept_first_part_i.tex | bfaaacf67a5df63f5ae2f5740ceb8baa57e05157552abe21b78cbe90e5836d6a | 419bd426b98e1ff5ba40083d89676552e43419bae95f3866a4990578ef0460d2 | 419bd426b98e1ff5ba40083d89676552e43419bae95f3866a4990578ef0460d2 |
| bgs_mathematical_economic_teaching_reconstruction.tex | 6eb22e6f3cc1a33ecf3731a9a5a2a6f45a0d66d2adc5fb7636d71a8e05df951a | 5b7f33da73f1284b549c7ad5220d02f29049e9c83ec157e58c3778416e477fb2 | 3c86d0faa1661b071fe8b19546135066a437dc51a4eb38ad6949d71361752d51 |
| chapter_7_source_led_archive.tex | 27444eb9fbea33c0989d1dbabb6400a47288b8f3ee626e8952de6d3981031f3c | 056f4226f55ab2ed46bb0073bede602a5b1114242b53b96e976a2e21e6b5b12e | f3e54e200b4ebaeffdc7bfa92b4819106f358da209cab61f1590f55468e5cc0f |
| chapter_7_reader_route.tex | 903db36800f24fb816a5368c501ec15ce6ec21ca48e9f86fb5ae7ee1872e72ed | f7a11144767357027b9168a121fb35dfbcb68290baf5cfe38a3cb4250f27cd19 | f7a11144767357027b9168a121fb35dfbcb68290baf5cfe38a3cb4250f27cd19 |
| paper_appendix_mathematical_issues_reader_chapter.tex | 572464220a707ff5b93dc76b1bba132493660cef59b1e05c6cd0ba64452c3fe9 | 0391358bd47008916c1df148b7cc15f0ab6de978ba2f99037f3a24c3a088f1bc | bf4e4a5094c70db1ca63c90bb8c7e8b9ed9ec1b22c00f362516d0cb5cb06cc5e |
| parts_v_vi_scientific_reader_route.tex | dc20ac123608a7a9900c0fbc4b567bcb07845c968178a2a9309e4eaeb3d5e164 | 5d6219e5071cdb92225e72464b8b823e77bd364ae6b7b8dabc7fc8d698639c9b | 6c17914202bd04d55d5f4fa932a06a701d8227e844776093d78ee4e10fdecb9a |
| parts_ii_iii_causal_reader_route.tex | b3a712a17019722d801c8479df851315371495f047c341c4d46ccf998ac7ffc1 | 500d099562d71b6632c0dca6cad3826f290c2e0c3f7e41255bbed2ef01f0b9b2 | b531b1d4c7fc882bf48f41dc35567a1fb11339530e080e94f2e40902bda94b20 |

The current entrant numerical example was relocated after its level-law
derivation without changing its contents. The added state/control labels
and scalar/terminal examples were inspected. Structural consolidation of
Chapters 14 and 16 is still pending: unchanged mathematics can carry
forward after a content comparison, while new algebra requires review.
The final bound source copies are retained in
/tmp/bgs_added_math_review_2026_10_22/final_binding for that comparison.
