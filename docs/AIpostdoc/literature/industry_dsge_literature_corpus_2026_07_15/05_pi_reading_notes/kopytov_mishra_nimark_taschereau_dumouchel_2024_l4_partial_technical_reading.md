# Kopytov, Mishra, Nimark, And Taschereau-Dumouchel (2024): L4 Partial Technical Reading

Date: 2026-07-17

Status: `L4_UNCERTAINTY_NETWORK_REORGANIZATION_PARTIAL_TECHNICAL_UNIT_MAIN_TEXT_AND_ADDITIONAL_MATERIAL_BLOCKED`

## Identity And Source Boundary

- Alexandr Kopytov, Bineet Mishra, Kristoffer Nimark, and Mathieu
  Taschereau-Dumouchel, *Endogenous Production Networks Under Supply Chain
  Uncertainty*.
- *Econometrica* 92(5), 1621--1659, DOI `10.3982/ECTA20629`.
- Technically inspected official source: 23-page Econometrica supplement,
  `03_code_and_replication_sources/kopytov_mishra_nimark_taschereau_dumouchel_2024_official_materials/kopytov_et_al_2024_econometrica_supplement.pdf`.
- Supplement SHA-256:
  `8672b5a9cb7574db8e27fd9ae946fc045a825101fe020524271453e1e4439807`.

The main article remained membership/subscription gated. OpenAlex's HKU green
route and a guessed bitstream route returned Cloudflare challenge pages; the
SSRN delivery route returned 403. The supplement also cites a separate
*Additional Material* working paper for several omitted proofs and extensions,
which was not recovered. This is therefore a technically partial source unit,
not a full-paper reading.

## Why It Changes Candidate 3

Cacciatore--Candian and the current Candidate 3 use a fixed historical
requirements matrix to propagate uncertainty. This source makes the production
network itself an equilibrium choice. Firms can respond to uncertainty by
changing suppliers, so supplier/customer exposure and Domar importance can be
post-treatment outcomes rather than fixed propagation coefficients.

The unit does not prove that a fixed 2007 matrix is wrong for a monthly local
projection. It proves that fixed-network interpretation is a substantive
restriction requiring a horizon- and episode-specific stability check.

## Model Objects Recovered From The Official Supplement

For a given input-share network `alpha`, the supplement's Lemma 1 gives source
equations (12)--(13):

```text
p(alpha) = -L(alpha) [epsilon + a(alpha)],
y(alpha) = omega(alpha)' [epsilon + a(alpha)].
```

`L(alpha)` is the Leontief inverse, `a(alpha)` collects endogenous productivity
shifters from input technique choice, and `omega(alpha)` is the Domar-weight
vector. Sectoral productivity is random and firms choose techniques before its
realization.

Lemma 2 rewrites the sector-`i` technique choice as

```text
alpha_i* in argmax a_i(alpha_i) - sum_j alpha_ij R_j(alpha*),
R(alpha*) = E[p(alpha*)] + Cov(p(alpha*), lambda(alpha*)).
```

`R_j` is a risk-adjusted input price, not merely the expected supplier price.
The covariance with the household stochastic discount factor raises the
effective cost of suppliers whose prices are high in bad states. This is the
formal channel behind substitution toward more stable suppliers even when
their expected prices are higher.

The supplement proves existence, uniqueness, and efficiency under its stated
environment. The planner chooses the network to maximize

```text
W(alpha, mu, Sigma)
  = E[y(alpha)] - 0.5 (rho - 1) Var[y(alpha)].
```

The representative household's risk aversion therefore determines the trade-
off between expected log output and output risk. This welfare expression is
specific to the source's representative-agent/lognormal setup; it is not a
generic welfare formula for all production networks.

## Comparative Statics

Proposition 2 proves that sector `i`'s equilibrium Domar weight is weakly
increasing in its expected productivity `mu_i` and weakly decreasing in its own
productivity variance `Sigma_ii`. A more volatile supplier becomes less
important in the equilibrium network.

Proposition 3 writes the response of equilibrium Domar weights to a belief
change `gamma` as

```text
d omega / d gamma = -H^{-1} dE / d gamma,
```

where the impulse in risk-adjusted productivity propagates through a negative-
definite network-response matrix `H`. The network response therefore changes
both expected output and output variance relative to a fixed-network
calculation.

Proposition 5 applies an envelope result to welfare: for a marginal belief
change, the welfare derivative can be evaluated holding the equilibrium
network fixed. This does not mean the network is behaviorally fixed. It means
the first-order network-choice effect is zero at the optimum for the welfare
derivative, while output and variance responses still contain network
reorganization terms.

Proposition 6 proves that expected log GDP is largest when productivity
uncertainty is zero. Network reorganization can lower macroeconomic volatility,
but it does so by giving up expected output. This is a level-risk trade-off, not
Bloom's pause--rebound investment mechanism and not Cacciatore--Candian's
precautionary-price mechanism.

## Calibration And Data

The supplement's calibration uses a consistent 37-sector annual U.S. IO panel
for 1948--2020 based on Vom Lehn--Winberry data, BEA input-output tables, and
Fernald TFP. Observed input shares have mean `0.0128`, time-series standard
deviation `0.0048`, and a reported coefficient of variation `0.37` for the
typical share.

The sectoral productivity state follows a random walk with drift. Its
time-varying covariance is estimated with exponentially weighted past
innovations; the decay parameter is tied to sectoral GARCH estimates and is
reported as `0.47`. Risk aversion and sector technique-curvature parameters are
estimated by indirect inference, targeting normalized input-share time series
and aggregate consumption growth. Particle-swarm optimization produces a
reported risk-aversion estimate `rho=4.27`.

These choices are consequential defaults and estimates conditional on the
source model. The supplement says the system is strongly overidentified but
does not supply a conventional statistical acceptance claim in the inspected
text. The time-varying covariance estimate can mix uncertainty with model
residual and TFP-measurement error.

## Quantitative Fit And Counterfactuals

The calibrated model reports:

- correlation of average model and data Domar weights: `0.96`;
- average Domar weight: data `0.047`, model `0.032`;
- time-series standard deviation of Domar weights: data `0.0050`, model
  `0.0021`;
- correlation of Domar weights with own conditional productivity variance:
  data `-0.37`, model `-0.31`;
- consumption-growth volatility: data `2.65%`, model `2.73%`;
- cross-sector output-growth correlation fit: `0.44`.

The source explicitly notes that its model has no investment and fixed labor
supply, so consumption and aggregate TFP coincide and TFP volatility is
overpredicted. It suggests that investment could improve this margin. That is
a model limitation, not authorization to add an unreviewed investment block.

Relative to a fixed-network counterfactual, the baseline endogenous-network
economy reports `+2.12%` expected log GDP, `+0.13%` expected log-GDP standard
deviation, `+2.11%` welfare, and `+1.61%` realized log GDP. Relative to an
economy that knows the productivity realization before choosing the network,
baseline realized GDP is `0.54%` lower on average and the gap reaches about
`3%` during the Great Recession. These are calibrated model comparisons, not
causal empirical estimates.

## Relation To The Existing Uncertainty Sources

- **Versus Bloom:** supplier substitution is a network-composition response,
  not non-convex investment/labor inaction. There is no pause--rebound result in
  the inspected supplement.
- **Versus Cacciatore--Candian:** the network is an endogenous response rather
  than a fixed 2007 exposure map. The source has no sticky prices or PPI sign
  mechanism in the inspected material.
- **Versus Berger--Dew-Becker--Giglio:** uncertainty is a time-varying covariance
  of sector productivity rather than a news shock extracted from option
  prices. The calibration does not supply the expected-versus-realized
  volatility identification used by Berger et al.

These are distinct objects. None can be treated as a nested empirical
comparison without a common treatment, outcome, horizon, and network-vintage
map.

## L4 Consequence

The old Candidate 3 formulation, "add non-convex inaction to a fixed network
beyond precautionary pricing," is no longer decision-ready. It omits an already
published response margin: firms may reorganize supplier relationships when
uncertainty changes.

The candidate can survive only in a narrower empirical form:

> Conditional on a defensible industry second-moment treatment, are the dynamic
> responses carried by prices on a stable network, by within-link quantity
> inaction, or by changing supplier links and Domar importance?

That revision has a discriminating outcome, network rewiring, but it also raises
the data burden. Public annual IO panels may measure slow reorganization; they
do not automatically identify monthly supplier switching or separate belief
changes from realized productivity and first-moment news. If network weights do
not move at the relevant horizon, Kopytov becomes a long-run comparator and the
fixed-network short-run design survives. If they do move, fixed exposures are
post-treatment and the current mechanism comparison is misspecified.

## Official Code And Access State

The Econometric Society page exposes an open replication package at Zenodo DOI
`10.5281/zenodo.12004835`. The journal page states that the data and code were
checked for their ability to reproduce the paper and approved appendices. The
record contains one `276,823,958`-byte archive,
`replication_package_final.zip`, with MD5
`1173fa44d8568b4adbfd5aa7a14114a8` and a CC-BY-4.0 license. It was not
downloaded because that broad 276.8 MB package exceeds the current bounded
static-inspection scope. No code, optimization, data transformation, or model
counterfactual was executed.

## Technical Verdict

`FIXED_NETWORK_IS_A_TESTABLE_RESTRICTION_CANDIDATE_3_MUST_INCLUDE_OR_RULE_OUT_NETWORK_REORGANIZATION`

## Nonclaims

This partial unit does not establish full main-paper fidelity, exact primitive
definitions omitted from the supplement, code fidelity, causal network
rewiring, a valid monthly supplier-switching measure, invalidity of fixed 2007
weights, superiority of endogenous networks, an industry uncertainty shock, a
selected research question, or authorization to build a model.
