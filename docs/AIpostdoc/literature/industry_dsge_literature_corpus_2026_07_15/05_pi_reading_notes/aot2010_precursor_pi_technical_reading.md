# Acemoglu, Ozdaglar, And Tahbaz-Salehi (2010) Precursor PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_NBER_PRECURSOR_PUBLISHED_FOUR_AUTHOR_DELTA_BLOCKED`

## Source Identity And Reading Boundary

The frozen active row names the 2012 four-author Econometrica article *The
Network Origins of Aggregate Fluctuations* by Daron Acemoglu, Vasco Carvalho,
Asuman Ozdaglar, and Alireza Tahbaz-Salehi. The durable local source is instead
the three-author NBER Working Paper 16516, *Cascades in Networks and Aggregate
Volatility* (2010), by Acemoglu, Ozdaglar, and Tahbaz-Salehi. Its SHA-256 is
`dff336d550d7a0db80a8e9589c5d54b4d84c0c74991ec5f2c0c741c02163f464`.

The precursor contains the static competitive model, influence-vector and
sales-share derivation, law-of-large-numbers results, first- and higher-order
network bounds, 2002 U.S. input-output illustration, asymptotic-distribution
and tail-event analysis, competitive-equilibrium appendix, and theorem proofs.
Those sections were technically read. No four-author publication copy is local,
and public publisher, OpenAlex, Crossref, and RePEc routes were temporarily
DNS-unreachable during the identity audit. The published-version delta,
including any changed theorem statements, empirical application, notation, or
authorship-specific contribution, remains unresolved.

This note therefore completes the frozen network-mechanism unit using the
hash-bound precursor, with an explicit publication-delta veto. It attributes
only precursor content to the precursor. It does not claim a technical reading
of the 2012 published article, execute code, pass L2, or select a benchmark.

## Scientific Question And Answer

The precursor asks when independent sector-level shocks wash out in aggregate
output and when the structure of an input-output network makes them aggregate.
Its answer is expressed through an *influence vector*:

- aggregate log value added is exactly a weighted sum of independent sector
  log-productivity shocks;
- the weights equal normalized equilibrium sales shares and a Katz-Bonacich or
  PageRank centrality of the supply network;
- aggregate volatility is governed by the Euclidean norm of those weights;
- a sector remains aggregate when its influence does not vanish under finer
  disaggregation; and
- even if every individual influence vanishes, unequal first-order supplier
  degrees and higher-order common-supplier structures can make volatility decay
  much more slowly than the standard square-root rate.

This is an exact theorem inside a static, competitive, constant-returns,
Cobb-Douglas, flexible-price economy with independent sector shocks. The U.S.
application is an illustrative extrapolation of network tail statistics, not a
structural estimate of observed aggregate volatility or a causal shock
decomposition.

## Environment, Agents, And Industry Object

There are `n` sectors, each containing identical competitive firms and producing
one differentiated-by-sector good. Sector output can be consumed or used as an
intermediate input. Production in user sector `i` is

```text
x_i = z_i^alpha l_i^alpha
      product_j x_ij^((1-alpha) w_ij),
```

where `w_ij` is supplier `j`'s share in user `i`'s intermediate bundle. Rows of
`W` are users and columns are suppliers; every row sums to one. The common
primary-factor share is `alpha`. Sector log-productivity shocks
`epsilon_i = log z_i` are mean zero, mutually independent, and have variances
uniformly bounded above and away from zero as the sector count changes.

A representative household supplies one unit of labor inelastically and has
symmetric Cobb-Douglas preferences across sector goods. An `n`-dependent
utility normalization holds expected log output comparable across hypothetical
levels of disaggregation. Firms and the household take prices and the common
wage as given; all goods and labor markets clear.

There is no time, capital, investment, labor reallocation, nominal rigidity,
markup, inventory, financial constraint, trade, policy rule, aggregate shock,
or shock-identification problem. The only interaction is intermediate-input
demand. Under Cobb-Douglas and competition, a negative supply shock propagates
downstream through customer costs. It does not generate the upstream demand
failure discussed informally in the introduction; the source explicitly names
monopolistic competition as a needed extension for two-way propagation.

The theory considers a *sequence* of economies as `n` rises. This is interpreted
as finer disaggregation with the same fixed aggregate labor endowment, not
economic growth through the addition of productive sectors. Statements about
rates such as `n^(-1/2)` are asymptotic statements across that hypothetical
sequence, not time-series dynamics.

## Competitive Equilibrium And Influence Vector

Let real aggregate value added be the wage in units of the ideal consumption
price index. The competitive-equilibrium appendix derives

```text
y_n = log h = v_n' epsilon,

v_n = (alpha/n) [I - (1-alpha) W_n']^(-1) 1.
```

The inverse exists because `W` is row-stochastic and `1-alpha < 1`. It has the
convergent path expansion

```text
v_n' = (alpha/n) 1'
       sum_(k=0)^infinity (1-alpha)^k W_n^k.
```

Thus a sector receives direct final-demand weight plus the weights of all
downstream paths through which its output is embodied in other production. The
fixed-point form is

```text
v_n' = (alpha/n) 1' + (1-alpha) v_n' W_n.
```

Every element is positive and the weights sum to one. Appendix B further shows

```text
v_i = p_i x_i / sum_j p_j x_j.
```

The influence vector is therefore the vector of *normalized total sales
shares*. This normalization matters: total sector sales include intermediate
transactions and are not the same object as final-demand shares or unnormalized
Domar weights relative to GDP. In this source's Cobb-Douglas equilibrium, the
network centrality, normalized sales share, and aggregate shock weight coincide.
That equivalence need not survive markups, non-unit substitution, nominal
frictions, factor constraints, or dynamics.

With independent sector shocks,

```text
sd(y_n) = sqrt(sum_i sigma_i^2 v_i^2)
        = Theta(||v_n||_2).
```

This is an exact variance expression under independence. It does not include a
shock covariance matrix; correlated sector shocks or an aggregate component
would add cross terms and change the interpretation.

## Law Of Large Numbers And Dominant Sectors

A sequence has a dominant sector when `||v_n||_infinity = Theta(1)`: the largest
normalized sales/influence weight remains bounded away from zero under finer
disaggregation. Theorem 1 states that aggregate output converges to its mean in
probability if and only if the sequence has no dominant sector. A star-like
network is sufficient, but not necessary, for dominance.

This is more precise than saying “central sectors matter.” The relevant object
is equilibrium influence, not raw supplier degree. Both a disconnected economy
and a complete symmetric network diversify at the standard rate; intermediate
network structures can concentrate influence.

Theorem 2 shows that the correct scale for the asymptotic distribution is
`1/||v_n||_2`, not necessarily `sqrt(n)`. Normality follows automatically for
normal shocks, or more generally if no individual influence is large relative
to the Euclidean norm. If the largest relative influence does not vanish and
sector shocks are nonnormal, a limiting distribution, when it exists, is
nonnormal and retains the sector shock distribution.

## First- And Higher-Order Network Bounds

The weighted supplier outdegree is

```text
d_i = sum_j w_ji.
```

It sums supplier `i`'s shares across all customer rows. Theorem 3 gives lower
bounds linking aggregate volatility to the dispersion of this degree sequence.
For a power-law outdegree tail with shape `beta` between one and two, volatility
cannot decay faster, up to an arbitrarily small exponent adjustment, than

```text
n^(-(beta-1)/beta).
```

These are lower bounds on asymptotic decay, not equalities for a finite observed
economy. A heavy-tailed degree sequence is sufficient for slow diversification,
but first-order degrees do not determine the whole network.

The precursor demonstrates this with networks having identical degree
sequences but different common-supplier structure. It defines second-order
degree

```text
q_i = sum_j d_j w_ji
```

and an interconnectivity coefficient that is high when important customer
sectors share suppliers. Theorem 4 adds this second-order term to the lower
bound. Corollary 2 implies that a power-law second-order-degree tail with shape
`zeta` in `(1,2)` yields the analogous lower bound

```text
n^(-(zeta-1)/zeta).
```

If `zeta < beta`, higher-order structure gives the tighter bound. Theorem 5
extends the construction to arbitrary path order. These results establish that
one-step supplier centrality is not a sufficient network diagnostic.

For balanced networks with uniformly bounded maximum outdegree and a
sufficiently high labor share, the standard `n^(-1/2)` decay returns. The
network therefore does not mechanically amplify every independent shock:
unbalanced influence is the discriminating structure.

## U.S. Input-Output Illustration

The precursor uses the 2002 BEA commodity-by-commodity direct-requirements
table with 423 commodities. The model `W` is row-normalized, while the raw
requirements table excludes value added and does not satisfy the same row-sum
normalization; the paper renormalizes and reports that its qualitative results
are similar without renormalization. A local implementation must still audit
the raw-table orientation because the model stores users by rows and suppliers
by columns while conventional BEA displays may differ.

Among 407 commodities with nonzero first- and second-order degree, the source
fits the top 20 percent of each empirical tail. Linear estimates are about
`beta=1.47` for first-order degree and `zeta=1.29` for second-order degree;
alternative rank and kernel estimates are similar. It adopts rounded values
1.5 and 1.3 for illustration.

The source explicitly warns that only one finite U.S. matrix is observed. It
then speculates that its tail shapes persist along a hypothetical sequence of
finer economies. The second-order value gives the *lower-bound* scaling exponent
`(zeta-1)/zeta`, approximately 0.23, versus about 0.33 from first-order degree.

For a back-of-the-envelope scale, it combines average log-value-added
volatility 0.219 across 459 four-digit manufacturing industries with an assumed
2,295-sector whole economy. Standard square-root diversification gives about
0.005 aggregate volatility; applying the illustrative `n^(-0.23)` scaling gives
about 0.037. The paper calls this suggestive and not a substitute for systematic
econometric and quantitative investigation.

The 0.037 number is not an estimate of U.S. GDP volatility caused by sector
shocks. It combines a lower bound, a one-matrix tail extrapolation, manufacturing
volatility, and a constructed whole-economy sector count. It has no uncertainty
interval for that compound exercise.

## Tail Events

The precursor separates variance near the mean from large deviations. Under
normal sector shocks, the Euclidean norm of the influence vector governs both
aggregate variance and the exponential rate of tail-event probability. Under
symmetric exponential-tailed shocks, the maximum influence norm instead
governs large deviations. Consequently, two economies with similar aggregate
variance can have different tail risk, and network structure can make thin-
tailed sector shocks resemble heavy-tailed aggregate outcomes.

This is a distributional theorem in the static model, not evidence that actual
industry productivity shocks follow the assumed tails or that a particular
historical crisis was a network cascade.

## Default And Assumption Audit

| Choice | Provenance | Why used | Failure mode | Status |
| --- | --- | --- | --- | --- |
| common `alpha` | tractable static model | isolates network influence | sector factor intensity can alter weights and rankings | analytical baseline |
| symmetric final demand | source normalization | removes final-demand heterogeneity | makes network the only source of influence dispersion | mechanism isolation |
| Cobb-Douglas inputs | source model | exact equilibrium and path inverse | unit substitution and no bottleneck behavior | restrictive baseline |
| competition | source model | sales/influence equivalence | removes markups and upstream demand cascades | restrictive baseline |
| independent shocks | central variance contract | isolates propagation from covariance | common or correlated shocks change variance and attribution | identifying assumption |
| one 2002 network | available BEA illustration | empirical grounding | cannot reveal an asymptotic sequence | speculative bridge only |
| top-20-percent tail | source empirical choice | simple Pareto fit | exponent depends on cutoff and classification | sensitivity risk |
| 2,295 sectors | source extrapolation | whole-economy scale calculation | constructed count is not observed model resolution | illustration only |

## Answer To The Discriminating Test

Network position adds an exact aggregation weight in the static flexible-price
benchmark: a sector's normalized sales/influence centrality determines how its
independent shock affects aggregate value added. Direct supplier degree is not
enough; all downstream paths and common-supplier structures matter. A balanced
network restores standard diversification, while dominant or heavy-tailed
influence can make sector shocks aggregate.

The static abstraction removes nearly every object needed for a full industry-
response study: time, persistence, capital, adjustment, labor mobility,
nominal rigidity, aggregate shocks, empirical shock identification, named
policy disturbances, and the receiving-industry response matrix. It explains
*aggregate influence of shock origins*, not dynamic incidence across industries.

Compared with FSW, it cleanly identifies the network aggregation operator but
does not estimate shock shares. Compared with PSW and Rubbo, it supplies the
flexible-price centrality benchmark whose weights those nominal models alter.
Its U.S. application supports the plausibility of asymmetric higher-order
structure, not a calibrated claim that networks explain observed business
cycles.

## Project Mapping And Non-Claims

The precursor is the strongest completed analytical source for static supply-
network influence, normalized sales weights, diversification, and higher-order
centrality. It is a mechanism anchor, not a dynamic DSGE benchmark. The 2012
four-author publication remains unread, so this note makes no exact claims
about that version.

Nothing in this note authorizes model construction, calibration, simulation,
estimation, benchmark selection, or a novelty claim. The historical S1 static
tools remain partial-equilibrium teaching utilities unless separately aligned
to this exact competitive equilibrium; they are not publication replication.
