# Technical Reading: Grossman-Saffer (1986)

## Question And Design

Grossman and Saffer ask whether youth motor-vehicle mortality is negatively
related to real beer excise taxes and legal drinking age. The study uses the
48 contiguous U.S. states from 1975 through 1981, giving 336 state-year rows
per regression. It estimates separate equations for ages 15-17, 18-20, and
21-24.

## Analytical Framework

Paper equations (1)-(3), printed page 6 (PDF ordinal page 8), define: an accident-fatality
probability as a function of alcohol consumption and other variables; alcohol
demand as a function of price and resources/tastes; and the resulting reduced
form probability after substituting demand into the accident relationship.
This is motivation for a reduced form, not an identified structural alcohol-
demand estimate.

Section III defines a border-age exposure, equation (4), on printed page 12
(PDF ordinal page 14), based on positive
own-state/border-state drinking-age differences weighted by border-county
population. The empirical mortality probability is logistic, equation (5),
on printed page 15 (PDF ordinal page 17), and the log odds are linearized in
equation (6) on printed page 16 (PDF ordinal page 18). The paper states that
equation (6) is estimated by weighted least squares with weights based on
age-specific population and the mortality probability.

Table 2 reports three specification families for each age group: controls
without drinking-sentiment proxies; controls including religion/wet-county
proxies; and state fixed effects excluding those proxies. All include year
indicators for 1975-1980. The paper emphasizes the second, sentiment-control
specification and presents the state-fixed-effect model as an alternative with
multicollinearity concerns.

## Policy Simulation Object

The policy simulations on printed pages 23-27 (PDF ordinal pages 25-29) are
restricted to ages 18-20. For each of the 336 state-year observations the paper
uses the fitted logit to compute a mortality probability, then forms a
population-weighted average over the complete 1975-1981 person-period exposure
and multiplies by 100,000. The preferred simulations use Table 2 regression
2-B2; regression 2-B3 is reported for comparison.

The uniform-age policy sets legal drinking age to 21 and border age to zero in
all 336 rows. Equations (7)-(9), on printed pages 24-25 (PDF ordinal pages
26-27), define three counterfactual real beer-tax paths: inflation indexation
of the historical $0.64 Federal case tax, replacement with $2.09 alcohol-tax
equalization, and their combination. These require nominal state tax, the 1951
and 1967 CPI bases/ratios, and the paper's exact timing conventions.

## Data Obligations And Blocker

The outcome uses unpublished NHTSA Fatal Accident Reporting System deaths by
age and state of occurrence. Table 1 lists means and definitions but is not the
row-level panel. The paper says a detailed variable/source Appendix was
available upon request; it is not in the frozen corpus. The exact historical
beer-tax, drinking-age, border-county, religious-share, wet-county, population,
income, vehicle-mile, young-driver, and inspection inputs and transformations
are not jointly present.

Therefore the same published coefficients, standard errors, Table 2 cells, and
policy simulations cannot be recomputed from this corpus. The strongest
defensible reconstruction is the preferred sentiment-control WLS-logit design,
with the parsimonious and state-fixed-effect designs preserved as separate
source branches, plus a transformation-level data obligation schema. This does
not establish the published causal effects or prove that no private or later
digitized replication material exists.
