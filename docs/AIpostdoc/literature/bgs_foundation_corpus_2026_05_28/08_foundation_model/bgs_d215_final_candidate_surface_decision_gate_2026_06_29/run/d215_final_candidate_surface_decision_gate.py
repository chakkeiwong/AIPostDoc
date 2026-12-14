#!/usr/bin/env python3
"""D215 final candidate surface decision gate."""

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
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D118 = FOUNDATION / "bgs_d118_active_lamb_cbl_model_design_decision_package_2026_06_27/d118_phase_close_record.md"
D120 = FOUNDATION / "bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27/d120_phase_close_record.md"
D131_AUDIT = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_source_code_continuation_audit_result.json"
D131_CBL = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_cbl_five_object_node_table.tsv"
D131_FULL54 = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_full54_removed_row_disposition.tsv"
D131_NO_CBL_SETUP = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27/run/d131_no_cbl_setup_probe_result.json"
D136 = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/d136_phase_close_record.md"
D139A = FOUNDATION / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/d139a_phase_result.md"
D211 = FOUNDATION / "bgs_d211_final_candidate_surface_gate_2026_06_29/d211_phase_result.md"
D214 = FOUNDATION / "bgs_d214_committee_six_blocker_gate_after_d213_2026_06_29/d214_phase_result.md"

MATRIX_TSV = RUN / "d215_candidate_surface_decision_matrix.tsv"
RESULT_JSON = RUN / "d215_final_candidate_surface_decision_gate_result.json"
NODE_CARD = NODE_CARDS / "d215_node_001_final_candidate_surface_decision.md"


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


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    started = time.time()
    for path in (RUN, NODE_CARDS):
        path.mkdir(parents=True, exist_ok=True)

    required = [D118, D120, D131_AUDIT, D131_CBL, D131_FULL54, D131_NO_CBL_SETUP, D136, D139A, D211, D214]
    missing = [rel(path) for path in required if not path.exists()]

    result: dict[str, Any] = {
        "phase": "D215",
        "objective": "final candidate surface decision gate",
        "git_commit": subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(ROOT),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        ).stdout.strip(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_final_bgs_truth",
            "no_committee_ready_publication_grade_replication_report",
            "no_posterior_validity",
            "no_full54_restoration",
            "no_active_lamb_cbl_repair",
            "no_qe_cbl_headline_replication",
            "no_source_yaml_data_model_edit",
        ],
    }

    if missing:
        result["verdict"] = "D215_BLOCKED_MISSING_INPUTS"
        result["missing_inputs"] = missing
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    d131_audit = read_json(D131_AUDIT)
    d131_no_cbl = read_json(D131_NO_CBL_SETUP)

    rows = [
        {
            "surface": "limited B16 bridge",
            "source_status": "source-backed restricted/runtime lane with explicit active-CBL/full-54 nonclaims",
            "code_status": "strongest current executable bridge; D136 strong-tau diagnostic with limits; D139A pydsge-Dynare same-surface likelihood residual about 0.0535; D213/D214 clean selected-point Dynare synthetic harness",
            "promotion_decision": "do_not_promote_to_final_bgs_candidate_yet",
            "veto_or_limit": "D211/D214 keep final-candidate, posterior, OBC/effect-size, regeneration, and synthetic validation gates open",
            "next_legitimate_action": "treat as current best limited bridge, or open a final-surface defense package before posterior/equivalent validation",
        },
        {
            "surface": "ordinary active lamb_cbl/full-54 restoration",
            "source_status": "source-blocked as ordinary interior active parameter",
            "code_status": "D118 rejects active lamb_cbl in main posterior lane; D120 rejects new active runtime branch; D131 H1-H3 source-blocked",
            "promotion_decision": "blocked_not_final_candidate",
            "veto_or_limit": "five-object CBL contract unresolved; full54 shock rows require sampler/method geometry repair",
            "next_legitimate_action": "only boundary-aware prior/likelihood contract or model-change derivation, not blind runtime",
        },
        {
            "surface": "D131 no-CBL observable robustness branch",
            "source_status": "Appendix-J-style robustness target, not main Section 5 target",
            "code_status": f"{d131_no_cbl.get('verdict')} with ndim={d131_no_cbl.get('ndim')} and mechanics_status={d131_no_cbl.get('mechanics_status')}",
            "promotion_decision": "robustness_candidate_only_not_final_section5_candidate",
            "veto_or_limit": "removes CBL observable/state and changes empirical target relative to main BGS Section 5",
            "next_legitimate_action": "separate PI/scientific decision package if using as robustness comparison; not final replacement without explicit target change",
        },
        {
            "surface": "joint lamb_cbl/NU_CBL reparameterization",
            "source_status": "model-change candidate only",
            "code_status": "no runtime authorized or executed",
            "promotion_decision": "model_change_needed_not_candidate",
            "veto_or_limit": "requires new prior on total CBL coefficient and inverse mapping; not current source-faithful BGS reconstruction",
            "next_legitimate_action": "derive algebra and model-change contract before any runtime",
        },
    ]
    write_tsv(
        MATRIX_TSV,
        rows,
        ["surface", "source_status", "code_status", "promotion_decision", "veto_or_limit", "next_legitimate_action"],
    )

    promotable = [row for row in rows if row["promotion_decision"].startswith("promote")]
    result["matrix_tsv"] = rel(MATRIX_TSV)
    result["input_verdicts"] = {
        "d131_audit": d131_audit.get("verdict"),
        "d131_no_cbl_setup": d131_no_cbl.get("verdict"),
    }
    result["candidate_surfaces_considered"] = len(rows)
    result["promotable_surfaces"] = [row["surface"] for row in promotable]
    result["decision"] = {
        "selected_final_candidate_exists": bool(promotable),
        "current_best_executable_surface": "limited B16 bridge",
        "limited_b16_committee_status": "current_best_limited_bridge_not_final_candidate",
        "next_frontier": "final_surface_defense_package_or_posterior_validation_only_after_surface_decision",
    }
    result["verdict"] = "D215_NO_CURRENT_SURFACE_PROMOTABLE_TO_FINAL_BGS_CANDIDATE"
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D215 Node: Final Candidate Surface Decision\n\n"
        f"Verdict: `{result['verdict']}`.\n\n"
        "The limited-B16 bridge remains the current best executable bridge, but no current surface is "
        "promotable to selected final BGS candidate for committee submission. Active CBL/full-54 is "
        "source-blocked; no-CBL is a robustness branch, not a main Section 5 replacement.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
