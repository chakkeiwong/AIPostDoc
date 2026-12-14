# Chapter 7 mathematical and learner diagnosis

Date: 2026-10-21 (Asia/Hong_Kong). Reviewer: native Codex
`math_plan_review`. Scope: read-only diagnosis, no manuscript changes.

Baseline: `bgs_final_2026_08_12.pdf`, SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
Chapter 7 spans PDF pages 116–146, printed pages 101–131. All 31 pages have now
received a fresh individual full-page inspection at 140 dpi (1190×1540 pixels)
with original image detail. This supersedes the earlier 90-dpi render evidence
for the minimum-resolution requirement. Source text and exact technical
source pages were used alongside them. This is an independent mathematical
diagnosis, not a fresh low-context reader test or equation-by-equation closure
of the whole book. The mathematical/source status of this chapter is **fail**.
Several claimed derivations compute a different intermediate relation from
the stated target. Correct endpoint equations do not repair those derivations.

Active source: `bgs_reader_journey_transition_repair_2026_08_09/`
`bgs_mathematical_economic_teaching_reconstruction.tex`, lines 4323–6340.
Printed labels/pages were reconciled against the parent's fresh isolated
build auxiliary file. Do not edit the similarly named forensic-main duplicate.

## Evidence inspected

- SW2007, ECB WP722: model equations (1)–(15), technical appendix sections
  1.1–1.7, PDF pages 49–54 / printed 48–53, including level production,
  household FOCs, adjustment-cost expansion point, labor packers/unions,
  government spending, and resource accounting. Several appendix pages were
  visually inspected because extracted text drops crucial gamma symbols.
- Local Pfeifer SW `.mod`: opening discrepancy notes, steady-state
  transformations, price/wage rows, production/services, capital law, and
  measurement equations. Read-only; no model run and no code-oracle claim.
- Eichenbaum and Fischer (2004), *Evaluating the Calvo Model of Sticky Prices*,
  NBER WP10617: Section 2.1, equations (1)–(14), especially (7), (9), the
  aggregation calculation following (10), and appendix equations (35)–(37).
  Retrieved as a bounded primary-source check of the Kimball discrepancy.
  PDF, text, and URL/hash record are in `../source_evidence/`; reading is
  scoped to this mathematical question, not empirical results or the
  firm-specific-capital extension.

## Diagnosis by dependency chain

| ID | Baseline anchor | Verdict, required repair, and dependents |
| --- | --- | --- |
| CH7-01 | (7.1)–(7.4), PDF119, lines4480–4512 | Missing aggregate-demand normalization. The omitted aggregate FOC gives `P_t=(zeta_t/Y_t) integral G'(x_i)x_i di`. Thus the exact inverse demand contains this integral, as the SW appendix explicitly shows. `D_p(P_i/P,epsilon)` needs an aggregate shifter or a clearly stated first-order/symmetric interpretation. Show the FOC and define the shifter; the wage-packer demand has the same obligation. |
| CH7-02 | (7.5)–(7.10), PDF120 | Confirmed R01: level productivity versus additive log deviation. Define a positive level and show the MPL derivative and log conversion. Recheck (7.35), (7.40)–(7.41), (7.92), (7.102), and BGS mappings. |
| CH7-03 | (7.11)–(7.16), PDF120–121, lines4556–4613 | External habit is announced, but the representative-household objective uses its own `C_{t-1}` without distinguishing aggregate habit held fixed in individual optimization. If literally own habit, the stated consumption FOC omits the next-period habit derivative. Use household `C_t(j)` against aggregate lagged habit, explain what is fixed, then impose symmetry. |
| CH7-04 | (7.12), (7.16), PDF121 | The household budget/labor FOC use `W_t`, already the wage paid by firms. SW has household wage `W_t^h`, with union markup/dividends separating it from `W_t`. The later wage-markup block needs that distinction. Repair the primitive wage and trace it through marginal utility/MRS and wage-setting. |
| CH7-05 | (7.12)–(7.22), PDF121, versus Euler display PDF129 | Risk-premium and investment shocks appear as positive multiplicative levels in primitives, but later the same symbols are additive log or scaled shocks; the Euler display suddenly exponentiates `epsilon^b`. Define `E_t^b=exp(epsilon_t^b)` and a separately named investment-level shock/primitive log deviation, then state the scaled linear investment shock. |
| CH7-06 | Text after (7.22), (7.76)–(7.79), PDF121,132 | Confirmed wrong expansion point/missing curvature conversion. For raw trending investment ratio, source uses `S(gamma)=S'(gamma)=0`, not `S(1)=0`. See retained working below. A normalization to one requires a new function and transformed curvature. |
| CH7-07 | (7.77), PDF132, line5348 | Confirmed adjustment-sign reversal. With the prose's definitions of cost today and saving tomorrow, the level FOC requires `1=Q*E_i-A_today+E A_tomorrow`. The printed plus/minus arrangement contradicts (7.22) and (7.78). |
| CH7-08 | (7.78)–(7.80), PDF132–133 | Division changes the investment shock coefficient. The same epsilon cannot appear unscaled in both the collection line and divided equation. Distinct primitive and scaled shock notation is needed at this first occurrence; (7.101) explains the conversion later, after the broken transition. |
| CH7-09 | (7.26), PDF122; (7.117), PDF139 | The rental FOC uses `k_t` where (7.9)/(7.43) require effective capital services `k_t^s`. In this chapter `k_t` is installed stock, so this is a target mismatch, not stylistic notation. Preserve `r^k-w=l-k^s` and all dated service/stock conversions. The source main equation (11) itself prints `k_t`; identify source ambiguity without silently inheriting it. |
| CH7-10 | (7.51)–(7.55) and following display, PDF128 | Confirmed R02/R05: undefined hats/bars; government deviation has unexplained units; utilization coefficient is called a share despite zero baseline cost. Show the level resource constraint, dated expansion, government scaling, and `a(1)=0` argument. |
| CH7-11 | (7.60), PDF130, lines5146–5158 | Missing nontrivial marginal-utility derivation. From utility, `u_C=F(L)(C-H C_-1)^(-sigma_c)` and `log u_C=-sigma_c log(C-H C_-1)+(sigma_c-1)L^(1+sigma_l)/(1+sigma_l)`. Differentiate and use household MRS `W^h L/C=(1-H)L^(1+sigma_l)` to obtain the printed labor coefficient. Subsequent collection (7.60)–(7.62) is algebraically correct once those definitions hold. |
| CH7-12 | (7.83) and (7.95), PDF133,136 | Level rental rate silently becomes real. Primitive `R^k/P` is nominal-rate deflated; later `R^k` alone is a real rental payoff without the transition. Define a real-rental symbol and use it consistently. This also affects utilization/resource accounting and `q` weights. |
| CH7-13 | (7.83)–(7.84), PDF133 | The cancellation of the utilization deviation is omitted: `d[rental*Z-a(Z)]=d rental +(rentalbar-a'(1))dZ`, so the utilization FOC removes `dZ`. Display this and the steady return identity before replacing the SDF using the bond FOC. Otherwise the absence of utilization in (7.84) looks arbitrary. |
| CH7-14 | (7.89), PDF134 | BGS investment row drops the shock shown in SW (7.73), while the following capital law retains it. The report says the change is only renaming q. This exact equivalence is unsupported as printed. Check BGS C.58/C.59 source conventions before repair; do not silently add a shock or relabel as identical. |
| CH7-15 | (7.99)–(7.101), PDF136–137 | Detrended capital law needs an explicit common trend scale; `gamma K_t=(1-delta)K_-1+I_t...` changes the timing-normalization convention. It also writes an additive first-order primitive `1+v-S` as a level equality instead of the exact multiplicative exponential or a declared first-order approximation. Repair from exact trending levels, then detrend and linearize. |
| CH7-16 | (7.108)–(7.110), PDF138, lines5744–5784 | **Confirmed non-derivation.** Kimball attenuation is placed in the aggregate price-index equation; (7.108)+(7.109) do not imply (7.110). Retained working below gives the extra forecast coefficient. Put the Kimball factor in reset-price marginal-cost pass-through and use the standard first-order aggregate index relation. Check source shock conventions too. |
| CH7-17 | (7.110)–(7.111) to (7.103); (7.137) to (7.119), PDF138,143 | **Confirmed shock scaling errors.** Dividing the collected price equation by `1+b_p iota_p` also divides its disturbance, but the target retains the same epsilon with coefficient one. Wage collection repeats this with `1+b_w`. Introduce pre-division shocks or include the appropriate multiplier before division; propagate innovation standard deviations/processes. |
| CH7-18 | (7.113)–(7.116), PDF139 | `z_t`, previously utilization, is relabeled technology in a BGS/source translation. The sentence identifies the new meaning, but equations are then called “the chapter notation,” inviting a false substitution into utilization/service identities. Use an explicit BGS superscript or retain epsilon^a in this chapter. |
| CH7-19 | (7.118), PDF140 versus (7.44), PDF126 | Habit is `h/gamma` in the earlier wage formula but becomes lambda in (7.118), despite lambda previously denoting unadjusted habit. The “no-growth shorthand” explanation appears only after the formula, at (7.138). Define `H=h/gamma` once, state any direct source quotation explicitly, and use the same H throughout the operative chapter. |
| CH7-20 | (7.129)–(7.130), PDF141, lines5970–6000 | Nominal reset wage is divided by undefined `Pi_{t,t+s}` and called real. Either denominator must be `P_{t+s}`, or numerator must already be normalized by `P_t` and Pi explicitly cumulative inflation. Indexation also omits the source balanced-growth wage factor gamma. Define the nominal/real/detrended wage and discount factors before the objective; check growth factors and dimensions. |
| CH7-21 | Prose after (7.132), PDF141–142 | **Wrong elasticity identification.** It asserts that local own-wage elasticity equals source `epsilon_w`; in the main SW equations epsilon_w is demand-elasticity curvature, not its level. SW fixes curvature at10 and wage markup at1.5; the corresponding monopoly elasticity is3, not10. The Kimball factor is again incorrectly attributed to aggregation. Replace this assertion with definitions and the source-supported derivative mapping. |
| CH7-22 | (7.133)–(7.136) to (7.137), PDF142–143 | **Confirmed missing wage drift and incorrect Kimball placement.** A contract's wage relative to aggregate nominal wage changes with future aggregate real-wage growth as well as inflation. The printed expected sum omits `w_{t+s}-w_t`; it cannot yield the target real-wage Phillips curve even in the constant-elasticity limit. Retained working below. |
| CH7-23 | Sentence “dividing by the surviving contract's demand” before (7.133), PDF142 | A date/state-varying demand term cannot be divided out of an expected sum term-by-term as though common. Show first-order expansion around steady markup error zero, explaining which weight perturbations vanish and which elasticity derivatives remain. |
| CH7-24 | (7.144), PDF145 | Measurement constants `bar gamma,bar pi,bar r,bar l` and percent/quarterly units are not defined. Source gives explicit percent-unit transformations; earlier chapter formulas use raw log deviations. State the measurement scaling and the gross-rate-to-quarterly-net-rate conversion. |

At the original checkpoint CH7-14 remained a source-verification obligation;
the BGS follow-up below now resolves that diagnosis. The other confirmed algebraic
mismatches do not require new experiments. Source-specific price/wage details
must be checked as part of their repair; they cannot be fixed by merely changing
the endpoint coefficient to the desired answer.

## Retained decisive working

### Investment cost and shock

For trending investment levels, define `x_t=I_t/I_{t-1}`,
`xbar=gamma`, and `varphi=S''(gamma)`. Then to first order

```text
x_t = gamma exp(i_t-i_{t-1}),
S'(x_t) = varphi gamma (i_t-i_{t-1}) + O(2),
x_t S'(x_t) = varphi gamma^2 (i_t-i_{t-1}) + O(2).
```

The exact FOC already displayed in (7.22) has minus current adjustment
derivative and plus future denominator saving. Dividing by current marginal
utility and linearizing yields, with `b=beta gamma^(1-sigma_c)`,

```text
q_t+v_t^i = gamma^2 varphi (i_t-i_{t-1})
            -b gamma^2 varphi E_t(i_{t+1}-i_t).
D i_t = gamma^2 varphi i_{t-1}
        +b gamma^2 varphi E_t i_{t+1}+q_t+v_t^i,
D=(1+b)gamma^2 varphi; i_2=1/D; epsilon_t^i=i_2 v_t^i.
```

The final epsilon conversion is stated later in (7.101), but that later
explanation does not make the earlier same-symbol division valid. If the
argument is instead normalized to one, use `S_tilde(v)=S(gamma v)` and
`S_tilde''(1)=gamma^2 varphi` explicitly.

### Price reset recursion and Kimball attenuation

Let `b=beta gamma^(1-sigma_c)`, `a=b xi`,
`D=1+(phi_p-1)epsilon_p`, and `delta_pi_t=pi_t-iota_p pi_{t-1}`.
The printed (7.108) implies

```text
x_t=(1-a)mc_t+a E_t[x_{t+1}+delta_pi_{t+1}].
```

The printed (7.109) is `delta_pi_t=C x_t`,
`C=(1-xi)/(xi D)`. Substitution therefore gives

```text
delta_pi_t = C(1-a)mc_t + a(1+C)E_t delta_pi_{t+1},
a(1+C) = b[xi+(1-xi)/D].
```

This coefficient equals the claimed b only when D=1 (or a degenerate endpoint),
not in the advertised Kimball model. Thus the displayed chain is wrong
relative to its stated target even though its endpoint matches the source.

The source-supported form uses `A=1/D` in marginal-cost pass-through:

```text
x_t=(1-a)A mc_t+a E_t[x_{t+1}+delta_pi_{t+1}],
delta_pi_t=((1-xi)/xi)x_t,
delta_pi_t=b E_t delta_pi_{t+1}
           +[(1-a)(1-xi)/(xi D)]mc_t.
```

Eichenbaum–Fischer eqs(7),(9) derive the reset response A; the paragraph after
their eq(10) gives the standard aggregate reset-price relation. Their appendix
derives `A=1/(1+zeta epsilon)` with zeta the net steady markup and epsilon the
elasticity's response to relative price. SW's `D` has the same economic role.
Partial-indexation and growth notation above are local conversions and must
be labeled and checked, not attributed verbatim to Eichenbaum–Fischer.

### Wage reset clock

Write `x_t=log(W_t^*/W_t)` for a reset nominal wage relative to today's
aggregate wage; here `w_t` is the aggregate real-wage log deviation. At future
date t+s, the surviving reset wage relative to that future aggregate wage is

```text
x_t - (w_{t+s}-w_t)
    + iota_w sum_{j=1}^s pi_{t+j-1} - sum_{j=1}^s pi_{t+j}.
```

The omitted real-wage drift is visible before any Kimball assumption. With
`A_w=1/[1+(phi_w-1)epsilon_w]`, the consistent local recursion is

```text
x_t=(1-b xi)A_w(mrs_t-w_t)
    +b xi E_t[x_{t+1}+(w_{t+1}-w_t)
                         +pi_{t+1}-iota_w pi_t].
z_t=w_t-w_{t-1}+pi_t-iota_w pi_{t-1}=((1-xi)/xi)x_t.
z_t=b E_t z_{t+1}+kappa_w(mrs_t-w_t),
kappa_w=(1-b xi)(1-xi)/(xi[1+(phi_w-1)epsilon_w]).
```

Collecting the last equation gives (7.137)'s deterministic terms. The printed
(7.134) lacks the wage drift and uses the wrong index coefficient, so it does
not give that result. The required wage-specific Kimball FOC expansion remains
a repair obligation; the source main coefficient and this internally
consistent recursion must not be mistaken for a complete derivation of it.

### Price/wage disturbance scaling

If the final source price equation is defined with `+epsilon_t^p`, the
pre-division collection equation needs `+(1+b iota_p)epsilon_t^p`.
Alternatively a separately named pre-division disturbance equals that product.
Likewise wage collection needs `+(1+b_w)epsilon_t^w`. A shock process and its
innovation variance must use the same definition as the equation it enters.

## Positive checks and remaining limits

The firm FOC ratio (7.6)–(7.9) is algebraically consistent when wages/rentals
share nominal units and `k^s` means services. The investment derivatives
(7.20)–(7.22) have the correct signs and squared future ratio. The habit
collection (7.60)–(7.62) is correct conditional on its marginal-utility premise.
The share derivative in the capital law and explicit primitive-to-scaled
conversion (7.100)–(7.101) fit each other once the prior growth convention is
fixed. The utilization derivative and limiting-case argument following (7.95)
are coherent conditional on a real rental rate. The sign conversions
`mc=-mu^p` and `mrs-w=-mu^w` are correct. The price and wage final coefficient
forms match the inspected SW main-model equations; their local derivation
chains still fail for the reasons above. The source policy row and distinction
between potential output and an empirical trend are accurately represented.

At this original checkpoint, BGS C.58–C.68 mappings, full Kimball
source-to-local derivatives, and the remaining display/exposition inventory
were unfinished. The follow-ups below and the algebra supplement supersede
that diagnosis-coverage limitation. They do not accept the unrepaired
chapter. The conclusion-bearing chains still need repair in the chapter and
a separate independent check against the revised rendered pages.


## BGS investment-source follow-up

The source-verification obligation CH7-14 has now been inspected directly in
`bgs_qe_primary.pdf`, PDF/printed page55, equations C.58–C.59, and the capital
producer primitive on page46 (C.11 and its displayed FOC). The rendered C.58
indeed contains no investment shock. C.59 contains the primitive shock after
rescaling by `(1+b) gamma^2 S''`, and writes an undefined investment hat. Thus
(7.89) faithfully transcribes that source endpoint but the surrounding claim
that it follows from SW merely by renaming q is wrong.

The source level FOC is `1=Q_t v_it[1-S(x_t)-x_t S'(x_t)]` plus the expected
future adjustment saving. Linearizing it at x=gamma gives the same retained
working above, with `q_t+log(v_it)` on the left. It does not justify a shock-free
C.58 while retaining the shock in C.59 under the same q/investment definitions.
The repair should state the literal-source discrepancy, distinguish primitive
and scaled investment shocks, and present the local source-primitive-consistent
equation. A redefinition absorbing the shock into q would also require changes
to return/valuation equations; it cannot be asserted as a cosmetic renaming.
No model was run and this finding does not certify the rest of the BGS appendix.

## Complete display/exposition follow-up

The bounded follow-up covers the entire Chapter7 rendered range PDF116–146,
including its unnumbered displays, schematic arrows, coefficient blocks,
limiting cases and measurement vector. Its original display inventory used
the prior 90-dpi inspection, active TeX and exact SW/BGS source pages; all
31 manuscript pages were subsequently inspected afresh at 140 dpi. There
are149 equation-inventory records (the five separately labeled household FOCs
share one `align` environment). Each record receives a specific role,
definition/timing judgment and transition judgment in
`chapter_7_display_exposition_reviews.json`; that file binds the existing
inventory IDs rather than treating a display count as a quality verdict.
No display is omitted because it is unnumbered. Parameter formulas inside
tables and mathematical statements in prose are addressed by the chain rows
and the explicit additional findings below.

The proposed price/wage/investment formulas are now independently derived in
`chapter_7_algebra_supplement.md`, with formal checks retained in
`chapter_7_algebra_checks.json`. In particular, the wage-specific Kimball
FOC calculation previously left open is supplied there. This is diagnosis
and replacement mathematics; the final edited manuscript still requires its
own independent closure.

### Additional confirmed issues and exact source dispositions

|ID|Anchor|Diagnosis and repair obligation|
|---|---|---|
|CH7-25|(7.49)–(7.50), PDF127; deposit bridge(7.66)–(7.67),PDF131|The chapter globally declares lowercase rates log deviations but then uses `r^n=max(0,r^s)` without changing coordinates. The gross-level lower bound `R_min` becomes `log(R_min/R_ss)` in raw log-deviation units, or its defined percentage-point analogue. If a zero-normalized rate is chosen, its policy intercept and Fisher/measurement conversion change too. The schematic max row is not a literal zero-deviation BGS convention merely because source C.80 also prints max0. This is the first occurrence of the later OB-01 contradiction; repair the convention here and propagate it.|
|CH7-26|(7.89)–(7.90),(7.116),(7.139),(7.141), PDF134,139,143|The source-to-local mappings hide inspected source discrepancies. BGS C.57 literally has `h*gamma`; C.52 and the household primitive imply `h/gamma`. BGS defines `bar_beta=beta*gamma^(1-sigma_c)` after C.58, but C.68 uses `bar_beta*gamma`. The correct SW union derivation uses `b=beta*gamma^(1-sigma_c)` without another gamma. BGS C.67/C.68 omit the additive markup shocks retained in local SW rows. The local C.58/C.59 displays also change source `bar_beta` to bare beta without defining that conversion. Preserve literal formulas and explain the local corrections/retained shocks. The YAML independently supports the consistent convention: line166 defines `betabar=beta*gamma^(-sig_c)` and lines23,41,43 use `betabar*gamma`; line29 uses `h/gamma`; lines23,41,43 retain investment/price/wage shocks. This is supporting evidence, not code-as-oracle.|
|CH7-27|(7.91),PDF135, and its timing explanation|The BGS realized gross return and the SW rental rate share `r^k` without an explicit crosswalk, while `MC*MPK`, `mct`, and their steady units are not defined locally. More deeply, taking the fixed-cost production primitive literally, gross production is `Ygross=Y+gamma^t*Phi`, so its deviation is `y_gross=y/phi_p`. Starting from a consistent installed-unit payoff `MC[alpha*Ygross/Kprev-Psi(U)]` and using `Psi'(1)=alpha*Ygross/Kprev` yields `Rbar*r_return=MCbar*MPKbar*(mc+y/phi_p-k_services)+(1-delta)*q_t-Rbar*q_prev` when Qbar=1. The utilization cancellation explains the effective-services term. BGS C.62 prints `y-k_services` instead; C.8/C.9 also compress gross/net output. The chapter must state the source ambiguity and show its own primitive-consistent conversion, or explicitly choose a no-fixed-cost teaching case. Calling the source row an exact SW mapping does not resolve it.|
|CH7-28|First receiver map, (7.29)–(7.48),PDF122–126|Some coefficients needed to understand first displays are deferred: `i_1,i_2,q_1` are not supplied until PDF132–133; `phi_p`/fixed-cost share and `psi`/cost curvature only later; full inflation/wage coefficients arrive after their reader-map displays. Introduce the small definitions at first use or explicitly make the map a navigational preview whose complete derivation is immediately accessible. Its present claim that the primitives have established all these rows is false because the price/wage reset problem has not yet been derived and several later chains fail.|
|CH7-29|(7.70)–(7.72),PDF131|The bank-receiver display suddenly uses hatted shadow values, `Omega`, `nu_k`, `N_e`, `D`, and level returns without locally defining hat/steady conventions. First-order C.72/C.74 algebra agrees with the source, but the normalized identity needs positive steady shadow values; the truncated net-worth law is a selected funding term, not a complete equation. Define the needed quantities and dates, cite the full bank equation, and distinguish the term from a complete accounting law. This repeats the user’s undefined-hat problem outside(7.55).|
|CH7-30|Coefficient/source prose and limiting cases throughout, especially(7.11),(7.34),(7.52)–(7.54),(7.86)–(7.88),(7.94)|State the local domains needed for the claimed deductions: positive habit-adjusted consumption, `H=h/gamma<1`, positive `sigma_c`, and a log-utility limit modulo an additive constant at sigma_c=1; positive adjustment curvature for division; expectations and predetermined stocks held fixed in the partial comparative statics; `k_y=Kprev/Y` if `i_y=(gamma-1+delta)k_y`; `psi` limits read from the undivided utilization FOC. These are precise prerequisites, not new empirical restrictions. The sign claims are conditional partial derivatives, not equilibrium multipliers.|

For CH7-26, the BGS page55–56 formulas were inspected at normal resolution
and enlarged only to resolve whether gamma was a numerator or denominator
and whether beta carried a bar. C.57 really prints multiplication by gamma;
C.68 really prints bar-beta times gamma. The source and code conventions
are different definitions of the symbol called beta-bar, not two interchangeable
strings. The local corrections must be labeled and justified.

For CH7-27, BGS C.8–C.10 were inspected on printed45 alongside C.7 on44.
The fixed-cost discrepancy cannot be removed by calling MPK a rental rate:
the ratio of gross to net steady output still changes the coefficient on y.
An exact full BGS primitive repair is a later integration obligation. The
diagnosis is sufficiently specific to prohibit an unsupported equivalence now.

### Ordered segment states

The fresh inspection is recorded in `chapter_7_fresh_render_inspection.json`.
It includes every image's dimensions and SHA-256, page-specific observations,
and six ordered segments. Each segment's entry state copies the preceding
segment's exit state verbatim. Every page was actually viewed individually;
rendering alone and contact sheets are not counted as inspection. The states
below are retained because the fresh inspection confirmed their substance.

|PDF pages|Entry state|Substantive examination and exit state|
|---|---|---|
|116–121|GK has supplied a bank wedge; how it reaches consumption, capital and inflation remains to be reconstructed.|The opening route connects the wedge to SW mechanisms. The aggregate-demand normalization and household/firm FOCs were inspected. Exit: the clocks for inherited capital and investment are visible, but positive shock levels, external habit, the household wage and the growth expansion point are not consistently defined.|
|122–127|The clocks for inherited capital and investment are visible, but positive shock levels, external habit, the household wage and the growth expansion point are not consistently defined.|Every receiver-map display, partial derivative and coefficient table was checked for its economic role and source/local conversion. Exit: the reader can identify the receivers, but deferred coefficient definitions and the zero-floor/deviation contradiction prevent treating the map as a completed derivation.|
|128–133|The reader can identify the receivers, but deferred coefficient definitions and the zero-floor/deviation contradiction prevent treating the map as a completed derivation.|The resource expansion, habit collection, risk-wedge rescaling and investment/q displays were checked, including unnumbered limits. Exit: habit collection and explicit wedge conversion work, while the resource hats, utilization share, marginal-utility premise, investment signs/curvature and q rental units need repair.|
|134–139|Habit collection and explicit wedge conversion work, while the resource hats, utilization share, marginal-utility premise, investment signs/curvature and q rental units need repair.|The capital-return mappings, utilization derivative, capital law and every price-chain display were checked. Exit: source-consistent investment shock scaling and utilization mechanics can be reconstructed, but the BGS literal mappings differ and the printed price reset/index chain cannot yield its endpoint.|
|140–145|Source-consistent investment shock scaling and utilization mechanics can be reconstructed, but the BGS literal mappings differ and the printed price reset/index chain cannot yield its endpoint.|Every wage demand/FOC/reset/index/collection display, policy row, measurement component and final arrow was assessed. Exit: the union FOC needs future aggregate-wage drift and correct curvature/weight handling; source wage and habit conversions and observable percent units must be explicit before the chapter can close.|
|146|The union FOC needs future aggregate-wage drift and correct curvature/weight handling; source wage and habit conversions and observable percent units must be explicit before the chapter can close.|The closing prose leads the still-linear macro block into the lower-bound path problem. There is no additional displayed equation on this page. Exit: the economic handoff is understandable, but the identified mathematical and convention repairs remain prerequisites for claiming a complete SW-to-BGS derivation.|

### Remaining named repair/source questions

Diagnosis coverage is complete for Chapter7 displays and their immediate
definitions/transitions; mathematical acceptance is **fail**. There is no
unnamed residual exemption for unnumbered mathematics. The remaining work is:

1. Integrate CH7-01–30 in the manuscript and check their repeated/dependent
   occurrences. Source-compressed fills must be shown where the reader needs
   them, with the corrected price/wage/investment equations from the supplement.
2. Resolve the primitive-consistent treatment of the BGS fixed-cost return
   formula (CH7-27) and explicitly disclose the literal C.57/C.58/C.59/C.68
   discrepancies and missing C.67/C.68 shocks. The mathematical mismatches
   are identified; equivalence to the printed source is not claimed.
3. State the complete local rates/measurement and habit/growth/shock crosswalk,
   including source versus YAML beta-bar definitions. Inspect the changed
   rendered chain after integration and obtain a reviewer who did not author
   those changes.

The chapter has no new empirical numerical result needing a model run. Its
numerical/source facts in this scope are the seven SW observables and the
algebraic zero/one limits; the observable list agrees with SW's measurement
vector, while its unit conversion remains CH7-24. The source calibration
example eta_w=3 versus curvature10 appears only in this review, and was
checked against SW's fixed wage markup1.5/curvatures10 paragraph on printed18.

### Additional rendered integration obligations

The fresh inspection confirms CH7-01–30 and identifies four precise local
repairs for integration. These do not enlarge the scientific target:

- PDF118's dashed line labeled "least-cost tangent" does not pass through the
  marked point on the isoquant. Replace it with a checked tangent to the
  displayed curve and inspect the rendered result. The same visual's repeated
  uses must be handled by the parent's visual sweep.
- PDF117's opening diagram states "investment rises" and "inflation falls"
  after "QE lowers spread" as unconditional results. The actual argument on
  PDF137 conditions inflation on the productive-capacity/marginal-cost
  response. Qualify the diagram where it first appears, distinguishing a
  possible mechanism from a general equilibrium theorem.
- PDF125 calls `mu_p=mpl-w` the desired markup. It is the actual markup
  deviation in this notation; the stochastic desired markup belongs in the
  price-setting target and must be named separately.
- PDF128's resource-use diagram lists "utilization and adjustment costs" as
  a separate use alongside investment. With the displayed capital law,
  adjustment inefficiency reduces installed capital produced from I and is
  already included in investment expenditure. Label the separate resource
  use as utilization cost, or explain the different accounting before adding
  an extra adjustment-cost term.

PDF122's joining-arrow text also crowds the source/BGS comparison boxes;
this is a small typography repair, distinct from the mathematical gaps.
The timeline-style diagrams on PDF123–126 mix dates with economic roles;
their captions should not imply a literal within-period sequence where
they are only maps of dependencies.
