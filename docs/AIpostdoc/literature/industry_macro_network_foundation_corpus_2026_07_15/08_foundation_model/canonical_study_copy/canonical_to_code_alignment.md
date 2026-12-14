# Canonical To Code Alignment

| Source object | Code object | Test/diagnostic |
| --- | --- | --- |
| FSW `Gamma[i,j]` | `intermediate_shares[i,j]` | asymmetric-chain orientation test |
| FSW Eq. (7) | `compose_productivity_shock` | aggregate plus sectoral decomposition identity |
| FSW Eq. (9) `Pi` | `impact_matrix` | inverse residual and zero-network identity |
| FSW Eq. (9) `Phi` | `transition_matrix` | spectral-radius veto and manual matrix equality |
| FSW output-growth IRF | `productivity_irf` | recursion and decay checks |
| zero-network comparator | `without_network()` | direct/spillover reconstruction identity |
| Generalized FSW impact exposure, analogous to Acemoglu influence logic under his normalization | `aggregate_exposure` | `w' Pi epsilon = exposure' epsilon` identity; no unit-sum claim for arbitrary weights/shares |
| final-demand accounting | `final_demand_response` | `(I-A)x=f` residual |
| unit-cost propagation | `unit_cost_response` | `(I-A')p=-a` residual |
