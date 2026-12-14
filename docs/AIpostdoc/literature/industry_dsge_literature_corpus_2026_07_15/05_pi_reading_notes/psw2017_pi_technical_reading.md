# Pasten, Schoenle, And Weber (2017) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_WORKING_PAPER_WITH_EMBEDDED_ONLINE_APPENDIX_CODE_UNLOCATED`

## Source And Reading Boundary

This note reads Ernesto Pasten, Raphael Schoenle, and Michael Weber's NBER
Working Paper 23750, *Price Rigidity and the Origins of Aggregate
Fluctuations*. The local PDF has SHA-256
`f24aaea302b8aa08119b0ec7bed9177be02368170efb9fc753314e4ce64797e0` and
contains the 50-page main paper followed by a 14-page online appendix. The
reading covers the household and firm problems, sectoral shock and pricing
timing, monetary rules, analytical multiplier results, BEA/BLS construction,
341-industry calibration, Tables 1-4, appendix log-linearization and proofs,
and Tables A.1-A.3.

No official or author code repository was located in the bounded search, and
no data or calculation was executed. The confidential BLS PPI microdata are
not locally available. The NBER page confirms the working-paper identity and
an earlier revision, but the bounded search did not establish a later journal
version. This note therefore completes the local PSW2017 source unit as a
paper-and-embedded-appendix reading. It does not reproduce its numbers, certify
code fidelity, pass L2, or select the paper as a benchmark.

## Scientific Question And Answer

The paper asks whether cross-industry heterogeneity in price rigidity changes
the ability of idiosyncratic productivity shocks to generate aggregate
fluctuations. Its answer has two parts:

- heterogeneous rigidity changes a sector's *effective* size and network
  centrality, so physical GDP share or flexible-price influence is no longer a
  sufficient statistic for its aggregate importance; and
- in the baseline fixed-labor calibration with U.S. sector size, input-output
  structure, and PPI adjustment frequencies, the multiplier from independent
  sector productivity shocks to aggregate GDP volatility is 44.24 percent of
  the multiplier from a common aggregate productivity shock. This is 2.6 times
  the flexible-price multiplier and 2.2 times the homogeneous-Calvo multiplier.

The first part is an analytical mechanism result. The second is a calibrated
model result under a deliberately chosen comparator and monetary rule. It is
not an empirical decomposition of observed GDP variance and is not an
identified industry impulse-response study.

## Environment, Agents, And Timing

A representative household consumes a CES aggregate of sectoral goods,
supplies labor to sector-specific markets, owns firms, and trades a nominal
bond. Equations (1)-(8) define consumption aggregation, sectoral and
within-sector demand, labor supply, and the Euler equation. The consumption
aggregate `C_t` is interpreted as GDP or value added, not gross output.

Each of `K` production industries contains a continuum of monopolistically
competitive varieties. A firm combines labor and an intermediate-input CES
bundle using Cobb-Douglas technology,

```text
Y_jkt = exp(a_kt) L_jkt^(1-delta) Z_jkt^delta.
```

The sectoral productivity innovation `a_kt` is common to all firms in sector
`k`. In the analytical baseline it is i.i.d., mean zero, independent across
sectors, and has common variance. Current labor and intermediates produce
current gross output. There is no capital, investment, inventory, entry, or
financial state.

Industries differ in their steady-state final-demand shares, bilateral
input-output weights, and Calvo probabilities. Firms resetting in period `t`
choose one nominal price for final and intermediate customers. A fraction
`alpha_k` retains its previous price. This time-dependent pricing regime has no
menu-cost selection margin and treats measured PPI adjustment frequency as the
probability of adjustment after the shock.

The paper abstracts from monetary policy shocks. It studies constant nominal
GDP, constant GDP-deflator, Taylor-rule, and 50-month zero-lower-bound cases.
The main Table 1 uses a constant GDP-deflator target to remove the average-
rigidity scale effect and expose cross-sector rigidity heterogeneity.

## Industry And Network Objects

Final-demand weights are collected in `Omega_c`. The input-output matrix
`Omega` is row-normalized in the model: `omega_kk'` is supplier `k'`'s share in
the intermediate bundle used by customer industry `k`. Thus rows are users and
columns are suppliers. When multiplier equations are written as column-vector
maps, `Omega'` appears and supplier influence is measured by column sums of the
original user-by-supplier matrix.

The data pipeline combines the 2002 BEA make and use tables to create an
industry-by-industry supplier-to-customer revenue matrix, then normalizes it to
match the model input shares. The paper merges this network with sector GDP
shares and BLS PPI price-change frequencies. Starting from 407 detailed BEA
sectors, missing or non-market PPI coverage and classification limits leave 341
production industries.

This is a much more detailed production-industry object than BCRM's six SIC
divisions or Nakamura-Steinsson's CPI price groups. It is close to Rubbo's BEA
industry object, but uses 2002 accounts, a different PPI merge, no wage sector,
and a different equilibrium and outcome.

## Analytical Propagation Mechanism

The tractable model imposes log utility, fixed aggregate labor, a constant
nominal-GDP target, and a static pre-shock price-setting probability `lambda_k`
in place of full Calvo dynamics. Equations (23)-(26) give

```text
c_t = chi' a_t,

chi = (I - Lambda) [I - delta Omega' (I - Lambda)]^(-1) Omega_c,

sd(c_t) = ||chi||_2 v,
```

where `Lambda = diag(lambda_k)` and every sector shock has standard deviation
`v`. The multiplier `chi_k` is the response weight of aggregate value added to
sector `k`'s shock. The Euclidean norm is valid because the shocks are mutually
independent and equally volatile.

Without intermediate inputs,

```text
chi_k = (1 - lambda_k) omega_ck.
```

The paper's key size result is therefore a convolution: physical sector size
is discounted by its price responsiveness. Dispersion and covariance of
`(1-lambda_k) C_k`, rather than size alone, determine finite-`K` aggregate
volatility. Heterogeneous rigidity can amplify or attenuate sector shocks, and
can reverse which industries appear important. Because price flexibility is
bounded, rigidity alone does not overturn the central-limit decay rate when
all sectors are equally sized. It can alter the rate only through its joint
distribution with a fat-tailed real characteristic.

With equal final-demand shares and intermediate inputs, equations (28)-(31)
replace physical network centrality by rigidity-adjusted centrality. Modified
outdegree is, schematically,

```text
d_tilde_k = sum_j [(1-lambda_j)/(1-lambda_bar)] omega_jk.
```

A supplier is effectively central when it sells heavily to price-responsive
customers; higher-order centrality requires chains of price-responsive users.
Homogeneous rigidity penalizes order-`h` network influence by approximately
`(1-lambda)^h`. Heterogeneous rigidity changes both the dispersion of effective
centrality and its covariance with a sector's own flexibility. The theory is
therefore about an interaction, not an additive sum of "network" and "sticky
price" effects.

The embedded appendix derives the full log-linear aggregation, demand, labor,
production, marginal-cost, reset-price, and Taylor-rule system. Calvo pricing
adds dynamic responses,

```text
p_kt = (1 + beta + xi_k)^(-1)
       [xi_k mc_kt + beta E_t p_k,t+1 + p_k,t-1],
```

and the quantitative multiplier becomes the norm of the entire impulse-
response sequence, `sqrt(sum_tau rho_k,tau^2)`. The appendix also derives the
analytical multiplier and supplies proofs for Propositions 1-6. Proposition 6
is stated more tersely than the preceding network proof and inherits its
tail-distribution argument; it is not an independent finite-sample validation.

## Calibration And Comparator Construction

The model is monthly. The discount factor is `beta = 0.9975`, the across-sector
substitution elasticity is `eta = 0.5`, the within-sector elasticity is
`theta = 6`, and `delta = 0.5`, implying a steady-state intermediate share of
about 0.42 after the markup correction. Robustness raises `eta` to 1 and
`theta` to 11.

The mean monthly PPI adjustment frequency is 16.78 percent, with sector values
ranging from 2.74 to 96.47 percent. The three nominal comparators are:

1. fully flexible prices;
2. homogeneous Calvo pricing at the cross-industry average adjustment
   frequency; and
3. heterogeneous Calvo pricing at each industry's measured average frequency.

The homogeneous comparator is reasonable and transparent, but it is not unique.
It matches one arithmetic mean of frequencies, not a mean duration, median
frequency, transformed Phillips slope, or output-weighted effective rigidity.
The nonlinear interaction with the network means these alternatives need not
produce the same aggregate benchmark. The paper does not report the strong
comparator ladder suggested by Nakamura-Steinsson's mean-versus-median warning
or Rubbo's transform-before-averaging warning.

Five real configurations separately switch heterogeneity in final-demand
shares and input-output linkages. This nested table is a strong design feature:
it distinguishes rigidity alone, size alone, network alone, and their
interactions while holding the shock definition fixed.

`MODEL1` fixes labor supply and targets the GDP deflator. `MODEL2` allows an
inverse Frisch elasticity of 2 and sectoral labor segmentation. `MODEL3`
targets constant nominal GDP, `MODEL4` uses a Taylor rule, and `MODEL5` imposes
a 50-month zero lower bound before returning to the Taylor rule. These are
calibrated counterfactuals, not estimated policy regimes.

## Quantitative Results

Table 1 gives the main GDP-volatility multipliers. With U.S. final-demand
shares and the U.S. input-output matrix, the fixed-labor results are:

| Price regime | Multiplier relative to aggregate productivity shock |
| --- | ---: |
| flexible prices | 16.88% |
| homogeneous Calvo | 20.35% |
| heterogeneous Calvo | 44.24% |

Thus the headline heterogeneous-rigidity multiplier is 2.62 times the
flexible-price result and 2.17 times the homogeneous result. But the mechanism
is not simply "networks amplify." With equal sector sizes and the empirical
network, homogeneous rigidity reduces the multiplier from 8.01 to 5.42 percent,
while heterogeneous rigidity raises it to 16.35 percent. Average rigidity can
attenuate higher-order network paths even as cross-sector dispersion in
rigidity creates new effective centrality.

Elastic labor materially weakens the headline magnitude. In `MODEL2`, the full
heterogeneous result is 29.27 percent, versus 16.79 percent under flexible
prices and 19.11 percent under homogeneous Calvo. The corresponding ratios are
1.74 and 1.53, not 2.6 and 2.2. The paper explains this through wage responses
to the shocked sector and aggregate labor-market feedback. The qualitative
ranking survives, but the quantitative headline is conditional on the
fixed-labor baseline.

Alternative policy rules preserve the qualitative ordering. In the full-real-
heterogeneity row, the heterogeneous multiplier is 31.78 percent with constant
nominal GDP, 39.81 percent with the Taylor rule, and 45.26 percent in the
zero-lower-bound experiment. Table 3 reports analogous GDP-deflator
volatility. These policy comparisons do not include an identified monetary
shock; policy changes the propagation of real shocks.

Table A.3 replaces equal unit shock sizes with sector productivity processes
estimated from the CES-NBER manufacturing database. The full-network
heterogeneous multiplier remains larger: 36.94 percent versus 11.82 percent
under flexible prices and 13.49 percent under homogeneous Calvo. This is useful
robustness, but it does not provide a 341-industry observed shock distribution:
the estimation source is manufacturing, while the model includes services,
trade, finance, real estate, government-related, and other industries.

## Sectoral Results And What They Mean

Table 4 ranks industries by their squared contribution to the aggregate
multiplier. Under flexible prices with empirical sector size and network,
retail trade, real estate, wholesale trade, finance, and telecommunications
dominate. Under heterogeneous Calvo pricing, the leading industries become
monetary authorities and depository credit intermediation, petroleum
refineries, oil and gas extraction, automobile manufacturing, and wholesale
trade. The top five share rises from 73.66 to 93.33 percent.

This is strong evidence that rigidity can change the modeled *origins* of
aggregate fluctuations. It is not a full industry-response result. The table
ranks shocks by their contribution to aggregate GDP volatility; it does not
report the complete response vector of every receiving industry's output,
employment, investment, or price to each originating shock. Network centrality,
shock origin, and cross-industry incidence remain distinct objects.

The most striking ranking also requires caution. "Monetary authorities and
depository credit intermediation" becomes the largest origin under the full
heterogeneous calibration even though the shock is Hicks-neutral sector
productivity and the model contains no financial balance sheet or credit
mechanism. The ranking is a consequence of measured size, input purchases, and
price frequency inside this production model; it is not evidence that observed
banking shocks are well represented by its productivity innovation.

## Identification, Measurement, And Code Status

The BEA accounts discipline steady-state shares and the network. Confidential
BLS PPI microdata discipline industry-average price-change frequencies. These
are calibration inputs, not independent validation targets. The paper does not
estimate the DSGE system, identify sectoral technology shocks with external
instruments, match observed industry impulse responses, or test whether its
predicted high-multiplier sectors actually lead aggregate fluctuations.

The equal-variance headline is explicitly a propagation elasticity. Comparing
it with a common aggregate productivity shock provides a scale, but does not
show that sector shocks explain 44.24 percent of observed aggregate volatility.
Shock covariance is also shut down, so correlated sector shocks and common
components are outside the headline calculation.

No code package was captured or executed. The BEA/BLS merge, duplicate-industry
treatment, missing-price coverage, sectoral frequency aggregation, model
solution, and table production therefore remain paper-described rather than
locally code-aligned.

## Answer To The Discriminating Test

Holding the shock definition and the empirical production structure fixed,
heterogeneous price rigidity materially amplifies sectoral productivity shocks
relative to both flexible-price and homogeneous-rigidity comparators in the
paper's calibrated economy. The cleanest fixed-labor full-network comparison is
44.24 versus 16.88 and 20.35 percent. The interaction is visible separately in
the nested size/network counterfactuals and in rigidity-adjusted centrality.

The qualified answer is narrower than the headline:

- amplification is smaller with elastic sectoral labor;
- homogeneous rigidity is represented by one mean-frequency comparator;
- the main shock distribution is equal-variance and independent;
- the empirical shock-size robustness is manufacturing-based;
- sector rankings concern contributions to aggregate volatility, not the full
  receiving-industry response matrix; and
- the model is calibrated and unreplicated locally.

PSW2017 therefore supplies strong mechanism evidence that price rigidity can
reorder and amplify real network propagation. It does not establish the
empirical share of U.S. business cycles caused by sector shocks, identify an
industry causal response, or decide whether the project's final question
should concern technology rather than another macro disturbance.

## Project Mapping And Non-Claims

PSW2017 is the closest completed source so far to a detailed industry-level
interaction among sectoral shocks, price rigidity, and production networks. It
is consequently a serious candidate mechanism family for L4 comparison. It is
not yet a primary benchmark because it lacks capital and finance, treats price
adjustment as exogenous Calvo timing, has no externally identified shock design,
and focuses aggregate multipliers and shock origins rather than observed
industry response vectors.

Nothing in this note authorizes model construction, calibration, simulation,
estimation, benchmark selection, or a novelty claim.
