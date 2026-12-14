#!/usr/bin/env python3
"""Static tests for the Born-Pfeifer Table 4 generated-copy harness."""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path
import sys

import pytest
from scipy.io import savemat


MODULE_PATH = Path(__file__).with_name("born_pfeifer_table4_runtime.py")
SPEC = importlib.util.spec_from_file_location("born_pfeifer_table4_runtime", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load Table 4 harness")
BP = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = BP
SPEC.loader.exec_module(BP)


def good_payload() -> dict[str, object]:
    return {
        "process_returncode": 0,
        "values_technology": [0.01, 0.02, 0.03, 0.00372, 0.00357],
        "values_demand": [0.04, 0.05, 0.06, 0.0, 0.0],
        "root_residuals": {
            "technology_unconditional": 1e-9,
            "technology_conditional": -1e-9,
            "demand_unconditional": 0.0,
            "demand_conditional": 0.0,
        },
        "root_info": {
            "technology_unconditional": 0,
            "technology_conditional": 0,
            "demand_unconditional": 0,
            "demand_conditional": 0,
        },
        "solver_info": {"technology": 0, "demand": 0},
    }


def case_payload(
    case: object,
    welfare: tuple[float, float, float, float] = (0.00372, 0.00357, 0.0, 0.0),
) -> dict[str, object]:
    payload = good_payload()
    payload["case_id"] = case.case_id  # type: ignore[attr-defined]
    payload["values_technology"] = [0.01, 0.02, 0.03, welfare[0], welfare[1]]
    payload["values_demand"] = [0.04, 0.05, 0.06, welfare[2], welfare[3]]
    payload["observed_case_flags"] = BP.expected_case_flags(case)
    payload["expected_case_flags"] = BP.expected_case_flags(case)
    payload["case_flags_match"] = True
    return payload


def test_import_has_no_runtime_side_effect(monkeypatch: pytest.MonkeyPatch) -> None:
    def fail(*args: object, **kwargs: object) -> None:
        raise AssertionError("subprocess must not run in static tests")

    monkeypatch.setattr(BP.subprocess, "run", fail)
    assert BP.verify_sources()["retrieved_originals_immutable"] is True
    assert len(BP.composite_cases()) == 16


def test_source_hashes_are_pinned() -> None:
    assert BP.verify_sources()["source_sha256"] == BP.SOURCE_HASHES


def test_case_graph_is_exact() -> None:
    composite = BP.composite_cases()
    preflight = BP.preflight_cases()
    remaining = BP.remaining_composite_cases()
    assert BP.validate_case_graph(composite)["accepted"]
    assert BP.validate_case_graph(preflight)["accepted"]
    assert BP.validate_case_graph(remaining)["accepted"]
    assert len(composite) == 16
    assert len(preflight) == 6
    assert len(remaining) == 14
    assert len({case.case_id for case in composite}) == 16


def test_case_flags_select_exactly_one_target() -> None:
    for case in (*BP.composite_cases(), *BP.preflight_cases()):
        flags = case.flags
        assert sum(
            flags[name]
            for name in ("price_targeting", "wage_targeting", "composite_targeting")
        ) == 1
        assert flags["Ramsey_policy"] == 0
        assert flags["fixed_WPC_slope"] == 1


def test_table4_registry_has_32_unique_three_decimal_cells() -> None:
    validation = BP.validate_table4_targets()
    assert validation["accepted"]
    assert validation["row_count"] == 32
    assert validation["unique_key_count"] == 32


def test_raw_to_display_scaling_and_decimal_half_up() -> None:
    exact = BP.compare_printed_value(0.00372, "0.372")
    boundary = BP.compare_printed_value(0.003725, "0.373")
    assert exact["display_value"] == 0.372
    assert exact["rounded_display_value"] == "0.372"
    assert exact["printed_precision_match"]
    assert boundary["rounded_display_value"] == "0.373"
    assert boundary["printed_precision_match"]


def test_printed_comparison_rejects_nonfinite() -> None:
    with pytest.raises(ValueError):
        BP.compare_printed_value(math.inf, "0.372")


def test_definition_generation_changes_only_two_target_expressions() -> None:
    same, same_record = BP.generate_model_text("same_slope")
    cross, cross_record = BP.generate_model_text("gali_cross_weight")
    assert same_record["target_expression_replacement_count"] == 0
    assert cross_record["target_expression_replacement_count"] == 2
    assert BP.SAME_STRICT in same and BP.SAME_FLEXIBLE in same
    assert BP.CROSS_STRICT in cross and BP.CROSS_FLEXIBLE in cross
    cross_target_only = BP.target_only_text("gali_cross_weight")
    assert BP.SAME_STRICT_LINE not in cross_target_only
    assert BP.SAME_FLEXIBLE_LINE not in cross_target_only
    validation = BP.validate_definition_diff(BP.definition_diff())
    assert validation["accepted"]
    assert validation["changed_line_count"] == 4
    assert "phase_table4_root_info_technology_unconditional" in same
    assert "phase_table4_root_info_technology_conditional" in same
    assert "phase_table4_root_info_demand_unconditional" in same
    assert "phase_table4_root_info_demand_conditional" in same
    assert "phase_table4_info_technology(1)" in same
    assert "phase_table4_info_demand(1)" in same


def test_generated_models_preserve_latin1_source_prefix() -> None:
    source = BP.SOURCE_MODEL.read_bytes().decode("latin-1")
    for definition in BP.DEFINITIONS:
        generated, _ = BP.generate_model_text(definition)
        assert source[:1000] == generated[:1000]
        assert "September 2024" in generated
        assert generated.count("% Generated Table 4 diagnostic export.") == 1
        generated.encode("latin-1")


def test_source_to_generated_diff_exposes_only_targets_and_diagnostics() -> None:
    for definition in BP.DEFINITIONS:
        generated, _ = BP.generate_model_text(definition)
        diff = BP.source_to_generated_diff(definition, generated)
        assert "phase_table4_values_technology" in diff
        assert "phase_table4_root_info_technology_unconditional" in diff
        assert "phase_table4_info_demand" in diff
        if definition == "gali_cross_weight":
            assert BP.CROSS_STRICT in diff
            assert BP.CROSS_FLEXIBLE in diff
        else:
            assert BP.CROSS_STRICT not in diff
            assert BP.CROSS_FLEXIBLE not in diff


def test_static_builder_creates_manifest_without_subprocess(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def fail(*args: object, **kwargs: object) -> None:
        raise AssertionError("static builder must not start subprocesses")

    monkeypatch.setattr(BP.subprocess, "run", fail)
    output = tmp_path / "static"
    result = BP.build_static_artifacts(output)
    assert result["validation"]["accepted"]
    manifest = json.loads((output / "static_manifest.json").read_text())
    assert manifest["status"] == "stage0_static_only_no_model_execution"
    assert (output / "generated_models" / "same_slope" / BP.SOURCE_MODEL.name).is_file()
    assert (output / "generated_models" / "gali_cross_weight" / BP.SOURCE_MODEL.name).is_file()
    for definition in BP.DEFINITIONS:
        assert (
            output / "generated_models" / definition / "source_to_generated.diff"
        ).is_file()


def test_static_builder_refuses_retrieved_source_tree() -> None:
    with pytest.raises(ValueError):
        BP.build_static_artifacts(BP.SOURCE_DIR / "forbidden_generated_output")


def test_runtime_is_disarmed_without_explicit_flag(tmp_path: Path) -> None:
    with pytest.raises(PermissionError):
        BP.run_authorized_mode("preflight", tmp_path / "run", False, None)


def test_dispatch_probe_is_disarmed_without_explicit_flag(tmp_path: Path) -> None:
    with pytest.raises(PermissionError):
        BP.run_authorized_mode("dispatch-probe", tmp_path / "probe", False, None)


def test_dispatch_probe_runs_exactly_one_fixed_wage_case(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls: list[str] = []

    def fake_run_case(case: object, generated_root: Path, output_root: Path) -> dict[str, object]:
        calls.append(case.case_id)  # type: ignore[attr-defined]
        work_dir = output_root / case.case_id  # type: ignore[attr-defined]
        work_dir.mkdir(parents=True)
        (work_dir / "process_record.json").write_text(
            json.dumps(
                {
                    "process_returncode": 0,
                    "dispatch_fallback_used": True,
                    "runtime_validation_accepted": True,
                }
            ),
            encoding="utf-8",
        )
        return case_payload(case)

    monkeypatch.setattr(BP, "run_case", fake_run_case)
    monkeypatch.setenv("CUDA_VISIBLE_DEVICES", "-1")
    output = tmp_path / "probe"
    assert BP.run_authorized_mode("dispatch-probe", output, True, None) == 0
    assert calls == ["same_slope__ehl_calvo__strict__wage"]
    result = json.loads((output / "dispatch_probe_result.json").read_text())
    assert result["accepted"] is True
    assert result["model_process_budget"] == 1
    assert result["model_processes_attempted"] == 1
    assert result["dispatch_fallback_used"] is True
    assert result["preflight_certificate_created"] is False
    assert result["expansion_authorized_or_unlocked"] is False


def test_dispatch_probe_rejects_preflight_certificate(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("CUDA_VISIBLE_DEVICES", "-1")
    with pytest.raises(ValueError, match="invalid in dispatch-probe mode"):
        BP.run_authorized_mode(
            "dispatch-probe", tmp_path / "probe", True, tmp_path / "certificate.json"
        )


def test_runtime_payload_accepts_complete_valid_record() -> None:
    validation = BP.validate_runtime_payload(good_payload())
    assert validation["accepted"]


def test_case_payload_requires_exact_case_id_and_flags() -> None:
    case = BP.Case("same_slope", "ehl_calvo", "strict", "composite")
    payload = case_payload(case)
    assert BP.validate_case_payload(case, payload)["accepted"]
    wrong_id = dict(payload)
    wrong_id["case_id"] = "wrong"
    assert not BP.validate_case_payload(case, wrong_id)["accepted"]
    wrong_flags = dict(payload)
    wrong_flags["case_flags_match"] = False
    assert not BP.validate_case_payload(case, wrong_flags)["accepted"]


def test_mat_payload_parser_checks_flags_and_shapes(tmp_path: Path) -> None:
    case = BP.Case("same_slope", "ehl_calvo", "strict", "composite")
    mat_path = tmp_path / "payload.mat"
    savemat(
        mat_path,
        {
            "phase_table4_values_technology": [0.01, 0.02, 0.03, 0.00372, 0.00357],
            "phase_table4_values_demand": [0.04, 0.05, 0.06, 0.0, 0.0],
            "phase_table4_root_residuals": [0.0, 0.0, 0.0, 0.0],
            "phase_table4_root_info": [0, 0, 0, 0],
            "phase_table4_solver_info": [0, 0],
            "phase_table4_case_flags": BP.expected_case_flags(case),
        },
    )
    payload = BP.load_runtime_payload(mat_path, case, 0)
    assert payload["case_flags_match"]
    assert BP.validate_case_payload(case, payload)["accepted"]


def test_mat_payload_parser_rejects_wrong_shape(tmp_path: Path) -> None:
    case = BP.Case("same_slope", "ehl_calvo", "strict", "composite")
    mat_path = tmp_path / "bad.mat"
    savemat(
        mat_path,
        {
            "phase_table4_values_technology": [0.01],
            "phase_table4_values_demand": [0.04, 0.05, 0.06, 0.0, 0.0],
            "phase_table4_root_residuals": [0.0, 0.0, 0.0, 0.0],
            "phase_table4_root_info": [0, 0, 0, 0],
            "phase_table4_solver_info": [0, 0],
            "phase_table4_case_flags": BP.expected_case_flags(case),
        },
    )
    with pytest.raises(RuntimeError):
        BP.load_runtime_payload(mat_path, case, 0)


@pytest.mark.parametrize(
    ("mutation", "failed_check"),
    [
        ({"process_returncode": 1}, "process_exit_pass"),
        ({"values_technology": [0.0]}, "vector_shape_pass"),
        (
            {"values_demand": [0.0, 0.0, 0.0, float("nan"), 0.0]},
            "finite_pass",
        ),
        (
            {"root_residuals": {name: 1e-3 for name in BP.TARGET_CELL_NAMES}},
            "root_residual_pass",
        ),
        (
            {"root_info": {name: 4 for name in BP.TARGET_CELL_NAMES}},
            "root_info_pass",
        ),
        ({"solver_info": {"technology": 1, "demand": 0}}, "solver_info_pass"),
    ],
)
def test_runtime_payload_negative_controls(
    mutation: dict[str, object], failed_check: str
) -> None:
    payload = good_payload()
    payload.update(mutation)
    validation = BP.validate_runtime_payload(payload)
    assert not validation["accepted"]
    assert not validation[failed_check]


def test_both_helper_penalty_paths_require_fresh_residual_and_info() -> None:
    for key in BP.TARGET_CELL_NAMES:
        missing_residual = good_payload()
        del missing_residual["root_residuals"][key]  # type: ignore[index]
        assert not BP.validate_runtime_payload(missing_residual)["accepted"]

        failed_info = good_payload()
        failed_info["root_info"][key] = 1  # type: ignore[index]
        assert not BP.validate_runtime_payload(failed_info)["accepted"]

    for vector_name, root_index in (
        ("values_technology", 3),
        ("values_technology", 4),
        ("values_demand", 3),
        ("values_demand", 4),
    ):
        above_guard = good_payload()
        above_guard[vector_name][root_index] = 1.01  # type: ignore[index]
        validation = BP.validate_runtime_payload(above_guard)
        assert not validation["accepted"]
        assert not validation["root_bound_pass"]


def test_price_wage_invariant_comparison() -> None:
    same_case = BP.Case("same_slope", "ehl_calvo", "strict", "price")
    cross_case = BP.Case("gali_cross_weight", "ehl_calvo", "strict", "price")
    payload = case_payload(same_case)
    cross_payload = case_payload(cross_case)
    assert BP.compare_invariant_payloads(payload, cross_payload)["accepted"]
    changed = case_payload(cross_case)
    changed["values_technology"][0] += 1e-8  # type: ignore[index]
    assert not BP.compare_invariant_payloads(payload, changed)["accepted"]


def test_invariant_comparison_covers_residuals_codes_and_flags() -> None:
    same_case = BP.Case("same_slope", "ehl_calvo", "strict", "wage")
    cross_case = BP.Case("gali_cross_weight", "ehl_calvo", "strict", "wage")
    baseline = case_payload(same_case)

    residual_drift = case_payload(cross_case)
    residual_drift["root_residuals"]["technology_unconditional"] += 5e-8  # type: ignore[index]
    result = BP.compare_invariant_payloads(baseline, residual_drift)
    assert not result["accepted"]
    assert result["maximum_absolute_difference"]["root_residuals"] == 5e-8

    root_code_drift = case_payload(cross_case)
    root_code_drift["root_info"]["demand_conditional"] = 1  # type: ignore[index]
    result = BP.compare_invariant_payloads(baseline, root_code_drift)
    assert not result["accepted"]
    assert not result["exact_field_matches"]["root_info"]

    flag_drift = case_payload(cross_case)
    flag_drift["observed_case_flags"] = [0] * 8
    result = BP.compare_invariant_payloads(baseline, flag_drift)
    assert not result["accepted"]
    assert not result["exact_field_matches"]["observed_case_flags"]


def test_repeat_comparison_requires_same_case_id() -> None:
    same_case = BP.Case("same_slope", "ehl_calvo", "strict", "composite")
    cross_case = BP.Case("gali_cross_weight", "ehl_calvo", "strict", "composite")
    left = case_payload(same_case)
    right = case_payload(cross_case)
    assert BP.compare_invariant_payloads(left, right)["accepted"]
    repeated = BP.compare_payloads(left, right, BP.INVARIANT_TOLERANCE)
    assert not repeated["accepted"]
    assert repeated["case_id_match_required"]
    assert not repeated["case_id_match"]


def synthetic_preflight_records() -> dict[str, dict[str, dict[str, object]]]:
    records: dict[str, dict[str, dict[str, object]]] = {}
    for repetition in ("repeat_1", "repeat_2"):
        records[repetition] = {
            case.case_id: case_payload(case) for case in BP.preflight_cases()
        }
    return records


def test_synthetic_preflight_certificate_accepts_and_revalidates() -> None:
    certificate = BP.build_preflight_certificate(synthetic_preflight_records())
    assert certificate["accepted"]
    assert certificate["inventory_pass"]
    assert certificate["all_case_vetoes_pass"]
    assert certificate["price_wage_definition_invariants_pass"]
    assert certificate["fresh_repeat_determinism_pass"]
    assert certificate["selected_same_slope_table_cells_pass"]
    BP.validate_preflight_certificate(certificate)


def test_preflight_certificate_rejects_control_change() -> None:
    records = synthetic_preflight_records()
    case = BP.Case("gali_cross_weight", "ehl_calvo", "strict", "price")
    records["repeat_2"][case.case_id]["values_technology"][0] += 1e-8  # type: ignore[index]
    certificate = BP.build_preflight_certificate(records)
    assert not certificate["accepted"]
    assert not certificate["price_wage_definition_invariants_pass"]
    assert not certificate["fresh_repeat_determinism_pass"]


def test_preflight_certificate_rejects_stale_implementation_hash() -> None:
    certificate = BP.build_preflight_certificate(synthetic_preflight_records())
    certificate["implementation_sha256"] = "0" * 64
    with pytest.raises(RuntimeError):
        BP.validate_preflight_certificate(certificate)


def all_composite_payloads() -> dict[str, dict[str, object]]:
    payloads: dict[str, dict[str, object]] = {}
    for case in BP.composite_cases():
        printed = BP.TABLE4_COMPOSITE_TARGETS[(case.block_id, case.policy)]
        welfare = tuple(float(value) / 100.0 for value in printed)
        if case.definition == "gali_cross_weight":
            welfare = tuple(value + 0.0001 for value in welfare)
        payloads[case.case_id] = case_payload(case, welfare)  # type: ignore[arg-type]
    return payloads


def test_all_32_same_slope_cells_and_definition_deltas() -> None:
    payloads = all_composite_payloads()
    evaluation = BP.same_slope_table_evaluation(payloads)
    assert evaluation["row_count"] == 32
    assert evaluation["matched_count"] == 32
    assert evaluation["all_32_printed_cells_match"]
    deltas = BP.definition_deltas(payloads)
    assert len(deltas) == 80
    welfare_deltas = [
        row for row in deltas if str(row["output"]).startswith("welfare_")
    ]
    moment_deltas = [row for row in deltas if row not in welfare_deltas]
    assert len(welfare_deltas) == 32
    assert len(moment_deltas) == 48
    assert all(row["cross_minus_same_raw"] > 0.0 for row in welfare_deltas)
    assert all(row["cross_minus_same_raw"] == 0.0 for row in moment_deltas)


def test_table_evaluation_rejects_one_printed_cell() -> None:
    payloads = all_composite_payloads()
    case = BP.Case("same_slope", "sgu_calvo", "flexible", "composite")
    payloads[case.case_id]["values_technology"][3] += 0.0001  # type: ignore[index]
    evaluation = BP.same_slope_table_evaluation(payloads)
    assert evaluation["matched_count"] == 31
    assert not evaluation["all_32_printed_cells_match"]


def test_octave_command_preserves_exact_case_flags(tmp_path: Path) -> None:
    case = BP.Case("same_slope", "ehl_calvo", "strict", "composite")
    command = BP.octave_command(case, tmp_path)
    expression = command[-1]
    for name, value in case.flags.items():
        assert f"-D{name}={value}" in expression
    assert "CUDA" not in expression


def test_octave_command_dispatch_fallback_is_exact_and_single_process(
    tmp_path: Path,
) -> None:
    case = BP.Case("same_slope", "ehl_calvo", "strict", "wage")
    command = BP.octave_command(case, tmp_path)
    expression = command[-1]
    assert command[:4] == [str(BP.OCTAVE), "--no-gui", "--quiet", "--eval"]
    assert expression.count("dynare Born_Pfeifer_2018_welfare.mod") == 1
    assert "Octave:undefined-function" in expression
    assert BP.DISPATCH_UNDEFINED_MESSAGE.replace("'", "''") in expression
    assert "message,'''Born_Pfeifer_2018_welfare'' undefined" in expression
    assert "exist('+Born_Pfeifer_2018_welfare/driver.m','file')==2" in expression
    assert BP.DISPATCH_FALLBACK_MARKER in expression
    assert "Born_Pfeifer_2018_welfare.driver" in expression
    assert "rethrow(phase_table4_dispatch_error)" in expression


def test_dispatch_fallback_marker_is_not_a_runtime_success_or_veto_override() -> None:
    payload = good_payload()
    payload["process_returncode"] = 1
    validation = BP.validate_runtime_payload(payload)
    assert not validation["accepted"]
    assert not validation["process_exit_pass"]
