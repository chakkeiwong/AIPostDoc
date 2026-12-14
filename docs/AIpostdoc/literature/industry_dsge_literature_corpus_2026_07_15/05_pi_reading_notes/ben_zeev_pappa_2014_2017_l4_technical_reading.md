# Ben Zeev--Pappa (2014/2017) PI Technical Reading

Date: 2026-07-17

Status: `L4_CANDIDATE_CHANGING_TECHNICAL_UNIT_COMPLETE_SUBMITTED_MANUSCRIPT_FINAL_IDENTITY_ONLY_NO_CODE_NO_EXECUTION`

## Research Question And Evidence Contract

Question: can a maximum-forecast-error-variance rotation identify aggregate
defense-spending news that is missing from narrative and administrative event
histories, and does it solve Candidate 2's information-timing problem?

Baseline: Ramey's narrative news, Leeper--Walker--Yang's structural-versus-Wold
innovation distinction, Fisher--Peters' contractor-return proxy, and the
official procurement-clock ladder. The pass criterion is an exact account of
the rotation, what its constraints establish, what its validation is independent
of the selection objective, and whether it transfers to industry procurement.

Promotion veto: maximizing later defense-spending variance cannot itself prove
that the selected rotation is exogenous fiscal news. Zero impact on defense
spending distinguishes an anticipated from a contemporaneous spending movement,
but it does not exclude other innovations that forecast later defense spending.

Continuation veto: corrupted source identity or no tractable technical source.
Neither fired. Final identity is verified, while technical evidence is explicitly
bounded to the submitted manuscript.

Not concluded: that MFEV is invalid; that its empirical shock is structural
fiscal news; that it spans agents' information; that the reported multiplier is
causal; that its aggregate quarterly rotation dates procurement opportunities
or awards; that the 2017 final text is identical; or that code or results have
been reproduced.

## Identity, Version, And Reading Coverage

The final article is Nadav Ben Zeev and Evi Pappa, "Chronicle of a War
Foretold: The Macroeconomic Effects of Anticipated Defence Spending Shocks,"
*The Economic Journal* 127(603), 1568--1597, 2017, DOI
`10.1111/ecoj.12349`. Crossref controls final identity.

The complete technical source is the 49-page July 8, 2014 submitted manuscript
in the UAB repository. Sections 1--7, equations (1)--(29), Tables 1--4, Figures
1--15, footnotes, and references were inspected: data; MFEV rotation; empirical
responses and FEVD; additional-information projection; lag, horizon, and sample
robustness; Fisher--Peters and other-shock comparisons; full DSGE model;
parameterization and mechanism deletions; and the Monte Carlo exercise. There
is no separate appendix in the tractable source.

## Exact Computed Object

Let the reduced-form moving-average representation be

\[
y_t=B(L)u_t, \qquad u_t=A\varepsilon_t,
\]

and write any admissible impact matrix as (\widetilde A D), where
(\widetilde A\widetilde A'=\Sigma_u) and (D) is orthonormal. If (\gamma) is the
column of (D) defining the candidate news shock and defense spending is the
first variable, the manuscript chooses

\[
\gamma^*
=\arg\max_{\gamma}
  \sum_{h=0}^{H}\sum_{\tau=0}^{h}
  B_{1,\tau}\widetilde A\gamma\gamma'
  \widetilde A'B_{1,\tau}'
\]

subject to zero contemporaneous impact on defense spending and
(\gamma'\gamma=1). The manuscript expresses the zero-impact restriction through
its equations (7)--(8) after placing defense spending first. The benchmark uses
(H=20) quarters and four VAR lags.

The claimed target is an anticipated structural defense-spending shock. The
computed quantity is the unit-variance linear combination of current reduced-
form innovations that, among rotations satisfying zero current defense-spending
impact, maximizes later defense-spending forecast-error variance. These
quantities are equal only under additional uniqueness and exclusion conditions.
Equality is `unsupported` in the empirical U.S. application.

The zero-impact restriction has real content: the shock is not a current
defense-spending innovation. It does not establish why defense spending moves
later. Political, geopolitical, tax, monetary, technology, supply, risk, or
other demand innovations can satisfy zero current impact and predict future
defense spending. The rotation selects the best predictor in the observable
span; it does not prove that the selected predictor is the news observed by
agents or exogenous to industry outcomes.

## Data And Benchmark Defaults

The quarterly sample is 1947Q1--2008Q4. The benchmark VAR includes real per
capita defense spending; Ramey's narrative defense-news measure; output, hours,
consumption, and investment; the real manufacturing product wage; the
Barro--Redlick average marginal tax rate; the three-month Treasury bill rate;
and CPI inflation. Data are attributed to Ramey's website.

Four lags are explicitly a compromise, not a criterion-selected default:
Akaike favors six, Hannan--Quinn and Schwarz favor two, and a likelihood-ratio
test favors eight. The authors inspect three through six lags and truncation
horizons (H=10,20,30,40), reporting similar responses. This reduces fragility to
those checked choices but does not establish the four-lag or five-year horizon
as uniquely justified.

The benchmark also includes Ramey news to expand the information set and enable
comparison. Excluding it reportedly leaves the main MFEV response pattern
unchanged. Adding Fisher--Peters returns also leaves the pattern and yields a
positive contractor-return response. Given Fisher--Peters' full-sample
membership problem and direct channels, this is information overlap, not an
external validation.

## Empirical Findings And Circular Evidence

The MFEV and orthogonalized Ramey shocks have contemporaneous correlation 0.85
in the submitted manuscript. Following the MFEV shock, defense spending is zero
on impact by construction and peaks after seven quarters; output, consumption,
investment, and hours increase on impact. The reported three-quarter multiplier
is 4.27, versus 1.13 under the paper's Ramey comparator. These magnitudes are
submitted-manuscript evidence and were not reproduced.

The MFEV shock explains more future defense-spending variance than Ramey. That
comparison is not independent validation: maximizing defense-spending FEVD is
the MFEV selection objective. The paper's Table 1 also chooses, separately for
each variable, the horizon at which the point-estimate contribution difference
is maximal and then reports bootstrap tail proportions at that selected horizon.
Without a selection-adjusted simultaneous procedure, those p-values do not
support a general ranking across horizons. They remain descriptive/source-
reported evidence.

The projection of MFEV on Ramey leaves a residual that predicts later defense
spending and macro variables. This establishes incremental predictive content
relative to that narrative series. It does not establish the residual's
structural fiscal interpretation because the residual is itself selected to
forecast defense spending.

## Robustness And Exclusion Limits

The submitted manuscript reports similar qualitative responses across checked
lags and horizons, a World-War-II-extended sample, and a post-Korea sample. The
investment path changes in the extended sample. Excluding Ramey news and adding
Fisher--Peters returns leave the main response pattern.

Cross-correlations with published monetary, tax, oil, TFP-news, and uncertainty
series are below 0.19 in absolute value and insignificant over four leads/lags.
This is useful negative evidence against those particular measured series. It
is not proof that the MFEV shock is unmixed: the comparison shocks are themselves
estimated or residualized measures, the check is pairwise and low-dimensional,
and unmeasured political/geopolitical and defense-supply channels remain.

## DSGE Mechanism And Default Audit

The manuscript augments a representative New Keynesian structure with
optimizing and rule-of-thumb households, Calvo pricing, variable utilization,
capital adjustment costs, labor and capital taxes, debt feedback, and a Taylor
rule. Government spending follows

\[
g_t=\rho g_{t-1}+\varepsilon_{g,t-j}+\varepsilon_{g0,t},
\qquad
\varepsilon_{g,t}=\rho_g\varepsilon_{g,t-1}.
\]

The quantitative exercise sets (j=1), (\rho=0), and (\rho_g=0.85), so the model
validation uses one-quarter anticipation despite the empirical MFEV objective
spanning five years. The paper calls most parameters standard; material choices
include adjustment cost 15, Calvo non-reset probability 0.75, rule-of-thumb
share 0.3/approximately one-third, Taylor inflation coefficient 1.1, and
utilization-depreciation elasticity 1.40. They are calibration hypotheses, not
reviewed defaults for industry procurement.

The authors state that they tried combinations of mechanisms to bring the model
closer to the empirical responses. Sticky prices and rule-of-thumb consumers
generate the positive consumption response; utilization and adjustment costs
increase persistence. Alternative preferences, spending complementarity, and
weaker monetary response can also amplify results. This is mechanism
illustration and model fit, not unique structural selection. The model is
aggregate and contains no industries, input-output network, contract clock, or
procurement recipients.

## Monte Carlo: What It Does And Does Not Validate

The manuscript simulates 2,000 samples of 248 observations. The DGP contains
only an anticipated defense shock, an unanticipated defense shock, and eight
normal measurement errors. Both defense shocks have standard deviation 0.03;
measurement errors have 0.01. Applying MFEV to those data produces mean
correlation 0.84 with the true news shock and 2.5/97.5 percentiles
[0.78,0.88].

This supports a conditional statement: MFEV can recover the anticipated shock
when the DGP contains exactly the source's two defense shocks, short information
delay, favorable observables, and independent measurement errors. It does not
validate the empirical U.S. label under omitted structural predictors,
time-varying information flows, multiple defense-news horizons, or direct
political/geopolitical channels.

Table 4 has an internal reporting defect. Its notes describe a benchmark row
with a noisy narrative measure included and a second row with that measure
excluded, but the rendered table contains only one numerical row. The body text
describes only the 0.84 correlation. The missing comparison is `not checked` and
must not be inferred.

## Consequence For Candidate 2

MFEV adds a nonredundant aggregate information-set arm. It tests whether a
distributed predictive component of future defense spending is present after
requiring zero current-spending impact. It does not replace the administrative
event ladder and cannot locate solicitation, award, modification, delivery, or
payment information. Nor can it distinguish public from private information.

For Candidate 2, MFEV is defensible only as:

1. a robustness or latent-news factor alongside archived event histories;
2. a test of whether dated treatments omit a predictable future-spending
   component; and
3. a comparator whose stability is reported across horizons, observable sets,
   and rotations.

It is not a primary treatment or instrument without external narrative/event
validation, direct-channel exclusions, and a bridge from aggregate quarterly
defense spending to contract-level industry exposure. Forni--Gambetti remains
necessary because a large factor information set addresses observable-span
omission more directly than adding Ramey news to this ten-variable VAR.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| retain MFEV as aggregate latent-news comparator, not structural procurement treatment | pass: exact constrained rotation, sensitivity checks, and favorable-DGP recovery are technically inspectable | promotion veto active: FEVD validation circular, exclusion incomplete, industry/event bridge absent | whether large-information methods reduce nonfundamentalness without importing the same objective circularity | technically read Forni--Gambetti and then compare all Candidate 2 information arms | structural fiscal news, causal multiplier, first information date, or final-text/code fidelity |

## Post-Run Red Team

Strongest alternative explanation: MFEV selects a broad defense-demand factor
containing political, geopolitical, monetary/fiscal-policy, and private-sector
news because those innovations forecast later military spending and macro
activity.

What would overturn the narrow verdict: external event/narrative validation,
strong direct-channel falsification, recovery under richer DGPs with competing
predictors and heterogeneous delays, and an industry exposure bridge could
promote the method beyond a latent-news comparator.

Weakest evidence: technical claims rely on a 2014 submitted version, no public
code/package was found, the final text is inaccessible, and the Monte Carlo
table omits a row described in its notes.

