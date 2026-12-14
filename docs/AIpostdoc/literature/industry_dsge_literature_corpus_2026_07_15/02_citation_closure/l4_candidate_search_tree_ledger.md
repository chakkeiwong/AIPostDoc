# L4 Candidate Search Tree And Disposition Ledger

Date opened: 2026-07-17

Status: `BOUNDED_TREES_CLOSED_FOR_PI_DECISION_NO_BUILD`

## Reading Rule

Rows are included because they can answer, narrow, invalidate, or make
infeasible a candidate's treatment--outcome--mechanism--comparator tuple.
Search-hit and citation counts are explanatory only. An abstract or metadata
row can change retrieval priority or make novelty unsafe, but cannot close a
technical branch.

## Fiscal Downstream Mechanism Tree

| Branch | Source | Relation to candidate | Access and hash state | Priority/disposition | Candidate-changing implication |
| --- | --- | --- | --- | --- | --- |
| granular procurement incidence root | Barattieri--Cacciatore--Traum (2023), NBER W31680 | identifies recipient/upstream/downstream employment, production, PPI, and wage responses | local PDF `ec3c5759...d197082`; technically read | root, include | generic fiscal-network incidence is occupied; downstream mechanism and timing remain unresolved |
| calibrated aggregate fiscal network | Bouakez--Rachedi--Santoro (2023), DOI `10.1257/mac.20200213` | 57-sector NK model and annual centrality IV under composition-preserving aggregate purchases | main `a3797eed...23d23d5`; appendix `8244464b...f2ff9c7`; technically read | include, completed unit | opposing downstream result is confounded by direct treatment composition; reframe friction question as treatment/timing/mechanism reconciliation |
| network labor rationing / heterogeneous MPC | Flynn--Patterson--Sturm, NBER W29619, June 2024 revision | supplies a fixed-price generalized multiplier and granular household-income incidence, but not supplier capacity | local PDF `7796a575...1b3104`; technically read; public code not located on checked routes | include, completed unit; retain as allocation/incidence comparator | labor rationing means demand-determined household employment with unconstrained CRS firm demand; it cannot explain BCT supplier prices or customer contraction, so remove it from the capacity-friction branch |
| sectoral origin multiplier | Bouakez--Rachedi--Santoro (2025), *The Sectoral Origins of Heterogeneous Spending Multipliers*, DOI `10.1016/j.jpubeco.2025.105404` | changes sectoral origin/composition rather than applying one composition-preserving aggregate shock | open final 42-page article `7d21449e...46d671`; technically read; data on request and no public package exposed | include, completed unit | generic sector-origin heterogeneity is occupied; relative-price adjustment and recipient characteristics must be tested before a new capacity friction, but aggregate origin multipliers do not answer BCT directional customer incidence |
| public-demand composition and relative nominal rigidity | Cox--Mueller--Pasten--Schoenle--Weber (2024), *Big G*, JPE DOI `10.1086/730426`; replication DOI `10.7910/DVN/8RCMZP` | two-sector fiscal model without IO, capacity, decreasing returns, or a common-labor comparator | final identity/abstract, official package metadata and selected files, and 2020 derivation/appendix sources durable; technically read under a three-layer source rule; nothing executed | include, completed unit; remove from capacity branch and retain as nominal-composition comparator | aggregate multiplier heterogeneity can arise from spending composition, relative Calvo rigidity, segmented labor, and monetary policy, but the final symmetric arm bundles sector size, composition, and rigidity and cannot explain BCT directional customer contraction |
| labor-market segmentation and concentrated public demand | Proebsting (2022), DOI `10.1016/j.jmoneco.2022.02.008` | direct novelty neighbor for the segmented-labor/public-demand-composition mechanism | exact final identity and KU Leuven accepted-version endpoint recorded; endpoint failed repeatedly at TLS; no manuscript bytes captured; not technically read | access blocker / novelty warning; required L5 reading only if labor segmentation becomes a claimed contribution | abstract-level overlap makes generic labor-segmentation novelty unsafe, but cannot establish equation, calibration, empirical, or exact-treatment overlap; the broader common-treatment observable test remains coherent without relying on this source |
| procurement recipient growth and latent capacity | Ferraz--Finan--Szerman (2015), NBER W21219 | close auction awards cause immediate and persistent recipient-firm employment, later auction entry, and market diversification | local PDF `021e49ea...a140bd`; technically read; no final/code package located | include, completed shared unit | firms expand labor after awards, weakening a universal immovable recipient labor-capacity story; no capital/utilization/price/network data identify physical capacity or BCT supplier congestion |
| recent procurement industry dynamics | *Government Spending and Rising Industry Stars*, SSRN `5148873` | exact recent neighbor on procurement and industry dynamics | metadata only; SSRN 403 | access blocker / novelty warning | generic industry-growth novelty is unsafe until source is read |

## Procurement Information-Timing Tree

| Branch | Source | Relation to candidate | Access and hash state | Priority/disposition | Candidate-changing implication |
| --- | --- | --- | --- | --- | --- |
| aggregate fiscal foresight root | Ramey (2011) | narrative news dates, forecast tests, delayed-date falsification | final/code captured and technically read | root, include | constructed expenditure innovations can be forecastable; information date is distinct from spending date |
| BCT contract clock | Barattieri--Cacciatore--Traum (2023) | obligation divided uniformly over recorded duration; media/competition episode audit | technically read | root, include | treatment is neither first news, signature, delivery, invoice, nor payment; timing candidate survives |
| opportunity versus award-resolution response | Ferraz--Finan--Szerman (2015) | close winners versus runners-up after an unexpectedly ending electronic auction | local PDF `021e49ea...a140bd`; technically read; no public package | include, completed shared unit | award resolution has causal firm-level content, but solicitation and active bidding precede it; timing candidate must separate opportunity news, winner resolution, obligation, delivery, and payment rather than call award first information |
| forecast/professional-news identification | Ramey, Leeper--Walker--Yang, Fisher--Peters, Ben Zeev--Pappa, and Forni--Gambetti | separates expected present value, event timing, market information, predictive rotations, and a richer common span | prioritized nonredundant information sources technically read with explicit version/code limits | completed for L4; activate a further depth-2 source only for an imported equation or named design gap | no one arm identifies contract-level first information; Candidate 2 must be a triangulation and cannot promote a forward-looking label into an instrument |
| fiscal foresight and information-set nonfundamentalness | Leeper--Walker--Yang (2008 analytical precursor; 2013 final identity, supplement, and official code), DOI `10.3982/ECTA8337` | distinguishes structural news observed by agents from the Wold innovation recoverable from current/lagged observables; tests information-flow hypotheses and forward-looking variables | precursor `9acf56ba...041e2cb`, final supplement `ff8305a1...f71df71f2`, official code `6419b4e3...3b184f`; technically read/static audit; final main text closed; nothing executed | include, completed candidate-changing unit | multiple administrative dates and pre-trends do not identify the news shock by themselves; market/forecast/bidder variables can expand the information set only under explicit spanning, timing, and direct-effect/exclusion arguments |
| contractor stock returns as market information | Fisher--Peters (2010), DOI `10.1111/j.1468-0297.2010.02355.x` | recursive innovation to accumulated excess returns of an ex-post selected military-contractor portfolio | peer-reviewed repository version `bab7b8a3...b4df`, official earlier Chicago Fed version `e2b1ca3c...e17079`, final metadata and access records durable; technically read; no code/data found or executed | include, completed candidate-changing unit | market returns can reveal distributed expectations, but the full-sample ever-top-three portfolio is not date-(t) available; forecasting is relevance rather than exclusion, and the return shock retains direct non-fiscal channels |
| maximum-FEVD anticipated defense news | Ben Zeev--Pappa (2014 submitted manuscript; 2017 final identity), DOI `10.1111/ecoj.12349` | selects the zero-current-spending VAR rotation that maximizes later defense-spending FEVD | submitted manuscript `ce67a88c...c9ba44`, final Crossref identity `7d32cb9a...a8952`, repository and search records durable; technically read; no code or result executed | include, completed candidate-changing unit | serious aggregate latent-news comparator, but larger defense FEVD is partly the selection objective; zero impact does not exclude other predictors, favorable two-defense-shock Monte Carlo does not validate the U.S. label, and no contract/industry clock is recovered |
| large-factor common-information span | Forni--Gambetti (2010), UAB WP 851.10 / CEPR DP 7840 / RECent WP 049 | estimates common components from 106 series and retains six-month fiscal-sign rotations in a singular dynamic factor model | May 2010 PDF `0cdaba9f...f2042d`, version/access records and extract durable; later BSE file is misbound; no verified journal successor/package; technically read; nothing executed | include, completed candidate-changing unit; close prioritized generic-method branch | richer common information can reduce nonfundamentalness under factor assumptions, but delayed output/price/fiscal signs partly define the shock, real-time spanning is untested, industry-specific movements are partly averaged away, and no event or industry clock is recovered |
| solicitation--award--action--schedule--accounting data | SAM.gov, FPDS, and USAspending official schema/documentation | separates opportunity posting, solicitation, award/action, classified obligation modifications, contractual performance bounds, and monthly accounting states | hash-bound official workbook, API contracts, schema, and reporting notes; technically read; no empirical records or endpoints executed | include, completed official-source unit | exact realized delivery, invoice, acceptance, and vendor-payment dates are not exposed in the inspected FPDS schema; Candidate 2 must use event clocks, treat schedules and File C as coarse checks, preserve historical SAM versions, and account for publication delays |
| distributed-news/event study | Ramey and Leeper--Walker--Yang, with archived administrative clocks and the market/rotation/factor arms above | tests pre-response, date-placebo, distributed-information, and information-span implications | conceptual and identification requirements technically covered; no separate generic LP source is needed to define the L4 question | closed for L4; any future method source must be named by the selected empirical design | pre-response and date placebos are necessary falsifiers but not proof of surprise; anticipation, smoothing, and endogenous award response remain objects for the later design, not reasons for more generic search |

## Industry Uncertainty And Inaction Tree

| Branch | Source | Relation to candidate | Access and hash state | Priority/disposition | Candidate-changing implication |
| --- | --- | --- | --- | --- | --- |
| industry uncertainty root | Cacciatore--Candian (2025), NBER W33953 | option-implied NAICS4 residual, network employment/PPI incidence, precautionary-pricing model | local PDF `e63ccc90...f74e16`; technically read | root, include | generic uncertainty-network incidence and a nominal mechanism are occupied |
| lumpy inaction root | Bloom (2007/2009) | firm non-convex capital/labor adjustment, pause--rebound and reallocation | local working paper `1354a7c3...f4191`; technically read | root, include | provides mechanism but not industry treatment, general equilibrium, or clean shock identification |
| upstream/downstream investment | Grigoris--Segal (2026), *Investment Under Upstream and Downstream Uncertainty*, DOI `10.1111/jofi.70010` | firm investment, hiring, working capital, COGS, intangibles, reversibility, and time-to-build real-options mechanism | author main `40bb9bd0...107bdc`, appendix `a98fd490...c567`, and corrections `bec25e09...c63559` captured and technically read; publisher routes closed; no code located | include, completed unit | substantially occupies the generic investment/hiring and time-to-build mechanism delta; surviving Candidate 3 must observe action/link outcomes under one treatment and distinguish price, inaction, and rewiring rather than merely add real options |
| fixed-network uncertainty GE | Saijo (2025), *Volatility Shocks in Networks*; earlier SSRN identity `3662786` | 66-sector TFP-volatility measurement, multisector NK propagation, and network precautionary-pricing multiplier | current 51-page author PDF `5c37dca0...62e7e4` and pre-update version `de113259...b03bd` captured and technically read; author repository exposes no matching code/data package | include, completed unit | occupies the generic fixed-network precautionary-pricing theory branch; the empirical treatment is latent constructed TFP volatility, and the headline aggregate IRF is a common-factor multi-sector shock, so same-treatment price/action/link discrimination remains open |
| sectoral uncertainty measurement | Castelnuovo--Tuzcuoglu--Uzeda (2025), *Sectoral Uncertainty: A Hierarchical-Volatility Approach*, DOI `10.1080/07350015.2025.2473907` | hierarchical common/group/idiosyncratic volatility and recursive BVAR responses | official 53-page appendix `bc2758cc...22cc7` and 2.4 MB code/data `420df49a...86ef2` captured and statically read; final article closed; nothing executed | include, completed partial unit | supplies a public measurement and robustness arm, not an equivalent CC treatment: conditional-volatility/Cholesky innovations do not separate second-moment news from realized volatility or purge first-moment shocks |
| expected-versus-realized volatility identification | Berger--Dew-Becker--Giglio (2017/2020) | separates news about future variance from the contemporaneous realization of volatility | NBER W23796 local PDF `5f58bc61...d4586d5`; technically read; final OUP PDF/code blocked | include, completed unit | a contraction after high volatility is not evidence that forward-looking uncertainty caused it; the source does not directly purge first-moment industry news, so Candidate 3 needs both discriminators |
| endogenous network response | Kopytov--Mishra--Nimark--Taschereau-Dumouchel (2024) | input relationships and Domar weights change with sector productivity means and variances | official 23-page supplement local PDF `8672b5a9...4439807`; technically partial; main text/additional material gated; 276.8 MB official archive not downloaded | include, completed partial unit | fixed exposures are a substantive stability restriction; Candidate 3 must measure or rule out supplier rewiring before attributing dynamics only to prices or inaction |

## Current Tree Verdict

The fiscal tree has changed materially after the two BRS papers,
Flynn--Patterson--Sturm, Ferraz--Finan--Szerman, and *Big G*.
Mechanism selection cannot start from the premise that the aggregate and
granular papers apply the same shock, and labor rationing cannot be relabeled as
supplier capacity. FPS remains useful for granular policy allocation and
household-income incidence, but its fixed prices, CRS technology, and
unconstrained firm demand remove the BCT price/capacity mechanism by assumption.
FFS shows recipient firms can add workers immediately after quasi-random awards,
but does not measure supplier congestion or physical capacity; its persistent
effects combine future demand, learning, market access, liquidity, and
organizational hypotheses. It also sharpens the timing branch by separating
procurement opportunity from the unexpected resolution of which active bidder
wins. BRS25 closes the generic question of whether sectoral origin can change an
aggregate multiplier within a 57-industry model and indirect U.S. evidence. Its
key bridge is relative-price adjustment: without it, sectoral origin is
irrelevant under the source's CRS structure. But its downstream-origin result is
not BCT's downstream-customer response, and labor immobility is not uniquely
identified because other primitives can move relative prices. Candidate 1 must
therefore test the common-treatment price--wage--quantity vector before adding
congestion or claiming a primitive mechanism.
*Big G* then removes the remaining false expectation that a two-sector public-
demand model supplies capacity evidence. Its production technology is linear,
it has no input network or capacity state, and the final package's symmetric
arm changes sector size, public-demand composition, and both Calvo parameters
together. It makes public-demand composition and relative nominal rigidity a
mandatory early comparator, while leaving sectoral labor segmentation bundled
and BCT's directional customer contraction unexplained. Capacity remains a
later residual arm only after common-treatment composition, price, wage,
quantity, timing, and labor-mobility comparisons fail.
The timing tree is closed for the PI decision, with a feasible treatment set
that is narrower than the provisional packet assumed.
Official SAM/FPDS/USAspending sources expose public-notice, solicitation,
award/action, modification-obligation, and contractual schedule fields. They do
not expose invoice-level realized delivery or vendor-payment dates in the
inspected transaction schema. Monthly File C outlays and delivered/undelivered,
paid/unpaid balances are reporting-period accounting states with incomplete
pre-FY2022 coverage, not exact event clocks. Historical SAM opportunity versions
also require archived data, and DOD/USACE FPDS publication can lag 90 days.
Candidate 2 must therefore compare opportunity/solicitation, award/base action,
economically classified obligation modifications, and BCT's constructed outflow,
using schedules and accounting states only as bounds or checks. It fails if
latest-version records or public availability dates are silently treated as the
agents' contemporaneous information set.
Leeper--Walker--Yang adds a deeper identification veto. Even a correctly dated
administrative event need not be the structural innovation observed by firms.
Under foresight, the Wold innovation recoverable from current and lagged
observables can be a distributed mixture of current and past structural news,
which can distort impulse responses, multipliers, present-value tests, and
Granger-causal orderings. Pre-response and date placebos are therefore
necessary falsifiers but do not prove surprise when they are flat. Candidate 2
now needs an explicit information-flow comparison: archived event histories
plus candidate market, forecast, media, or bidder information must be tested for
incremental information and for direct channels. No proxy is a valid instrument
merely because it is forward looking.
Fisher--Peters supplies the first concrete market-information arm but also a
decisive construction veto. Its portfolio contains every firm that becomes a
top-three contractor at any point through 2007, so the reported historical
index uses future contractor status. The Cholesky shock is an innovation to the
log accumulated excess-return level ordered last in a small VAR, not a direct
spending forecast or external instrument. Candidate 2 may retain contractor
returns only through recursive or otherwise date-available membership, a
predeclared return transformation, incremental-information tests, and direct-
channel placebos. The remaining Ben Zeev--Pappa and Forni--Gambetti branches are
nonredundant because they change the VAR rotation and observable information
set rather than reusing this ex-post portfolio construction.
Ben Zeev--Pappa supplies the next nonredundant rotation but does not close the
branch. Its MFEV shock maximizes future defense-spending variance subject to
zero current-spending impact. That restriction separates current realization
from a predictive component; it does not prove that the component is exogenous
fiscal news. The defense-spending FEVD comparison is not independent validation
because FEVD is the selection objective. Its aggregate quarterly shock cannot
date opportunity, award, modification, delivery, or payment, and its Monte
Carlo contains only anticipated/unanticipated defense shocks plus measurement
error. Retain MFEV as a latent-news sensitivity arm. Forni--Gambetti now closes
the last prioritized generic-method unit by changing the common observable span
rather than only the rotation within a ten-variable VAR. Its larger information
set is not an event clock: the factor model assumes pervasive common structure
and weakly correlated idiosyncratic components, classifies some sector-specific
variation as idiosyncratic, and retains rotations using six-month positive
fiscal, output, and price signs. The surviving Candidate 2 question must
therefore triangulate events, proxies, MFEV, and large-factor residuals without
calling any one of them the structural procurement shock. Generic information-
method search is closed unless a named gap can change the cross-candidate rank.
The uncertainty tree is under the greatest
redundancy and identification pressure. Berger--Dew-Becker--Giglio shows that
realized-volatility contractions and forward-looking second-moment news are
different empirical objects; its aggregate null cannot be transferred to
industries, but it vetoes any Candidate 3 design that treats a volatility
increase as an identified uncertainty shock. Grigoris--Segal now answers broad
investment signs and related firm outcomes with a distinct time-to-build real-
options interpretation. But its partner-return-volatility treatment differs
from CC/BDG, its time-to-build measures are proxies, and its inaction is a
latent policy region rather than observed action spells. Its appendix IV reports
no first-stage strength or exclusion diagnostic, and its macro smooth LPs are
predictive rather than externally identified. One main-text sentence reverses
the signs despite every table, the appendix, and the conclusion; the January
2026 correction note does not repair it. Kopytov et al. already supplies a third
response margin: uncertainty
can reorganize supplier links and Domar importance. The old fixed-network
inaction-only framing is therefore not decision-ready; network stability must
be tested at the relevant horizon.
CTU now supplies an executable public measurement alternative to proprietary
industry option data, but it does not solve identification. Its hierarchical
factors are conditional volatility extracted from nested industrial-production
series, and its reported responses use recursive BVAR innovations. Candidate 3
must therefore keep public measurement feasibility separate from treatment
equivalence: CTU can be a robustness arm or episode/group nominator, not a
drop-in replacement for CC or BDG second-moment news.
Saijo closes another broad escape route. A calibrated fixed-network multisector
New Keynesian model already makes a sectoral TFP-volatility state stagflationary
through a variance/covariance pricing wedge and an effective-Leontief network
multiplier. But its empirical innovation is particle-smoothed from constructed
TFP rather than externally identified; zero first-/second-moment correlation is
imposed; and its headline aggregate ``sector-specific'' IRF moves a common
factor across many sectoral volatilities. It contains neither non-convex
inaction nor endogenous links. Candidate 3 therefore cannot claim novelty by
adding a fixed-network precautionary-pricing model, but it still lacks a common-
treatment comparison of observed prices, action spells, and supplier shares.

## Saturation And Cross-Candidate Disposition

The trees are saturated for the L4 decision, not exhaustive for all future
implementation. Candidate 1 covers the closest granular target, aggregate and
sector-origin comparators, public-demand composition, relative prices, nominal
rigidity, labor mobility/segmentation, recipient growth, and fixed-price
allocation. Candidate 2 covers observable administrative clocks, structural-
versus-Wold information, a market proxy, a maximum-FEVD rotation, and a large-
factor common span. Candidate 3 covers a forward-looking industry measure,
public conditional-volatility measurement, expected-versus-realized
volatility, non-convex adjustment, real-options investment, fixed-network
precautionary pricing, and endogenous link response. Every remaining depth-1
source is either technically dispositioned, an explicit access blocker, or a
future design-specific obligation rather than a source capable of redefining
the current candidate tuple.

Proebsting is the only newly discovered direct Candidate 1 neighbor that could
still affect a labor-segmentation novelty claim. The paper was not technically
read, so its abstract cannot close the mechanism branch. The blocker does not
affect every defensible Candidate 1 branch: the first test is the common-
treatment price--wage--quantity and timing vector, while labor segmentation is
only one later margin. It therefore becomes an L5 obligation if that margin is
promoted, not a continuation veto on L4.

The cross-candidate result is:

1. Candidate 1 survives and ranks first as a treatment-reconciliation and
   mechanism-discrimination question.
2. Candidate 2 survives, but as the empirical identification workstream needed
   to interpret Candidate 1 rather than as a fully independent DSGE mission.
3. Candidate 3 survives as an alternative, but the same-treatment
   price--action--link comparison is less feasible and under greater
   identification and redundancy pressure.

No row selects a research question or benchmark. The next action is the PI
research-question decision. More generic uncertainty, fiscal-news, capacity,
or labor-mobility searching is not justified unless the PI revises the question
or a named source/design gap can change the selected tuple.
