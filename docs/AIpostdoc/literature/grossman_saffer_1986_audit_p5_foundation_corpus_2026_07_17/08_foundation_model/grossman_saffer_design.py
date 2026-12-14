from __future__ import annotations

"""Design-only reconstruction for Grossman and Saffer (1986).

This module intentionally contains no data loader and no executable entry
point. It records the source-specified columns and estimand so a future
replicator can implement the design after recovering the same-object panel.
"""


AGE_GROUPS = ("15_17", "18_20", "21_24")
YEARS = tuple(range(1975, 1982))
STATE_COUNT = 48
EXPECTED_ROWS_PER_AGE_REGRESSION = STATE_COUNT * len(YEARS)

IDENTITY_COLUMNS = ("state_id", "year", "age_group")

OUTCOME_INPUT_COLUMNS = (
    "motor_vehicle_deaths",
    "age_group_population",
)

CORE_REGRESSORS = (
    "real_beer_tax",
    "beer_legal_drinking_age",
    "border_age",
    "real_income",
    "vehicle_miles_per_licensed_driver",
    "young_driver_fraction",
    "annual_vehicle_inspection",
)

DRINKING_SENTIMENT_COLUMNS = (
    "mormon_fraction",
    "southern_baptist_fraction",
    "catholic_fraction",
    "other_protestant_fraction",
    "wet_county_population_fraction",
)


def weighted_logit_design() -> dict[str, object]:
    """Return the source contract without estimating unavailable coefficients."""

    return {
        "identity_columns": IDENTITY_COLUMNS,
        "outcome_inputs": OUTCOME_INPUT_COLUMNS,
        "mortality_probability": "motor_vehicle_deaths / age_group_population",
        "outcome": "log(pi / (1 - pi))",
        "weight": "sqrt(n * pi * (1 - pi))",
        "weight_population_input": "age_group_population",
        "age_groups": AGE_GROUPS,
        "year_effects": tuple(range(1975, 1981)),
        "specifications": {
            "parsimonious_wls_logit": CORE_REGRESSORS,
            "preferred_sentiment_wls_logit": (
                CORE_REGRESSORS + DRINKING_SENTIMENT_COLUMNS
            ),
            "state_fixed_effect_wls_logit": (
                CORE_REGRESSORS + ("47_state_indicators",)
            ),
        },
        "expected_rows_per_age_regression": EXPECTED_ROWS_PER_AGE_REGRESSION,
        "preferred_policy_specification": "preferred_sentiment_wls_logit:ages_18_20",
        "policy_simulation": {
            "age_group": "18_20",
            "aggregation": "100000 * sum(person_period_population_weight * fitted_probability)",
            "legal_age_policy": {
                "beer_legal_drinking_age": 21,
                "border_age": 0,
            },
            "beer_tax_policies": (
                "equation_7_inflation_indexation",
                "equation_8_alcohol_tax_equalization",
                "equation_9_combined_policy",
            ),
        },
        "execution_status": "blocked_missing_same_object_panel",
    }
