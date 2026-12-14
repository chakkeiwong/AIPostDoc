# Berger, Dew-Becker, And Giglio (2017/2020): L4 Deepening Technical Reading

Date: 2026-07-17

Status: `L4_UNCERTAINTY_IDENTIFICATION_UNIT_TECHNICALLY_READ_WORKING_PAPER_FINAL_VERSION_AND_CODE_BLOCKED`

## Identity And Role

- David Berger, Ian Dew-Becker, and Stefano Giglio, *Uncertainty Shocks as
  Second-Moment News Shocks*.
- Final publication: *Review of Economic Studies* 87(1), 40--76, DOI
  `10.1093/restud/rdz010`.
- Technically read source: NBER Working Paper 23796, September 2017, 63 pages,
  DOI `10.3386/w23796`.
- Local PDF:
  `02_citation_closure/source_papers/berger_dew_becker_giglio_2017_second_moment_news_nber_w23796.pdf`.
- SHA-256:
  `5f58bc61b3a932453c7e7d5cd20e036facdd434aa77860d1d7d3ddbc0d4586d5`.

This source is a decision-changing identification unit for the uncertainty
candidate. It does not study industries or production networks. Its role is to
test whether a contraction following high volatility can be attributed to news
about future variance rather than to the contemporaneous realization of a
large shock.

## Evidence Contract

The paper asks whether a pure increase in expected future stock-market
volatility contracts the real economy after current realized volatility is
held fixed. Its exact comparator is a current realized-volatility innovation
scaled to have the same cumulative effect on future volatility as the
second-moment news shock.

The promotion-relevant evidence for this literature program is whether the
paper supplies a credible discriminator between realized volatility and
forward-looking uncertainty. The main veto is that this aggregate stock-market
design cannot be transferred mechanically to a NAICS industry residual. It
also does not directly separate first-moment cash-flow or productivity news
from second-moment news.

## Statistical Object And Identification

Let `s_t` be the log total-return stock index and `r_t=s_t-s_{t-1}`. Under
approximately unpredictable high-frequency returns, source equations (1)--(2)
write conditional variance as expected cumulative future squared returns:

```text
Var_t[s_{t+n}] approximately equals E_t sum_{j=1}^{n-1} r_{t+j}^2.
```

Monthly realized volatility is the sum of daily squared returns in source
equation (3):

```text
RV_t = sum_{days in t} r_i^2.
```

The VAR contains realized volatility, option-implied volatility, the federal
funds rate, industrial production, and employment, with four lags in the
benchmark specification. The second-moment news shock is the innovation to
expected cumulative future realized volatility over 24 months that is
orthogonal to the current innovation in realized volatility. Realized
volatility is therefore ordered first; expected-volatility news moves second.

The two reported impulse responses are normalized to have equal cumulative
effects on expected realized volatility over months 2--24. Their difference is
not a generic high-versus-low volatility comparison. It isolates a current
realized-volatility component holding the future-volatility path fixed.

The required timing restriction is that the structural uncertainty shock has
approximately zero contemporaneous correlation with realized volatility. The
authors validate this mapping in simulations of three models:

- Basu--Bundick New Keynesian precautionary saving;
- Bloom et al. lumpy-adjustment RBC;
- the paper's left-skewed RBC model.

The correlations between the VAR-identified and true uncertainty innovations
are reported as `0.94`, `0.94`, and `0.91`. The contemporaneous correlations of
the true uncertainty innovations with realized volatility are `-0.01`,
`-0.10`, and `0.00`. These are model-validation exercises for the identification
scheme, not evidence that the empirical shock is a uniquely primitive object.

## Data And Forecasting Evidence

The monthly real outcomes are manufacturing industrial production and total
private nonfarm employment/hours. Daily S&P 500 returns come from CRSP.
Option-implied volatilities at one- to six-month horizons are constructed from
CME S&P 500 options, with the main sample beginning in 1983 and ending in 2014.
The option measure is close to the VIX but includes risk premia and measurement
error.

One-month option-implied volatility has substantially more incremental power
for six-month future realized volatility than current realized volatility. The
benchmark restrictions exclude macro lags from the volatility equations; a
chi-squared test reports `p=0.61`. Those restrictions reduce overfitting and
make the benchmark uncertainty shock the option-implied-volatility innovation
orthogonalized to realized volatility.

## Main Empirical Result

The realized-volatility innovation is followed by statistically and
economically significant declines in employment and industrial production. It
falls by half within about two months and by three quarters within about five
months.

The second-moment news shock significantly predicts high future realized
volatility, but its employment and industrial-production responses remain near
zero and are not statistically significant in the benchmark. The difference
between the two responses is statistically significant for employment and
weaker for industrial production.

The benchmark forecast-error variance decomposition attributes about 65
percent of uncertainty variation to the realized-volatility innovation and 35
percent to the second-moment news shock. At two years, the former accounts for
point estimates of about 25 percent of employment variance and 10 percent of
industrial-production variance, while the news shock accounts for two percent
or less. These are source estimates with wide intervals, not replicated
rankings.

In the unrestricted high-dimensional VAR, the point estimate still does not
show a contraction after uncertainty news, but power falls enough that the two
responses cannot be distinguished. The source's conservative conclusion is
therefore that realized volatility and uncertainty must be separated; the
stronger near-zero uncertainty effect depends on economically restricted or
regularized specifications.

## Risk-Premium Evidence

The source compares insurance against realized variance with insurance against
news about more distant variance. A one-month S&P 500 variance swap has a
reported annualized Sharpe ratio of approximately `-1.4` over 1996--2014,
consistent with investors paying a large premium for realized-volatility
protection. Holding-period Sharpe ratios for variance forwards beyond two
months are near zero and sometimes positive. The 1983--2013 average forward
curve likewise becomes much flatter beyond the near maturities.

This evidence is consistent with realized volatility occurring in high
marginal-utility states while news about more distant volatility is not priced
the same way. It is not an industry-level causal design and depends on traded
equity/index option markets.

## Structural Interpretation

The paper's deliberately stylized monthly RBC model includes capital,
quadratic aggregate investment adjustment, Epstein--Zin preferences, external
habit, stochastic volatility, and rare downward productivity/capital jumps.
Its key alternative explanation is left skewness: large realized shocks tend
to be negative, so squared innovations and activity are negatively correlated
even when news about future variance is not contractionary.

The model can qualitatively reproduce the VAR distinction and the variance-risk
premium term structure. It is not a production-network or industry model, and
it is not offered as a tight quantitative account of the economy.

## Relation To Cacciatore--Candian

This paper strengthens one boundary and leaves another open.

It strengthens the boundary because a rise in observed or implied volatility
cannot be interpreted as a contractionary uncertainty shock without separating
current realized volatility from news about future variance. Cacciatore--
Candian controls for realized volatility when constructing its industry
residual, which moves in the right direction, but it does not implement the
Berger et al. news-shock rotation or an equal-future-volatility comparator.

It leaves the first-moment-news problem open. Berger et al. separates a second-
moment news innovation from the contemporaneous realization of volatility. It
does not directly purge industry expected cash-flow, demand, productivity,
financing, merger, or regulatory news. Cacciatore--Candian's residual can still
contain those objects even after realized-volatility controls.

The two treatments are also different in scale and population: aggregate S&P
500 index variance versus residualized four-digit industry option volatility
among long-lived public issuers. Berger et al.'s aggregate null cannot be
transferred into a claim that industry uncertainty has no effect.

## L4 Consequence

Candidate 3 cannot proceed from the premise that an option-implied-volatility
innovation is already an identified uncertainty shock. Before comparing
inaction with precautionary pricing, it needs an empirical treatment ladder:

1. current realized volatility or large-shock realization;
2. news about expected future variance orthogonal to the current realization;
3. residual industry option volatility after aggregate and network controls;
4. explicit first-moment demand, cash-flow, productivity, and financial-news
   controls where feasible.

If the pause--rebound or reallocation pattern appears only for current realized
volatility, the proposed uncertainty mechanism is wrong relative to that
claim. If it survives for second-moment news but cannot be separated from
first-moment industry news, the mechanism remains unidentified. Berger et al.
therefore raises the identification burden and lowers Candidate 3 feasibility;
it does not by itself eliminate an industry-specific uncertainty question.

## Code, Version, And Access Boundary

The final Review of Economic Studies PDF route returned 403 in trusted access,
and the checked journal page exposed no usable public replication link. An
exact-title GitHub repository search returned no repository. The technically
read authority is the September 2017 NBER working paper. No VAR, bootstrap,
option calculation, model simulation, or risk-premium calculation was executed.

## Technical Verdict

`VOLATILITY_REALIZATION_IS_NOT_UNCERTAINTY_NEWS_CANDIDATE_3_IDENTIFICATION_BURDEN_INCREASED`

## Nonclaims

This unit does not establish that all uncertainty is harmless, that the
Cacciatore--Candian residual is invalid, that first-moment news has been purged,
that industry uncertainty has zero effects, that the published final version
is equation-identical to the working paper, or that an uncertainty question or
benchmark has been selected.
