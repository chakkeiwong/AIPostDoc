#!/usr/bin/env python3
"""D131 source/code continuation audit.

This deterministic pass inspects the active CBL and full-54 blockers after the
D127-D130 restricted endpoint. It creates only package-local artifacts.
"""

from __future__ import annotations

import ast
import csv
import json
import math
import operator
import re
from pathlib import Path
from typing import Any

import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"

SOURCE_YAML = SRC_DIR / "03_code_and_replication_sources/bgs_rnk_exo.yaml"
SOURCE_DATA = SRC_DIR / "03_code_and_replication_sources/BGS_est_data.csv"
SOURCE_TEXT = SRC_DIR / "04_text_extracts/bgs_qe_primary_pdftotext.txt"
D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D76_YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = D76 / "local_inputs/BGS_est_data_d76_copy.csv"
D76_RESTRICTIONS = D76 / "run/d76_restriction_mapping.tsv"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D115_REMOVED_SUMMARY = D115 / "run/d115_lane_b_remaining_removed_rows_summary.tsv"
D115_SHOCK_PROFILE = D115 / "run/d115_lane_b_joint_shock_block_profile.tsv"
D115_LAMBCBL_PROFILE = D115 / "run/d115_lane_b_lamb_cbl_conditional_profile.tsv"

NO_CBL_YAML = LOCAL / "bgs_rnk_exo_l68a_d131_no_cbl_observable_robustness.yaml"
NO_CBL_DATA = LOCAL / "BGS_est_data_d131_no_cbl.csv"
ANCHOR_TSV = RUN / "d131_source_code_anchor_refresh.tsv"
CBL_NODE_TSV = RUN / "d131_cbl_five_object_node_table.tsv"
NUCBL_TSV = RUN / "d131_nucbl_algebra_audit.tsv"
FULL54_TSV = RUN / "d131_full54_removed_row_disposition.tsv"
PATCH_TSV = RUN / "d131_no_cbl_variant_patch.tsv"
RESULT_JSON = RUN / "d131_source_code_continuation_audit_result.json"


BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}
UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def safe_float(value: Any) -> float:
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).split("#", 1)[0].strip()
    if text.startswith("."):
        text = "0" + text
    return float(text)


def eval_ast(node: ast.AST, env: dict[str, float]) -> float:
    if isinstance(node, ast.Expression):
        return eval_ast(node.body, env)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.Name):
        return env[node.id]
    if isinstance(node, ast.BinOp) and type(node.op) in BIN_OPS:
        return BIN_OPS[type(node.op)](eval_ast(node.left, env), eval_ast(node.right, env))
    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPS:
        return UNARY_OPS[type(node.op)](eval_ast(node.operand, env))
    raise ValueError(f"unsupported expression node: {ast.dump(node)}")


def eval_formula(formula: str, env: dict[str, float]) -> float:
    expr = str(formula).split("#", 1)[0].replace("^", "**")
    return float(eval_ast(ast.parse(expr, mode="eval"), env))


def section_lines(text: str, start_marker: str, end_markers: list[str]) -> list[str]:
    lines = text.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if line.strip() == start_marker:
            start = idx + 1
            break
    if start is None:
        raise RuntimeError(f"missing section marker {start_marker}")
    end = len(lines)
    for idx in range(start, len(lines)):
        stripped = lines[idx].strip()
        if stripped in end_markers:
            end = idx
            break
    return lines[start:end]


def parse_simple_mapping(text: str, start_marker: str, end_markers: list[str]) -> dict[str, str]:
    rows: dict[str, str] = {}
    for line in section_lines(text, start_marker, end_markers):
        if not line.startswith("    ") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not key or value.startswith("["):
            continue
        rows[key] = value
    return rows


def evaluate_calibration(text: str, overrides: dict[str, float] | None = None) -> dict[str, float]:
    params = parse_simple_mapping(text, "parameters:", ["covariances:", "estimation:"])
    parafunc = parse_simple_mapping(text, "parafunc:", ["parameters:"])
    env: dict[str, float] = {}
    for key, value in params.items():
        try:
            env[key] = safe_float(value)
        except Exception:
            pass
    if overrides:
        env.update(overrides)
    for key, value in parafunc.items():
        try:
            env[key] = eval_formula(value, env)
        except Exception as exc:
            raise RuntimeError(f"failed to evaluate parafunc {key}: {value}") from exc
    return env


def source_anchors() -> list[dict[str, Any]]:
    anchors = [
        {
            "anchor_id": "D131-PAPER-MAIN-CBL-ROLE",
            "source": rel(SOURCE_TEXT),
            "location": "lines 331-400",
            "content": "central-bank liquidity enters bank incentive constraint and relaxes financial constraints",
            "implication": "active lamb_cbl is an economic object, not a nuisance row",
        },
        {
            "anchor_id": "D131-PAPER-ESTIMATION-LAMBCBL-LOW",
            "source": rel(SOURCE_TEXT),
            "location": "lines 850-853",
            "content": "paper says lambda_CBL=0 implies no liquidity effect and reports 0.149",
            "implication": "fixed-low restricted endpoint is source-motivated but not full active restoration",
        },
        {
            "anchor_id": "D131-PAPER-C71-ZERO-STEADY-STATE",
            "source": rel(SOURCE_TEXT),
            "location": "lines 3165-3205",
            "content": "CBL is absolute deviation because steady-state liquidity is zero; shadow of central-bank liquidity is omitted",
            "implication": "ordinary log-linear/interior active-parameter treatment is fragile",
        },
        {
            "anchor_id": "D131-PAPER-APPENDIX-J-NO-CBL",
            "source": rel(SOURCE_TEXT),
            "location": "lines 4488-4505",
            "content": "pre-crisis robustness excludes balance-sheet shock processes/observables and lambda_cbl",
            "implication": "no-CBL observable/state branch is source-backed as robustness, not Section-5 main target",
        },
        {
            "anchor_id": "D131-YAML-CBL-INCENTIVE",
            "source": rel(SOURCE_YAML),
            "location": "line 56",
            "content": "incentive row contains (lamb_cbl+NU_CBL)*cbl",
            "implication": "lambda is coupled to derived shadow value NU_CBL",
        },
        {
            "anchor_id": "D131-YAML-CBL-CASHFLOW",
            "source": rel(SOURCE_YAML),
            "location": "line 66",
            "content": "old-bank net-worth row contains (R-RCBL)/Y*cbl(-1)",
            "implication": "zeroing contemporaneous incentive term does not remove all CBL bank effects",
        },
        {
            "anchor_id": "D131-YAML-CBL-STATE-OBS",
            "source": rel(SOURCE_YAML),
            "location": "lines 133 and 155",
            "content": "cbl is AR(1) and CBL is observed as cbl",
            "implication": "active repair must specify state and observable contract",
        },
        {
            "anchor_id": "D131-YAML-NUCBL",
            "source": rel(SOURCE_YAML),
            "location": "line 204",
            "content": "NU_CBL depends on lamb_cbl, rho_cbl, MU, OM, and R",
            "implication": "paper-zero lambda does not automatically imply zero implemented total CBL coefficient",
        },
    ]
    write_tsv(ANCHOR_TSV, anchors, ["anchor_id", "source", "location", "content", "implication"])
    return anchors


def nucbl_audit(source_text: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for label, lamb_cbl in [
        ("near_zero_boundary", 1e-6),
        ("paper_reported_low", 0.149),
        ("source_calibration", 2.0),
    ]:
        env = evaluate_calibration(source_text, {"lamb_cbl": lamb_cbl})
        a = env["betabar"] * env["theta"] * env["rho_cbl"]
        den = 1 - a * (1 + env["MU"])
        intercept = a * env["OM"] * env["R"] / den
        slope = 1 + a * env["MU"] / den
        total_coeff = lamb_cbl + env["NU_CBL"]
        zero_lambda = -intercept / slope
        rows.append(
            {
                "case": label,
                "lamb_cbl": lamb_cbl,
                "theta": env["theta"],
                "rho_cbl": env["rho_cbl"],
                "MU": env["MU"],
                "OM": env["OM"],
                "R": env["R"],
                "A_betabar_theta_rhocbl": a,
                "denominator": den,
                "intercept_total_at_lambda0": intercept,
                "slope_d_total_d_lambda": slope,
                "NU_CBL": env["NU_CBL"],
                "implemented_total_cbl_coeff": total_coeff,
                "lambda_needed_for_total_zero": zero_lambda,
                "zero_total_feasible_under_nonnegative_gamma_prior": zero_lambda >= 0,
                "verdict": "nonnegative_lambda_cannot_make_total_zero" if zero_lambda < 0 else "zero_total_lambda_nonnegative",
            }
        )
    write_tsv(
        NUCBL_TSV,
        rows,
        [
            "case",
            "lamb_cbl",
            "theta",
            "rho_cbl",
            "MU",
            "OM",
            "R",
            "A_betabar_theta_rhocbl",
            "denominator",
            "intercept_total_at_lambda0",
            "slope_d_total_d_lambda",
            "NU_CBL",
            "implemented_total_cbl_coeff",
            "lambda_needed_for_total_zero",
            "zero_total_feasible_under_nonnegative_gamma_prior",
            "verdict",
        ],
    )
    return rows


def cbl_nodes(nucbl_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    zero_feasible = all(str(row["verdict"]) != "zero_total_lambda_nonnegative" for row in nucbl_rows)
    rows = [
        {
            "node_id": "D131-H1",
            "hypothesis": "ordinary active lamb_cbl estimated as interior parameter",
            "contemporaneous_incentive_effect": "active via lamb_cbl + NU_CBL",
            "lagged_cashflow": "active",
            "state_process": "active AR(1)",
            "observable": "active CBL",
            "nucbl_prior_contract": "source gamma prior on lamb_cbl; NU_CBL formula active",
            "classification": "source_blocked",
            "reason": "D115/D120 boundary evidence plus NU_CBL coupling make this non-ordinary active parameter",
        },
        {
            "node_id": "D131-H2",
            "hypothesis": "paper-zero by setting lamb_cbl=0 only",
            "contemporaneous_incentive_effect": "still generally nonzero through NU_CBL",
            "lagged_cashflow": "active",
            "state_process": "active AR(1)",
            "observable": "active CBL",
            "nucbl_prior_contract": "violates paper-zero if NU_CBL formula remains",
            "classification": "source_blocked",
            "reason": "algebra shows nonnegative gamma-prior lambda cannot zero total implemented coefficient" if zero_feasible else "requires further algebra",
        },
        {
            "node_id": "D131-H3",
            "hypothesis": "zero total bank-effect rows but keep CBL state/observable",
            "contemporaneous_incentive_effect": "zero by model change",
            "lagged_cashflow": "zero or retained depending H2/H3",
            "state_process": "active AR(1)",
            "observable": "active CBL",
            "nucbl_prior_contract": "NU_CBL forced to zero; lamb_cbl inactive",
            "classification": "source_blocked",
            "reason": "D89 found the CBL observation/state contract remains a weak-identification problem",
        },
        {
            "node_id": "D131-H4",
            "hypothesis": "Appendix-J-style no-CBL-observable robustness target",
            "contemporaneous_incentive_effect": "zeroed/omitted",
            "lagged_cashflow": "zeroed/omitted",
            "state_process": "cbl fixed at zero; no e_cbl",
            "observable": "CBL removed from observables and data",
            "nucbl_prior_contract": "NU_CBL fixed zero; lamb_cbl/rho_cbl/sig_cbl not estimated",
            "classification": "runtime_nominated_as_robustness_not_main_target",
            "reason": "BGS Appendix J explicitly excludes balance-sheet processes/observables and lambda_cbl when not independently identified",
        },
        {
            "node_id": "D131-H5",
            "hypothesis": "joint lamb_cbl/NU_CBL reparameterization into total CBL coefficient",
            "contemporaneous_incentive_effect": "active total coefficient",
            "lagged_cashflow": "active unless separately changed",
            "state_process": "active AR(1)",
            "observable": "active CBL",
            "nucbl_prior_contract": "requires new prior on total coefficient and inverse mapping",
            "classification": "model_change_needed_no_runtime_yet",
            "reason": "source formula has affine intercept; total-zero requires negative lamb_cbl under current calibration",
        },
    ]
    write_tsv(
        CBL_NODE_TSV,
        rows,
        [
            "node_id",
            "hypothesis",
            "contemporaneous_incentive_effect",
            "lagged_cashflow",
            "state_process",
            "observable",
            "nucbl_prior_contract",
            "classification",
            "reason",
        ],
    )
    return rows


def load_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def full54_rows() -> list[dict[str, Any]]:
    restrictions = {row["parameter"]: row for row in load_tsv(D76_RESTRICTIONS)}
    d115_summary = {row["parameter"]: row for row in load_tsv(D115_REMOVED_SUMMARY)}
    shock_rows = load_tsv(D115_SHOCK_PROFILE)
    shock_best = max(
        (row for row in shock_rows if row.get("status") == "OK"),
        key=lambda row: float(row.get("delta_vs_source_lprob") or "-inf"),
        default={},
    )
    lamb_rows = load_tsv(D115_LAMBCBL_PROFILE)
    lamb_best = max(
        (row for row in lamb_rows if row.get("status") == "OK"),
        key=lambda row: float(row.get("pydsge_lprob_45fixed") or "-inf"),
        default={},
    )
    out: list[dict[str, Any]] = []
    order = [
        "lamb_cbl",
        "zeta_w",
        "rho_g",
        "rho_i",
        "rho_z",
        "rho_w",
        "rho_gz",
        "mean_term_spread",
        "mean_spread",
    ]
    for name in order:
        restriction = restrictions.get(name, {})
        summary = d115_summary.get(name, {})
        if name == "lamb_cbl":
            disposition = "active_cbl_boundary_blocked_keep_restricted_fixed_low_or_no_cbl_robustness"
            evidence = f"D115 best lamb_cbl={lamb_best.get('lamb_cbl')} beats fixed-low 0.149 by about 0.743 log units; D120 five-object contract unresolved"
            next_action = "do not restore ordinary active lamb_cbl; only Appendix-J robustness or new model-change contract"
            best_value = lamb_best.get("lamb_cbl", "")
            best_minus_fixed = "0.7429_from_D115_B2"
        elif name in {"rho_g", "rho_z", "rho_gz"}:
            disposition = "shock_block_source_comparator_update_nominated_but_mixing_blocked"
            evidence = f"D115-B4 best joint shock point {shock_best.get('label')} delta {shock_best.get('delta_vs_source_lprob')}"
            next_action = "requires sampler/method geometry repair before full-54 posterior claim"
            best_value = summary.get("best_value", "")
            best_minus_fixed = summary.get("best_minus_fixed", "")
        else:
            disposition = summary.get("disposition", "unknown")
            evidence = f"D115-B3 finite profile best={summary.get('best_value')} best-minus-fixed={summary.get('best_minus_fixed')}"
            next_action = "keep source-fixed in restricted endpoint unless a full-surface method protocol is reopened"
            best_value = summary.get("best_value", "")
            best_minus_fixed = summary.get("best_minus_fixed", "")
        out.append(
            {
                "parameter": name,
                "d76_action": restriction.get("action", ""),
                "fixed_value": restriction.get("new_calibration", ""),
                "removed_prior": restriction.get("old_prior", ""),
                "d131_disposition": disposition,
                "best_value_or_anchor": best_value,
                "best_minus_fixed": best_minus_fixed,
                "evidence": evidence,
                "next_legitimate_action": next_action,
            }
        )
    write_tsv(
        FULL54_TSV,
        out,
        [
            "parameter",
            "d76_action",
            "fixed_value",
            "removed_prior",
            "d131_disposition",
            "best_value_or_anchor",
            "best_minus_fixed",
            "evidence",
            "next_legitimate_action",
        ],
    )
    return out


def replace_equation(equations: list[str], contains: str, replacement: str) -> tuple[list[str], bool, str]:
    new: list[str] = []
    changed = False
    old = ""
    for eq in equations:
        if contains in eq:
            new.append(replacement)
            changed = True
            old = eq
        else:
            new.append(eq)
    return new, changed, old


def replace_line(text: str, predicate, replacement: str) -> tuple[str, bool, str]:
    lines = text.splitlines()
    changed = False
    old = ""
    out: list[str] = []
    for line in lines:
        if (not changed) and predicate(line):
            out.append(replacement)
            changed = True
            old = line
        else:
            out.append(line)
    return "\n".join(out) + "\n", changed, old


def remove_line(text: str, predicate) -> tuple[str, bool, str]:
    lines = text.splitlines()
    changed = False
    old = ""
    out: list[str] = []
    for line in lines:
        if (not changed) and predicate(line):
            changed = True
            old = line
            continue
        out.append(line)
    return "\n".join(out) + "\n", changed, old


def create_no_cbl_variant() -> list[dict[str, Any]]:
    text = D76_YAML.read_text(encoding="utf-8")
    patch_rows: list[dict[str, Any]] = []

    replacements = [
        (
            "model_equation",
            "(lamb_cbl+NU_CBL)*cbl",
            lambda line: "(lamb_cbl+NU_CBL)*cbl" in line,
            "    ~ (LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb + bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n +n) # D131 no-CBL robustness: CBL incentive term omitted",
            "zero contemporaneous CBL bank-incentive effect",
        ),
        (
            "model_equation",
            "(R-RCBL)/Y*cbl(-1)",
            lambda line: "(R-RCBL)/Y*cbl(-1)" in line,
            "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N # D131 no-CBL robustness: lagged CBL cashflow omitted",
            "zero lagged old-bank CBL cashflow",
        ),
        (
            "model_equation",
            "cbl          = rho_cbl*cbl(-1) + e_cbl",
            lambda line: "cbl          = rho_cbl*cbl(-1) + e_cbl" in line,
            "    ~ cbl          = 0 # D131 no-CBL robustness: state fixed at zero",
            "replace CBL AR(1) with zero CBL state",
        ),
        (
            "model_equation",
            "qe_all    = eps_qe_b_GDP + eps_qe_k_GDP + cbl",
            lambda line: "qe_all" in line and "+ cbl" in line,
            "    ~ qe_all    = eps_qe_b_GDP + eps_qe_k_GDP # D131 no-CBL robustness",
            "remove CBL from aggregate QE accounting",
        ),
        (
            "parafunc",
            "NU_CBL",
            lambda line: re.match(r"\s*NU_CBL\s*:", line) is not None,
            "    NU_CBL  : 0 # D131 no-CBL robustness",
            "clean no-CBL bank-effect contract",
        ),
        (
            "parameter",
            "lamb_cbl",
            lambda line: re.match(r"\s*lamb_cbl\s*:", line) is not None,
            "    lamb_cbl  : 0 # D131 no-CBL robustness",
            "inactive under no-CBL robustness target",
        ),
        (
            "parameter",
            "rho_cbl",
            lambda line: re.match(r"\s*rho_cbl\s*:", line) is not None and "[" not in line,
            "    rho_cbl  : 0 # D131 no-CBL robustness",
            "inactive under no-CBL robustness target",
        ),
        (
            "parameter",
            "sig_cbl",
            lambda line: re.match(r"\s*sig_cbl\s*:", line) is not None and "[" not in line,
            "    sig_cbl     : 0 # D131 no-CBL robustness",
            "inactive under no-CBL robustness target",
        ),
    ]
    for obj, target, predicate, replacement, rationale in replacements:
        text, changed, old = replace_line(text, predicate, replacement)
        patch_rows.append({"object": obj, "target": target, "changed": changed, "old": old, "new": replacement, "rationale": rationale})

    removals = [
        ("observable", "CBL", lambda line: re.match(r"\s*CBL\s*:", line) is not None, "Appendix-J-style no-CBL observable robustness target"),
        ("prior", "rho_cbl", lambda line: re.match(r"\s*rho_cbl\s*:", line) is not None and "[" in line, "not estimated under no-CBL robustness target"),
        ("prior", "sig_cbl", lambda line: re.match(r"\s*sig_cbl\s*:", line) is not None and "[" in line, "not estimated under no-CBL robustness target"),
        ("prior", "lamb_cbl", lambda line: re.match(r"\s*lamb_cbl\s*:", line) is not None and "[" in line, "not estimated under no-CBL robustness target"),
        ("covariance", "e_cbl", lambda line: re.match(r"\s*e_cbl\s*:", line) is not None, "no CBL shock under no-CBL robustness target"),
    ]
    for obj, target, predicate, rationale in removals:
        text, changed, old = remove_line(text, predicate)
        patch_rows.append({"object": obj, "target": target, "changed": changed, "old": old, "new": "REMOVED", "rationale": rationale})

    NO_CBL_YAML.write_text(text, encoding="utf-8")

    data = pd.read_csv(D76_DATA)
    if "CBL" in data.columns:
        data = data.drop(columns=["CBL"])
        data_changed = True
    else:
        data_changed = False
    data.to_csv(NO_CBL_DATA, index=False)
    patch_rows.append({"object": "data", "target": "CBL column", "changed": data_changed, "old": "present" if data_changed else "absent", "new": "REMOVED", "rationale": "observable removed from package-local model"})

    write_tsv(PATCH_TSV, patch_rows, ["object", "target", "changed", "old", "new", "rationale"])
    return patch_rows


def main() -> int:
    LOCAL.mkdir(parents=True, exist_ok=True)
    source_text = SOURCE_YAML.read_text(encoding="utf-8")
    anchors = source_anchors()
    nucbl_rows = nucbl_audit(source_text)
    nodes = cbl_nodes(nucbl_rows)
    full54 = full54_rows()
    patch_rows = create_no_cbl_variant()

    result = {
        "verdict": "D131_SOURCE_CODE_AUDIT_NOMINATES_NO_CBL_ROBUSTNESS_SETUP_PROBE_AND_BLOCKS_ORDINARY_ACTIVE_LAMBCBL",
        "anchors": rel(ANCHOR_TSV),
        "nucbl_audit": rel(NUCBL_TSV),
        "cbl_node_table": rel(CBL_NODE_TSV),
        "full54_disposition": rel(FULL54_TSV),
        "no_cbl_yaml": rel(NO_CBL_YAML),
        "no_cbl_data": rel(NO_CBL_DATA),
        "no_cbl_patch": rel(PATCH_TSV),
        "counts": {
            "anchors": len(anchors),
            "nucbl_rows": len(nucbl_rows),
            "cbl_nodes": len(nodes),
            "full54_rows": len(full54),
            "no_cbl_patch_rows": len(patch_rows),
        },
        "nonclaims": [
            "no active lamb_cbl repair",
            "no main Section-5 target replacement",
            "no full-54 posterior restoration",
            "no posterior convergence",
            "no shock_or_counterfactual_readiness",
            "no final BGS truth",
        ],
        "next_action": "run bounded pydsge setup/loglike probe for the D131 no-CBL robustness variant",
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
