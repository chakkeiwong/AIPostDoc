# Ferraz, Finan, And Szerman (2015): Procurement L4 Deepening Technical Reading

Date: 2026-07-17

Status: `L4_DEEPENING_TECHNICAL_READ_COMPLETE_WORKING_PAPER_ONLY_CODE_AND_FINAL_VERSION_NOT_LOCATED`

## Identity, Version, And Role

- Claudio Ferraz, Frederico Finan, and Dimitri Szerman, *Procuring Firm
  Growth: The Effects of Government Purchases on Firm Dynamics*.
- NBER Working Paper 21219, May/June 2015, DOI `10.3386/w21219`.
- Local 56-page PDF SHA-256:
  `021e49ea837b544b3fd343b7e237055cf306cea72e1dcad959745ef288a140bd`.
- NBER, Crossref, OpenAlex, RePEc, SSRN, public NBER author records, and an
  exact-title GitHub repository search were checked. They verify the 2015
  working paper but expose neither a journal successor nor a public replication
  package on those routes. That is a bounded access result, not proof that
  neither exists.

This is the third completed source unit in the reopened L4 program. It is shared
by the fiscal mechanism and procurement-timing trees. It provides unusually
clean evidence that resolving a close procurement auction in favor of a firm
causes firm employment growth. It does not measure supplier capacity,
industry-network propagation, or the first date the procurement opportunity
became known.

## Question, Setting, And Treatment

The paper asks whether an exogenous increase in demand causes firms to grow and
whether that growth persists. It combines:

- Brazil's federal `ComprasNet` electronic reverse auctions from 2004/2005 to
  2010; and
- the RAIS universe of formal firms and workers, including monthly hire and
  separation status, wages, schooling, firm age, location, and industry.

The auctions mainly procure off-the-shelf goods. Services are less than five
percent of lots and are excluded from the main analysis. This is not a sample
of large construction, defense-system, or customized capital projects. Auction
participants are larger and faster-growing than the population of Brazilian
formal firms, and the causal estimand is local to firms that enter these
auctions.

An auction begins after a public body specifies a lot, session date,
reservation price, and contract terms. Firms submit sealed bids before the
session and can then manually underbid the current anonymous low bid. The
auctioneer announces the random phase, but neither bidders nor auctioneer know
the exact ending time until it has passed. There is no proxy bidding. The
winner is then checked against the reservation price and documentation before
the lot is adjudicated.

This clock is central for the timing tree:

- solicitation, lot description, and session date reveal the opportunity
  before the auction;
- active bidding shows firms have received and acted on that information;
- the random ending resolves which close bidder becomes the winner; and
- the paper does not observe delivery, invoice, obligation revision, or
  payment timing.

The close-auction design therefore identifies the incremental firm-specific
effect of award resolution conditional on participation. It does not identify
the first public information date for procurement, much less private agency,
contractor, or supplier news.

## Close-Auction Identification

The preferred close-auction sample requires the winner and runner-up to bid in
the final 30 seconds and the bid difference to be less than 0.5 percent of the
runner-up bid. The main text once prints 0.05 percent, but its earlier design
description, Table 2 note, Table 4 threshold `0.005`, and sample size use 0.5
percent. The 0.05 percent sentence is internally inconsistent and should not be
treated as the implemented threshold.

At the auction level, source equation (3) compares winner and runner-up within
the same auction with flexible controls for the win margin:

```text
y_i,k+t = alpha + tau 1[win margin > 0] + f(win margin)
          + auction fixed effect + error.
```

For quarterly employment, the paper instruments total contracts won with the
share of close-auction value won among the close auctions a firm entered:

```text
growth_it = alpha Ghat_it + firm FE + quarter FE + error_it,
G_it       = gamma Z_it  + firm FE + quarter FE + first-stage error_it.
```

Firm growth is the change in end-of-quarter employment divided by average
employment across the two quarter ends, which accommodates entry to or exit
from zero employment. The stated exclusion restriction requires close-auction
wins to affect current growth only through government contracts won. The paper
notes that contemporaneous private sales responses would most plausibly bias
the estimate downward, but that direction is an argument, not an empirical
test.

The quasi-randomization evidence is strong but not absolute:

- 265,749 close auctions show broad winner/runner-up balance under the preferred
  definition, with prior real wages differing at the ten-percent level;
- stricter timing or bid-margin definitions do not uniformly improve balance;
- artificially ending auctions seconds earlier repeatedly flips winner identity;
- the bid distribution is reported continuous, although the corresponding
  manipulation test is not printed; and
- the bidding appendix constructs equilibria with late bidding under random
  ending and transmission frictions.

The first stages are numerically strong in Table 6: winning a close auction
raises the indicator for any quarterly contract win by `0.697 (0.002)`, and the
share of close auctions won predicts logged contract winnings with coefficient
`7.686 (0.022)`. No separate weak-instrument statistic is needed to see that
sampling uncertainty in these printed first stages is small, but the design's
exclusion and local-treatment interpretation remain substantive assumptions.

## Immediate Employment Result

Table 6 reports 962,531 firm-quarter observations. The OLS coefficient on any
contract win is `0.010 (0.001)`. The IV coefficient is `0.022 (0.002)` against
a mean quarterly firm-growth rate of 0.024. A close-auction win has reduced-form
coefficient `0.016 (0.001)`. A ten-percent increase in contract value has a
small but positive implied employment effect under the continuous
specification.

The 2.2-percentage-point IV estimate is a local average effect for procurement-
participating firms whose wins are shifted by close-auction resolution. It is
not an aggregate fiscal employment multiplier, an industry coefficient, or a
random assignment of solicitation. The fact that IV exceeds OLS may reflect
private-demand substitution or a more responsive complier population; the
paper cannot distinguish those explanations.

Manufacturing firms have coefficient `0.018 (0.006)` and nonmanufacturing firms
`0.023 (0.002)`. The demand shock is smaller relative to manufacturing wage
bills, so the raw sector comparison is not evidence that retail technology is
more elastic. Younger firms respond more even conditional on initial size, but
age can proxy learning, credit constraints, organization, market access, or
other unobserved response heterogeneity.

## Persistence And Mechanisms

The average contract lasts about twelve months. Cumulative employment growth
relative to the pre-award quarter remains positive and pointwise statistically
different from zero for at least nine quarters; the source describes a roughly
four-percentage-point effect at two years. This establishes persistence of the
winner/runner-up employment difference under the source design. It does not
show that the original contract itself remains active or that a physical
capacity stock was created.

The paper offers two broad explanations:

1. winning teaches firms about government demand and how to sell through the
   marketplace; and
2. demand or liquidity enables organizational/human-capital upgrading.

Auction-level event studies support the first pathway. Relative to close
losers, winners over the next 30--90 days:

- participate in roughly 40 percent more auctions;
- win roughly 60 percent more value over 30 days;
- raise their future win rate by about 1.5 percentage points at 90 days;
- enter auctions outside their municipality; and
- diversify across product codes.

Participation and total winnings remain higher in a 30-day window around one
year after the original auction, although the value per won auction no longer
does. These patterns show a causal post-award change in market behavior. They
remain consistent with learning-by-doing, customer/reputation capital, demand
discovery, or liquidity; they do not isolate a structural state variable.

The organizational-capacity test uses average workforce schooling because
management and internal-organization data are absent. The effect is only 0.025
years against a mean of 10.15 years and has no systematic firm-age pattern. The
source correctly concludes that it finds no evidence of improved workforce
quality, while acknowledging that other organizational capital may change.
There is no physical capital, investment, utilization, output, backlog,
delivery, marginal cost, input price, or finance measure. Liquidity constraints
are explicitly not rejected.

## Selection And Dynamic Identification Limit

Auction participation is endogenous and is itself affected by prior wins. The
paper applies a Semykina--Wooldridge selection correction using lagged close-win
share to predict current participation and assumes that the lagged instrument
does not directly affect current growth. That exclusion is fragile in this
setting: the paper's own central result is that wins have persistent employment
effects and change later auction behavior. The authors acknowledge that if
lagged government sales affect current growth, their selection exclusion fails
and a longer lag would be needed.

The main result is stable when controlling for current auction count, past win
rate, the inverse Mills ratio, or focusing on first wins. This is useful
robustness evidence. It does not make the lagged-selection exclusion correct or
turn the quarterly design into a fully specified distributed-lag causal model.

## Job-Origin Decomposition

Table 12 decomposes the IV employment response. The contract-win effect is
`0.0223 (0.0020)`. New hires rise by `0.0272 (0.0017)` while layoffs also rise
by `0.0047 (0.0012)`. Of the new-hire increase, `0.0252` comes from people not
observed at another formal firm in the prior quarter, so 93 percent are from
unemployment, informality, out of the labor force, or previously unobserved
status. The data cannot distinguish those states. The result is evidence
against pure contemporaneous poaching from another formal firm, not proof of
aggregate job creation: effects on losing firms, local competitors, suppliers,
customers, and private demand are unobserved.

## Source Ambiguities And Default Audit

The working paper contains material internal counting differences:

- the introduction says more than 6.5 million lots in 2005--2010;
- the data section says more than 4.2 million lots in 2004--2010;
- Table 1 totals 4,163,599 product-category lots; and
- Table 2 reports 4,291,040 auctions with at least two firms.

These may reflect lot/auction terminology, date filters, and different table
samples, but the inspected source does not reconcile them. The manifest should
therefore describe the data as roughly 4.2 million analyzed lots/auctions, not
repeat 6.5 million as an exact sample fact.

Other consequential defaults include the 30-second/0.5-percent close rule,
firm-level clustering, quarterly aggregation of monthly employment, exclusion
of services, extensive-margin emphasis, the ever-participant population, and
pointwise rather than simultaneous long-horizon confidence intervals. The
large sample supports precise source coefficients; it does not solve treatment
external validity, dynamic selection, or network missingness.

## Code And Replication Evidence

The source says public ComprasNet HTML was combined with internal Ministry of
Planning data and confidential administrative RAIS microdata. The bounded
search found the NBER/SSRN paper but no public code, data archive, journal
supplement, or executable package. Even if code were recovered, the internal
procurement fields and RAIS access would limit direct reproduction. No
scraping, matching, auction construction, firm panel, IV, or event study was
executed.

## Candidate-Changing Implications

### Fiscal capacity/mechanism tree

FFS shows that close procurement awards cause recipient firms to add formal
workers quickly and that employment remains higher. This is evidence that these
firms can expand a labor margin after demand arrives; it weakens a universal
story in which recipient firms face an immovable short-run labor ceiling. It
does not measure whether suppliers are congested, whether private orders are
crowded out, whether marginal costs or prices rise, or whether physical or
organizational capacity accumulates. It therefore cannot select or reject the
BCT downstream capacity mechanism in the U.S. setting.

The source makes a better mechanism distinction available: immediate contract
fulfillment versus an endogenous demand/market-access state that changes later
participation and product/geographic scope. Any fiscal DSGE candidate invoking
capacity should distinguish physical congestion from learnable market access,
customer capital, liquidity, and organizational adjustment rather than treating
all persistence as a production-capacity stock.

### Procurement information-timing tree

FFS establishes that *award resolution* has causal firm-level content. Near the
random ending, close winner and runner-up have already observed the solicitation,
entered the auction, and bid repeatedly; the unexpected component is who wins.
This suggests a clean two-clock design:

1. solicitation or opportunity information, which can affect all prospective
   bidders and perhaps suppliers; and
2. award resolution, which changes firm-specific expected demand.

It does not establish that award is the first information date, observe U.S.
procurement fields, or estimate supplier/customer responses. The timing
candidate survives but becomes more precise: distinguish opportunity news from
winner-specific resolution and from subsequent obligation, delivery, and
payment, rather than compare a single award date with imputed outflows.

## Direct Verdict And Nonclaims

| Claimed target | Quantity actually inspected | Verdict |
| --- | --- | --- |
| close award resolution causes recipient-firm employment growth | close-auction reduced form and quarterly TSLS | supported for the source's participant/complier population |
| award is the first procurement information date | solicitation and active bidding precede random close | wrong relative to the source clock |
| government awards build physical capacity | employment persistence, auction behavior, and a weak schooling proxy | unsupported |
| learning uniquely explains persistence | participation/diversification patterns, with liquidity/organization/customer learning unresolved | unsupported; mechanism evidence is non-unique |
| awards create aggregate jobs | hires mainly from outside observed formal firms, but competitor/network/private-demand effects absent | unsupported as an aggregate claim |
| FFS explains BCT downstream contraction | no U.S. industries, IO exposures, suppliers/customers, PPI, wages, or output | wrong relative to that claim |
| exact reproduction is feasible from captured materials | internal procurement data, RAIS access, and code absent | not checked and currently infeasible locally |

This unit does not select a research question or benchmark, authorize model
construction, establish a capacity parameter, identify U.S. procurement news,
or validate any aggregate fiscal or network multiplier.

