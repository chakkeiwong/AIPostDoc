#!/usr/bin/env python3
"""Focused tests for the independent Born-Pfeifer Table 2 reconstruction."""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path
import sys


MODULE_PATH = Path(__file__).with_name("born_pfeifer_table2_mapping.py")
SPEC = importlib.util.spec_from_file_location("born_pfeifer_table2_mapping", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load reconstruction module")
BP = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = BP
SPEC.loader.exec_module(BP)


def test_all_table2_cells_match_printed_precision() -> None:
    rows = BP.table2_rows()
    assert len(rows) == 28
    assert all(row["printed_precision_match"] for row in rows)


def test_baseline_and_alpha_inconsistency_are_explicit() -> None:
    sgu = BP.implied_rotemberg_parameter(BP.BASELINE, "SGU")
    ehl = BP.implied_rotemberg_parameter(BP.BASELINE, "EHL")
    assert f"{sgu:.2f}" == "61.36"
    assert f"{ehl:.2f}" == "736.31"
    diagnostic = BP.alpha_inconsistency_diagnostic()
    assert diagnostic["paper_table_note_alpha"] == 0.3
    assert diagnostic["author_code_alpha"] == 1.0 / 3.0
    assert diagnostic["rows"][0]["literal_prose_printed"] == "64.43"
    assert diagnostic["rows"][1]["literal_prose_printed"] == "773.13"


def test_ehl_sgu_ratio_is_insurance_factor() -> None:
    for mrs in (0.25, 1.0, 1.5):
        calibration = BP.replace(BP.BASELINE, mrs_elasticity=mrs)
        ratio = BP.implied_rotemberg_parameter(
            calibration, "EHL"
        ) / BP.implied_rotemberg_parameter(calibration, "SGU")
        assert math.isclose(
            ratio,
            1.0 + calibration.epsilon_w * mrs,
            rel_tol=0.0,
            abs_tol=1e-13,
        )


def test_sgu_is_invariant_to_mrs_elasticity() -> None:
    values = [
        BP.implied_rotemberg_parameter(
            BP.replace(BP.BASELINE, mrs_elasticity=mrs), "SGU"
        )
        for mrs in (0.25, 1.0, 1.5)
    ]
    assert values[0] == values[1] == values[2]


def test_labor_tax_monotonicity_and_limit() -> None:
    for framework in ("SGU", "EHL"):
        values = [
            BP.implied_rotemberg_parameter(
                BP.replace(BP.BASELINE, labor_tax=tax), framework
            )
            for tax in (0.0, 0.21, 0.4, 1.0)
        ]
        assert values[0] > values[1] > values[2] > values[3]
        assert values[3] == 0.0


def test_fixed_cost_ratio_matches_equation_2_21() -> None:
    for framework in ("SGU", "EHL"):
        with_fixed = BP.implied_rotemberg_parameter(BP.BASELINE, framework)
        without_fixed = BP.implied_rotemberg_parameter(
            BP.replace(BP.BASELINE, fixed_costs=False), framework
        )
        expected = (BP.BASELINE.epsilon_p - 1.0) / BP.BASELINE.epsilon_p
        assert math.isclose(
            without_fixed / with_fixed, expected, rel_tol=0.0, abs_tol=1e-15
        )


def test_calvo_and_rotemberg_slopes_match() -> None:
    for row in BP.table2_rows():
        calibration = BP.replace(BP.BASELINE, **{row["panel"]: row["varied_value"]})
        assert math.isclose(
            BP.calvo_slope(calibration, row["framework"]),
            BP.rotemberg_slope(calibration, row["framework"]),
            rel_tol=0.0,
            abs_tol=1e-14,
        )


def test_composite_weights_and_lambda_w_derivation() -> None:
    diagnostic = BP.welfare_composite_diagnostic()
    assert diagnostic["lambda_w_absolute_difference"] <= 1e-15
    definitions = diagnostic["target_definitions"]
    assert math.isclose(
        definitions["corrigendum_current_same_slope"]["price_inflation_weight"],
        0.8545454545454545,
        rel_tol=0.0,
        abs_tol=2e-14,
    )
    assert math.isclose(
        definitions["corrigendum_current_same_slope"]["wage_inflation_weight"],
        0.14545454545454545,
        rel_tol=0.0,
        abs_tol=2e-14,
    )


def test_gali_cross_weight_definition_cancels_real_wage_gap() -> None:
    diagnostic = BP.welfare_composite_diagnostic()["target_definitions"]
    assert math.isclose(
        diagnostic["gali_cross_weight"]["price_inflation_weight"],
        0.14545454545454545,
        rel_tol=0.0,
        abs_tol=2e-14,
    )
    assert math.isclose(
        diagnostic["gali_cross_weight"]["wage_inflation_weight"],
        0.8545454545454545,
        rel_tol=0.0,
        abs_tol=2e-14,
    )
    assert abs(
        diagnostic["gali_cross_weight"]["real_wage_gap_coefficient"]
    ) <= 1e-18


def test_corrigendum_same_slope_definition_leaves_lambda_difference() -> None:
    diagnostic = BP.welfare_composite_diagnostic()["target_definitions"]
    observed = diagnostic["corrigendum_current_same_slope"][
        "real_wage_gap_coefficient"
    ]
    expected = diagnostic["same_slope_expected_real_wage_gap_coefficient"]
    assert math.isclose(observed, expected, rel_tol=0.0, abs_tol=1e-18)
    assert observed > 0.0


def test_current_and_pre_fix_expressions_are_source_neutrally_classified() -> None:
    alignment = BP.composite_source_alignment()
    assert alignment["accepted"] is True
    assert all(alignment["checks"].values())


def test_source_hashes_are_unchanged() -> None:
    validation = BP.validate_source_hashes()
    assert validation["accepted"] is True
    assert all(validation["matches"].values())


def test_full_result_contract_passes() -> None:
    result = BP.build_result()
    assert result["validation"]["accepted"] is True
    assert (
        result["status"]
        == "accepted_table2_reconstruction_composite_definition_conflict_exposed"
    )
    assert result["schema_version"] == "born_pfeifer_table2_mapping_result.v2"
    assert result["validation"]["maximum_absolute_slope_identity_residual"] <= 1e-14
