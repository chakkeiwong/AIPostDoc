#!/usr/bin/env python3
"""D303 OBC no-local-reopening-route boundary certificate."""

from __future__ import annotations

import csv
import hashlib
import json
import platform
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

PLAN = ROOT / "docs/plans/bgs_d303_obc_no_local_reopening_route_boundary_plan_2026_07_02.md"
D261_RESULT = BASE / "bgs_d261_official_mask_timing_shift_exact_obc_probe_2026_06_30/run/d261_official_mask_timing_shift_exact_obc_probe_result.json"
D286_RESULT = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01/run/d286_active_lambda_fresh_extraction_obc_gate_result.json"
D290_RESULT = BASE / "bgs_d290_post_d286_obc_boundary_certificate_2026_07_02/run/d290_post_d286_obc_boundary_certificate_result.json"
D290_CONDITIONS = BASE / "bgs_d290_post_d286_obc_boundary_certificate_2026_07_02/run/d290_obc_reopening_conditions.tsv"
D294_RESULT = BASE / "bgs_d294_obc_reopening_sensitivity_no_go_2026_07_02/run/d294_obc_reopening_sensitivity_no_go_result.json"
D294_GATE = BASE / "bgs_d294_obc_reopening_sensitivity_no_go_2026_07_02/run/d294_obc_reopening_gate_matrix.tsv"
D294_MASKS = BASE / "bgs_d294_obc_reopening_sensitivity_no_go_2026_07_02/run/d294_mask_failure_summary.tsv"
D294_RATIOS = BASE / "bgs_d294_obc_reopening_sensitivity_no_go_2026_07_02/run/d294_approximation_ratio_probe.tsv"

RESULT_JSON = RUN / "d303_obc_no_local_reopening_route_boundary_result.json"
ROUTE_TSV = RUN / "d303_obc_route_matrix.tsv"
REQUIRED_TSV = RUN / "d303_required_external_evidence.tsv"
CERTIFICATE = PKG / "committee_obc_no_local_reopening_route_certificate_d303.md"
PHASE_RESULT = PKG / "d303_phase_result.md"
GAP_LEDGER = PKG / "d303_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d303.md"
NODE_CARD = NODE_DIR / "d303_node_001_obc_no_local_route.md"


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


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def build_route_rows() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    d290_conditions = read_tsv(D290_CONDITIONS)
    d294_gate = read_tsv(D294_GATE)
    d294_by_route = {row["route"].split()[0]: row for row in d294_gate}
    d290_by_condition = {row["condition_id"]: row for row in d290_conditions}
    rows = [
        {
            "route_id": "R1",
            "route": "pydsge-internal exact replay on selected active-lambda surface",
            "current_status": d294_by_route.get("R1", {}).get("status", d290_by_condition.get("R1", {}).get("current_status", "unknown")),
            "evidence": d294_by_route.get("R1", {}).get("evidence", d290_by_condition.get("R1", {}).get("current_status", "")),
            "local_action_left": "none_without_zero_official_events_or_corrected_mask",
            "required_external_or_new_evidence": "exact replay with zero official-mask no-exact-candidate events or source-backed corrected mask object",
        },
        {
            "route_id": "R2",
            "route": "simple timing-shift rescue",
            "current_status": d294_by_route.get("R2", {}).get("status", "unknown"),
            "evidence": d294_by_route.get("R2", {}).get("evidence", ""),
            "local_action_left": "none_simple_shift_exhausted",
            "required_external_or_new_evidence": "timing-aware independent comparator, not another simple shift",
        },
        {
            "route_id": "R3",
            "route": "stronger horizon/search sensitivity",
            "current_status": d294_by_route.get("R3", {}).get("status", "unknown"),
            "evidence": d294_by_route.get("R3", {}).get("evidence", ""),
            "local_action_left": "none_existing_stronger_search_reinforces_blocker",
            "required_external_or_new_evidence": "a different accepted exact solver/comparator or corrected mask object",
        },
        {
            "route_id": "R4",
            "route": "quantitative approximation-error bound",
            "current_status": d294_by_route.get("R4", {}).get("status", "unknown"),
            "evidence": d294_by_route.get("R4", {}).get("evidence", ""),
            "local_action_left": "none_diagnostic_ratios_are_not_same_object_bounds",
            "required_external_or_new_evidence": "same-object exact-vs-approximation error bound for headline effects at selected dates",
        },
        {
            "route_id": "R5",
            "route": "source-backed corrected official mask object",
            "current_status": d294_by_route.get("R5", {}).get("status", "unknown"),
            "evidence": d294_by_route.get("R5", {}).get("evidence", ""),
            "local_action_left": "none_current_public_route_has_no_corrected_object",
            "required_external_or_new_evidence": "official/source correction identifying a different mask object, followed by rerun",
        },
        {
            "route_id": "R6",
            "route": "independent timing-aware Dynare/OccBin comparator",
            "current_status": d294_by_route.get("R6", {}).get("status", "unknown"),
            "evidence": d294_by_route.get("R6", {}).get("evidence", ""),
            "local_action_left": "none_without_building_new_comparator",
            "required_external_or_new_evidence": "timing-aware comparator implementing official masks and headline quantities with accepted exactness checks",
        },
    ]
    required = [
        {
            "evidence_id": row["route_id"],
            "required_evidence": row["required_external_or_new_evidence"],
            "why_needed": row["route"],
            "current_boundary": row["current_status"],
        }
        for row in rows
    ]
    return rows, required


def write_markdown(result: dict[str, Any], rows: list[dict[str, Any]], required: list[dict[str, Any]]) -> None:
    verdict = result["verdict"]
    route_lines = "\n".join(
        f"| {row['route_id']} | {row['route']} | {row['current_status']} | {row['local_action_left']} |"
        for row in rows
    )
    required_lines = "\n".join(
        f"| {row['evidence_id']} | {row['required_evidence']} |"
        for row in required
    )
    CERTIFICATE.write_text(
        f"""# D303 OBC No-Local-Reopening-Route Certificate

Date: 2026-07-02

Verdict:

```text
{verdict}
```

D303 certifies that the current package-local OBC lane has no legitimate local
reopening route left after D261, D286, D290, and D294. This is a boundary
certificate, not an OBC success claim.

| route | description | current status | local action left |
| --- | --- | --- | --- |
{route_lines}

## Required Evidence To Reopen

| id | required evidence |
| --- | --- |
{required_lines}

Nonclaims: no final BGS truth, no paper-error claim, no accepted OBC
approximation, no structural QE/CBL effect-size validation, and no claim that
private or corrected official materials do not exist.
""",
        encoding="utf-8",
    )
    PHASE_RESULT.write_text(
        f"# D303 Phase Result\n\nVerdict: `{verdict}`.\n\nNo further package-local OBC tweak is justified by the current evidence. The next blocker-facing work should move to Appendix I--L, posterior protocol, or building a genuinely independent timing-aware comparator.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        f"# D303 Gap Ledger Update\n\nVerdict: `{verdict}`.\n\nOBC remains blocked. Required reopening evidence is listed in `{rel(REQUIRED_TSV)}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"# Senior-PI Readout D303\n\nVerdict: `{verdict}`.\n\nD303 closes the local OBC-reopening loop. Continuing with another simple local OBC tweak would repeat exhausted evidence. Productive next work is Appendix I--L same-object construction, posterior protocol, or a real independent timing-aware comparator.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"# D303 Node 001: OBC No Local Route\n\nVerdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    for path in [RUN, NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    required_inputs = [PLAN, D261_RESULT, D286_RESULT, D290_RESULT, D290_CONDITIONS, D294_RESULT, D294_GATE, D294_MASKS, D294_RATIOS]
    missing = [rel(path) for path in required_inputs if not path.exists()]
    result: dict[str, Any] = {
        "phase": "D303",
        "objective": "OBC no-local-reopening-route boundary after D290/D294",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_accepted_obc_approximation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_private_material_absence_claim",
        ],
    }
    if missing:
        result.update({"verdict": "D303_OBC_BOUNDARY_REVIEW_BLOCKED", "missing_inputs": missing})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1

    d261 = read_json(D261_RESULT)
    d286 = read_json(D286_RESULT)
    d290 = read_json(D290_RESULT)
    d294 = read_json(D294_RESULT)
    rows, required = build_route_rows()
    route_open = [row for row in rows if str(row["current_status"]).lower() in {"pass", "available", "met"}]
    if route_open:
        verdict = "D303_OBC_REOPENING_ROUTE_FOUND"
        next_frontier = "execute available OBC reopening route before moving blockers"
    else:
        verdict = "D303_OBC_NO_LOCAL_REOPENING_ROUTE_CERTIFIED"
        next_frontier = "move to Appendix I-L same-object route, posterior protocol, or build independent timing-aware comparator"
    write_tsv(ROUTE_TSV, rows, ["route_id", "route", "current_status", "evidence", "local_action_left", "required_external_or_new_evidence"])
    write_tsv(REQUIRED_TSV, required, ["evidence_id", "required_evidence", "why_needed", "current_boundary"])
    result.update(
        {
            "verdict": verdict,
            "route_open_count": len(route_open),
            "route_count": len(rows),
            "next_frontier": next_frontier,
            "summary": {
                "d261_verdict": d261.get("verdict"),
                "d286_verdict": d286.get("verdict"),
                "d290_verdict": d290.get("verdict"),
                "d294_verdict": d294.get("verdict"),
            },
            "artifacts": {
                "route_matrix": rel(ROUTE_TSV),
                "required_external_evidence": rel(REQUIRED_TSV),
                "certificate": rel(CERTIFICATE),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
            },
            "hashes": {
                "d290_conditions_sha256": sha256(D290_CONDITIONS),
                "d294_gate_sha256": sha256(D294_GATE),
                "d294_masks_sha256": sha256(D294_MASKS),
                "d294_ratios_sha256": sha256(D294_RATIOS),
            },
            "wall_time_seconds": time.time() - start,
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result, rows, required)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if verdict == "D303_OBC_NO_LOCAL_REOPENING_ROUTE_CERTIFIED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
