# Saijo 2025 L4 Technical Reading

Source identity: Hikaru Saijo, *Volatility Shocks in Networks*, author version
dated 21 January 2025, University of California, Santa Cruz. The earlier
public record is *Uncertainty Shocks in Networks*, SSRN 3662786 (2020). The
current author page and repository PDF control the technical reading here.

Reading state: `L4_TECHNICAL_READ_COMPLETE_CURRENT_AUTHOR_VERSION_PRE_UPDATE_VERSION_NO_CODE`

## Why this source can change Candidate 3

Candidate 3 asks whether an industry uncertainty response is carried by
precautionary pricing, non-convex within-link adjustment, or supplier rewiring.
Saijo is the closest fixed-network general-equilibrium uncertainty source
because it combines sector-level volatility measurement, input-output linkages,
nominal rigidity, and aggregate/sectoral outcomes. It can therefore close a
theoretical mechanism branch, but only if its treatment and response objects
are kept distinct from Cacciatore--Candian, Berger--Dew-Becker--Giglio, Bloom,
Kopytov et al., and Grigoris--Segal.

## Sources inspected

- Current 51-page author PDF, SHA-256
  `5c37dca0bae80a3921a6c4945c126a48aa779cb012ea21224ce8b0997362e7e4`.
- Pre-update 52-page author PDF, SHA-256
  `de11325987f35a2143de064030a8b98237f6e3a75f8c7a92ff3da233565b03bd`.
- Author webpage, repository tree, and bounded commit history, all captured in
  `03_code_and_replication_sources/saijo_2025_official_author_materials/`.
- No separate appendix, data archive, model file, or replication package was
  exposed on the checked author/repository routes. Nothing was executed.

## Research object and measurement

The empirical unit is a U.S. industry at roughly the three-digit NAICS level,
with 66 non-government sectors and a baseline sample from 2006:Q2 to 2022:Q1.
Sectoral gross output is from BEA quarterly series; capital is an annual BEA
net-stock quantity index interpolated to quarters using a cubic spline; hours
are BLS quarterly aggregate hours. The paper constructs a CES intermediate
input aggregate using BEA use-table shares and sets the input elasticity to
`epsilon_m = 0.1` from Atalay (2017). Factor shares, the input-output matrix,
and preference weights are averages of 2006--2020 use-table objects.

The constructed TFP object is

```text
z_i,t = log(y_i,t) - alpha_k_i log(k_i,t-1)
        - alpha_h_i log(h_i,t)
        - (1 - alpha_k_i - alpha_h_i) log(mtilde_i,t).
```

The annual capital interpolation and the imposed CES input aggregator are
measurement assumptions, not observed quarterly productivity. They matter for
the volatility object that is later treated as a shock.

## Volatility process and empirical evidence

Aggregate and sector-specific TFP components follow independent AR(1) laws
with stochastic volatility. The log standard deviations follow AR(1) processes;
the timing assumes firms know the next-period volatility. Parameters are
estimated separately by Bayesian random-walk Metropolis--Hastings with a
particle filter, using loose uniform priors for levels/trends/volatility means,
Beta priors for persistence, and Gamma priors for volatility-shock scales.
Posterior means are reported, but the source does not expose a convergence or
Monte Carlo error audit in the inspected paper.

The panel local projection is

```text
x_i,t+h = alpha_i + gamma_t + beta1_h eps_i,t
          + beta2_h eps_sigma_i,t + nu_i,t+h,   h = 0,...,3.
```

The regressors are particle-smoothed innovations, and the outcomes are sectoral
gross output and real prices. A one-standard-deviation volatility innovation
is associated with lower own output and higher own prices after a delay. This
is a descriptive conditional association: the latent volatility innovation is
estimated from a TFP object constructed from output, capital, hours, prices,
and input shares, and the same innovation is not externally instrumented.
The source imposes zero contemporaneous correlation between first- and
second-moment shocks, rather than demonstrating that this restriction is true.

## Agents, timing, and equilibrium

The quantitative model has a representative household with CES consumption
across sectors and CES aggregate labor. Firms are monopolistically competitive
intermediate producers with constant-returns production in capital, labor, and
CES intermediate inputs. Final-good firms are competitive. Sectoral prices are
Calvo-sticky and non-adjusters index to steady inflation. Capital accumulates
with quadratic investment adjustment costs; capital goods use a separate
fixed BEA capital-use matrix. A Taylor rule closes monetary policy.

The simplified analytical model sets log utility, perfect labor substitution,
zero capital, an informational one-period price lag, nominal-GDP targeting, and
i.i.d. sector shocks. These assumptions isolate the pricing mechanism but remove
capital, labor immobility, monetary transmission, and persistence that are
relevant to industry DSGE design. The full model restores these blocks and uses
risk-adjusted log-linearization to retain variance/covariance terms in the
Euler, capital-return, investment-adjustment, and Calvo pricing conditions.

In the simplified model, the sticky firm's reset price contains

```text
p*_i,t = E_{t-1}[MC_i,t] + 0.5 Var_{t-1}(MC_i,t)
          - Cov_{t-1}(MC_i,t, P_t).
```

With input-output linkages, nominal marginal cost is a linear combination of
sectoral TFP and input prices. The effective Leontief matrix is

```text
L = [I - (I - Xi) Atilde]^{-1},  Atilde = (1 - alpha_h) A.
```

The response of a sector's price to a volatility shock is a weighted sum of
the shocked sector's steady-state volatility, sticky shares, covariance terms,
and `L`-weighted direct and indirect supplier importance. This is the paper's
network precautionary-pricing multiplier. In the no-network counterfactual,
the aggregate response to sector-specific volatility becomes negligible; with
the network, the shock is stagflationary and activity contracts under the
reported monetary rule.

## Quantitative choices and results

The baseline fixes `beta = 0.998`, `delta = 0.025`, risk aversion `sigma = 1`,
labor substitution `nu = 1`, consumption substitution `epsilon_c = 1`, input
substitution `epsilon_m = epsilon_q = 0.1`, investment adjustment `kappa = 0.5`,
intermediate-good elasticity `theta = 21`, Taylor-rule coefficients
`rho_R = 0.5`, `phi_Pi = 2`, and `phi_Y = 0.05`. Price stickiness is imported
from Pasten et al. (2020)'s confidential BLS microdata. BEA use tables provide
production shares and the 1997 capital-flow table provides capital-goods shares.
These are calibrated defaults, not target-specific estimates of the candidate
question.

For the headline quantitative comparison, sector-specific volatility
innovations are represented by a common factor with estimated persistence
`rho_F = 0.44` and `R^2 = 0.20`. A two-standard-deviation common-factor shock
lowers output, consumption, investment, and hours while raising inflation and
the nominal rate. The cumulative output response is about `-0.20` percent,
versus `-0.04` percent for the aggregate-volatility comparison. The common
factor is therefore a multi-sector event, not the effect of one industry's
isolated volatility shock. The decomposition attributes most of the response
to nominal pricing bias; the no-IO and homogeneous-stickiness counterfactuals
show that network position and nominal heterogeneity matter for magnitude and
ranking.

## Candidate 3 verdict

| Decision field | Verdict |
| --- | --- |
| What Saijo establishes | A fixed-network multisector NK model can turn sector-specific TFP-volatility risk into stagflation through a variance/covariance pricing wedge; IO linkages amplify and spread the pricing response. |
| What the empirical panel establishes | Particle-smoothed volatility innovations co-move with lower own gross output and higher own price over a three-quarter horizon. |
| What is not equal | The constructed TFP-volatility innovation is not Cacciatore--Candian's residualized option-implied treatment or BDG's second-moment news, and the model innovation is not an externally identified empirical shock. |
| Mechanisms absent | No non-convex investment/labor inaction, observed action spells, supplier-share choice, or endogenous network rewiring. |
| Candidate-changing implication | The generic network precautionary-pricing theory branch is occupied. Candidate 3 must use one common treatment and direct price, action, and link outcomes to discriminate pricing, inaction, and rewiring. |
| Promotion veto | If a proposed contribution only adds a fixed-network precautionary-pricing model or a new volatility proxy, it is redundant or changes the estimand without a stated bridge. |
| Non-claim | The source does not identify causal uncertainty, validate the quantitative IRF, establish a DSGE benchmark for this project, or show that network links are stable at the relevant horizon. |

## Version and code boundary

The current author version was uploaded after a 2025-01-11 rename and a
2025-01-21 binary update. The earlier PDF uses the same model and broad result,
with differences in exposition and some numerical framing. The current version
is the source authority for claims above; the pre-update copy is retained to
make the public lineage auditable. The official repository has no matching code,
data, or appendix file. The paper's printed equations and figures were inspected
as source evidence only.

