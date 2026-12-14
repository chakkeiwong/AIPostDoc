#!/usr/bin/env python3
"""D98 loan-quality/GZSpread scale and measurement-variance audit."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import re
import statistics
import subprocess
import sys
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
D76_RUNNER = MODEL / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/run/d76_d75d_mapping_objective_accounting.py"
D76_REPLAY = MODEL / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/run/d76_dynare_replay_summary.tsv"
D76_RESTRICTIONS = MODEL / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/run/d76_restriction_mapping.tsv"
D76_MEASUREMENT = MODEL / "bgs_d72_objective_accounting_measurement_error_bridge_2026_06_22/run/d72_measurement_error_and_covariance_inventory.tsv"
D94_WATCHED = MODEL / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26/run/d94_watched_parameter_summary.tsv"
D94_TOP = MODEL / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26/run/d94_top_rhat_blockers.tsv"
D96_BOUNDARY = MODEL / "bgs_d96_exact_author_transform_parity_and_boundary_geometry_audit_2026_06_26/run/d96_boundary_geometry_summary.tsv"
D97_NODES = MODEL / "bgs_d97_source_model_measurement_contract_financial_qe_ridge_2026_06_26/run/d97_repair_hypothesis_nodes.tsv"
D94_DATA = MODEL / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26/local_inputs/BGS_est_data_d94_copy.csv"

RESULT_JSON = RUN / "d98_loan_quality_spread_scale_measurement_variance_audit_result.json"
SOURCE_AUDIT = RUN / "d98_source_artifact_audit.tsv"
ANCHORS = RUN / "d98_source_bridge_anchor_matrix.tsv"
MEASUREMENT = RUN / "d98_measurement_variance_scale_audit.tsv"
POSTERIOR = RUN / "d98_posterior_scale_geometry.tsv"
REPAIR_NODES = RUN / "d98_repair_hypothesis_nodes.tsv"
NODE_CARD = NODE_CARDS / "d98_node_001_loan_quality_spread_scale_measurement_variance_audit.md"

WATCH_TERMS = [
    "GZSpread",
    "excessreturnkb",
    "lamb_k",
    "rho_lk",
    "sig_lk",
    "e_lk",
    "10*e_lk",
    "mean_spread",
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


def json_default(obj: Any) -> Any:
    return str(obj)


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("source_yaml", SOURCE_YAML),
        ("d90_dynare_bridge", D90_MOD),
        ("d76_runner_measurement_covariance_source", D76_RUNNER),
        ("d76_dynare_replay_summary", D76_REPLAY),
        ("d76_restriction_mapping", D76_RESTRICTIONS),
        ("d72_measurement_covariance_inventory", D76_MEASUREMENT),
        ("d94_watched_parameter_summary", D94_WATCHED),
        ("d94_top_rhat_blockers", D94_TOP),
        ("d96_boundary_geometry_summary", D96_BOUNDARY),
        ("d97_repair_hypothesis_nodes", D97_NODES),
        ("d94_data", D94_DATA),
    ]
    rows = []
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
    text = path.read_text(encoding="utf-8", errors="replace").splitlines()
    for line_no, line in enumerate(text, start=1):
        compact = line.replace(" ", "")
        matched = [term for term in WATCH_TERMS if term in line or term.replace(" ", "") in compact]
        if not matched:
            continue
        role = "other"
        if "10*e_lk" in compact or "lamb_k" in line and "rho_lk" in line and "e_lk" in line:
            role = "loan_quality_shock_process"
        elif "GZSpread" in line and ("excessreturnkb" in line or "mean_spread" in line):
            role = "gzspread_measurement"
        elif "excessreturnkb" in line and ("rk" in line or "rb" in line):
            role = "spread_definition"
        elif "sig_lk" in line or "rho_lk" in line or "mean_spread" in line:
            role = "calibration_or_prior"
        elif "stderr" in line or "var GZSpread" in line:
            role = "variance_or_shock_stderr"
        rows.append({
            "source": source_label,
            "line": line_no,
            "role": role,
            "matched_terms": ",".join(matched),
            "text": line.strip(),
        })
    return rows


def parse_scalar_from_yaml(name: str, default: float | None = None) -> float | None:
    pattern = re.compile(rf"^\s*{re.escape(name)}\s*:\s*([-+0-9.eE]+)")
    for line in SOURCE_YAML.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.search(line)
        if match:
            return float(match.group(1))
    return default


def parse_d76_obs_r_diag() -> dict[str, float]:
    text = D76_RUNNER.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"OBS_R_DIAG\s*=\s*\{(?P<body>.*?)\n\}", text, re.S)
    if not match:
        return {}
    out: dict[str, float] = {}
    for line in match.group("body").splitlines():
        row = re.search(r'"(?P<name>[^"]+)":\s*(?P<value>[-+0-9.eE]+)', line)
        if row:
            out[row.group("name")] = float(row.group("value"))
    return out


def parse_mod_measurement_stderr() -> dict[str, float]:
    lines = D90_MOD.read_text(encoding="utf-8", errors="replace").splitlines()
    out: dict[str, float] = {}
    for i, line in enumerate(lines):
        var_match = re.match(r"\s*var\s+([A-Za-z0-9_]+)\s*;", line)
        if not var_match:
            continue
        name = var_match.group(1)
        for next_line in lines[i + 1 : i + 4]:
            stderr_match = re.match(r"\s*stderr\s+([-+0-9.eE]+)\s*;", next_line)
            if stderr_match:
                out[name] = float(stderr_match.group(1))
                break
    return out


def gzspread_data_stats() -> dict[str, Any]:
    values: list[float] = []
    with D94_DATA.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            value = row.get("GZSpread", "")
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


def effective_innovation_std(sig_lk: float) -> float:
    return 10.0 * sig_lk


def unconditional_std(rho_lk: float, sig_lk: float) -> float:
    denom = max(1.0 - rho_lk * rho_lk, 0.0)
    if denom <= 0:
        return math.inf
    return effective_innovation_std(sig_lk) / math.sqrt(denom)


def build_measurement_scale_rows() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    obs_r = parse_d76_obs_r_diag()
    mod_stderr = parse_mod_measurement_stderr()
    data = gzspread_data_stats()
    source_mean_spread = parse_scalar_from_yaml("mean_spread", 0.5739)
    source_sig_lk = parse_scalar_from_yaml("sig_lk", 0.5)
    source_rho_lk = parse_scalar_from_yaml("rho_lk", 0.9)
    rho = watched("rho_lk")
    sig = watched("sig_lk")
    bound = boundary("rho_lk")
    gz_var = obs_r.get("GZSpread")
    gz_stderr = math.sqrt(gz_var) if gz_var is not None else mod_stderr.get("GZSpread", math.nan)
    d94_eff_mean = effective_innovation_std(sig["raw_mean"]) if sig else math.nan
    d94_eff_min = effective_innovation_std(sig["raw_min"]) if sig else math.nan
    d94_eff_max = effective_innovation_std(sig["raw_max"]) if sig else math.nan
    d94_uncond = unconditional_std(rho["raw_mean"], sig["raw_mean"]) if rho and sig else math.nan
    source_eff = effective_innovation_std(source_sig_lk or math.nan)
    source_uncond = unconditional_std(source_rho_lk or math.nan, source_sig_lk or math.nan)

    rows = [
        {
            "object": "GZSpread_measurement_variance",
            "value": gz_var,
            "derived_stderr_or_scale": gz_stderr,
            "source": "D76 OBS_R_DIAG / D90 calibrated measurement stderr",
            "interpretation": "observation-noise variance used by pydsge-matched Dynare bridge",
        },
        {
            "object": "GZSpread_data_sample",
            "value": data.get("sd", math.nan),
            "derived_stderr_or_scale": data.get("mean", math.nan),
            "source": rel(D94_DATA),
            "interpretation": f"sample count={data.get('count', 0)}, min={data.get('min', math.nan)}, max={data.get('max', math.nan)}",
        },
        {
            "object": "source_sig_lk_calibration",
            "value": source_sig_lk,
            "derived_stderr_or_scale": source_eff,
            "source": "source YAML sig_lk and lamb_k = rho_lk*lamb_k(-1)+10*e_lk",
            "interpretation": "source calibration implies 10 times sig_lk as lamb_k innovation scale",
        },
        {
            "object": "source_lamb_k_unconditional_scale_at_calibration",
            "value": source_rho_lk,
            "derived_stderr_or_scale": source_uncond,
            "source": "AR(1) approximation using source rho_lk and 10*sig_lk",
            "interpretation": "diagnostic scale only; not a linear state-space proof",
        },
        {
            "object": "d94_sig_lk_posterior_preflight_mean",
            "value": sig.get("raw_mean", math.nan),
            "derived_stderr_or_scale": d94_eff_mean,
            "source": rel(D94_WATCHED),
            "interpretation": "D94 bounded transformed-DIME preflight; not posterior convergence",
        },
        {
            "object": "d94_sig_lk_effective_range",
            "value": f"{sig.get('raw_min', math.nan)}..{sig.get('raw_max', math.nan)}",
            "derived_stderr_or_scale": f"{d94_eff_min}..{d94_eff_max}",
            "source": rel(D94_WATCHED),
            "interpretation": "effective 10*sig_lk range from D94 smoke sample",
        },
        {
            "object": "d94_lamb_k_unconditional_scale_at_mean",
            "value": rho.get("raw_mean", math.nan),
            "derived_stderr_or_scale": d94_uncond,
            "source": rel(D94_WATCHED),
            "interpretation": "AR(1) approximation using D94 mean rho_lk and 10*sig_lk",
        },
        {
            "object": "d96_rho_lk_boundary_fraction",
            "value": bound.get("fraction_above_0p98", math.nan),
            "derived_stderr_or_scale": bound.get("distance_to_upper_mean", math.nan),
            "source": rel(D96_BOUNDARY),
            "interpretation": "near-one persistence geometry amplifies the 10*e_lk scale",
        },
    ]
    summary = {
        "gzspread_measurement_variance": gz_var,
        "gzspread_measurement_stderr": gz_stderr,
        "gzspread_data_stats": data,
        "source_mean_spread": source_mean_spread,
        "source_sig_lk": source_sig_lk,
        "source_rho_lk": source_rho_lk,
        "source_effective_lamb_k_innovation_std": source_eff,
        "source_lamb_k_unconditional_std_ar1_approx": source_uncond,
        "d94_rho_lk": rho,
        "d94_sig_lk": sig,
        "d94_effective_lamb_k_innovation_std_mean": d94_eff_mean,
        "d94_lamb_k_unconditional_std_ar1_approx": d94_uncond,
        "effective_innovation_to_measurement_stderr_ratio": d94_eff_mean / gz_stderr if gz_stderr and math.isfinite(gz_stderr) else math.nan,
        "unconditional_lamb_k_to_measurement_stderr_ratio": d94_uncond / gz_stderr if gz_stderr and math.isfinite(gz_stderr) else math.nan,
        "effective_innovation_to_gzspread_data_sd_ratio": d94_eff_mean / data["sd"] if data.get("sd") else math.nan,
    }
    return rows, summary


def build_posterior_rows(summary: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for name in ["rho_lk", "sig_lk"]:
        w = watched(name)
        b = boundary(name)
        rows.append({
            "parameter": name,
            "raw_mean": w.get("raw_mean", math.nan),
            "raw_sd": w.get("raw_sd", math.nan),
            "raw_min": w.get("raw_min", math.nan),
            "raw_max": w.get("raw_max", math.nan),
            "smoke_split_rhat": w.get("smoke_split_rhat", math.nan),
            "fraction_above_0p95": b.get("fraction_above_0p95", ""),
            "fraction_above_0p98": b.get("fraction_above_0p98", ""),
            "derived_effective_scale": 10.0 * w.get("raw_mean", math.nan) if name == "sig_lk" else "",
            "nonclaim": "D94 smoke preflight, not posterior convergence",
        })
    rows.append({
        "parameter": "lamb_k_ar1_scale_approx",
        "raw_mean": summary["d94_lamb_k_unconditional_std_ar1_approx"],
        "raw_sd": "",
        "raw_min": "",
        "raw_max": "",
        "smoke_split_rhat": "",
        "fraction_above_0p95": "",
        "fraction_above_0p98": "",
        "derived_effective_scale": summary["d94_effective_lamb_k_innovation_std_mean"],
        "nonclaim": "Scale diagnostic only; lamb_k does not enter GZSpread one-for-one",
    })
    return rows


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D98",
        "objective": "loan-quality/GZSpread scale and measurement-variance audit",
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "non_claims": [
            "no_source_yaml_or_model_edit",
            "no_sampler_runtime",
            "no_posterior_convergence",
            "no_final_bgs_truth",
            "no_claim_that_lamb_k_maps_one_for_one_to_gzspread",
        ],
    }

    artifact_status = source_artifact_audit()
    result["source_artifact_audit"] = artifact_status
    if artifact_status["status"] != "OK":
        result["verdict"] = "D98_LOAN_QUALITY_SCALE_AUDIT_BLOCKED_WITH_EXACT_REASON"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    anchor_rows = line_anchors(SOURCE_YAML, "source_yaml") + line_anchors(D90_MOD, "d90_dynare_bridge")
    write_tsv(ANCHORS, anchor_rows, ["source", "line", "role", "matched_terms", "text"])

    measurement_rows, scale_summary = build_measurement_scale_rows()
    write_tsv(MEASUREMENT, measurement_rows, ["object", "value", "derived_stderr_or_scale", "source", "interpretation"])
    posterior_rows = build_posterior_rows(scale_summary)
    write_tsv(POSTERIOR, posterior_rows, ["parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "smoke_split_rhat", "fraction_above_0p95", "fraction_above_0p98", "derived_effective_scale", "nonclaim"])

    ratio = scale_summary["effective_innovation_to_measurement_stderr_ratio"]
    uncond_ratio = scale_summary["unconditional_lamb_k_to_measurement_stderr_ratio"]
    data_ratio = scale_summary["effective_innovation_to_gzspread_data_sd_ratio"]
    repair_rows = [
        {
            "hypothesis_id": "D98-HYP-01",
            "name": "loan_quality_10x_shock_scale_vs_tight_gzspread_measurement",
            "source_evidence": "source and D90 both preserve lamb_k = rho_lk*lamb_k(-1) + 10*e_lk; GZSpread = mean_spread + excessreturnkb",
            "diagnostic_evidence": f"D94 sig_lk mean={scale_summary['d94_sig_lk'].get('raw_mean')}; effective 10*sig_lk={scale_summary['d94_effective_lamb_k_innovation_std_mean']}; GZSpread measurement stderr={scale_summary['gzspread_measurement_stderr']}; ratio={ratio}",
            "next_test": "package-local sensitivity comparing source 10*e_lk against a narrowly labeled 1*e_lk or rescaled-sig_lk diagnostic, with no source-truth claim",
            "status": "nominated",
        },
        {
            "hypothesis_id": "D98-HYP-02",
            "name": "rho_lk_near_unit_root_amplifies_loan_quality_scale",
            "source_evidence": "rho_lk has beta prior and source calibration 0.9; D96 shows D94 rho_lk mass near upper boundary",
            "diagnostic_evidence": f"D94 rho_lk mean={scale_summary['d94_rho_lk'].get('raw_mean')}; AR1 scale approximation={scale_summary['d94_lamb_k_unconditional_std_ar1_approx']}; uncond/measurement-stderr ratio={uncond_ratio}",
            "next_test": "bounded transformed-coordinate or deterministic likelihood slices over rho_lk and sig_lk under the scale variants",
            "status": "nominated_after_D98_HYP_01",
        },
        {
            "hypothesis_id": "D98-HYP-03",
            "name": "fixed_mean_spread_not_primary_scale_bug_but_report_boundary",
            "source_evidence": "mean_spread is source calibration 0.5739 and fixed in D75-D/D76; source also had a prior row",
            "diagnostic_evidence": f"GZSpread data mean={scale_summary['gzspread_data_stats'].get('mean')}; source mean_spread={scale_summary['source_mean_spread']}",
            "next_test": "keep as report caveat unless D99 scale sensitivity fails to explain the rho_lk/sig_lk ridge",
            "status": "deferred_report_boundary",
        },
    ]
    write_tsv(REPAIR_NODES, repair_rows, ["hypothesis_id", "name", "source_evidence", "diagnostic_evidence", "next_test", "status"])

    strong_scale_signal = math.isfinite(ratio) and ratio > 50 and math.isfinite(data_ratio) and data_ratio > 1
    result.update({
        "anchor_rows": len(anchor_rows),
        "scale_summary": scale_summary,
        "repair_nodes": repair_rows,
        "strong_scale_signal": strong_scale_signal,
        "next_frontier": "D99_LOAN_QUALITY_10X_SCALE_SENSITIVITY_AND_RHO_LK_SIG_LK_GEOMETRY_PREFLIGHT" if strong_scale_signal else "D97_HYP_02_QE_BOND_ROOT_MEASUREMENT_AUDIT",
        "verdict": "D98_LOAN_QUALITY_SCALE_REPAIR_NODE_NOMINATED" if strong_scale_signal else "D98_LOAN_QUALITY_SCALE_NO_REPAIR_FOUND_POSTERIOR_LIMITATION_RECORDED",
        "wall_seconds": round(time.time() - started, 6),
    })

    NODE_CARD.write_text(
        "# D98 Node 001: Loan-Quality Spread Scale And Measurement Variance Audit\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "D98 is a deterministic source/model audit. It does not edit source YAML, "
        "does not run a sampler, and does not claim posterior convergence or final BGS truth.\n\n"
        "The decisive local fact is the source-preserved combination of "
        "`lamb_k = rho_lk*lamb_k(-1) + 10*e_lk` with a tight matched "
        "`GZSpread` measurement variance. This nominates a package-local scale "
        "sensitivity node before any further blind sampler-length run.\n",
        encoding="utf-8",
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
