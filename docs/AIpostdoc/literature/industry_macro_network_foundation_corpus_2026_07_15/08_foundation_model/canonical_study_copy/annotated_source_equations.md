# Annotated Source Equations

## Production Shares

FSW Eq. (2) places `gamma_ij` on material `i` used by producer `j`. This is why
the stored matrix is supplier-by-user. Reading the same table as user-by-
supplier silently reverses the economic direction of shocks.

## Shock Decomposition

FSW Eq. (7) separates common shocks from mutually uncorrelated sectoral shocks.
This is not just notation: network propagation can make sectoral output
residuals correlated even when the underlying `v_t` are diagonal. A factor model
on raw output can therefore over-attribute network-induced comovement to
aggregate shocks.

## Restricted Dynamic Solution

FSW Eq. (9) is exact only for the cited special case: no labor, full capital
depreciation, and log preferences. S1 copies that sequence rather than claiming
the generalized FSW `Phi`, `Pi`, and `Xi` have been derived. The code rejects an
unstable `Phi` and labels every run as a baseline reconstruction.

The recovered article does not unpack whether “no labor” means zero labor share
or no endogenous labor choice in the cited Horvath special case, and the
companion technical appendix was not recovered. The code therefore treats the
residual after calibrated capital and material shares as a fixed primary-factor
share. It does not claim to have reproduced the full special-case production
derivation. Forcing the residual to zero makes `rho(Phi)=1` in the current toy
fixture, so that alternative would not satisfy the plan's decaying-IRF contract.

## Influence Vector

Acemoglu et al. Eqs. (4)-(5) show that aggregate log value added is a weighted
sum of micro productivity shocks, with weights equal to equilibrium sales shares
and recursive network centrality. With local supplier-by-user storage, the
transpose appearing in their user-by-supplier expression is absorbed by the
convention change.

## Static Additions

The final-demand and unit-cost blocks are local, source-compatible additions.
They answer useful diagnostic questions but do not constitute the full
household/firm equilibrium or the generalized FSW dynamic model.
