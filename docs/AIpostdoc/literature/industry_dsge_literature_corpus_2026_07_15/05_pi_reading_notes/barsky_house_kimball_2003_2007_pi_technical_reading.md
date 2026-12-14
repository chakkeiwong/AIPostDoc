# Barsky, House, And Kimball (2003/2007) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_2003_WORKING_PAPER_TECHNICALLY_READ_2007_AER_METADATA_ONLY`

## Source Identity And Reading Boundary

The technically read source is the 51-page July 2003 NBER Working Paper 9832,
*Do Flexible Durable Goods Prices Undermine Sticky Price Models?* Its SHA-256 is
`5a33199d41f35d0d80ab27408357641d7f54f906580eaa949dbc85aba70e883f`.
Sections 1--8, the equations printed in the main paper, calibration, simulation
comparisons, sensitivity exercises, repair arguments, empirical figures, and
price-autocorrelation table were inspected. The source refers to an appendix for
the Calvo derivation, but the durable file contains no separate appendix after
the references and figures. Exact appendix coverage is therefore unavailable.

The published successor is Barsky, House, and Kimball (2007), *Sticky-Price
Models and Durable Goods*, *American Economic Review* 97(3), 984--998, DOI
`10.1257/aer.97.3.984`. Crossref confirms its 15-page identity and abstract;
OpenAlex classifies it as closed and reports no repository full text. The AEA
article-PDF route returned an HTML gate, the Crossref PDF host then became
DNS-unreachable, and the listed RePEc preprint route returned HTTP 404. The final
article was not technically read.

That publication delta is material. The final abstract foregrounds the reverse
case: even a small sticky-price durable sector can make aggregate output react as
though most prices were sticky, and durable-goods prices are the relevant data
for calibrating rigidity. Those propositions are compatible with the working
paper's simulations, but final wording, derivations, calibration, and robustness
cannot be attributed to the 2007 article from metadata. This note therefore
attributes technical claims to the hash-bound 2003 source and uses final metadata
only for identity and abstract-level framing. No code was found or executed.

## Evidence Contract And Answer

The discriminating question is:

> Why can a plausible sticky-price multisector model predict the wrong sign for
> durable production, which assumptions create that failure, and which extensions
> genuinely repair it?

The exact comparator is the paper's two-sector New Keynesian economy after a
permanent unanticipated 1% money-supply increase. The primary criterion is the
sign and comovement of flexible-price durable production with aggregate
employment. Romer-date event patterns and simulation magnitudes are explanatory;
they are not causal promotion criteria. A repair passes only if it generates
positive durable comovement without merely suppressing the response of every
sector. The final-publication identity gap and missing derivation appendix veto
claims of exact final-version or executable fidelity.

The answer is sharp. A long-lived durable is a stock whose current purchases can
be shifted across time with little movement in its service stock or shadow value.
During a monetary expansion, sticky-price sectors expand and raise aggregate
employment and marginal cost. A flexible-price durable producer passes that cost
increase into price. Because the durable's shadow value barely shifts, households
postpone purchases and flexible-price durable output contracts. The robust result
is the wrong sign; exact aggregate monetary neutrality is a special polar case.

The mechanism is not repaired by calling labor immobile or consumption goods
complements. Fully sector-specific labor only makes flexible-price durable output
acyclical, while strong demand complementarity tends to spread neutrality to both
sectors. Credit constraints can break household arbitrage and make durable demand
income- or collateral-sensitive. Sticky wages or input prices can prevent a
flexible final price from transmitting the full cyclical marginal-cost increase.
The latter two are genuine candidate repairs, not established empirical truths.

## Environment, Agents, Timing, And Markets

The general framework has many durable and nondurable final-good industries.
Productive capital is initially a predetermined fixed factor, labor moves freely
across industries, and the common nominal wage is `W_t`. Firms have constant
desired markups. Some final-good prices can reset and others remain fixed for at
least one period; the quantitative model uses Calvo price setting.

The representative household has time-separable utility over nondurable
consumption stocks, durable service stocks, and additively separable labor
disutility. For nondurable `j`, purchases equal consumption. For a durable,

```text
d_jt = x_jt + (1-delta_j)d_j,t-1.
```

The budget includes labor income, profits, transfers, nominal saving, and all
goods purchases. Money demand is proportional to nominal purchases, with unit
velocity, and monetary injections arrive as lump-sum transfers. This is a
money-supply experiment, not an interest-rate rule or externally identified
policy innovation.

Firms use concave labor-only production in the general argument. A flexible-price
firm charges a constant markup over nominal marginal cost. The simulation uses
linear production, monopolistically competitive intermediate varieties, and
competitive CES final-good aggregators separately in the durable and nondurable
sectors. Labor clears in aggregate. A permanent money-supply shock follows a
random walk and is solved by a first-order log-linear approximation around the
non-stochastic steady state using the Anderson--Moore algorithm.

## Durable Shadow Value And The Sign Result

The lifetime marginal utility of one extra durable purchase is

```text
gamma_jt = MU(d_jt)
           + beta(1-delta_j) MU(d_j,t+1)
           + beta^2(1-delta_j)^2 MU(d_j,t+2) + ... .
```

Optimal purchase requires `gamma_jt=lambda_t P_jt`; labor supply requires
`v'(N_t)=lambda_t W_t`. Combining them gives

```text
v'(N_t) = (W_t/P_jt) gamma_jt.
```

For a long-lived durable, the stock and therefore `gamma_jt` move little at
business-cycle frequencies. With a flexible price and constant markup `mu_j`,

```text
P_jt = mu_j W_t / MP^N_jt,

v'(N_t) approximately equals (gamma_j/mu_j) MP^N_jt.       [source eq. (4.1)]
```

If a monetary expansion raises aggregate employment, `v'(N_t)` rises. With
`gamma_j` and `mu_j` approximately fixed, the durable sector's marginal product
must rise; under diminishing returns its employment and output must fall. This is
the comovement veto. It depends on the durable being sufficiently long-lived,
the expansion raising marginal costs, an operative household arbitrage equality,
and the final price transmitting those costs.

The conclusion is not that all flexible-price sectors contract. Durability gives
purchases a high intertemporal substitution margin because a temporary delay
barely changes the service stock. Nor does a low real interest rate mechanically
rescue durables: in the paper's simulation, real and nominal rates fall after the
expansion but the temporary production-cost increase still dominates.

## Polar Neutrality Result And Its Scope

If all durables have flexible prices, production has constant returns, and
factors move freely, the durable-sector equilibrium pins aggregate employment
near steady state. With labor-only linear production, `MP^N` is constant. With
mobile capital and CRS, common factor prices equalize capital-labor ratios, and
the slowly moving aggregate capital stock again leaves one equation determining
aggregate labor. Contraction of flexible-price durables offsets expansion of
sticky nondurables.

This approximate aggregate neutrality is not the robust theorem to export. It
needs the polar price assignment plus CRS/mobile factors or related restrictions.
The paper explicitly distinguishes it from the robust negative-comovement
result. If price adjustment is extremely slow, the short-run/long-run separation
behind an approximately fixed durable shadow value also becomes less accurate.

## Quantitative Baseline And Defaults

The quantitative model aggregates nondurable flow `C_t` and durable stock `D_t`
with within-period elasticity `rho`, has intertemporal elasticity `sigma`, Frisch
elasticity `eta`, depreciation `delta`, and a 10% desired markup. The source sets

```text
annual beta                                      0.98
rho, sigma, eta                                  1
annual durable depreciation                      0.10
intermediate-variety demand elasticity           11
nondurable share C/Y                             0.75
price-rigidity half-life                         6 months
average price resets                             about 1.4 per year
```

The shock is a permanent unanticipated 1% money increase. The paper labels the
values typical business-cycle choices, not estimates from the event data. The
10% depreciation value is a convenience between structures and vehicles; the
sensitivity figure shows that this default is mechanism-critical. At 3% annual
depreciation, comparable to housing, first-quarter aggregate employment rises by
less than 0.05% with flexible durable prices; at 50% depreciation it rises more
than 0.25%.

With equal stickiness in both sectors, first-quarter output rises 0.83%, durable
production 3.8%, and nondurable production little. When only nondurable prices
are sticky even though nondurables are 75% of GDP, first-quarter GDP rises about
0.1%, nondurable consumption 2.45%, and durable production falls roughly 7%.
When only durable prices are sticky even though durables are 25% of GDP, output
rises about 0.45%, nondurables fall 0.45%, and durables rise 3.18%.

The share comparison makes the object-selection point stronger. In the source's
normalization, 10% of GDP in sticky-price durables produces a larger response
than 90% in sticky-price nondurables. Thus an aggregate sticky-price share is not
a sufficient rigidity statistic. The final 2007 abstract turns this into the
calibration lesson that durable-goods price behavior is particularly relevant,
but the final article's exact quantitative implementation remains unread.

## Empirical Romer-Date Diagnostic

The source compares averages around a few Romer dates with average growth paths.
The authors explicitly state the limitations: dates are few, endogenous, not
ranked by magnitude, tend to occur with high inflation and low unemployment, and
may lag the tightening. Mean reversion from above-trend states contaminates the
event paths. These are stylized episodes, not modern identified impulse responses.

Reported patterns nevertheless establish the empirical sign puzzle motivating
the theory. Relative to the event date, housing starts fall about 33%, residential
investment about 22% after nine quarters, auto sales about 25%, and durable
purchases about 12.5%. The new-house price relative to nondurables falls about
12% (summarized as roughly 10%), new-auto relative prices more than 6%, and the
durable CPI relative to nondurables 4.8%. Housing-price inflation has a negative
first autocorrelation in the source table, which is inconsistent with simple
partial-adjustment persistence but is not proof that the relevant construction
price is frictionless.

The empirical argument therefore vetoes a model that predicts durable production
expands after contractionary monetary episodes merely because final prices are
flexible. It does not identify the causal monetary shock, estimate an industry
response matrix, or validate the working paper's money-supply experiment.

## Repair Hierarchy

### Sector-specific labor

With completely separate sector labor-supply curves, employment elsewhere no
longer raises the flexible durable sector's marginal cost. Its own condition pins
its employment at steady state. Immobility therefore mitigates the contraction
but generates acyclicality, not the positive durable response in the data. Any
remaining mobility restores some negative comovement. In the four-sector
sensitivity exercise, restricting mobility makes nondurable rigidity more
important for aggregate employment, showing that rigidity shares cannot be
interpreted independently of factor mobility.

### Demand and production complementarity

If nondurable consumption raises the marginal utility of durable services, an
expansion can raise `gamma`. But only the first few terms of its long discounted
sum respond to a temporary monetary expansion. Moreover, tying nondurable flow to
a slow durable stock suppresses the nondurable expansion. At substitution
elasticity 0.1, the durable contraction is smaller but aggregate output remains
approximately neutral; at 0.01, both sector responses approach neutrality.

Productive capital creates a related complementarity because employment raises
the return to capital, but a short-lived expansion raises the durable's lifetime
value only slightly. Cost-lowering spillovers have more promise than these demand
spillovers, though they require their own empirical discipline.

### Credit constraints and the financial accelerator

For a constrained buyer, `gamma_t > lambda_t P^d_t`; the purchase first-order
condition is no longer an equality. Higher income can both finance durable
purchases and relax a collateral constraint. Durable demand may then track
income or employment rather than only the aggregate service stock. The paper
proposes this mechanism but does not build or quantify it in the inspected source.

### Sticky wages and input prices

A flexible final price need not imply a fully flexible marginal cost. Sticky
wages put workers off their labor-supply curves and break source equation (4.1).
With an Erceg--Henderson--Levin Calvo wage block and wages reset on average once
per quarter, durable production rises 1.97% in quarter one but then is -0.29%,
-1.00%, and -1.02% in quarters two through four. With wages reset once every six
months, it rises 2.8% and 1.3% in the first two quarters and is only about -0.08%
in quarter four. This is the source's strongest quantified repair, but matching
the full path requires substantial wage or input-price rigidity.

## Default And Assumption Audit

| Choice | Provenance | Why used | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| permanent 1% money-supply shock | source experiment | exposes equilibrium sign cleanly | differs from policy-rate shocks and endogenous Romer episodes | compare later identified monetary designs | mechanism experiment |
| long-lived durable, `delta=0.10` baseline | standard RBC convention cited by source | separates stock from purchases | 10% is too high for housing and controls neutrality strength | source depreciation sensitivity | convenience baseline |
| `rho=sigma=eta=1` | source calibration | transparent Cobb--Douglas/log case | suppresses preference and labor curvature uncertainty | complementarity and mobility exercises | convenience baseline |
| common mobile labor | analytical benchmark | transmits aggregate marginal cost | overstates cross-sector pressure | four-sector mobility exercise | mechanism baseline |
| linear/CRS production | neutrality demonstration | isolates durability | makes exact neutrality look more general than it is | diminishing returns and immobility cases | polar hypothesis |
| Calvo half-life six months | source's high-rigidity benchmark | comparison to standard NK model | aggregate share obscures which sector is sticky | reverse-sector experiment | calibration hypothesis |
| additive labor utility | general mechanism | yields common labor-supply cost | complementarities can alter costs | source repair discussion | material assumption |
| Romer dates | source empirical diagnostic | captures large policy episodes | endogenous, few, late, and contaminated by mean reversion | treat as signs only | diagnostic, not identification |
| final goods are the rigidity locus | baseline architecture | isolates price assignment | sticky wages/input costs can reverse response | wage experiment | rejected as sufficient |
| 2003 source stands in for 2007 paper | access constraint | permits technical reading | final article may revise model and results | retain exact identity split | working-copy boundary |

## Project Mapping And Discriminating Test

BHK supplies a model-veto criterion rather than a benchmark. Any later monetary
industry model containing durables must jointly map service life, final-price
adjustment, wage/input-price adjustment, factor mobility, and borrowing frictions.
A plausible aggregate response cannot rescue a wrong durable-sector sign, and an
aggregate measure of price stickiness cannot select the response without knowing
which sectors are sticky.

The best discriminating empirical object is not merely whether durable output is
volatile. It is whether, after a defensibly identified contraction, durable
quantities and their relative prices fall together, and whether marginal costs
or financing conditions explain the response. That design must distinguish final
transaction prices from wages and input costs, and durable expenditures from the
service stock. The source itself does not supply that modern design.

## Evidence Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| BHK mechanism enters L2 | pass: complete 2003 paper technically inspected | final article and missing derivation appendix veto exact fidelity | publication revisions | preserve split and compare labor mobility next | final-version replication |
| flexible-price durable sign is a model veto | pass under the source's long-life/arbitrage/marginal-cost conditions | genuine repair mechanisms can break those conditions | empirical strength of each repair | require nested repair tests in any monetary candidate | universal durable contraction |
| aggregate sticky share is sufficient | fail: sector identity reverses aggregate response | none within source comparison | modern price/wage measurement | track rigidity by durable status and cost layer | calibration rule |
| Romer episodes identify causal industry IRFs | fail by source's own caveats | endogenous timing and mean reversion active | identified comparator | use as stylized sign evidence only | causal monetary estimate |
| BHK selects the project question | fail | monetary evidence and final-version gaps remain; other shock families unread | cross-family importance | continue frozen L2 with Cantelmo--Melina | benchmark or research question |

## Post-Reading Red Team

The strongest alternative explanation for the source's empirical puzzle is that
Romer episodes combine endogenous anti-inflation policy, recession dynamics, and
mean reversion, while measured house prices are not the marginal price relevant
when construction is chosen. A causal response could be smaller or differently
timed even if the qualitative durable contraction is correct.

Evidence that would overturn the transferable model veto includes a defensibly
identified monetary contraction under which genuinely flexible-price,
unconstrained durable sectors expand, or a model showing that realistic income,
collateral, wage, input-cost, and mobility channels robustly reverse equation
(4.1) without simply making every response negligible. The weakest part of the
source evidence is the event-study identification; the strongest is the internal
equilibrium logic and the reverse-sector simulation comparison.

Nothing in this note authorizes a model, benchmark, calibration, simulation,
estimation, policy claim, or research-question selection.
