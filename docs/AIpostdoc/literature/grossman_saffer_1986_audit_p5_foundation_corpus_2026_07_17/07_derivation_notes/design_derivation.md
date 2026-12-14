# Source-Led Design Reconstruction

Let `pi_ist = deaths_ist / population_ist` denote motor-vehicle mortality
probability for age group `i`, state `s`, year `t`. Paper equations (1)-(3)
motivate a reduced form in prices,
legal access, resources/preferences, and accident-environment controls. The
empirical logistic form implies

```text
log(pi_ist / (1-pi_ist)) = alpha_i + X_st beta_i + u_ist.
```

The left-hand side and WLS weight are constructed objects, not regressors. The
paper estimates the equation separately for ages 15-17, 18-20, and 21-24. Its
WLS weight is proportional to `sqrt(n_ist * pi_ist * (1-pi_ist))`, where
`n_ist` is the relevant age-group population. State and year identify each
panel row. The three Table 2 design families are:

1. core policy and accident-environment controls plus year effects;
2. family 1 plus religion and wet-county drinking-sentiment proxies;
3. family 1 plus 47 state effects, excluding the sentiment proxies.

The preferred policy reconstruction uses the ages 18-20, specification 2-B2
coefficients. For each state-year row it computes a fitted logit probability,
then aggregates with person-period weights

```text
w_st = population_18_20_st / sum_{s,t} population_18_20_st
mortality_per_100000 = 100000 * sum_{s,t} w_st * fitted_probability_st.
```

The legal-age intervention replaces legal age with 21 and border age with
zero. Equations (7)-(9) replace the real beer-tax input using nominal state
tax, the historical $0.64 or counterfactual $2.09 Federal case tax, and CPI
ratios on the paper's 1951/1967 bases. The actual and counterfactual fitted
probabilities must otherwise use the same source-identical panel and fitted
coefficient vector.

This reconstruction specifies the estimator, transformations, interventions,
and required columns only. It does not calculate estimates because the source-
identical historical panel and complete transformation appendix are missing.
