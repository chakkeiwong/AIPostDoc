#!/usr/bin/env python3
"""Read-only D55 pydsge/Dynare alignment extractor."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
D48_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19"
)
D5_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_2026_06_18"
)

PYDSGE_L68A = D48_PACKAGE / "local_inputs/bgs_rnk_exo_l68a_benchmark_variant.yaml"
PYDSGE_L68B = D48_PACKAGE / "local_inputs/bgs_rnk_exo_l68b_benchmark_copy.yaml"
D54A_RESULT = D48_PACKAGE / "run/d54a_dual_output_100step_result.json"
D54A_BACKEND_SUMMARY = D48_PACKAGE / "run/d54a_branch_backend_summary.tsv"
DYNARE_MOD = D5_PACKAGE / "run/cand_l64a_l68a_eq8a_d5.mod"
D5_RESULT = D5_PACKAGE / "d5_steady_check_model_diagnostics_result.md"


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_tsv(path: Path, header: list[str], rows: list[list[object]]) -> None:
    lines = ["\t".join(header)]
    for row in rows:
        lines.append("\t".join(str(item).replace("\n", " ") for item in row))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def yaml_section(text: str, start_marker: str, stop_markers: list[str]) -> str:
    start = text.index(start_marker)
    tail = text[start:]
    stops = [tail.find(marker, len(start_marker)) for marker in stop_markers]
    stops = [pos for pos in stops if pos >= 0]
    end = min(stops) if stops else len(tail)
    return tail[:end]


def yaml_variables(text: str) -> list[str]:
    match = re.search(r"variables:\s*\[(.*?)\]", text, re.S)
    if not match:
        return []
    return [item.strip() for item in match.group(1).replace("\n", " ").split(",") if item.strip()]


def dynare_vars(text: str, block: str) -> list[str]:
    match = re.search(rf"{block}\s+(.*?);", text, re.S)
    if not match:
        return []
    return [item for item in re.split(r"\s+", match.group(1).strip()) if item]


def yaml_model_equations(text: str) -> list[str]:
    section = yaml_section(text, "  model:", ["  constraint:", "  observables:", "calibration:"])
    return [line.strip()[2:].strip() for line in section.splitlines() if line.strip().startswith("~ ")]


def yaml_constraint_equations(text: str) -> list[str]:
    section = yaml_section(text, "  constraint:", ["  observables:", "calibration:"])
    return [line.strip()[2:].strip() for line in section.splitlines() if line.strip().startswith("~ ")]


def dynare_named_equations(text: str) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("[name="):
            name_match = re.search(r"\[name='([^']+)'\]", line)
            name = name_match.group(1) if name_match else line
            expr_lines: list[str] = []
            i += 1
            while i < len(lines):
                current = lines[i].strip()
                if current.startswith("[name="):
                    i -= 1
                    break
                if current == "":
                    i += 1
                    continue
                expr_lines.append(current)
                if current.endswith(";"):
                    break
                i += 1
            expr = " ".join(expr_lines).rstrip(";").strip()
            rows.append((name, expr))
        i += 1
    return rows


def normalize(expr: str) -> str:
    cleaned = expr.lower()
    cleaned = cleaned.replace("+1", "1")
    cleaned = cleaned.replace(" ", "")
    cleaned = cleaned.replace(";", "")
    return cleaned


def contains_expr(text: str, snippet: str) -> bool:
    return normalize(snippet) in normalize(text)


def main() -> None:
    out = PACKAGE / "run"
    out.mkdir(parents=True, exist_ok=True)

    pydsge_a = read(PYDSGE_L68A)
    pydsge_b = read(PYDSGE_L68B)
    dynare = read(DYNARE_MOD)
    d54a = json.loads(read(D54A_RESULT))

    inventory_rows = []
    for artifact_id, path, role in [
        ("pydsge_l68a_benchmark_yaml", PYDSGE_L68A, "D54-A planning-leading pydsge benchmark lane"),
        ("pydsge_l68b_benchmark_yaml", PYDSGE_L68B, "D54-A official-YAML pydsge comparator lane"),
        ("pydsge_d54a_result_json", D54A_RESULT, "D54-A pydsge runtime/result manifest"),
        ("pydsge_d54a_backend_summary", D54A_BACKEND_SUMMARY, "D54-A pydsge backend summary"),
        ("dynare_d5_mod", DYNARE_MOD, "D5 planning-leading Dynare candidate"),
        ("dynare_d5_result", D5_RESULT, "D5 Dynare diagnostic result note"),
    ]:
        inventory_rows.append([artifact_id, rel(path), role, path.exists(), sha256(path)])

    write_tsv(
        out / "d55_artifact_inventory.tsv",
        ["artifact_id", "path", "role", "exists", "sha256"],
        inventory_rows,
    )

    vars_a = yaml_variables(pydsge_a)
    vars_dynare = dynare_vars(dynare, "var")
    shocks_dynare = dynare_vars(dynare, "varexo")
    equations_a = yaml_model_equations(pydsge_a)
    constraints_a = yaml_constraint_equations(pydsge_a)
    dynare_equations = dynare_named_equations(dynare)
    dynare_names = [name for name, _ in dynare_equations]
    dynare_constraint_count = sum("constrained rate placeholder" in name for name in dynare_names)
    dynare_model_count_without_constraint = len(dynare_equations) - dynare_constraint_count

    branch_rows = [
        [
            "L64",
            "banker SDF",
            "omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)",
            "NRP-015A L64-A_CODE_EULER_NEGATIVE_RD_LAG banker SDF YAML-L64",
            contains_expr(pydsge_a, "omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)"),
            any("NRP-015A" in name for name in dynare_names),
            "aligned_branch_component",
        ],
        [
            "L68",
            "new bankers net worth",
            "nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))",
            "NRP-017A L68-A_BANK_HELD_KB_BB new-bankers net worth source-favored",
            contains_expr(pydsge_a, "nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))"),
            any("NRP-017A" in name for name in dynare_names),
            "aligned_branch_component",
        ],
        [
            "L68B",
            "official YAML comparator new bankers net worth",
            "nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))",
            "not in planning-leading Dynare D5 candidate",
            contains_expr(pydsge_b, "nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))"),
            False,
            "retained_comparator_not_dynare_planning_candidate",
        ],
        [
            "EQ8",
            "capital accumulation shock factor",
            "k = (1-k_1)*k(-1)+k_1*i + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i",
            "NRP-009 EQ8-A_BGS_SOURCE_YAML_FACTOR capital accumulation YAML-L45",
            contains_expr(pydsge_a, "k = (1-k_1)*k(-1)+k_1*i + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i"),
            any("EQ8-A_BGS_SOURCE_YAML_FACTOR capital accumulation" in name for name in dynare_names),
            "aligned_branch_component",
        ],
        [
            "EQ8-flex",
            "flex capital accumulation shock factor",
            "kf = (1-k_1)*kf(-1)+k_1*i_f + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i",
            "NRP-009 EQ8-A_BGS_SOURCE_YAML_FACTOR flex capital accumulation YAML-L104",
            contains_expr(pydsge_a, "kf = (1-k_1)*kf(-1)+k_1*i_f + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i"),
            any("EQ8-A_BGS_SOURCE_YAML_FACTOR flex capital accumulation" in name for name in dynare_names),
            "aligned_branch_component",
        ],
    ]
    write_tsv(
        out / "d55_branch_equation_mapping.tsv",
        [
            "branch_id",
            "component",
            "pydsge_l68a_anchor",
            "dynare_anchor",
            "pydsge_l68a_present",
            "dynare_present",
            "classification",
        ],
        branch_rows,
    )

    observable_names = [
        "GDP",
        "Cons",
        "Inv",
        "Lab",
        "Infl",
        "Wage",
        "FFR",
        "CB_Bonds_10Y",
        "CBL",
        "CB_Loans",
        "GZSpread",
    ]
    shock_names = [
        "e_z",
        "e_u",
        "e_g",
        "e_i",
        "e_r",
        "e_p",
        "e_w",
        "e_lk",
        "e_qe_b",
        "e_qe_k",
        "e_cbl",
    ]
    obs_rows = []
    for obs in observable_names:
        obs_rows.append(
            [
                "observable",
                obs,
                obs in pydsge_a,
                obs in dynare,
                "commented_measurement_anchor_only_in_dynare" if obs in dynare else "missing_in_dynare",
            ]
        )
    for shock in shock_names:
        obs_rows.append(
            [
                "shock",
                shock,
                shock in pydsge_a,
                shock in shocks_dynare,
                "structural_shock_name_aligned" if shock in shocks_dynare else "missing_in_dynare",
            ]
        )
    write_tsv(
        out / "d55_observable_shock_mapping.tsv",
        ["kind", "name", "pydsge_l68a_present", "dynare_present", "classification"],
        obs_rows,
    )

    variable_overlap = sorted(set(vars_a).intersection(vars_dynare))
    component_rows = [
        [
            "endogenous_variable_names",
            len(vars_a),
            len(vars_dynare),
            len(variable_overlap),
            sorted(set(vars_a).difference(vars_dynare)),
            sorted(set(vars_dynare).difference(vars_a)),
            "aligned" if set(vars_a) == set(vars_dynare) else "mismatch",
        ],
        [
            "exogenous_shock_names",
            11,
            len(shocks_dynare),
            len(set(shock_names).intersection(shocks_dynare)),
            sorted(set(shock_names).difference(shocks_dynare)),
            sorted(set(shocks_dynare).difference(shock_names)),
            "aligned" if set(shock_names) == set(shocks_dynare) else "mismatch",
        ],
        [
            "structural_model_equation_count",
            len(equations_a),
            dynare_model_count_without_constraint,
            len(equations_a) if len(equations_a) == dynare_model_count_without_constraint else 0,
            "",
            "",
            "aligned_count_before_constraint_row" if len(equations_a) == dynare_model_count_without_constraint else "count_mismatch",
        ],
        [
            "constraint_equation_count",
            len(constraints_a),
            dynare_constraint_count,
            len(constraints_a) if len(constraints_a) == dynare_constraint_count else 0,
            "",
            "",
            "aligned_count_but_solver_semantics_not_certified",
        ],
        [
            "pydsge_backend_dimension",
            "54",
            "N/A",
            "N/A",
            "",
            "",
            "pydsge_empirical_backend_only",
        ],
        [
            "dynare_d5_auxiliary_equations",
            "N/A",
            "79 equations after auxiliaries; 75 original tagged rows",
            "N/A",
            "",
            "",
            "dynare_diagnostic_surface_only",
        ],
        [
            "likelihood_data_bridge",
            "present_in_pydsge_D54A",
            "absent_in_D5_dynare_diagnostic",
            0,
            "Dynare D5 has no estimation/data likelihood counterpart",
            "pydsge likelihood backend not represented in Dynare D5",
            "blocks_full_pydsge_dynare_equivalence_certificate",
        ],
        [
            "constraint_solver_semantics",
            "pydsge constrained r=rn surface",
            "Dynare linear model row r=rn, no OccBin/ZLB solve in D5",
            0,
            "No cross-solver constrained-solution evidence",
            "No D5 OBC/ZLB runtime",
            "blocks_policy_zlb_equivalence_certificate",
        ],
    ]
    write_tsv(
        out / "d55_component_coverage.tsv",
        [
            "component",
            "pydsge_value",
            "dynare_value",
            "matched_count",
            "pydsge_only",
            "dynare_only",
            "classification",
        ],
        component_rows,
    )

    branch_pass = all(row[4] and row[5] for row in branch_rows if row[0] in {"L64", "L68", "EQ8", "EQ8-flex"})
    vars_pass = set(vars_a) == set(vars_dynare)
    shocks_pass = set(shock_names) == set(shocks_dynare)
    full_certificate_pass = branch_pass and vars_pass and shocks_pass and False

    summary = {
        "branch_pass": branch_pass,
        "variable_set_pass": vars_pass,
        "shock_set_pass": shocks_pass,
        "full_certificate_pass": full_certificate_pass,
        "reason_full_certificate_false": "D5 has no pydsge data/likelihood/posterior backend and no OBC/ZLB cross-solver equivalence runtime.",
        "d54a_contract_pass": d54a.get("contract_pass"),
        "d54a_wall_time_seconds": d54a.get("wall_seconds"),
    }
    (out / "d55_alignment_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
