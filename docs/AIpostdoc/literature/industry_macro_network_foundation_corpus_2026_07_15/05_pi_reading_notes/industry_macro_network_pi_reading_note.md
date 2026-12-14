# PI Technical Reading: Industry-Macro Production Networks

Date: 2026-07-15

## Research Interpretation

“Effects of macroeconomic factors for different industries” has two distinct
scientific components:

1. identify common macro shocks and sector-specific shocks; and
2. propagate those shocks through heterogeneous technologies and input-output
   linkages.

A panel regression can address conditional correlations and forecasting. It
cannot by itself deliver structural counterfactuals when supplier costs,
customer demand, capital, and prices jointly adjust. The selected foundation is
therefore a multisector structural model with an empirical factor layer.

## Foerster-Sarte-Watson

FSW first estimate an approximate factor model for industrial production, then
show why raw common factors can overstate aggregate shocks: idiosyncratic shocks
become cross-sectionally correlated after input-output propagation.

Their sector `j` technology uses capital, labor, and material inputs supplied by
sector `i`. Their matrix `Gamma[i,j]` is supplier-by-user: row sums measure
“sell-to” importance and column sums measure a user's material intensity. Log
productivity follows a random walk. The generalized model yields sectoral output
growth

```text
X_t = Phi X_{t-1} + Pi epsilon_t + Xi epsilon_{t-1}.
```

Structural productivity innovations decompose as

```text
epsilon_t = Lambda_s S_t + v_t,
```

where `S_t` are aggregate shocks and `v_t` are mutually uncorrelated sectoral
shocks. This produces an approximate-factor reduced form, but the reduced-form
uniquenesses are cross-sectionally dependent because the network propagates
`v_t`.

The exact special case reported in equation (9) has no labor, full capital
depreciation, and log preferences:

```text
Pi  = (I - Gamma')^{-1}
Phi = Pi diag(alpha)
Xi  = 0.
```

This special case is the executable S1 dynamic block. It is not the full FSW
calibration. FSW's generalized calibration uses quarterly `beta=0.99`,
`delta=0.025`, `sigma=1`, and `psi=1`, 117 industrial sectors, capital shares,
and BEA input-use shares. Those values are source facts, not inherited defaults
for the new empirical model.

FSW's quantitative finding is also a warning: input-output linkages alone
generate some comovement but fall well short of U.S. industrial-production
comovement; aggregate factors remain needed. The new model must therefore allow
both common and sector-specific shocks rather than selling the network as a
complete explanation.

## Acemoglu-Ozdaglar-Tahbaz-Salehi

The paper uses a static competitive Cobb-Douglas economy. Its matrix `W[i,j]`
uses rows as users and columns as suppliers, the transpose of the local S1
storage convention. With labor share `alpha`, log aggregate value added is

```text
y = v' epsilon,
v = (alpha/n) [I - (1-alpha) W']^{-1} 1.
```

The influence vector equals equilibrium sales shares and a Katz-Bonacich/
PageRank-like centrality. It captures all direct and higher-order downstream
paths. This result justifies reporting aggregate exposure weights and network
spillovers, not only bilateral links.

The authors explicitly restrict the model to competitive Cobb-Douglas
technologies. In that environment a supply shock propagates downstream, not
upstream. Upstream demand effects, markups, inventories, and input bottlenecks
require extensions rather than reinterpretation of the same equation.

## Carvalho

Carvalho restates the static model and maps it to detailed U.S. input-output
data. Production recipes are rows of a user-by-supplier matrix; the Bonacich
centrality weights coincide with aggregate-output influence weights. The paper
documents two empirical implications relevant to later validation:

- sectors closer in network distance should comove more; and
- central sectors' productivity should comove more with aggregate output.

It also makes the main convenience assumption explicit: Cobb-Douglas imposes a
unit elasticity of substitution across intermediate inputs. Atalay is cited as
evidence of stronger complementarity at two-digit industry aggregation. A CES
or bottleneck variant is therefore a priority robustness extension, not an S1
default.

## Scientific Verdict

The correct architecture is modular:

```text
common and sectoral shock identification
-> production-network propagation
-> industry-specific capital/labor/price blocks
-> aggregation and observable mapping
```

S1 can validate only the second block and its interface with a transparent
shock decomposition. Interest rates, monetary policy, credit, fiscal demand,
exchange rates, energy prices, and trade shocks require explicit behavioral
channels and cannot be relabeled productivity shocks without changing the
scientific question.

