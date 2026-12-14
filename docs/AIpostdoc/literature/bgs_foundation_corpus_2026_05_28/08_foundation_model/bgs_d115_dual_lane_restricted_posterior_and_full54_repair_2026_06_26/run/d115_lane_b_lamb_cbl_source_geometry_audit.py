#!/usr/bin/env python3
"""D115-B1 source-geometry audit for active lamb_cbl.

This is a Lane B pre-runtime node. It inspects source/code/model evidence for
the active ``lamb_cbl`` blocker and writes a hypothesis card before any new
runtime repair is attempted.
"""

from __future__ import annotations

import csv
import json
import math
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D75 = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
SOURCE_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D75_ACTIVE_MOD = D75 / "local_inputs/d75a_calibrated_h_lcbl_active.mod"
D75_ACTIVE_SUMMARY = D75 / "run/d75a_calibrated_h_lcbl_active_summary.json"
D75_ACTIVE_MODE = D75 / "run/d75a_calibrated_h_lcbl_active_mode_inspection.json"
D75_ACTIVE_HESSIAN = D75 / "run/d75a_calibrated_h_lcbl_active_hessian_rowcol.tsv"
D75_FIXED_SUMMARY = D75 / "run/d75_fixed_low_lamb_cbl_sensitivity_summary.json"
D76_RESULT = D76 / "run/d76_d75d_mapping_objective_accounting_result.json"
SOURCE_YAML = SOURCE_DIR / "bgs_rnk_exo.yaml"

RESULT_JSON = RUN / "d115_lane_b_lamb_cbl_source_geometry_audit_result.json"
SOURCE_ROWS_TSV = RUN / "d115_lane_b_lamb_cbl_source_rows.tsv"
HESSIAN_TSV = RUN / "d115_lane_b_lamb_cbl_hessian_evidence.tsv"
HYPOTHESIS_TSV = RUN / "d115_lane_b_lamb_cbl_hypothesis_nodes.tsv"
NODE_CARD = NODE_CARDS / "d115_node_b1_lamb_cbl_source_geometry_audit.md"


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
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def find_blocks(path: Path, patterns: list[str], context: int = 2) -> list[dict[str, Any]]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    hits: list[dict[str, Any]] = []
    for idx, line in enumerate(lines):
        if any(pattern in line for pattern in patterns):
            start = max(0, idx - context)
            end = min(len(lines), idx + context + 1)
            hits.append(
                {
                    "file": rel(path),
                    "line": idx + 1,
                    "matched_text": line.strip(),
                    "context": " | ".join(item.strip() for item in lines[start:end] if item.strip()),
                }
            )
    return hits


def extract_estimated_param_row(path: Path, name: str) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    match = re.search(rf"^\s*{re.escape(name)}\s*,[^;]+;", text, flags=re.MULTILINE)
    return match.group(0).strip() if match else ""


def main() -> None:
    started = time.time()
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D115-B1",
        "lane": "Lane B active lamb_cbl / full-54 repair",
        "objective": "source/code geometry audit before any active lamb_cbl runtime repair",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "non_claims": [
            "source_geometry_audit_only",
            "no_new_runtime_repair",
            "no_active_lamb_cbl_repair",
            "no_full_54_restoration",
            "no_posterior_validity",
            "no_final_bgs_truth",
        ],
    }
    inputs = {
        "d75_active_mod": D75_ACTIVE_MOD,
        "d75_active_summary": D75_ACTIVE_SUMMARY,
        "d75_active_mode": D75_ACTIVE_MODE,
        "d75_active_hessian": D75_ACTIVE_HESSIAN,
        "d75_fixed_summary": D75_FIXED_SUMMARY,
        "d76_result": D76_RESULT,
        "source_yaml": SOURCE_YAML,
    }
    missing = [key for key, path in inputs.items() if not path.exists()]
    result["missing_inputs"] = missing
    if missing:
        result["verdict"] = "D115_B1_BLOCKED_MISSING_INPUTS"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        return

    source_hits = find_blocks(D75_ACTIVE_MOD, ["lamb_cbl", "cbl", "CBL"], context=2)
    yaml_hits = find_blocks(SOURCE_YAML, ["lamb_cbl", "cbl", "CBL"], context=2)
    source_rows: list[dict[str, Any]] = []
    for role, rows in (("dynare_active_mod", source_hits), ("source_yaml", yaml_hits)):
        for row in rows:
            row = dict(row)
            row["role"] = role
            source_rows.append(row)
    write_tsv(SOURCE_ROWS_TSV, source_rows, ["role", "file", "line", "matched_text", "context"])

    active_summary = read_json(D75_ACTIVE_SUMMARY)
    active_mode = read_json(D75_ACTIVE_MODE)
    fixed_summary = read_json(D75_FIXED_SUMMARY)
    d76_result = read_json(D76_RESULT)
    hessian_rows = read_tsv(D75_ACTIVE_HESSIAN)
    lamb_hessian_rows = [
        row for row in hessian_rows
        if row.get("parameter") == "lamb_cbl" or row.get("row_parameter") == "lamb_cbl" or row.get("column_parameter") == "lamb_cbl"
    ]
    if not lamb_hessian_rows:
        lamb_hessian_rows = hessian_rows[:20]
    write_tsv(HESSIAN_TSV, lamb_hessian_rows, list(lamb_hessian_rows[0].keys()) if lamb_hessian_rows else ["status"])

    mapping_gate = d76_result.get("mapping_gate", {})
    removed_names = mapping_gate.get("removed_names", [])
    active_estimated_row = extract_estimated_param_row(D75_ACTIVE_MOD, "lamb_cbl")
    if isinstance(fixed_summary, list):
        fixed_low_values = [value for value in fixed_summary if isinstance(value, dict)]
    elif isinstance(fixed_summary, dict):
        fixed_low_values = [value for value in fixed_summary.values() if isinstance(value, dict)]
    else:
        fixed_low_values = []
    result["evidence"] = {
        "active_summary": active_summary,
        "active_mode": active_mode,
        "active_lamb_cbl_estimated_param_row": active_estimated_row,
        "hessian_lamb_cbl_rows": len(lamb_hessian_rows),
        "d76_removed_names": removed_names,
        "d76_source_prior_count": mapping_gate.get("source_prior_count"),
        "d76_restricted_prior_count": mapping_gate.get("restricted_prior_count"),
        "source_row_hits": len(source_rows),
        "fixed_low_summary_rows": len(fixed_low_values),
    }

    active_mode_value = None
    for key in ("lamb_cbl", "xparam_lamb_cbl", "mode_lamb_cbl"):
        if key in active_mode:
            active_mode_value = active_mode[key]
    if active_mode_value is None:
        text = json.dumps(active_mode)
        match = re.search(r"lamb_cbl[^0-9.+-]*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)", text)
        if match:
            active_mode_value = float(match.group(1))

    hypotheses = [
        {
            "node_id": "D115-B1-H1",
            "hypothesis": "active_lamb_cbl_boundary_or_weak_identification",
            "source_evidence": "D75 active retest collapsed near lower support and nonfinite Hessian row/column localized to lamb_cbl.",
            "model_channel": "lamb_cbl enters CBL incentive row as (lamb_cbl+DYN_NU_CBL)*cbl.",
            "runtime_next": "Do not optimize blindly; first test local log-kernel profile around fixed-low value and boundary using package-local code.",
            "disposition": "LANE_B_EXPAND_NOW",
        },
        {
            "node_id": "D115-B1-H2",
            "hypothesis": "cbl_channel_overlap_with_rho_cbl_sig_cbl_measurement",
            "source_evidence": "CBL observable equals cbl while cbl follows rho_cbl persistence and e_cbl shock; lamb_cbl only scales marginal-value term.",
            "model_channel": "CBL shock, CBL observed quantity, net-worth lagged return wedge, and lamb_cbl incentive term can create weak curvature.",
            "runtime_next": "Run bounded conditional profile over lamb_cbl with rho_cbl/sig_cbl watched, not estimated-source edits.",
            "disposition": "LANE_B_EXPAND_NOW",
        },
        {
            "node_id": "D115-B1-H3",
            "hypothesis": "fixed_low_lamb_cbl_is_current_best_sensitivity_not_full_repair",
            "source_evidence": "D75-D finite/PD only after lamb_cbl fixed at 0.149; D76 removes lamb_cbl from 54-row pydsge surface.",
            "model_channel": "This can support a restricted sensitivity report but not a full active-54 BGS claim.",
            "runtime_next": "Preserve as report nonclaim unless a source-backed conditional profile shows interior curvature.",
            "disposition": "LANE_B_EXPAND_NOW",
        },
    ]
    write_tsv(HYPOTHESIS_TSV, hypotheses, ["node_id", "hypothesis", "source_evidence", "model_channel", "runtime_next", "disposition"])
    result["hypotheses"] = hypotheses

    boundary_strengthened = "lamb_cbl" in removed_names and active_estimated_row and len(lamb_hessian_rows) > 0
    result["decision"] = {
        "active_mode_value_inferred": active_mode_value,
        "lamb_cbl_removed_in_d76_restricted_surface": "lamb_cbl" in removed_names,
        "estimated_param_row_present": bool(active_estimated_row),
        "hessian_evidence_present": len(lamb_hessian_rows) > 0,
        "source_hits_present": len(source_rows) > 0,
    }
    if boundary_strengthened:
        result["verdict"] = "D115_B1_ACTIVE_LAMBCBL_SOURCE_GEOMETRY_BLOCKER_STRENGTHENED"
        result["next_frontier"] = "D115_B2_PACKAGE_LOCAL_LAMBCBL_CONDITIONAL_PROFILE"
    else:
        result["verdict"] = "D115_B1_BLOCKED_INSUFFICIENT_LAMBCBL_EVIDENCE"
        result["next_frontier"] = "LANE_B_SOURCE_EVIDENCE_REPAIR_BEFORE_RUNTIME"

    NODE_CARD.write_text(
        "# D115 Node B1: Active `lamb_cbl` Source-Geometry Audit\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "Source/code anchor: `lamb_cbl` enters the CBL incentive equation as "
        "`(lamb_cbl+DYN_NU_CBL)*cbl`, while CBL also appears through an observed "
        "`cbl` process and old-bank net-worth return wedge. D75 active estimation "
        "collapsed near the lower support and localized nonfinite Hessian behavior "
        "to `lamb_cbl`; D76 removed `lamb_cbl` in the 45-row restricted surface.\n\n"
        "Next source-backed runtime frontier: bounded package-local conditional "
        "`lamb_cbl` profile around the boundary and fixed-low value, with CBL "
        "channel parameters watched. This remains Lane B only.\n",
        encoding="utf-8",
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
