# Baqaee And Farhi (2020/2022) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_REVISED_WORKING_PAPER_TECHNICALLY_READ_FINAL_AER_METADATA_ONLY`

## Source Identity And Reading Boundary

The technically read local source is the 66-page February 2021 revision of
NBER Working Paper 27152, *Supply and Demand in Disaggregated Keynesian
Economies with an Application to the Covid-19 Crisis*. Its SHA-256 is
`37f7f2c10355b1a86662e4016c19a7f200eb279573769346ad3eb69de6c0188e`.
The main model, Propositions 1--11, proofs, data appendix, arbitrary-CES,
semi-flexible-wage, investment, bankruptcy, and failure-example appendices were
inspected.

The paper was subsequently published in the *American Economic Review* 112(5),
1397--1436 (2022), DOI `10.1257/aer.20201229`. Official AEA, Crossref, and
DataCite metadata establish a 20-page supplemental appendix and the official
replication archive `10.3886/E152801V1`. The final article and supplement could
not be durably captured because the AEA host became DNS-unreachable and then
refused the resolved direct connection; the ICPSR page returned a Cloudflare
challenge. The archive metadata identifies aggregate and census data plus
program source code, but exposes neither file list nor size.

The publication delta is material. The final AER abstract reports “as much as
6%” Keynesian unemployment, whereas the local revision's baseline simulation
reports 6.72% and describes it as around 7%. Technical and numerical details in
this note therefore refer to the hash-bound working-paper revision unless
explicitly labeled as final-publication metadata. No code was downloaded or
executed. This unit does not claim exact final-version coverage or code fidelity.

## Scientific Question And Answer

The paper asks how disaggregated supply and demand shocks affect output,
employment, inflation, and the potency of aggregate-demand policy when factor
markets can be either tight or slack and industries are connected by input
networks.

Its most transferable answer is narrower than a classification of observed
industry output changes:

- a supply shock changes the production possibility set, through productivity
  or potential factor supply;
- a demand shock changes expenditure shares across goods or time at fixed
  prices and income;
- either type can lower output and generate Keynesian unemployment elsewhere;
- under the paper's local equilibrium assumptions, negative supply changes are
  inflationary unless accompanied by a sufficiently negative aggregate-demand
  shifter, while negative aggregate demand is deflationary;
- network structure matters through how shocks and relative prices change
  factor income shares and therefore which factor markets become slack; and
- production complementarity amplifies supply-driven spillovers but mitigates
  aggregate-demand shortfalls, while potentially amplifying reallocative
  sectoral-demand shocks.

An observed fall in an industry's hours, output, or sales does not identify the
shock. The operational distinction is counterfactual: a supply-constrained
factor market is at its reduced potential and would not expand employment under
more nominal demand; a demand-constrained market is below potential at its wage
floor and would expand. The quantitative allocation of industries to those
states is model-dependent rather than directly observed.

## Environment, Agents, Timing, And Equilibrium

The main model has two periods: an unexpected present crisis and a future
full-employment allocation whose output and price are exogenous. This is said to
be isomorphic to an infinite-horizon economy that returns after the first shock
to its long-run allocation. There is no main-text investment or persistent
capital state; Appendix F changes the intertemporal system when investment is
introduced.

There is a continuum of households, producers `i` in `N`, and primary factors
`f` in `G`. Unconstrained households share homothetic intertemporal preferences
with intertemporal elasticity `rho`. A fraction `1-phi_f` of unemployed owners
of factor `f` are hand to mouth: after losing present factor income they cannot
borrow and consume zero today. Current final consumption is a homothetic bundle
of sector goods with a preference shifter `omega_D`.

Competitive constant-returns producer `i` solves

```text
max p_i y_i - sum_j p_j x_ij - sum_f w_f L_if

subject to

y_i = A_i F_i({x_ij}, {L_if}).
```

Goods markets clear. A factor market satisfies

```text
(w_f - wbar_f)(L_f - Lbar_f) = 0,
w_f >= wbar_f,
L_f <= Lbar_f.
```

If `L_f=Lbar_f`, the market is tight or supply-constrained. If the nominal wage
is at its lower bound and `L_f<Lbar_f`, it is slack or demand-constrained. The
paper calls the gap `Lbar_f-L_f` Keynesian unemployment. This is not all measured
unemployment: reductions in potential labor caused by shutdowns, health risk,
or capacity restrictions are supply reductions and are excluded from that
concept.

The baseline treats factor markets as industry specific. “Labor” factors have
a downward nominal wage floor equal to the pre-shock wage; “capital” factors
have flexible rental rates and always clear. Goods prices are competitive and
flexible. Appendix E permits semi-flexible wages, but the quantitative baseline
uses the sharp floor.

The equilibrium correspondence can have kinks and multiple equilibria. Local
comparative statics hold almost everywhere around a locally isolated
equilibrium. Global results select the unique best equilibrium only under
specific Cobb--Douglas or complementary-CES assumptions. Those qualifications
are part of the scientific result, not technical footnotes.

## Primitive Shock Definitions

Supply shocks change feasible production. The main examples are lower
productivity `A_i` and lower potential factor supply `Lbar_f`. A fall in a firm's
safe operating capacity counts as supply even if it appears empirically as a
fall in labor demand, because it contracts the production possibility set and
would bind without nominal rigidity.

Demand shocks change choices at fixed prices and income. An intratemporal shock
changes the sectoral preference shifter `omega_D`; an intertemporal shock changes
the willingness to consume today versus later. The local aggregate-demand
shifter is

```text
d log zeta = d log Ystar
             - rho[d log(1+i) + d log(beta/(1-beta))
                   - d log pYstar].
```

The sign convention means that lower expected future output, a higher current
nominal rate, or weaker preference for present consumption lowers current
aggregate demand. Sectoral-demand and aggregate-demand shocks are distinct: a
composition shock can redirect income through the network even if total nominal
expenditure is fixed.

## Intertemporal And Intratemporal Sufficient Statistics

The household Euler condition gives the local aggregate-demand curve

```text
d log Y = -rho d log pY + d log zeta + d log Theta,

d log E = (1-rho)d log pY + d log zeta + d log Theta.
```

`Theta` is an endogenous demand shifter created when unemployment forces
hand-to-mouth households to cut spending. With complete insurance,
`phi_f=1`, it vanishes.

The intratemporal aggregation result is a Hulten-style identity:

```text
d log Y = sum_i lambda_i d log A_i
          + sum_f lambda_f d log L_f,
```

where producer Domar weights are sales relative to final expenditure and factor
weights are factor income shares. For rigid-wage labor,

```text
d log L_f = min{d log lambda_f + d log E, d log Lbar_f}.
```

Thus output is potential output plus a non-positive gap. Network details do not
enter this first-order accounting identity directly; they matter by determining
changes in factor shares `d log lambda_f`, which decide the factor-market regime
and the size of employment gaps.

Combining the two sides at the full-employment steady state gives the paper's
inflation corollary:

```text
d log pY = (1/rho)d log zeta
            - (1/rho) sum_f lambda_f phi_f d log L_f
            - (1/rho) sum_i lambda_i d log A_i.
```

Negative productivity and employment changes enter inflation positively because
their log changes are negative and appear with minus signs. A sufficiently
negative exogenous demand shifter enters negatively. The result extends to the
semi-flexible-wage appendix. It does not say that an observed price increase
identifies a unique sector shock, because combined shocks, endogenous demand,
weights, and measurement all remain relevant.

## Network Orientation And Propagation

The paper stacks final demand, producers, and factors into one input-output
matrix. Its element

```text
Omega_ij = expenditure by user i on supplier j / user i revenue
```

has users in rows and suppliers in columns. The Leontief inverse is

```text
Psi = (I-Omega)^(-1),
```

and a sector or factor Domar weight satisfies

```text
lambda_i = Psi_0i.
```

In the Cobb--Douglas case, aggregate supply and aggregate-demand shocks do not
change factor shares, so the detailed network is irrelevant for those local
comparative statics. Sectoral-demand shocks do depend on the network: a fall in
final demand for good `j` reduces factor-`f` demand in proportion to the direct
and indirect factor content `Psi_jf`.

With non-unit substitution, the network affects every shock because relative
price changes reallocate expenditure. Proposition 10 in Appendix D characterizes
factor-share changes in an arbitrary nested-CES network as covariances between
network-adjusted exposures and demand, productivity, factor-price, and
employment changes. This is a local linear system, not a claim that one
centrality statistic ranks all industry responses.

## Complementarity And The Supply--Demand Asymmetry

The tractable CES result keeps household demand Cobb--Douglas and assigns a
common production elasticity `theta<=1`. With complements, a negative supply
shock raises the relative price of the constrained factor. Expenditure tilts
toward that expensive bottleneck and away from factor markets with similar
demand chains; the latter become slack. Network overlap between tight and slack
factors therefore amplifies the supply shock through Keynesian unemployment.

A negative aggregate-demand shock instead lowers prices of flexible or tight
factors relative to rigid-wage slack factors. Complementarity redirects some
expenditure toward the slack factors and stabilizes their employment. It
therefore mitigates the aggregate-demand shock and dissipates more untargeted
stimulus into supply-constrained markets.

This conclusion does not apply uniformly to all objects called demand. A
sectoral composition shock that moves expenditure away from demand-constrained
factor content can itself be amplified by complementarity. “Complementarity
amplifies supply and mitigates demand” is correct only after aggregate versus
sectoral demand and the equilibrium constraint sets are stated.

The global monotonicity results concern the best equilibrium. In Cobb--Douglas,
and under the paper's complementary-CES restrictions, lower supply raises the
price level and lowers output/employment; lower aggregate demand lowers all
three. These are not unrestricted uniqueness or global identification theorems.

## Quantitative Illustration And Data Mapping

The technically read working-paper revision uses 66 industries. Industry
production is nested CES with elasticities:

```text
labor versus capital                 0.5
value added versus intermediates    0.6
across intermediate inputs          0.2
household goods and intertemporal    1.0
```

Initial shares use the 2015 annual BEA input-output table after dropping
government, non-comparable imports, and second-hand scrap. Labor and capital
cannot reallocate across industries. Sector wages are perfectly rigid downward,
capital rentals and goods prices are flexible, and the baseline assumes complete
social insurance.

Demand shocks are calibrated from the 9.5% decline in nominal GDP between 2020
Q1 and Q2 and May 2020 personal-consumption expenditure shares. Sectoral
composition shocks are multiplied by two thirds because PCE is treated as two
thirds of final demand and other final-demand composition is assumed unchanged.

Supply shocks are backed out from February--May BLS industry hours after feeding
the demand shocks through the model. Supply shocks in demand-constrained markets
are not point identified: any potential-labor reduction up to observed hours can
be hidden by slack. The reported calibration sets those supply shocks to zero.
This chooses the minimum supply-shock vector consistent with the model and the
maximum reported Keynesian unemployment. The paper explicitly says the opposite
extreme can make measured Keynesian unemployment zero.

Working-paper outcomes are:

| Experiment | Real GDP | Inflation | Keynesian unemployment |
| --- | ---: | ---: | ---: |
| combined baseline | -8.84% | -0.55% | 6.72% |
| demand shocks only | -5.48% | -4.08% | 9.68% |
| supply shocks only | -6.32% | 6.74% | 1.28% |

Nonlinearity makes the combined decline smaller in magnitude than the sum. The
final AER abstract changes the headline unemployment statement to at most 6%,
so the table must not be attributed to the final publication without checking
its body and replication output.

In the working-paper baseline, 30 factor markets are demand constrained and 36
are supply constrained. Model-implied average inflation is -5.3% in the first
group and 1.0% in the second; observed industry price growth is -2.4% and 1.0%,
respectively. Observed wage growth is -7.9% and 2.0%. These are useful held-out
directional checks because prices and wages were not calibration targets, but
they are not causal identification. Measured wage changes suffer composition
bias; perfectly rigid model wages in slack sectors cannot literally match -7.9%;
and capacity versus labor-supply interpretations leave supply-sector wages
anywhere from 0% to 19% in the model.

With all elasticities set to one, the combined GDP decline remains near 8%, but
the supply-only decline falls from 6.3% to 4.8%, demand-only grows from 5.5% to
5.9%, and supply-driven Keynesian unemployment falls from 1.3% to zero. Similar
aggregate output therefore conceals a materially different structural
decomposition.

## Policy Counterfactuals And Scope

In the working-paper complementarity calibration, reversing the aggregate-demand
decline raises GDP by about 1.1 percentage points in the mixed-shock economy,
versus about 3.9 points under a pure aggregate-demand recession. The source calls
stimulus roughly one quarter as potent because supply-constrained markets absorb
part of it and complementarity tilts expenditure toward them. This is a positive
counterfactual under the calibrated constraint map, not a welfare theorem.

The paper deliberately omits pandemic health externalities. It does not conclude
that the flexible-price allocation or maximum current output is socially optimal.
Appendix G shows further that bankruptcies can convert demand losses into
endogenous productivity shocks, amplify exits through long input chains, and
lower future capacity, feeding back into current demand. Hence even the primitive
supply/demand taxonomy becomes endogenous once exits are admitted.

Appendix F adds investment by using an intertemporal input-output matrix. The
simple current Euler closure no longer pins down nominal expenditure, and global
results require equal intertemporal, final-demand, and production elasticities or
a specified terminal nominal anchor. The main two-period calibration is therefore
not a dynamic investment DSGE and cannot answer persistent capital-response or
financial-channel questions.

## Default And Assumption Audit

| Choice | Provenance | Why used | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| two-period return to normal | main model | isolates an unexpected crisis | omits persistent states and transition dynamics | Appendix F changes the closure | analytical convenience |
| downward sector wage floor | central Keynesian friction | defines slack factor markets | actual wages adjust and measured composition changes | Appendix E and wage-data discrepancy | mechanism hypothesis |
| no labor/capital mobility | short-run calibration | preserves sector factor incidence | overstates local constraints and policy dissipation | compare later labor-mobility source | COVID baseline only |
| flexible goods prices | quantitative baseline | makes wage rigidity central | misses sticky-price industry incidence | observed price overprediction; compare nominal sources | restrictive baseline |
| elasticities 0.5/0.6/0.2 | cited empirical precedents | represents complementarity | shock decomposition and policy potency are elasticity-sensitive | Cobb--Douglas counterfactual | calibrated hypothesis |
| IES and household sector elasticity 1 | focal/source choice | fixes nominal spending and maps observed shares to shocks | simplifies demand-shock recovery | general Euler equation and non-unit cases | convenience baseline |
| full social insurance | 2020 transfers/income observation | removes HtM feedback initially | period-specific and policy endogenous | HtM counterfactual | sample-specific baseline |
| zero supply shock in slack markets | non-identification normalization | reports minimum supply vector | maximizes Keynesian unemployment and shapes decomposition | opposite extreme gives zero Keynesian unemployment | reporting convention, not fact |
| unchanged non-PCE demand composition | data bridge | maps PCE shares into total final demand | investment/government shifts are absorbed incorrectly | two-thirds weighting sensitivity needed | untested assumption |
| 2015 IO table | available pre-crisis structure | anchors network shares | five-year and classification mismatch during crisis | official BEA methods/current vintage | convenience data choice |

## Answer To The Discriminating Test

Industry output or employment declines do not distinguish supply from demand.
Both primitive shocks can generate Keynesian slack through networks. Within this
framework, three objects are more discriminating:

1. Aggregate price direction: isolated negative supply is inflationary and
   isolated negative aggregate demand is deflationary under the local contract.
2. Factor-market response to marginal nominal demand: employment cannot expand
   in a supply-constrained market but can expand in a slack rigid-wage market.
3. Relative price and wage patterns conditional on network-adjusted factor
   exposure: tight sectors should have stronger price/rent pressure, while slack
   sectors have weak prices and unused factor capacity.

None is a stand-alone empirical classifier. Aggregate inflation mixes all shocks;
the marginal-demand response is counterfactual; and relative price/wage patterns
depend on wage rigidity, capacity-rent incidence, measurement, elasticities, and
the inferred constraint set. A credible industry study must either identify an
external shock or jointly estimate/test these state classifications rather than
label industries from realized quantity movements.

For the project, BF supplies the strongest completed taxonomy and sufficient-
statistic bridge between networks, slack, and shock type. It also makes a
promising research gap visible: identified industry incidence under mixed shocks
with empirically disciplined factor mobility and nominal adjustment. It does not
select that question, because the COVID calibration is exceptional, the final
publication delta and code are unchecked, and later fiscal, finance, uncertainty,
international, durability, and labor sources remain unread.

## Evidence Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| BF source mechanics enter L2 | pass: full local source and embedded appendices technically inspected | final publication and code fidelity veto quantitative promotion | exact 2022 revisions | preserve source split and continue frozen L2 | final-version replication |
| price sign distinguishes primitive shocks in the model | pass locally under stated equilibrium contract | mixed shocks and empirical measurement veto direct classification | external identification | compare with identified shock sources | observed industry cause |
| complementarity changes propagation | pass analytically in restricted CES and quantitatively in source calibration | elasticity/default sensitivity active | general empirical magnitude | retain as mechanism dimension | universal amplification |
| COVID split selects the project question | fail | source normalization and exceptional sample veto | external validity | continue balanced L2 | benchmark or research question |

## Post-Reading Red Team

The strongest alternative explanation for the apparent supply/demand separation
is that the model uses observed expenditure and hours movements plus sharp
nominal and mobility restrictions to construct the classification, after which
prices and wages partially reflect the same crisis and aggregation system. The
directional held-out evidence is informative but weaker than an external-
instrument design.

Evidence that would overturn the transferable mechanism includes a final-version
or replication discrepancy in the propositions, price-sign failure under a
plausible mixed-shock identification design, or mobility/sticky-price extensions
that reverse the factor-state map at realistic parameters. The weakest evidence
is the quantitative amount of supply versus demand and “one quarter potency,”
because supply shocks in slack sectors are set by a non-identification convention
and the final published numbers have not been technically checked.

Nothing in this note authorizes a model, benchmark, calibration, simulation,
estimation, policy claim, or research-question selection.
