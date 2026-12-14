#!/usr/bin/env python3
"""Independent reconstruction of Born-Pfeifer's Table 2 mapping.

The implementation follows paper equations (2.21)-(2.23) and (3.7). It does
not import or execute the retrieved MATLAB or Dynare sources.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import time
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[6]
PLAN_PATH = (
    "docs/plans/"
    "audit_replicate_second_paper_born_pfeifer_technical_reading_and_alignment_2026_07_13.md"
)
RESULT_PATH = (
    "docs/AIpostdoc/results/"
    "audit_replicate_second_paper_born_pfeifer_technical_reading_and_alignment_2026_07_13.md"
)
SOURCE_PATHS = {
    "working_paper": (
        "docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/"
        "00_seed_papers/born_pfeifer_2016_dynare_working_paper_51.pdf"
    ),
    "corrigendum": (
        "docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/"
        "00_seed_papers/born_pfeifer_2025_corrigendum.pdf"
    ),
    "gali_textbook": (
        ".localsources/textbooks/"
        "An Introduction to the New Keynesian Framework and Its applications "
        "2nd Edition Gali(15).pdf"
    ),
    "current_welfare_model": (
        "docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/"
        "03_code_and_replication_sources/DSGE_mod_current/Born_Pfeifer_2018_welfare.mod"
    ),
    "pre_correction_welfare_model": (
        "docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/"
        "03_code_and_replication_sources/DSGE_mod_pre_correction/"
        "Born_Pfeifer_2018_welfare_pre_fix_05a8f0aa.mod"
    ),
    "dedicated_mapping_code": (
        "docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/"
        "03_code_and_replication_sources/wage_pc/compute_Rotemberg_parameter.m"
    ),
}
SOURCE_HASHES = {
    "working_paper": "0415f2400367f0d0ddc2124cf46663ef60dfd0a95dc83a823ee6de3fbe12f434",
    "corrigendum": "db13d354d23d1761ff5030fd5938d56954ecd3915a5d603fc8a3aea79c6fd9b4",
    "gali_textbook": "e00a358eff3cfce86a0e707e241658d8dca299f83af6b1e9572b32b4e3825c77",
    "current_welfare_model": "be99a5d117a63b359aef241f6aa375e4460c3e0a42eb6f1308c3e42ebe94c297",
    "pre_correction_welfare_model": "403abc5430619c7c69a339b972080152c9b03d43a87b3579e81d49f4544ef324",
    "dedicated_mapping_code": "fe9dbfeac8c2f86176d421a26a53f9c878bffb3638cad81d442fb911971606f5",
}

CORRIGENDUM_CURRENT_COMPOSITE_EXPRESSION = (
    "Pi_w^(lambda_w/(lambda_w+lambda_p))*Pi^(lambda_p/(lambda_w+lambda_p))"
)
GALI_CROSS_WEIGHT_COMPOSITE_EXPRESSION = (
    "Pi^(lambda_w/(lambda_w+lambda_p))*Pi_w^(lambda_p/(lambda_w+lambda_p))"
)


@dataclass(frozen=True)
class MappingCalibration:
    beta: float = 0.99
    labor_tax: float = 0.21
    epsilon_w: float = 11.0
    epsilon_p: float = 11.0
    alpha: float = 1.0 / 3.0
    mrs_elasticity: float = 1.0
    theta_w: float = 0.75
    fixed_costs: bool = True


BASELINE = MappingCalibration()


# Values are transcribed from WP51 Table 2 and compared at its two-decimal precision.
PAPER_TABLE2 = {
    "mrs_elasticity": {
        "values": (0.25, 1.0, 1.5),
        "SGU": ("61.36", "61.36", "61.36"),
        "EHL": ("230.10", "736.31", "1073.79"),
    },
    "beta": {
        "values": (0.985, 0.99, 0.995),
        "SGU": ("60.48", "61.36", "62.27"),
        "EHL": ("725.74", "736.31", "747.19"),
    },
    "epsilon_w": {
        "values": (6.0, 11.0, 21.0),
        "SGU": ("30.68", "61.36", "122.72"),
        "EHL": ("214.76", "736.31", "2699.81"),
    },
    "labor_tax": {
        "values": (0.0, 0.21, 0.4),
        "SGU": ("77.67", "61.36", "46.60"),
        "EHL": ("932.04", "736.31", "559.22"),
    },
    "fixed_costs": {
        "values": (True, False),
        "SGU": ("61.36", "55.78"),
        "EHL": ("736.31", "669.37"),
    },
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path.resolve())


def write_json(path: Path, payload: Any) -> None:
    path.write_text(
        json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def git_value(*args: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip() or None


def adjustment_cost_share(calibration: MappingCalibration) -> float:
    labor_share = 1.0 - calibration.alpha
    if calibration.fixed_costs:
        return labor_share
    return (calibration.epsilon_p - 1.0) / calibration.epsilon_p * labor_share


def calvo_slope(calibration: MappingCalibration, framework: str) -> float:
    if framework not in {"SGU", "EHL"}:
        raise ValueError(f"unknown framework: {framework}")
    insurance_factor = (
        1.0 + calibration.epsilon_w * calibration.mrs_elasticity
        if framework == "EHL"
        else 1.0
    )
    numerator = (1.0 - calibration.theta_w) * (
        1.0 - calibration.beta * calibration.theta_w
    )
    return numerator / (calibration.theta_w * insurance_factor)


def implied_rotemberg_parameter(
    calibration: MappingCalibration, framework: str
) -> float:
    if framework not in {"SGU", "EHL"}:
        raise ValueError(f"unknown framework: {framework}")
    insurance_factor = (
        1.0 + calibration.epsilon_w * calibration.mrs_elasticity
        if framework == "EHL"
        else 1.0
    )
    numerator = (
        (calibration.epsilon_w - 1.0)
        * (1.0 - calibration.labor_tax)
        * adjustment_cost_share(calibration)
        * calibration.theta_w
        * insurance_factor
    )
    denominator = (1.0 - calibration.theta_w) * (
        1.0 - calibration.beta * calibration.theta_w
    )
    return numerator / denominator


def rotemberg_slope(
    calibration: MappingCalibration, framework: str
) -> float:
    phi_w = implied_rotemberg_parameter(calibration, framework)
    return (
        (calibration.epsilon_w - 1.0)
        * (1.0 - calibration.labor_tax)
        * adjustment_cost_share(calibration)
        / phi_w
    )


def table2_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for panel, panel_contract in PAPER_TABLE2.items():
        for framework in ("SGU", "EHL"):
            for value, paper_printed in zip(
                panel_contract["values"], panel_contract[framework], strict=True
            ):
                calibration = replace(BASELINE, **{panel: value})
                computed = implied_rotemberg_parameter(calibration, framework)
                computed_printed = f"{computed:.2f}"
                rows.append(
                    {
                        "panel": panel,
                        "varied_value": value,
                        "framework": framework,
                        "paper_printed": paper_printed,
                        "computed_unrounded": computed,
                        "computed_printed": computed_printed,
                        "printed_precision_match": computed_printed == paper_printed,
                        "slope_residual": rotemberg_slope(calibration, framework)
                        - calvo_slope(calibration, framework),
                    }
                )
    return rows


def welfare_composite_diagnostic() -> dict[str, Any]:
    beta = 0.99
    theta_p = 0.75
    alpha = 0.25
    epsilon_p = 9.0
    theta_w = 0.75
    epsilon_w = 4.5
    mrs_elasticity = 5.0
    lambda_p = (
        (1.0 - theta_p)
        * (1.0 - beta * theta_p)
        / theta_p
        * ((1.0 - alpha) / (1.0 - alpha + alpha * epsilon_p))
    )
    lambda_w_derived = (
        (1.0 - theta_w)
        * (1.0 - beta * theta_w)
        / (theta_w * (1.0 + epsilon_w * mrs_elasticity))
    )
    lambda_w_code = 0.003652482269504
    definitions = composite_definition_diagnostic(lambda_p, lambda_w_derived)
    return {
        "inputs": {
            "beta": beta,
            "theta_p": theta_p,
            "alpha": alpha,
            "epsilon_p": epsilon_p,
            "theta_w": theta_w,
            "epsilon_w": epsilon_w,
            "mrs_elasticity": mrs_elasticity,
        },
        "lambda_p": lambda_p,
        "lambda_w_derived": lambda_w_derived,
        "lambda_w_code_constant": lambda_w_code,
        "lambda_w_absolute_difference": abs(lambda_w_derived - lambda_w_code),
        "target_definitions": definitions,
    }


def composite_definition_diagnostic(lambda_p: float, lambda_w: float) -> dict[str, Any]:
    """Compare the signed real-wage-gap coefficient under both source definitions."""
    if lambda_p <= 0.0 or lambda_w <= 0.0:
        raise ValueError("Phillips-curve slopes must be positive")
    total = lambda_p + lambda_w

    def definition(price_weight: float, wage_weight: float) -> dict[str, float]:
        return {
            "price_inflation_weight": price_weight,
            "wage_inflation_weight": wage_weight,
            "weight_sum": price_weight + wage_weight,
            "real_wage_gap_coefficient": (
                price_weight * lambda_p - wage_weight * lambda_w
            ),
        }

    return {
        "gali_cross_weight": definition(lambda_w / total, lambda_p / total),
        "corrigendum_current_same_slope": definition(
            lambda_p / total, lambda_w / total
        ),
        "same_slope_expected_real_wage_gap_coefficient": lambda_p - lambda_w,
        "interpretation": (
            "Gali (2015) equation (36) follows from cross-weighting equations "
            "(18) and (20); the corrigendum/current same-slope weights leave a "
            "nonzero real-wage-gap term when lambda_p differs from lambda_w."
        ),
    }


def composite_source_alignment() -> dict[str, Any]:
    current = (ROOT / SOURCE_PATHS["current_welfare_model"]).read_text(
        encoding="utf-8", errors="replace"
    )
    pre_fix = (ROOT / SOURCE_PATHS["pre_correction_welfare_model"]).read_text(
        encoding="utf-8", errors="replace"
    )

    # Historical expressions occur in the current file's correction comment.
    # The alignment contract concerns active model equations only.
    def active_source(text: str) -> str:
        without_blocks = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
        active_lines = []
        for line in without_blocks.splitlines():
            active_lines.append(line.split("//", 1)[0].split("%", 1)[0])
        return "\n".join(active_lines)

    current_active = active_source(current)
    pre_fix_active = active_source(pre_fix)
    checks = {
        "current_contains_corrigendum_same_slope_expression": (
            CORRIGENDUM_CURRENT_COMPOSITE_EXPRESSION in current_active
        ),
        "current_excludes_gali_cross_weight_expression": (
            GALI_CROSS_WEIGHT_COMPOSITE_EXPRESSION not in current_active
        ),
        "pre_fix_contains_gali_cross_weight_expression": (
            GALI_CROSS_WEIGHT_COMPOSITE_EXPRESSION in pre_fix_active
        ),
        "pre_fix_excludes_corrigendum_same_slope_expression": (
            CORRIGENDUM_CURRENT_COMPOSITE_EXPRESSION not in pre_fix_active
        ),
    }
    return {"checks": checks, "accepted": all(checks.values())}


def alpha_inconsistency_diagnostic() -> dict[str, Any]:
    code_branch = BASELINE
    literal_prose_branch = replace(BASELINE, alpha=0.3)
    rows = []
    for framework in ("SGU", "EHL"):
        code_value = implied_rotemberg_parameter(code_branch, framework)
        prose_value = implied_rotemberg_parameter(literal_prose_branch, framework)
        rows.append(
            {
                "framework": framework,
                "table_and_code_alpha_one_third": code_value,
                "literal_prose_alpha_point_three": prose_value,
                "absolute_difference": prose_value - code_value,
                "table_and_code_printed": f"{code_value:.2f}",
                "literal_prose_printed": f"{prose_value:.2f}",
            }
        )
    return {
        "paper_table_note_alpha": 0.3,
        "paper_prose_declared_labor_share": 2.0 / 3.0,
        "author_code_alpha": 1.0 / 3.0,
        "classification": "printed_rounding_or_inconsistent_calibration_label",
        "rows": rows,
        "nonclaim": "The evidence identifies the branch used by the table; it does not establish author intent or a final typo verdict.",
    }


def validate_source_hashes() -> dict[str, Any]:
    observed = {
        source_id: sha256_file(ROOT / relative)
        for source_id, relative in SOURCE_PATHS.items()
    }
    matches = {
        source_id: observed[source_id] == expected
        for source_id, expected in SOURCE_HASHES.items()
    }
    return {"observed": observed, "matches": matches, "accepted": all(matches.values())}


def build_result() -> dict[str, Any]:
    rows = table2_rows()
    source_hash_validation = validate_source_hashes()
    source_alignment = composite_source_alignment()
    max_slope_residual = max(abs(float(row["slope_residual"])) for row in rows)
    printed_matches = all(bool(row["printed_precision_match"]) for row in rows)
    composite = welfare_composite_diagnostic()
    definitions = composite["target_definitions"]
    gali_residual = definitions["gali_cross_weight"][
        "real_wage_gap_coefficient"
    ]
    same_slope_residual = definitions["corrigendum_current_same_slope"][
        "real_wage_gap_coefficient"
    ]
    expected_same_slope_residual = definitions[
        "same_slope_expected_real_wage_gap_coefficient"
    ]
    checks = {
        "all_28_table2_cells_match_printed_precision": printed_matches,
        "maximum_slope_identity_residual_at_most_1e-14": max_slope_residual <= 1e-14,
        "source_hashes_match": bool(source_hash_validation["accepted"]),
        "current_and_pre_fix_expressions_are_source_neutrally_classified": bool(
            source_alignment["accepted"]
        ),
        "derived_lambda_w_matches_code_constant_at_1e-15": (
            composite["lambda_w_absolute_difference"] <= 1e-15
        ),
        "gali_cross_weight_real_wage_gap_coefficient_is_zero": (
            abs(gali_residual) <= 1e-18
        ),
        "same_slope_real_wage_gap_coefficient_matches_lambda_difference": (
            abs(same_slope_residual - expected_same_slope_residual) <= 1e-18
        ),
    }
    return {
        "schema_version": "born_pfeifer_table2_mapping_result.v2",
        "status": (
            "accepted_table2_reconstruction_composite_definition_conflict_exposed"
            if all(checks.values())
            else "vetoed"
        ),
        "scientific_question": (
            "Do paper equations (2.21)-(2.23) and (3.7) reproduce Table 2, "
            "and which source-defined composite target cancels the real-wage-gap "
            "terms in Gali (2015) equations (18) and (20)?"
        ),
        "baseline": asdict(BASELINE),
        "table2_source": "Dynare Working Paper 51, Table 2, pp. 12-13",
        "table2_rows": rows,
        "alpha_inconsistency": alpha_inconsistency_diagnostic(),
        "composite_weight_diagnostic": composite,
        "composite_source_alignment": source_alignment,
        "source_hash_validation": source_hash_validation,
        "validation": {
            "checks": checks,
            "maximum_absolute_slope_identity_residual": max_slope_residual,
            "table2_cell_count": len(rows),
            "failed_table2_cells": [
                row for row in rows if not row["printed_precision_match"]
            ],
            "accepted": all(checks.values()),
        },
        "decision": {
            "engineering_correctness": "pass_for_independent_standard_library_implementation",
            "numerical_validity": "pass_at_printed_precision_and_machine_slope_identity",
            "scientific_interpretation": (
                "The paper's first-order mapping and Table 2 are internally reproducible under alpha=1/3; "
                "the literal alpha=0.3 prose branch is inconsistent with the printed table. "
                "Gali's cross-weight composite cancels the signed real-wage-gap terms, while the "
                "corrigendum/current same-slope composite does not when the slopes differ."
            ),
            "next_justified_action": (
                "independently review the definition audit and design a two-definition Table 4 runtime before requesting retrieved-code execution"
            ),
            "not_concluded": [
                "corrigendum_is_wrong",
                "published_article_equation_verified_from_primary_pdf",
                "welfare_table_reproduction",
                "runtime_compatibility",
                "global_calvo_rotemberg_equivalence",
                "exact_replication",
                "final_typo_verdict",
            ],
        },
        "post_run_red_team": {
            "strongest_alternative_explanation": (
                "The Gali cancellation property may not be the only criterion intended by Born-Pfeifer's "
                "published nonlinear target; the published article PDF was not durably accessible."
            ),
            "overturning_result": (
                "A source-grounded derivation showing that the same-slope target is the relevant object "
                "despite its nonzero Gali real-wage-gap coefficient, or a source-authoritative Table 2 "
                "version establishing literal alpha=0.3."
            ),
            "weakest_evidence": (
                "The final article version was not captured as a PDF, and the welfare branch has not been executed."
            ),
        },
    }


def write_csv(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    fields = (
        "panel",
        "varied_value",
        "framework",
        "paper_printed",
        "computed_unrounded",
        "computed_printed",
        "printed_precision_match",
        "slope_residual",
    )
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def run(output_dir: Path, command: list[str]) -> dict[str, Any]:
    started = time.perf_counter()
    output_dir.mkdir(parents=True, exist_ok=True)
    result = build_result()
    result_path = output_dir / "reconstruction_result.json"
    table_path = output_dir / "table2_reconstruction.csv"
    write_json(result_path, result)
    write_csv(table_path, result["table2_rows"])
    wall_time = time.perf_counter() - started
    manifest = {
        "schema_version": "born_pfeifer_table2_mapping_run_manifest.v2",
        "status": result["status"],
        "git_commit": git_value("rev-parse", "HEAD"),
        "git_worktree_status": "dirty" if git_value("status", "--porcelain") else "clean",
        "command": command,
        "environment": {
            "python": sys.version.split()[0],
            "executable": sys.executable,
            "platform": platform.platform(),
            "conda_env": os.environ.get("CONDA_DEFAULT_ENV"),
            "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
            "cpu_gpu_status": "CPU-only; GPU intentionally hidden",
        },
        "data_version": "N/A; analytical paper table",
        "random_seeds": "N/A; deterministic analytical reconstruction",
        "wall_time_seconds": wall_time,
        "plan_file": PLAN_PATH,
        "result_file": RESULT_PATH,
        "source_paths": SOURCE_PATHS,
        "source_hashes": SOURCE_HASHES,
        "output_artifacts": {
            display_path(result_path): sha256_file(result_path),
            display_path(table_path): sha256_file(table_path),
        },
        "nonclaim": "This manifest records an independent formula reconstruction, not execution of retrieved code or welfare-table replication.",
    }
    write_json(output_dir / "run_manifest.json", manifest)
    return result


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    command = [sys.executable, str(Path(__file__).resolve()), "--output-dir", str(args.output_dir)]
    result = run(args.output_dir.resolve(), command)
    print(json.dumps({"status": result["status"], "validation": result["validation"]}, indent=2))
    return 0 if result["validation"]["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
