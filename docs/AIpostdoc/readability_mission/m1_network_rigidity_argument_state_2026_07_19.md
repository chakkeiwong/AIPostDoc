# M1 Network-Rigidity Argument State

Date: 2026-07-19

Status: `FROZEN_BEFORE_M1_PROSE`

## Reader Task

A macroeconomist who has not read the dossier must be able to explain why a
production network plus an average measure of price rigidity does not determine
heterogeneous industry responses.  The reader must identify the evidence that
successively changes that explanation and the smallest later comparison that
could discriminate the remaining mechanisms.

## Live Puzzle And Stakes

Take two industries exposed to the same nominal-demand disturbance.  One may
expand because its own price is sticky; another may expand because it supplies a
sticky customer; a third may contract because expenditure switches toward the
sticky part of the economy.  A network identifies the paths along which these
forces can travel.  It does not determine which force travels, its sign, or how
large the quantity response will be.

The scientific stake is model discrimination.  If network position, sector
count, or mean adjustment frequency is treated as a sufficient explanation, a
model can match an industry ranking for the wrong reason and still look
mechanism-rich.

## Competing Explanations At Entry

1. `fixed_exposure_plus_average_rigidity`: industry responses are largely
   determined by network centrality and one representative rigidity statistic.
2. `bundled_nominal_real_network_margins`: sectoral prices, materials,
   investment demand, capital, and factor mobility jointly generate the
   response, so no single margin has yet been isolated.
3. `state_selection_and_distribution`: the distribution and endogenous timing
   of price adjustment matter beyond the mean frequency.
4. `rigidity_inside_propagation`: nominal rigidity changes the propagation
   operator itself, so network and pricing mechanisms cannot be ranked as
   additive independent explanations.

The chapter begins with explanation 1 as the tempting shortcut.  Each later
turn either rejects it or makes it more conditional.

## Belief-Update And Necessity Chain

| Turn | Reader belief before | Evidence and equation role | Belief after | Why the next turn is necessary |
| --- | --- | --- | --- | --- |
| Accounting boundary | A detailed input-output matrix may be enough to rank responses. | The Leontief inverse maps direct and higher-order exposure; Domar weights map final demand to gross sales; the gross-output/value-added identities separate accounting objects. | The network locates exposure but is not an impulse response, welfare object, or behavioral law. | A complete equilibrium model is needed to show how prices, quantities, and factors move along the paths. |
| Bundled equilibrium | Once a rich multisector DSGE is specified, its sectoral pattern reveals the mechanism. | BCRM combines relative-price demand, materials, investment networks, capital adjustment, sectoral Rotemberg costs, factor reallocation, and a money-growth shock; heterogeneous sectoral responses coexist with aggregate similarity. | Industry detail contains information hidden by aggregation, but BCRM identifies the mechanisms jointly and has material empirical vetoes. | The nominal component must be isolated more sharply: what aspect of price adjustment matters beyond a sectoral coefficient? |
| State selection | Average adjustment frequency is an adequate summary of sectoral nominal rigidity. | Nakamura--Steinsson match both frequency and absolute price-change size; endogenous adjustment selection and intermediate-input complementarity change non-neutrality, signs, and comovement. | Mean frequency is not sufficient; even the headline heterogeneity result changes under a median-frequency comparator. | The source uses CPI-style groups and a symmetric roundabout input mix, so a bilateral production network is still needed to show how heterogeneous rigidity changes propagation. |
| Interaction | Network centrality and nominal rigidity can be measured separately and then added. | Rubbo replaces the real inverse with a rigidity-adjusted inverse and derives vector Phillips curves, an index-specific aggregate slope, a divine-coincidence index, and network-relative-price welfare terms. | Rigidity changes the network operator and policy-relevant aggregation.  A sticky central supplier is not equivalent to a sticky peripheral supplier. | The remaining question is whether this interaction survives a common shock, industry definition, observable contract, and nested pricing/factor closures. |

## Decisive Equations And Exposition Obligations

| Object | Role | Required reader explanation | Assumptions or boundary |
| --- | --- | --- | --- |
| `L=(I-Omega)^{-1}` | exact accounting inverse and convergent path expansion | It says who is connected through paths, not how an equilibrium shock changes quantities. | user-by-supplier orientation; `rho(Omega)<1` for the Neumann series. |
| BCRM consumption, production, material, investment, price-cost, policy, and SMM equations | source model blocks and estimator | They show why the reported response bundles relative prices, materials, capital demand, factor mobility, nominal adjustment, and historical shock identification. | six broad SIC sectors; common CES elasticity; money-growth shock; log-linear solution; model and moment conditional estimates. |
| Nakamura--Steinsson production, demand, nominal-demand, perceived-law, and marginal-cost equations | source nonlinear pricing mechanism | Endogenous selection into adjustment makes the distribution of price gaps and shock sizes part of rigidity; roundabout inputs make desired prices mutually dependent. | CPI-style groups rather than production industries; common input share; no local numerical reproduction or uniqueness proof. |
| `(I-Omega Theta)^{-1}` | source rigidity-adjusted propagation operator | The same path has a different nominal effect when supplier stickiness changes, so real centrality and nominal centrality differ. | Calvo pricing; constant returns; efficient steady state; mobile labor; no dynamic capital. |
| Rubbo vector Phillips curve and welfare summary | source equilibrium and approximate welfare relations | Cross-industry expected inflation and relative-price wedges affect current inflation and welfare; one aggregate rate cannot generally repair the whole vector. | source-specific transformations and operators; second-order welfare approximation; calibrated, not locally reproduced. |

## Source And Inference Boundary

Source results:

- BCRM's model structure, reported sectoral impact responses, aggregate
  comparator similarity, and stated empirical failures.
- Nakamura--Steinsson's reported non-neutrality table, state-selection logic,
  and input-induced sign/comovement result.
- Rubbo's rigidity-adjusted inverse, vector Phillips-curve construction,
  divine-coincidence result within its assumptions, reported slopes and welfare
  losses, and in-sample inflation-index evidence.

Cross-source inferences:

- average rigidity cannot be a general structural summary of networked industry
  response;
- a network and a pricing block cannot generally be interpreted as independent
  additive mechanisms;
- aggregate fit can conceal industry-level mechanism failure;
- a credible comparison must hold the shock, industry object, outcome, network,
  and factor closure fixed while changing the pricing mechanism.

Unresolved questions:

- whether the same response ordering survives a modern externally identified
  monetary disturbance;
- whether state-dependent pricing and a detailed bilateral production network
  produce the same interaction as Rubbo's Calvo system;
- how capital, labor immobility, durability, and time-varying markups change the
  result;
- whether source code and numerical results can be reproduced.

## Content-Preservation Map

| Dossier unit | M1 destination | Preservation requirement |
| --- | --- | --- |
| Section 2, research-question objects and unstable sector definition | opening puzzle and conclusion | preserve five-object research boundary and warning that sector count is not adequacy. |
| Section 3, equations (1)--(3) | accounting turn | preserve matrix orientation, convergence condition, Domar/gross-sales meaning, and gross-output/value-added distinction. |
| Section 4, equations (4)--(11), results, and veto | bundled-equilibrium turn | preserve all model blocks, money-growth and SMM boundaries, reported impact responses, aggregate similarity, and empirical failures. |
| Section 5, equations (12)--(16), table, results, and veto | state-selection turn | preserve sector-definition warning, nonlinear solution boundary, comparator dependence, input sign result, and empirical/numerical limits. |
| Section 6, equations (17)--(25), results, and veto | interaction turn | preserve rigidity-adjusted inverse, vector Phillips curve, index and welfare results, calibrated magnitudes, and theorem/code boundaries. |

The output may be longer than the source slice.  No content may be deleted merely
to reduce page count.  Repetition can be consolidated only when the source and
assumption boundary remains explicit.

## Research Action And Falsifier

The next scientific action, after a later PI research-question decision and
without authorization from this writing lane, would be a nested comparison that
holds fixed the identified shock, industry definitions, input-output matrix,
observables, and real-factor closure while changing only the nominal block:

1. homogeneous Calvo rigidity;
2. heterogeneous Calvo rigidity using the full distribution rather than its
   mean;
3. a state-dependent pricing counterpart matched to both frequency and size;
4. only then, separately add capital or labor-mobility differences.

The nominal-network interaction is weakened if those nested changes leave the
industry quantity, price, and wage response vector essentially unchanged, or if
the apparent interaction disappears once sector definitions and the shock are
held fixed.  The comparison is invalid rather than negative if the shocks,
observables, matrices, or factor closures differ across arms.

## Frozen M1 Vetoes

- paper names remain the load-bearing section outline;
- transitions or callout boxes are added while the belief-update chain remains
  implicit;
- equations or source caveats are removed to make the artifact shorter;
- a source result is relabeled as a cross-source conclusion;
- Rubbo's Calvo/mobile-labor result is generalized to state-dependent pricing,
  immobile labor, or dynamic capital without a derivation;
- compilation or this sidecar is presented as the reader-facing repair;
- the chapter authorizes model construction or benchmark selection.
