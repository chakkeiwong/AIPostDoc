#!/usr/bin/env python3
"""D201 localize D199 headline dates against OBC failure neighborhoods."""

from __future__ import annotations

import csv
import json
import math
import platform
import subprocess
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D199 = FOUNDATION / "bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29"
D160 = FOUNDATION / "bgs_d160_official_mask_obc_failure_classifier_2026_06_29"
D165 = FOUNDATION / "bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29"
D200 = FOUNDATION / "bgs_d200_d199_effect_extrema_obc_veto_overlap_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d201_d199_headline_extrema_neighborhood_localizer_plan_2026_06_29.md"
RESULT_JSON = RUN / "d201_d199_headline_extrema_neighborhood_localizer_result.json"
LOCALIZER_TSV = RUN / "d201_headline_extrema_neighborhood_localizer.tsv"
SUMMARY_TSV = RUN / "d201_headline_extrema_neighborhood_summary.tsv"
PHASE_RESULT = PKG / "d201_phase_result.md"
GAP_LEDGER = PKG / "d201_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d201.md"
NODE_CARD = PKG / "node_cards/d201_node_001_headline_extrema_neighborhood.md"

D199_DRAW = D199 / "run/d199_independent_draw_level_headlines.tsv"
D199_COMPARE = D199 / "run/d199_d140_comparison.tsv"
D160_DATES = D160 / "run/d160_flagged_date_summary.tsv"
D165_EVENTS = D165 / "run/d165_event_level_reconciliation_summary.tsv"
D200_OVERLAP = D200 / "run/d200_effect_extrema_obc_overlap.tsv"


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def json_default(obj: Any) -> Any:
    return str(obj)


def parse_date(value: str) -> datetime | None:
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%d %H:%M:%S")


def quarter_distance(a: datetime | None, b: datetime | None) -> int | None:
    if a is None or b is None:
        return None
    return abs((a.year - b.year) * 4 + ((a.month - 1) // 3) - ((b.month - 1) // 3))


def parse_float(value: str) -> float:
    try:
        return float(value)
    except Exception:
        return math.nan


def by_date(rows: list[dict[str, str]], key: str = "date") -> dict[str, list[dict[str, str]]]:
    out: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        out[row[key]].append(row)
    return out


def selected_extremum(row: dict[str, str]) -> tuple[str, str, float]:
    if row["target"] in {"Infl", "c"}:
        return "min", row["mean_min_date"], parse_float(row["mean_min"])
    return "max", row["mean_max_date"], parse_float(row["mean_max"])


def alternative_extremum(row: dict[str, str]) -> tuple[str, str, float]:
    if row["target"] in {"Infl", "c"}:
        return "max", row["mean_max_date"], parse_float(row["mean_max"])
    return "min", row["mean_min_date"], parse_float(row["mean_min"])


def nearest_flagged(date: str, flagged_dates: list[str]) -> tuple[str, int | str, str, str]:
    parsed = parse_date(date)
    best_date = ""
    best_distance: int | None = None
    for candidate in flagged_dates:
        distance = quarter_distance(parsed, parse_date(candidate))
        if distance is None:
            continue
        if best_distance is None or distance < best_distance:
            best_distance = distance
            best_date = candidate
    if best_distance is None:
        return "", "", "", ""
    prev_candidates = [d for d in flagged_dates if parse_date(d) is not None and parse_date(d) <= parsed]
    next_candidates = [d for d in flagged_dates if parse_date(d) is not None and parse_date(d) >= parsed]
    prev_date = max(prev_candidates, key=lambda d: parse_date(d)) if prev_candidates else ""
    next_date = min(next_candidates, key=lambda d: parse_date(d)) if next_candidates else ""
    return best_date, best_distance, prev_date, next_date


def d160_summary(matches: list[dict[str, str]]) -> tuple[int, str, str]:
    if not matches:
        return 0, "", ""
    total = sum(int(float(row["official_flag_event_count"])) for row in matches)
    families = Counter(row["dominant_violation_name"] for row in matches)
    horizons = ",".join(sorted({row["horizon"] for row in matches}))
    return total, ";".join(f"{key}:{val}" for key, val in sorted(families.items())), horizons


def d165_summary(matches: list[dict[str, str]]) -> tuple[int, int, str]:
    if not matches:
        return 0, 0, ""
    no_exact = sum(1 for row in matches if parse_float(row.get("exact_candidate_count", "nan")) == 0)
    masks = Counter(row["mask"] for row in matches)
    return len(matches), no_exact, ";".join(f"{key}:{val}" for key, val in sorted(masks.items()))


def build_row(
    source_kind: str,
    rank: str,
    target: str,
    extremum_kind: str,
    value: float | str,
    date: str,
    d160: dict[str, list[dict[str, str]]],
    d165: dict[str, list[dict[str, str]]],
    flagged_dates: list[str],
    alt_date: str = "",
    alt_kind: str = "",
    alt_value: float | str = "",
) -> dict[str, Any]:
    d160_matches = d160.get(date, [])
    d165_matches = d165.get(date, [])
    total, families, horizons = d160_summary(d160_matches)
    event_rows, no_exact, masks = d165_summary(d165_matches)
    nearest, distance, prev_date, next_date = nearest_flagged(date, flagged_dates)
    alt_flagged = bool(alt_date and d160.get(alt_date))
    alt_nearest, alt_distance, _alt_prev, _alt_next = nearest_flagged(alt_date, flagged_dates) if alt_date else ("", "", "", "")
    return {
        "source_kind": source_kind,
        "rank": rank,
        "target": target,
        "selected_extremum_kind": extremum_kind,
        "selected_value": value,
        "selected_date": date,
        "direct_d160_flagged": bool(d160_matches),
        "direct_d165_no_exact": no_exact > 0,
        "d160_flag_event_count_total": total,
        "d160_dominant_violation_families": families,
        "d160_horizons": horizons,
        "d165_event_rows": event_rows,
        "d165_no_exact_candidate_event_rows": no_exact,
        "d165_masks": masks,
        "nearest_flagged_date": nearest,
        "nearest_flagged_quarter_distance": distance,
        "previous_flagged_date": prev_date,
        "next_flagged_date": next_date,
        "within_one_quarter_of_flagged": isinstance(distance, int) and distance <= 1,
        "within_two_quarters_of_flagged": isinstance(distance, int) and distance <= 2,
        "alternative_extremum_kind": alt_kind,
        "alternative_extremum_value": alt_value,
        "alternative_extremum_date": alt_date,
        "alternative_extremum_direct_d160_flagged": alt_flagged,
        "alternative_extremum_nearest_flagged_date": alt_nearest,
        "alternative_extremum_nearest_flagged_quarter_distance": alt_distance,
    }


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    phase_lines = [
        "# D201 Phase Result: D199 Headline-Extrema Neighborhood Localizer",
        "",
        f"Verdict: `{result.get('verdict')}`",
        "",
        result.get("interpretation", ""),
        "",
        "Evidence:",
        f"- Localizer table: `{rel(LOCALIZER_TSV)}`.",
        f"- Summary table: `{rel(SUMMARY_TSV)}`.",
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
    PHASE_RESULT.write_text("\n".join(phase_lines), encoding="utf-8")
    GAP_LEDGER.write_text(
        "\n".join([
            "# D201 Gap Ledger Update",
            "",
            "| blocker | D201 status | next action |",
            "| --- | --- | --- |",
            "| independent regeneration | headline dates localized against direct and nearby OBC failure dates | keep D199 as mechanical evidence only until exact-OBC/approximation gate is resolved |",
            "| official effect-size validation | D201 explains date geometry but does not validate structural effects | exact comparator or defended approximation required |",
            "| full-path exact OBC comparator | direct and nearby OBC failures remain central to the counterfactual blocker | continue exact-regime/timing comparator work |",
            "",
        ]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join([
            "# Senior PI Readout: D201",
            "",
            result.get("interpretation", ""),
            "",
        ]),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join([
            "# D201 Node 001: Headline-Extrema Neighborhood",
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
        "phase": "D201",
        "objective": "localize D199 headline dates that do not directly overlap official-mask OBC failure ledgers",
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
        inputs = [PLAN, D199_DRAW, D199_COMPARE, D160_DATES, D165_EVENTS, D200_OVERLAP]
        missing = [rel(path) for path in inputs if not path.exists()]
        if missing:
            result.update({
                "verdict": "D201_HEADLINE_EXTREMA_LOCALIZER_BLOCKED_WITH_EXACT_NEXT_NODES",
                "missing_inputs": missing,
                "next_nodes": ["restore missing D199/D160/D165/D200 inputs"],
            })
            write_records(result)
            return 1

        draw_rows = read_tsv(D199_DRAW)
        compare_rows = read_tsv(D199_COMPARE)
        d160 = by_date(read_tsv(D160_DATES))
        d165 = by_date(read_tsv(D165_EVENTS))
        flagged_dates = sorted(d160)

        localizer_rows: list[dict[str, Any]] = []
        for row in draw_rows:
            kind, date, value = selected_extremum(row)
            alt_kind, alt_date, alt_value = alternative_extremum(row)
            localizer_rows.append(
                build_row(
                    "draw_level_selected",
                    row["rank"],
                    row["target"],
                    kind,
                    value,
                    date,
                    d160,
                    d165,
                    flagged_dates,
                    alt_date=alt_date,
                    alt_kind=alt_kind,
                    alt_value=alt_value,
                )
            )

        for row in compare_rows:
            target = row["target"]
            kind = "min" if target in {"Infl", "c"} else "max"
            localizer_rows.append(
                build_row(
                    "aggregate_selected",
                    "aggregate",
                    target,
                    kind,
                    parse_float(row["d199_selected_value"]),
                    row["d199_selected_date"],
                    d160,
                    d165,
                    flagged_dates,
                )
            )

        fields = [
            "source_kind", "rank", "target", "selected_extremum_kind", "selected_value",
            "selected_date", "direct_d160_flagged", "direct_d165_no_exact",
            "d160_flag_event_count_total", "d160_dominant_violation_families",
            "d160_horizons", "d165_event_rows", "d165_no_exact_candidate_event_rows",
            "d165_masks", "nearest_flagged_date", "nearest_flagged_quarter_distance",
            "previous_flagged_date", "next_flagged_date", "within_one_quarter_of_flagged",
            "within_two_quarters_of_flagged", "alternative_extremum_kind",
            "alternative_extremum_value", "alternative_extremum_date",
            "alternative_extremum_direct_d160_flagged",
            "alternative_extremum_nearest_flagged_date",
            "alternative_extremum_nearest_flagged_quarter_distance",
        ]
        write_tsv(LOCALIZER_TSV, localizer_rows, fields)

        summary_rows: list[dict[str, Any]] = []
        for source_kind in sorted({row["source_kind"] for row in localizer_rows}):
            rows = [row for row in localizer_rows if row["source_kind"] == source_kind]
            direct = [row for row in rows if row["direct_d160_flagged"]]
            near1 = [row for row in rows if row["within_one_quarter_of_flagged"]]
            near2 = [row for row in rows if row["within_two_quarters_of_flagged"]]
            d165_no_exact = [row for row in rows if row["direct_d165_no_exact"]]
            nonoverlap = [row for row in rows if not row["direct_d160_flagged"]]
            summary_rows.append({
                "source_kind": source_kind,
                "rows": len(rows),
                "direct_d160_flagged_rows": len(direct),
                "direct_d160_flagged_share": len(direct) / len(rows) if rows else "",
                "direct_d165_no_exact_rows": len(d165_no_exact),
                "within_one_quarter_rows": len(near1),
                "within_one_quarter_share": len(near1) / len(rows) if rows else "",
                "within_two_quarters_rows": len(near2),
                "within_two_quarters_share": len(near2) / len(rows) if rows else "",
                "nonoverlap_dates": ",".join(sorted({row["selected_date"] for row in nonoverlap})),
            })
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "source_kind", "rows", "direct_d160_flagged_rows",
                "direct_d160_flagged_share", "direct_d165_no_exact_rows",
                "within_one_quarter_rows", "within_one_quarter_share",
                "within_two_quarters_rows", "within_two_quarters_share",
                "nonoverlap_dates",
            ],
        )

        all_within_one = bool(localizer_rows) and all(row["within_one_quarter_of_flagged"] for row in localizer_rows)
        direct_rows = sum(1 for row in localizer_rows if row["direct_d160_flagged"])
        near_one_rows = sum(1 for row in localizer_rows if row["within_one_quarter_of_flagged"])
        d165_rows = sum(1 for row in localizer_rows if row["direct_d165_no_exact"])
        nonoverlap_rows = [row for row in localizer_rows if not row["direct_d160_flagged"]]
        nonoverlap_desc = ", ".join(
            f"{row['source_kind']} {row['target']} rank {row['rank']} at {row['selected_date']} nearest {row['nearest_flagged_date']} ({row['nearest_flagged_quarter_distance']} quarter)"
            for row in nonoverlap_rows
        )
        if all_within_one:
            verdict = "D201_HEADLINE_EXTREMA_MOSTLY_LOCALIZED_TO_OBC_FAILURE_NEIGHBORHOOD"
            interpretation = (
                f"D201 localizes all {len(localizer_rows)} D199 headline selected dates to direct or one-quarter-near official-mask OBC failure dates. "
                f"{direct_rows} rows are directly flagged and {d165_rows} rows also have direct D165 no-exact-candidate evidence. "
                f"The non-direct rows are: {nonoverlap_desc}. This supports treating D199 as a mechanical regeneration whose headline quantities remain structurally vetoed by the OBC-regime problem, not as accepted effect-size evidence."
            )
            next_nodes = [
                "write D199-D201 as a human-readable counterfactual validation chapter section",
                "do not expand D199 quantities as publication evidence before exact-OBC or approximation defense",
                "continue exact-regime/timing comparator work if committee-ready structural effects are required",
            ]
            exit_code = 0
        else:
            verdict = "D201_HEADLINE_EXTREMA_NOT_LOCALIZED_BY_OBC_FAILURE_NEIGHBORHOOD"
            interpretation = (
                f"D201 found only {near_one_rows} of {len(localizer_rows)} D199 headline selected dates within one quarter of a flagged official-mask date. "
                "The remaining non-localized rows need a different localizer before the independent-regeneration discrepancy can be explained."
            )
            next_nodes = [
                "build non-OBC headline-date localizer for D199 residual dates",
                "inspect shock/path components around non-localized headline extrema",
            ]
            exit_code = 0

        result.update({
            "verdict": verdict,
            "interpretation": interpretation,
            "headline_rows": len(localizer_rows),
            "direct_d160_flagged_rows": direct_rows,
            "direct_d165_no_exact_rows": d165_rows,
            "within_one_quarter_rows": near_one_rows,
            "nonoverlap_rows": len(nonoverlap_rows),
            "nonoverlap_description": nonoverlap_desc,
            "localizer_tsv": rel(LOCALIZER_TSV),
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
            "verdict": "D201_HEADLINE_EXTREMA_LOCALIZER_BLOCKED_WITH_EXACT_NEXT_NODES",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "next_nodes": ["repair D201 script before interpreting headline-date localization"],
        })
        write_records(result)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
