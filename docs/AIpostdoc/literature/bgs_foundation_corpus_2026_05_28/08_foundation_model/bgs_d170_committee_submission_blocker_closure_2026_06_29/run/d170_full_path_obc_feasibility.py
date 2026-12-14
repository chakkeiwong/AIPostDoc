#!/usr/bin/env python3
"""D170-C full-path OBC comparator feasibility audit."""

from __future__ import annotations

import csv
import json
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"

D157_ASSETS = BASE / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29" / "run/d157_comparator_asset_status.tsv"
D157_HORIZON = BASE / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29" / "run/d157_horizon_exactness_summary.tsv"
D164_RESULT = BASE / "bgs_d164_independent_event_binding_sign_comparator_2026_06_29" / "run/d164_independent_event_binding_sign_comparator_result.json"
D165_SELF = BASE / "bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29" / "run/d165_event_margin_vector_mismatch_reconciliation_selfcheck.json"
D167_SELF = BASE / "bgs_d167_q_vector_timing_source_audit_2026_06_29" / "run/d167_q_vector_timing_source_audit_selfcheck.json"
D140_COUNTERFACTUALS = BASE / "bgs_d140_published_counterfactual_target_preflight_2026_06_28" / "author_code_witnesses/counterfactuals.py"

RESULT_JSON = RUN / "d170_full_path_obc_feasibility_result.json"
ROUTE_TSV = RUN / "d170_full_path_obc_route_decision.tsv"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def git_commit() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True).strip()
    except Exception:
        return "UNKNOWN"


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)

    assets = read_tsv(D157_ASSETS)
    horizon = read_tsv(D157_HORIZON)
    d164 = read_json(D164_RESULT)
    d165 = read_json(D165_SELF)
    d167 = read_json(D167_SELF)

    bgs_dynare_occbin = [
        row for row in assets
        if row.get("has_occbin_constraints") == "True" and row.get("has_bgs_qe_shocks") == "True"
    ]
    accepted_bgs_dynare_occbin = [
        row for row in bgs_dynare_occbin
        if "NOT_ACCEPTED" not in row.get("status", "") and "CANDIDATE" not in row.get("status", "")
    ]
    generic_occbin = [
        row for row in assets
        if row.get("has_occbin_constraints") == "True" and row.get("has_bgs_qe_shocks") != "True"
    ]
    bgs_dynare_no_occbin = [
        row for row in assets
        if row.get("has_bgs_qe_shocks") == "True" and row.get("has_occbin_constraints") != "True"
    ]
    exact_event_count = int(d164.get("events_with_exact_candidate", -1))
    event_count = int(d164.get("event_count", 0))
    q_timing_pass = bool(d167.get("selfcheck_pass") or d167.get("all_q_reconstructions_match"))
    active_margin_pass = bool(d165.get("accepted_narrow_event_level_claim") or d165.get("max_active_margin_error") == 0)

    path_all_finite = sum(1 for row in horizon if row.get("path_all_finite") == "True")
    flag_rows = sum(int(float(row.get("flag_event_count") or 0)) for row in horizon)
    zero_exact_rows = sum(int(float(row.get("zero_exact_candidate_flag_count") or 0)) for row in horizon)

    route_rows = [
        {
            "route": "pydsge_internal_exact_spell_replay",
            "feasibility": "best_next_route",
            "evidence": (
                f"D153-D167 already export source-timing-faithful pydsge selector states; "
                f"event_count={event_count}; exact_candidates={exact_event_count}; q_timing_pass={q_timing_pass}."
            ),
            "blocker": "needs whole-path replay contract, not just event rows",
            "next_step": "Build D171/D172 forced official-mask path audit that records every transition's returned (l,k,flag), candidate exactness, and effect-size eligibility.",
        },
        {
            "route": "dynare_occbin_comparator",
            "feasibility": "not_ready_without_reviving_and_auditing_candidate_family",
            "evidence": f"BGS-like Dynare OccBin candidate count={len(bgs_dynare_occbin)}; accepted comparator count={len(accepted_bgs_dynare_occbin)}; generic OccBin examples={len(generic_occbin)}; BGS no-OccBin mods={len(bgs_dynare_no_occbin)}.",
            "blocker": "existing BGS-like OccBin .mod files are historical candidates, not accepted full-path counterfactual comparators",
            "next_step": "Only pursue after a separate Dynare/OccBin revival plan that maps the candidate to B16/current source equations, masks, shocks, and effect-size targets.",
        },
        {
            "route": "approximation_only_boundary",
            "feasibility": "valid_committee_nonclaim_if_no_new_comparator",
            "evidence": f"D157 path rows={len(horizon)} finite_rows={path_all_finite} flag_events_sum={flag_rows} zero_exact_sum={zero_exact_rows}.",
            "blocker": "does not validate official effect sizes as structural OBC effects",
            "next_step": "Use as report boundary only if D171/D172 full-path replay is infeasible or remains failing.",
        },
    ]
    write_tsv(ROUTE_TSV, route_rows, ["route", "feasibility", "evidence", "blocker", "next_step"])

    result = {
        "phase": "D170-C",
        "verdict": "D170_C_FULL_PATH_OBC_FEASIBILITY_PYDSGE_INTERNAL_REPLAY_NOMINATED",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version,
        "platform": platform.platform(),
        "wall_seconds": round(time.time() - started, 6),
        "route_decision_tsv": rel(ROUTE_TSV),
        "bgs_dynare_occbin_count": len(bgs_dynare_occbin),
        "accepted_bgs_dynare_occbin_count": len(accepted_bgs_dynare_occbin),
        "generic_occbin_count": len(generic_occbin),
        "bgs_dynare_without_occbin_count": len(bgs_dynare_no_occbin),
        "event_count": event_count,
        "events_with_exact_candidate": exact_event_count,
        "q_timing_pass": q_timing_pass,
        "active_margin_pass": active_margin_pass,
        "horizon_rows": len(horizon),
        "horizon_path_all_finite_rows": path_all_finite,
        "horizon_flag_event_sum": flag_rows,
        "horizon_zero_exact_candidate_sum": zero_exact_rows,
        "author_counterfactual_code_exists": D140_COUNTERFACTUALS.exists(),
        "next_frontier": "D171/D172 pydsge-internal full-path official-mask replay with transition-by-transition exactness ledger; Dynare/OccBin comparator requires separate revival/audit plan for historical candidate .mod files.",
        "nonclaims": [
            "no_full_path_exact_obc_validation_yet",
            "no_official_effect_size_validation",
            "no_committee_submission_readiness",
            "no_paper_error_accusation",
            "no_source_yaml_data_model_edit",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
