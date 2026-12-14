#!/usr/bin/env python3
"""D104 residual blocker localization after D103 sorted-root repair."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D94 = FOUNDATION / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26"
D97 = FOUNDATION / "bgs_d97_source_model_measurement_contract_financial_qe_ridge_2026_06_26"
D103 = FOUNDATION / "bgs_d103_source_transform_vs_sorted_root_runtime_comparison_2026_06_26"

YAML = D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D94_RHAT = D94 / "run/d94_smoke_rhat.tsv"
D103_RHAT = D103 / "run/d103_smoke_rhat.tsv"
D103_WATCHED = D103 / "run/d103_watched_parameter_summary.tsv"
D103_RESULT = D103 / "run/d103_source_transform_vs_sorted_root_runtime_comparison_result.json"
D97_NODES = D97 / "run/d97_repair_hypothesis_nodes.tsv"

RESULT_JSON = RUN / "d104_sorted_root_residual_blocker_localization_result.json"
SOURCE_AUDIT = RUN / "d104_source_artifact_audit.tsv"
RANK_TSV = RUN / "d104_sorted_root_residual_rank.tsv"
FAMILY_TSV = RUN / "d104_family_summary.tsv"
DELTA_TSV = RUN / "d104_d94_to_d103_delta_summary.tsv"
DECISION_TSV = RUN / "d104_next_node_decision.tsv"
NODE_CARD = NODE_CARDS / "d104_node_001_sorted_root_residual_blocker_localization.md"


ROLE_MAP: dict[str, dict[str, Any]] = {
    "sig_i": {
        "family": "investment_nominal_policy",
        "role": "investment-shock standard deviation",
        "source_terms": ["eps_i", "sig_i", "investment euler", "capital accumulation"],
        "candidate": "nominal_policy_investment_node",
    },
    "rho_p": {
        "family": "nominal_price_markup",
        "role": "price-markup shock persistence",
        "source_terms": ["eps_p", "rho_p", "NK Phillips"],
        "candidate": "nominal_policy_investment_node",
    },
    "psi": {
        "family": "investment_nominal_policy",
        "role": "capital-utilization curvature",
        "source_terms": ["mpk", "psi", "capital utilization"],
        "candidate": "nominal_policy_investment_node",
    },
    "rho_u": {
        "family": "investment_nominal_policy",
        "role": "risk-premium/preference shock persistence",
        "source_terms": ["rho_u", "u", "consumption euler"],
        "candidate": "nominal_policy_investment_node",
    },
    "phiss": {
        "family": "investment_nominal_policy",
        "role": "investment-adjustment curvature",
        "source_terms": ["phiss", "investment euler", "capital accumulation"],
        "candidate": "nominal_policy_investment_node",
    },
    "theta": {
        "family": "banker_cbl_lev",
        "role": "banker survival/net-worth persistence",
        "source_terms": ["theta", "omeg", "net worth", "NU_CBL"],
        "candidate": "cbl_lev_state_observation_node",
    },
    "rho": {
        "family": "policy_rule",
        "role": "monetary-policy smoothing and QE rule source term",
        "source_terms": ["rn", "rho", "MP rules", "eps_qe_b_GDP"],
        "candidate": "nominal_policy_investment_node",
    },
    "rootk2": {
        "family": "qe_capital_root_companion",
        "role": "capital-QE AR(2) root companion to repaired bond-QE root block",
        "source_terms": ["rootk2", "rho_qe_k2", "eps_qe_k_GDP", "CB_Loans"],
        "candidate": "qe_capital_root_companion_node",
    },
    "rootk1": {
        "family": "qe_capital_root_companion",
        "role": "capital-QE AR(2) root companion to repaired bond-QE root block",
        "source_terms": ["rootk1", "rho_qe_k1", "eps_qe_k_GDP", "CB_Loans"],
        "candidate": "qe_capital_root_companion_node",
    },
    "sig_qe_k": {
        "family": "qe_capital_root_companion",
        "role": "capital-QE/CB loans innovation scale",
        "source_terms": ["sig_qe_k", "e_qe_k", "eps_qe_k_GDP", "CB_Loans"],
        "candidate": "qe_capital_root_companion_node",
    },
    "sig_qe_b": {
        "family": "qe_bond_root_repaired_but_not_final",
        "role": "bond-QE innovation scale after sorted-root repair",
        "source_terms": ["sig_qe_b", "e_qe_b", "eps_qe_b_GDP", "CB_Bonds_10Y"],
        "candidate": "longer_sorted_root_or_qe_scale_node",
    },
    "phi_pi": {
        "family": "policy_rule",
        "role": "Taylor-rule inflation response",
        "source_terms": ["phi_pi", "rn", "MP rules"],
        "candidate": "nominal_policy_investment_node",
    },
    "rho_lk": {
        "family": "loan_quality_financial",
        "role": "loan-quality persistence",
        "source_terms": ["rho_lk", "lamb_k", "GZSpread", "10*e_lk"],
        "candidate": "loan_quality_followup_or_cbl_lev_node",
    },
    "sig_lk": {
        "family": "loan_quality_financial",
        "role": "loan-quality shock scale",
        "source_terms": ["sig_lk", "e_lk", "lamb_k", "GZSpread"],
        "candidate": "loan_quality_followup_or_cbl_lev_node",
    },
    "LEV": {
        "family": "banker_cbl_lev",
        "role": "steady-state leverage and observed leverage equation",
        "source_terms": ["LEV", "Leverage", "N_Y", "D_Y"],
        "candidate": "cbl_lev_state_observation_node",
    },
    "rho_cbl": {
        "family": "banker_cbl_lev",
        "role": "CBL persistence in observed central-bank liquidity state",
        "source_terms": ["rho_cbl", "cbl", "CBL", "NU_CBL"],
        "candidate": "cbl_lev_state_observation_node",
    },
    "sig_cbl": {
        "family": "banker_cbl_lev",
        "role": "CBL innovation scale",
        "source_terms": ["sig_cbl", "e_cbl", "cbl", "CBL"],
        "candidate": "cbl_lev_state_observation_node",
    },
    "rootb1": {
        "family": "qe_bond_root_repaired_but_not_final",
        "role": "bond-QE AR(2) high root after sorted-root repair",
        "source_terms": ["rootb1", "rho_qe_b1", "eps_qe_b_GDP", "CB_Bonds_10Y"],
        "candidate": "longer_sorted_root_or_qe_scale_node",
    },
    "rootb2": {
        "family": "qe_bond_root_repaired_but_not_final",
        "role": "bond-QE AR(2) low root after sorted-root repair",
        "source_terms": ["rootb2", "rho_qe_b2", "eps_qe_b_GDP", "CB_Bonds_10Y"],
        "candidate": "longer_sorted_root_or_qe_scale_node",
    },
}


def rel(path: Path) -> str:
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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    return str(obj)


def audit_sources() -> dict[str, Any]:
    artifacts = [
        ("yaml", YAML),
        ("d94_rhat", D94_RHAT),
        ("d103_rhat", D103_RHAT),
        ("d103_watched", D103_WATCHED),
        ("d103_result", D103_RESULT),
        ("d97_nodes", D97_NODES),
    ]
    rows = [
        {"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
        for role, path in artifacts
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


def yaml_hits(terms: list[str]) -> str:
    lines = YAML.read_text(encoding="utf-8", errors="replace").splitlines()
    hits: list[str] = []
    for idx, line in enumerate(lines, start=1):
        lowered = line.lower()
        if any(term.lower() in lowered for term in terms):
            hits.append(f"L{idx}:{line.strip()}")
    return " | ".join(hits[:8])


def rhat_map(path: Path, variant_filter: str | None = None) -> dict[str, float]:
    out: dict[str, float] = {}
    for row in read_tsv(path):
        if variant_filter is not None and row.get("variant") != variant_filter:
            continue
        param = row.get("parameter", "")
        if not param:
            continue
        out[param] = float(row["smoke_split_rhat"])
    return out


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D104",
        "objective": "sorted-root residual blocker localization",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "deterministic_localization_only",
            "no_source_yaml_or_model_edit",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_final_bgs_truth",
            "no_final_code_doc_gate_pass",
        ],
    }
    audit = audit_sources()
    result["source_artifact_audit"] = audit
    if audit["missing"]:
        result["verdict"] = "D104_RESIDUAL_LOCALIZATION_BLOCKED_WITH_EXACT_REASON"
        result["blocker"] = f"missing inputs: {audit['missing']}"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    d94 = rhat_map(D94_RHAT)
    d103_sorted = rhat_map(D103_RHAT, "sorted_root")
    d103_result = read_json(D103_RESULT)
    if d103_result.get("verdict") != "D103_SORTED_ROOT_WINS_FOR_NEXT_PROTOCOL":
        result["verdict"] = "D104_RESIDUAL_LOCALIZATION_BLOCKED_WITH_EXACT_REASON"
        result["blocker"] = f"unexpected D103 verdict: {d103_result.get('verdict')}"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    rows: list[dict[str, Any]] = []
    for param, d103_value in d103_sorted.items():
        role = ROLE_MAP.get(param, {})
        d94_value = d94.get(param, math.nan)
        delta = d103_value - d94_value if math.isfinite(d94_value) else math.nan
        rows.append(
            {
                "parameter": param,
                "d103_sorted_rhat": d103_value,
                "d94_rhat": d94_value,
                "d103_minus_d94": delta,
                "movement": "improved" if math.isfinite(delta) and delta < -0.02 else ("worsened" if math.isfinite(delta) and delta > 0.02 else "roughly_flat"),
                "family": role.get("family", "unclassified"),
                "source_role": role.get("role", "unclassified"),
                "candidate": role.get("candidate", "unclassified_followup"),
                "source_anchors": yaml_hits(role.get("source_terms", [param])),
            }
        )
    rows.sort(key=lambda row: float(row["d103_sorted_rhat"]), reverse=True)
    for idx, row in enumerate(rows, start=1):
        row["rank"] = idx
    write_tsv(
        RANK_TSV,
        rows,
        [
            "rank",
            "parameter",
            "d103_sorted_rhat",
            "d94_rhat",
            "d103_minus_d94",
            "movement",
            "family",
            "source_role",
            "candidate",
            "source_anchors",
        ],
    )

    family_rows: list[dict[str, Any]] = []
    for family in sorted({row["family"] for row in rows}):
        fam = [row for row in rows if row["family"] == family]
        top = sorted(fam, key=lambda row: float(row["d103_sorted_rhat"]), reverse=True)
        family_rows.append(
            {
                "family": family,
                "count": len(fam),
                "top_parameter": top[0]["parameter"],
                "top_d103_sorted_rhat": top[0]["d103_sorted_rhat"],
                "mean_d103_sorted_rhat": float(np.mean([float(row["d103_sorted_rhat"]) for row in fam])),
                "worsened_count": sum(1 for row in fam if row["movement"] == "worsened"),
                "improved_count": sum(1 for row in fam if row["movement"] == "improved"),
                "members": ",".join(row["parameter"] for row in top),
            }
        )
    family_rows.sort(key=lambda row: float(row["top_d103_sorted_rhat"]), reverse=True)
    write_tsv(FAMILY_TSV, family_rows, ["family", "count", "top_parameter", "top_d103_sorted_rhat", "mean_d103_sorted_rhat", "worsened_count", "improved_count", "members"])

    delta_rows = sorted(rows, key=lambda row: float(row["d103_minus_d94"]) if math.isfinite(float(row["d103_minus_d94"])) else -999.0, reverse=True)
    write_tsv(
        DELTA_TSV,
        delta_rows,
        ["rank", "parameter", "d103_sorted_rhat", "d94_rhat", "d103_minus_d94", "movement", "family", "source_role", "candidate"],
    )

    top10 = rows[:10]
    rootk2 = next((row for row in rows if row["parameter"] == "rootk2"), None)
    sig_i = next((row for row in rows if row["parameter"] == "sig_i"), None)
    qe_capital_is_legit = bool(rootk2 and int(rootk2["rank"]) <= 10 and rootk2["movement"] == "worsened")
    if qe_capital_is_legit:
        verdict = "D104_QE_CAPITAL_ROOT_COMPANION_NODE_NOMINATED"
        next_frontier = "D105_DUAL_QE_SORTED_ROOT_RUNTIME_DIAGNOSTIC"
        rationale = "D103 repaired only the bond-QE root labels. Source YAML has the exact companion capital-QE AR(2) root block (`rootk1/rootk2 -> rho_qe_k1/rho_qe_k2`) and `rootk2` remains a top-10 residual blocker that worsened versus D94."
    elif sig_i and int(sig_i["rank"]) == 1:
        verdict = "D104_NOMINAL_POLICY_INVESTMENT_NODE_NOMINATED"
        next_frontier = "D105_INVESTMENT_NOMINAL_POLICY_SOURCE_AUDIT_AND_RUNTIME_DELTA"
        rationale = "`sig_i` is the top residual blocker, with nearby investment/nominal-policy parameters in the leading set."
    else:
        verdict = "D104_CBL_LEV_STATE_OBSERVATION_NODE_NOMINATED"
        next_frontier = "D105_CBL_LEV_STATE_OBSERVATION_CONTRACT_DIAGNOSTIC"
        rationale = "CBL/LEV remains source-relevant and no narrower companion QE-root node dominates."

    decision = {
        "verdict": verdict,
        "next_frontier": next_frontier,
        "rationale": rationale,
        "top_residual_parameters": ",".join(row["parameter"] for row in top10),
        "top_family": family_rows[0]["family"],
        "top_family_parameter": family_rows[0]["top_parameter"],
        "rootk2_rank": rootk2["rank"] if rootk2 else "",
        "rootk2_d103_sorted_rhat": rootk2["d103_sorted_rhat"] if rootk2 else "",
        "rootk2_delta": rootk2["d103_minus_d94"] if rootk2 else "",
        "sig_i_rank": sig_i["rank"] if sig_i else "",
        "sig_i_d103_sorted_rhat": sig_i["d103_sorted_rhat"] if sig_i else "",
        "sig_i_delta": sig_i["d103_minus_d94"] if sig_i else "",
    }
    write_tsv(DECISION_TSV, [decision], list(decision.keys()))
    result.update(
        {
            "verdict": verdict,
            "next_frontier": next_frontier,
            "decision": decision,
            "top10": top10,
            "family_rows": family_rows,
            "d103_verdict": d103_result.get("verdict"),
            "d103_comparison": d103_result.get("comparison", {}),
        }
    )
    NODE_CARD.write_text(
        "# D104 Node 001: Sorted-Root Residual Blocker Localization\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "D104 is deterministic. It compares D103 sorted-root smoke diagnostics "
        "against D94 and maps the residual blockers to source/YAML roles. It "
        "does not claim posterior validity or final BGS truth.\n",
        encoding="utf-8",
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
