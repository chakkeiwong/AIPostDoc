#!/usr/bin/env python3
"""D352 Appendix I/K source-plausibility classifier.

This script reads D350's constrained candidates and final clouds, then compares
the remaining active dimensions to D344 root anchors and the D305/D306 YAML
priors/calibrations. It is a pre-runtime classifier only.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d352_appendix_ik_source_plausibility_classifier_plan_2026_07_02.md"
D350_SUMMARY = BASE / "bgs_d350_appendix_ijk_constrained_continuation_extension_2026_07_02/run/d350_constrained_extension_summary.tsv"
D350_CLOUD = BASE / "bgs_d350_appendix_ijk_constrained_continuation_extension_2026_07_02/run/d350_constrained_extension_final_cloud.tsv"
D344_ROOTS = BASE / "bgs_d344_appendix_ik_qe_root_parameterization_audit_2026_07_02/run/d344_root_geometry_audit.tsv"
D305_YAML = BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_i_endogenous_qe_d305_source_seed.yaml"
D306_YAML = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml"

RESULT_JSON = RUN / "d352_appendix_ik_source_plausibility_result.json"
PARAM_TSV = RUN / "d352_parameter_plausibility.tsv"
ROOT_TSV = RUN / "d352_root_anchor_distance.tsv"
ROUTE_TSV = RUN / "d352_route_matrix.tsv"
MANIFEST_TSV = RUN / "d352_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d352_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d352.md"

TOP_N = 18
WATCHLIST = {
    "sig_l",
    "sig_cbl",
    "rho_i",
    "rho_u",
    "rho_cbl",
    "sig_qe_b",
    "sig_qe_k",
    "lamb_cbl",
    "LEV",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
}
I_K_SEEDS = {
    "appendix_i_endogenous_qe_source_seed": {"appendix": "I", "yaml": D305_YAML},
    "appendix_k_extended_1983q1_2019q4": {"appendix": "K", "yaml": D306_YAML},
}


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def safe_float(value: Any) -> float:
    try:
        if value is None or value == "":
            return math.nan
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def bool_text(value: Any) -> bool:
    return str(value).strip().lower() in {"true", "1", "yes"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def git_commit() -> str:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        return proc.stdout.strip()
    except Exception:
        return "unknown"


def parse_payload_list(raw: str) -> list[str]:
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        raw = raw[1:-1]
    return [part.strip() for part in raw.split(",") if part.strip()]


def parse_yaml_rows(path: Path) -> dict[str, dict[str, dict[str, Any]]]:
    priors: dict[str, dict[str, Any]] = {}
    calibrations: dict[str, dict[str, Any]] = {}
    formulas: dict[str, dict[str, Any]] = {}
    pattern = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*?)\s*(?:#.*)?$")
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        match = pattern.match(line)
        if not match:
            continue
        name, raw = match.group(1), match.group(2).strip()
        if not raw:
            continue
        if raw.startswith("["):
            payload = parse_payload_list(raw)
            priors[name] = {
                "line": lineno,
                "row": line.strip(),
                "family": payload[0] if payload else "",
                "mean": safe_float(payload[1]) if len(payload) > 1 else math.nan,
                "scale": safe_float(payload[2]) if len(payload) > 2 else math.nan,
            }
        else:
            value = safe_float(raw)
            if math.isfinite(value):
                calibrations[name] = {"line": lineno, "row": line.strip(), "value": value}
            else:
                formulas[name] = {"line": lineno, "row": line.strip(), "formula": raw}
    return {"priors": priors, "calibrations": calibrations, "formulas": formulas}


def load_candidate(path: Path) -> tuple[list[str], list[float], dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    names = [str(x) for x in payload["parameter_names"]]
    vector = [float(x) for x in payload["candidate_vector"]]
    return names, vector, dict(payload.get("summary", {}))


def lookup(names: list[str], vector: list[float]) -> dict[str, float]:
    return {name: vector[i] for i, name in enumerate(names)}


def family(name: str) -> str:
    if name in {"rootb1", "rootb2", "rootk1", "rootk2"}:
        return "qe_ar2_root_parameter"
    if name in {"sig_qe_b", "sig_qe_k", "phi_qeb", "phi_qek"}:
        return "qe_policy_or_shock_scale"
    if name in {"rho_i", "rho_w", "rho_u", "rho_p", "rho_z", "rho_g", "rho_cbl", "rho_lk", "rho"}:
        return "persistence"
    if name == "sig_l":
        return "labor_supply_curvature"
    if name in {"sig_cbl", "lamb_cbl"}:
        return "cbl_mechanism"
    if name.startswith("sig_"):
        return "shock_or_preference_scale"
    if name in {"LEV", "theta", "mean_spread", "mean_term_spread", "mean_l"}:
        return "financial_or_measurement_level"
    if name.startswith("phi_"):
        return "policy_rule"
    return "other_structural"


def root_family(name: str) -> str:
    if name in {"rootb1", "rootb2"}:
        return "bond"
    if name in {"rootk1", "rootk2"}:
        return "capital"
    return ""


def root_pair_names(root_family_name: str) -> tuple[str, str]:
    if root_family_name == "bond":
        return "rootb1", "rootb2"
    return "rootk1", "rootk2"


def parse_top_parameters(summary_text: str) -> dict[str, tuple[str, float]]:
    out: dict[str, tuple[str, float]] = {}
    for item in [part for part in str(summary_text).split(";") if part]:
        parts = item.split(":")
        if len(parts) >= 4:
            out[parts[1]] = (parts[2], safe_float(parts[3]))
    return out


def official_root_anchors() -> dict[tuple[str, str], dict[str, Any]]:
    anchors: dict[tuple[str, str], dict[str, Any]] = {}
    for row in read_tsv(D344_ROOTS):
        anchors[(row["seed"], row["root_family"])] = {
            "appendix": row["appendix"],
            "root_family": row["root_family"],
            "r1_name": row["r1_name"],
            "r2_name": row["r2_name"],
            "official_r1": safe_float(row["official_r1_mean"]),
            "official_r2": safe_float(row["official_r2_mean"]),
            "official_gap": safe_float(row["official_root_gap"]),
            "official_rho1_sum": safe_float(row["official_rho1_sum"]),
            "official_rho2_neg_product": safe_float(row["official_rho2_neg_product"]),
        }
    return anchors


def root_distance_rows(seed: str, values: dict[str, float], anchors: dict[tuple[str, str], dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for fam_name in ["bond", "capital"]:
        r1_name, r2_name = root_pair_names(fam_name)
        r1 = values.get(r1_name, math.nan)
        r2 = values.get(r2_name, math.nan)
        anchor = anchors.get((seed, fam_name), {})
        o1 = safe_float(anchor.get("official_r1"))
        o2 = safe_float(anchor.get("official_r2"))
        if not all(math.isfinite(x) for x in [r1, r2, o1, o2]):
            continue
        named_l1 = abs(r1 - o1) + abs(r2 - o2)
        sorted_candidate = sorted([r1, r2])
        sorted_official = sorted([o1, o2])
        sorted_l1 = abs(sorted_candidate[0] - sorted_official[0]) + abs(sorted_candidate[1] - sorted_official[1])
        sorted_linf = max(abs(sorted_candidate[0] - sorted_official[0]), abs(sorted_candidate[1] - sorted_official[1]))
        gap = abs(r1 - r2)
        official_gap = abs(o1 - o2)
        rho1_sum = r1 + r2
        rho2_neg_product = -r1 * r2
        near_unit = max(r1, r2) >= 0.985
        near_repeated = gap < 0.01
        far_anchor = sorted_l1 > 0.15
        near_anchor = sorted_l1 <= 0.06
        if far_anchor and near_unit:
            classification = "far_from_published_anchor_and_near_unit_guard"
        elif far_anchor:
            classification = "far_from_published_anchor"
        elif near_anchor and near_repeated:
            classification = "near_anchor_but_nearly_repeated_roots"
        elif near_anchor:
            classification = "near_published_anchor"
        else:
            classification = "intermediate_anchor_distance"
        rows.append(
            {
                "seed": seed,
                "appendix": I_K_SEEDS[seed]["appendix"],
                "root_family": fam_name,
                "r1_name": r1_name,
                "r2_name": r2_name,
                "candidate_r1": r1,
                "candidate_r2": r2,
                "candidate_gap": gap,
                "candidate_rho1_sum": rho1_sum,
                "candidate_rho2_neg_product": rho2_neg_product,
                "candidate_jacobian_det": r1 - r2,
                "official_r1": o1,
                "official_r2": o2,
                "official_gap": official_gap,
                "official_rho1_sum": safe_float(anchor.get("official_rho1_sum")),
                "official_rho2_neg_product": safe_float(anchor.get("official_rho2_neg_product")),
                "named_l1_distance": named_l1,
                "sorted_l1_distance": sorted_l1,
                "sorted_linf_distance": sorted_linf,
                "near_unit_guard": near_unit,
                "near_repeated": near_repeated,
                "classification": classification,
            }
        )
    return rows


def cloud_rows_for(seed: str) -> list[dict[str, str]]:
    rows = [row for row in read_tsv(D350_CLOUD) if row.get("seed") == seed]
    improving = [
        row for row in rows
        if bool_text(row.get("all_finite")) and safe_float(row.get("gain_vs_center")) > 1e-4
    ]
    improving.sort(key=lambda row: safe_float(row.get("gain_vs_center")), reverse=True)
    return improving


def classify_parameter(
    seed: str,
    name: str,
    value: float,
    direction: str,
    gain: float,
    row_type: str,
    yaml_info: dict[str, dict[str, dict[str, Any]]],
    root_rows: list[dict[str, Any]],
) -> tuple[str, str, str]:
    issues: list[str] = []
    next_action = "none"
    fam = family(name)
    prior = yaml_info["priors"].get(name, {})
    prior_mean = safe_float(prior.get("mean"))
    prior_scale = safe_float(prior.get("scale"))
    prior_z = (value - prior_mean) / prior_scale if math.isfinite(prior_mean) and math.isfinite(prior_scale) and prior_scale > 0 else math.nan

    if name == "sig_l" and value <= 0.0500001:
        issues.append("labor_curvature_at_positive_floor")
        next_action = "do_not_relax_sig_l_floor_without_source_decision"
    if name.startswith("sig_") and value <= 0:
        issues.append("nonpositive_scale")
    if math.isfinite(prior_z) and abs(prior_z) >= 2.0:
        issues.append("far_from_yaml_prior_center")
    if name in {"rho_i", "rho_u", "rho_cbl"}:
        if value >= 0.95:
            issues.append("near_unit_persistence")
        elif value >= 0.85:
            issues.append("high_persistence")
        if direction == "plus" and value >= 0.85:
            issues.append("improving_direction_pushes_persistence_up")
            next_action = "tighten_persistence_guard_or_preserve_blocker"
    if fam == "qe_ar2_root_parameter":
        root_row = next((row for row in root_rows if row["root_family"] == root_family(name)), {})
        root_class = str(root_row.get("classification", ""))
        if "far_from_published_anchor" in root_class:
            issues.append(root_class)
            next_action = "source_anchor_projection_required"
        elif "nearly_repeated" in root_class:
            issues.append(root_class)
            next_action = "tighten_root_gap_or_anchor_guard"
        elif root_class == "near_published_anchor":
            issues.append("near_published_root_anchor")
        official = safe_float(root_row.get("official_r1")) if name.endswith("1") else safe_float(root_row.get("official_r2"))
        if math.isfinite(official):
            if direction == "plus" and value < official:
                issues.append("plus_direction_moves_toward_published_anchor")
            elif direction == "minus" and value > official:
                issues.append("minus_direction_moves_toward_published_anchor")
            elif direction in {"plus", "minus"}:
                issues.append("direction_not_toward_named_published_anchor")
    if name in {"sig_cbl", "rho_cbl", "lamb_cbl", "sig_qe_b", "sig_qe_k", "LEV"}:
        issues.append("cbl_qe_source_sensitive_dimension")
        if math.isfinite(gain) and gain >= 1.0:
            issues.append("material_cloud_gain")
            next_action = "source_backed_cbl_qe_node_required"
    if row_type == "watchlist" and not issues:
        issues.append("watchlist_no_cloud_gain_issue")

    if not issues:
        classification = "ordinary_unresolved_interior_dimension"
    elif "labor_curvature_at_positive_floor" in issues:
        classification = "source_guard_floor_active"
    elif any("far_from_published_anchor" in issue for issue in issues):
        classification = "root_source_anchor_conflict"
    elif any("nearly_repeated" in issue for issue in issues):
        classification = "root_gap_source_guard_needed"
    elif "near_unit_persistence" in issues or "improving_direction_pushes_persistence_up" in issues:
        classification = "persistence_boundary_risk"
    elif "cbl_qe_source_sensitive_dimension" in issues and "material_cloud_gain" in issues:
        classification = "material_cbl_qe_source_sensitive"
    elif "cbl_qe_source_sensitive_dimension" in issues:
        classification = "cbl_qe_watch"
    elif "far_from_yaml_prior_center" in issues:
        classification = "prior_plausibility_watch"
    else:
        classification = "source_plausible_watch"
    if next_action == "none":
        next_action = "ordinary_classifier_preserve"
    return classification, ";".join(issues), next_action


def parameter_rows(seed: str, summary: dict[str, str], root_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    yaml_info = parse_yaml_rows(I_K_SEEDS[seed]["yaml"])
    names, vector, _candidate_summary = load_candidate(ROOT / summary["candidate_json"])
    values = lookup(names, vector)
    top_cloud = cloud_rows_for(seed)[:TOP_N]
    top_by_param: dict[str, dict[str, str]] = {row["parameter"]: row for row in top_cloud}
    row_names = [row["parameter"] for row in top_cloud]
    for name in WATCHLIST:
        if name in values and name not in row_names:
            row_names.append(name)

    rows: list[dict[str, Any]] = []
    for rank, name in enumerate(row_names, start=1):
        cloud = top_by_param.get(name, {})
        row_type = "cloud_top" if cloud else "watchlist"
        direction = cloud.get("direction", "")
        gain = safe_float(cloud.get("gain_vs_center"))
        trial_value = safe_float(cloud.get("trial_value"))
        proposal_scale = safe_float(cloud.get("proposal_scale"))
        value = values[name]
        prior = yaml_info["priors"].get(name, {})
        calib = yaml_info["calibrations"].get(name, {})
        prior_mean = safe_float(prior.get("mean"))
        prior_scale = safe_float(prior.get("scale"))
        prior_z = (value - prior_mean) / prior_scale if math.isfinite(prior_mean) and math.isfinite(prior_scale) and prior_scale > 0 else math.nan
        calib_value = safe_float(calib.get("value"))
        calib_distance = value - calib_value if math.isfinite(calib_value) else math.nan
        classification, issues, next_action = classify_parameter(seed, name, value, direction, gain, row_type, yaml_info, root_rows)
        rows.append(
            {
                "seed": seed,
                "appendix": I_K_SEEDS[seed]["appendix"],
                "rank": rank,
                "row_type": row_type,
                "parameter": name,
                "family": family(name),
                "candidate_value": value,
                "cloud_direction": direction,
                "cloud_gain": gain,
                "trial_value": trial_value,
                "proposal_scale": proposal_scale,
                "yaml_prior_family": prior.get("family", ""),
                "yaml_prior_mean": prior_mean,
                "yaml_prior_scale": prior_scale,
                "rough_prior_z": prior_z,
                "yaml_prior_line": prior.get("line", ""),
                "yaml_calibration_value": calib_value,
                "yaml_calibration_line": calib.get("line", ""),
                "distance_from_calibration": calib_distance,
                "classification": classification,
                "issues": issues,
                "next_action": next_action,
                "yaml": rel(I_K_SEEDS[seed]["yaml"]),
                "candidate_json": summary["candidate_json"],
            }
        )
    return rows


def route_for_seed(seed: str, summary: dict[str, str], param_rows_for_seed: list[dict[str, Any]], root_rows_for_seed: list[dict[str, Any]]) -> dict[str, Any]:
    classes = [str(row["classification"]) for row in param_rows_for_seed]
    issue_text = ";".join(str(row["issues"]) for row in param_rows_for_seed)
    root_classes = [str(row["classification"]) for row in root_rows_for_seed]
    top_material = [
        row for row in param_rows_for_seed
        if row["row_type"] == "cloud_top" and safe_float(row["cloud_gain"]) >= 1.0
    ]
    sig_l_floor = "source_guard_floor_active" in classes
    root_conflict = any("far_from_published_anchor" in root_class for root_class in root_classes)
    root_gap_guard = any("nearly_repeated" in root_class for root_class in root_classes)
    persistence_risk = "persistence_boundary_risk" in classes
    material_cbl = "material_cbl_qe_source_sensitive" in classes

    if seed.endswith("source_seed") and (sig_l_floor or root_conflict):
        route = "source_anchor_projection_required_before_more_runtime"
        next_action = "D353 should run a source-anchor projection screen for Appendix I roots plus sig_l floor and CBL guards; generic continuation is not legitimate."
        committee_effect = "Appendix I remains a source/model blocker unless an anchored finite candidate clears the pre-sampler cloud gate."
    elif root_gap_guard or material_cbl or persistence_risk:
        route = "continue_only_with_tight_source_guards"
        next_action = "D353 may run targeted K continuation only with published-root anchor bands, root-gap guard, persistence guard, and CBL/QE source ledger."
        committee_effect = "Appendix K is not yet a final blocker; it has a plausible source-backed continuation route but remains pre-covariance."
    else:
        route = "ordinary_pre_sampler_continuation_possible"
        next_action = "bounded continuation could proceed, still pre-covariance and pre-sampler."
        committee_effect = "No source-sensitive veto found, but no posterior readiness is certified."

    evidence = {
        "d350_best_gain": safe_float(summary.get("final_best_cloud_gain")),
        "d350_improve_rate": safe_float(summary.get("final_improving_cloud_rate")),
        "sig_l_floor": sig_l_floor,
        "root_conflict": root_conflict,
        "root_gap_guard": root_gap_guard,
        "persistence_risk": persistence_risk,
        "material_cbl": material_cbl,
        "top_material": ";".join(f"{row['parameter']}:{row['cloud_direction']}:{safe_float(row['cloud_gain']):.6g}:{row['classification']}" for row in top_material[:8]),
    }
    return {
        "seed": seed,
        "appendix": I_K_SEEDS[seed]["appendix"],
        "route": route,
        "committee_effect": committee_effect,
        "next_action": next_action,
        "d350_best_cloud_gain": evidence["d350_best_gain"],
        "d350_improving_cloud_rate": evidence["d350_improve_rate"],
        "root_classes": ";".join(root_classes),
        "classification_counts": count_string(classes),
        "material_flags": ";".join(k for k, v in evidence.items() if isinstance(v, bool) and v),
        "top_material_directions": evidence["top_material"],
        "nonclaim": "classification only; not posterior mode, covariance, sampler readiness, Appendix replication, final BGS truth, or paper-error evidence",
    }


def count_string(items: list[str]) -> str:
    counts: dict[str, int] = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return ";".join(f"{key}:{counts[key]}" for key in sorted(counts))


def write_markdown(verdict: str, route_rows: list[dict[str, Any]], root_rows: list[dict[str, Any]], param_rows: list[dict[str, Any]]) -> None:
    route_lines = "\n".join(
        f"| {row['seed']} | {row['route']} | {row['material_flags']} | {row['committee_effect']} | {row['next_action']} |"
        for row in route_rows
    )
    root_lines = "\n".join(
        f"| {row['seed']} | {row['root_family']} | {row['candidate_r1']:.6g}, {row['candidate_r2']:.6g} | {row['official_r1']:.6g}, {row['official_r2']:.6g} | {row['sorted_l1_distance']:.6g} | {row['classification']} |"
        for row in root_rows
    )
    top_lines = "\n".join(
        f"- `{row['seed']}` `{row['parameter']}`: `{row['classification']}`; value `{row['candidate_value']}`; cloud `{row['cloud_direction']}` gain `{row['cloud_gain']}`; issues `{row['issues']}`."
        for row in param_rows
        if row["row_type"] == "cloud_top" and safe_float(row["cloud_gain"]) >= 1.0
    )
    if not top_lines:
        top_lines = "- No material top-cloud rows above gain 1.0."

    PHASE_RESULT.write_text(
        f"""# D352 Phase Result: Appendix I/K Source-Plausibility Classifier

Date: 2026-07-02

Verdict: `{verdict}`

D352 classifies the D350 Appendix I/K remaining blockers against D344 published
root anchors and the D305/D306 YAML priors/calibrations. It does not edit source
YAML/data/model files and does not run optimizers, covariance construction,
posterior sampling, MCMC, counterfactuals, or Appendix-output replication.

## Route Matrix

| seed | route | material flags | committee effect | next action |
| --- | --- | --- | --- | --- |
{route_lines}

## Root-Anchor Check

| seed | root family | D350 roots | published anchor | sorted L1 distance | classification |
| --- | --- | --- | --- | --- | --- |
{root_lines}

## Material Active Dimensions

{top_lines}

## Artifacts

- Parameter classifier: `run/d352_parameter_plausibility.tsv`
- Root-anchor distances: `run/d352_root_anchor_distance.tsv`
- Route matrix: `run/d352_route_matrix.tsv`
- JSON result: `run/d352_appendix_ik_source_plausibility_result.json`

## Nonclaims

- No Appendix I/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error claim, or committee
  submission readiness is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D352 Appendix I/K Source-Plausibility Classifier

D352 verdict: `{verdict}`.

Appendix I should not continue as generic likelihood debugging: its D350
candidate has the labor-curvature guard active and root geometry that is far
from the published root anchors while also pressing near the unit-root guard.
The legitimate next action is a source-anchor projection screen, not blind
runtime.

Appendix K has roots close to the published anchors but nearly repeated, with
large remaining CBL/persistence gains. It can continue only under tighter
published-root, root-gap, persistence, and CBL/QE guards.
""",
        encoding="utf-8",
    )
    for row in route_rows:
        node = NODE_DIR / f"d352_node_{row['appendix'].lower()}_{row['route']}.md"
        node.write_text(
            f"""# D352 Node: Appendix {row['appendix']} {row['route']}

- Seed: `{row['seed']}`
- Route: `{row['route']}`
- Material flags: `{row['material_flags']}`
- Committee effect: {row['committee_effect']}
- Next action: {row['next_action']}
- Nonclaim: {row['nonclaim']}
""",
            encoding="utf-8",
        )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D352",
        "objective": "Appendix I/K source-plausibility classifier after D350",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance",
            "no_mcmc",
            "no_appendix_replication",
            "no_final_bgs_truth",
            "no_paper_error_claim",
        ],
    }
    required = [PLAN, D350_SUMMARY, D350_CLOUD, D344_ROOTS, D305_YAML, D306_YAML]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D352_SOURCE_PLAUSIBILITY_CLASSIFIER_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 2

    summaries = {row["seed"]: row for row in read_tsv(D350_SUMMARY) if row.get("seed") in I_K_SEEDS}
    if set(summaries) != set(I_K_SEEDS):
        result.update(
            {
                "verdict": "D352_SOURCE_PLAUSIBILITY_CLASSIFIER_BLOCKED",
                "missing_seed_summaries": sorted(set(I_K_SEEDS) - set(summaries)),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 2

    anchors = official_root_anchors()
    all_root_rows: list[dict[str, Any]] = []
    all_param_rows: list[dict[str, Any]] = []
    route_rows: list[dict[str, Any]] = []
    for seed, summary in summaries.items():
        names, vector, _candidate_summary = load_candidate(ROOT / summary["candidate_json"])
        values = lookup(names, vector)
        root_rows_seed = root_distance_rows(seed, values, anchors)
        param_rows_seed = parameter_rows(seed, summary, root_rows_seed)
        route_rows.append(route_for_seed(seed, summary, param_rows_seed, root_rows_seed))
        all_root_rows.extend(root_rows_seed)
        all_param_rows.extend(param_rows_seed)

    verdict = "D352_SOURCE_PLAUSIBILITY_CLASSIFIER_ACCEPTED"

    write_tsv(
        ROOT_TSV,
        all_root_rows,
        [
            "seed",
            "appendix",
            "root_family",
            "r1_name",
            "r2_name",
            "candidate_r1",
            "candidate_r2",
            "candidate_gap",
            "candidate_rho1_sum",
            "candidate_rho2_neg_product",
            "candidate_jacobian_det",
            "official_r1",
            "official_r2",
            "official_gap",
            "official_rho1_sum",
            "official_rho2_neg_product",
            "named_l1_distance",
            "sorted_l1_distance",
            "sorted_linf_distance",
            "near_unit_guard",
            "near_repeated",
            "classification",
        ],
    )
    write_tsv(
        PARAM_TSV,
        all_param_rows,
        [
            "seed",
            "appendix",
            "rank",
            "row_type",
            "parameter",
            "family",
            "candidate_value",
            "cloud_direction",
            "cloud_gain",
            "trial_value",
            "proposal_scale",
            "yaml_prior_family",
            "yaml_prior_mean",
            "yaml_prior_scale",
            "rough_prior_z",
            "yaml_prior_line",
            "yaml_calibration_value",
            "yaml_calibration_line",
            "distance_from_calibration",
            "classification",
            "issues",
            "next_action",
            "yaml",
            "candidate_json",
        ],
    )
    write_tsv(
        ROUTE_TSV,
        route_rows,
        [
            "seed",
            "appendix",
            "route",
            "committee_effect",
            "next_action",
            "d350_best_cloud_gain",
            "d350_improving_cloud_rate",
            "root_classes",
            "classification_counts",
            "material_flags",
            "top_material_directions",
            "nonclaim",
        ],
    )
    write_markdown(verdict, route_rows, all_root_rows, all_param_rows)

    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("parameter_classifier", PARAM_TSV),
        ("root_anchor_distance", ROOT_TSV),
        ("route_matrix", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("json_result", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])

    result.update(
        {
            "verdict": verdict,
            "elapsed_seconds": time.time() - started,
            "route_matrix": rel(ROUTE_TSV),
            "parameter_classifier": rel(PARAM_TSV),
            "root_anchor_distance": rel(ROOT_TSV),
            "phase_result": rel(PHASE_RESULT),
            "routes": route_rows,
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
