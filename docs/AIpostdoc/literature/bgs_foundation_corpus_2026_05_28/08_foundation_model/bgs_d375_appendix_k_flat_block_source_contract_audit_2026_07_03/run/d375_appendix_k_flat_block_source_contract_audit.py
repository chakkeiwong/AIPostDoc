#!/usr/bin/env python3
"""D375 Appendix K flat-block source contract audit."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import platform
import re
import subprocess
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d375_appendix_k_flat_block_source_contract_audit_plan_2026_07_03.md"
SOURCE_YAML = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml"
APPENDIX_K_YAML = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml"
APPENDIX_K_DATA = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/BGS_est_data_appendix_k_1983q1_2019q4_d306.csv"
MAIN_TEXT = BASE / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/extracted_official_text/res_main_published_text.txt"
APPENDIX_TEXT = BASE / "bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/extracted_official_text/res_appendix_published_text.txt"
D372_PROFILE = BASE / "bgs_d372_appendix_k_source_model_identification_replay_2026_07_03/run/d372_parameter_profile_summary.tsv"
D372_ANCHORS = BASE / "bgs_d372_appendix_k_source_model_identification_replay_2026_07_03/run/d372_source_anchor_map.tsv"
D374_NODES = BASE / "bgs_d374_appendix_k_source_block_geometry_audit_2026_07_03/run/d374_hypothesis_nodes.tsv"

RESULT_JSON = RUN / "d375_appendix_k_flat_block_source_contract_audit_result.json"
PARAMETER_TSV = RUN / "d375_parameter_source_contract.tsv"
BLOCK_TSV = RUN / "d375_block_source_contract.tsv"
DECISION_TSV = RUN / "d375_hypothesis_node_decisions.tsv"
DATA_TSV = RUN / "d375_observable_data_anchor_stats.tsv"
SOURCE_TEXT_TSV = RUN / "d375_published_text_anchor_lines.tsv"
ROUTE_TSV = RUN / "d375_route_matrix.tsv"
MANIFEST_TSV = RUN / "d375_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d375_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d375.md"
NODE_CARD = NODE_DIR / "d375_node_appendix_k_flat_block_source_contract_audit.md"

BLOCKS = {
    "flat_financial_cbl": ["lamb_cbl", "LEV", "rho_cbl", "pac"],
    "flat_measurement_trend": ["tpr_beta", "mean_l", "mean_Pi"],
    "flat_nominal_investment": ["i_p", "psi"],
    "flat_shock_scale": ["sig_l", "sig_r", "sig_z"],
    "sharp_markup_nominal": ["mu_w", "mu_p", "zeta_p"],
    "sharp_banker_technology": ["theta", "rho_z"],
    "mixed_consumption_labor_curvature": ["sig_c", "sig_l"],
    "bond_qe_roots": ["rootb1", "rootb2"],
    "capital_qe_roots": ["rootk1", "rootk2"],
}

PARAMETER_ALIASES = {
    "lamb_cbl": ["lambda_cbl", "lamb_cbl", "lambdaCBL", "lambda CBL", "λCBL", "λcbl", "lambda cbl", "liquidity"],
    "LEV": ["LEV", "leverage"],
    "rho_cbl": ["rho_cbl", "rhoCBL", "ρcbl", "liquidity"],
    "pac": ["pac", "portfolio adjustment", "adjustment costs"],
    "tpr_beta": ["tpr_beta", "beta", "discount"],
    "mean_l": ["mean_l", "Labor hours"],
    "mean_Pi": ["mean_Pi", "Inflation"],
    "i_p": ["i_p", "price indexation", "indexation"],
    "psi": ["psi", "ψ", "utilization"],
    "sig_l": ["sig_l", "sigma_l", "σl"],
    "sig_r": ["sig_r", "sigma_r", "σr"],
    "sig_z": ["sig_z", "sigma_z", "σz"],
    "mu_w": ["mu_w", "μw", "wage markup"],
    "mu_p": ["mu_p", "μp", "price markup"],
    "zeta_p": ["zeta_p", "ζp", "Calvo"],
    "theta": ["theta", "θ", "banker"],
    "rho_z": ["rho_z", "ρz", "technology"],
    "sig_c": ["sig_c", "sigma_c", "σc"],
    "rootb1": ["rootb,1", "rootb1", "root1", "AR(2) QE gov"],
    "rootb2": ["rootb,2", "rootb2", "root2", "AR(2) QE gov"],
    "rootk1": ["rootk,1", "rootk1", "root1", "AR(2) QE capital"],
    "rootk2": ["rootk,2", "rootk2", "root2", "AR(2) QE capital"],
}

OBSERVABLE_HINTS = {
    "lamb_cbl": ["CBL", "GZSpread", "FFR"],
    "LEV": ["GZSpread", "GDP", "Inv"],
    "rho_cbl": ["CBL"],
    "pac": ["GZSpread", "Inv", "GDP"],
    "tpr_beta": ["FFR"],
    "mean_l": ["Lab"],
    "mean_Pi": ["Infl"],
    "i_p": ["Infl"],
    "psi": ["Inv", "GDP"],
    "sig_l": ["Lab"],
    "sig_r": ["FFR"],
    "sig_z": ["GDP", "Cons", "Inv", "Wage"],
    "mu_w": ["Wage"],
    "mu_p": ["Infl"],
    "zeta_p": ["Infl"],
    "theta": ["GZSpread"],
    "rho_z": ["GDP", "Cons", "Inv", "Wage"],
    "sig_c": ["Cons", "FFR"],
    "rootb1": ["CB_Bonds_10Y", "CB_Bonds"],
    "rootb2": ["CB_Bonds_10Y", "CB_Bonds"],
    "rootk1": ["CB_Loans"],
    "rootk2": ["CB_Loans"],
}


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def safe_float(value: Any, default: float = math.nan) -> float:
    try:
        if value in {None, "", "nan"}:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def flatten_yaml_lines(path: Path) -> dict[str, list[tuple[int, str]]]:
    lines_by_section: dict[str, list[tuple[int, str]]] = defaultdict(list)
    section = "preamble"
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = line.strip()
        if stripped in {"declarations:", "equations:", "calibration:", "estimation:"}:
            section = stripped[:-1]
        elif stripped in {"model:", "constraint:", "observables:", "parafunc:", "parameters:", "covariances:", "prior:"}:
            section = stripped[:-1]
        lines_by_section[section].append((lineno, line.rstrip()))
    return lines_by_section


def token_pattern(token: str) -> re.Pattern[str]:
    escaped = re.escape(token)
    if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", token):
        return re.compile(rf"(?<![A-Za-z0-9_]){escaped}(?![A-Za-z0-9_])")
    return re.compile(escaped, flags=re.IGNORECASE)


def count_yaml_incidence(path: Path, parameter: str) -> dict[str, Any]:
    sections = flatten_yaml_lines(path)
    pattern = token_pattern(parameter)
    out: dict[str, Any] = {"yaml_path": rel(path), "total_hits": 0}
    examples: list[str] = []
    for section, lines in sections.items():
        hits = [(lineno, text) for lineno, text in lines if pattern.search(text)]
        out[f"{section}_hits"] = len(hits)
        out["total_hits"] += len(hits)
        for lineno, text in hits[:3]:
            examples.append(f"{section}:{lineno}:{text.strip()}")
    out["examples"] = " | ".join(examples[:8])
    return out


def parse_key_value_section(path: Path, section_name: str) -> dict[str, str]:
    """Parse simple `key: value` rows from a pydsge pseudo-YAML section.

    The model files are not strict YAML because equations are written as bare
    `~ expression` rows. For D375 we only need simple mapping sections such as
    parameters, prior, covariances, and observables.
    """
    sections = flatten_yaml_lines(path)
    rows: dict[str, str] = {}
    for _, raw in sections.get(section_name, []):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("~"):
            continue
        if ":" not in stripped:
            continue
        key, value = stripped.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not key or key.startswith("#"):
            continue
        if "#" in value:
            value = value.split("#", 1)[0].rstrip()
        rows[key] = value
    return rows


def get_yaml_prior_and_parameter(path: Path, parameter: str) -> tuple[str, str, str]:
    parameters = parse_key_value_section(path, "parameters")
    prior = parse_key_value_section(path, "prior")
    covariances = parse_key_value_section(path, "covariances")
    return (
        json.dumps(parameters.get(parameter, "missing").strip(), ensure_ascii=True),
        json.dumps(prior.get(parameter, "missing").strip(), ensure_ascii=True),
        ";".join([shock for shock, value in covariances.items() if str(value) == parameter]),
    )


def observables_from_yaml(path: Path) -> dict[str, str]:
    return parse_key_value_section(path, "observables")


def data_stats(path: Path, observables: dict[str, str]) -> list[dict[str, Any]]:
    df = pd.read_csv(path)
    rows: list[dict[str, Any]] = []
    for obs in sorted(observables):
        candidates = [obs]
        if obs == "CB_Bonds_10Y":
            candidates.extend(["CB_Bonds", "CB_Bonds_10Y"])
        for col in candidates:
            if col in df.columns:
                series = pd.to_numeric(df[col], errors="coerce")
                nonzero = int((series.fillna(0.0).abs() > 1e-12).sum())
                rows.append(
                    {
                        "observable": obs,
                        "data_column": col,
                        "n": int(series.notna().sum()),
                        "nonzero_n": nonzero,
                        "mean": float(series.mean()),
                        "std": float(series.std(ddof=0)),
                        "min": float(series.min()),
                        "max": float(series.max()),
                    }
                )
                break
    return rows


def source_text_matches(parameter: str, main_text: str, appendix_text: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    aliases = PARAMETER_ALIASES.get(parameter, [parameter])
    for source_name, text in [("official_res_main_text", main_text), ("official_res_appendix_text", appendix_text)]:
        lines = text.splitlines()
        for lineno, line in enumerate(lines, start=1):
            line_lower = line.lower()
            if any(alias.lower() in line_lower for alias in aliases):
                rows.append(
                    {
                        "parameter": parameter,
                        "source": source_name,
                        "line": lineno,
                        "matched_aliases": ";".join([alias for alias in aliases if alias.lower() in line_lower]),
                        "text": re.sub(r"\s+", " ", line).strip()[:400],
                    }
                )
                if len([r for r in rows if r["source"] == source_name]) >= 8:
                    break
    return rows


def profile_by_parameter() -> dict[str, dict[str, str]]:
    return {row["parameter"]: row for row in read_tsv(D372_PROFILE)}


def d374_by_block() -> dict[str, dict[str, str]]:
    return {row["block"]: row for row in read_tsv(D374_NODES)}


def source_anchor_counts() -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for row in read_tsv(D372_ANCHORS):
        counts[row["parameter"]] += 1
    return counts


def classify_parameter(row: dict[str, Any]) -> str:
    profile_class = row["d372_profile_class"]
    model_hits = int(row["appendix_model_hits"])
    parafunc_hits = int(row["appendix_parafunc_hits"])
    prior = row["appendix_prior"]
    data_anchor_std = safe_float(row["hint_observable_max_std"], 0.0)
    text_hits = int(row["published_text_hits"])
    parameter = row["parameter"]

    if parameter in {"rootb1", "rootb2", "rootk1", "rootk2"}:
        return "support_coordinate_reparam_required"
    if parameter in {"theta", "rho_z"} and profile_class == "locally_sharp":
        return "support_coordinate_reparam_required"
    if parameter == "lamb_cbl" and profile_class == "locally_flat_or_comparable" and text_hits > 0:
        return "weak_identification_nonclaim"
    if model_hits == 0 and parafunc_hits > 0 and data_anchor_std > 0:
        return "weak_identification_nonclaim"
    if model_hits > 0 and prior != '"missing"' and data_anchor_std > 0 and profile_class in {"locally_sharp", "moderate_curvature"}:
        return "not_runtime_actionable"
    if model_hits > 0 and prior != '"missing"' and data_anchor_std > 0:
        return "weak_identification_nonclaim"
    if prior == '"missing"' or data_anchor_std == 0:
        return "source_contract_repair_candidate"
    return "weak_identification_nonclaim"


def block_decision(parameter_decisions: list[str], block: str) -> str:
    decisions = set(parameter_decisions)
    if block in {"bond_qe_roots", "capital_qe_roots"}:
        return "support_coordinate_reparam_required"
    if "source_contract_repair_candidate" in decisions:
        return "source_contract_repair_candidate"
    if "support_coordinate_reparam_required" in decisions:
        return "support_coordinate_reparam_required"
    if decisions == {"not_runtime_actionable"}:
        return "not_runtime_actionable"
    return "weak_identification_nonclaim"


def route_for_decision(decision: str) -> str:
    if decision == "source_contract_repair_candidate":
        return "D376 package-local source-contract repair preflight before sampler"
    if decision == "support_coordinate_reparam_required":
        return "D376 transformed-coordinate/support-boundary preflight before sampler"
    if decision == "weak_identification_nonclaim":
        return "D376 blocker/nonclaim certificate or source-backed reduced target"
    return "D376 report boundary; no blind runtime"


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    for required in [PLAN, SOURCE_YAML, APPENDIX_K_YAML, APPENDIX_K_DATA, MAIN_TEXT, APPENDIX_TEXT, D372_PROFILE, D372_ANCHORS, D374_NODES]:
        if not required.exists():
            raise FileNotFoundError(required)

    appendix_observables = observables_from_yaml(APPENDIX_K_YAML)
    obs_stats = data_stats(APPENDIX_K_DATA, appendix_observables)
    write_tsv(DATA_TSV, obs_stats, ["observable", "data_column", "n", "nonzero_n", "mean", "std", "min", "max"])

    stats_by_obs = {row["observable"]: row for row in obs_stats}
    main_text = MAIN_TEXT.read_text(encoding="utf-8", errors="replace")
    appendix_text = APPENDIX_TEXT.read_text(encoding="utf-8", errors="replace")
    profiles = profile_by_parameter()
    anchor_counts = source_anchor_counts()
    d374_nodes = d374_by_block()

    parameter_rows: list[dict[str, Any]] = []
    source_text_rows: list[dict[str, Any]] = []
    all_parameters = sorted({p for params in BLOCKS.values() for p in params})
    for parameter in all_parameters:
        src_parameter, src_prior, src_cov = get_yaml_prior_and_parameter(SOURCE_YAML, parameter)
        app_parameter, app_prior, app_cov = get_yaml_prior_and_parameter(APPENDIX_K_YAML, parameter)
        src_inc = count_yaml_incidence(SOURCE_YAML, parameter)
        app_inc = count_yaml_incidence(APPENDIX_K_YAML, parameter)
        matches = source_text_matches(parameter, main_text, appendix_text)
        source_text_rows.extend(matches)
        hint_stats = [stats_by_obs[o] for o in OBSERVABLE_HINTS.get(parameter, []) if o in stats_by_obs]
        hint_max_std = max([safe_float(row["std"], 0.0) for row in hint_stats] or [0.0])
        hint_nonzero_cols = ";".join([f"{row['observable']}:{row['nonzero_n']}/{row['n']}" for row in hint_stats])
        profile = profiles.get(parameter, {})
        row = {
            "parameter": parameter,
            "blocks": ";".join([block for block, params in BLOCKS.items() if parameter in params]),
            "source_parameter": src_parameter,
            "appendix_parameter": app_parameter,
            "source_prior": src_prior,
            "appendix_prior": app_prior,
            "source_covariance_shocks": src_cov,
            "appendix_covariance_shocks": app_cov,
            "source_model_hits": src_inc.get("model_hits", 0),
            "appendix_model_hits": app_inc.get("model_hits", 0),
            "source_parafunc_hits": src_inc.get("parafunc_hits", 0),
            "appendix_parafunc_hits": app_inc.get("parafunc_hits", 0),
            "source_observables_hits": src_inc.get("observables_hits", 0),
            "appendix_observables_hits": app_inc.get("observables_hits", 0),
            "source_prior_hits": src_inc.get("prior_hits", 0),
            "appendix_prior_hits": app_inc.get("prior_hits", 0),
            "source_total_hits": src_inc.get("total_hits", 0),
            "appendix_total_hits": app_inc.get("total_hits", 0),
            "appendix_yaml_examples": app_inc.get("examples", ""),
            "source_anchor_rows": anchor_counts.get(parameter, 0),
            "published_text_hits": len(matches),
            "hint_observables": ";".join(OBSERVABLE_HINTS.get(parameter, [])),
            "hint_observable_nonzero": hint_nonzero_cols,
            "hint_observable_max_std": hint_max_std,
            "d372_profile_class": profile.get("profile_class", "not_profiled"),
            "d372_max_gain_vs_d361_lprob": profile.get("max_gain_vs_d361_lprob", "nan"),
            "d372_min_gain_vs_d361_lprob": profile.get("min_gain_vs_d361_lprob", "nan"),
            "parameter_contract_decision": "",
        }
        row["parameter_contract_decision"] = classify_parameter(row)
        parameter_rows.append(row)

    write_tsv(
        PARAMETER_TSV,
        parameter_rows,
        [
            "parameter",
            "blocks",
            "source_parameter",
            "appendix_parameter",
            "source_prior",
            "appendix_prior",
            "source_covariance_shocks",
            "appendix_covariance_shocks",
            "source_model_hits",
            "appendix_model_hits",
            "source_parafunc_hits",
            "appendix_parafunc_hits",
            "source_observables_hits",
            "appendix_observables_hits",
            "source_prior_hits",
            "appendix_prior_hits",
            "source_total_hits",
            "appendix_total_hits",
            "appendix_yaml_examples",
            "source_anchor_rows",
            "published_text_hits",
            "hint_observables",
            "hint_observable_nonzero",
            "hint_observable_max_std",
            "d372_profile_class",
            "d372_max_gain_vs_d361_lprob",
            "d372_min_gain_vs_d361_lprob",
            "parameter_contract_decision",
        ],
    )
    write_tsv(SOURCE_TEXT_TSV, source_text_rows, ["parameter", "source", "line", "matched_aliases", "text"])

    param_by_name = {row["parameter"]: row for row in parameter_rows}
    block_rows: list[dict[str, Any]] = []
    decision_rows: list[dict[str, Any]] = []
    route_rows: list[dict[str, Any]] = []
    for block, params in BLOCKS.items():
        decisions = [param_by_name[p]["parameter_contract_decision"] for p in params]
        decision = block_decision(decisions, block)
        d374 = d374_nodes.get(block, {})
        row = {
            "block": block,
            "parameters": ";".join(params),
            "d374_node_id": d374.get("node_id", "missing"),
            "d374_node_class": d374.get("node_class", "missing"),
            "d374_best_gain_vs_d361_lprob": d374.get("best_gain_vs_d361_lprob", "nan"),
            "d374_comparable_points": d374.get("comparable_points_gain_ge_minus1", "nan"),
            "parameter_decisions": ";".join(decisions),
            "block_contract_decision": decision,
            "route": route_for_decision(decision),
            "source_contract_summary": summarize_block(block, params, param_by_name, decision),
            "nonclaim": "D375 source-contract decision only; no posterior convergence or final truth claim",
        }
        block_rows.append(row)
        decision_rows.append(
            {
                "node_id": d374.get("node_id", f"D375-{block}"),
                "block": block,
                "d374_node_class": d374.get("node_class", "missing"),
                "d375_decision": decision,
                "next_action": route_for_decision(decision),
                "evidence_basis": row["source_contract_summary"],
                "nonclaim": row["nonclaim"],
            }
        )
        route_rows.append(
            {
                "route_id": f"D375-route-{block}",
                "block": block,
                "decision": decision,
                "recommended_d376": route_for_decision(decision),
                "stop_condition": "stop before sampler unless the route has source/YAML/data evidence and a bounded runtime gate",
            }
        )

    write_tsv(
        BLOCK_TSV,
        block_rows,
        [
            "block",
            "parameters",
            "d374_node_id",
            "d374_node_class",
            "d374_best_gain_vs_d361_lprob",
            "d374_comparable_points",
            "parameter_decisions",
            "block_contract_decision",
            "route",
            "source_contract_summary",
            "nonclaim",
        ],
    )
    write_tsv(DECISION_TSV, decision_rows, ["node_id", "block", "d374_node_class", "d375_decision", "next_action", "evidence_basis", "nonclaim"])
    write_tsv(ROUTE_TSV, route_rows, ["route_id", "block", "decision", "recommended_d376", "stop_condition"])

    counts = defaultdict(int)
    for row in block_rows:
        counts[row["block_contract_decision"]] += 1
    if counts.get("source_contract_repair_candidate", 0) > 0:
        verdict = "D375_APPENDIX_K_SOURCE_CONTRACT_REPAIR_NODES_READY"
        route = "d376_source_contract_repair_preflight"
    elif counts.get("support_coordinate_reparam_required", 0) > 0:
        verdict = "D375_APPENDIX_K_TRANSFORMED_COORDINATE_AND_NONCLAIM_ROUTE_READY"
        route = "d376_root_support_transform_or_nonclaim_certificate"
    else:
        verdict = "D375_APPENDIX_K_WEAK_IDENTIFICATION_NONCLAIM_ROUTE_READY"
        route = "d376_appendix_k_blocker_certificate"

    result = {
        "verdict": verdict,
        "route": route,
        "block_decision_counts": dict(counts),
        "artifacts": {
            "parameter_contract": rel(PARAMETER_TSV),
            "block_contract": rel(BLOCK_TSV),
            "node_decisions": rel(DECISION_TSV),
            "data_stats": rel(DATA_TSV),
            "published_text_anchors": rel(SOURCE_TEXT_TSV),
            "route_matrix": rel(ROUTE_TSV),
        },
        "nonclaims": [
            "No Appendix K posterior convergence claim.",
            "No same-object posterior replication claim.",
            "No published-paper error claim.",
            "No final BGS truth claim.",
        ],
        "runtime_seconds": time.time() - start,
        "git_commit": git_commit(),
        "python": sys_version(),
        "platform": platform.platform(),
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")

    manifest_rows = []
    for path in [PLAN, SOURCE_YAML, APPENDIX_K_YAML, APPENDIX_K_DATA, MAIN_TEXT, APPENDIX_TEXT, D372_PROFILE, D372_ANCHORS, D374_NODES, PARAMETER_TSV, BLOCK_TSV, DECISION_TSV, DATA_TSV, SOURCE_TEXT_TSV, ROUTE_TSV, RESULT_JSON]:
        manifest_rows.append({"path": rel(path), "sha256": sha256(path) if path.exists() else "missing", "role": "input" if path in {PLAN, SOURCE_YAML, APPENDIX_K_YAML, APPENDIX_K_DATA, MAIN_TEXT, APPENDIX_TEXT, D372_PROFILE, D372_ANCHORS, D374_NODES} else "output"})
    write_tsv(MANIFEST_TSV, manifest_rows, ["path", "sha256", "role"])

    write_phase_files(verdict, route, counts, block_rows, result)
    return 0


def summarize_block(block: str, params: list[str], param_by_name: dict[str, dict[str, Any]], decision: str) -> str:
    pieces = []
    for p in params:
        row = param_by_name[p]
        pieces.append(
            f"{p}:model_hits={row['appendix_model_hits']},parafunc_hits={row['appendix_parafunc_hits']},"
            f"prior={row['appendix_prior']},profile={row['d372_profile_class']},"
            f"obs={row['hint_observable_nonzero'] or 'none'},text_hits={row['published_text_hits']},"
            f"decision={row['parameter_contract_decision']}"
        )
    if decision == "support_coordinate_reparam_required" and "roots" in block:
        pieces.append("root pair enters YAML through rho_qe_*1=sum and rho_qe_*2=-product; future movement must use sum/gap or ordered-root transform")
    return " | ".join(pieces)


def sys_version() -> str:
    import sys

    return sys.version.replace("\n", " ")


def write_phase_files(verdict: str, route: str, counts: dict[str, int], block_rows: list[dict[str, Any]], result: dict[str, Any]) -> None:
    counts_text = "; ".join([f"{k}={v}" for k, v in sorted(counts.items())])
    next_lines = "\n".join([f"- `{row['block']}`: `{row['block_contract_decision']}` -> {row['route']}" for row in block_rows])
    PHASE_RESULT.write_text(
        f"""# D375 Phase Result: Appendix K Flat-Block Source Contract Audit

Date: 2026-07-03 HKT

Verdict: `{verdict}`

D375 audited the source/YAML/prior/observable/data contract for every D374
Appendix K geometry node. It is deterministic source-contract evidence, not a
posterior sampler run.

## Decision Counts

{counts_text}

## Route Decision

- Route: `{route}`
- Status: `d376_source_backed_next`
- Next action: create D376 around the highest-priority source-backed route,
  preserving the no-blind-sampler boundary.

## Node Decisions

{next_lines}

## Artifacts

- Parameter contract: `{rel(PARAMETER_TSV)}`
- Block contract: `{rel(BLOCK_TSV)}`
- Node decisions: `{rel(DECISION_TSV)}`
- Published text anchors: `{rel(SOURCE_TEXT_TSV)}`
- Data anchor stats: `{rel(DATA_TSV)}`

## Nonclaims

No Appendix K posterior convergence, same-object replication, final BGS truth,
or paper-error claim.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior PI Readout: D375 Appendix K Source Contract Audit

Verdict: `{verdict}`.

The source contract now says where each D374 node stands before any more
runtime. Root pairs require transformed-coordinate handling; theta/rho_z remains
a support-coordinate route; the weak/flat blocks mostly look like source-backed
weak-identification/nonclaim nodes rather than missing YAML/data anchors unless
the detailed table marks a repair candidate.

Next: `{route}`.

Primary evidence lives in `{rel(BLOCK_TSV)}` and `{rel(PARAMETER_TSV)}`.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D375 Node Card: Appendix K Flat-Block Source Contract Audit

- Verdict: `{verdict}`
- Route: `{route}`
- Result JSON: `{rel(RESULT_JSON)}`
- Block decisions: `{rel(BLOCK_TSV)}`
- Nonclaim: source-contract audit only; no posterior convergence or final truth.
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    raise SystemExit(main())
