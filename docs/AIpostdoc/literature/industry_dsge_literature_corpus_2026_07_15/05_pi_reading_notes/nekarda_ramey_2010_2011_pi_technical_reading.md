# Nekarda And Ramey (2010/2011) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_FINAL_ARTICLE_APPENDIX_AND_STATIC_REPLICATION_AUDIT_NO_EXECUTION`

## Source Identity And Reading Boundary

The primary source is Christopher J. Nekarda and Valerie A. Ramey (2011),
*Industry Evidence on the Effects of Government Spending*, *American Economic
Journal: Macroeconomics* 3(1), 36--59, DOI `10.1257/mac.3.1.36`. The
author-hosted final PDF has SHA-256
`197640e674e93be30502e8ddc0ccdf94582fcf9da9234e887a4a569ec3e1c56a`.
The complete final article was technically read.

The February 2010 NBER working paper, SHA-256
`00c0be7d59a35b1bb6dd54c3e6c908c6bbcc0c0da52d58404a16774d2a6388fc`,
was read earlier and now serves as a version-delta witness. The official AEA web
appendix and concordance archive were also inspected. The final paper supersedes
several working-paper quantities: it uses 274 industries and 1960--2005 data,
adds lag/current/one-year-ahead exposure dynamics, implements marginal-wage
markup measures, and reports different final coefficients.

Two author-hosted packages were captured and statically inspected:

- `AEJMacro-2010-0019-data.zip`, 3,006,998 bytes, SHA-256
  `babbb333a4873636d44830718a66a578781349e4e67e5ba1c898781c8ffae029`;
- `govindustry_data_construction.zip`, 96,178,092 bytes, SHA-256
  `a69edc1374b3f4617f7312ce1121c8ece31138e0d19c5641646c52a5abc1e978`.

The first contains the exact submitted estimation dataset, `govind.do`, the
marginal-wage program, and supporting data. Its readme states that `govind.do`
produces all paper results using Stata-SE 11.1. The construction archive contains
circa-2010 raw and intermediate BEA/NBER-CES data and programs; its 2021 readme
warns that those public data have since been revised. No program, regression,
data transformation, or archive-internal executable was run.

## Evidence Contract And Answer

The question is:

> What happens to a manufacturing industry's relative output, hours, product
> wage, price, productivity, inputs, and markup when fixed government-demand
> exposure makes aggregate federal-purchases growth more consequential for it?

The comparator is a within-industry, within-year exposure design. The shifter is
a fixed government-shipment share times aggregate real federal-purchases growth,
not realized procurement and not a narrative fiscal-news shock. The primary
criterion is the joint response pattern, with three vetoes: year effects remove
the aggregate response; a large conventional F statistic does not establish
exclusion; and contemporaneous spending growth is not automatically agents' news.

The final source supports a narrow but useful pattern:

- more-exposed manufacturing industries expand relative real output, production-
  worker employment, hours, materials, and eventually capital;
- relative nominal wages change little, relative output prices rise slightly,
  and relative real product wages therefore fall slightly;
- relative labor productivity falls slightly, while multiple other inputs move;
- average-wage, marginal-wage, and price-cost-margin specifications show no
  economically important countercyclical markup; and
- utilization-controlled returns-to-scale estimates are consistent with one.

This is relative receiving-industry incidence. It does not estimate an aggregate
multiplier, an unexposed-industry response, a general-equilibrium spillover, a
quarterly surprise response, or a complete DSGE mechanism.

## Theory And Observable Contract

The final article begins with

```text
Y_it = A_it F(H_it,Z_it) - Phi_i,                         [eq. (1)]
A_it F_H(H_it,Z_it) = Mu_it (W_it/P_it).                 [eq. (2)]
```

`Z_it` contains other inputs and `W_it/P_it` is the industry product wage. The
textbook competitive case has no fixed cost and a constant unit markup; the
source's textbook New Keynesian comparator uses fixed costs and a demand-driven
markup decline. Relative nominal wages depend separately on overtime premia,
labor mobility, search/reallocation costs, and worker composition.

The measured wage is production-worker payroll divided by hours and the
shipments deflator. It is not a CPI-deflated consumption wage. The marginal
markup additionally corrects average wages for overtime premia using two-digit
CES hours data. Thus a DSGE can match an aggregate consumption wage and fail the
industry product-wage target.

Real gross output is shipments plus inventory adjustment. Production-worker
hours are primary; nonproduction-worker hours are imputed for total-input
calculations. Payroll is adjusted for benefits in input shares. The sample is
historical SIC manufacturing, not services or a current NAICS universe.

## Direct, Indirect, And Fixed Exposure

At each benchmark IO year, direct and indirect federal demand are

```text
G_tilde^d_it = S_tilde^IO_igt,
G_tilde^n_it = sum_j G_tilde^d_jt r_ijt,
G_tilde_it   = G_tilde^d_it + G_tilde^n_it.              [eqs. (3)-(5)]
```

The final instrument is

```text
Delta g_it = theta_bar_i Delta log G_t,
theta_it   = G_it/S_it,                                  [eqs. (7)-(8)]
```

where `theta_bar_i` averages the 1963, 1967, 1972, 1977, 1982,
1987, and 1992 IO shares. Holding exposure fixed removes time variation in the
industry share that can reflect computing or weapons technology. It does not
prove exogeneity: the full-sample mean uses future benchmark shares for early
outcomes and can proxy persistent defense-industry differences.

Final Table 2 supplies useful internal comparators. Perotti's realized five-year
procurement measure predicts both real output `1.294 (0.122)` and productivity
`0.196 (0.069)`. Purging time-varying shares leaves output relevance but removes
the positive productivity association. The final annual average-share shifter
predicts real output `1.475 (0.115)` and productivity `-0.130 (0.087)` over
1960--2005; using only the 1963 share gives `1.776 (0.139)` and
`-0.156 (0.104)`. This is supportive diagnostic evidence, not proof of exclusion.

## Final Dynamic Reduced Forms

The final specification is

```text
Delta z_it = alpha_i + alpha_t + rho Delta z_i,t-1
           + kappa_1 Delta g_i,t-1
           + kappa_2 Delta g_it
           + kappa_3 Delta g_i,t+1 + epsilon_it.          [eq. (9)]
```

The one-year-ahead shifter is intended to admit anticipation because firms may
adjust after contracts are awarded but before federal payments occur. It is not
a narrative news innovation: the same aggregate spending series is shifted in
calendar time.

For real gross output, the joint specification gives lag/current/lead coefficients
`0.290 (0.238)`, `1.288 (0.314)`, and `1.250 (0.249)`. For production-worker
hours they are `0.460 (0.197)`, `1.403 (0.249)`, and `1.039 (0.203)`. Employment
accounts for most of the hours response; average hours respond mainly to the
lead, `0.177 (0.073)`.

The single-timing regressions are clearer for wages and productivity:

| Outcome | Relevant exposure coefficient | Standard error |
| --- | ---: | ---: |
| real product wage on lagged exposure | `-0.217` | `0.105` |
| nominal wage on lagged exposure | `-0.032` | `0.065` |
| output price on lagged exposure | `0.182` | `0.082` |
| labor productivity on lagged exposure | `-0.286` | `0.129` |

The joint versions are less precise. The result is a small joint sign pattern,
not a precise structural elasticity or a dynamic quarterly industry IRF.

Other inputs have different timing. In the joint specification, nonproduction
employment responds at all three dates; capital responds mainly to lagged demand
`0.378 (0.080)` and is persistent; materials respond most to current and future
demand; energy responds positively to lagged and future demand. Labor-only
production is therefore directly inconsistent with the measured response bundle.

## Markups And Returns To Scale

The source uses three markup measures. For the average-wage measure,

```text
Delta mu^A_it = Delta(y_it-h^p_it) - Delta(w_it-p_it).    [eq. (10)]
```

Equation (11) replaces the average with the overtime-adjusted marginal wage;
equation (12) uses a price-cost margin. Table 8 instruments output growth with
the fixed-exposure shifters. The contemporaneous coefficients are near zero:
`-0.008 (0.053)` for average markup, `0.001 (0.053)` for marginal markup, and
`-0.021 (0.030)` for the price-cost margin. Dynamic coefficients sometimes have
opposite signs across lags and roughly offset. This rejects a large markup decline
in this design, not every New Keynesian transmission mechanism or exact markup
movement.

Returns to scale satisfy

```text
Delta y_it = alpha_i + alpha_t + gamma Delta x_it + Delta a_it,  [eq. (14)]
Delta x_it = s_k Delta k_it + s_h Delta h_it
           + s_m Delta m_it + s_e Delta e_it.                    [eq. (15)]
```

For all manufacturing, the basic IV estimate is `1.161 (0.049)`. Instrumenting
both inputs and average hours to control utilization gives `1.059 (0.102)`, no
longer different from one. The comparable durable estimate is `1.140 (0.099)`;
the nondurable first stage is only about one and its scale estimate is not
informative. Approximate constant returns is the defensible aggregate conclusion.

## Code Alignment And Inference Boundary

Static code inspection confirms the final exposure formulas, year and industry
fixed effects, lag/current/lead tables, marginal-wage construction, three markup
measures, and scale regressions. It also resolves the final sample at 274
industries and 1960--2005. The older 272-versus-274 and `0.038 (0.056)` with
three-star discrepancies belong to the working paper/web-appendix version, not
the final article's main tables.

The final scripts use `xtreg, fe` and `xtivreg, fe` without cluster or robust
options. The printed standard errors are therefore conventional model-based
panel standard errors. With one common aggregate shifter interacted with fixed
exposure, cross-industry and serial dependence remain a material inference risk.
Code alignment makes that concern concrete; it does not solve it.

## Mapping To The Industry-DSGE Mission

This source supplies the corpus's clearest detailed receiving-industry target:
relative output, employment, product wage, price, productivity, markups, and
multiple inputs. It distinguishes exposure from network propagation and product
wages from consumption wages.

Ramey (2011) raises the timing bar. The final lead term shows that industry
activity predicts future payments, but it cannot substitute for dating the
aggregate news when agents learn it. A future fiscal candidate would need an
aligned news-by-exposure dynamic design and common-shock-aware inference.

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| mean 1963--1992 exposure | final eq. (8) | future shares and persistent defense differences contaminate exposure | 1963-share comparator and leave-out/preperiod design | source baseline |
| aggregate real federal purchases | final design | anticipated or endogenous payments labeled shock | Ramey timing unit | shifter, not surprise |
| total federal demand | indirect requirements cannot separate defense | civilian and defense spending differ | spending-type sensitivity | source convenience |
| one-year lead | final anticipation adjustment | future realization is not news date | narrative/forecast alignment | predictive lead only |
| 274 SIC manufacturing industries | final article/code | historical population excludes services/current NAICS | state population in every claim | sample boundary |
| conventional FE standard errors | final code | common-shock dependence overstates precision | exposure-shock inference audit | material risk |
| marginal-wage correction | final appendix/code | overtime model may mismeasure marginal cost | compare three markup measures | reviewed source choice |
| utilization control via average hours | Basu-Fernald framework | weak joint instruments and imperfect proxy | first stages and alternative utilization data | sensitivity, not fact |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| exposed industries expand relative output/hours | strong final reduced forms | aggregate effects removed | common-shock inference and exposure exclusion | retain fiscal incidence target | multiplier or aggregate IRF |
| relative product wage/productivity fall slightly | source sign pattern passes, precision modest | product/consumption wage distinction | dynamic and inference robustness | retain joint target | universal fiscal wage sign |
| markup does not fall materially | three measures near zero | measurement and dynamics | exact structural markup | veto large textbook markup channel | markup invariance |
| approximate CRS defensible | utilization-controlled IV cannot reject one | weak nondurable/joint instruments | unobserved utilization | retain all-manufacturing boundary | precise sector scale |
| source unit complete for L2 | final article, appendix, and static replication/construction code inspected | no execution or replication | exact numerical reproduction | pair with Ramey timing evidence | fiscal question selected |

## Post-Reading Red Team

The strongest alternative explanation is that fixed high-exposure defense
manufacturers load on omitted durable-cycle, technology, concentration, or trend
differences. A second is that conventional standard errors overstate precision
under one common macro shifter. A third is that annual lead/current/lag terms mix
news, contracts, production scheduling, and payments.

Evidence that would overturn the present interpretation includes a predetermined
or leave-out exposure whose signs change; common-shock-aware inference that
removes the hours/output result; or a dated news interaction that reverses the
product-wage/markup pattern. The correct state is
`industry_exposure_incidence_supported_fiscal_news_alignment_open`.

