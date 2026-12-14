# Ramey (2011) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_FINAL_QJE_AND_STATIC_AUTHOR_CODE_WORKING_PAPER_MODEL_DETAIL_ONLY`

## Source Identity And Evidence Contract

The primary source is Valerie A. Ramey, *Identifying Government Spending
Shocks: It's All in the Timing*, *Quarterly Journal of Economics* 126(1), 1--50,
February 2011, DOI `10.1093/qje/qjq008`. The author-hosted final PDF has SHA-256
`ca0bc380735a9460675af8bbb5a928ab20929b411616c7dac3eb28d053573b7b`.
The complete article, data appendix, and measurement-error appendix were read.
The October 2009 NBER working paper, SHA-256
`d49e0dc90f67dd133e85937a00730d3896d1c9cfbbda5360580ae4352d4a45f4`,
is used only for the explicit two-quarter-foresight simulation that the final
article compresses.

The source-unit question is:

> Did conventional VAR government-spending innovations occur when agents
> learned the fiscal news, or after households and firms had already begun to
> respond?

The primary witnesses are the direction of Granger predictability, professional
forecasts, exact narrative dates, and the falsification that deliberately delays
those dates. Multiplier calculations are secondary. They cannot be transferred
to the Nekarda--Ramey industry panel without aligning event date, anticipation
horizon, spending concept, sample, and persistence.

Under that contract the result is decisive but bounded: the standard VAR shocks
are forecastable and often dated after the news. Delaying narrative dates is
sufficient to reproduce VAR-style rises in consumption and product wages. This
invalidates a generic contemporaneous-spending-as-surprise interpretation; it
does not establish that one narrative series perfectly measures every anticipated
or unanticipated fiscal innovation.

## VAR And Narrative Comparators

The standard VAR assumes quarterly government spending is predetermined and
orders it first in a Cholesky system. The narrative comparator instead places a
military-date variable first. Both use levels, four lags, a quadratic time trend,
and a peak spending normalization. The four original news dates are:

- 1950Q3, the Korean War;
- 1965Q1, the Vietnam buildup;
- 1980Q1, the Carter--Reagan buildup following the Soviet invasion of Afghanistan;
- 2001Q3, 9/11.

Table I reports:

| Direction tested | p-value | Source interpretation |
| --- | ---: | --- |
| war dates cause VAR shocks | `0.012` | reject no predictability |
| one-quarter professional forecasts cause VAR shocks | `0.032` | reject no predictability |
| four-quarter professional forecasts cause VAR shocks | `0.016` | reject no predictability |
| VAR shocks cause war dates | `0.115` | do not reject no predictability |

The asymmetry matters more than the word “Granger.” Information available up to
four quarters earlier predicts a shock constructed from a VAR information set
through the previous quarter. The VAR innovation therefore cannot generally be
read as agents' news date.

## Timing Falsification And Working-Paper Simulation

The article moves the four narrative dates to the first large positive VAR
innovation: 1951Q1, 1965Q3, 1980Q4, and 2003Q2. With no change in the economic
events, this artificial delay produces the standard VAR pattern: consumption
and the real product wage rise. The result directly isolates dating as a mechanism
capable of reversing the empirical sign.

The working paper supplies a deliberately stylized quarterly neoclassical model:

```text
Y_t = (Z_t N_t)^0.67 K_t^0.33
U_t = log(C_t) + phi_t log(1-N_t)
Y_t = C_t + I_t + G_t
K_(t+1) = I_t + (1-0.023)K_t
log G_t = log NEWS_(t-2).
```

Agents see government spending two quarters early. The actual-spending VAR's
shock has contemporaneous correlation `-0.01` with the true current shock and
correlation `0.4` with the true shock two quarters earlier; the news-VAR shock
has correlation `0.97` with the true shock. These are illustrative model
diagnostics from the working paper, not final-paper empirical estimates or a
calibration for this project.

## Defense News Measure

The richer narrative series measures the change in the expected present
discounted value of future defense spending caused by foreign political events,
scaled by lagged nominal GDP. Contemporaneous business and newspaper reporting
is the principal source; official documents enter when public reporting is
ambiguous. The contemporaneous three-year Treasury rate discounts forecasts.
The construction contains judgment and incomplete forecasts, so it is a measured
news proxy, not an oracle.

For current plus four lags of defense news, Table III reports:

| Spending target and sample | R-squared | F | Marginal F |
| --- | ---: | ---: | ---: |
| defense, 1939Q1--2008Q4 | `0.419` | `38.90` | `11.86` |
| defense, 1947Q1--2008Q4 | `0.551` | `58.41` | `22.50` |
| defense, 1955Q1--2008Q4 | `0.082` | `3.66` | `2.01` |
| total government, 1939Q1--2008Q4 | `0.410` | `37.58` | `11.88` |
| total government, 1955Q1--2008Q4 | `0.037` | `1.60` | `0.387` |

The defense-news route is therefore informative only when WWII or Korea supplies
large variation. Post-1955 defense-news estimates are weak-instrument evidence
and cannot support a later-period industry question.

The post-1968 SPF forecast-error series is a different object: actual real
spending growth minus the forecast made in the preceding quarter. Table IV
reports `R^2=0.596`, F `233.2`, and marginal F `201.92`. It is highly relevant,
but its government-spending response is temporary and overshoots below normal;
it cannot be pooled with the persistent defense-news experiment merely because
both are called fiscal shocks.

## Responses And Multiplier Boundaries

In the full 1939--2008 defense-news VAR, government spending and GDP peak six
quarters after news. Hours rise; nondurable consumption, consumer durables,
residential investment, and nonresidential investment fall; services consumption
rises. The manufacturing product wage initially falls and then rises but is not
significantly different from zero. The peak and integral multipliers are about
`1.1` and `1.2`.

Excluding WWII lowers the estimates to about `0.6--0.8`; the manufacturing
product wage then falls significantly. A 1939--1949 trivariate near-zero-rate
sample gives about `0.7`, compared with about one over 1939--2008. This is no
evidence of a larger multiplier near zero in that historical comparison, but it
is not a clean modern ZLB state experiment.

The SPF shock gives a peak multiplier near `0.8` and a negative integral
multiplier. Multiplier differences track shock persistence as well as timing.
The final article's headline range is `0.6--1.2`, not the working paper's
`0.6--1.1`. The source also warns that military buildups raised distortionary
taxes and that these estimates need not apply to productive infrastructure.

## Measurement-Error Appendix

Appendix II perturbs the narrative measure with up to one-quarter mistiming and
random magnitude error. The printed equation specifies
`phi ~ U(0.9,1.1)`, while the prose says up to 20 percent and
`phi ~ U(0.8,1.2)`. This is a source inconsistency. Five hundred perturbation
replications produce tight response bands and a multiplier standard error of
`0.0071` around the appendix normalization. That exercise tests only the stated
local perturbations; it does not cover omitted news, endogenous narrative
judgment, alternative shock persistence, or weak postwar relevance.

## Static Code And Data Audit

The author page exposes a summary workbook, current CSV, and three Stata files.
Static inspection confirms four-lag, quadratic-trend VARs and the three shock
orderings. `varpdv.do` uses a six-variable rotating system; `varspf.do` records
a 2018 typo correction. The author page says `govdat3908.csv` was updated in
2013 to renormalize the GDP deflator. The files are strong implementation
witnesses, but their current state is not automatically the exact 2011 vintage.
Nothing was executed.

## Mapping To The Industry-DSGE Mission

Ramey closes the question left open by Nekarda--Ramey's contemporaneous aggregate
shifter: federal spending growth cannot generically be labeled surprise demand.
The final NR article partially responds by including one-year-ahead spending in
its annual industry regressions, but that is a predictive exposure lead, not a
narrative news shock or a separately identified anticipation horizon.

An industry fiscal candidate at L4 would need to combine rather than conflate:

1. a dated aggregate news innovation or forecast error;
2. a predetermined receiving-industry exposure;
3. dynamic output, hours, product wage, price, productivity, materials, and
   capital responses; and
4. inference appropriate to one common macro shock interacted with exposure.

This unit does not select that candidate. It raises its identification bar.

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| quarterly Cholesky spending innovation | standard VAR comparator | agents know spending before the econometric innovation | forecast and narrative Granger tests | rejected as generic news date |
| four military dates | Ramey--Shapiro narrative | few events; heterogeneous size and persistence | richer PDV series and date-delay falsification | timing witness, not full shock measure |
| PDV defense news divided by lagged GDP | final source | subjective forecasts and incomplete news | narrative appendix and perturbation exercise | measured news proxy |
| four lags plus quadratic trend | source VAR | long historical sample and war dynamics may need different specification | alternative samples/lag relevance | source specification only |
| 68% bootstrap bands in early figures | literature convention | overstates visual precision | final results also show 95% bands | explanatory display, not promotion criterion |
| military spending | source identification argument | financing and war production differ from civilian spending | state tax and productivity boundaries | external-validity restriction |
| post-1955 defense news | source subsample | weak relevance produces unstable responses | marginal F below one for total spending | vetoed for strong causal claims |
| current author CSV/code | author page | post-publication changes masquerade as exact replication | compare dates/comments and publication tables | static witness only |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| standard VAR shocks are late | passes forecast, narrative, and delayed-date tests | Granger evidence alone is not structural identification | size of timing error outside major events | require dated news in fiscal candidates | every VAR shock is invalid |
| defense news is relevant in big-war samples | passes conventional relevance | post-1955 branch fails | WWII/Korea external validity | keep sample-specific evidence | modern fiscal multiplier |
| multiplier range is `0.6--1.2` | reported across final samples/methods | financing, persistence, and spending type vary | measurement and historical regime | cite only with sample/shock | transferable multiplier prior |
| NR aggregate growth is not automatically a surprise | passes timing critique | NR still identifies relative exposure incidence | no aligned industry-news design | record L4 integration gap | NR reduced form is worthless |
| source unit complete for L2 | final article, appendices, working-paper simulation, and static author files inspected | no code execution or publication-vintage reproduction | exact numerical replication | proceed to finance unit | fiscal branch fully synthesized |

## Post-Reading Red Team

The strongest alternative explanation is that narrative dates capture a special
set of large military regimes whose financing, controls, production learning,
and persistence generate the sign differences, rather than timing alone. The
delayed-date falsification is the strongest answer because it changes timing
while holding the historical events fixed, but it still uses the same small event
set and VAR. The weakest evidence is the post-1955 defense-news branch.

The current conclusion would be weakened by a real-time information-set VAR
that dates the same events correctly and preserves VAR-style consumption/wage
signs, or by an aligned industry exposure design whose dynamic responses are
invariant to narrative versus realization timing. Until such evidence exists,
the defensible state is `fiscal_anticipation_material_industry_alignment_open`.

