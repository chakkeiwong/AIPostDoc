# Barattieri, Cacciatore, And Traum (2023): L4 Neighbor Technical Reading

Date: 2026-07-16

Status: `SUPPLEMENTARY_L4_CLOSEST_NEIGHBOR_TECHNICALLY_READ_WITH_CODE_AND_INFERENCE_LIMITS`

## Identity And Role

- Alessandro Barattieri, Matteo Cacciatore, and Nora Traum, *Estimating the
  Effects of Government Spending Through the Production Network*.
- NBER Working Paper 31680, September 2023, DOI `10.3386/w31680`.
- Local 48-page PDF:
  `02_citation_closure/source_papers/barattieri_cacciatore_traum_2023_government_spending_production_network_nber_w31680.pdf`.
- SHA-256:
  `ec3c5759726906e559cc68678a20632a1533a7672ec48b99b40a06018d197082`.

This paper is not part of the frozen 15-unit L2 set and does not reopen L2. It
is a supplementary closest-neighbor audit for L4 because it directly studies
sectoral procurement shocks, production-network exposure, industry outcomes,
prices, wages, and aggregate multipliers. It materially changes the novelty
assessment of the original fiscal candidate.

The source is an NBER working paper and explicitly states that it was not peer
reviewed by the NBER. No later journal version was identified in the bounded
identity search. Technical claims below therefore belong to this September 2023
version.

## Research Questions And Evidence Layers

The paper asks four related but non-equivalent questions:

1. Can plausibly exogenous quarterly changes in federal procurement be isolated
   at a detailed industry level?
2. How do recipient, upstream-supplier, and downstream-customer industries
   respond in employment, production, prices, and wages?
3. Are downstream contractions consistent with higher intermediate-input
   prices rather than the quantity-only propagation of a constant-returns,
   flexible-relative-price network?
4. How do aggregate GDP multipliers vary with recipient downstreamness, price
   rigidity, and government-demand dependence?

The paper uses different designs for the relative industry and aggregate
questions. The panel residual shocks and network LP-IVs identify relative
industry effects after quarter fixed effects. A separate granular instrument
is used for aggregate multipliers. The two layers must not be combined as if
one design identified both objects.

## Data And Measurement Contract

### Procurement

The source uses the universe of federal private procurement contracts recorded
by `USASpending.gov` from 2001 through 2019. Contract records include obligation
amount, duration, recipient, NAICS code, agency, and award method. The authors
convert obligations to outflows by dividing each contract's total obligation
equally over the months of its recorded duration, then aggregate monthly
outflows to quarterly NAICS six-digit spending.

Equal monthly allocation is a consequential measurement assumption. It is not
the contract signature date, an invoice date, or an observed delivery/payment
schedule. A future fiscal-news design must distinguish information arrival,
award, obligation, constructed outflow, and production delivery.

The spending distribution is highly concentrated. At NAICS four digits, the
top 30 recipients receive about 78.5 percent of procurement in the sample, with
large representation from both manufacturing and services. The source reports
that federal contracts cover roughly 45 percent of federal spending; the
estimand is nevertheless procurement, not total government consumption and
investment or a generic fiscal shock.

### Industry Outcomes And Concordance

- Sectoral shocks are first estimated at NAICS six digits.
- Employment, PPI, wages, and comprehensive input-output mappings require
  aggregation to NAICS four digits.
- Employment is the main quarterly outcome because broad quarterly industry
  output is unavailable. Industrial production is a manufacturing-only check.
- PPI coverage starts mainly in 2004 and covers only roughly half of the top
  recipient industries used for price responses.
- Wages are BLS average hourly earnings.
- Annual BEA four-digit gross output scales the six-digit quarterly spending
  change, creating a frequency and aggregation bridge.

The main spending regressor is

```text
Delta G_it = 4 (G_it - G_i,t-4) / Y^a_j,s-1,
```

where `i` is a six-digit industry and `j` its four-digit parent. This is an
annualized year-on-year spending change divided by lagged annual four-digit
output. It is not a one-percent level shock to procurement, and its units should
not be confused with a GDP multiplier.

### Network

The paper uses a fixed 2007 total-requirements input-output table aggregated to
NAICS four digits. Fixed weights reduce contemporaneous endogeneity but impose
network stability and introduce measurement error when production structure
changes over 2001--2019.

For supplier industry `j`, upstream exposure to recipient/customer shocks is

```text
nu_up_jt = sum_k (omega_tilde_jk - 1[k=j]) nu_kt,
```

where `omega_tilde_jk` is the fraction of `j` output ultimately demanded by
customer `k` in Leontief-inverse form. Downstream exposure of customer `j` to
supplier shocks is

```text
nu_down_jt = sum_k (omega_kj - 1[k=j]) nu_kt.
```

These are total-requirements exposure measures. They are accounting-based
instruments for propagation paths, not estimated behavioral elasticities.

## Sectoral Shock Construction

The first-stage panel regression is source equation (1):

```text
Delta G_it = alpha_i + gamma_t + (fiscal-year x NAICS4 FE)
           + lags of aggregate G/Y x NAICS4 effects
           + industry-specific lags of Delta G_it
           + NAICS4-specific lags of employment growth
           + market-to-book controls
           + nu_it.
```

The estimated residual `nu_it` is labeled the exogenous sectoral spending
variation. The specification attempts to remove:

- time-invariant six-digit differences;
- common quarterly macroeconomic shocks and policy;
- anticipated within-fiscal-year allocations;
- expected profitability using the median industry market-to-book ratio;
- lagged sectoral activity and spending;
- heterogeneous exposure to aggregate spending.

The authors exclude four-digit industries with spending changes outside
plus/minus 50 percent of output and industries with too few six-digit children.
They report 126 four-digit industries with the core data, then restrict the
response sample to recipients whose average procurement-to-output ratio exceeds
0.5 percent.

The aggregated four-digit residuals are serially uncorrelated in the reported
diagnostic. The median raw pairwise cross-industry correlation is 0.002, while
the median absolute correlation is 0.14. The second number is the more relevant
warning against reading the raw median as absence of common variation.

The contract-episode audit helps but does not close identification. For large
residual episodes, the source checks award competition, press coverage around
signature, and links to wars or disaster relief. The median episode contains
648 firms and 1,710 contracts, but the top three recipients receive 48 percent
of spending. Competition and same-date media coverage make some awards less
obviously anticipated; they do not prove that agencies, contractors, suppliers,
or markets lacked earlier information.

## Industry LP-IV Design

The source instruments observed four-digit spending changes and their network
aggregates with the estimated own, upstream, and downstream residual shocks.
For horizon `h`, source equation (4) is schematically

```text
Delta L_j,t+h = alpha^h_j
              + beta^h_own Delta G_jt
              + beta^h_up Delta G_up_jt
              + beta^h_down Delta G_down_jt
              + lag controls + quarter FE + error.
```

In practice, the paper estimates separate parsimonious versions for own,
upstream, and downstream effects. The dependent variable is cumulative
employment growth from `t-1` to `t+h`. Confidence intervals are 90 percent and
clustered at NAICS four digits.

The authors emphasize that quarter fixed effects make these local relative
effects. They cannot be summed to obtain the aggregate effect. This is an
important estimand boundary, not a technical nuisance.

## Reported Industry Results

For a one-percent increase in the source's normalized spending-change measure,
the paper reports:

- recipient employment peaks about 0.25 percent higher after four quarters;
- upstream employment rises by a similar peak magnitude under a uniform
  recipient shock normalization;
- downstream employment falls about 0.2 percent at peak;
- all three responses peak several quarters after the initial shock;
- manufacturing industrial production has the same qualitative own/up/down
  signs.

The sign pattern survives specifications using competitive contracts, a
four-digit first stage, removal of first-stage time fixed effects, competitive
contracts as instruments for total contracts, and defense-only samples. These
checks show the result is not unique to one exact data transformation. They do
not replace a pre-trend/placebo design or establish a unique primitive shock.

## Price And Wage Mechanism

The theoretical comparator is the constant-returns Cobb-Douglas network in
which a demand shock raises recipient and upstream quantities but leaves
relative prices unchanged and therefore has no downstream effect. The paper's
mechanism evidence rejects that quantity-only description for these data:

- recipient and upstream producer prices rise;
- recipient and upstream wages rise;
- an indirect downstream-exposure measure produces a downstream employment
  decline;
- a direct-input-share weighted supplier PPI rises before that employment
  decline.

This sequence is consistent with recipient demand bidding up supplier prices
and wages, raising downstream input costs and reducing downstream production or
labor demand. It does not separately identify decreasing returns, imperfect
labor mobility, nominal price rigidity, capacity constraints, markups, or
supplier-specific bottlenecks. The source itself names non-constant returns and
imperfect labor mobility as possible departures. A DSGE contribution would
need a nested mechanism ladder rather than relabeling the price response as one
particular friction.

## Aggregate GIV Design

Because the industry panel identifies relative effects, aggregate procurement
is instrumented separately. The granular instrument is source equation (5):

```text
z_t = sum_j (Gbar_j/Gbar - 1/N) G_jt.
```

It is the difference between size-weighted and equal-weighted sectoral
procurement. The validity claim requires the idiosyncratic components of the
large recipient sectors to be orthogonal to aggregate GDP innovations except
through aggregate procurement. Concentration supplies relevance; it does not
by itself supply exclusion.

The cumulative LP-IV follows Ramey--Zubairy:

```text
sum_{k=0}^h y_t+k = alpha_h + beta_h sum_{k=0}^h g_t+k
                    + lag controls + error_t+h,
```

with `z_t` instrumenting cumulative government spending. GDP and federal
spending are scaled by quadratic-trend potential output. Controls include lags
of GDP, spending, the instrument, the average federal tax rate, inflation, and
the Wu--Xia shadow rate. Newey--West 90 percent bands are reported.

The text describes the multiplier as about 0.6 on impact, positive and below
one, with increasing imprecision at longer horizons. The printed prose says
that one dollar raises GDP by "0.6 cents"; given the plotted and conventional
multiplier units, this appears to be a unit-language error and should not be
repeated as a literal 0.006 multiplier without author clarification.

The paper does not report first-stage statistics in the main text or the
embedded appendix. This is a material evidence limit for the aggregate and
median-split GIV results. The short 2001--2019 quarterly sample and very wide
heterogeneity bands reinforce that limit.

## Aggregate Heterogeneity Results

The authors construct above/below-median GIVs for:

1. upstreamness, where less-upstream recipients are closer to final demand;
2. frequency of price adjustment, where lower frequency means stickier prices;
3. procurement as a share of recipient output.

The downstreamness split supplies the clearest pattern: procurement directed
to less-upstream industries has a larger multiplier, with an impact estimate
above one. The price-stickiness point estimates and government-dependence split
move in the predicted direction, but the printed confidence bands are extremely
wide. They are suggestive theory-consistent evidence, not precise established
rankings of fiscal allocation.

The split instruments also change the composition of spending shocks. A causal
claim that the characteristic itself changes the multiplier requires stronger
support than showing that two bundles of recipient industries have different
LP-IV responses.

## Code, Replication, And Version Search

The bounded 2026-07-16 audit found:

- Crossref confirms the title, authors, September 2023 issue, DOI, and NBER PDF
  route.
- NBER's landing page returned HTTP 500 during the audit; the PDF was already
  durably captured.
- RePEc exposes metadata and citations but no package or full-text mirror.
- an exact-title GitHub repository query returned zero matches;
- unauthenticated GitHub code search returned HTTP 401;
- the checked authors' Google Sites research routes redirected to account
  sign-in rather than exposing public file lists.

No replication package was located on these routes. This is a route-specific
access result, not proof that code or data do not exist. No downloaded code,
data, regression, local projection, or GIV was executed.

## Closest-Neighbor Consequence For This Program

The original candidate--combine fiscal news, industry exposure, and network
propagation to estimate recipient/upstream/downstream industry responses--is
substantially answered by this paper. BCT already provides detailed procurement
variation, NAICS industry outcomes, upstream/downstream requirements exposure,
dynamic LP-IVs, prices, wages, and aggregate heterogeneity.

The fiscal branch survives only if it changes a material object. Plausible
surviving deltas include:

- information timing: distinguish procurement news/award dates from uniformly
  allocated contract outflows and test anticipation directly;
- mechanism discrimination: distinguish nominal rigidity, labor mobility,
  capacity/decreasing returns, and input substitution using a nested DSGE and
  price/quantity/wage targets;
- state dependence: test whether network incidence differs at slack, capacity,
  or monetary-policy regimes;
- data extension: use a materially different spending object, outcome, country,
  or post-2019 episode with defensible identification;
- model discipline: assess whether a DSGE can jointly match the positive
  recipient/upstream quantities, negative downstream quantities, and relative
  price/wage sequence without using BCT estimates as calibration truths.

A generic question about whether sectoral government demand propagates through
production networks is redundant. A generic claim that downstreamness, price
stickiness, or government reliance changes fiscal multipliers is also too close
to this source and adjacent 2026 metadata without a sharper estimand and
stronger identification.

## Technical Verdict

`FISCAL_NETWORK_BASE_CANDIDATE_SUBSTANTIALLY_ANSWERED_RESEARCH_DELTA_REQUIRED`

BCT is strong evidence that granular procurement demand has economically
meaningful relative industry incidence along the supply chain, including a
downstream contraction preceded by higher input prices. It is not a structural
DSGE, does not uniquely identify the downstream friction, does not solve the
news-versus-outflow timing problem, and provides limited reported instrument
diagnostics for its aggregate heterogeneity results. The surviving research
frontier is mechanism and timing discrimination, not first discovery of fiscal
network propagation.

## Nonclaims

This reading does not establish exact replication, code fidelity, an
unanticipated primitive procurement shock, a causal characteristic-specific
GDP multiplier, a unique downstream mechanism, a selected fiscal research
question, a DSGE benchmark, or authorization to build a model.
