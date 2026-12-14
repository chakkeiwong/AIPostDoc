#!/usr/bin/env python3
"""D89 source/model/prior identification audit for H2/H3 geometry.

This script is read-only with respect to prior D75-D/D76/D86/D87/D88 evidence.
It joins completed offender, covariance, prior, mapping, and mode artifacts to
decide whether D88's posterior-geometry block is more plausibly a sampler
problem or a source/model/prior/identification problem.
"""

from __future__ import annotations

import csv
import json
import math
import re
from collections import Counter, defaultdict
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
D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D77 = FOUNDATION / "bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23"
D80 = FOUNDATION / "bgs_d80_option_c_rank_aware_lamb_cbl_and_option_b_posterior_protocol_2026_06_23"
D86 = FOUNDATION / "bgs_d86_h2_h3_posterior_protocol_preflight_2026_06_24"
D87 = FOUNDATION / "bgs_d87_proposal_covariance_transformed_parameter_geometry_sampler_protocol_audit_2026_06_24"
D88 = FOUNDATION / "bgs_d88_staged_sampler_option_syntax_and_bounded_protocol_debug_2026_06_24"

OUT_JSON = RUN / "d89_source_model_identification_audit_result.json"
OVERLAP_TSV = RUN / "d89_offender_overlap_source_prior_mapping.tsv"
DELTA_TSV = RUN / "d89_h2_h3_vs_d75d_model_delta.tsv"
HYPOTHESIS_TSV = RUN / "d89_hypothesis_nodes.tsv"
NODE_CARD = NODE_CARDS / "d89_node_001_source_model_identification_audit.md"

ACTIVE_BGS_PARAMETERS = {
    "sig_c", "sig_l", "tpr_beta", "h", "phiss", "i_p", "i_w", "alpha",
    "zeta_p", "Phi_p", "psi", "phi_pi", "phi_y", "phi_dy", "phi_sprd",
    "rho", "rho_r", "rho_p", "rho_u", "rho_lk", "rho_cbl", "rootb1",
    "rootb2", "rootk1", "rootk2", "mu_p", "mu_w", "kap_tau", "pac",
    "theta", "LEV", "trend", "mean_Pi", "mean_l", "e_z", "e_u", "e_g",
    "e_i", "e_r", "e_p", "e_w", "e_lk", "e_qe_b", "e_qe_k", "e_cbl",
}

PARAMETER_TO_BLOCK = {
    "LEV": "financial_leverage_net_worth",
    "theta": "banker_survival_net_worth",
    "phiss": "investment_adjustment",
    "mean_l": "measurement_labor_level",
    "rho_lk": "capital_quality_shock_persistence",
    "e_lk": "capital_quality_shock_scale",
    "phi_pi": "policy_rule",
    "phi_y": "policy_rule",
    "rho_r": "monetary_policy_shock_persistence",
    "rho_u": "preference_or_markup_shock_persistence",
    "kap_tau": "fiscal_debt_feedback",
    "rho_cbl": "cbl_liquidity_process",
    "e_cbl": "cbl_liquidity_shock_scale",
    "e_qe_b": "qe_bond_shock_scale",
    "e_qe_k": "qe_capital_shock_scale",
    "pac": "private_asset_choice_or_capital_arbitrage",
    "rootb1": "bond_shock_root",
    "rootb2": "bond_shock_root",
    "rootk1": "capital_shock_root",
    "rootk2": "capital_shock_root",
    "rho": "policy_rule",
    "e_i": "investment_shock_scale",
    "e_z": "technology_shock_scale",
    "e_u": "preference_or_markup_shock_scale",
    "e_r": "monetary_policy_shock_scale",
    "e_g": "government_spending_shock_scale",
    "e_w": "wage_markup_shock_scale",
    "tpr_beta": "discount_factor_trend",
    "Phi_p": "price_markup_or_calvo_block",
    "mu_p": "price_markup_or_calvo_block",
    "mu_w": "wage_markup_block",
    "i_p": "price_indexation",
    "i_w": "wage_indexation",
    "psi": "financial_intermediation",
    "phi_sprd": "spread_policy_rule",
    "phi_dy": "policy_rule",
}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_json(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def load_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def parse_float(value: Any) -> float | None:
    if value in (None, ""):
        return None
    try:
        out = float(value)
    except (TypeError, ValueError):
        return None
    if math.isnan(out):
        return None
    return out


def parse_prior_spec(spec: str) -> tuple[str, float | None, float | None]:
    bits = re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?|[A-Za-z_]+", spec or "")
    family = bits[0] if bits else ""
    nums: list[float] = []
    for bit in bits[1:]:
        try:
            nums.append(float(bit))
        except ValueError:
            pass
    mean = nums[0] if nums else None
    sd = nums[1] if len(nums) > 1 else None
    return family, mean, sd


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


def covariance_condition(path: Path) -> dict[str, Any]:
    data = load_mat(path)
    hh = np.asarray(data["hh"], dtype=float)
    eigvals = np.linalg.eigvalsh(0.5 * (hh + hh.T))
    pos = eigvals[eigvals > 0]
    return {
        "finite": bool(np.all(np.isfinite(hh))),
        "min_eig": float(np.min(eigvals)),
        "max_eig": float(np.max(eigvals)),
        "nonpositive": int(np.sum(eigvals <= 0)),
        "condition_positive": float(np.max(pos) / np.min(pos)) if pos.size else math.inf,
    }


def mod_assignment(path: Path, name: str) -> str:
    pattern = re.compile(rf"^\s*{re.escape(name)}\s*=\s*([^;]+);", re.M)
    match = pattern.search(path.read_text(encoding="utf-8"))
    return match.group(1).strip() if match else ""


def line_contains(path: Path, needle: str) -> list[str]:
    out: list[str] = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if needle in line:
            out.append(f"{lineno}:{line.strip()}")
    return out


def collect_d86_offenders() -> dict[tuple[str, str], dict[str, Any]]:
    rows = read_tsv(D86 / "run/d86g_final_offenders.tsv")
    out: dict[tuple[str, str], dict[str, Any]] = {}
    for row in rows:
        key = (row["candidate_id"], row["parameter_name"])
        out[key] = {
            "d86_rank": int(row["rank"]),
            "d86_rhat": parse_float(row["rhat"]),
            "d86_normalized_gap": parse_float(row["normalized_split_mean_gap"]),
        }
    return out


def collect_d87_offenders() -> dict[tuple[str, str], dict[str, Any]]:
    rows = read_tsv(D87 / "run/d87_offender_prior_and_geometry.tsv")
    out: dict[tuple[str, str], dict[str, Any]] = {}
    for row in rows:
        key = (row["candidate_id"], row["parameter_name"])
        out[key] = {
            "d87_rhat": parse_float(row["rhat"]),
            "d87_proposal_sd": parse_float(row["proposal_sd"]),
            "d87_prior_family": row.get("prior_family", ""),
            "d87_lower_bound": row.get("lower_bound", ""),
            "d87_upper_bound": row.get("upper_bound", ""),
            "d87_prior_mean": row.get("prior_mean", ""),
            "d87_prior_std": row.get("prior_std", ""),
            "d87_cov_loadings": row.get("strongest_covariance_loadings", ""),
        }
    return out


def collect_d88_offenders() -> dict[tuple[str, str], dict[str, Any]]:
    rows = read_tsv(D88 / "run/d88_top_offenders.tsv")
    counts: dict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    best: dict[tuple[str, str], float] = {}
    for row in rows:
        offender = row["offender"]
        if "=" not in offender:
            continue
        name, value = offender.split("=", 1)
        key = (row["candidate_id"], name.strip())
        family = row["family"]
        counts[key][family] += 1
        val = parse_float(value)
        if val is not None:
            best[key] = max(best.get(key, -math.inf), val)
    return {
        key: {
            "d88_family_hits": ";".join(f"{family}:{count}" for family, count in sorted(counter.items())),
            "d88_max_seen_rhat": best.get(key),
            "d88_family_count": len(counter),
        }
        for key, counter in counts.items()
    }


def build_prior_mapping() -> dict[str, dict[str, Any]]:
    mapping_rows = read_tsv(D76 / "run/d76_parameter_surface_mapping.tsv")
    d75_values = mode_values(D75 / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat")
    out: dict[str, dict[str, Any]] = {}
    for row in mapping_rows:
        name = row["parameter"]
        family, mean, sd = parse_prior_spec(row["source_prior_spec"])
        value = d75_values.get(name)
        z = None
        if value is not None and mean is not None and sd not in (None, 0):
            z = (value - mean) / sd
        out[name] = {
            "source_prior_spec": row["source_prior_spec"],
            "d75d_status": row["d75d_dynare_status"],
            "d76_status": row["d76_pydsge_status"],
            "fixed_value_if_removed": row.get("fixed_value_if_removed", ""),
            "d75d_mode_value": value,
            "prior_family": family,
            "prior_mean": mean,
            "prior_sd": sd,
            "d75d_prior_z": z,
            "block": PARAMETER_TO_BLOCK.get(name, "other_or_measurement"),
        }
    return out


def build_overlap_table() -> list[dict[str, Any]]:
    d86 = collect_d86_offenders()
    d87 = collect_d87_offenders()
    d88 = collect_d88_offenders()
    prior = build_prior_mapping()
    keys = set(d86) | set(d87) | set(d88)
    rows: list[dict[str, Any]] = []
    for candidate, name in sorted(keys):
        p = prior.get(name, {})
        row: dict[str, Any] = {
            "candidate_id": candidate,
            "parameter": name,
            "block": p.get("block", PARAMETER_TO_BLOCK.get(name, "other_or_measurement")),
            "is_active_d75d_parameter": name in ACTIVE_BGS_PARAMETERS,
            "d86_rank": d86.get((candidate, name), {}).get("d86_rank", ""),
            "d86_rhat": d86.get((candidate, name), {}).get("d86_rhat", ""),
            "d87_rhat": d87.get((candidate, name), {}).get("d87_rhat", ""),
            "d88_max_seen_rhat": d88.get((candidate, name), {}).get("d88_max_seen_rhat", ""),
            "d88_family_hits": d88.get((candidate, name), {}).get("d88_family_hits", ""),
            "d88_family_count": d88.get((candidate, name), {}).get("d88_family_count", ""),
            "d75d_status": p.get("d75d_status", ""),
            "d76_status": p.get("d76_status", ""),
            "d75d_mode_value": p.get("d75d_mode_value", ""),
            "source_prior_spec": p.get("source_prior_spec", ""),
            "prior_family": p.get("prior_family", d87.get((candidate, name), {}).get("d87_prior_family", "")),
            "prior_mean": p.get("prior_mean", d87.get((candidate, name), {}).get("d87_prior_mean", "")),
            "prior_sd": p.get("prior_sd", d87.get((candidate, name), {}).get("d87_prior_std", "")),
            "d75d_prior_z": p.get("d75d_prior_z", ""),
            "d87_lower_bound": d87.get((candidate, name), {}).get("d87_lower_bound", ""),
            "d87_upper_bound": d87.get((candidate, name), {}).get("d87_upper_bound", ""),
            "d87_proposal_sd": d87.get((candidate, name), {}).get("d87_proposal_sd", ""),
            "d87_cov_loadings": d87.get((candidate, name), {}).get("d87_cov_loadings", ""),
        }
        evidence_score = 0
        for field in ("d86_rhat", "d87_rhat", "d88_max_seen_rhat"):
            value = row.get(field)
            if isinstance(value, (float, int)) and value > 1.1:
                evidence_score += 1
        if isinstance(row.get("d88_family_count"), int) and row["d88_family_count"] >= 2:
            evidence_score += 1
        if isinstance(row.get("d75d_prior_z"), float) and abs(row["d75d_prior_z"]) >= 1.5:
            evidence_score += 1
        row["evidence_score"] = evidence_score
        rows.append(row)
    rows.sort(key=lambda r: (str(r["candidate_id"]), -int(r["evidence_score"]), str(r["parameter"])))
    return rows


def build_delta_table() -> list[dict[str, Any]]:
    d75_mod = D75 / "local_inputs/d75d_joint.mod"
    h2_mod = D86 / "local_inputs/d86053240f15_h2_mh4000.mod"
    h3_mod = D86 / "local_inputs/d86053240f15_h3_mh4000.mod"
    rows: list[dict[str, Any]] = []
    for name in ("lamb_cbl", "LEV", "theta", "pac", "phi_y", "phiss", "rho_lk", "rho_cbl", "mean_l"):
        rows.append({
            "item": name,
            "d75d": mod_assignment(d75_mod, name),
            "h2": mod_assignment(h2_mod, name),
            "h3": mod_assignment(h3_mod, name),
            "interpretation": "assignment_or_calibration",
        })
    for needle in ("NU_CBL", "(lamb_cbl+DYN_NU_CBL)*cbl", "n*DYN_N_Y", "omeg*DYN_OM", "LEV*DYN_N_Y"):
        rows.append({
            "item": needle,
            "d75d": " || ".join(line_contains(d75_mod, needle)[:5]),
            "h2": " || ".join(line_contains(h2_mod, needle)[:5]),
            "h3": " || ".join(line_contains(h3_mod, needle)[:5]),
            "interpretation": "model_equation_line_anchor",
        })
    rows.append({
        "item": "paper_zero_candidate_labels",
        "d75d": "fixed lamb_cbl=0.149 positive-anchor restricted candidate",
        "h2": "lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow retained",
        "h3": "lamb_cbl=0 and NU_CBL=0; lagged CBL cashflow removed",
        "interpretation": "branch_semantics",
    })
    return rows


def build_hypotheses(overlap_rows: list[dict[str, Any]], delta_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_block = Counter(row["block"] for row in overlap_rows if int(row.get("evidence_score") or 0) >= 2)
    top_blocks = "; ".join(f"{block}:{count}" for block, count in by_block.most_common(8))
    persistent = [
        row["parameter"]
        for row in overlap_rows
        if int(row.get("evidence_score") or 0) >= 3
    ]
    persistent_text = ", ".join(persistent[:20])
    d75_cov = covariance_condition(D75 / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat")
    h2_cov = covariance_condition(D86 / "local_inputs/d86053240f15_h2_mh4000_mode.mat")
    h3_cov = covariance_condition(D86 / "local_inputs/d86053240f15_h3_mh4000_mode.mat")
    rows = [
        {
            "node_id": "D89-HYP-01",
            "hypothesis": "H2/H3 paper-zero CBL construction creates a financial/policy/measurement weak-identification ridge not fixed by sampler choice.",
            "supporting_evidence": f"Persistent blocks: {top_blocks}; persistent parameters: {persistent_text}; H2/H3 set lamb_cbl=0 and NU_CBL=0 relative to D75-D fixed lamb_cbl=0.149.",
            "veto_or_limit": "Offender overlap is diagnostic, not posterior proof; D75-D itself still lacks full convergence.",
            "next_action": "Do a source/code CBL-zero algebra audit and compare D75-D versus H2/H3 mode/covariance eigendirections before new MCMC.",
            "status": "supported_for_no_runtime_repair_gate",
        },
        {
            "node_id": "D89-HYP-02",
            "hypothesis": "Changing sampler family is insufficient; D88 already falsifies the simple sampler-syntax/tail explanation.",
            "supporting_evidence": "RWMH Student, IMH Student, and normal four-block RWMH all produced finite Stage-B artifacts but failed raw and whitened gates; IMH had near-zero acceptance.",
            "veto_or_limit": "TaRB and slice are not fully exhausted, but are runtime-cost/asymmetry blocked rather than clean rescue paths.",
            "next_action": "Avoid blind longer sampler ladders; require source/model/prior hypothesis before any new runtime.",
            "status": "supported",
        },
        {
            "node_id": "D89-HYP-03",
            "hypothesis": "D75-D should remain the positive-anchor posterior protocol candidate unless a paper-zero repair is source-backed.",
            "supporting_evidence": f"D75-D covariance finite={d75_cov['finite']} cond={d75_cov['condition_positive']:.4g}; H2 cond={h2_cov['condition_positive']:.4g}; H3 cond={h3_cov['condition_positive']:.4g}; D75-D has accepted 45-row mapping and finite mechanics.",
            "veto_or_limit": "D75-D fixes lamb_cbl and is restricted, not final BGS truth.",
            "next_action": "If no source-backed H2/H3 repair emerges, return to restricted D75-D posterior protocol with explicit fixed/profiled lamb_cbl nonclaims.",
            "status": "recommended_fallback",
        },
    ]
    return rows


def write_node_card(result: dict[str, Any]) -> None:
    lines = [
        "# D89 Node 001: Source/Model Identification Audit",
        "",
        f"Verdict: `{result['verdict']}`.",
        "",
        "D89 joined D76/D86/D87/D88 evidence without running new posterior",
        "diagnostics. The point was to decide whether the D88 block is still a",
        "sampler problem or a model/prior/identification problem.",
        "",
        "## Key Evidence",
        "",
        "| item | result |",
        "| --- | --- |",
        f"| D88 sampler syntax | `{result['key_findings']['sampler_syntax']}` |",
        f"| Stage-B sampler rescue | `{result['key_findings']['stage_b_sampler_rescue']}` |",
        f"| persistent blocks | `{result['key_findings']['persistent_blocks']}` |",
        f"| D75-D role | `{result['key_findings']['d75d_role']}` |",
        "",
        "## Hypothesis Nodes",
        "",
        "| node | status | next action |",
        "| --- | --- | --- |",
    ]
    for row in result["hypothesis_rows"]:
        lines.append(f"| {row['node_id']} | {row['status']} | {row['next_action']} |")
    lines.extend([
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
    overlap_rows = build_overlap_table()
    delta_rows = build_delta_table()
    hypothesis_rows = build_hypotheses(overlap_rows, delta_rows)
    write_tsv(
        OVERLAP_TSV,
        overlap_rows,
        [
            "candidate_id", "parameter", "block", "evidence_score",
            "is_active_d75d_parameter", "d86_rank", "d86_rhat", "d87_rhat",
            "d88_max_seen_rhat", "d88_family_hits", "d88_family_count",
            "d75d_status", "d76_status", "d75d_mode_value",
            "source_prior_spec", "prior_family", "prior_mean", "prior_sd",
            "d75d_prior_z", "d87_lower_bound", "d87_upper_bound",
            "d87_proposal_sd", "d87_cov_loadings",
        ],
    )
    write_tsv(DELTA_TSV, delta_rows, ["item", "d75d", "h2", "h3", "interpretation"])
    write_tsv(
        HYPOTHESIS_TSV,
        hypothesis_rows,
        ["node_id", "hypothesis", "supporting_evidence", "veto_or_limit", "next_action", "status"],
    )
    block_counter = Counter(
        row["block"] for row in overlap_rows if int(row.get("evidence_score") or 0) >= 2
    )
    result = {
        "phase": "D89",
        "verdict": "D89_RETURN_TO_D75D_RESTRICTED_POSTERIOR_PROTOCOL_RECOMMENDED",
        "artifact_paths": {
            "overlap_tsv": rel(OVERLAP_TSV),
            "delta_tsv": rel(DELTA_TSV),
            "hypothesis_tsv": rel(HYPOTHESIS_TSV),
            "node_card": rel(NODE_CARD),
        },
        "key_findings": {
            "sampler_syntax": "repaired in D88; quoted manual posterior_sampler_options parses",
            "stage_b_sampler_rescue": "failed; all finite Stage-B branches violate raw and whitened gates",
            "persistent_blocks": "; ".join(f"{block}:{count}" for block, count in block_counter.most_common(8)),
            "d75d_role": "positive-anchor restricted candidate; finite/PD 45-row mapping with lamb_cbl fixed/profiled",
        },
        "covariance_conditions": {
            "d75d": covariance_condition(D75 / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"),
            "h2": covariance_condition(D86 / "local_inputs/d86053240f15_h2_mh4000_mode.mat"),
            "h3": covariance_condition(D86 / "local_inputs/d86053240f15_h3_mh4000_mode.mat"),
        },
        "overlap_rows": overlap_rows,
        "delta_rows": delta_rows,
        "hypothesis_rows": hypothesis_rows,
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
        "overlap_rows": len(overlap_rows),
        "top_blocks": result["key_findings"]["persistent_blocks"],
        "artifacts": result["artifact_paths"],
    }, indent=2))


if __name__ == "__main__":
    main()
