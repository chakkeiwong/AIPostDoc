# Chapter 6–11 candidate repair map

Reviewer/implementer: math_plan_review. Date: 2026-10-21. Status: candidate-baseline equivalence passed; all listed manuscript repairs are applied. See `math_repair_record.md` for actual deltas and `math_repair_algebra_checks.json` for 29 exact checks. Final integration-PDF inspection and independent review remain pending. No acceptance claim.

Protected PDF SHA-256: 51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11.
Line numbers refer to the unchanged August source; labels and section markers control after edits.

## Active ownership boundaries

Baseline directory B = docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/.
Candidate uses the same filenames directly under docs/AIpostdoc/finalBGS/release_2026_10_21/source/.

| File | Owned active baseline range | Exclusions |
|---|---|---|
| bgs_mathematical_economic_teaching_reconstruction.tex | Chapter6 lines2005–4322; Chapter7 4323–6339; compact Chapter10 6392–6662; Chapter11 6989–7730 except skipped7359–7431 | Other chapters, sourcecompact-skipped scalar/NK block6663–6987 and marker/import structure |
| parts_ii_iii_causal_reader_route.tex | Chapter8 marker1354 through closing lower-bound branch2054 | Earlier Chapters4–5 belong to root; preserve closing conditional |
| sme_scene_obc.tex | All224 baseline lines | Active Chapter8 input |
| sme_scene_efficient_obc.tex | All212 baseline lines | Active Chapter9 input |

Root owns visual_master_catalog.tex. The forensic-main file contains inactive duplicates plus the active dispatcher; neither is edited here. The detailed-derivation layer imports marker ranges and needs no planned change. Root's Chapter4 repair must share Chapter6 homogeneity, interiority, discounting and bond-price conventions.

## Chapter6: GK reconstruction

Root findings: ../root_diagnosis.md PDF79–115 and root_resolution_review.md. Root's exact-source inspection confirms internal habit and the printed budget/fiscal/reset-FOC/price-index discrepancies.

| IDs | Baseline anchor in mathematical teaching source | Required manuscript delta |
|---|---|---|
| ROOT-C6-01 | notation table~2080;3433–3623 | kappa is quadratic transaction-cost curvature;1/kappa is holdings slope against discounted excess return, not an elasticity. Repair repeats. |
| ROOT-C6-02,03 |2274–2460; eq:s08-gk-eq01-household-objective, eq:s08-gk-eq02-household-budget, eq:s08-gk-eq03-eq04-household-focs | Derive internal-habit total marginal utility from current and next utility; distinguish SW external aggregate habit. A claim priced p sacrifices p goods. Retain X. |
| ROOT-C6-04; shared ROOT-C4-01–03 |2512–2824; eq:s08-gk-eq09-banker-value, eq:s08-gk-eq10-incentive, eq:s08-gk-eq11-bank-sdf | Define SDF product, independent geometric survival,0<=sigma<1, integrability and vanishing continuation term. Remove invalid direct sigma=1 substitution. Optimized V(n) is degree-one homogeneous in sole bank-specific state n at fixed aggregate conditions, hence V=n V_n. Interior holdings; weakly binding constraint may have lambda0. |
| ROOT-C6-05–08 |2650–3020; eq:s08-gk-eq12-eq13-spreads | Separate fixed-portfolio eta from optimized nu*phi+eta. Date tomorrow Omega_t+1. Net constraint tightening theta−nu. Table must show E_t[Lambda Omega(Rasset−R)], not realized spread. Strictly positive spread needs positive multiplier. |
| ROOT-C6-09; shared domains |3021–3383; eq:s08-gk-eq14-eq15-adjusted-leverage, eq:s08-gk-eq16-omega, aggregate/relative-spread rows | Show value substitution before derivative. Require theta−nu>0,eta>0; common leverage and independent survival in aggregation. Equal weighted relief does not order yields of different cash-flow streams. Preserve fixed-price arithmetic. |
| ROOT-C6-10,11 |~3384–3432; eq:gk-qe-potency-condition | Replace false biconditional by conditional weighted-capacity channel, positive shadow value and effective purchase. Define total-stock-scaled CB quantity separately from logs and positive individual steady holdings. |
| ROOT-C6-12 |3433–3528; eq:s08-gk-direct-holdings-budget, eq:s08-gk-eq23-household-demands | Receipts Rk_t Q_t-1 Sh_t-1 and Rb_t q_t-1 Bh_t-1; retain−X; disclose printed source omissions. Differentiate price-scaled quadratic costs, divide by current price, subtract deposit Euler. State source cost region and bounded-holdings kappa0 limit. |
| ROOT-C6-13,14; ROOT-C4-05 |3624–3809; eq:s08-gk-eq26-consol-price, eq:s08-gk-eq27-consol-price-frictions, eq:s08-gk-eq28-yield-to-maturity | Finite pathwise return recursion first, then terminal condition and conditional expectations. E[1/productR] differs from source1/E[productR]; certainty/first-order deterministic equivalence only. Define realized-return wedge; finite perpetual constant-return price needs R>1.1.887→1.886. Hold frictionless distribution/path fixed for monotonic comparison. |
| ROOT-C6-15,16 |3964–4090; eq:s08-gk-eq35-eq37-retail-calvo | Nonresetters retain own prices; random selection preserves old price-power integral. Show CES real-profit derivative and E_t in stochastic FOC. Keep plus price-index sign and name printed minus-sign discrepancy. |
| ROOT-C6-17–19 |4091–4169; eq:s08-gk-eq38-eq40-policy, eq:s08-gk-eq41-lsap-shares | Explicit common tax convention and unit-coupon accounting; literal source row and local correction distinguished. Nominally known payoff remains risky in real units. Report actual printed repeated phi_s; intended bond share phi_b; tau_g/tau_b crosswalk. |
| ROOT-C6-20,21 |4170–4322; eq:s08-gk-eq42-eq45-equilibrium and closing | State first-order symmetric-price scope and treatment of omitted dispersion/portfolio resource costs. GK has macro predictions; the absent derived response is BGS's richer one. |

## Chapter7: SW chains and BGS crosswalk

Replacement mathematics and source support: chapter_7_algebra_supplement.md. Six formal identities: chapter_7_algebra_checks.json. Those checks do not accept an unedited manuscript.

| IDs | Baseline anchor | Required manuscript delta |
|---|---|---|
| CH7-01 |4480–4515 eq:sw-kimball-demand;5941–5965 wage packer | Derive aggregate FOC/inverse-demand normalization and state symmetric/first-order scope of reduced demand. |
| CH7-02,09,12,18 |4516–4555;4645–4673;4898;5419;5599;5616;5800–5883 | Positive exp(epsilon_a) productivity before MPL logs. Services distinct from installed stock; rental ratio uses k_s. Define real rental=nominal/P, distinct from BGS gross realized return. Utilization z distinct from BGS technology. |
| CH7-03–05,19,30 |4556–4644 household utility,budget,FOCs,capital law | Own consumption versus aggregate lagged habit fixed during choice. Household wage W_h versus firm union wage W. Positive shock levels and primitive logs. H=h/gamma<1, positive consumption surplus,sigma_c>0 and log-utility limit. |
| CH7-28 |4674–5049 receiver map | Define needed coefficients before first use or clearly identify preview and point to immediate derivation. Do not claim still-unwritten reset problems established those rows. |
| CH7-10,30 |5050–5090 eq:sw-resource and hats display | Define levels,detrending,bars,hats before expansion. Differentiate level resources and divide by Ybar. Government shock output-scaled. a(1)=0 makes utilization coefficient marginal cost, not steady expenditure share; define dated k_y. |
| CH7-11 |5091–5192 eq:sw-marginal-utility-linear | Derive log marginal utility from nonseparable utility and household MRS; show consumption/labor coefficients before Euler collection. |
| CH7-25,29 |4979;5193–5298;6216–6298 | Raw gross-rate log deviation floor log(Rmin/Rss); zero-relative teaching coordinate requires intercept conversion. Define bank hats,positive steady normalizers and dated funding term; distinguish selected term from full net-worth law. |
| CH7-06–08,13–15,26 |5299–5571;5642–5699 | Raw ratio x=I/Iprev: S(gamma)=S'(gamma)=0,varphi=S''(gamma). Exact FOC1=Q exp(v)[1−S−xS']+E[M Qnext exp(vnext)S'(xnext)xnext²]. Derive q+v=gamma²varphi(i−iprev)−b gamma²varphi E(inext−i); epsilon_i=v/D_i,D_i=(1+b)gamma²varphi. Detrend K/I by gamma^t; shares(1−delta)/gamma and1−(1−delta)/gamma. Show utilization cancellation in rental payoff. Disclose BGS missing investment shock/beta-bar conversion. |
| CH7-27 |5541 and return explanation | Gross-output deviation y_gross=y/phi_p with fixed costs. Derive installed-unit payoff with utilization cost, cancellation and coefficient mc+y/phi_p−k_s. Disclose printed C.62 y−k_s. Root propagates primitive-consistent branch downstream. |
| CH7-16,17,26 |5700–5872 reset price through BGS C.67 | A_p=1/[1+(phi_p−1)epsilon_p] attenuates reset marginal-cost response, not aggregation. dpi=pi−iota*pi_prev; x=(1−b xi)A_p(mc+u_p)+b xi E(xnext+dpi_next); dpi=(1−xi)x/xi. Derive dpi=b E dpi_next+kappa_p(mc+u_p), final epsilon_p=kappa_p u_p/(1+b iota_p). Name literal source shock omission. |
| CH7-04,17,19–23,26 |5884–6215 wage chain | Union buys homogeneous labor at household wage. Define real/detrended units and gamma indexation. Derive Kimball elasticity level versus curvature; zero steady markup error removes weight perturbations, never divide random demand out of E. Include future real-wage drift. dw=w−wprev+pi−iota_w*pi_prev; xw=(1−b xi)A_w(mrs−w+u_w)+b xi E(xw_next+dw_next); dw=(1−xi)xw/xi. Final shock kappa_w*u_w/(1+b). Disclose C.57 h*gamma,C.68 extra gamma and missing markup shocks. |
| CH7-24,25,30 |6216–6339 eq:sw-measurement and closing | Percent/quarterly units and gross/net conversion. Positivity/division conditions; conditional partial derivatives. Source b=beta gamma^(1−sigma_c) versus YAML betabar=beta gamma^(−sigma_c), whose equations use betabar*gamma. |

Local prose: PDF125 actual rather than desired markup; PDF128 utilization cost without double-counted adjustment loss alongside investment. Root visual sweep: correct tangent PDF118, conditional signs PDF117, comparison overlap, dependency-map versus literal-clock captions.

## Chapters8–11: path and solver scope

| IDs | Active baseline anchors | Required manuscript delta |
|---|---|---|
| OB-01 |sme_scene_obc9–76;causal1365–1395,1638;SW anchors | Common rate coordinate. If NK scene uses levels, give intercepts; if deviations, negative steady-rate floor. Explicit change to zero-relative scalar coordinate. |
| OB-02 |scene83–174;causal1396–1600 | s1=.4,s0=.2 does not solve stated no-forcing slack law. Preserve only as explicitly imposed boundary data with supporting future forcing/limited claim, or derive coherent ordinary law and update all numbers. Root coordinates late scalar repeats. |
| OB-03,08 |scene start/exit;causal1549–1600,1978–1999;source6392–6662 and6999–7136 | Anticipated deterministic paths/zero future innovations; finite return to stable slack tail. E[max] generally differs from max(E). First exit does not prove all later signs. Four margins verify dates0–3 unless invariance proves tail. |
| OB-04 |causal1630–1658 eq:reader-p23-nk-rows-before-stack | Carry natural-rate/policy forcing into regime matrices or explicitly set them zero. Reconstruct notional rule after actual policy-row replacement. |
| OB-05 |causal1690–1749,1993–1999;efficient scene172–198;source7433–7670 | Distinguish unique full rank,inconsistent augmented rank,indeterminacy. For(1−a*s1)q=b at zero coefficient,b!=0 none,b0 many. Partition change not universal repair. Preserve valid redundant-row example. |
| OB-06 |causal1776–1842;efficient scene opening;source7082–7136,7314–7358 | One(l,k) covers one contiguous spell, not arbitrary multi-spell OccBin path. State stable ordinary solution/single-spell scope; earliest-start is selection convention. |
| OB-07 |efficient scene151–160 | Forward1,1.8,2.44 differ from terminal-conditioned controls. xnext=.8x+1,x_t+k=0 implies x_t=−1.25,−2.8125,−4.765625 for k1,2,3. |
| OB-09 |source7048–7081,7137–7197;eq:boehl-augmented,eq:boehl-state-control | Explicit augmented blocks/dimensions y=(z,epsilon_next),zero-mean innovation assumption,current shock in yprev. Define N=P^-1M. Derive Phat=P−sum(hp),Mhat=M+sum(hm). |
| OB-10 |efficient scene terminal solve;causal1910–1959;source7198–7313,7580–7669 | Stable ordinary map,dimensions,full control rank. Known RHS is not uniqueness. Base f(0,0,s)=Omega*s,g(0,0,s)=G*s,zero intercept;k0 makes l redundant. Ordinary map requires all-slack continuation. Standardize/announce argument order. |
| OB-11 |scene eq:sme-efficient-spell-test;causal eq:reader-p23-efficient-spell-test;source eq:boehl-notransitory and after f recursion | Outside spell j<l OR j>=l+k, not AND. Check both outside and inside conditions after recursion; equality slack. |

Sourcecompact skips the source Chapter10 scalar/NK block. Coverage reviewer owns late NK concordance and its GI price-index typo, discount-product and auxiliary-scaling corrections; inactive edits cannot count as reader-facing progress here.

## Named source questions and integration choices

1. GK fiscal/coupon discrepancy is confirmed. Use explicit positive-tax convention, distinguish literal source row from unit-coupon local reconstruction. No historical code/model changes.
2. BGS fixed-cost return: literal y−k differs from primitive-consistent y/phi_p−k. Show local correction and root propagates it; no re-estimation or full-model certification.
3. Scalar continuation: minimal faithful repair is imposed terminal boundary plus explicit supporting forcing and limited conditional claim; alternatively root can select a coherent replacement across repeats.
4. Boehl expectation relocation is not a stochastic identity. Explicit anticipated-path scope is necessary despite the source wording.
5. Root owns BGS observations. Chapter7 uses r=log(R/Rbar),floor log(Rmin/Rbar). Quarterly net-rate percent=100*(Rbar*exp(r)−1),first order100*(Rbar−1)+100*Rbar*r. Any source proxy needs its own name.

## Verification

Record issue-specific revised labels/paragraphs and source hashes. Reconstruct investment,price,wage,capital-return,consol and terminal-solve chains from edited equations; reconcile downstream repeats with root/coverage. Rebuild and inspect changed pages and boundaries at normal resolution. A different reviewer must verify the repaired chains. Investigate removed mathematics/assumptions/citations; replace false formulas transparently, never silently erase substance. No further diagnostic is needed to establish the confirmed defects.
