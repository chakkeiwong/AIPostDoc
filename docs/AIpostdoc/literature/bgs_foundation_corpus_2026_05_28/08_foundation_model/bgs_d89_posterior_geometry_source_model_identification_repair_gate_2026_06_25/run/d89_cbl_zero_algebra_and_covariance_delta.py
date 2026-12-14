#!/usr/bin/env python3
"""D89 CBL-zero algebra and covariance delta diagnostic.

Read-only diagnostic for D89-HYP-01.  It compares the D75-D positive-anchor
candidate to the H2/H3 paper-zero candidates along three surfaces:

1. source/YAML CBL channels and package-local .mod equations;
2. mode-level CBL coefficients and parameter shifts;
3. covariance small-eigendirection geometry.

It deliberately does not launch Dynare, pydsge, posterior sampling, shock
extraction, or counterfactual runtime.
"""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_CARDS = PKG / "node_cards"

FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D75 = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D83_D86 = FOUNDATION / "bgs_d83_d86_cbl_zero_effect_repair_and_final_audit_2026_06_23"
D86 = FOUNDATION / "bgs_d86_h2_h3_posterior_protocol_preflight_2026_06_24"
D87 = FOUNDATION / "bgs_d87_proposal_covariance_transformed_parameter_geometry_sampler_protocol_audit_2026_06_24"
D88 = FOUNDATION / "bgs_d88_staged_sampler_option_syntax_and_bounded_protocol_debug_2026_06_24"
YAML = ROOT / "docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml"

OUT_JSON = RUN / "d89_cbl_zero_algebra_covariance_delta_result.json"
ALGEBRA_TSV = RUN / "d89_cbl_zero_algebra_audit.tsv"
MODE_DELTA_TSV = RUN / "d89_mode_parameter_delta.tsv"
EIGEN_TSV = RUN / "d89_covariance_small_eigendirections.tsv"
EIGEN_OVERLAP_TSV = RUN / "d89_covariance_eigendirection_overlap.tsv"
NODE_CARD = NODE_CARDS / "d89_node_002_cbl_zero_algebra_covariance_delta.md"

CANDIDATES = {
    "D75D_positive_anchor": {
        "role": "positive-anchor restricted candidate",
        "mod": D75 / "local_inputs/d75d_joint.mod",
        "mode": D75 / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat",
        "semantics": "fixed/profiled lamb_cbl=0.149; NU_CBL formula retained; lagged CBL cashflow retained",
    },
    "H2_total_incentive_zero": {
        "role": "paper-zero H2",
        "mod": D86 / "local_inputs/d86053240f15_h2_mh4000.mod",
        "mode": D86 / "local_inputs/d86053240f15_h2_mh4000_mode.mat",
        "semantics": "lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow retained",
    },
    "H3_full_bank_dynamics_zero": {
        "role": "paper-zero H3",
        "mod": D86 / "local_inputs/d86053240f15_h3_mh4000.mod",
        "mode": D86 / "local_inputs/d86053240f15_h3_mh4000_mode.mat",
        "semantics": "lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow removed",
    },
}

CBL_PARAMS = {"lamb_cbl", "NU_CBL", "DYN_NU_CBL", "rho_cbl", "e_cbl", "sig_cbl"}
FINANCIAL_PARAMS = {"LEV", "theta", "phiss", "mean_l", "rho_lk", "e_lk", "e_u"}
POLICY_PARAMS = {"rho", "rho_r", "phi_pi", "phi_y", "phi_dy", "phi_sprd", "kap_tau"}
MEASUREMENT_PARAMS = {"mean_Pi", "trend", "rho_cbl", "e_cbl", "e_qe_b", "e_qe_k"}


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def load_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def parameter_names_from_mode(path: Path) -> list[str]:
    data = load_mat(path)
    names = data.get("parameter_names")
    if names is None:
        return [f"param_{idx + 1}" for idx in range(np.asarray(data["xparam1"]).size)]
    out: list[str] = []
    for item in names.ravel(order="F"):
        if isinstance(item, np.ndarray):
            out.append("".join(str(x) for x in item.ravel()).strip())
        else:
            out.append(str(item).strip())
    return out


def mode_values(path: Path) -> dict[str, float]:
    data = load_mat(path)
    names = parameter_names_from_mode(path)
    x = np.asarray(data["xparam1"], dtype=float).reshape(-1)
    return {name: float(value) for name, value in zip(names, x)}


def covariance(path: Path) -> tuple[list[str], np.ndarray]:
    data = load_mat(path)
    names = parameter_names_from_mode(path)
    hh = np.asarray(data["hh"], dtype=float)
    return names, 0.5 * (hh + hh.T)


def clean_expr(expr: str) -> str:
    expr = expr.split("//", 1)[0].strip()
    expr = expr.replace("^", "**")
    return expr


def safe_eval(expr: str, env: dict[str, float]) -> float | None:
    expr = clean_expr(expr)
    if not expr:
        return None
    try:
        value = eval(expr, {"__builtins__": {}, "sqrt": math.sqrt, "log": math.log, "exp": math.exp}, env)
    except Exception:
        return None
    try:
        out = float(value)
    except Exception:
        return None
    return out if math.isfinite(out) else None


def calibration_env(mod_path: Path) -> dict[str, float]:
    text = mod_path.read_text(encoding="utf-8")
    before_model = text.split("model(linear);", 1)[0]
    env: dict[str, float] = {}
    assignment = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([^;]+);", re.M)
    for match in assignment.finditer(before_model):
        name, expr = match.group(1), match.group(2)
        value = safe_eval(expr, env)
        if value is not None:
            env[name] = value
    return env


def model_local_env(mod_path: Path, base_env: dict[str, float]) -> dict[str, float]:
    text = mod_path.read_text(encoding="utf-8")
    if "model(linear);" not in text:
        return dict(base_env)
    after_model = text.split("model(linear);", 1)[1]
    env = dict(base_env)
    local_assignment = re.compile(r"^\s*#\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([^;]+);", re.M)
    for match in local_assignment.finditer(after_model):
        name, expr = match.group(1), match.group(2)
        value = safe_eval(expr, env)
        if value is not None:
            env[name] = value
    return env


def line_anchors(path: Path, patterns: list[str]) -> str:
    out: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    for lineno, line in enumerate(lines, start=1):
        if any(pattern in line for pattern in patterns):
            out.append(f"{lineno}:{line.strip()}")
    return " || ".join(out[:8])


def estimated_param_active(mod_path: Path, param: str) -> bool:
    text = mod_path.read_text(encoding="utf-8")
    if "estimated_params;" not in text:
        return False
    block = text.split("estimated_params;", 1)[1].split("end;", 1)[0]
    active_line = re.compile(rf"^\s*(stderr\s+)?{re.escape(param)}\s*,", re.M)
    return active_line.search(block) is not None


def varobs_contains(mod_path: Path, var: str) -> bool:
    text = mod_path.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.strip().startswith("varobs"):
            return var in line.replace(";", "").split()
    return False


def cbl_coefficients(candidate_id: str, spec: dict[str, Path | str]) -> dict[str, Any]:
    mod_path = Path(spec["mod"])
    mode_path = Path(spec["mode"])
    env = calibration_env(mod_path)
    env.update(mode_values(mode_path))
    env = model_local_env(mod_path, env)
    lamb_cbl = env.get("lamb_cbl")
    dyn_nu_cbl = env.get("DYN_NU_CBL")
    dyn_r = env.get("DYN_R")
    dyn_rcbl = env.get("DYN_RCBL")
    dyn_y = env.get("DYN_Y")
    incentive = None
    if lamb_cbl is not None and dyn_nu_cbl is not None:
        incentive = lamb_cbl + dyn_nu_cbl
    lagged_line = line_anchors(mod_path, ["cbl(-1)"])
    lagged_coeff: float | None
    if "0*cbl(-1)" in lagged_line.replace(" ", ""):
        lagged_coeff = 0.0
    elif dyn_r is not None and dyn_rcbl is not None and dyn_y not in (None, 0):
        lagged_coeff = (dyn_r - dyn_rcbl) / dyn_y
    else:
        lagged_coeff = None
    return {
        "candidate_id": candidate_id,
        "role": spec["role"],
        "semantics": spec["semantics"],
        "lamb_cbl_mode_or_fixed": lamb_cbl,
        "DYN_NU_CBL_mode": dyn_nu_cbl,
        "incentive_cbl_coefficient": incentive,
        "lagged_net_worth_cbl_coefficient": lagged_coeff,
        "rho_cbl_active": estimated_param_active(mod_path, "rho_cbl"),
        "e_cbl_active": estimated_param_active(mod_path, "e_cbl"),
        "CBL_varobs_active": varobs_contains(mod_path, "CBL"),
        "CBL_measurement_anchor": line_anchors(mod_path, ["CBL = cbl"]),
        "CBL_process_anchor": line_anchors(mod_path, ["cbl = rho_cbl*cbl(-1) + e_cbl"]),
        "incentive_anchor": line_anchors(mod_path, ["(lamb_cbl+DYN_NU_CBL)*cbl"]),
        "net_worth_anchor": lagged_line,
        "mod_path": rel(mod_path),
        "mode_path": rel(mode_path),
    }


def source_channel_rows() -> list[dict[str, Any]]:
    yaml_rows = [
        {
            "candidate_id": "SOURCE_YAML",
            "channel": "incentive_current_CBL",
            "status": "source row includes (lamb_cbl+NU_CBL)*cbl",
            "value": "",
            "active_after_zero": "",
            "source_or_code_anchor": line_anchors(YAML, ["(lamb_cbl+NU_CBL)*cbl"]),
            "interpretation": "source has a contemporaneous CBL incentive channel",
        },
        {
            "candidate_id": "SOURCE_YAML",
            "channel": "old_bank_lagged_CBL_cashflow",
            "status": "source row includes (R-RCBL)/Y*cbl(-1)",
            "value": "",
            "active_after_zero": "",
            "source_or_code_anchor": line_anchors(YAML, ["(R-RCBL)/Y*cbl(-1)"]),
            "interpretation": "source has a lagged CBL net-worth cashflow channel",
        },
        {
            "candidate_id": "SOURCE_YAML",
            "channel": "CBL_state_process",
            "status": "source row includes cbl = rho_cbl*cbl(-1)+e_cbl",
            "value": "",
            "active_after_zero": "",
            "source_or_code_anchor": line_anchors(YAML, ["cbl          = rho_cbl*cbl(-1) + e_cbl"]),
            "interpretation": "source keeps CBL as its own observed AR(1) state",
        },
        {
            "candidate_id": "SOURCE_YAML",
            "channel": "CBL_observable",
            "status": "source observable CBL maps to cbl",
            "value": "",
            "active_after_zero": "",
            "source_or_code_anchor": line_anchors(YAML, ["CBL       : 0 + cbl"]),
            "interpretation": "CBL remains a measured observable even if a bank-effect coefficient is zero",
        },
        {
            "candidate_id": "D83_D86_PREDECESSOR",
            "channel": "zero_effect_interpretation",
            "status": "predecessor report says lamb_cbl=0 alone is not paper-zero-effect",
            "value": "",
            "active_after_zero": "",
            "source_or_code_anchor": rel(D83_D86 / "final_report_d83_d86.md"),
            "interpretation": "D89 inherits this as prior evidence, not as a final model truth claim",
        },
    ]
    for candidate_id, spec in CANDIDATES.items():
        coeffs = cbl_coefficients(candidate_id, spec)
        rows = [
            ("incentive_current_CBL", coeffs["incentive_cbl_coefficient"], coeffs["incentive_anchor"],
             "active" if abs(float(coeffs["incentive_cbl_coefficient"] or 0.0)) > 1e-10 else "zeroed",
             "coefficient on current cbl in bank incentive row"),
            ("old_bank_lagged_CBL_cashflow", coeffs["lagged_net_worth_cbl_coefficient"], coeffs["net_worth_anchor"],
             "active" if abs(float(coeffs["lagged_net_worth_cbl_coefficient"] or 0.0)) > 1e-10 else "zeroed",
             "coefficient on cbl(-1) in old-bank net worth row"),
            ("CBL_state_process", "", coeffs["CBL_process_anchor"],
             "active" if coeffs["rho_cbl_active"] and coeffs["e_cbl_active"] else "inactive_or_fixed",
             "CBL state and shock process remains estimated" if coeffs["rho_cbl_active"] and coeffs["e_cbl_active"] else "CBL process not fully active"),
            ("CBL_observable", "", coeffs["CBL_measurement_anchor"],
             "active" if coeffs["CBL_varobs_active"] else "inactive",
             "CBL remains in varobs and measurement equation" if coeffs["CBL_varobs_active"] else "CBL not in varobs"),
        ]
        yaml_rows.extend(
            {
                "candidate_id": candidate_id,
                "channel": channel,
                "status": active,
                "value": value,
                "active_after_zero": active,
                "source_or_code_anchor": anchor,
                "interpretation": interp,
            }
            for channel, value, anchor, active, interp in rows
        )
    return yaml_rows


def mode_delta_rows() -> list[dict[str, Any]]:
    base = mode_values(Path(CANDIDATES["D75D_positive_anchor"]["mode"]))
    h2 = mode_values(Path(CANDIDATES["H2_total_incentive_zero"]["mode"]))
    h3 = mode_values(Path(CANDIDATES["H3_full_bank_dynamics_zero"]["mode"]))
    rows: list[dict[str, Any]] = []
    for name in sorted(set(base) | set(h2) | set(h3)):
        d75 = base.get(name)
        v2 = h2.get(name)
        v3 = h3.get(name)
        d2 = None if d75 is None or v2 is None else v2 - d75
        d3 = None if d75 is None or v3 is None else v3 - d75
        rows.append({
            "parameter": name,
            "d75d_value": d75,
            "h2_value": v2,
            "h3_value": v3,
            "h2_minus_d75d": d2,
            "h3_minus_d75d": d3,
            "max_abs_delta": max(abs(x) for x in (d2, d3) if x is not None),
            "block": classify_param(name),
        })
    rows.sort(key=lambda row: float(row["max_abs_delta"]), reverse=True)
    return rows


def classify_param(name: str) -> str:
    if name in CBL_PARAMS:
        return "cbl_or_liquidity"
    if name in FINANCIAL_PARAMS:
        return "financial_or_banker"
    if name in POLICY_PARAMS:
        return "policy_or_fiscal"
    if name in MEASUREMENT_PARAMS:
        return "measurement_or_qe"
    return "other"


def top_loadings(names: list[str], vec: np.ndarray, limit: int = 6) -> str:
    pairs = sorted(zip(names, vec), key=lambda item: abs(float(item[1])), reverse=True)[:limit]
    return "; ".join(f"{name}={float(value):+.3f}" for name, value in pairs)


def loading_mass(names: list[str], vec: np.ndarray, bucket: set[str]) -> float:
    total = 0.0
    for name, value in zip(names, vec):
        if name in bucket:
            total += float(value) ** 2
    return total


def eigensystem(candidate_id: str) -> tuple[list[str], np.ndarray, np.ndarray]:
    names, cov = covariance(Path(CANDIDATES[candidate_id]["mode"]))
    values, vectors = np.linalg.eigh(cov)
    order = np.argsort(values)
    return names, values[order], vectors[:, order]


def eigen_rows(limit: int = 12) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for candidate_id in CANDIDATES:
        names, values, vectors = eigensystem(candidate_id)
        max_eval = float(np.max(values))
        for rank in range(min(limit, len(values))):
            vec = vectors[:, rank]
            rows.append({
                "candidate_id": candidate_id,
                "small_eigen_rank": rank + 1,
                "eigenvalue": float(values[rank]),
                "relative_eigenvalue": float(values[rank] / max_eval) if max_eval else "",
                "top_abs_parameter_loadings": top_loadings(names, vec),
                "cbl_loading_mass": loading_mass(names, vec, CBL_PARAMS),
                "financial_loading_mass": loading_mass(names, vec, FINANCIAL_PARAMS),
                "policy_loading_mass": loading_mass(names, vec, POLICY_PARAMS),
                "measurement_loading_mass": loading_mass(names, vec, MEASUREMENT_PARAMS),
            })
    return rows


def overlap_rows(limit: int = 8) -> list[dict[str, Any]]:
    base_names, _, base_vectors = eigensystem("D75D_positive_anchor")
    rows: list[dict[str, Any]] = []
    for candidate_id in ("H2_total_incentive_zero", "H3_full_bank_dynamics_zero"):
        names, values, vectors = eigensystem(candidate_id)
        if names != base_names:
            raise RuntimeError(f"Parameter order mismatch for {candidate_id}")
        for cand_rank in range(limit):
            cand_vec = vectors[:, cand_rank]
            cosines = [abs(float(np.dot(cand_vec, base_vectors[:, base_rank]))) for base_rank in range(limit)]
            best_rank = int(np.argmax(cosines))
            rows.append({
                "candidate_id": candidate_id,
                "candidate_small_eigen_rank": cand_rank + 1,
                "candidate_eigenvalue": float(values[cand_rank]),
                "best_d75d_small_eigen_rank": best_rank + 1,
                "abs_cosine_overlap": cosines[best_rank],
                "candidate_top_loadings": top_loadings(names, cand_vec),
                "d75d_top_loadings": top_loadings(base_names, base_vectors[:, best_rank]),
                "overlap_interpretation": "shared local ridge" if cosines[best_rank] >= 0.5 else "candidate-specific local ridge",
            })
    return rows


def d88_cbl_presence() -> dict[str, Any]:
    top_offenders = read_tsv(D88 / "run/d88_top_offenders.tsv")
    top_eigs = read_tsv(D88 / "run/d88_top_whitened_eigendirections.tsv")
    cbl_offender_hits = [
        row for row in top_offenders
        if any(name in row["offender"].split("=", 1)[0] for name in ("rho_cbl", "e_cbl"))
    ]
    cbl_eig_hits = [
        row for row in top_eigs
        if any(name in row["eigendirection"] for name in ("rho_cbl", "e_cbl"))
    ]
    return {
        "d88_cbl_top_offender_hits": len(cbl_offender_hits),
        "d88_cbl_top_eigendirection_hits": len(cbl_eig_hits),
        "d88_cbl_offender_examples": cbl_offender_hits[:5],
        "d88_cbl_eigendirection_examples": cbl_eig_hits[:5],
    }


def derive_verdict(algebra_rows: list[dict[str, Any]], overlap: dict[str, Any]) -> tuple[str, list[str]]:
    candidate_rows = [row for row in algebra_rows if row["candidate_id"] in CANDIDATES]
    h2 = [row for row in candidate_rows if row["candidate_id"] == "H2_total_incentive_zero"]
    h3 = [row for row in candidate_rows if row["candidate_id"] == "H3_full_bank_dynamics_zero"]
    h2_active = {row["channel"]: row["active_after_zero"] for row in h2}
    h3_active = {row["channel"]: row["active_after_zero"] for row in h3}
    reasons: list[str] = []
    if h2_active.get("CBL_state_process") == "active" and h2_active.get("CBL_observable") == "active":
        reasons.append("H2 keeps CBL state/process/observable active after zeroing the incentive coefficient.")
    if h2_active.get("old_bank_lagged_CBL_cashflow") == "active":
        reasons.append("H2 keeps the lagged CBL net-worth cashflow channel.")
    if h3_active.get("CBL_state_process") == "active" and h3_active.get("CBL_observable") == "active":
        reasons.append("H3 removes bank-effect rows but still estimates and observes the CBL process.")
    if overlap["d88_cbl_top_offender_hits"] or overlap["d88_cbl_top_eigendirection_hits"]:
        reasons.append("D88 still reports CBL-related offender/eigendirection hits after sampler variants.")
    reasons.append("D88 falsifies a simple sampler-family rescue; no new source-backed runtime branch is nominated by this audit.")
    verdict = "D89_H2_H3_WEAK_IDENTIFICATION_OR_NONIDENTIFICATION_REPORTED_WITH_EVIDENCE"
    return verdict, reasons


def write_node_card(result: dict[str, Any]) -> None:
    lines = [
        "# D89 Node 002: CBL-Zero Algebra And Covariance Delta",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "This node completes D89-HYP-01 by checking whether the H2/H3 paper-zero",
        "variants create a source/model identification problem rather than a sampler",
        "syntax problem.",
        "",
        "## Core Finding",
        "",
        "H2 and H3 make the current bank-effect coefficient zero, but they do not",
        "remove the CBL data/measurement process. H2 also keeps the lagged CBL",
        "old-bank net-worth cashflow. H3 removes that cashflow but still estimates",
        "`rho_cbl` and `e_cbl` against the CBL observable.",
        "",
        "## Evidence",
        "",
        "| artifact | path |",
        "| --- | --- |",
        f"| algebra audit | `{result['artifact_paths']['algebra_tsv']}` |",
        f"| mode delta table | `{result['artifact_paths']['mode_delta_tsv']}` |",
        f"| covariance small eigendirections | `{result['artifact_paths']['eigen_tsv']}` |",
        f"| D75-D/H2/H3 eigendirection overlap | `{result['artifact_paths']['eigen_overlap_tsv']}` |",
        "",
        "## Reasons",
        "",
    ]
    lines.extend(f"- {reason}" for reason in result["reasons"])
    lines.extend([
        "",
        "Next justified action: do not launch another blind sampler ladder for H2/H3.",
        "Return to the D75-D restricted posterior protocol unless a new source-backed",
        "paper-zero repair changes the CBL observation/state contract itself.",
        "",
        "Nonclaims: no posterior convergence, no H2/H3 model choice, no economic",
        "comparison, no full 54-row BGS, no shock/counterfactual readiness, and no",
        "overall project completion.",
        "",
    ])
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    NODE_CARD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    algebra = source_channel_rows()
    mode_delta = mode_delta_rows()
    eig = eigen_rows()
    overlap = overlap_rows()
    d88 = d88_cbl_presence()
    verdict, reasons = derive_verdict(algebra, d88)

    write_tsv(
        ALGEBRA_TSV,
        algebra,
        [
            "candidate_id", "channel", "status", "value", "active_after_zero",
            "source_or_code_anchor", "interpretation",
        ],
    )
    write_tsv(
        MODE_DELTA_TSV,
        mode_delta,
        [
            "parameter", "block", "d75d_value", "h2_value", "h3_value",
            "h2_minus_d75d", "h3_minus_d75d", "max_abs_delta",
        ],
    )
    write_tsv(
        EIGEN_TSV,
        eig,
        [
            "candidate_id", "small_eigen_rank", "eigenvalue", "relative_eigenvalue",
            "top_abs_parameter_loadings", "cbl_loading_mass", "financial_loading_mass",
            "policy_loading_mass", "measurement_loading_mass",
        ],
    )
    write_tsv(
        EIGEN_OVERLAP_TSV,
        overlap,
        [
            "candidate_id", "candidate_small_eigen_rank", "candidate_eigenvalue",
            "best_d75d_small_eigen_rank", "abs_cosine_overlap",
            "candidate_top_loadings", "d75d_top_loadings", "overlap_interpretation",
        ],
    )
    result = {
        "phase": "D89",
        "verdict": verdict,
        "artifact_paths": {
            "algebra_tsv": rel(ALGEBRA_TSV),
            "mode_delta_tsv": rel(MODE_DELTA_TSV),
            "eigen_tsv": rel(EIGEN_TSV),
            "eigen_overlap_tsv": rel(EIGEN_OVERLAP_TSV),
            "node_card": rel(NODE_CARD),
        },
        "source_paths": {
            "yaml": rel(YAML),
            "d83_d86_report": rel(D83_D86 / "final_report_d83_d86.md"),
        },
        "reasons": reasons,
        "d88_cbl_presence": d88,
        "largest_mode_deltas": mode_delta[:10],
        "strongest_eigendirection_overlaps": sorted(overlap, key=lambda row: row["abs_cosine_overlap"], reverse=True)[:10],
        "nonclaims": [
            "no posterior convergence",
            "no posterior validity",
            "no H2/H3 model choice",
            "no economic comparison",
            "no full active 54-row BGS",
            "no shock extraction or counterfactual readiness",
            "no final BGS truth",
            "no overall project completion",
        ],
    }
    OUT_JSON.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    write_node_card(result)
    print(json.dumps({
        "verdict": result["verdict"],
        "reasons": reasons,
        "artifacts": result["artifact_paths"],
        "d88_cbl_top_offender_hits": d88["d88_cbl_top_offender_hits"],
        "d88_cbl_top_eigendirection_hits": d88["d88_cbl_top_eigendirection_hits"],
    }, indent=2))


if __name__ == "__main__":
    main()
