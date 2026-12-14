#!/usr/bin/env python3
"""Build Phase 13 lesson saturation and controller-memory artifacts."""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
STATUS = BASE / "deep_reading_status.tsv"
SURPRISE = BASE / "contradiction_and_surprise_log.tsv"
PHASE5 = BASE / "cross_episode_lesson_matrix.tsv"
SATURATION = BASE / "deep_lesson_saturation_matrix.tsv"
MEMORY = BASE / "controller_requirement_memory_from_deep_forensics.md"


LESSON_TITLES = {
    "L01": "Name the exact replication object before interpreting evidence",
    "L02": "Build the foundation and source-led spine before broad debugging",
    "L03": "Preserve ranked candidate families when ambiguity survives",
    "L04": "Keep diagnostic code separate from final code",
    "L05": "Treat exact-replication failure as the start of best reconstruction",
    "L06": "Separate accepted approximation from exact validation",
    "L07": "Make posterior and sampler claims surface-specific and ridge-aware",
    "L08": "Earn report length through explanation, not artifact bulk",
    "L09": "Treat sources and official code as witnesses, not oracles",
    "L10": "Use nonclaims as guardrails, not endpoints",
    "L11": "Recovery of a runtime route is not replication",
    "L12": "Demote support clusters instead of writing fake chapters",
    "L13": "A serious run can end open, but must preserve the frontier",
    "L14": "Distinguish implementation parity from statistical recovery",
    "L15": "Treat mechanism parameters as structural candidates",
}

REQUIREMENTS = {
    "L01": "REQ_OBJECT_SURFACE_DESCRIPTOR",
    "L02": "REQ_FOUNDATION_SPINE_GATE",
    "L03": "REQ_RANKED_HYPOTHESIS_NODE_LEDGER",
    "L04": "REQ_CODE_ARTIFACT_PROMOTION_BADGES",
    "L05": "REQ_BEST_AVAILABLE_RECONSTRUCTION_GATE",
    "L06": "REQ_APPROXIMATION_VERSUS_EXACTNESS_LEDGER",
    "L07": "REQ_SURFACE_SPECIFIC_SAMPLER_CONTRACT",
    "L08": "REQ_READER_FACING_DELTA_GATE",
    "L09": "REQ_SOURCE_WITNESS_ROLE_AND_HASH_LEDGER",
    "L10": "REQ_POSITIVE_VERDICT_WITH_NONCLAIM_BOUNDARY",
    "L11": "REQ_RUNTIME_SUBSTATUS_LADDER",
    "L12": "REQ_SUPPORT_CLUSTER_DISPOSITION_GATE",
    "L13": "REQ_FRONTIER_PRESERVING_STOP_CERTIFICATE",
    "L14": "REQ_VALIDATION_RUNG_LEDGER",
    "L15": "REQ_STRUCTURAL_PARAMETER_BOUNDARY_CLASSIFIER",
}

CONTROLLER_RULES = {
    "L01": "Before a run or report claim can close, require a named object: data window, surface, parameter vector, observables, solver route, output target, and claim class.",
    "L02": "Block broad runtime/debugging work until durable corpus, canonical foundation, source equation inventory, notation, and code-witness mapping exist or a precise no-run certificate is accepted.",
    "L03": "When ambiguity survives, require ranked candidate nodes with source support, code support, coherence, diagnostics, falsifiers, and explicit retained alternatives.",
    "L04": "Every generated code/model artifact must carry a promotion badge: diagnostic, restricted candidate, replay object, support witness, or final candidate, with forbidden transferred claims.",
    "L05": "If exact same-object replication blocks, automatically enter best-available reconstruction: closest defensible object, ranked evidence, discrepancies, and falsifier.",
    "L06": "For OBC and similar methods, split accepted practical approximation from exact structural validation and effect-size claims.",
    "L07": "Sampler/posterior claims need surface, support transform, priors, data, observables, ridge diagnostics, and promotion criteria before interpretation.",
    "L08": "A document checkpoint passes only if it changes reader-facing explanation tied to a named thesis/report gap; raw artifact bulk is sidecar evidence.",
    "L09": "Sources, official code, public outputs, and YAML must record witness role, provenance, hash/access status, and nonclaim limits.",
    "L10": "Each blocker/nonclaim must be paired with the strongest supported positive verdict and the evidence that would overturn it.",
    "L11": "Runtime success must remain decomposed into parse, data load, setup, loglike, posterior mechanics, parity, and scientific interpretation.",
    "L12": "Large support clusters must be merged, demoted, or deferred unless they teach a real episode; never promote a cluster because it is large.",
    "L13": "A stop certificate must say whether the declared budget was honestly spent, what safe frontier remains, and the next justified operation.",
    "L14": "Validation must record the rung passed: implementation parity, synthetic simulation, known-truth recovery, posterior recovery, or final scientific claim.",
    "L15": "Parameters that change model existence, rank, curvature, or mechanism semantics must be treated as structural candidate choices, not ordinary knobs.",
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def phase5_titles() -> dict[str, str]:
    if not PHASE5.exists():
        return {}
    rows = read_tsv(PHASE5)
    return {row["lesson_id"]: row.get("lesson_title", "") for row in rows if row.get("lesson_id")}


def saturation_verdict(row_count: int, macro_count: int, class_count: int, surprise_count: int) -> str:
    if macro_count >= 5 and class_count >= 4 and row_count >= 10:
        return "saturated_within_phase11_queue" if surprise_count else "stable_confirmed_within_phase11_queue"
    if macro_count >= 2 and row_count >= 4:
        return "sharpened_but_not_broadly_saturated"
    return "under_evidenced_or_unique"


def main() -> None:
    status_rows = [
        row
        for row in read_tsv(STATUS)
        if row["batch_id"].startswith("phase11_batch") and row["read_status"] != "support_only"
    ]
    support_rows = [
        row
        for row in read_tsv(STATUS)
        if row["batch_id"].startswith("phase11_batch") and row["read_status"] == "support_only"
    ]
    surprise_rows = [row for row in read_tsv(SURPRISE) if row["batch_id"].startswith("phase11_batch")]
    title_from_phase5 = phase5_titles()

    rows_by_lesson: dict[str, list[dict[str, str]]] = defaultdict(list)
    support_by_lesson: dict[str, list[dict[str, str]]] = defaultdict(list)
    surprise_by_lesson: dict[str, list[dict[str, str]]] = defaultdict(list)

    for row in status_rows:
        for lesson in row["lesson_ids"].split(","):
            if lesson:
                rows_by_lesson[lesson].append(row)
    for row in support_rows:
        for lesson in row["lesson_ids"].split(","):
            if lesson:
                support_by_lesson[lesson].append(row)
    for row in surprise_rows:
        for token in row["lesson_impact"].split():
            if token.startswith("L") and token[1:].isdigit():
                surprise_by_lesson[token].append(row)
                break

    fieldnames = [
        "lesson_id",
        "lesson_title",
        "phase11_lesson_rows",
        "support_only_rows",
        "macro_support_count",
        "artifact_class_count",
        "contradiction_surprise_count",
        "saturation_verdict",
        "controller_requirement_id",
        "controller_rule",
        "monograph_implication",
        "example_paths",
        "nonclaim_boundary",
    ]
    out_rows = []
    for lesson in sorted(rows_by_lesson):
        rows = rows_by_lesson[lesson]
        macros = {row["macro_id"] for row in rows}
        classes = {row["artifact_class"] for row in rows}
        examples = [row["path"] for row in rows[:4]]
        verdict = saturation_verdict(len(rows), len(macros), len(classes), len(surprise_by_lesson.get(lesson, [])))
        title = title_from_phase5.get(lesson) or LESSON_TITLES.get(lesson, lesson)
        out_rows.append(
            {
                "lesson_id": lesson,
                "lesson_title": title,
                "phase11_lesson_rows": str(len(rows)),
                "support_only_rows": str(len(support_by_lesson.get(lesson, []))),
                "macro_support_count": str(len(macros)),
                "artifact_class_count": str(len(classes)),
                "contradiction_surprise_count": str(len(surprise_by_lesson.get(lesson, []))),
                "saturation_verdict": verdict,
                "controller_requirement_id": REQUIREMENTS.get(lesson, f"REQ_{lesson}_TBD"),
                "controller_rule": CONTROLLER_RULES.get(lesson, "Record evidence-bound controller rule before reuse."),
                "monograph_implication": "Use this lesson as an organizing rule in V5 only with concrete BGS examples and claim boundaries.",
                "example_paths": "; ".join(examples),
                "nonclaim_boundary": "Saturated within the Phase 11 BGS queue only; not universal product proof.",
            }
        )

    with SATURATION.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)

    verdict_counts = Counter(row["saturation_verdict"] for row in out_rows)
    lines = [
        "# Controller Requirement Memory From Deep BGS Forensics",
        "",
        "Date: 2026-07-07",
        "",
        "## Status",
        "",
        "```text",
        "PHASE13_CONTROLLER_MEMORY_EXTRACTED_FROM_PHASE11_12_EVIDENCE",
        "```",
        "",
        "This memory note converts the BGS process-history evidence into concrete",
        "requirements for a future audit-and-replicate controller. It does not",
        "claim that such a controller is implemented or product-ready.",
        "",
        "## Saturation Summary",
        "",
    ]
    for key, value in sorted(verdict_counts.items()):
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Requirements", ""])
    for row in out_rows:
        lines.extend(
            [
                f"### {row['controller_requirement_id']}",
                "",
                f"Lesson: {row['lesson_id']} - {row['lesson_title']}",
                "",
                f"Evidence: {row['phase11_lesson_rows']} lesson rows across {row['macro_support_count']} macros and {row['artifact_class_count']} artifact classes; {row['contradiction_surprise_count']} contradiction/surprise rows.",
                "",
                f"Controller rule: {row['controller_rule']}",
                "",
                f"Saturation verdict: `{row['saturation_verdict']}`.",
                "",
                f"Example evidence paths: {row['example_paths']}",
                "",
                "Nonclaim: this is a BGS-derived requirement candidate, not proof of universal tool readiness.",
                "",
            ]
        )

    lines.extend(
        [
            "## V5 Writing Requirements",
            "",
            "- Explain early autonomy as real but insufficiently durable.",
            "- Explain foundation-first reconstruction as the scientific turning point.",
            "- Explain restricted final report closure without calling it final BGS truth.",
            "- Explain runtime, data, posterior, synthetic, and OBC evidence as separate ladders.",
            "- Keep appendices short and move raw evidence to sidecars.",
            "",
            "## Nonclaims",
            "",
            "- No product-ready automatic audit-and-replicate tool is claimed.",
            "- No universal replication theorem is claimed.",
            "- No final BGS scientific truth is claimed.",
            "- No total reading of every 37k inventory file is claimed.",
        ]
    )
    MEMORY.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
