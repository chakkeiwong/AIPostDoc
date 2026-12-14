# Final review of the post-v3 mathematical additions

Reviewer: /root/math_plan_review. Date: 2026-10-22.

**Scoped algebra verdict: PASS. Consolidated-reference verdict for frozen
monograph_v4: BLOCKED by FAM-R1 below.** The additions checked here have the
needed assumptions and follow from the stated premises. One surviving label
prints the wrong equation number despite linking to the correct display.
The parent was notified immediately. A clean compilation did not detect it.

## Scope and exact version

This review covers the post-v3 additions specified by the parent: unit cost;
the two scalar Gaussian updates and vector conditioning; density Hessians;
leverage definitions; the C.75 product rule, Euler condition and news; the
start-capital clock; quarterly/annualized GDP conversions; and the QL control
normalization and one-branch recursion. It also reconciles the 51-label
consolidation map with the earlier Chapter 16 review. Earlier reviews remain
the evidence for additions outside this scope.

The reviewed source is build_evidence/monograph_v4/source, compared with
monograph_v3 and, for the removed duplicate equations, the preserved
integrated_v16 source and ch16_before_consolidation.tex. The frozen build
manifest reports exit code 0, unchanged source during the build, and 529 PDF
pages. The PDF SHA256 is:

    d0decce009e5d096bbeee1890881377bcf162d521519d928e041b4ebca7d9063

The preflight focused on sign and timing changes, loss of assumptions during
compression, Gaussian formulas applied outside Gaussian premises, nonlinear
coordinate transformations mistaken for covariance identities, missing rank
conditions, GDP units, and aliases attached to the wrong mathematical object.
The baseline and evidence answer those questions directly. Counts and build
success identify coverage; they are not mathematical acceptance criteria.
No model execution, new estimate or broader source survey was required.

## FAM-R1: the transition/measurement alias prints the wrong number

Location: frozen parts_v_vi_scientific_reader_route.tex, line 57, and the
reference at line 327. The label eq:reader-p5-transition is outside the
equation environment, immediately after its end. The compiled auxiliary file
records:

    eq:panel-state-measurement -> number 20.5, page 340, anchor equation.20.5
    eq:reader-p5-transition    -> number 20.2, page 340, anchor equation.20.5

Thus the second reference prints (20.2) although the intended combined
transition/measurement display is (20.5). The old measurement label was
redirected to this second label in the consolidation map, so destination
existence alone does not establish a correct reference.

Required repair: place eq:reader-p5-transition inside the equation environment
beside eq:panel-state-measurement, or redirect every reference to the latter.
Rebuild and verify the auxiliary records and the rendered reference. All 44
distinct mapped destinations are present in the v4 auxiliary file; this is the
only number-versus-equation-anchor discrepancy among them. The final build
log contains no undefined-reference or multiply-defined-label warning.

## Checked derivations

### 1. Unit cost — PASS

concept_first_frontmatter.tex, approximately lines 680–739.

For positive inputs and productivity, 0 < alpha < 1, and nominal input
prices w and r_k, the conditional cost-minimization FOCs give

    zeta = K/L = alpha w / [(1-alpha)r_k].

Substituting Y = A zeta^alpha L into total cost gives

    MC = (w+r_k zeta)/(A zeta^alpha)
       = r_k^alpha w^(1-alpha)
         / [A alpha^alpha (1-alpha)^(1-alpha)].

At fixed prices the optimized cost is linear in Y, so unit cost equals
marginal cost. The nominal-price convention is explicit and is maintained
when the later passage calls this MC^n.

### 2. Scalar posterior quadratic and gain — PASS

statistical_object_handoff.tex, approximately lines 35–63.

Gaussian prior and independent Gaussian measurement error, with P,R > 0,
give the negative log posterior, up to a constant,

    [(z-a)^2/P + (y-z)^2/R]/2.

Its stationary point satisfies (m-a)/P = (y-m)/R, hence

    m = (Ra+Py)/(P+R) = a + P(y-a)/(P+R).

Strict positive curvature gives a unique quadratic center, which is also
the Gaussian mean. The example a=0.8, y=1.4, P=R=0.08 gives m=1.1.

### 3. Scalar square completion — PASS

sme_scene_computation.tex, approximately lines 25–62.

With V=PR/(P+R) and m=(Ra+Py)/(P+R), the identity is

    (z-a)^2/P + (y-z)^2/R
      = (z-m)^2/V + (y-a)^2/(P+R).

The constant term, posterior variance and gain are correct. In the stated
example, P=R=0.08 gives V=0.04 and gain 0.5; a=8 and y=10 give m=9.
The accompanying likelihood contribution excludes the explicitly omitted
constant -log(2 pi)/2. Its one-residual variance optimum S=4 is correct;
this is an illustrative likelihood calculation, not parameter evidence.

### 4. Vector Gaussian conditioning — PASS

parts_v_vi_scientific_reader_route.tex, approximately lines 140–185.

The fixed-regime, independent Gaussian premises and positive-definite
innovation covariance S are stated. Put e=x-a and v=He+eta. Their joint
covariance is

    [[P, PH'], [HP, S]], with S=HPH'+R.

For u=e-Kv, Cov(u,v)=PH'-KS vanishes at K=PH'S^(-1). Joint Gaussianity
makes u and v independent. Expanding its covariance gives

    Var(u)=P-KHP-PH'K'+KSK'=P-KSK'.

The conditional mean a+Kv and the posterior covariance therefore follow.
Matrix dimensions and transpose placement are correct. The conclusion is
conditional on the stated Gaussian fixed-regime calculation.

### 5. Density Hessian and covariance reminder — PASS

The same source, approximately lines 420–450.

The scalar chain rule contains both f_theta' theta'' and g''. Its vector
form is

    H_z f_z = J' H_theta f_theta J
              + sum_i f_theta_i H_z theta_i + H_z g,
    g = log|det J|.

Stationarity of f_theta removes the middle term but not the density
Jacobian curvature. A mapped theta-density mode need not be a z-density
mode. The covariance transport J Sigma_z J' is explicitly a local proposal
approximation, with an inverse formula only when J is nonsingular.

### 6. Leverage definitions — PASS

The same source, approximately lines 398–415.

The passage defines eta as the marginal continuation value of net worth,
nu_k as the private asset's excess continuation value, and lambda as its
divertible fraction. The displayed coefficient

    phi = eta/(lambda-nu_k)

follows from the binding relation (lambda-nu_k)A=eta N in the private-asset
or adjusted-asset convention. The stated eta>0 and lambda>nu_k conditions
make the coefficient positive and finite. It is described as a leverage
coefficient; this is not a new claim that the same scalar formula is an
unadjusted total-assets/net-worth ratio for every multiasset specification.

### 7. C.75 product rule, Euler condition and realized news — PASS

errors_and_gaps_linear_synthesis.tex, approximately lines 180–240.

From Omega=MH and H=(1-theta)+theta(1+mu)nu_n,

    dOmega = Hbar dM + Mbar dH,
    dH = theta[(1+mubar)dnu_n + nu_nbar dmu].

Dividing by Omegabar=Mbar Hbar gives the displayed coefficient
theta(1+mubar)nu_nbar/Hbar on
[hat nu_n + mubar/(1+mubar) hat mu]. The absence of an extra Mbar in
that normalized coefficient is the correct cancellation, not a lost term.
The passage restricts hats to positive references and directs zero-reference
quantities to level differentials.

The safe real payoff is known at t-1. Thus

    1 = beta R^d_(t-1) E_(t-1) M_t

normalizes to E_(t-1)hat M_t = -r^d_(t-1). Writing
hat M_t=-r^d_(t-1)+xi_t with E_(t-1)xi_t=0 preserves realized news.
The nominal-payoff case requires the stated inflation conversion.

### 8. Start-capital clock — PASS

The same source, approximately lines 90–111.

K_t^start=K^p_(t-1) is explicit. Inherited capital 100, investment 5 and
depreciation 0.05 imply K_(t+1)^start=0.95(100)+5=100. Current production
uses the inherited 100. The contrasting misuse is expressly defined as
feeding K_t^start+I_t=105 into current production. It does not silently
equate that quantity with the properly depreciated next stock, and it does
not claim a new source error or equilibrium calculation.

### 9. Quarterly versus annualized GDP shares — PASS

chapter_7_source_led_archive.tex, approximately lines 3535–3578.

Conditional on purchase shares divided by 4Y and cbl divided by quarterly
Y, the consistent aggregates are

    qe_annual = Btilde + Ktilde + cbl/4,
    qe_quarter = 4Btilde + 4Ktilde + cbl = 4 qe_annual.

A common factor 100 converts either share to percent. The unweighted sum
is valid only after conversion to a common denominator. The text correctly
keeps this conditional unit correction separate from a claim that observed
code already implements the conversion.

### 10. QL control normalization — PASS

bgs_mathematical_economic_teaching_reconstruction.tex, approximately
lines 7901–7920.

The control coefficient C in the independent lower rows must be nonsingular.
Premultiplying every lower-row coefficient and forcing by C^(-1) makes its
control block I. The upper zero control block follows from rank separation,
not from orthogonality alone. The passage states these distinctions and the
failure of the representation when its rank condition is unavailable.
The state/control dimensions are consistent.

### 11. One-branch affine recursion — PASS

The same source, approximately lines 7986–8045.

Substituting E_t c_(t+1)=F s_t+b rbar into the binding system gives

    (P11+P12 F)s_t = M11 s_(t-1)+(h_s-P12 b)rbar,
    c_t = (P21+P22 F)s_t-M21 s_(t-1)+(P22 b-h_c)rbar.

These are exactly the displayed intermediate equations and full recursion.
Matrix order and signs are correct. The current slack case uses hatted
blocks, no current binding forcing, and the next map (l-1,k); the binding
case uses the next map (0,k-1). The invertibility requirement, ordinary tail,
and regime-inequality checks remain explicit.

The adjoining scalar illustration is consistent: it yields
g(s)=(8/15)s-2/1125 and f(s)=s/75-4/5625. At s=-0.1, the current margin
is negative and the first exit margin is positive, as printed. The text
expressly does not infer validity of the infinite slack continuation from
these two checks.

### Small neighboring premise clarifications — PASS

The post-v3 clarification Q=1 before the bank-held capital-value differential
is consistent with A^K=QK_b. The clarification a(U)=0 makes the resource
cost's capital-movement term vanish while retaining a'(U)UKu_t/gamma.
The gross/net-output conversion phi_p=(Ybar+Phi)/Ybar, with fixed Phi,
gives y^g=y/phi_p. These checks concern the stated local calculations.

## Reconciliation of the 51-label consolidation

consolidated_label_map.json has 51 entries and 44 distinct destinations.
Its SHA256 is:

    5efd778711571b8002d96c29d091dba56e86d2ffdfeec8b4468e8c66588f8499

Across all frozen v4 source TeX files, no old mapped label definition remains,
no ref/eqref/autoref/pageref/cref/Cref reference to an old mapped name remains,
and every destination is defined exactly once. All 44 destinations also
appear in the compiled auxiliary file. FAM-R1 shows why these mechanical
checks need the compiled-number check as well.

The previous ch16_post_consolidation_review.md statement that all 41 old
equation labels remained was true of its specified repaired snapshot:
first-block SHA256
0191b52c77e2cd37da41ddcdfd11159a5dab7ffd26793d3a02a2abda61c9e931,
whole-file SHA256
3f20eab812cf1ff7ce87ca5d47d98fc1007c287adcf4adf686203bc9a008b730.
It is not a description of v4. The current Chapter 16 first conditional
retains 40 of those 41 equation labels. The removed
eq:coherence-c62-return redirects to eq:branch-c62-capital-return, the
same dated capital-return relation. The current block also adds a chapter
label, ch:equation-propagation, so its total label count is again 41.
An undifferentiated count would conceal the change. This review supersedes
the earlier label-status observation for v4, without rewriting the historical
review or withdrawing its scoped algebra findings.

The destination mathematics for the full map was inspected. In particular:

- The two old literal-positive C.75 labels map to the retained literal-positive
  display. The old product-rule label maps to the product-rule display.
  The sign and steady-M distinction has not been collapsed.
- The old fixed-coefficient capital law maps to its equivalent general form
  with chi_i=(1+b_i)gamma^2 S'' defined immediately afterward.
- The old label named “old bank” already contained entrants and denoted total
  net worth. Its target preserves that total equation and the separate
  surviving-bank relation.
- The consolidated leverage row retains LEV N_Y. The balance-sheet sum has
  the added denominator qualification checked above.
- Grouped production, price/wage and duration equations retain their
  mathematical families. The combined state/measurement display retains both
  laws; its outstanding problem is the compiled number in FAM-R1.

Content retention is therefore supported for these mappings; literal retention
of all old label names is false for v4 and must not be claimed.

## Source hashes and remaining limits

| Frozen source | SHA256 |
| --- | --- |
| concept_first_frontmatter.tex | dbe19af67078d30eb835a8ac5a80e103dd9ee9570a13786e1ac333fb7aff82e3 |
| statistical_object_handoff.tex | 4910a370d8c132ed2828b07a317b9cfc0f052ed428ed8b031f5a5b0ddb07d8d9 |
| sme_scene_computation.tex | 2f3b428659346f909701858952e5cf5d3f6331fad30c5c8a991579a8f520df19 |
| parts_v_vi_scientific_reader_route.tex | 4a0b1d618100a652c64a6f9f9d94cd065e9e5b63bf7f3e996e92d597166b4307 |
| errors_and_gaps_linear_synthesis.tex | 326c7486dc1ccb74ffd263920b49dad4cfc3f10a2d60c0f5d56a2f78908b284c |
| chapter_7_source_led_archive.tex | f54e87bc60eb89cee22c027c455f411423daccdcbacb1c59822049baf2226597 |
| bgs_mathematical_economic_teaching_reconstruction.tex | 88a4ff5549db9ea744de4bba879d91b939cde75c27c1c1b9a3e6afe500172367 |

These are frozen-v4 verdicts. FAM-R1 needs repair verification against the
next build before the consolidated-reference check passes. This review does
not certify a whole-document reading, human comprehension, the full source
corpus, model implementation, posterior convergence or a full equilibrium.
It finds no additional mathematical blocker within the assigned additions.
