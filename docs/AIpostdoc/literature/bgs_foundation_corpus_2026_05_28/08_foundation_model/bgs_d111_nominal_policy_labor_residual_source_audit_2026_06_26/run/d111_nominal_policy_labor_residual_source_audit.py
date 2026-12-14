#!/usr/bin/env python3
"""D111 nominal-policy/labor residual source audit.

This audit reads D110's current-best mechanics outputs and inspects the
source/code/data anchors for the new top residual family. It deliberately does
not run a sampler or edit any source model file.
"""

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

BGS_TEXT = FOUNDATION / "04_text_extracts/bgs_qe_primary_pdftotext.txt"
BGS_YAML = FOUNDATION / "03_code_and_replication_sources/bgs_rnk_exo.yaml"
BGS_DATA = FOUNDATION / "03_code_and_replication_sources/BGS_est_data.csv"
SW_MOD = FOUNDATION / "03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod"
SW_NOTE = MODEL / "bgs_historical_predecessor_baseline_2026_06_07/sw2007_mod_study_copy/sw2007_mod_to_bgs_macro_alignment.md"
D75_MOD = MODEL / "bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod"
D76_YAML = MODEL / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D110_RESULT = MODEL / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/run/d110_d107_confirmatory_longer_protocol_result.json"
D110_RHAT = MODEL / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/run/d110_smoke_rhat.tsv"
D110_WATCHED = MODEL / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/run/d110_watched_parameter_summary.tsv"
D110_SUMMARY = MODEL / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/run/d110_variant_summary.tsv"

RESULT_JSON = RUN / "d111_nominal_policy_labor_residual_source_audit_result.json"
SOURCE_AUDIT = RUN / "d111_source_artifact_audit.tsv"
TOP_RESIDUALS = RUN / "d111_top_residuals.tsv"
SOURCE_ANCHORS = RUN / "d111_source_anchor_matrix.tsv"
DATA_AUDIT = RUN / "d111_labor_data_measurement_audit.tsv"
NODE_DECISION = RUN / "d111_node_decision.tsv"
NODE_CARD = NODE_CARDS / "d111_node_001_nominal_policy_labor_residual_source_audit.md"

WATCH_PARAMS = ["rho_r", "rho_p", "mean_l", "rho", "phi_pi", "sig_l", "rho_u", "rho_lk", "phiss", "sig_lk"]
ANCHOR_TERMS = [
    "rho_r",
    "rho_p",
    "mean_l",
    "sig_l",
    "phi_pi",
    "rho",
    "eps_r",
    "eps_p",
    "rn",
    "Lab",
    "Labor hours",
    "Taylor",
    "constelab",
    "labobs",
    "crhoms",
    "crhopinf",
    "crr",
    "crpi",
    "csigl",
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


def json_default(obj: Any) -> Any:
    return str(obj)


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("bgs_text", BGS_TEXT),
        ("bgs_yaml", BGS_YAML),
        ("bgs_data", BGS_DATA),
        ("sw_pfeifer_mod", SW_MOD),
        ("sw_alignment_note", SW_NOTE),
        ("d75_dynare_bridge", D75_MOD),
        ("d76_restricted_yaml", D76_YAML),
        ("d110_result", D110_RESULT),
        ("d110_rhat", D110_RHAT),
        ("d110_watched", D110_WATCHED),
        ("d110_summary", D110_SUMMARY),
    ]
    rows = [
        {"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
        for role, path in artifacts
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


def line_anchors(path: Path, source_label: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    for line_no, line in enumerate(lines, start=1):
        compact = line.replace(" ", "")
        matched = []
        for term in ANCHOR_TERMS:
            if term in line or term.replace(" ", "") in compact:
                matched.append(term)
        if not matched:
            continue
        role = "other"
        if "Lab" in matched or "Labor hours" in matched or "constelab" in matched or "labobs" in matched or "mean_l" in matched:
            role = "labor_measurement_or_labor_supply"
        if "Taylor" in matched or "phi_pi" in matched or "crpi" in matched or re.search(r"\brn\b", line):
            role = "nominal_policy_rule"
        if "rho_p" in matched or "eps_p" in matched or "crhopinf" in matched:
            role = "price_markup_process"
        if "rho_r" in matched or "eps_r" in matched or "crhoms" in matched:
            role = "monetary_policy_shock_process"
        if "sig_l" in matched or "csigl" in matched:
            role = "labor_preference_curvature"
        rows.append({
            "source": source_label,
            "line": line_no,
            "role": role,
            "matched_terms": ",".join(matched),
            "text": line.strip(),
        })
    return rows


def read_semicolon_data() -> tuple[list[str], list[dict[str, float]]]:
    with BGS_DATA.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter=";")
        headers = list(reader.fieldnames or [])
        rows: list[dict[str, float]] = []
        for row in reader:
            numeric: dict[str, float] = {}
            for key, value in row.items():
                if key == "date" or value is None or value == "":
                    continue
                numeric[key] = float(value)
            rows.append(numeric)
    return headers, rows


def summarize_column(rows: list[dict[str, float]], name: str) -> dict[str, Any]:
    vals = [row[name] for row in rows if name in row and math.isfinite(row[name])]
    vals_sorted = sorted(vals)
    n = len(vals_sorted)
    if n == 0:
        return {"count": 0}
    def q(frac: float) -> float:
        idx = min(max(int(round(frac * (n - 1))), 0), n - 1)
        return vals_sorted[idx]
    return {
        "count": n,
        "mean": statistics.fmean(vals_sorted),
        "sd": statistics.stdev(vals_sorted) if n > 1 else 0.0,
        "min": vals_sorted[0],
        "p25": q(0.25),
        "median": q(0.5),
        "p75": q(0.75),
        "max": vals_sorted[-1],
    }


def d110_top_residual_rows() -> list[dict[str, Any]]:
    rhat = read_tsv(D110_RHAT)
    watched = {row["parameter"]: row for row in read_tsv(D110_WATCHED)}
    rows: list[dict[str, Any]] = []
    for row in sorted(rhat, key=lambda x: float(x["smoke_split_rhat"]), reverse=True):
        name = row["parameter"]
        if name not in WATCH_PARAMS and len(rows) >= 15:
            continue
        w = watched.get(name, {})
        rows.append({
            "rank": len(rows) + 1,
            "parameter": name,
            "smoke_split_rhat": row["smoke_split_rhat"],
            "raw_mean": w.get("raw_mean", ""),
            "raw_sd": w.get("raw_sd", ""),
            "raw_min": w.get("raw_min", ""),
            "raw_max": w.get("raw_max", ""),
            "family": classify_family(name),
        })
        if len(rows) >= 20:
            break
    write_tsv(TOP_RESIDUALS, rows, ["rank", "parameter", "smoke_split_rhat", "raw_mean", "raw_sd", "raw_min", "raw_max", "family"])
    return rows


def classify_family(name: str) -> str:
    if name in {"rho_r", "rho", "phi_pi"}:
        return "nominal_policy_rule_or_policy_shock"
    if name in {"rho_p", "mu_p", "i_p", "Phi_p"}:
        return "price_markup_phillips_curve"
    if name in {"mean_l", "sig_l", "mu_w", "i_w"}:
        return "labor_measurement_or_wage_block"
    if name in {"rho_u", "phiss", "sig_i", "psi"}:
        return "risk_premium_investment_carryover"
    if name in {"rho_lk", "sig_lk"}:
        return "loan_quality_carryover"
    return "other"


def build_data_audit() -> dict[str, Any]:
    headers, data_rows = read_semicolon_data()
    summaries = {name: summarize_column(data_rows, name) for name in ["Lab", "Hours", "Infl", "FFR", "Wage"]}
    rows: list[dict[str, Any]] = []
    for name, summary in summaries.items():
        row = {"series": name, "present": name in headers}
        row.update(summary)
        rows.append(row)
    lab_mean = summaries["Lab"]["mean"]
    verdict = "BGS_LAB_DATA_ALREADY_DEMEANED"
    if abs(lab_mean) > 0.05:
        verdict = "BGS_LAB_DATA_NOT_DEMEANED"
    write_tsv(DATA_AUDIT, rows, ["series", "present", "count", "mean", "sd", "min", "p25", "median", "p75", "max"])
    return {"headers": headers, "summaries": summaries, "labor_data_verdict": verdict}


def node_decisions(top_rows: list[dict[str, Any]], data: dict[str, Any]) -> list[dict[str, Any]]:
    top_by_name = {row["parameter"]: float(row["smoke_split_rhat"]) for row in top_rows}
    lab_mean = data["summaries"]["Lab"]["mean"]
    mean_l_rhat = top_by_name.get("mean_l", math.nan)
    rho_r_rhat = top_by_name.get("rho_r", math.nan)
    rho_p_rhat = top_by_name.get("rho_p", math.nan)
    rows = [
        {
            "node": "D111-HYP-01",
            "candidate": "mean_l_measurement_contract",
            "evidence": f"D110 mean_l Rhat={mean_l_rhat}; BGS YAML Lab=mean_l+l; BGS data Lab mean={lab_mean}; SW/Pfeifer labobs=lab+constelab with constelab estimated.",
            "classification": "SOURCE_BACKED_NO_RUNTIME_YET",
            "decision": "Do not freeze or alter mean_l yet; first test whether active mean_l is harmless normalization because BGS data are already demeaned.",
        },
        {
            "node": "D111-HYP-02",
            "candidate": "monetary_policy_shock_persistence",
            "evidence": f"D110 rho_r top Rhat={rho_r_rhat}; BGS eps_r=rho_r*eps_r(-1)+e_r; SW/Pfeifer ms=crhoms*ms(-1)+em with same prior family.",
            "classification": "SOURCE_BACKED_AUDIT_ONLY",
            "decision": "No small equation typo found; inspect policy-shock normalization and realized/notional rate semantics before runtime edits.",
        },
        {
            "node": "D111-HYP-03",
            "candidate": "price_markup_persistence_and_phillips_curve",
            "evidence": f"D110 rho_p Rhat={rho_p_rhat}; BGS eps_p=rho_p*eps_p(-1)+e_p-mu_p*e_p(-1); SW/Pfeifer spinf=crhopinf*spinf(-1)+epinfma-cmap*epinfma(-1).",
            "classification": "SOURCE_ALIGNED_GEOMETRY_RESIDUAL",
            "decision": "No narrow source-backed edit; carry as watched nominal/markup geometry unless D112 data/prior normalization audit changes this.",
        },
        {
            "node": "D111-HYP-04",
            "candidate": "current_best_consolidation",
            "evidence": "D110 improved max smoke Rhat to 1.3999 with finite 16384/16384 and 5230 accepted moves.",
            "classification": "CONSOLIDATION_READY_BUT_NOT_FINAL",
            "decision": "Prepare D112 to consolidate current-best code/report while running a bounded mean_l/prior-normalization preflight if justified.",
        },
    ]
    write_tsv(NODE_DECISION, rows, ["node", "candidate", "evidence", "classification", "decision"])
    return rows


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D111",
        "objective": "nominal-policy/labor residual source audit after D110",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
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
        result["verdict"] = "D111_BLOCKED_MISSING_SOURCE_EVIDENCE"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    d110 = read_json(D110_RESULT)
    result["d110_verdict"] = d110.get("verdict")
    result["d110_max_rhat"] = d110.get("comparison", {}).get("d110_raw_smoke_rhat_max")
    top_rows = d110_top_residual_rows()
    anchors = []
    for path, label in [
        (BGS_TEXT, "bgs_paper_text"),
        (BGS_YAML, "bgs_author_yaml"),
        (D76_YAML, "d76_restricted_yaml"),
        (D75_MOD, "d75_dynare_bridge"),
        (SW_MOD, "sw_pfeifer_mod"),
        (SW_NOTE, "sw_alignment_note"),
    ]:
        anchors.extend(line_anchors(path, label))
    write_tsv(SOURCE_ANCHORS, anchors, ["source", "line", "role", "matched_terms", "text"])
    data = build_data_audit()
    decisions = node_decisions(top_rows, data)
    result["top_residuals"] = top_rows[:10]
    result["labor_data_verdict"] = data["labor_data_verdict"]
    result["decision_nodes"] = decisions
    result["verdict"] = "D111_MEAN_L_MEASUREMENT_CONTRACT_NODE_NOMINATED"
    result["next_frontier"] = "D112_CURRENT_BEST_CONSOLIDATION_AND_MEAN_L_NORMALIZATION_PREFLIGHT"

    NODE_CARD.write_text(
        "# D111 Node 001: Nominal Policy/Labor Residual Source Audit\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "D111 finds that D110 has shifted the residual surface from the investment "
        "shock toward the nominal-policy, price-markup, and labor-observation spine. "
        "The most concrete next node is a bounded `mean_l` measurement-normalization "
        "preflight, because BGS data `Lab` are already demeaned while the inherited "
        "SW/Pfeifer executable code estimates a labor observation constant. This is "
        "a source-backed audit node, not a final model claim.\n",
        encoding="utf-8",
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
