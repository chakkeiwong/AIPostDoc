#!/usr/bin/env python3
"""Generated-copy Born-Pfeifer Table 4 harness.

The default and ``--mode static`` paths never start Octave or Dynare. Model
execution additionally requires ``--execute-models`` so runtime authority is
visible at the command line.
"""

from __future__ import annotations

import argparse
import csv
import difflib
from dataclasses import asdict, dataclass
from decimal import Decimal, ROUND_HALF_UP
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from typing import Any, Mapping, Sequence


HERE = Path(__file__).resolve().parent
FOUNDATION_DIR = HERE.parent
CORPUS_DIR = FOUNDATION_DIR.parent
ROOT = HERE.parents[5]
SOURCE_DIR = CORPUS_DIR / "03_code_and_replication_sources" / "DSGE_mod_current"
SOURCE_MODEL = SOURCE_DIR / "Born_Pfeifer_2018_welfare.mod"
SOURCE_HELPERS = (
    SOURCE_DIR / "get_Calvo_theta.m",
    SOURCE_DIR / "get_consumption_equivalent_unconditional_welfare.m",
    SOURCE_DIR / "get_consumption_equivalent_conditional_welfare.m",
)
CORRIGENDUM_EXTRACT = (
    CORPUS_DIR
    / "04_text_extracts"
    / "born_pfeifer_2025_corrigendum_layout.txt"
)
PLAN_PATH = (
    "docs/plans/"
    "audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md"
)
RESULT_PATH = (
    "docs/AIpostdoc/results/"
    "audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md"
)
OCTAVE = Path("/usr/bin/octave")
DYNARE_MATLAB = Path("/usr/lib/dynare/matlab")
DISPATCH_FALLBACK_MARKER = "PHASE_TABLE4_DYNARE_DISPATCH_FALLBACK"
DISPATCH_UNDEFINED_MESSAGE = (
    "'Born_Pfeifer_2018_welfare' undefined near line 1, column 1"
)
SOURCE_HASHES = {
    "Born_Pfeifer_2018_welfare.mod": "be99a5d117a63b359aef241f6aa375e4460c3e0a42eb6f1308c3e42ebe94c297",
    "get_Calvo_theta.m": "1643242b4c330f6de2d95fdbace138f62e7530ffd8e728722ee1faec1adfe8df",
    "get_consumption_equivalent_unconditional_welfare.m": "f6da1ed9dc0cc9c1dd93b35df7b18f13af5c4201f1e98ca498a946cc3e3a558b",
    "get_consumption_equivalent_conditional_welfare.m": "90447757595dc9a3845f12bd310e837322d09e05dd6e679e0feff3c2af411cbf",
    "born_pfeifer_2025_corrigendum_layout.txt": "b05663b407b7ce0a27361d321f128d1f06c64292ebf919ebcff2ce1893c2d3a3",
}

SAME_STRICT = (
    "Pi_w^(lambda_w/(lambda_w+lambda_p))*"
    "Pi^(lambda_p/(lambda_w+lambda_p))=1;"
)
SAME_FLEXIBLE = (
    "R=1/betta*(Pi_w^(lambda_w/(lambda_w+lambda_p))*"
    "Pi^(lambda_p/(lambda_w+lambda_p)))^phi_pi;"
)
CROSS_STRICT = (
    "Pi_w^(lambda_p/(lambda_w+lambda_p))*"
    "Pi^(lambda_w/(lambda_w+lambda_p))=1;"
)
CROSS_FLEXIBLE = (
    "R=1/betta*(Pi_w^(lambda_p/(lambda_w+lambda_p))*"
    "Pi^(lambda_w/(lambda_w+lambda_p)))^phi_pi;"
)
SAME_STRICT_LINE = "                        " + SAME_STRICT
SAME_FLEXIBLE_LINE = "                        " + SAME_FLEXIBLE
CROSS_STRICT_LINE = "                        " + CROSS_STRICT
CROSS_FLEXIBLE_LINE = "                        " + CROSS_FLEXIBLE
TECH_STOCH_LINE = (
    "stoch_simul(order=2,irf=0) log_Pi log_Pi_w log_Y_gap log_N;"
)
DEMAND_STOCH_LINE = (
    "stoch_simul(order=2,irf=0) log_Pi log_Pi_w log_Y_gap log_N log_y;"
)
TECH_UNCOND_CSOLVE_LINE = (
    "lambda_unconditional_technology=csolve("
    "'get_consumption_equivalent_unconditional_welfare',0,[],1e-8,1000,M_,oo_,options_)"
)
TECH_COND_CSOLVE_LINE = (
    "lambda_conditional_technology=csolve("
    "'get_consumption_equivalent_conditional_welfare',"
    "lambda_unconditional_technology,[],1e-8,1000,M_,oo_,options_)"
)
DEMAND_UNCOND_CSOLVE_LINE = (
    "lambda_unconditional_demand=csolve("
    "'get_consumption_equivalent_unconditional_welfare',0,[],1e-8,1000,M_,oo_,options_)"
)
DEMAND_COND_CSOLVE_LINE = (
    "lambda_conditional_demand=csolve("
    "'get_consumption_equivalent_conditional_welfare',"
    "lambda_unconditional_demand,[],1e-8,1000,M_,oo_,options_)"
)

DEFINITIONS = ("same_slope", "gali_cross_weight")
TARGETS = ("price", "wage", "composite")
POLICIES = ("strict", "flexible")
BLOCKS: dict[str, tuple[int, int]] = {
    "ehl_calvo": (1, 0),
    "ehl_rotemberg": (0, 0),
    "sgu_calvo": (1, 1),
    "sgu_rotemberg": (0, 1),
}

# Order within every tuple: technology unconditional, technology conditional,
# demand unconditional, demand conditional. Values are exact printed strings.
TABLE4_COMPOSITE_TARGETS: dict[tuple[str, str], tuple[str, str, str, str]] = {
    ("ehl_calvo", "strict"): ("0.372", "0.357", "0.000", "0.000"),
    ("ehl_calvo", "flexible"): ("0.442", "0.408", "0.063", "0.062"),
    ("ehl_rotemberg", "strict"): ("0.367", "0.357", "0.000", "0.000"),
    ("ehl_rotemberg", "flexible"): ("0.436", "0.408", "0.062", "0.062"),
    ("sgu_calvo", "strict"): ("0.397", "0.357", "0.000", "0.000"),
    ("sgu_calvo", "flexible"): ("0.475", "0.408", "0.065", "0.062"),
    ("sgu_rotemberg", "strict"): ("0.367", "0.357", "0.000", "0.000"),
    ("sgu_rotemberg", "flexible"): ("0.436", "0.408", "0.062", "0.062"),
}
TARGET_CELL_NAMES = (
    "technology_unconditional",
    "technology_conditional",
    "demand_unconditional",
    "demand_conditional",
)
ROOT_RESIDUAL_TOLERANCE = 1e-7
INVARIANT_TOLERANCE = 1e-12
IMPLEMENTATION_PATH = Path(__file__).resolve()
FOCUSED_TEST_PATH = IMPLEMENTATION_PATH.with_name(
    "test_born_pfeifer_table4_runtime.py"
)


@dataclass(frozen=True)
class Case:
    definition: str
    block_id: str
    policy: str
    target: str

    @property
    def case_id(self) -> str:
        return "__".join((self.definition, self.block_id, self.policy, self.target))

    @property
    def flags(self) -> dict[str, int]:
        calvo, sgu = BLOCKS[self.block_id]
        return {
            "Calvo": calvo,
            "SGU_framework": sgu,
            "strict_targeting": int(self.policy == "strict"),
            "price_targeting": int(self.target == "price"),
            "wage_targeting": int(self.target == "wage"),
            "composite_targeting": int(self.target == "composite"),
            "Ramsey_policy": 0,
            "fixed_WPC_slope": 1,
        }


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
        + "\n"
    ).encode("utf-8")


def write_json(path: Path, value: Any) -> None:
    path.write_bytes(canonical_json_bytes(value))


def repo_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(ROOT.resolve()))
    except ValueError:
        return str(resolved)


def verify_sources() -> dict[str, Any]:
    paths = {path.name: path for path in (SOURCE_MODEL, *SOURCE_HELPERS)}
    paths[CORRIGENDUM_EXTRACT.name] = CORRIGENDUM_EXTRACT
    observed = {name: sha256_file(path) for name, path in paths.items()}
    if observed != SOURCE_HASHES:
        raise RuntimeError(
            f"pinned Born-Pfeifer source hash mismatch: {observed}"
        )
    return {
        "retrieved_originals_immutable": True,
        "source_paths": {name: repo_path(path) for name, path in paths.items()},
        "source_sha256": observed,
    }


def composite_cases() -> tuple[Case, ...]:
    return tuple(
        Case(definition, block_id, policy, "composite")
        for definition in DEFINITIONS
        for block_id in BLOCKS
        for policy in POLICIES
    )


def preflight_cases() -> tuple[Case, ...]:
    return tuple(
        Case(definition, "ehl_calvo", "strict", target)
        for target in TARGETS
        for definition in DEFINITIONS
    )


def remaining_composite_cases() -> tuple[Case, ...]:
    preflight_ids = {case.case_id for case in preflight_cases() if case.target == "composite"}
    return tuple(case for case in composite_cases() if case.case_id not in preflight_ids)


def validate_case_graph(cases: Sequence[Case]) -> dict[str, Any]:
    ids = [case.case_id for case in cases]
    duplicate_ids = sorted({case_id for case_id in ids if ids.count(case_id) > 1})
    invalid = [
        case.case_id
        for case in cases
        if case.definition not in DEFINITIONS
        or case.block_id not in BLOCKS
        or case.policy not in POLICIES
        or case.target not in TARGETS
        or sum(
            case.flags[name]
            for name in ("price_targeting", "wage_targeting", "composite_targeting")
        )
        != 1
    ]
    return {
        "case_count": len(cases),
        "unique_case_count": len(set(ids)),
        "duplicate_case_ids": duplicate_ids,
        "invalid_case_ids": invalid,
        "accepted": not duplicate_ids and not invalid,
    }


def table4_target_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for (block_id, policy), values in TABLE4_COMPOSITE_TARGETS.items():
        for cell_name, printed in zip(TARGET_CELL_NAMES, values, strict=True):
            rows.append(
                {
                    "definition": "same_slope",
                    "block_id": block_id,
                    "policy": policy,
                    "target": "composite",
                    "cell_name": cell_name,
                    "printed_value": printed,
                }
            )
    return rows


def validate_table4_targets() -> dict[str, Any]:
    rows = table4_target_rows()
    keys = [
        (row["block_id"], row["policy"], row["cell_name"])
        for row in rows
    ]
    decimal_shape_pass = all(
        len(row["printed_value"].split(".")[-1]) == 3
        and Decimal(row["printed_value"]).is_finite()
        for row in rows
    )
    return {
        "row_count": len(rows),
        "unique_key_count": len(set(keys)),
        "decimal_shape_pass": decimal_shape_pass,
        "accepted": len(rows) == 32 and len(set(keys)) == 32 and decimal_shape_pass,
    }


def compare_printed_value(raw_lambda: float, printed_value: str) -> dict[str, Any]:
    if not math.isfinite(raw_lambda):
        raise ValueError("raw welfare root must be finite")
    raw_decimal = Decimal(str(raw_lambda))
    display_decimal = raw_decimal * Decimal("100")
    rounded = display_decimal.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    target = Decimal(printed_value)
    return {
        "raw_lambda": raw_lambda,
        "display_value": float(display_decimal),
        "printed_target": printed_value,
        "rounded_display_value": format(rounded, ".3f"),
        "raw_absolute_residual": float(
            abs(raw_decimal - target / Decimal("100"))
        ),
        "display_absolute_residual": float(abs(display_decimal - target)),
        "printed_precision_match": rounded == target,
    }


def validate_runtime_payload(payload: Mapping[str, Any]) -> dict[str, Any]:
    required_vectors = ("values_technology", "values_demand")
    vectors: dict[str, list[float]] = {}
    vector_shape_pass = True
    finite_pass = True
    for name in required_vectors:
        try:
            vector = [float(value) for value in payload[name]]
        except (KeyError, TypeError, ValueError):
            vector = []
        vectors[name] = vector
        vector_shape_pass &= len(vector) == 5
        finite_pass &= len(vector) == 5 and all(math.isfinite(value) for value in vector)

    roots = [
        *vectors["values_technology"][3:5],
        *vectors["values_demand"][3:5],
    ] if vector_shape_pass else []
    root_bound_pass = bool(roots) and all(root <= 1.0 for root in roots)
    root_residuals = payload.get("root_residuals", {})
    root_info = payload.get("root_info", {})
    expected_root_keys = set(TARGET_CELL_NAMES)
    residual_keys_pass = set(root_residuals) == expected_root_keys
    info_keys_pass = set(root_info) == expected_root_keys
    residual_pass = residual_keys_pass and all(
        math.isfinite(float(value))
        and abs(float(value)) <= ROOT_RESIDUAL_TOLERANCE
        for value in root_residuals.values()
    )
    info_pass = info_keys_pass and all(int(value) == 0 for value in root_info.values())
    solver_info = payload.get("solver_info", {})
    solver_pass = (
        set(solver_info) == {"technology", "demand"}
        and all(int(value) == 0 for value in solver_info.values())
    )
    accepted = bool(
        payload.get("process_returncode") == 0
        and vector_shape_pass
        and finite_pass
        and root_bound_pass
        and residual_pass
        and info_pass
        and solver_pass
    )
    return {
        "process_exit_pass": payload.get("process_returncode") == 0,
        "vector_shape_pass": vector_shape_pass,
        "finite_pass": finite_pass,
        "root_bound_pass": root_bound_pass,
        "root_residual_pass": residual_pass,
        "root_info_pass": info_pass,
        "solver_info_pass": solver_pass,
        "accepted": accepted,
    }


def expected_case_flags(case: Case) -> list[int]:
    return [
        case.flags[name]
        for name in (
            "Calvo",
            "SGU_framework",
            "strict_targeting",
            "price_targeting",
            "wage_targeting",
            "composite_targeting",
            "Ramsey_policy",
            "fixed_WPC_slope",
        )
    ]


def load_runtime_payload(
    mat_path: Path, case: Case, process_returncode: int
) -> dict[str, Any]:
    from scipy.io import loadmat

    loaded = loadmat(mat_path, squeeze_me=True, struct_as_record=False)

    def vector(name: str, expected_length: int) -> list[float]:
        if name not in loaded:
            raise RuntimeError(f"missing runtime payload field: {name}")
        values = loaded[name]
        try:
            result = [float(value) for value in values.reshape(-1)]
        except (AttributeError, TypeError, ValueError) as exc:
            raise RuntimeError(f"invalid runtime payload field: {name}") from exc
        if len(result) != expected_length:
            raise RuntimeError(
                f"runtime payload field {name} has length {len(result)}, "
                f"expected {expected_length}"
            )
        return result

    residual_values = vector("phase_table4_root_residuals", 4)
    info_values = vector("phase_table4_root_info", 4)
    solver_values = vector("phase_table4_solver_info", 2)
    observed_flags = [int(value) for value in vector("phase_table4_case_flags", 8)]
    expected_flags = expected_case_flags(case)
    return {
        "case_id": case.case_id,
        "process_returncode": process_returncode,
        "values_technology": vector("phase_table4_values_technology", 5),
        "values_demand": vector("phase_table4_values_demand", 5),
        "root_residuals": dict(zip(TARGET_CELL_NAMES, residual_values, strict=True)),
        "root_info": {
            name: int(value)
            for name, value in zip(TARGET_CELL_NAMES, info_values, strict=True)
        },
        "solver_info": {
            "technology": int(solver_values[0]),
            "demand": int(solver_values[1]),
        },
        "observed_case_flags": observed_flags,
        "expected_case_flags": expected_flags,
        "case_flags_match": observed_flags == expected_flags,
        "mat_path": repo_path(mat_path),
        "mat_sha256": sha256_file(mat_path),
    }


def validate_case_payload(case: Case, payload: Mapping[str, Any]) -> dict[str, Any]:
    runtime = validate_runtime_payload(payload)
    case_id_pass = payload.get("case_id") == case.case_id
    flags_pass = payload.get("case_flags_match") is True
    return {
        **runtime,
        "case_id_pass": case_id_pass,
        "case_flags_pass": flags_pass,
        "accepted": runtime["accepted"] and case_id_pass and flags_pass,
    }


def compare_invariant_payloads(
    same: Mapping[str, Any], cross: Mapping[str, Any]
) -> dict[str, Any]:
    return compare_scientific_payloads(
        same, cross, INVARIANT_TOLERANCE, require_case_id_match=False
    )


def compare_scientific_payloads(
    left: Mapping[str, Any],
    right: Mapping[str, Any],
    tolerance: float,
    *,
    require_case_id_match: bool,
) -> dict[str, Any]:
    vector_fields = ("values_technology", "values_demand")
    numeric_maxima: dict[str, float] = {}
    shape_pass = True
    for field in vector_fields:
        left_values = list(left.get(field, []))
        right_values = list(right.get(field, []))
        shape_pass &= len(left_values) == len(right_values) == 5
        numeric_maxima[field] = (
            max(
                abs(float(a) - float(b))
                for a, b in zip(left_values, right_values, strict=True)
            )
            if len(left_values) == len(right_values) == 5
            else math.inf
        )

    left_residuals = left.get("root_residuals", {})
    right_residuals = right.get("root_residuals", {})
    residual_shape_pass = (
        isinstance(left_residuals, Mapping)
        and isinstance(right_residuals, Mapping)
        and set(left_residuals) == set(right_residuals) == set(TARGET_CELL_NAMES)
    )
    shape_pass &= residual_shape_pass
    numeric_maxima["root_residuals"] = (
        max(
            abs(float(left_residuals[name]) - float(right_residuals[name]))
            for name in TARGET_CELL_NAMES
        )
        if residual_shape_pass
        else math.inf
    )

    exact_fields = (
        "root_info",
        "solver_info",
        "observed_case_flags",
        "expected_case_flags",
        "process_returncode",
        "case_flags_match",
    )
    exact_field_matches = {
        field: left.get(field) == right.get(field) for field in exact_fields
    }
    case_id_match = left.get("case_id") == right.get("case_id")
    numeric_pass = shape_pass and all(
        math.isfinite(value) and value <= tolerance
        for value in numeric_maxima.values()
    )
    exact_pass = all(exact_field_matches.values())
    accepted = bool(
        numeric_pass
        and exact_pass
        and (case_id_match or not require_case_id_match)
    )
    return {
        "tolerance": tolerance,
        "shape_pass": shape_pass,
        "numeric_fields_pass": numeric_pass,
        "maximum_absolute_difference": numeric_maxima,
        "exact_field_matches": exact_field_matches,
        "exact_fields_pass": exact_pass,
        "case_id_match": case_id_match,
        "case_id_match_required": require_case_id_match,
        "accepted": accepted,
    }


def compare_payloads(
    left: Mapping[str, Any], right: Mapping[str, Any], tolerance: float
) -> dict[str, Any]:
    return compare_scientific_payloads(
        left, right, tolerance, require_case_id_match=True
    )


def same_slope_table_evaluation(
    payload_by_case: Mapping[str, Mapping[str, Any]]
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for case in composite_cases():
        if case.definition != "same_slope":
            continue
        payload = payload_by_case.get(case.case_id)
        if payload is None:
            rows.extend(
                {
                    "case_id": case.case_id,
                    "block_id": case.block_id,
                    "policy": case.policy,
                    "cell_name": cell_name,
                    "printed_target": printed,
                    "missing_payload": True,
                    "printed_precision_match": False,
                }
                for cell_name, printed in zip(
                    TARGET_CELL_NAMES,
                    TABLE4_COMPOSITE_TARGETS[(case.block_id, case.policy)],
                    strict=True,
                )
            )
            continue
        raw_roots = [
            *list(payload["values_technology"])[3:5],
            *list(payload["values_demand"])[3:5],
        ]
        for cell_name, raw_lambda, printed in zip(
            TARGET_CELL_NAMES,
            raw_roots,
            TABLE4_COMPOSITE_TARGETS[(case.block_id, case.policy)],
            strict=True,
        ):
            comparison = compare_printed_value(float(raw_lambda), printed)
            rows.append(
                {
                    "case_id": case.case_id,
                    "block_id": case.block_id,
                    "policy": case.policy,
                    "cell_name": cell_name,
                    **comparison,
                    "missing_payload": False,
                }
            )
    matched = sum(bool(row["printed_precision_match"]) for row in rows)
    return {
        "row_count": len(rows),
        "matched_count": matched,
        "all_32_printed_cells_match": len(rows) == 32 and matched == 32,
        "rows": rows,
    }


def definition_deltas(
    payload_by_case: Mapping[str, Mapping[str, Any]]
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for block_id in BLOCKS:
        for policy in POLICIES:
            same_case = Case("same_slope", block_id, policy, "composite")
            cross_case = Case("gali_cross_weight", block_id, policy, "composite")
            same = payload_by_case.get(same_case.case_id)
            cross = payload_by_case.get(cross_case.case_id)
            if same is None or cross is None:
                continue
            for shock, vector_name in (
                ("technology", "values_technology"),
                ("demand", "values_demand"),
            ):
                for output_index, output_name in enumerate(
                    ("sd_price", "sd_wage", "sd_output_gap", "welfare_unconditional", "welfare_conditional")
                ):
                    same_value = float(same[vector_name][output_index])
                    cross_value = float(cross[vector_name][output_index])
                    rows.append(
                        {
                            "block_id": block_id,
                            "policy": policy,
                            "shock": shock,
                            "output": output_name,
                            "same_slope_raw": same_value,
                            "gali_cross_weight_raw": cross_value,
                            "cross_minus_same_raw": cross_value - same_value,
                            "display_scale": 100.0,
                            "cross_minus_same_display": 100.0 * (cross_value - same_value),
                        }
                    )
    return rows


def build_preflight_certificate(
    records_by_repetition: Mapping[str, Mapping[str, Mapping[str, Any]]]
) -> dict[str, Any]:
    expected_repetitions = {"repeat_1", "repeat_2"}
    expected_case_ids = {case.case_id for case in preflight_cases()}
    inventory_pass = (
        set(records_by_repetition) == expected_repetitions
        and all(
            set(records_by_repetition[repetition]) == expected_case_ids
            for repetition in expected_repetitions
        )
    )
    per_case_validation: dict[str, Any] = {}
    if inventory_pass:
        for repetition in sorted(expected_repetitions):
            per_case_validation[repetition] = {
                case.case_id: validate_case_payload(
                    case, records_by_repetition[repetition][case.case_id]
                )
                for case in preflight_cases()
            }
    all_case_vetoes_pass = inventory_pass and all(
        validation["accepted"]
        for repetition in per_case_validation.values()
        for validation in repetition.values()
    )
    invariant_checks: dict[str, Any] = {}
    deterministic_checks: dict[str, Any] = {}
    if inventory_pass:
        for repetition in sorted(expected_repetitions):
            for target in ("price", "wage"):
                same = Case("same_slope", "ehl_calvo", "strict", target)
                cross = Case("gali_cross_weight", "ehl_calvo", "strict", target)
                invariant_checks[f"{repetition}:{target}"] = compare_invariant_payloads(
                    records_by_repetition[repetition][same.case_id],
                    records_by_repetition[repetition][cross.case_id],
                )
        for case in preflight_cases():
            deterministic_checks[case.case_id] = compare_payloads(
                records_by_repetition["repeat_1"][case.case_id],
                records_by_repetition["repeat_2"][case.case_id],
                INVARIANT_TOLERANCE,
            )
    invariant_pass = bool(invariant_checks) and all(
        check["accepted"] for check in invariant_checks.values()
    )
    deterministic_pass = bool(deterministic_checks) and all(
        check["accepted"] for check in deterministic_checks.values()
    )
    selected_same_case = Case("same_slope", "ehl_calvo", "strict", "composite")
    selected_evaluation = (
        same_slope_table_evaluation(
            {
                selected_same_case.case_id: records_by_repetition["repeat_2"][
                    selected_same_case.case_id
                ]
            }
        )
        if inventory_pass
        else {"rows": [], "row_count": 0, "matched_count": 0}
    )
    selected_rows = [
        row
        for row in selected_evaluation.get("rows", [])
        if row["case_id"] == selected_same_case.case_id
    ]
    selected_same_slope_table_pass = (
        len(selected_rows) == 4
        and all(row["printed_precision_match"] for row in selected_rows)
    )
    accepted = bool(
        inventory_pass
        and all_case_vetoes_pass
        and invariant_pass
        and deterministic_pass
        and selected_same_slope_table_pass
    )
    return {
        "schema_version": "born_pfeifer_table4_preflight_certificate.v1",
        "accepted": accepted,
        "inventory_pass": inventory_pass,
        "all_case_vetoes_pass": all_case_vetoes_pass,
        "price_wage_definition_invariants_pass": invariant_pass,
        "fresh_repeat_determinism_pass": deterministic_pass,
        "selected_same_slope_table_cells_pass": selected_same_slope_table_pass,
        "per_case_validation": per_case_validation,
        "invariant_checks": invariant_checks,
        "deterministic_checks": deterministic_checks,
        "selected_same_slope_rows": selected_rows,
        "payloads": {
            repetition: dict(records)
            for repetition, records in records_by_repetition.items()
        },
        "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
        "focused_test_sha256": sha256_file(FOCUSED_TEST_PATH),
        "source_hashes": dict(SOURCE_HASHES),
        "nonclaim": "paired runtime preflight only; not full Table 4 reproduction or definition correctness",
    }


def validate_preflight_certificate(certificate: Mapping[str, Any]) -> None:
    if certificate.get("schema_version") != "born_pfeifer_table4_preflight_certificate.v1":
        raise RuntimeError("invalid preflight certificate schema")
    if certificate.get("accepted") is not True:
        raise RuntimeError("preflight certificate is not accepted")
    if certificate.get("implementation_sha256") != sha256_file(IMPLEMENTATION_PATH):
        raise RuntimeError("preflight implementation hash does not match current harness")
    if certificate.get("focused_test_sha256") != sha256_file(FOCUSED_TEST_PATH):
        raise RuntimeError("preflight focused-test hash does not match current tests")
    if certificate.get("source_hashes") != SOURCE_HASHES:
        raise RuntimeError("preflight source hashes do not match pinned sources")
    payloads = certificate.get("payloads", {})
    rebuilt = build_preflight_certificate(payloads)
    for field in (
        "accepted",
        "inventory_pass",
        "all_case_vetoes_pass",
        "price_wage_definition_invariants_pass",
        "fresh_repeat_determinism_pass",
        "selected_same_slope_table_cells_pass",
    ):
        if rebuilt[field] != certificate.get(field):
            raise RuntimeError(f"preflight certificate revalidation mismatch: {field}")


def _source_text() -> str:
    return SOURCE_MODEL.read_bytes().decode("latin-1")


def generate_model_text(definition: str) -> tuple[str, dict[str, Any]]:
    if definition not in DEFINITIONS:
        raise ValueError(f"unknown definition: {definition}")
    source = _source_text()
    for anchor in (
        SAME_STRICT_LINE,
        SAME_FLEXIBLE_LINE,
        TECH_STOCH_LINE,
        DEMAND_STOCH_LINE,
        TECH_UNCOND_CSOLVE_LINE,
        TECH_COND_CSOLVE_LINE,
        DEMAND_UNCOND_CSOLVE_LINE,
        DEMAND_COND_CSOLVE_LINE,
    ):
        if source.count(anchor) != 1:
            raise RuntimeError(f"source target anchor is not unique: {anchor}")
    generated = source
    replacements: list[dict[str, Any]] = []
    if definition == "gali_cross_weight":
        for old, new, role in (
            (SAME_STRICT_LINE, CROSS_STRICT_LINE, "strict_composite_target"),
            (SAME_FLEXIBLE_LINE, CROSS_FLEXIBLE_LINE, "flexible_composite_rule"),
        ):
            generated = generated.replace(old, new, 1)
            replacements.append({"role": role, "from": old, "to": new})
    else:
        replacements.extend(
            [
                {"role": "strict_composite_target", "from": SAME_STRICT_LINE, "to": SAME_STRICT_LINE},
                {"role": "flexible_composite_rule", "from": SAME_FLEXIBLE_LINE, "to": SAME_FLEXIBLE_LINE},
            ]
        )

    generated = generated.replace(
        TECH_STOCH_LINE,
        TECH_STOCH_LINE
        + "\n[phase_table4_dr_technology, phase_table4_info_technology, "
        + "phase_table4_M_technology, phase_table4_oo_technology] = "
        + "resol(0,M_,options_,oo_);",
        1,
    )
    generated = generated.replace(
        DEMAND_STOCH_LINE,
        DEMAND_STOCH_LINE
        + "\n[phase_table4_dr_demand, phase_table4_info_demand, "
        + "phase_table4_M_demand, phase_table4_oo_demand] = "
        + "resol(0,M_,options_,oo_);",
        1,
    )
    generated = generated.replace(
        TECH_UNCOND_CSOLVE_LINE,
        "[lambda_unconditional_technology,phase_table4_root_info_technology_unconditional]="
        "csolve('get_consumption_equivalent_unconditional_welfare',0,[],1e-8,1000,M_,oo_,options_)\n"
        "phase_table4_root_residual_technology_unconditional="
        "get_consumption_equivalent_unconditional_welfare("
        "lambda_unconditional_technology,M_,oo_,options_);",
        1,
    )
    generated = generated.replace(
        TECH_COND_CSOLVE_LINE,
        "[lambda_conditional_technology,phase_table4_root_info_technology_conditional]="
        "csolve('get_consumption_equivalent_conditional_welfare',"
        "lambda_unconditional_technology,[],1e-8,1000,M_,oo_,options_)\n"
        "phase_table4_root_residual_technology_conditional="
        "get_consumption_equivalent_conditional_welfare("
        "lambda_conditional_technology,M_,oo_,options_);",
        1,
    )
    generated = generated.replace(
        DEMAND_UNCOND_CSOLVE_LINE,
        "[lambda_unconditional_demand,phase_table4_root_info_demand_unconditional]="
        "csolve('get_consumption_equivalent_unconditional_welfare',0,[],1e-8,1000,M_,oo_,options_)\n"
        "phase_table4_root_residual_demand_unconditional="
        "get_consumption_equivalent_unconditional_welfare("
        "lambda_unconditional_demand,M_,oo_,options_);",
        1,
    )
    generated = generated.replace(
        DEMAND_COND_CSOLVE_LINE,
        "[lambda_conditional_demand,phase_table4_root_info_demand_conditional]="
        "csolve('get_consumption_equivalent_conditional_welfare',"
        "lambda_unconditional_demand,[],1e-8,1000,M_,oo_,options_)\n"
        "phase_table4_root_residual_demand_conditional="
        "get_consumption_equivalent_conditional_welfare("
        "lambda_conditional_demand,M_,oo_,options_);",
        1,
    )

    diagnostic_tail = r'''

% Generated Table 4 diagnostic export. Retrieved originals remain unchanged.
phase_table4_values_technology = values_technology;
phase_table4_values_demand = values_demand;
phase_table4_root_residuals = [ ...
    phase_table4_root_residual_technology_unconditional, ...
    phase_table4_root_residual_technology_conditional, ...
    phase_table4_root_residual_demand_unconditional, ...
    phase_table4_root_residual_demand_conditional ...
];
phase_table4_root_info = [ ...
    phase_table4_root_info_technology_unconditional, ...
    phase_table4_root_info_technology_conditional, ...
    phase_table4_root_info_demand_unconditional, ...
    phase_table4_root_info_demand_conditional ...
];
phase_table4_solver_info = [phase_table4_info_technology(1), phase_table4_info_demand(1)];
phase_table4_case_flags = [ ...
    @{Calvo}, @{SGU_framework}, @{strict_targeting}, ...
    @{price_targeting}, @{wage_targeting}, @{composite_targeting}, ...
    @{Ramsey_policy}, @{fixed_WPC_slope} ...
];
save('-mat7-binary', 'phase_table4_output.mat', ...
    'phase_table4_values_technology', 'phase_table4_values_demand', ...
    'phase_table4_root_residuals', 'phase_table4_root_info', ...
    'phase_table4_solver_info', 'phase_table4_case_flags');
'''
    if not generated.endswith("\n"):
        generated += "\n"
    generated += diagnostic_tail
    return generated, {
        "definition": definition,
        "source_encoding": "latin-1",
        "source_sha256": sha256_file(SOURCE_MODEL),
        "target_expression_replacements": replacements,
        "target_expression_replacement_count": 0 if definition == "same_slope" else 2,
        "instrumentation_role": "serialize source outputs and fresh root diagnostics",
    }


def target_only_text(definition: str) -> str:
    source = _source_text()
    if definition == "same_slope":
        return source
    if definition != "gali_cross_weight":
        raise ValueError(f"unknown definition: {definition}")
    return source.replace(SAME_STRICT_LINE, CROSS_STRICT_LINE, 1).replace(
        SAME_FLEXIBLE_LINE, CROSS_FLEXIBLE_LINE, 1
    )


def definition_diff() -> str:
    same = target_only_text("same_slope").splitlines(keepends=True)
    cross = target_only_text("gali_cross_weight").splitlines(keepends=True)
    return "".join(
        difflib.unified_diff(
            same,
            cross,
            fromfile="same_slope/Born_Pfeifer_2018_welfare.mod",
            tofile="gali_cross_weight/Born_Pfeifer_2018_welfare.mod",
        )
    )


def source_to_generated_diff(definition: str, generated: str) -> str:
    return "".join(
        difflib.unified_diff(
            _source_text().splitlines(keepends=True),
            generated.splitlines(keepends=True),
            fromfile="source/Born_Pfeifer_2018_welfare.mod",
            tofile=f"{definition}/Born_Pfeifer_2018_welfare.mod",
        )
    )


def validate_definition_diff(diff_text: str) -> dict[str, Any]:
    changed = [
        line
        for line in diff_text.splitlines()
        if line.startswith(("+", "-")) and not line.startswith(("+++", "---"))
    ]
    expected_fragments = (
        SAME_STRICT,
        SAME_FLEXIBLE,
        CROSS_STRICT,
        CROSS_FLEXIBLE,
    )
    return {
        "changed_line_count": len(changed),
        "all_expected_expressions_present": all(
            fragment in diff_text for fragment in expected_fragments
        ),
        "accepted": len(changed) == 4
        and all(fragment in diff_text for fragment in expected_fragments),
    }


def build_static_artifacts(output_dir: Path) -> dict[str, Any]:
    output_dir = output_dir.resolve()
    source_root = SOURCE_DIR.resolve()
    if output_dir == source_root or source_root in output_dir.parents:
        raise ValueError("generated output must not be inside the retrieved source tree")
    output_dir.mkdir(parents=True, exist_ok=False)
    provenance = verify_sources()
    generated_records: dict[str, Any] = {}
    for definition in DEFINITIONS:
        definition_dir = output_dir / "generated_models" / definition
        definition_dir.mkdir(parents=True)
        model_text, record = generate_model_text(definition)
        model_path = definition_dir / "Born_Pfeifer_2018_welfare.mod"
        model_path.write_bytes(model_text.encode("latin-1"))
        model_diff = source_to_generated_diff(definition, model_text)
        model_diff_path = definition_dir / "source_to_generated.diff"
        model_diff_path.write_text(model_diff, encoding="utf-8")
        helper_hashes: dict[str, str] = {}
        for helper in SOURCE_HELPERS:
            copied = definition_dir / helper.name
            shutil.copyfile(helper, copied)
            helper_hashes[helper.name] = sha256_file(copied)
        record.update(
            {
                "generated_model_path": repo_path(model_path),
                "generated_model_sha256": sha256_file(model_path),
                "source_to_generated_diff_path": repo_path(model_diff_path),
                "source_to_generated_diff_sha256": sha256_file(model_diff_path),
                "copied_helper_sha256": helper_hashes,
            }
        )
        generated_records[definition] = record

    diff_text = definition_diff()
    diff_path = output_dir / "definition_only.diff"
    diff_path.write_text(diff_text, encoding="utf-8")
    graph = {
        "composite_cases": [asdict(case) | {"case_id": case.case_id, "flags": case.flags} for case in composite_cases()],
        "preflight_cases": [asdict(case) | {"case_id": case.case_id, "flags": case.flags} for case in preflight_cases()],
        "remaining_composite_cases": [asdict(case) | {"case_id": case.case_id, "flags": case.flags} for case in remaining_composite_cases()],
        "preflight_repetitions": 2,
    }
    write_json(output_dir / "case_graph.json", graph)
    write_json(output_dir / "table4_corrected_composite_targets.json", table4_target_rows())
    checks = {
        "source_hashes": True,
        "composite_case_graph": validate_case_graph(composite_cases()),
        "preflight_case_graph": validate_case_graph(preflight_cases()),
        "remaining_case_graph": validate_case_graph(remaining_composite_cases()),
        "table4_targets": validate_table4_targets(),
        "definition_diff": validate_definition_diff(diff_text),
        "no_model_execution": True,
    }
    checks["accepted"] = bool(
        checks["composite_case_graph"]["accepted"]
        and checks["composite_case_graph"]["case_count"] == 16
        and checks["preflight_case_graph"]["accepted"]
        and checks["preflight_case_graph"]["case_count"] == 6
        and checks["remaining_case_graph"]["accepted"]
        and checks["remaining_case_graph"]["case_count"] == 14
        and checks["table4_targets"]["accepted"]
        and checks["definition_diff"]["accepted"]
    )
    write_json(output_dir / "static_validation.json", checks)
    manifest = {
        "schema_version": "born_pfeifer_table4_static_manifest.v1",
        "status": "stage0_static_only_no_model_execution",
        "command": [sys.executable, *sys.argv],
        "plan_file": PLAN_PATH,
        "result_file": RESULT_PATH,
        "output_dir": repo_path(output_dir),
        "source_provenance": provenance,
        "implementation_path": repo_path(IMPLEMENTATION_PATH),
        "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
        "focused_test_path": repo_path(FOCUSED_TEST_PATH),
        "focused_test_sha256": sha256_file(FOCUSED_TEST_PATH),
        "generated_records": generated_records,
        "definition_diff_path": repo_path(diff_path),
        "definition_diff_sha256": sha256_file(diff_path),
        "case_graph_sha256": sha256_file(output_dir / "case_graph.json"),
        "table4_targets_sha256": sha256_file(
            output_dir / "table4_corrected_composite_targets.json"
        ),
        "static_validation_sha256": sha256_file(output_dir / "static_validation.json"),
        "runtime_environment_expected": {
            "octave": "6.4.0",
            "dynare": "5.0",
            "dynare_matlab_path": str(DYNARE_MATLAB),
            "cpu_only": True,
        },
        "nonclaim": "static generated-copy substrate only; no model preprocessing, solution, Table 4 reproduction, or scientific runtime result",
    }
    write_json(output_dir / "static_manifest.json", manifest)
    return {"manifest": manifest, "validation": checks}


def octave_command(case: Case, work_dir: Path) -> list[str]:
    flags = " ".join(f"-D{name}={value}" for name, value in case.flags.items())
    runtime_dir = Path("/tmp") / f"born-pfeifer-table4-{case.case_id}"
    dispatch_message_literal = DISPATCH_UNDEFINED_MESSAGE.replace("'", "''")
    dynare_call = (
        f"dynare Born_Pfeifer_2018_welfare.mod {flags} "
        "noclearall nograph nointeractive nolog"
    )
    expression = (
        f"setenv('XDG_RUNTIME_DIR','{runtime_dir}'); "
        f"addpath('{DYNARE_MATLAB}'); "
        "try; "
        f"{dynare_call}; "
        "catch phase_table4_dispatch_error; "
        "if strcmp(phase_table4_dispatch_error.identifier,'Octave:undefined-function') "
        f"&& strcmp(phase_table4_dispatch_error.message,'{dispatch_message_literal}') "
        "&& exist('+Born_Pfeifer_2018_welfare/driver.m','file')==2; "
        f"disp('{DISPATCH_FALLBACK_MARKER}'); rehash; "
        "Born_Pfeifer_2018_welfare.driver; "
        "else; rethrow(phase_table4_dispatch_error); end; end"
    )
    return [str(OCTAVE), "--no-gui", "--quiet", "--eval", expression]


def run_case(case: Case, generated_root: Path, output_root: Path) -> dict[str, Any]:
    """Run one generated case. Caller must enforce explicit runtime authority."""
    work_dir = output_root / case.case_id
    if work_dir.exists():
        raise FileExistsError(f"runtime case directory already exists: {work_dir}")
    shutil.copytree(generated_root / case.definition, work_dir)
    command = octave_command(case, work_dir)
    started = time.monotonic()
    completed = subprocess.run(
        command,
        cwd=work_dir,
        check=False,
        capture_output=True,
        text=True,
        timeout=900,
        env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1"},
    )
    wall_time = time.monotonic() - started
    (work_dir / "octave_stdout.log").write_text(completed.stdout, encoding="utf-8")
    (work_dir / "octave_stderr.log").write_text(completed.stderr, encoding="utf-8")
    record = {
        "case": asdict(case),
        "case_id": case.case_id,
        "flags": case.flags,
        "command": command,
        "process_returncode": completed.returncode,
        "dispatch_fallback_used": DISPATCH_FALLBACK_MARKER in completed.stdout,
        "wall_time_seconds": wall_time,
        "work_dir": repo_path(work_dir),
        "stdout_path": repo_path(work_dir / "octave_stdout.log"),
        "stderr_path": repo_path(work_dir / "octave_stderr.log"),
    }
    write_json(work_dir / "process_record.json", record)
    if completed.returncode != 0:
        raise RuntimeError(f"Octave/Dynare failed for {case.case_id}")
    if not (work_dir / "phase_table4_output.mat").is_file():
        raise RuntimeError(f"runtime output missing for {case.case_id}")
    payload = load_runtime_payload(
        work_dir / "phase_table4_output.mat", case, completed.returncode
    )
    validation = validate_case_payload(case, payload)
    write_json(work_dir / "runtime_payload.json", payload)
    write_json(work_dir / "runtime_validation.json", validation)
    record.update(
        {
            "runtime_payload_path": repo_path(work_dir / "runtime_payload.json"),
            "runtime_payload_sha256": sha256_file(
                work_dir / "runtime_payload.json"
            ),
            "runtime_validation_path": repo_path(
                work_dir / "runtime_validation.json"
            ),
            "runtime_validation_sha256": sha256_file(
                work_dir / "runtime_validation.json"
            ),
            "runtime_validation_accepted": validation["accepted"],
        }
    )
    write_json(work_dir / "process_record.json", record)
    if not validation["accepted"]:
        raise RuntimeError(f"runtime veto failed for {case.case_id}")
    return payload


def _write_csv(path: Path, rows: Sequence[Mapping[str, Any]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fields = list(rows[0])
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def git_value(*args: str) -> str | None:
    try:
        completed = subprocess.run(
            ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return completed.stdout.strip() or None


def finalize_full_result(
    output_dir: Path,
    preflight_certificate: Mapping[str, Any],
    full_payloads: Mapping[str, Mapping[str, Any]],
    started: float,
) -> dict[str, Any]:
    preflight_repeat_2 = preflight_certificate["payloads"]["repeat_2"]
    all_payloads = {
        case_id: payload
        for case_id, payload in preflight_repeat_2.items()
        if case_id.endswith("__composite")
    }
    all_payloads.update(full_payloads)
    expected_ids = {case.case_id for case in composite_cases()}
    inventory_pass = set(all_payloads) == expected_ids
    per_case_validation = {
        case.case_id: validate_case_payload(case, all_payloads[case.case_id])
        for case in composite_cases()
        if case.case_id in all_payloads
    }
    all_vetoes_pass = inventory_pass and all(
        validation["accepted"] for validation in per_case_validation.values()
    )
    table_evaluation = same_slope_table_evaluation(all_payloads)
    delta_rows = definition_deltas(all_payloads)
    primary_pass = bool(
        all_vetoes_pass and table_evaluation["all_32_printed_cells_match"]
    )
    result = {
        "schema_version": "born_pfeifer_table4_runtime_result.v1",
        "status": (
            "same_slope_32_of_32_printed_cells_match"
            if primary_pass
            else "table4_primary_criterion_not_met"
        ),
        "primary_criterion_pass": primary_pass,
        "inventory_pass": inventory_pass,
        "all_runtime_vetoes_pass": all_vetoes_pass,
        "preflight_certificate_accepted": preflight_certificate["accepted"],
        "table4_same_slope_evaluation": table_evaluation,
        "definition_delta_row_count": len(delta_rows),
        "per_case_validation": per_case_validation,
        "nonclaims": [
            "neither definition is declared unqualifiedly correct or erroneous",
            "a corrected-table match is source/result alignment, not independent welfare validation",
            "cross-weight distance from corrected Table 4 is not a correctness ranking",
            "not exact author-runtime replication, final scientific truth, or product capability",
        ],
    }
    write_json(output_dir / "runtime_result.json", result)
    _write_csv(output_dir / "same_slope_table4_comparison.csv", table_evaluation["rows"])
    _write_csv(output_dir / "two_definition_deltas.csv", delta_rows)
    artifact_names = (
        "runtime_result.json",
        "same_slope_table4_comparison.csv",
        "two_definition_deltas.csv",
    )
    manifest = {
        "schema_version": "born_pfeifer_table4_runtime_manifest.v1",
        "git_commit": git_value("rev-parse", "HEAD"),
        "git_status_short": git_value("status", "--short"),
        "command": [sys.executable, *sys.argv],
        "environment": {
            "python": sys.version,
            "octave_expected": "6.4.0",
            "dynare_expected": "5.0",
            "dynare_matlab_path": str(DYNARE_MATLAB),
            "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
            "cpu_only_intentional": os.environ.get("CUDA_VISIBLE_DEVICES") == "-1",
        },
        "seeds": "N/A; deterministic theoretical-moment computation",
        "data_version": "corrected Table 4 in Born-Pfeifer 2025 corrigendum",
        "wall_time_seconds": time.monotonic() - started,
        "output_dir": repo_path(output_dir),
        "plan_file": PLAN_PATH,
        "result_file": RESULT_PATH,
        "source_hashes": dict(SOURCE_HASHES),
        "implementation_path": repo_path(IMPLEMENTATION_PATH),
        "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
        "focused_test_path": repo_path(FOCUSED_TEST_PATH),
        "focused_test_sha256": sha256_file(FOCUSED_TEST_PATH),
        "preflight_certificate_sha256": sha256_bytes(
            canonical_json_bytes(preflight_certificate)
        ),
        "artifact_sha256": {
            name: sha256_file(output_dir / name) for name in artifact_names
        },
        "primary_criterion_pass": primary_pass,
        "scientific_nonclaim": "source/result alignment plus two-definition comparator; not a normative correctness or exact-replication verdict",
    }
    write_json(output_dir / "run_manifest.json", manifest)
    return result


def run_authorized_mode(
    mode: str,
    output_dir: Path,
    execute_models: bool,
    preflight_certificate_path: Path | None,
) -> int:
    if not execute_models:
        raise PermissionError(
            "model execution is disarmed; explicit --execute-models is required"
        )
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        raise RuntimeError("CUDA_VISIBLE_DEVICES=-1 must be set before startup")
    if mode not in {"dispatch-probe", "preflight", "full"}:
        raise ValueError(f"unsupported runtime mode: {mode}")
    if output_dir.exists():
        raise FileExistsError(f"runtime output directory already exists: {output_dir}")
    started = time.monotonic()
    static_root = output_dir / "static_substrate"
    static = build_static_artifacts(static_root)
    if not static["validation"]["accepted"]:
        raise RuntimeError("static substrate failed")
    if mode == "dispatch-probe":
        if preflight_certificate_path is not None:
            raise ValueError(
                "--preflight-certificate is invalid in dispatch-probe mode"
            )
        case = Case("same_slope", "ehl_calvo", "strict", "wage")
        case_root = output_dir / "probe"
        error: str | None = None
        try:
            payload = run_case(
                case, static_root / "generated_models", case_root
            )
        except RuntimeError as exc:
            payload = None
            error = str(exc)
        process_record_path = case_root / case.case_id / "process_record.json"
        process_record = (
            _read_json(process_record_path) if process_record_path.is_file() else {}
        )
        accepted = bool(
            payload is not None
            and process_record.get("runtime_validation_accepted") is True
        )
        result = {
            "schema_version": "born_pfeifer_table4_dispatch_probe.v1",
            "status": (
                "wage_dispatch_compatibility_probe_passed"
                if accepted
                else "wage_dispatch_compatibility_probe_failed"
            ),
            "accepted": accepted,
            "case_id": case.case_id,
            "model_process_budget": 1,
            "model_processes_attempted": 1,
            "dispatch_fallback_used": process_record.get(
                "dispatch_fallback_used"
            ),
            "process_returncode": process_record.get("process_returncode"),
            "runtime_validation_accepted": process_record.get(
                "runtime_validation_accepted"
            ),
            "error": error,
            "process_record_path": repo_path(process_record_path),
            "implementation_sha256": sha256_file(IMPLEMENTATION_PATH),
            "focused_test_sha256": sha256_file(FOCUSED_TEST_PATH),
            "source_sha256": dict(SOURCE_HASHES),
            "cpu_only_intentional": os.environ.get("CUDA_VISIBLE_DEVICES") == "-1",
            "preflight_certificate_created": False,
            "expansion_authorized_or_unlocked": False,
            "nonclaim": (
                "single-case runtime compatibility diagnostic only; not a paired "
                "preflight, Table 4 result, welfare validation, definition ranking, "
                "or expansion authority"
            ),
        }
        write_json(output_dir / "dispatch_probe_result.json", result)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if accepted else 1
    if mode == "preflight":
        if preflight_certificate_path is not None:
            raise ValueError("--preflight-certificate is invalid in preflight mode")
        records: dict[str, dict[str, Mapping[str, Any]]] = {}
        for repetition in ("repeat_1", "repeat_2"):
            repetition_root = output_dir / repetition
            records[repetition] = {}
            for case in preflight_cases():
                records[repetition][case.case_id] = run_case(
                    case, static_root / "generated_models", repetition_root
                )
        certificate = build_preflight_certificate(records)
        certificate["wall_time_seconds"] = time.monotonic() - started
        certificate["output_dir"] = repo_path(output_dir)
        write_json(output_dir / "preflight_certificate.json", certificate)
        print(json.dumps(certificate, indent=2, sort_keys=True))
        return 0 if certificate["accepted"] else 1

    if preflight_certificate_path is None:
        raise PermissionError("full mode requires --preflight-certificate")
    preflight_certificate = _read_json(preflight_certificate_path)
    validate_preflight_certificate(preflight_certificate)
    full_payloads: dict[str, Mapping[str, Any]] = {}
    for case in remaining_composite_cases():
        full_payloads[case.case_id] = run_case(
            case, static_root / "generated_models", output_dir / "full"
        )
    result = finalize_full_result(
        output_dir, preflight_certificate, full_payloads, started
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["primary_criterion_pass"] else 1


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        choices=("static", "dispatch-probe", "preflight", "full"),
        default="static",
    )
    parser.add_argument(
        "--preflight-certificate",
        type=Path,
        help="Accepted preflight certificate required for full mode.",
    )
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument(
        "--execute-models",
        action="store_true",
        help=(
            "Explicitly arm Octave/Dynare execution for dispatch-probe, "
            "preflight, or full modes."
        ),
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    if args.mode == "static":
        if args.execute_models:
            raise ValueError("--execute-models is invalid in static mode")
        result = build_static_artifacts(args.output_dir)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if result["validation"]["accepted"] else 1
    return run_authorized_mode(
        args.mode,
        args.output_dir,
        args.execute_models,
        args.preflight_certificate,
    )


if __name__ == "__main__":
    raise SystemExit(main())
