#!/usr/bin/env python3
"""Export D161 binding-dominant event payloads for a future comparator."""

from __future__ import annotations

import csv
import json
import math
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D153 = FOUNDATION / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D157 = FOUNDATION / "bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29"
D161 = FOUNDATION / "bgs_d161_binding_inequality_comparator_preflight_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d162_event_level_binding_inequality_payload_plan_2026_06_29.md"
D153_EVENTS = D153 / "run/d153_obc_flag_events.tsv"
D157_EVENTS = D157 / "run/d157_flag_event_tolerance_ledger.tsv"
D161_RESULT = D161 / "run/d161_binding_inequality_comparator_preflight_result.json"
D161_BINDING = D161 / "run/d161_binding_dominant_event_summary.tsv"

PAYLOAD_TSV = RUN / "d162_event_level_binding_payload.tsv"
MANIFEST_JSON = RUN / "d162_event_level_binding_payload_manifest.json"
SELFCHECK_JSON = RUN / "d162_event_level_binding_payload_selfcheck.json"
RESULT_JSON = RUN / "d162_event_level_binding_payload_result.json"
PHASE_RESULT = PKG / "d162_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d162.md"
GAP_LEDGER = PKG / "d162_gap_ledger_update.md"
NEXT_NODE_MD = PKG / "d162_next_comparator_input_contract.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def as_float(value: Any) -> float | None:
    try:
        out = float(value)
    except Exception:
        return None
    if not math.isfinite(out):
        return None
    return out


def key(row: dict[str, str]) -> tuple[str, str, str, str]:
    return (str(row.get("rank", "")), str(row.get("mask", "")), str(row.get("horizon", "")), str(row.get("date", "")))


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D162",
        "objective": "event-level binding-inequality payload export",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_exact_obc_validation_claim",
            "no_independent_comparator_yet",
            "no_paper_error_accusation",
            "no_source_yaml_data_model_package_edits",
            "no_unbounded_mcmc",
            "no_final_committee_ready_report",
        ],
    }
    required = [PLAN, D153_EVENTS, D157_EVENTS, D161_RESULT, D161_BINDING]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D162_BLOCKED_MISSING_INPUTS",
                "missing": [rel(path) for path in missing],
                "run_seconds": round(time.time() - started, 3),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    d153_rows = {key(row): row for row in read_tsv(D153_EVENTS)}
    d157_rows = {key(row): row for row in read_tsv(D157_EVENTS)}
    d161_result = json.loads(D161_RESULT.read_text(encoding="utf-8"))
    d161_binding = read_tsv(D161_BINDING)

    payload_rows: list[dict[str, Any]] = []
    missing_d153 = 0
    missing_d157 = 0
    for idx, event in enumerate(d161_binding, start=1):
        event_key = key(event)
        d153 = d153_rows.get(event_key)
        d157 = d157_rows.get(event_key)
        if d153 is None:
            missing_d153 += 1
        if d157 is None:
            missing_d157 += 1
        best_binding_margin = as_float(event.get("best_binding_margin_f4", ""))
        payload_rows.append(
            {
                "payload_event_id": f"d162_binding_event_{idx:04d}",
                "rank": event.get("rank", ""),
                "mask": event.get("mask", ""),
                "mask_semantics": event.get("mask_semantics", ""),
                "horizon": event.get("horizon", ""),
                "date": event.get("date", ""),
                "returned_l": event.get("returned_l", ""),
                "returned_k": event.get("returned_k", ""),
                "best_pair": event.get("best_pair", ""),
                "best_l": event.get("best_l", ""),
                "best_k": event.get("best_k", ""),
                "best_violation_score": event.get("best_violation_score", ""),
                "best_binding_margin_f4": event.get("best_binding_margin_f4", ""),
                "binding_condition_required_sign": ">=0",
                "binding_failure": best_binding_margin is not None and best_binding_margin < 0,
                "x_bar": d153.get("x_bar", "") if d153 else d157.get("x_bar", "") if d157 else "",
                "state_r": d153.get("state_r", "") if d153 else "",
                "state_rn": d153.get("state_rn", "") if d153 else "",
                "state_y": d153.get("state_y", "") if d153 else "",
                "state_pi": d153.get("state_pi", "") if d153 else "",
                "state_excess_return_b": d153.get("state_excess_return_b", "") if d153 else "",
                "shock_e_r": d153.get("shock_e_r", "") if d153 else "",
                "shock_e_cbl": d153.get("shock_e_cbl", "") if d153 else "",
                "shock_e_qe_b": d153.get("shock_e_qe_b", "") if d153 else "",
                "shock_e_qe_k": d153.get("shock_e_qe_k", "") if d153 else "",
                "d153_context_available": d153 is not None,
                "d157_context_available": d157 is not None,
                "d153_best_margin_f4": d153.get("best_margin_f4_binding_condition", "") if d153 else "",
                "d157_best_margin_f4": d157.get("best_margin_f4_binding_condition", "") if d157 else "",
                "payload_limit": "summary_state_shock_context_only_not_full_vector",
            }
        )

    fields = [
        "payload_event_id",
        "rank",
        "mask",
        "mask_semantics",
        "horizon",
        "date",
        "returned_l",
        "returned_k",
        "best_pair",
        "best_l",
        "best_k",
        "best_violation_score",
        "best_binding_margin_f4",
        "binding_condition_required_sign",
        "binding_failure",
        "x_bar",
        "state_r",
        "state_rn",
        "state_y",
        "state_pi",
        "state_excess_return_b",
        "shock_e_r",
        "shock_e_cbl",
        "shock_e_qe_b",
        "shock_e_qe_k",
        "d153_context_available",
        "d157_context_available",
        "d153_best_margin_f4",
        "d157_best_margin_f4",
        "payload_limit",
    ]
    write_tsv(PAYLOAD_TSV, payload_rows, fields)

    expected = int(d161_result.get("binding_dominant_official_event_count") or 0)
    exported = len(payload_rows)
    negative_margin_count = sum(1 for row in payload_rows if row["binding_failure"])
    source_context_count = sum(1 for row in payload_rows if row["d153_context_available"])
    d157_context_count = sum(1 for row in payload_rows if row["d157_context_available"])
    selfcheck = {
        "expected_d161_binding_events": expected,
        "exported_payload_events": exported,
        "event_count_match": exported == expected,
        "negative_binding_margin_count": negative_margin_count,
        "all_exported_events_have_negative_binding_margin": negative_margin_count == exported,
        "d153_context_count": source_context_count,
        "d157_context_count": d157_context_count,
        "missing_d153_context_count": missing_d153,
        "missing_d157_context_count": missing_d157,
        "selfcheck_pass": exported == expected and negative_margin_count == exported and d157_context_count == exported,
    }
    SELFCHECK_JSON.write_text(json.dumps(selfcheck, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    manifest = {
        "phase": "D162",
        "git_commit": result["git_commit"],
        "plan": rel(PLAN),
        "payload": rel(PAYLOAD_TSV),
        "selfcheck": rel(SELFCHECK_JSON),
        "inputs": {
            "d153_events": rel(D153_EVENTS),
            "d157_events": rel(D157_EVENTS),
            "d161_result": rel(D161_RESULT),
            "d161_binding_events": rel(D161_BINDING),
        },
        "payload_limit": "D162 exports summary state/shock context from D153 where available and event-level margin fields from D161/D157. It does not export full state vectors.",
        "nonclaims": result["non_claims"],
    }
    MANIFEST_JSON.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    verdict = (
        "D162_EVENT_LEVEL_BINDING_PAYLOAD_EXPORTED_SELF_CHECK_PASS"
        if selfcheck["selfcheck_pass"]
        else "D162_EVENT_LEVEL_BINDING_PAYLOAD_EXPORTED_WITH_CONTEXT_LIMITS"
    )
    result.update(
        {
            "verdict": verdict,
            "payload": rel(PAYLOAD_TSV),
            "manifest": rel(MANIFEST_JSON),
            "selfcheck": rel(SELFCHECK_JSON),
            **selfcheck,
            "run_seconds": round(time.time() - started, 3),
        }
    )

    NEXT_NODE_MD.write_text(
        "\n".join(
            [
                "# D162 Next Comparator Input Contract",
                "",
                "A future event-level comparator should read:",
                "",
                f"`{rel(PAYLOAD_TSV)}`",
                "",
                "For each row, it should evaluate the same binding inequality:",
                "",
                "```text",
                "check_cnst(bmat, bterm, 4, l, k, q) - x_bar >= 0",
                "```",
                "",
                "Required comparator behavior:",
                "",
                "1. Preserve `payload_event_id`, mask, horizon, date, and candidate pair.",
                "2. Use the same lower-bound threshold `x_bar` and same event timing convention.",
                "3. Report whether the independent event-level inequality has the same sign as `best_binding_margin_f4`.",
                "4. Do not escalate to full-path counterfactual validation until event-level signs are understood.",
                "",
                "Known payload limitation:",
                "",
                "D162 exports summary state/shock context where D153 provides it. It does not yet export full state vectors or the full `q` vector. If the independent comparator needs the full vector, D163 should regenerate and export those arrays directly from the B16 wrapper.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D162 Phase Result",
                "",
                f"Verdict: `{verdict}`",
                "",
                "D162 exported an event-level payload for the binding-dominant official-mask OBC failures.",
                "",
                "Self-check:",
                f"- expected D161 binding events: `{expected}`",
                f"- exported payload events: `{exported}`",
                f"- negative binding margin count: `{negative_margin_count}`",
                f"- D153 summary context count: `{source_context_count}`",
                f"- D157 context count: `{d157_context_count}`",
                f"- self-check pass: `{selfcheck['selfcheck_pass']}`",
                "",
                "Artifacts:",
                f"- `{rel(PAYLOAD_TSV)}`",
                f"- `{rel(MANIFEST_JSON)}`",
                f"- `{rel(SELFCHECK_JSON)}`",
                f"- `{rel(NEXT_NODE_MD)}`",
                "",
                "Nonclaims:",
                "- no exact-OBC validation",
                "- no independent comparator yet",
                "- no final committee-ready report",
                "",
            ]
        ),
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D162",
                "",
                "Bottom line:",
                "",
                "We now have an event-level payload for the binding-dominant official-mask failures. It preserves the event identity, mask semantics, candidate pair, threshold, binding margin, and available state/shock context.",
                "",
                "Result:",
                f"- Exported events: `{exported}`.",
                f"- Expected events from D161: `{expected}`.",
                f"- All exported events have negative binding margins: `{negative_margin_count == exported}`.",
                f"- Self-check pass: `{selfcheck['selfcheck_pass']}`.",
                "",
                "Important limitation:",
                "",
                "The payload exports summary state/shock context, not the full `q` vector. If the independent comparator needs full-vector equality, the next step is D163: regenerate and export the full pre-state, masked shock vector, and `q` arrays from the B16 wrapper for the same payload IDs.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D162 Gap Ledger Update",
                "",
                "| gap | D162 status | next action |",
                "| --- | --- | --- |",
                f"| event-level binding payload | `{verdict}` | use payload for comparator design |",
                "| full vector comparator input | still open | D163 should export full pre-state/shock/q arrays if needed |",
                "| exact-OBC validation | still open | event-level comparator required before full-path validation |",
                "| committee-ready final report | still open | no change to D159 nonclaim boundary |",
                "",
            ]
        ),
        encoding="utf-8",
    )

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if selfcheck["selfcheck_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
