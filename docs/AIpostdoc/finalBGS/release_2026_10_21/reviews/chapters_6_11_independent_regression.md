# Independent regression review: Chapters 6–11

Reviewer: coverage_plan_review. Date: 2026-10-21 (verification continued
2026-10-22). Status: continuous v4 rendered review complete; source checks
complete for the listed anchors; focused repair regression completed against
the frozen reviewer_validation_v5 PDF. The common sign visual and narrow
Eq7.39 layout change await the root's integrated build.
This reviewer did not implement Chapters6–11. Candidate source review is
read-only; findings go to the implementer/root. Frozen target: integrated_v4,
547 PDF pages, SHA256
`65a1031d77fe8a1ad49c40e62cd78559c73166e67ea102ff28ec1597870f0078`.
The PDF and exact source snapshot are in `build_evidence/integrated_v4/`.

## Preflight and review contract

Question: can a reader reconstruct the repaired Chapters6–11 derivations, and
do the equations follow from their local primitives under their stated source,
timing, units and approximation conventions? Comparator: the protected August
PDF and exact captured GK2013, SW2007, BGS, OccBin and Boehl sources. The pass
condition is no unresolved substantive defect in the reviewed chains and
continuous rendered regression through the assigned chapters. Missing or
incorrect terms, invalid algebra, unsupported source attribution, a broken
dependency or an unreadable display veto the affected passage. Compilation and
implementer symbolic checks are explanatory evidence, not acceptance.

Skeptical audit: reviewing only added paragraphs would miss stale repeated
equations; source equations themselves contain known errors; the implemented
symbolic script could mirror a transcription mistake; correct conditional OBC
algebra could be overclaimed as an exact stochastic solution. Therefore read
all assigned rendered pages in order, independently differentiate primitives,
check source passages, verify downstream repeats, and identify literal-source
formulas separately from corrected local formulas. No models, samplers,
calibrations or source files will be changed or run. The audit passes for this
read-only manuscript review. A clean result does not establish human acceptance
or universal absence of errors.

## Source/algebra review notes

Initial source inspection (prior to integrated rendered pass):

- GK internal habit: differentiating current and next utility gives
  `u_C,t=1/(C_t-h C_t-1)-beta*h*E_t[1/(C_t+1-h C_t)]`. The common positive-tax
  budget, entrant transfer and dated prices now give the displayed labor and
  deposit conditions without a missing price factor.
- Bank homogeneity: with aggregate conditions fixed, net worth is the sole
  individual state. Scaling every feasible position gives `V(an)=a V(n)`;
  differentiability yields `V=n V_n`. Substitution into the recursive exit/
  continuation problem gives `Omega=1-sigma+sigma V_n` and the given-portfolio
  affine value after eliminating deposits. Interior portfolio FOCs are
  `(1+lambda)nu_k=lambda*theta` and
  `(1+lambda)nu_b=lambda*Delta*theta`; weak binding allows lambda0. Finite
  positive leverage requires `theta-nu_k>0` and eta>0. These dependencies are
  now stated rather than inferred from multivariate homogeneity alone.
- Consol pricing: repeated use of `Rnom=(1+p_next)/p` gives the finite pathwise
  identity with its terminal resale term. Conditional expectation and a
  vanishing terminal term produce the expectation of reciprocal return
  products. The source reciprocal of an expectation is separately displayed
  and correctly identified as different under risk. Yield is `1/p` for
  positive finite unit-coupon consol price.
- Indexed Kimball reset derivative: from `F=1-eta+eta*MC/r`, steady
  `eta/(eta-1)=phi`, and `dlog eta=epsilon*dlog r+e_eta`, independent
  differentiation gives `dF=-(eta-1){[1+(phi-1)epsilon]dr-mc-u}` with
  `u=-(phi-1)e_eta`. Zero steady F removes perturbations of the random weights
  at first order; it does not permit cancellation of demand from an expectation.
  The displayed reset recursion and unattenuated aggregation then imply
  `d_p=b E d_p,next+kappa_p(mc+u)`. The final price disturbance is divided by
  `1+b*iota_p`.
- Wage clock: the contract's relative real wage is the reset gap less the
  accumulated `dw=w-wlag+pi-iota_w*pi_lag`. Applying the same derivative
  with homogeneous purchased labor gives
  `dw=b E dw_next+kappa_w(mrs-w+u_w)`, hence the displayed coefficients after
  division by `1+b`. Future aggregate real-wage drift and the final shock
  normalization are present. Curvature `epsilon=1+eta(1+G'''/G'')` follows
  directly from `eta=-G'/(xG'')` at x1; it is distinct from elasticity level.

## Continuous rendered segments

Individual pages were actually opened at 1.7 scale, in ordered groups of at
most six. Text extraction supported, but did not replace, rendered reading.
Page numbers below are PDF indices (printed body page = PDF index minus15).

| Segment | Carried understanding and checked argument | Exit and residual |
| --- | --- | --- |
| 84–89 | Entry: Ch5 QE holder-composition mechanism. Source map, notation, household/bank timing, tables and figures are legible; the chapter identifies nominal consol coupon versus real bank balance sheet. | Household objective is ready for differentiation. Terminology calling deposit payoff a safe real return is misleading under uncertain inflation; finding sent to root/math author. |
| 90–95 | Entry: household objective and dated asset units. Checked internal-habit derivative, positive-tax convention, price-weighted asset FOCs, real consol coupon `1/P_next`, bank survival and terminal conditions. | Next-date payoff and diversion constraint defined; optimized bank-value homogeneity must follow. No display obstruction. |
| 96–101 | Entry: recursive bank problem. Independently reconstructed one-state degree-one homogeneity, affine given-portfolio value, interior portfolio FOCs, weak binding with lambda0, finite-leverage condition and optimized envelope. | Individual capacity and relative discounted excess returns follow; aggregate net worth is next. No additional confirmed mathematical defect. |
| 102–107 | Entry: individual bank capacity. Checked aggregation with independent survival and separate entrant transfer, clearing substitution, Delta0/1 limits and fixed-price QE arithmetic. BGS central-bank changes are explicitly scaled absolute changes. Household budget restores dated prices and entrant transfers; FOC subtraction gives holdings slope1/kappa. | Direct household demand is derived; production closure follows. PDF106 says households buy more when QE lowers spreads, contradicting Eq6.25 and PDF104; reported for repair. |

| 108–113 | Entry: direct-household demand. Reconstructed netting three holder classes from bank capacity; bounded-holdings kappa0 limit implies vanishing discounted excess returns. Independently iterated consol holding-return identity with terminal resale term; positive integrable terms justify expected reciprocal products, not reciprocal expected products. Two-coupon arithmetic and yield direction agree. | Financial mechanism now needs productive/fiscal closure. PDF112 is a four-line orphan page before6.7; reported for layout repair. |
| 114–119 | Entry: productive payoff closes asset returns. Checked Cobb–Douglas labor/capital derivatives and dated quality-shock payoff; investment's future denominator derivative gives negative RHS cost term. CES demand and price-power integral give plus nonsetter term; price-profit derivative gives stated expectation FOC. Fiscal coupon flow is distinguished from net holding return, and Fisher conversion is a realized payoff. | Resource closure explicitly restricted to first order/symmetry; missing dispersion/resource portfolio terms are disclosed, not claimed exact. All equations legible. Safe-real terminology repeats on118 despite correct adjacent inflation-risk explanation. |
| 120–125 | Entry: GK closure complete at stated approximation. Closure table and BGS transition preserve limits to arbitrage. SW entry explicitly defines detrending, raw logs, effective habit and growth-adjusted discounting. Kimball aggregator's two FOCs retain the normalization Jp and derive relative demand. | SW primitives ready to differentiate. PDF123 visual overstates the BGS sign pattern as a generic QE/SW implication; root informed. PDF120 calls the stochastic discount factor safe; covered by terminology finding. |
| 126–131 | Entry: Kimball demand established. Checked exp productivity in7.5, nominal input-cost FOCs and real/detrended rental-wage conversion, MPL7.10. External habit is distinct from GK internal habit. Household real budget, stock dates and two-date installation derivatives yield7.15–22. Defined primitive versus scaled investment shock, b, Di and k2; Euler/Q map and fixed-expectations sign derivative follow. Production fixed cost factor, utilization elasticity and capital-service timing are explicit. | Next: resource/price/wage map and full derivations.7.39 is visually crowded against right margin but readable; suggest split if build still flags overflow.7.22 prose calls payoff safe real again. |

| 132–137 | Entry: production/services bridge. Verified mc=-markup and price coefficient sign, correct nonzero log-deviation policy floor, government disturbance's output-scaled units and hat definitions. Reconstructed marginal-utility derivative and c1,c2,c3 from7.60–62 including household/firm wage-markup distinction. | Habit Euler is now derived without missing coefficient step. An initial IR7-01 allegation about the BGS MRS was withdrawn after direct source inspection: BGS C.1 has the same nonseparable kernel, and coefficient1 is correct. |
| 138–143 | Entry: Euler derivation. Checked prescaled risk-premium conversion and expected-versus-realized funding timing in the stated bank preview. Independently expanded raw-ratio investment FOC at gamma and primitive shock rescaling; derived capital price resale/rental weights and utilization cancellation. BGS realized-return bridge correctly retains gross/net output factor. | Need finish capital law then price reset. **IR7-02:** extra-gamma explanatory sentence incorrectly attributes contribution to differentiating x squared; **IR7-03:** lambda^k silently replaces previously defined mu before7.83. Both reported. |
| 144–149 | Entry: investment/capital dates. Checked utilization curvature and detrended capital law, primitive↔divided shock mapping, price-demand derivative with zero steady bracket, survival/demand/SDF weight, recursive reset and unattenuated aggregation. Price shock normalization and flexible-price singular limit explicit. Wage primitive buys homogeneous hours, so it does not silently substitute household-specific labor. | Wage curvature formula, indexed nominal wage factor and reset FOC are ready to collect. End144 needs explicit reassurance that consistent shock rescaling leaves the economy unchanged; author informed. |
| 150–155 | Entry: wage reset FOC. Independently checked relative wage clock, retained future real-wage drift, recursion and aggregation giving7.137 and final shock scale. Policy gap/measurement table distinguishes actual net-rate and log-gross proxies; factor100 Rbar retained. Chapter/Part transition legible. | BGS C.1/C.4 directly support coefficient1 in7.138–139; only the source's h*gamma to h/gamma correction is needed.7.140–141 markup sign conversion is correct. Ch7→III carries anticipated regime duration into expectations. |
| 156–161 | Entry: complete financial/macroeconomic propagation. Read PartIII introduction and Ch8 scalar example. Rate levels are explicitly distinguished from prior steady log deviations; deterministic anticipated-path scope prevents Emax=maxE inference. Independently substituted stable tail into scalar slack equation and verified one-spell and two-spell denominators and fractions; one-date guess fails next sign, two-date guess passes and positive-tail map proves later slackness. |8.1 explicitly converts floor-relative rate coordinates and shifts policy/Euler intercepts. Next: arbitrary-bound matrix form. No new defect. |

| 162–167 | Entry: scalar anticipated-path example with verified ordinary tail. Checked arbitrary-floor conversion, current/future row stacking, regime-specific constants and backward transition recursion under nonsingularity. The scalar representation becomes a vector system without moving expectations through a nonlinear max. | Ch8 closes with an explicit sign test; Ch9 opens the reusable spell representation. All displayed variables have their timing carried forward. |
| 168–173 | Entry: time-varying conditional path maps. Checked matrix-power and geometric-sum construction, distinction between transition time and binding duration, terminal state/control partition, and full-control-rank requirement. The finite sum remains available when I−N is singular. | Algebra supplies conditional controls, not an equilibrium without inequalities. Equality convention and outside-spell OR condition retained. |
| 174–179 | Entry: conditional maps require sign verification and a complete ordinary tail. Checked rank versus augmented-rank failure cases and retained-row explanation. Ch10 source regime systems, ordinary terminal rule, and backward recursion have correct signs; future unknown shocks are set to zero explicitly. | No new mathematical defect. PDF175 closing transition misleadingly says GK/SW source chapters still come next, although they precede Ch9; minor narrative repair requested. |
| 180–185 | Entry: Ch10 backward rules. Verified the generic recursion and all-tail sign test, then followed shock augmentation and state/control timing into Ch11. Slack collection correctly gives Phat=P−sum hp and Mhat=M+sum hm. The anticipated-path restriction is stated before the max is evaluated. | Terminal control map and reuse of Omega/Psi are explicitly defined. A visual misread of Mhat's plus sign was withdrawn after direct PDF extraction and rereading; no formula repair. |
| 186–191 | Entry: terminal manifold Psi x=0. Independently reconstructed N^k and the affine forcing sum, then delayed-entry ordering Psi N^k Nhat^l. Checked full-control rank, all-tail inequalities, correct slack/binding QL branches, and the two-control rank example. Toy g=.533333s−.00177778 and f=.0133333s−.000711111 give chi≈−.01020444 today and chi_next≈.000711111 at first exit because the declared margin uses +.10c. | Correctly limits toy acceptance to current/first-exit checks; full-tail continuation is not supplied. Source reversal of branches/proposition signs is explained. A visual misread of the toy's +.10c was withdrawn, with arithmetic independently recomputed. |
| 192 | Entry: both OBC implementations solve the same conditional piecewise-linear path problem. Final transition assigns the notional rate, actual rate and measured rate to the upcoming BGS rows. | Chapters6–11 rendered coverage complete, PDF84–192 inclusive. No omitted page; the remaining work is repair verification against the next frozen build. |

## Findings and final disposition

Continuous v4 review is complete. Confirmed findings requiring verification in
the next build are listed below. This is not a whole-document or human
acceptance verdict.

- **IR6-01**: nominally safe deposit is described as a safe real return
  (PDF86,88,90–92 and later FOC prose). The real payoff remains random when
  inflation is random. Retaining it inside the Euler expectation is correct;
  the terminology and risk explanation need repair. Direct source inspection
  adds a necessary qualification: GK §2.1 itself calls these real riskless
  bonds, whereas Eq40 later converts a nominal payoff using realized inflation.
  The manuscript must name this source tension and identify its adopted
  convention, not silently attribute nominal-only safety to the whole source.
- **IR6-02**: PDF106 household-arbitrage opening reverses the holdings
  response. From Eq6.25, lower discounted excess returns reduce direct
  household holdings. That offsets the central-bank purchase, so constrained
  banks sell fewer assets. Replace the opposite 'households buy more' story.
- **IR6-03**: PDF112 contains only the final four lines before a forced
  production-section break; remove the unnecessary page break.
- **IR7-01 — withdrawn**: the reviewer initially assumed separable BGS
  utility. This premise is false for the inspected primary source. BGS C.1
  has SW's nonseparable exponential kernel; C.4 gives
  `W_h=(C−h C_lag)L^sigma_l`. Therefore coefficient1 is correct. Adding
  sigma_c would introduce an error. Root and the Ch6–11 author were alerted;
  the author confirmed no sigma_c edit was propagated in those chapters.
  A matching mistaken RL09 allegation had caused one late synthesis edit
  in `errors_and_gaps_linear_synthesis.tex`; its owner restored coefficient1
  and added the source C.1/C.4 derivation before the next integration.
- **IR7-02**: PDF140 extra-gamma explanation is wrong despite correct
  equations. Since S'(gamma)=0, derivative of x squared contributes zero;
  gamma squared multiplies the linear S' term gamma*S''*log-change.
- **IR7-03**: PDF140 silently introduces lambda^k as a replacement for the
  capital-law multiplier mu. Retain mu or define the alias before use.
- **IR7-04**: PDF123 visual implies universal inflation/investment signs;
  label the reported BGS pattern or make the arrows conditional.
- **IR7-05**: PDF144 primitive/divided shock prose should state that
  consistent conversion everywhere is the same economy; retaining a fixed
  shock while dropping its coefficient changes the model.
- **IR9-01**: PDF175 final transition still describes the GK/SW chapters as
  upcoming; the chapter sequence has already covered them. Replace that stale
  transition with the remaining OccBin/Boehl-to-BGS dependency.
- **IR11-01/02 — withdrawn**: alleged Mhat sign and toy-margin errors were
  reviewer misreads of plus signs. Direct text extraction bound to the v4
  SHA above, a higher-resolution reread, and independent substitution confirmed
  the manuscript is correct on both. No source change is warranted.

## Exact source witnesses inspected independently

The following is bounded source checking for this chapter review, not a claim
that every page of every paper was reread in this regression.

| Source and SHA256 | Inspected technical locations | Result for this manuscript |
| --- | --- | --- |
| Current official GK2013, `source_evidence/gk2013_current_official.pdf`; `335f36ca102fa7d51fd9ed24557d6be3bd48888ef8bbab604363a07cd9a39b12` | §2.1, PDF9/printed13, utility/budget/Euler and real-riskless wording; §§2.2–2.5, Eqs7–28; §3.2, PDF27/printed31, Eqs38–40. Corpus text was read alongside the current official PDF for the ambiguity. | Bank value, FOCs, capacity and holder substitution reconstructed above. Nominal/real safety needs the explicit source-convention note. Source consol Eq26 is reciprocal expected products, which is different from the independently iterated expectation of reciprocal products. Source fiscal row is distinguished from the corrected unit-coupon cash accounting. |
| SW2007 ECB722, corpus `01_primary_foundation_candidates/smets_wouters_2007_ecbwp722.pdf`; `0ab0751431577f07c966a3a6ee54e3911adc7aa1d717dbdb8b07718715465e52` | Model appendix §§1.1–1.4; rendered PDF49,51–53 (printed48,50–52), Eqs1,9–22; text of intermediate-producer/pricing section including Eqs3–8. | Level productivity is epsilon_a>0; writing the manuscript's zero-steady log state inside exp is correct. Raw investment ratio is expanded at gamma, and the FOC uses a positive future marginal-installation term before rearrangement. SW utility and homogeneous-labor unions support the MRS and wage recursion used here. |
| Primary BGS, corpus `00_seed_papers/bgs_qe_primary.pdf`; `5fbe787478c29b88d816b35143cefa1f0b8b9127a887188ff5ca817cdd7689e5` | Rendered PDF43–44, C.1–C.7; PDF55, C.57–C.67. | With X=C−h C_lag, U_C=X^(−sigma_c)exp(A), U_L=−X^(1−sigma_c)exp(A)L^sigma_l, so −U_L/U_C=XL^sigma_l. Detrending gives h/gamma and coefficient1. This directly rejects the reviewer's initial IR7-01. C.58 omits an investment shock that appears in C.59, and C.62 needs the manuscript's explicit gross/net-output treatment under its fixed-cost convention. |
| Boehl2021, corpus `01_primary_foundation_candidates/boehl_2021_efficient_solution_obc.pdf`; `12f493ade6b93ccb9cd198a9aa91a222e6687a364bd4967b61918af687976fd6` | §2 Eqs1–11 and assumptions; rendered PDF7–9 and11–12 (printed4–6,8–9), Eqs8–29. | Source Eq10's Phat plus conflicts with Eq8; local minus is correct. Source N=P^(-1)N is a typo for P^(-1)M. Terminal-date offset, Proposition1 sign reversal, Eq20 conjunction, and QL branch reversal were checked directly. The corrected manuscript gives the correct local algebra, rank conditions and all-tail interpretation. A brief source note for the first two minor printed inconsistencies was suggested. |
| OccBin2015, corpus `01_primary_foundation_candidates/guerrieri_iacoviello_2015_occbin.pdf`; `5622966f01985e0f330a189d0ba9d1b6f2b04959a3fb342fc3041c76af095592` | §§2.1–2.2, journal pp23–25: M1/M2, M1DR, Eqs1–4 and algorithm steps1–6. | The manuscript's backward recursion matches source substitution and retains nonsingularity; fixed future unknown shocks and ordinary terminal return are explicit. The all-tail sign obligation is mathematically stronger than checking just the first exit. |

The captured official `source_evidence/pydsge_engine/engine.py` was also read
at `preprocess_jittable` and `bruite_wrapper`/`find_lk`: five stored boundary
conditions use nonnegative outside margins and nonpositive inside margins;
fallback flags are distinct from a successful sign search. This is supporting
implementation evidence for signs and scope, not proof of all-tail validity.
No solver, simulation, likelihood, calibration or stochastic experiment was run.

## Frozen repair verification: reviewer_validation_v5

This isolated build finished with exit0, 549 PDF pages, SHA256
`74fc87f2850e86d54246df4cd93f37f1f17a4c1f860bf89bbd1d52104ca2aa14`.
Its sources remained unchanged throughout the build; the PDF, exact source
copies, log, auxiliaries and hash manifest are in
`build_evidence/reviewer_validation_v5/`. No overfull box, undefined reference,
multiply-defined label, duplicate destination or LaTeX warning was found in
the final log. This is a repair-specific regression, not a claim of another
continuous whole-volume reading.

Actual opened renders (1.7 scale, individual pages in groups at most six):
86,88,90–92,106,111–113,117–118,120,122–123,129–130,139–141,144,
153–154,170,175,183–186,401,448–449. They are preserved under
`/tmp/bgs_release_2026_10_21/reviewer_validation_v5_renders/`.

| Finding | Rendered check | Disposition for this frozen target |
| --- | --- | --- |
| IR6-01 | PDF86/88 defines the nominally safe contract, quotes GK §2.1's real-riskless wording and §3.2 Eq40, and states the known-inflation condition;91 keeps the real payoff inside expectation;117 distinguishes nominal safety from real inflation risk. No change to the Euler equation was needed. | Closed mathematically and explanatorily. The remaining short label "safe Euler" is governed by the explicit chapter convention. |
| IR6-02 | PDF106 says lower discounted excess returns reduce household direct holdings and households supply part of the central-bank purchase; banks therefore sell less than the central bank buys. | Closed. |
| IR6-03 | PDF112 now continues directly into production, its diagram and first equation, rather than retaining a four-line orphan page. PDF111–113 have continuous argument and legible displays. | Closed. |
| IR7-02 | PDF139 explicitly expands x²S′ to gamma³ times curvature times log investment growth; it states derivative of x² contributes zero because S′(gamma)=0. | Closed; independently checked against the raw-ratio FOC. |
| IR7-03 | PDF139 uses Q=mu/lambda and points to the household definition. | Closed. |
| IR7-04 | PDF122 common visual still draws unconditional investment-up/inflation-down arrows. This snapshot deliberately preceded root's common visual correction. | Open on this snapshot; root owns correction and final rendered verification. |
| IR7-05 | PDF144 says consistent shock and innovation conversion across every equation is the same economy; keeping the process fixed while dropping its coefficient changes the economy. | Closed. |
| IR9-01 | PDF170 now says next are OccBin and Boehl, then BGS using GK/SW already established. PDF175's remaining transition agrees. | Closed. |
| Minor Boehl source notes | PDF184 names the Eq10 Phat sign correction and the circular N=P⁻¹N typo after Eq11; adjacent algebra and outer-product signs remain correct. | Closed. |
| Eq7.39 layout | PDF130 places two prose-labelled definitions on one line, crowding its final expression against the number. The expression remains readable and no log overflow occurs. | Reported to root; root confirmed a two-line replacement saved after this snapshot. Rendered verification remains pending. |

The withdrawn IR7-01, IR11-01 and IR11-02 remain withdrawn. In particular,
the coefficient1 MRS in BGS follows directly from C.1/C.4. PDF401 now also
states that level relation before its detrended log formula. This is author
verification of a late owned repair, not an independent acceptance of that
late chapter. PDF448–449 was inspected to verify the repeat identified by the
late reviewer: D140 baseline/final zero flags and two intermediate 8/2000
counts are separated from B16 failures and the active-liquidity/D286
period101/185 comparison.

After this frozen check, the independent late reviewer identified RL13 PartV
navigation errors and another broad RL02 paragraph in the active technical
archive. Root applied the three PartVI navigation corrections. Under root's
narrow source ownership authorization, this reviewer repaired only the active
archive's two affected paragraphs: one now separates B16/D286 failures from
D140 author-output flags, and the other limits D294's rejection to its
reviewed finite timing/extraction/search/approximation routes. The continuous
wrapper, active archive input and inactive companion duplicate were inspected
before editing. These source changes are frozen and await root's integrated
build and independent late regression.

Chapters6–11 have no unresolved substantive derivation finding from this
review. Completion of the named pending visual/layout regressions is still
required; this record does not certify human acceptance or an error-free
whole volume.
