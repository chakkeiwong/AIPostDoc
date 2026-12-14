#!/usr/bin/env python3
"""D100 deterministic QE bond-root / measurement-contract audit."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import statistics
import subprocess
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
MODEL = FOUNDATION / "08_foundation_model"

SOURCE_YAML = FOUNDATION / "03_code_and_replication_sources/bgs_rnk_exo.yaml"
D90_MOD = MODEL / "bgs_d90_d75d_restricted_posterior_protocol_2026_06_25/local_inputs/d900320_b1grid1_d75d_j0p1.mod"
D90_TRANSFORM = MODEL / "bgs_d90_d75d_restricted_posterior_protocol_2026_06_25/run/d90_b2_transform_rhat_diagnostics.tsv"
D94_WATCHED = MODEL / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26/run/d94_watched_parameter_summary.tsv"
D94_DATA = MODEL / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26/local_inputs/BGS_est_data_d94_copy.csv"
D96_BOUNDARY = MODEL / "bgs_d96_exact_author_transform_parity_and_boundary_geometry_audit_2026_06_26/run/d96_boundary_geometry_summary.tsv"
D97_NODES = MODEL / "bgs_d97_source_model_measurement_contract_financial_qe_ridge_2026_06_26/run/d97_repair_hypothesis_nodes.tsv"
D99_RESULT = MODEL / "bgs_d99_loan_quality_10x_scale_sensitivity_and_rholk_siglk_geometry_preflight_2026_06_26/run/d99_loan_quality_10x_scale_sensitivity_and_rholk_siglk_geometry_preflight_result.json"

RESULT_JSON = RUN / "d100_qe_bond_root_measurement_audit_result.json"
SOURCE_AUDIT = RUN / "d100_source_artifact_audit.tsv"
ANCHORS = RUN / "d100_source_bridge_anchor_matrix.tsv"
GEOMETRY = RUN / "d100_root_transform_geometry.tsv"
MEASUREMENT = RUN / "d100_cb_bonds_measurement_contract.tsv"
REPAIR_NODES = RUN / "d100_repair_hypothesis_nodes.tsv"
NODE_CARD = NODE_CARDS / "d100_node_001_qe_bond_root_measurement_audit.md"

WATCH_TERMS = [
    "rootb1",
    "rootb2",
    "rho_qe_b1",
    "rho_qe_b2",
    "eps_qe_b_GDP",
    "eps_qe_b",
    "CB_Bonds_10Y",
    "sig_qe_b",
    "e_qe_b",
    "phi_qeb",
]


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


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("source_yaml", SOURCE_YAML),
        ("d90_dynare_bridge", D90_MOD),
        ("d90_transform_rhat_diagnostics", D90_TRANSFORM),
        ("d94_watched_parameter_summary", D94_WATCHED),
        ("d94_data", D94_DATA),
        ("d96_boundary_geometry_summary", D96_BOUNDARY),
        ("d97_repair_hypothesis_nodes", D97_NODES),
        ("d99_result", D99_RESULT),
    ]
    rows: list[dict[str, Any]] = []
    for role, path in artifacts:
        rows.append({
            "role": role,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
        })
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


def line_anchors(path: Path, source_label: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
        compact = line.replace(" ", "")
        matched = [term for term in WATCH_TERMS if term in line or term.replace(" ", "") in compact]
        if not matched:
            continue
        role = "other"
        if "rho_qe_b1" in line and "rootb1" in line and "rootb2" in line:
            role = "root_to_ar1_transform"
        elif "rho_qe_b2" in line and "rootb1" in line and "rootb2" in line:
            role = "root_to_ar2_transform"
        elif "eps_qe_b_GDP" in line and "rho_qe_b1" in line and "rho_qe_b2" in line:
            role = "qe_bond_ar2_process"
        elif "CB_Bonds_10Y" in line and "eps_qe_b_GDP" in line:
            role = "cb_bonds_measurement"
        elif "rootb" in line and ("beta" in line or re.search(r":\s*[-+0-9.eE]+", line)):
            role = "root_calibration_or_prior"
        elif "stderr" in line or "var CB_Bonds_10Y" in line:
            role = "measurement_or_shock_stderr"
        rows.append({
            "source": source_label,
            "line": line_no,
            "role": role,
            "matched_terms": ",".join(matched),
            "text": line.strip(),
        })
    return rows


def parse_yaml_scalar(name: str) -> float | None:
    pattern = re.compile(rf"^\s*{re.escape(name)}\s*:\s*([-+0-9.eE]+)")
    for line in SOURCE_YAML.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.search(line)
        if match:
            return float(match.group(1))
    return None


def parse_mod_scalar(name: str) -> float | None:
    pattern = re.compile(rf"^\s*{re.escape(name)}\s*=\s*([-+0-9.eE]+)\s*;")
    for line in D90_MOD.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.search(line)
        if match:
            return float(match.group(1))
    return None


def parse_mod_measurement_stderr(var_name: str) -> float | None:
    lines = D90_MOD.read_text(encoding="utf-8", errors="replace").splitlines()
    for i, line in enumerate(lines):
        if re.match(rf"\s*var\s+{re.escape(var_name)}\s*;", line):
            for next_line in lines[i + 1 : i + 5]:
                match = re.match(r"\s*stderr\s+([-+0-9.eE]+)\s*;", next_line)
                if match:
                    return float(match.group(1))
    return None


def data_stats(column: str) -> dict[str, Any]:
    values: list[float] = []
    with D94_DATA.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            value = row.get(column, "")
            if value:
                values.append(float(value))
    if not values:
        return {"count": 0}
    return {
        "count": len(values),
        "mean": statistics.fmean(values),
        "sd": statistics.stdev(values) if len(values) > 1 else 0.0,
        "min": min(values),
        "max": max(values),
    }


def watched(name: str) -> dict[str, float]:
    for row in read_tsv(D94_WATCHED):
        if row.get("parameter") == name:
            return {
                "raw_mean": float(row["raw_mean"]),
                "raw_sd": float(row["raw_sd"]),
                "raw_min": float(row["raw_min"]),
                "raw_max": float(row["raw_max"]),
                "smoke_split_rhat": float(row["smoke_split_rhat"]),
            }
    return {}


def boundary(name: str) -> dict[str, float]:
    for row in read_tsv(D96_BOUNDARY):
        if row.get("parameter") == name:
            return {
                "fraction_above_0p95": float(row["fraction_above_0p95"]),
                "fraction_above_0p98": float(row["fraction_above_0p98"]),
                "fraction_above_0p99": float(row["fraction_above_0p99"]),
                "distance_to_upper_mean": float(row["distance_to_upper_mean"]),
            }
    return {}


def d90_row(quantity: str) -> dict[str, float]:
    for row in read_tsv(D90_TRANSFORM):
        if row.get("quantity") == quantity:
            return {
                "split_rhat": float(row["split_rhat"]),
                "ess": float(row["ess"]),
                "mean": float(row["mean"]),
                "sd": float(row["sd"]),
                "min": float(row["min"]),
                "max": float(row["max"]),
            }
    return {}


def coeffs(root1: float, root2: float) -> dict[str, Any]:
    rho1 = root1 + root2
    rho2 = -root1 * root2
    gap = 1.0 - rho1 - rho2
    roots = sorted([root1, root2])
    return {
        "rootb1": root1,
        "rootb2": root2,
        "root_low": roots[0],
        "root_high": roots[1],
        "rho_qe_b1": rho1,
        "rho_qe_b2": rho2,
        "unit_root_gap_1_minus_rho1_minus_rho2": gap,
        "same_as_product_gap": (1.0 - root1) * (1.0 - root2),
        "both_roots_inside_unit_interval": 0.0 < root1 < 1.0 and 0.0 < root2 < 1.0,
        "root_label_order_rootb1_ge_rootb2": root1 >= root2,
        "root_label_gap_abs": abs(root1 - root2),
    }


def build_geometry_rows() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    source_r1 = parse_yaml_scalar("rootb1")
    source_r2 = parse_yaml_scalar("rootb2")
    mod_r1 = parse_mod_scalar("rootb1")
    mod_r2 = parse_mod_scalar("rootb2")
    rootb1 = watched("rootb1")
    rootb2 = watched("rootb2")
    b1 = boundary("rootb1")
    d90_primitive_1 = d90_row("rootb1")
    d90_primitive_2 = d90_row("rootb2")
    d90_rho1 = d90_row("rho_qe_b1=rootb1+rootb2")
    d90_rho2 = d90_row("rho_qe_b2=-rootb1*rootb2")
    d90_sorted_low = d90_row("rootb_sorted_low")
    d90_sorted_high = d90_row("rootb_sorted_high")

    rows: list[dict[str, Any]] = []
    for label, r1, r2, evidence in [
        ("source_yaml_calibration", source_r1, source_r2, "official source calibration"),
        ("d90_dynare_bridge_calibration", mod_r1, mod_r2, "D90 bridge calibration"),
        (
            "d94_transformed_dime_mean",
            rootb1.get("raw_mean"),
            rootb2.get("raw_mean"),
            "D94 bounded transformed-DIME smoke means; not posterior validity",
        ),
    ]:
        if r1 is None or r2 is None:
            continue
        row = {"coordinate_set": label, "evidence": evidence, **coeffs(float(r1), float(r2))}
        rows.append(row)

    diagnostic_rows = [
        {
            "coordinate_set": "d90_primitive_rootb1",
            "evidence": "D90 primitive-coordinate R-hat diagnostic",
            "split_rhat": d90_primitive_1.get("split_rhat", math.nan),
            "ess": d90_primitive_1.get("ess", math.nan),
            "mean": d90_primitive_1.get("mean", math.nan),
            "min": d90_primitive_1.get("min", math.nan),
            "max": d90_primitive_1.get("max", math.nan),
        },
        {
            "coordinate_set": "d90_primitive_rootb2",
            "evidence": "D90 primitive-coordinate R-hat diagnostic",
            "split_rhat": d90_primitive_2.get("split_rhat", math.nan),
            "ess": d90_primitive_2.get("ess", math.nan),
            "mean": d90_primitive_2.get("mean", math.nan),
            "min": d90_primitive_2.get("min", math.nan),
            "max": d90_primitive_2.get("max", math.nan),
        },
        {
            "coordinate_set": "d90_source_transform_rho_qe_b1",
            "evidence": "D90 source-transform-coordinate R-hat diagnostic",
            "split_rhat": d90_rho1.get("split_rhat", math.nan),
            "ess": d90_rho1.get("ess", math.nan),
            "mean": d90_rho1.get("mean", math.nan),
            "min": d90_rho1.get("min", math.nan),
            "max": d90_rho1.get("max", math.nan),
        },
        {
            "coordinate_set": "d90_source_transform_rho_qe_b2",
            "evidence": "D90 source-transform-coordinate R-hat diagnostic",
            "split_rhat": d90_rho2.get("split_rhat", math.nan),
            "ess": d90_rho2.get("ess", math.nan),
            "mean": d90_rho2.get("mean", math.nan),
            "min": d90_rho2.get("min", math.nan),
            "max": d90_rho2.get("max", math.nan),
        },
        {
            "coordinate_set": "d90_sorted_root_low",
            "evidence": "D90 sorted-root-coordinate R-hat diagnostic",
            "split_rhat": d90_sorted_low.get("split_rhat", math.nan),
            "ess": d90_sorted_low.get("ess", math.nan),
            "mean": d90_sorted_low.get("mean", math.nan),
            "min": d90_sorted_low.get("min", math.nan),
            "max": d90_sorted_low.get("max", math.nan),
        },
        {
            "coordinate_set": "d90_sorted_root_high",
            "evidence": "D90 sorted-root-coordinate R-hat diagnostic",
            "split_rhat": d90_sorted_high.get("split_rhat", math.nan),
            "ess": d90_sorted_high.get("ess", math.nan),
            "mean": d90_sorted_high.get("mean", math.nan),
            "min": d90_sorted_high.get("min", math.nan),
            "max": d90_sorted_high.get("max", math.nan),
        },
        {
            "coordinate_set": "d94_rootb1_boundary",
            "evidence": "D96 boundary audit on D94 transformed-DIME artifact",
            "split_rhat": rootb1.get("smoke_split_rhat", math.nan),
            "mean": rootb1.get("raw_mean", math.nan),
            "min": rootb1.get("raw_min", math.nan),
            "max": rootb1.get("raw_max", math.nan),
            "fraction_above_0p98": b1.get("fraction_above_0p98", math.nan),
            "fraction_above_0p99": b1.get("fraction_above_0p99", math.nan),
        },
        {
            "coordinate_set": "d94_rootb2_boundary",
            "evidence": "D94 watched parameter summary",
            "split_rhat": rootb2.get("smoke_split_rhat", math.nan),
            "mean": rootb2.get("raw_mean", math.nan),
            "min": rootb2.get("raw_min", math.nan),
            "max": rootb2.get("raw_max", math.nan),
        },
    ]
    rows.extend(diagnostic_rows)

    primitive_worst = max(d90_primitive_1.get("split_rhat", math.nan), d90_primitive_2.get("split_rhat", math.nan))
    transform_worst = max(d90_rho1.get("split_rhat", math.nan), d90_rho2.get("split_rhat", math.nan))
    sorted_worst = max(d90_sorted_low.get("split_rhat", math.nan), d90_sorted_high.get("split_rhat", math.nan))
    summary = {
        "source_rootb1": source_r1,
        "source_rootb2": source_r2,
        "source_coefficients": coeffs(source_r1, source_r2) if source_r1 is not None and source_r2 is not None else {},
        "d94_coefficients": coeffs(rootb1["raw_mean"], rootb2["raw_mean"]) if rootb1 and rootb2 else {},
        "d90_primitive_worst_rhat": primitive_worst,
        "d90_source_transform_worst_rhat": transform_worst,
        "d90_sorted_root_worst_rhat": sorted_worst,
        "source_transform_improvement": primitive_worst - transform_worst,
        "sorted_root_improvement": primitive_worst - sorted_worst,
        "d94_rootb1_fraction_above_0p98": b1.get("fraction_above_0p98", math.nan),
    }
    return rows, summary


def build_measurement_rows() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    stderr = parse_mod_measurement_stderr("CB_Bonds_10Y")
    stats = data_stats("CB_Bonds_10Y")
    sig_qe_b = watched("sig_qe_b")
    rows = [
        {
            "object": "CB_Bonds_10Y_measurement",
            "source_contract": "source YAML and D90 bridge map CB_Bonds_10Y to eps_qe_b_GDP",
            "dynare_measurement_stderr": stderr,
            "data_count": stats.get("count", 0),
            "data_mean": stats.get("mean", math.nan),
            "data_sd": stats.get("sd", math.nan),
            "data_min": stats.get("min", math.nan),
            "data_max": stats.get("max", math.nan),
            "data_sd_to_measurement_stderr_ratio": stats.get("sd", math.nan) / stderr if stderr else math.nan,
            "interpretation": "measurement exists; D100 does not find a missing-observable bug",
        },
        {
            "object": "sig_qe_b_shock_geometry",
            "source_contract": "sig_qe_b is the stderr of e_qe_b feeding eps_qe_b_GDP AR process",
            "dynare_measurement_stderr": stderr,
            "raw_mean": sig_qe_b.get("raw_mean", math.nan),
            "raw_sd": sig_qe_b.get("raw_sd", math.nan),
            "raw_min": sig_qe_b.get("raw_min", math.nan),
            "raw_max": sig_qe_b.get("raw_max", math.nan),
            "smoke_split_rhat": sig_qe_b.get("smoke_split_rhat", math.nan),
            "raw_mean_to_measurement_stderr_ratio": sig_qe_b.get("raw_mean", math.nan) / stderr if stderr else math.nan,
            "interpretation": "shock scale is not the top D94 root blocker; root parameterization remains the sharper diagnostic",
        },
    ]
    return rows, {
        "cb_bonds_measurement_stderr": stderr,
        "cb_bonds_data_stats": stats,
        "sig_qe_b_watched": sig_qe_b,
    }


def main() -> None:
    started = time.time()
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D100",
        "objective": "QE bond-root / CB_Bonds_10Y measurement audit",
        "git_commit": subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(ROOT),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        ).stdout.strip(),
        "non_claims": [
            "no_sampler_runtime",
            "no_source_yaml_or_model_edit",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_final_bgs_truth",
            "no_final_code_doc_gate_pass",
        ],
    }

    audit = source_artifact_audit()
    result["source_artifact_audit"] = audit
    if audit["missing"]:
        result["verdict"] = "D100_QE_BOND_ROOT_MEASUREMENT_AUDIT_BLOCKED_WITH_EXACT_REASON"
        result["blocker"] = f"missing inputs: {audit['missing']}"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    anchor_rows = line_anchors(SOURCE_YAML, "source_yaml") + line_anchors(D90_MOD, "d90_dynare_bridge")
    geometry_rows, geometry_summary = build_geometry_rows()
    measurement_rows, measurement_summary = build_measurement_rows()

    has_cb_measurement = any(row["role"] == "cb_bonds_measurement" and row["source"] == "source_yaml" for row in anchor_rows) and any(
        row["role"] == "cb_bonds_measurement" and row["source"] == "d90_dynare_bridge" for row in anchor_rows
    )
    has_root_transform = any(row["role"] == "root_to_ar1_transform" for row in anchor_rows) and any(row["role"] == "root_to_ar2_transform" for row in anchor_rows)
    transform_improvement = geometry_summary.get("source_transform_improvement", math.nan)
    sorted_improvement = geometry_summary.get("sorted_root_improvement", math.nan)

    if not has_cb_measurement or not has_root_transform:
        verdict = "D100_QE_BOND_ROOT_MEASUREMENT_AUDIT_BLOCKED_WITH_EXACT_REASON"
        recommendation = "Required source/bridge measurement or root-transform anchors are missing."
        next_frontier = "repair_missing_anchor_extraction_before_runtime"
    elif transform_improvement > 0.25 or sorted_improvement > 0.25:
        verdict = "D100_QE_BOND_ROOT_MEASUREMENT_REPAIR_NODE_NOMINATED"
        recommendation = (
            "D100 does not find a missing CB_Bonds_10Y observable. It nominates a source-backed "
            "root-coordinate repair/test because D90 primitive root-label diagnostics are much worse "
            "than source AR-coefficient or sorted-root coordinates, while D94 rootb1 remains near the "
            "upper boundary."
        )
        next_frontier = "D101_QE_ROOT_SOURCE_TRANSFORM_OR_SORTED_ROOT_PARAMETERIZATION_PREFLIGHT"
    else:
        verdict = "D100_QE_BOND_ROOT_MEASUREMENT_NO_REPAIR_FOUND_MOVE_TO_CBL_LEV_NODE"
        recommendation = "Root-coordinate diagnostics do not clearly improve over primitive roots; move to CBL/LEV contract audit."
        next_frontier = "D97_HYP_03_CBL_LEV_STATE_OBSERVATION_CONTRACT_AUDIT"

    repair_rows = [
        {
            "hypothesis_id": "D100-HYP-01",
            "name": "qe_bond_root_source_transform_parameterization",
            "evidence": (
                f"D90 primitive worst R-hat={geometry_summary.get('d90_primitive_worst_rhat')}; "
                f"source-transform worst R-hat={geometry_summary.get('d90_source_transform_worst_rhat')}; "
                f"D94 rootb1 frac>0.98={geometry_summary.get('d94_rootb1_fraction_above_0p98')}"
            ),
            "recommended_test": "package-local preflight using source AR coefficients rho_qe_b1/rho_qe_b2 or equivalent transformed diagnostics before more sampler-length rungs",
            "status": "nominated" if verdict == "D100_QE_BOND_ROOT_MEASUREMENT_REPAIR_NODE_NOMINATED" else "not_selected",
        },
        {
            "hypothesis_id": "D100-HYP-02",
            "name": "qe_bond_sorted_root_label_symmetry",
            "evidence": (
                f"D90 sorted-root worst R-hat={geometry_summary.get('d90_sorted_root_worst_rhat')}; "
                f"sorted-root improvement={geometry_summary.get('sorted_root_improvement')}"
            ),
            "recommended_test": "if direct AR-coefficient transform is not feasible, use sorted-root coordinates as a label-symmetry diagnostic",
            "status": "backup_nominated" if verdict == "D100_QE_BOND_ROOT_MEASUREMENT_REPAIR_NODE_NOMINATED" else "not_selected",
        },
        {
            "hypothesis_id": "D100-HYP-03",
            "name": "cb_bonds_measurement_missing_or_scale_bug",
            "evidence": f"CB_Bonds_10Y measurement stderr={measurement_summary.get('cb_bonds_measurement_stderr')}; source and bridge anchors present={has_cb_measurement}",
            "recommended_test": "not the next frontier unless a later source/code audit finds a missing measurement scaling convention",
            "status": "rejected_as_immediate_frontier" if has_cb_measurement else "blocked_missing_anchor",
        },
    ]

    write_tsv(ANCHORS, anchor_rows, ["source", "line", "role", "matched_terms", "text"])
    write_tsv(
        GEOMETRY,
        geometry_rows,
        [
            "coordinate_set",
            "evidence",
            "rootb1",
            "rootb2",
            "root_low",
            "root_high",
            "rho_qe_b1",
            "rho_qe_b2",
            "unit_root_gap_1_minus_rho1_minus_rho2",
            "same_as_product_gap",
            "both_roots_inside_unit_interval",
            "root_label_order_rootb1_ge_rootb2",
            "root_label_gap_abs",
            "split_rhat",
            "ess",
            "mean",
            "min",
            "max",
            "fraction_above_0p98",
            "fraction_above_0p99",
        ],
    )
    write_tsv(
        MEASUREMENT,
        measurement_rows,
        [
            "object",
            "source_contract",
            "dynare_measurement_stderr",
            "data_count",
            "data_mean",
            "data_sd",
            "data_min",
            "data_max",
            "data_sd_to_measurement_stderr_ratio",
            "raw_mean",
            "raw_sd",
            "raw_min",
            "raw_max",
            "smoke_split_rhat",
            "raw_mean_to_measurement_stderr_ratio",
            "interpretation",
        ],
    )
    write_tsv(REPAIR_NODES, repair_rows, ["hypothesis_id", "name", "evidence", "recommended_test", "status"])

    NODE_CARD.write_text(
        "# D100 Node 001: QE Bond-Root Measurement Audit\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{recommendation}\n\n"
        "Key nonclaim: this is a deterministic source/model geometry audit, not posterior validation.\n",
        encoding="utf-8",
    )

    result.update({
        "anchor_rows": len(anchor_rows),
        "has_cb_bonds_measurement_source_and_bridge": has_cb_measurement,
        "has_root_transform_source_or_bridge": has_root_transform,
        "geometry_summary": geometry_summary,
        "measurement_summary": measurement_summary,
        "repair_hypothesis_nodes": repair_rows,
        "recommendation": recommendation,
        "next_frontier": next_frontier,
        "d99_handoff_verdict": read_json(D99_RESULT).get("verdict"),
        "verdict": verdict,
        "wall_seconds": round(time.time() - started, 6),
    })
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
