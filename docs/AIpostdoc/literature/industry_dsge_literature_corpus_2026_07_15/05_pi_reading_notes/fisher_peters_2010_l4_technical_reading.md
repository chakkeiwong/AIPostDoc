# Fisher--Peters (2010) PI Technical Reading

Date: 2026-07-17

Status: `L4_CANDIDATE_CHANGING_TECHNICAL_UNIT_COMPLETE_PEER_REVIEWED_REPOSITORY_VERSION_FINAL_METADATA_ONLY_NO_CODE_NO_EXECUTION`

## Research Question And Evidence Contract

Question: can defense-contractor stock returns recover information about future
government procurement that is missing from solicitation, award, obligation,
and constructed-outflow dates, and can that market information identify a
structural fiscal-news shock for Candidate 2?

Baseline: the official procurement-clock audit and Leeper--Walker--Yang's
distinction between agents' structural news and the econometrician's
finite-observable innovation. The pass criterion is a source-grounded account
of what Fisher--Peters actually constructs, what information it adds, and what
additional assumptions would be required to use the construction for industry
procurement timing.

Promotion veto: predictive content or forward-looking timing cannot by itself
promote the return series to an instrument or structural shock. Promotion is
vetoed if portfolio membership uses future information, if contractor returns
have uncontrolled direct channels to industry outcomes, or if the included VAR
does not span the relevant macro state.

Continuation veto: corrupted source identity or loss of a technical version
capable of resolving the method. Neither fired. The final main text is closed,
but final metadata plus a repository-labeled peer-reviewed version and an
official earlier working copy form an adequate, explicitly version-bounded
technical unit.

Not concluded: that contractor returns are useless; that the paper's shock is
invalid for every retrospective purpose; that the paper solves fiscal foresight
or procurement timing; that a recursively reconstructed portfolio would be a
valid instrument; that the reported multiplier is correct; or that any code,
data, VAR, response, or historical decomposition has been reproduced.

## Identity, Versions, And Reading Coverage

The final article is Jonas D. M. Fisher and Ryan Peters, "Using Stock Returns
to Identify Government Spending Shocks," *The Economic Journal* 120(544),
414--436, May 2010, DOI `10.1111/j.1468-0297.2010.02355.x`. Crossref and RePEc
control final identity and the final abstract's military-spending multiplier of
about 1.5 over five years. The final OUP PDF route returned an HTML challenge.

Technical reading uses the complete 34-page September 16, 2009 version in the
University of Pennsylvania repository. The repository marks it as the
peer-reviewed version of the final article. Sections 1--5, all footnotes,
Tables 1--2, and Figures 1--9 were inspected: portfolio construction; return
measurement; comparison to narrative news; forecasting; recursive
identification; sample and VAR specification; responses and multipliers;
historical and forecast-error decompositions; and comparisons with war-date
and government-spending innovations. There is no separate technical appendix.

The official 40-page Chicago Fed attachment contains a substantively earlier
August 24, 2009 copy plus working-paper-series pages. A line comparison reveals
one material empirical-text change. Both copies derive a military-spending
multiplier of 1.5. The August copy says the total-government-spending multiplier
is 0.6; the September peer-reviewed copy says it is also 1.5. Final metadata
confirms only the military 1.5 headline. The final total-spending number is
`not checked`.

## Economic Object And Portfolio Construction

The target is news about current and expected future U.S. military spending.
The measured object is a market-value-weighted return portfolio of firms that
ever appear among the three largest U.S. military prime contractors during
fiscal years 1958--2007, minus the value-weighted market return. Total returns
include capital gains and dividends. Monthly holding-period returns are
weighted using beginning-of-quarter market values and accumulated within the
quarter; the excess-return series is then accumulated through time and
normalized.

The authors manually compile annual top-100 contractor lists from Department
of Defense reports, DD350 forms, *Defense Magazine*, and subsidiary records.
They restrict to military SICs, exclude Tenneco through that restriction, and
manually exclude Boeing because its commercial-aircraft cycle reduces
predictive power for future government spending. Fourteen historical firms,
consolidated to five by later mergers, satisfy the ever-top-three rule.

Two distinctions are decisive.

First, the portfolio is not the contemporaneous top three. It includes a firm
at earlier dates because that firm becomes top-three at some point anywhere in
1958--2007. Returns before 1958 explicitly use the later full-sample list because
earlier rankings are unavailable. The baseline VAR begins later, but the same
ever-top-three selection rule remains defined using the full sample. Therefore
the series as reported is **wrong relative to a real-time-available information
measure claim**: an investor at date (t) cannot know a firm's future contractor
rank. It can still be studied as a retrospective ex-post index, but then its
selection must be treated as part of the identifying assumption, not as
time-(t) public information.

Second, the Top-3 portfolio is preferred because its sales correlate 0.92 with
military spending, versus 0.34 for the Fama--French Guns portfolio and 0.43 for
Guns+, and because its returns forecast spending somewhat better in the later
sample. Boeing is removed for the same predictive-fit reason. These are
relevance and measurement-fit arguments. They do not establish exclusion, and
they create a target-guided selection risk when the same construction is then
called a fiscal shock.

## Identification And Quantity Actually Computed

Let (a_t) denote accumulated Top-3 excess returns and let (s_t) collect the
included macro state variables. This notation is a faithful method restatement,
not a printed source equation. The paper estimates quarterly VARs for a vector
containing (s_t), military spending, the federal-funds rate, one outcome, and
(\log a_t), with the accumulated-return variable ordered **last**. The computed
shock is the recursive innovation

\[
 \widehat\varepsilon^{FP}_t
 =u_{a,t}-\operatorname{Proj}
   \!\left(u_{a,t}\mid u_{s,t},u_{g,t},u_{r,t},u_{y,t}\right),
\]

where the contemporaneous projection is implemented by the Cholesky ordering.
It is the unexpected component of the accumulated return after orthogonalizing
against the included macro innovations. It is not a direct spending forecast,
a narrative event, or an external instrument.

The authors state the required interpretation conditions unusually clearly:
the macro variables must represent the state of the economy; Top-3 production
technology/costs must evolve like the rest of the economy; Top-3 markups must
not behave differently; and Top-3 sales variation must be dominated by defense
spending. They regard the last condition as supported by sales co-movement but
the technology and markup conditions as questionable, using a linear trend to
address persistent differences.

The claimed target is an exogenous revision to current or future military
spending. The actually computed quantity is a recursive innovation to an ex-post
selected accumulated contractor-return index. Equality is **unsupported**.
Market subtraction and ordering last remove only the components linearly spanned
by the included contemporaneous macro innovations. They do not remove:

- contractor-specific technology, cost, or markup news;
- private-sector, foreign military, or space-program demand;
- risk-premium and discount-rate changes;
- capital-goods-cycle exposure;
- contract-winning, political, regulatory, and procurement-policy news that
  affect contractor values directly; or
- information absent from the small VAR state.

A trend is not an exclusion restriction. Sales co-movement is not proof that
the residual return innovation is fiscal demand. And Leeper--Walker--Yang's
information-set problem remains: ordering the return series last expands the
observable system, but does not prove that it spans what firms and investors
know.

## Accumulation, Persistence, And Specification

The authors accumulate excess returns because raw returns are noisy and obscure
low-frequency movements. The VAR uses the log accumulated level, normalized to
one in the initial period. This makes the shock depend on the entire past-return
path and its normalization, rather than on a raw one-period return surprise.

No formal unit-root, stationarity, or cointegration diagnostic appears in the
inspected peer-reviewed copy. The authors report qualitatively similar results
when variables enter in first differences, as well as with four or five rather
than six lags and with inflation and taxes included. That is useful robustness
evidence but does not establish that the level specification identifies the
same economic shock. Candidate 2 must predeclare whether it uses a return,
cumulative abnormal return over an event window, forecast revision, or
persistent valuation state; those are different treatments.

The baseline first left-hand-side observation is 1959Q1 and the last is 2007Q4;
six lags reach back to 1957Q3. A linear trend is included. Each outcome is added
to a compact VAR rather than all outcomes being jointly modeled. The paper uses
68 percent posterior probability bands. The later start excludes the Korean
War, which the authors justify by excess-profits taxation, the apparently
permanent spending shift, structural change in the U.S. economy, and the lack
of contemporaneous contractor lists.

## Findings And What They Do Not Establish

In the peer-reviewed repository version, a positive identified return shock is
followed by delayed hump-shaped increases in output, hours, and consumption.
Real wages fall initially and later rise. The military-spending five-year
multiplier is 1.5; final metadata confirms this headline. The identified shocks
explain less than 10 percent of the five-year forecast-error variance of output,
hours, and consumption.

The narrative and spending-innovation approaches give qualitatively similar
responses in the post-Korean-War sample. Extending the narrative sample to 1948
changes consumption and wage signs. This is evidence of sample sensitivity,
not proof that the three identifying assumptions recover the same structural
shock.

The source's plots show poor point-for-point correspondence between accumulated
returns and Ramey's narrative military-news series. The authors interpret the
difference as gradual and uncertain information revelation, while acknowledging
that returns may be a poor measure. Both interpretations remain viable. Large
return movements without subsequent spending can represent unrealized
expectations, measurement contamination, or both.

## Data And Code Feasibility

The construction requires CRSP, COMPUSTAT, Haver, historical DoD top-contractor
reports, DD350 records, private annual listings, subsidiary histories, and
manual reconstruction of missing years. No public replication package was found
on checked final-article, repository, Chicago Fed, exact-title repository, or
unauthenticated code routes. GitHub code search requires authentication. These
are route-specific findings, not proof of absence.

Nothing was executed. Rebuilding the exact historical portfolio is not a small
public-data preprocessing step. A modern Candidate 2 application could instead
define a recursive portfolio from time-stamped public award histories or a
predeclared industry taxonomy, but its equivalence to Fisher--Peters would be an
empirical question.

## Consequence For Candidate 2

Fisher--Peters supplies a genuine branch expansion: asset prices can contain
information about expected procurement before observed spending. It does not
close the timing problem. The candidate should now separate three objects:

1. administrative clocks such as opportunity, award, action, obligation, and
   constructed outflow;
2. market or forecast measures that may reveal distributed expectations; and
3. an identified structural procurement-news shock.

Object 2 can help test or bound object 1 without automatically becoming object
3. The minimum defensible market-information arm requires:

- recursive or otherwise date-(t)-available portfolio membership;
- a predeclared return transformation and event horizon;
- incremental predictive content beyond archived administrative histories;
- falsification against non-procurement contractor news and placebo firms;
- risk/discount-rate, private-demand, foreign-contract, and space-demand
  controls; and
- an explicit statement that spanning and exclusion remain hypotheses.

The next Candidate 2 sources remain nonredundant. Ben Zeev--Pappa asks whether a
VAR rotation can maximize future defense-spending variance while imposing impact
orthogonality. Forni--Gambetti asks whether a large factor information set can
reduce fiscal nonfundamentalness. Neither is answered by Fisher--Peters' small
recursive VAR and ex-post portfolio.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| keep market information as a Candidate 2 branch, not as the identified treatment | pass: source supplies a forward-looking observable and explicit VAR construction | promotion veto active for full-sample portfolio membership and uncontrolled direct channels | whether recursive returns add information after archived procurement histories | compare the Ben Zeev--Pappa rotation and Forni--Gambetti large-information alternatives | valid instrument, recovered structural news, correct multiplier, or feasible exact replication |

## Post-Run Red Team

Strongest alternative explanation: the reported delayed macro responses reflect
a persistent contractor-valuation factor, sample choice, or omitted capital-
goods/technology/markup news rather than revisions to military spending.

What would overturn the narrow verdict: an exact final package showing that
portfolio membership was constructed recursively, plus convincing placebo and
direct-channel tests, would remove the real-time-selection objection. It would
not by itself solve information spanning or exclusion.

Weakest evidence: the final main text and any final supplementary robustness
remain inaccessible, and no public construction code or data package was found.

