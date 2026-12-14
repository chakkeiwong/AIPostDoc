#!/usr/bin/env python3
"""Build Phase 10 coverage audit and deep reading queue for BGS history."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
INVENTORY = BASE / "bgs_artifact_inventory.tsv"
SELECTION = BASE / "canonical_artifact_selection.tsv"
MACRO_MAP = BASE / "macro_episode_map.tsv"
AUDIT_TSV = BASE / "deep_forensic_coverage_audit.tsv"
AUDIT_MD = BASE / "deep_forensic_coverage_audit.md"
QUEUE_TSV = BASE / "deep_reading_queue.tsv"


KEYWORDS = {
    "M01": ["cbl", "lambda", "liquidity", "qe_cbl", "active"],
    "M02": ["appendix_i", "appendix_j", "appendix_k", "appendix_l", "appendix_i_l", "appendix_ijk"],
    "M03": ["d447", "d446", "mathdevmcp", "finalbgs"],
    "M04": ["dynare", "same_surface", "likelihood", "objective"],
    "M05": ["monograph", "reader", "humorous", "governance", "thesis_standard"],
    "M06": ["committee", "submission", "final_report", "final_candidate"],
    "M08": ["obc", "occbin", "lower_bound", "binding"],
    "M09": ["posterior", "sampler", "prior", "ridge", "mcmc"],
    "M10": ["process_history", "bumpy_ride", "monograph"],
    "M11": ["published", "figure", "table", "counterfactual", "headline"],
    "M12": ["snapshot08", "benchmark"],
    "M13": ["source", "foundation", "candidate_tree", "l64", "l68", "eq8"],
    "M14": ["synthetic", "recovery", "measurement"],
    "M15": ["candidate_mods", "branch_test"],
    "M16": ["phase_plans", "master_program"],
    "M17": ["review_loops", "final_run_report", "process_logs"],
    "M18": ["research_dossiers", "proposition_packets", "alternative_world"],
    "M19": ["projectlib_yamls", "durable"],
    "M20": ["pydsge", "yaml", "runtime", "setup"],
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def load_macro_titles() -> dict[str, str]:
    rows = read_tsv(MACRO_MAP)
    return {row["macro_id"]: row["title"] for row in rows}


def infer_macro_id(path: str, selected_macro_by_path: dict[str, str]) -> str:
    if path in selected_macro_by_path:
        return selected_macro_by_path[path]
    lower = path.lower()
    best_id = ""
    best_score = 0
    for macro_id, words in KEYWORDS.items():
        score = sum(1 for word in words if word in lower)
        if score > best_score:
            best_id = macro_id
            best_score = score
    return best_id or "UNMAPPED"


def pct(part: int, whole: int) -> str:
    if whole == 0:
        return "0.00"
    return f"{100.0 * part / whole:.2f}"


def main() -> None:
    inventory = read_tsv(INVENTORY)
    selection = read_tsv(SELECTION)
    macro_titles = load_macro_titles()

    selected_paths = {row["path"] for row in selection}
    selected_macro_by_path = {row["path"]: row["macro_id"] for row in selection}

    macro_rows: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in inventory:
        macro_id = infer_macro_id(row["path"], selected_macro_by_path)
        row["macro_id_inferred"] = macro_id
        row["selected_first_pass"] = "yes" if row["path"] in selected_paths else "no"
        macro_rows[macro_id].append(row)

    audit_rows: list[dict[str, object]] = []
    for macro_id, rows in sorted(macro_rows.items()):
        total = len(rows)
        selected = sum(1 for row in rows if row["selected_first_pass"] == "yes")
        likely = sum(1 for row in rows if row["canonical_candidate"] in {"likely_canonical", "canonical_candidate"})
        selected_likely = sum(
            1
            for row in rows
            if row["selected_first_pass"] == "yes"
            and row["canonical_candidate"] in {"likely_canonical", "canonical_candidate"}
        )
        classes = Counter(row["artifact_class"] for row in rows)
        selected_classes = Counter(row["artifact_class"] for row in rows if row["selected_first_pass"] == "yes")
        high_value_unselected = [
            row
            for row in rows
            if row["selected_first_pass"] == "no"
            and row["canonical_candidate"] in {"likely_canonical", "canonical_candidate"}
            and row["artifact_class"] not in {"other"}
        ]
        risk_flags: list[str] = []
        if total >= 500 and selected / total < 0.01:
            risk_flags.append("low_fraction_selected")
        if selected_classes and selected_classes["result_or_close"] / max(selected, 1) >= 0.70:
            risk_flags.append("result_note_dominated")
        if high_value_unselected:
            risk_flags.append("high_value_unselected")
        if not any(cls in selected_classes for cls in ("code_or_model", "data_or_runtime_output")) and any(
            cls in classes for cls in ("code_or_model", "data_or_runtime_output")
        ):
            risk_flags.append("technical_strata_underselected")
        if macro_id == "UNMAPPED":
            risk_flags.append("unmapped_corpus_mass")

        audit_rows.append(
            {
                "macro_id": macro_id,
                "macro_title": macro_titles.get(macro_id, "Unmapped or support corpus"),
                "inventory_rows": total,
                "first_pass_selected": selected,
                "selected_pct": pct(selected, total),
                "likely_or_candidate_rows": likely,
                "selected_likely_or_candidate": selected_likely,
                "selected_likely_pct": pct(selected_likely, likely),
                "top_artifact_classes": "; ".join(f"{k}:{v}" for k, v in classes.most_common(5)),
                "selected_artifact_classes": "; ".join(f"{k}:{v}" for k, v in selected_classes.most_common(5)),
                "high_value_unselected_count": len(high_value_unselected),
                "risk_flags": "; ".join(risk_flags) if risk_flags else "none",
            }
        )

    queue_rows: list[dict[str, object]] = []
    class_quota = {
        "code_or_model": 3,
        "data_or_runtime_output": 3,
        "candidate_or_node": 2,
        "review": 2,
        "document": 2,
        "plan_or_runbook": 2,
        "result_or_close": 1,
        "reader_report_or_snapshot": 1,
    }
    for audit in sorted(
        audit_rows,
        key=lambda row: (
            "UNMAPPED" == row["macro_id"],
            int(row["high_value_unselected_count"]),
            int(row["inventory_rows"]),
        ),
        reverse=True,
    ):
        macro_id = str(audit["macro_id"])
        rows = macro_rows[macro_id]
        candidates_by_class: dict[str, list[dict[str, str]]] = defaultdict(list)
        for row in [
            row
            for row in rows
            if row["selected_first_pass"] == "no"
            and (
                row["canonical_candidate"] in {"likely_canonical", "canonical_candidate", "supporting_witness"}
                or row["artifact_class"] in {"code_or_model", "data_or_runtime_output"}
            )
            and row["extension"] not in {".pyc", ".aux", ".out", ".fls", ".fdb_latexmk"}
            and row["artifact_class"] in {
                "code_or_model",
                "data_or_runtime_output",
                "review",
                "plan_or_runbook",
                "candidate_or_node",
                "document",
                "reader_report_or_snapshot",
                "result_or_close",
            }
        ]:
            candidates_by_class[row["artifact_class"]].append(row)

        def candidate_key(row: dict[str, str]) -> tuple[int, int, int, str]:
            canonical_score = {
                "canonical_candidate": 4,
                "likely_canonical": 3,
                "supporting_witness": 2,
                "derivative_or_support": 1,
            }.get(row["canonical_candidate"], 0)
            extension_score = {
                ".mod": 9,
                ".yaml": 9,
                ".py": 8,
                ".m": 7,
                ".md": 6,
                ".tex": 6,
                ".json": 5,
                ".tsv": 5,
                ".csv": 5,
                ".log": 3,
                ".stdout": 3,
                ".err": 3,
                ".txt": 3,
                ".mat": 1,
                ".npz": 1,
                ".h5": 1,
            }.get(row["extension"], 0)
            class_score = {
                "code_or_model": 8,
                "data_or_runtime_output": 7,
                "candidate_or_node": 6,
                "review": 5,
                "document": 5,
                "plan_or_runbook": 4,
                "reader_report_or_snapshot": 4,
                "result_or_close": 3,
            }.get(row["artifact_class"], 0)
            size = int(row["size_bytes"] or 0)
            return (class_score, canonical_score, extension_score, min(size, 2_000_000), row["path"])

        selected_for_queue: list[dict[str, str]] = []
        seen_paths: set[str] = set()
        for artifact_class, quota in class_quota.items():
            class_candidates = sorted(candidates_by_class.get(artifact_class, []), key=candidate_key, reverse=True)
            for row in class_candidates[:quota]:
                if row["path"] not in seen_paths:
                    selected_for_queue.append(row)
                    seen_paths.add(row["path"])
        # Fill remaining slots with the best unused artifacts, but keep the
        # per-macro queue bounded so Phase 11 is a real reading plan.
        all_candidates = sorted(
            [row for rows_for_class in candidates_by_class.values() for row in rows_for_class],
            key=candidate_key,
            reverse=True,
        )
        for row in all_candidates:
            if len(selected_for_queue) >= 16:
                break
            if row["path"] not in seen_paths:
                selected_for_queue.append(row)
                seen_paths.add(row["path"])

        for rank, row in enumerate(selected_for_queue, start=1):
            reason = "deepen_undercovered_macro"
            if "result_note_dominated" in str(audit["risk_flags"]):
                reason = "counter_result_note_monoculture"
            if row["artifact_class"] in {"code_or_model", "data_or_runtime_output"}:
                reason = "technical_stratum_direct_read"
            elif row["artifact_class"] == "candidate_or_node":
                reason = "candidate_tree_direct_read"
            elif row["artifact_class"] == "review":
                reason = "review_contradiction_check"
            queue_rows.append(
                {
                    "macro_id": macro_id,
                    "macro_title": audit["macro_title"],
                    "queue_rank_within_macro": rank,
                    "path": row["path"],
                    "artifact_class": row["artifact_class"],
                    "canonical_candidate": row["canonical_candidate"],
                    "d_number": row["d_number"],
                    "date_hint": row["date_hint"],
                    "read_reason": reason,
                    "phase11_task": "read_for_lesson_delta_or_contradiction",
                }
            )

    write_tsv(
        AUDIT_TSV,
        audit_rows,
        [
            "macro_id",
            "macro_title",
            "inventory_rows",
            "first_pass_selected",
            "selected_pct",
            "likely_or_candidate_rows",
            "selected_likely_or_candidate",
            "selected_likely_pct",
            "top_artifact_classes",
            "selected_artifact_classes",
            "high_value_unselected_count",
            "risk_flags",
        ],
    )
    write_tsv(
        QUEUE_TSV,
        queue_rows,
        [
            "macro_id",
            "macro_title",
            "queue_rank_within_macro",
            "path",
            "artifact_class",
            "canonical_candidate",
            "d_number",
            "date_hint",
            "read_reason",
            "phase11_task",
        ],
    )

    total_rows = len(inventory)
    total_selected = len(selected_paths)
    risk_counter = Counter()
    for row in audit_rows:
        for flag in str(row["risk_flags"]).split("; "):
            if flag and flag != "none":
                risk_counter[flag] += 1

    top_undercovered = sorted(
        audit_rows,
        key=lambda row: (int(row["high_value_unselected_count"]), int(row["inventory_rows"])),
        reverse=True,
    )[:8]

    with AUDIT_MD.open("w", encoding="utf-8") as handle:
        handle.write("# BGS Deep Forensic Coverage Audit\n\n")
        handle.write("Date: 2026-07-07\n\n")
        handle.write("## Verdict\n\n")
        handle.write("```text\nPHASE10_COVERAGE_AUDIT_GENERATED_DEEP_READING_REQUIRED\n```\n\n")
        handle.write(
            "This audit enumerates the declared BGS process-history corpus and "
            "measures first-pass coverage. It does not claim the corpus has been "
            "deeply read.\n\n"
        )
        handle.write("## Corpus And First-Pass Coverage\n\n")
        handle.write(f"- Inventory rows: {total_rows}\n")
        handle.write(f"- First-pass selected artifacts: {total_selected}\n")
        handle.write(f"- First-pass selected percentage: {pct(total_selected, total_rows)}%\n")
        handle.write(f"- Macro buckets inferred: {len(audit_rows)}\n")
        handle.write(f"- Phase 11 reading queue rows: {len(queue_rows)}\n\n")
        handle.write("## Risk Flags\n\n")
        for flag, count in risk_counter.most_common():
            handle.write(f"- `{flag}`: {count} macro buckets\n")
        handle.write("\n## Highest Under-Covered Buckets\n\n")
        for row in top_undercovered:
            handle.write(
                f"- `{row['macro_id']}` {row['macro_title']}: "
                f"{row['inventory_rows']} rows, {row['first_pass_selected']} selected "
                f"({row['selected_pct']}%), high-value unselected "
                f"{row['high_value_unselected_count']}, flags: {row['risk_flags']}\n"
            )
        handle.write("\n## Interpretation\n\n")
        handle.write(
            "The previous V4 document is justified as an evidence-grounded "
            "expanded draft, but not as a deep forensic absorption of the full "
            "artifact universe. The strongest next move is Phase 11: read the "
            "stratified queue, log contradictions and surprises, then revise "
            "episode dossiers only where the deeper evidence changes the story.\n"
        )


if __name__ == "__main__":
    main()
