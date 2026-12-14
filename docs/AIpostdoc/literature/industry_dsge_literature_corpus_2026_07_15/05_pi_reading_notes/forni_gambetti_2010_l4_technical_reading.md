# Forni--Gambetti (2010) PI Technical Reading

Date: 2026-07-17

Status: `L4_CANDIDATE_CHANGING_TECHNICAL_UNIT_COMPLETE_WORKING_PAPER_ONLY_NO_CODE_NO_EXECUTION`

## Research Question And Evidence Contract

Question: can a large macroeconomic information set recover fiscal news that is
nonfundamental for standard small VARs, and does that solve Candidate 2's
procurement information-timing problem?

Baseline: Ramey's dated narrative and forecast tests, Leeper--Walker--Yang's
structural-news/Wold-innovation distinction, Fisher--Peters' market proxy,
Ben Zeev--Pappa's maximum-FEVD rotation, and the official administrative clock.
The pass criterion is an exact account of the factor representation, rank and
identification assumptions, empirical defaults, independent diagnostics, and
industry/event transfer boundary.

Promotion veto: more observables can reduce information deficiency only under
the factor/pervasiveness/idiosyncratic-noise assumptions. It cannot by itself
identify the first information date, distinguish public from private news, or
exclude non-fiscal rotations that satisfy the delayed sign pattern.

Continuation veto: corrupted source identity or no tractable technical source.
Neither fired for the 2010 paper. A later BSE download is misbound and was
rejected; the verified May 2010 PDF remains the technical source.

Not concluded: that every standard fiscal VAR is invalid; that the factor shock
is structural government-spending news; that failure of one SPF Granger test
proves surprise; that positive output/prices independently validate the shock;
that the 2015 listing is text-equivalent; that the method dates procurement or
identifies industry responses; or that code or results have been reproduced.

## Identity, Version, And Reading Coverage

The technically read source is Mario Forni and Luca Gambetti, "Fiscal Foresight
and the Effects of Government Spending," UFAE and IAE Working Paper 851.10,
May 6, 2010, also registered as CEPR DP 7840 and RECent WP 049. Sections 1--5,
equations (1)--(12), footnotes, Tables 1--4, Figures 1--4, the full 106-series
appendix, and references were inspected.

A linked 2015 BSE WP 460 record has the same title/authors/abstract, but its
current file route returns an unrelated 2024 paper. No verified journal
successor was found. DOI `10.1111/obes.12036` is a different near-title paper by
Fragetta and Gasteiger. Technical claims below are bounded to the 2010 source.

## Claimed Target And Computed Objects

The paper's starting common-component representation is

\[
x_{it}=\chi_{it}+\xi_{it}, \qquad
\chi_{it}=a_i f_t, \qquad
f_t=N(L)u_t,
\]

where (u_t) contains (q) orthonormal common shocks, (f_t) contains (r>q)
static factors, and the idiosyncratic components are weakly correlated across
series. Assuming (N(z)) has column rank (q) everywhere, the factors have the
singular VAR representation

\[
D(L)f_t=e_t=Ru_t.
\]

The paper estimates factors by principal components, fits a VAR to them, keeps
the leading residual eigenvectors, and constructs

\[
\widehat C_n(L)
=\widehat A_n\widehat D(L)^{-1}\widehat S.
\]

This nonstructural impulse-response matrix is identified only up to an
orthogonal rotation. A fiscal column is set-identified by drawing a unit vector
(H_1) and retaining it when responses at six months are positive for government
spending, GDP and industrial production, CPI and the GDP deflator, the prime
rate, the primary deficit, and tax receipts.

The claimed target is a government-spending shock observed by agents despite
fiscal foresight. The computed empirical object is an average over admissible
rotations of the estimated common-component factor innovations under those
delayed sign inequalities. Equality is `unsupported`: the restrictions define a
set and do not uniquely exclude monetary, tax-policy-mix, broad demand,
geopolitical, or other innovations producing the same six-month signs.

## Fundamentalness Argument And Conditionality

For a square moving-average system, a structural shock is fundamental only if
the determinant has no zero inside the unit circle. For a tall system, loss of
rank requires all relevant square minors to vanish at the same point and is
generic only on a thin parameter set. In the Leeper--Walker--Yang two-shock,
three-variable example, every two-variable subsystem is nonfundamental under a
two-period implementation delay while the full tall system is zeroless.

This derivation is correct under its stated rational-system and rank
conditions. It establishes why a richer observable system can contain enough
information even when a selected square subsystem does not. It does not prove
that the empirical 106-series panel spans agents' information. Empirical
recovery additionally requires pervasive common loadings, stable finite-factor
dynamics, idiosyncratic errors weak enough to average out, adequate current and
lagged observables, and the correct factor/shock counts.

The source estimates roots for several square subsystems of its factor impulse-
response matrix. For common four- and six-variable fiscal VAR sets, root
distributions are mostly inside the unit circle; stock prices and new orders/
interest rates are more favorable. This is evidence conditional on the fitted
factor model, not a model-free theorem that every VAR specification or
identification scheme fails.

## Data, Defaults, And Assumption Audit

The source uses 106 quarterly U.S. series over 1959Q1--2007Q4: national
accounts, fiscal variables, industrial production, labor, prices, financial
markets, surveys, leading indicators, money, credit, and rates. Series are
transformed for stationarity. The appendix has two reconstruction defects: the
legend assigns code 5 to both first and second log differences, and fiscal
series 102--106 lack complete FRED mnemonics. No vintage date is supplied.

The benchmark uses 13 static factors from Bai--Ng ICp2, three factor-VAR lags,
and six dynamic shocks. The shock count is not uniquely selected: checked
criteria imply three through six. The source chooses six from the Onatski test
and inspects four as a robustness arm. Several Bai--Ng penalty constants are
said to work well in unreported simulations. Three lags are fixed, not
criterion-selected in the text. These are hypotheses, not reviewed defaults.

The block bootstrap uses non-overlapping blocks of 19 quarters. The text does
not justify 19 beyond the need to preserve lagged covariance. It caps retained
rotations at ten per bootstrap sample to prevent one resample from dominating.
For the original sample, 350 of 20,000 rotation draws are admissible and their
shock series are averaged. For uncertainty, 300 artificial samples and 1,000
rotations per sample yield 1,029 retained response sets; the reported bands are
the 16th and 84th percentiles. These combine resampling and an imposed uniform
distribution over admissible rotations. They do not turn set identification
into a uniquely identified shock or a conventional posterior without further
prior/likelihood justification.

## Empirical Evidence And Identification Leakage

The estimated aggregate spending path rises gradually and peaks after two
years, while consumption peaks on impact and output/investment within one or
two quarters. Conditional on the source's rotation, this pattern is consistent
with anticipation. It does not identify an announcement date or show that the
factor innovation equals information observed by procurement recipients.

The reported impact multiplier is 1.7, peaks at 2.2 after three quarters, and
approaches 0.6 in the long run. Consumption and investment rise in the short
run. Positive GDP, industrial production, prices, spending, deficit, taxes, and
the prime rate at six months cannot independently validate the shock because
those signs are identifying restrictions. Consumption and investment were not
restricted and are more informative conditional outcomes, but they remain
rotation- and model-dependent source evidence. No result was reproduced.

The estimated shock is regressed on four own lags and four lags of the Survey of
Professional Forecasters spending forecast. The reported joint F-statistic on
forecast lags is 1.862 and the null is not rejected. This says the chosen SPF
series adds no detected lagged predictive content in that regression. It does
not establish equality with structural surprise: power, generated-shock
uncertainty, other forecasts, markets, political information, and real-time
vintages remain unchecked.

## Robustness And Reconstruction Limits

The paper reports similar consumption/investment responses under 10, 13, and 16
static factors; four or six shocks; alternative interest rates; federal versus
total spending; no rate restriction; two rather than three lags; restrictions
at later quarters; alternative nominal transformations; and a second factor
estimator. These checks reduce sensitivity to the inspected choices. They do
not test real-time vintage stability, alternative admissible-rotation summaries,
external event validation, direct-channel exclusion, industry mapping, or
multiple latent fiscal shocks.

Exact reproduction is currently blocked. The paper exposes no data/code
package on checked official and author routes. The current later-version link
is misbound, the FRED vintage is unspecified, five fiscal mnemonics are
incomplete, and the transformation legend is ambiguous. Public reconstruction
may be possible, but it would create a new measured object unless those gaps
are resolved and is outside the no-build gate.

## Industry And Event-Time Transfer Boundary

The method is aggregate. Although the panel contains several industrial-
production and labor series, sector-specific movements are explicitly examples
of idiosyncratic components that the cross-sectional averaging step suppresses.
The retained shock is quarterly and has no contract identifier, recipient,
supplier/customer exposure, solicitation, award, obligation, delivery, payment,
or public-availability timestamp.

For Candidate 2, the method is useful in three narrow roles:

1. test whether a dated event design leaves predictable common macro variation;
2. compare a compact VAR with a richer factor information span; and
3. provide an aggregate latent-shock sensitivity arm whose rotation and factor
   assumptions remain explicit.

It is not the event treatment, an external instrument, or proof of the first
industry information date. A defensible Candidate 2 design must keep four
objects separate: administrative events date public/legal states; market,
forecast, media, and bidder proxies test information beyond those histories;
MFEV chooses a predictive rotation within a finite VAR; and Forni--Gambetti
changes the common macro observable span before applying sign restrictions.

## Consequence For Candidate 2

The information-method tree is now role-complete enough for an L4 decision.
None of its four arms solves the full problem:

- events are interpretable clocks but may be late or incomplete;
- proxies can reveal distributed expectations but retain timing and direct
  channels;
- MFEV finds a stable predictor but uses future-spending FEVD as its objective;
- the factor method broadens information but imposes common-component and sign-
  restriction structure and erases rather than models much industry-specific
  variation.

Candidate 2 survives only as a triangulation question: whether opportunity,
award/action, obligation modification, and constructed outflow generate
distinct industry pre-response and response paths after explicit rich-
information and direct-channel tests. It should not promise recovery of the
first private signal or a uniquely structural news shock. Its feasibility
remains moderate-to-low because historical visibility, action classification,
network exposure, and exact fulfillment/payment data remain incomplete.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| retain large-factor shock as aggregate information-sufficiency comparator and close the prioritized Candidate 2 method tree | pass: factor/rank argument, sign set, defaults, data, root diagnostics, and transfer boundary are technically inspectable | promotion veto active: factor spanning and fiscal exclusion unsupported; outcome signs partly imposed; no event/industry clock | whether a common rich-information residual adds anything after archived event histories and date-available proxies | compare all three candidate trees under common L4 criteria; no more generic fiscal-news method search unless a named gap changes the decision | structural fiscal shock, first information date, causal multiplier, industry response, code fidelity, or research-question selection |

## Post-Run Red Team

Strongest alternative explanation: the retained rotation is a broad common
demand/policy factor chosen to have fiscal-looking signs at six months; the
factor model's apparent information advantage comes partly from imposing a
low-rank common structure and classifying sector-specific variation as noise.

What would overturn the narrow verdict: a real-time-vintage factor design with
external dated-event validation, strong direct-channel exclusions, stable
rotation-set inference, and an explicit contract-to-industry bridge could make
the method more than an aggregate sensitivity arm.

Weakest evidence: only the 2010 paper is technically available; the later
listing is misbound, no code/data package was found, key FRED reconstruction
fields are incomplete, and all numerical findings remain unreproduced.

