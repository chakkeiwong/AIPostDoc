#!/usr/bin/env python3
"""D200 join D199 effect extrema to official-mask OBC failure dates."""

from __future__ import annotations

import csv
import json
import math
import platform
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D199 = FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29"
D160 = FOUNDATION / "bgs_d160_official_mask_obc_failure_classifier_2026_06_29"
D165 = FOUNDATION / "bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d200_d199_effect_extrema_obc_veto_overlap_plan_2026_06_29.md"
RESULT_JSON = RUN / "d200_d199_effect_extrema_obc_veto_overlap_result.json"
OVERLAP_TSV = RUN / "d200_effect_extrema_obc_overlap.tsv"
SUMMARY_TSV = RUN / "d200_effect_extrema_obc_overlap_summary.tsv"
PHASE_RESULT = PKG / "d200_phase_result.md"
GAP_LEDGER = PKG / "d200_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d200.md"
NODE_CARD = PKG / "node_cards/d200_node_001_effect_extrema_obc_veto_overlap.md"

D199_DRAW = D199 / "run/d199_independent_draw_level_headlines.tsv"
D199_COMPARE = D199 / "run/d199_d140_comparison.tsv"
D160_DATES = D160 / "run/d160_flagged_date_summary.tsv"
D165_EVENTS = D165 / "run/d165_event_level_reconciliation_summary.tsv"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def parse_float(value: str) -> float:
    try:
        return float(value)
    except Exception:
        return math.nan


def selected_extremum(row: dict[str, str]) -> tuple[str, str, float]:
    target = row["target"]
    if target in {"Infl", "c"}:
        return "min", row["mean_min_date"], parse_float(row["mean_min"])
    return "max", row["mean_max_date"], parse_float(row["mean_max"])


def d160_by_date(rows: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    out: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        out[row["date"]].append(row)
    return out


def d165_by_date(rows: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    out: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        out[row["date"]].append(row)
    return out


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    text = [
        "# D200 Phase Result: D199 Effect-Extrema OBC Veto Overlap",
        "",
        f"Verdict: `{result.get('verdict')}`",
        "",
        result.get("interpretation", ""),
        "",
        "Evidence:",
        f"- Overlap table: `{rel(OVERLAP_TSV)}`.",
        f"- Target summary: `{rel(SUMMARY_TSV)}`.",
        "",
        "Nonclaims:",
        "- no final structural counterfactual replication",
        "- no committee readiness",
        "- no paper-error claim",
        "- no posterior claim",
        "- no source YAML/data/model edits",
        "",
        "Next nodes:",
        *(f"- {item}" for item in result.get("next_nodes", [])),
        "",
    ]
    PHASE_RESULT.write_text("\n".join(text), encoding="utf-8")
    GAP_LEDGER.write_text(
        "\n".join([
            "# D200 Gap Ledger Update",
            "",
            "| blocker | D200 status | next action |",
            "| --- | --- | --- |",
            "| independent regeneration | D199 extrema localized against OBC failure dates | do not expand sample as publication evidence before OBC veto is resolved |",
            "| official effect-size validation | overlap reinforces structural-veto boundary if verdict is overlap pass | exact comparator or defended approximation required |",
            "| full-path exact OBC comparator | event-level no-exact-candidate evidence remains active on overlapping dates | continue timing/exact-regime work |",
            "",
        ]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join([
            "# Senior PI Readout: D200",
            "",
            result.get("interpretation", ""),
            "",
        ]),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join([
            "# D200 Node 001: Effect Extrema OBC Veto Overlap",
            "",
            f"Verdict: `{result.get('verdict')}`",
            "",
            result.get("interpretation", ""),
            "",
        ]),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D200",
        "objective": "join D199 headline-style extrema to official-mask OBC failure ledgers",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_final_structural_counterfactual_replication",
            "no_committee_readiness",
            "no_paper_error_claim",
            "no_posterior_claim",
            "no_source_yaml_data_model_edits",
        ],
    }
    try:
        missing = [rel(path) for path in [PLAN, D199_DRAW, D199_COMPARE, D160_DATES, D165_EVENTS] if not path.exists()]
        if missing:
            result["verdict"] = "D200_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            result["next_nodes"] = ["restore missing D199/D160/D165 inputs"]
            write_records(result)
            return 1

        draw_rows = read_tsv(D199_DRAW)
        compare_rows = read_tsv(D199_COMPARE)
        d160_rows = read_tsv(D160_DATES)
        d165_rows = read_tsv(D165_EVENTS)
        d160 = d160_by_date(d160_rows)
        d165 = d165_by_date(d165_rows)

        compare_key = {(row["target"], row["d199_selected_date"]): row for row in compare_rows}
        overlap_rows: list[dict[str, Any]] = []
        for row in draw_rows:
            kind, date, value = selected_extremum(row)
            d160_matches = d160.get(date, [])
            d165_matches = d165.get(date, [])
            dominant = Counter(match["dominant_violation_name"] for match in d160_matches)
            masks = Counter(match["mask"] for match in d165_matches)
            exact_counts = [parse_float(match.get("exact_candidate_count", "nan")) for match in d165_matches]
            no_exact_events = sum(1 for v in exact_counts if math.isfinite(v) and v == 0)
            comp = compare_key.get((row["target"], date), {})
            overlap_rows.append({
                "rank": row["rank"],
                "target": row["target"],
                "selected_extremum_kind": kind,
                "selected_value": value,
                "selected_date": date,
                "matches_d199_aggregate_selected_date": bool(comp),
                "d160_flagged_date": bool(d160_matches),
                "d160_official_flag_event_count_total": sum(int(float(match["official_flag_event_count"])) for match in d160_matches) if d160_matches else 0,
                "d160_horizons": ",".join(sorted({match["horizon"] for match in d160_matches})),
                "d160_dominant_violation_families": ";".join(f"{key}:{val}" for key, val in sorted(dominant.items())),
                "d165_event_rows_on_date": len(d165_matches),
                "d165_no_exact_candidate_event_rows": no_exact_events,
                "d165_masks_on_date": ";".join(f"{key}:{val}" for key, val in sorted(masks.items())),
                "paper_author_output_value": row["paper_author_output_value"],
            })

        write_tsv(
            OVERLAP_TSV,
            overlap_rows,
            [
                "rank", "target", "selected_extremum_kind", "selected_value", "selected_date",
                "matches_d199_aggregate_selected_date", "d160_flagged_date",
                "d160_official_flag_event_count_total", "d160_horizons",
                "d160_dominant_violation_families", "d165_event_rows_on_date",
                "d165_no_exact_candidate_event_rows", "d165_masks_on_date",
                "paper_author_output_value",
            ],
        )

        summary_rows: list[dict[str, Any]] = []
        for target in sorted({row["target"] for row in overlap_rows}):
            rows = [row for row in overlap_rows if row["target"] == target]
            overlap = [row for row in rows if row["d160_flagged_date"]]
            no_exact = [row for row in rows if int(row["d165_no_exact_candidate_event_rows"]) > 0]
            dates = sorted({row["selected_date"] for row in rows})
            summary_rows.append({
                "target": target,
                "draw_extrema_rows": len(rows),
                "d160_flagged_overlap_rows": len(overlap),
                "d160_flagged_overlap_share": len(overlap) / len(rows) if rows else "",
                "d165_no_exact_candidate_overlap_rows": len(no_exact),
                "d165_no_exact_candidate_overlap_share": len(no_exact) / len(rows) if rows else "",
                "selected_dates": ",".join(dates),
            })
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "target", "draw_extrema_rows", "d160_flagged_overlap_rows",
                "d160_flagged_overlap_share", "d165_no_exact_candidate_overlap_rows",
                "d165_no_exact_candidate_overlap_share", "selected_dates",
            ],
        )

        all_overlap = bool(overlap_rows) and all(row["d160_flagged_date"] for row in overlap_rows)
        any_no_exact = any(int(row["d165_no_exact_candidate_event_rows"]) > 0 for row in overlap_rows)
        if all_overlap and any_no_exact:
            verdict = "D200_D199_EFFECT_EXTREMA_CONCENTRATE_ON_OBC_FAILURE_DATES_VETO_REINFORCED"
            interpretation = (
                "D200 found that every D199 draw-level headline-style extremum date overlaps the official-mask flagged-date ledger, "
                "and the overlapping dates include D165 event-level no-exact-candidate evidence. This reinforces the committee-readiness veto: "
                "the bounded regenerated quantities are concentrated on dates where exact OBC validation is already failing."
            )
            next_nodes = [
                "do not expand D199 quantities as publication evidence before resolving the OBC veto",
                "continue exact-regime/timing comparator work on the overlapping 2008Q3-2008Q4 dates first",
                "report D199/D200 as mechanical regeneration plus localized structural veto, not as paper-error evidence",
            ]
            exit_code = 0
        elif any(row["d160_flagged_date"] for row in overlap_rows):
            verdict = "D200_D199_EFFECT_EXTREMA_PARTIALLY_OVERLAP_OBC_FAILURE_DATES"
            interpretation = (
                "D200 found partial overlap between D199 headline-style extrema and official-mask flagged dates. "
                "The overlap is explanatory but leaves non-overlap dates for a separate localizer."
            )
            next_nodes = [
                "localize non-overlapping effect extrema before expanding D199",
                "continue exact-regime/timing comparator work for overlapping dates",
            ]
            exit_code = 0
        else:
            verdict = "D200_EFFECT_EXTREMA_NOT_EXPLAINED_BY_OBC_FAILURE_DATES_NEXT_LOCALIZER_REQUIRED"
            interpretation = (
                "D200 did not find overlap between D199 headline-style extrema and official-mask flagged dates. "
                "The large effects need a different localizer before scientific interpretation."
            )
            next_nodes = ["build non-OBC effect-extrema localizer"]
            exit_code = 0

        result.update({
            "verdict": verdict,
            "interpretation": interpretation,
            "draw_extrema_rows": len(overlap_rows),
            "d160_flagged_overlap_rows": sum(1 for row in overlap_rows if row["d160_flagged_date"]),
            "d165_no_exact_candidate_overlap_rows": sum(1 for row in overlap_rows if int(row["d165_no_exact_candidate_event_rows"]) > 0),
            "overlap_tsv": rel(OVERLAP_TSV),
            "summary_tsv": rel(SUMMARY_TSV),
            "phase_result": rel(PHASE_RESULT),
            "gap_ledger_update": rel(GAP_LEDGER),
            "senior_pi_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
            "next_nodes": next_nodes,
        })
        write_records(result)
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update({
            "verdict": "D200_BLOCKED_BY_SCRIPT_ERROR",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "next_nodes": ["repair D200 script before interpreting overlap"],
        })
        write_records(result)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
