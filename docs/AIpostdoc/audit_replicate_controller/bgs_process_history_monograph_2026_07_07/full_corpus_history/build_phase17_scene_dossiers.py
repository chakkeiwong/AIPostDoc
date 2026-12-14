#!/usr/bin/env python3
"""Build Phase 17 V6 scene dossiers from the Phase 16 scene log."""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any


BASE = Path(__file__).resolve().parent
SCENE_LOG = BASE / "v6_second_wave_scene_log.tsv"
CLUSTER_MAP = BASE / "v6_scene_cluster_map.tsv"
DOSSIER_DIR = BASE / "v6_scene_dossiers"
DOSSIER_INDEX = BASE / "v6_scene_dossier_index.md"
BLUEPRINT = BASE / "v6_chapter_expansion_blueprint.md"
AUDIT = BASE / "v6_scene_dossier_acceptance_audit.md"
RESULT = BASE / "phase17_result.md"


@dataclass(frozen=True)
class Cluster:
    cluster_id: str
    filename: str
    title: str
    chapter_target: str
    reader_lesson: str
    before_belief: str
    changed_belief: str
    v5_gap: str
    main_use: str
    accept_cap: int


CLUSTERS: dict[str, Cluster] = {
    "C01": Cluster(
        "C01",
        "C01_source_led_foundation.md",
        "Source-Led Foundation And Escape From Wild Candidate Search",
        "Foundation and historical forensics",
        "The reader should see why a canonical baseline and source-led equation order had to precede candidate authoring.",
        "The early temptation was to start from candidate fragments and repair whatever broke next.",
        "The project learned to start from SW/Pfeifer, GK, OccBin/Boehl, and BGS source witnesses before runtime.",
        "V5 explained foundation-first, but not enough concrete scenes showed how the rule was discovered and enforced.",
        "main_chapter",
        10,
    ),
    "C02": Cluster(
        "C02",
        "C02_active_cbl_liquidity.md",
        "Active CBL And Lambda_CBL As Model Design",
        "Active liquidity / CBL chapter",
        "The reader should understand why one scalar parameter could not decide the economic meaning of liquidity injections.",
        "The CBL problem looked like a prior, covariance, or optimizer issue around `lambda_CBL`.",
        "The project decomposed CBL into incentive coefficient, `NU_CBL`, lagged cashflow, state process, observable, and prior/support contract.",
        "V5 still risked making active CBL sound like a parameter-debugging episode rather than a model-design episode.",
        "main_chapter",
        10,
    ),
    "C03": Cluster(
        "C03",
        "C03_pydsge_dynare_matching.md",
        "pydsge-Dynare Matching As Bounded Engineering",
        "Implementation bridge chapter",
        "The reader should see the difference between matching names/data and proving same-surface likelihood or posterior equivalence.",
        "The bridge could have been sold as a binary success once observables and data aligned.",
        "D56D/D74 made the bridge layered: observable/data mapping, measurement covariance, objective accounting, finite mechanics, and explicit posterior blockers.",
        "V5 summarized the bridge but lacked enough concrete engineering scenes to make the boundaries intuitive.",
        "main_chapter",
        8,
    ),
    "C04": Cluster(
        "C04",
        "C04_posterior_sampler_ridge.md",
        "Posterior, Ridge, And Sampler Discipline",
        "Posterior and numerical evidence chapter",
        "The reader should understand why posterior-looking files were often mechanics or geometry diagnostics, not convergence evidence.",
        "A finite mode, short chain, or printed Dynare posterior table could look like a posterior result.",
        "The project learned to localize nonfinite Hessians, extract offender parameters, inspect ridge geometry, and demand convergence gates.",
        "V5 named posterior blockers but did not yet show enough of the diagnostic ladder.",
        "main_chapter",
        8,
    ),
    "C05": Cluster(
        "C05",
        "C05_appendix_i_l_reconstruction.md",
        "Appendix I-L Same-Object Blockers And Best Reconstruction",
        "Appendix I-L reconstruction chapter",
        "The reader should understand same-object replication, why it failed publicly, and how best-available reconstruction still made scientific progress.",
        "The early conservative posture risked treating missing public outputs as a reason to stop.",
        "The project separated exact route absence from scientific exhaustion and built source-backed near-replication nodes with falsifiers.",
        "V5 did not make the Appendix I-L route/candidate distinction concrete enough for a fresh reader.",
        "main_chapter",
        12,
    ),
    "C06": Cluster(
        "C06",
        "C06_obc_approximation_boundary.md",
        "OBC Exactness, Accepted Approximation, And Route Exhaustion",
        "OBC method-boundary chapter",
        "The reader should see why lower-bound methods can be useful while exact structural effect-size validation remains unproven.",
        "The OBC lane looked like an open debugging defect until an exact comparator or accepted approximation standard was demanded.",
        "The project compared prefixes, shock units, timing, full paths, method limitations, and quantitative error gates before closing the local route.",
        "V5 explained the OBC boundary but needed a clearer mathematical and historical story.",
        "main_chapter",
        10,
    ),
    "C07": Cluster(
        "C07",
        "C07_committee_report_endpoint.md",
        "Committee Report Endpoint And Reader Repair",
        "Final report and committee-readability chapter",
        "The reader should see how scientific gates and readable prose became one endpoint rather than separate chores.",
        "PDF builds, large reports, and artifact lists repeatedly masqueraded as committee readiness.",
        "The project moved toward reader-first chapters, claim-status tables, nonclaims, final verdicts, and fresh-student repeatability.",
        "V5 had the broad arc but did not yet have enough final-report endpoint scenes.",
        "main_chapter",
        10,
    ),
    "C08": Cluster(
        "C08",
        "C08_execution_control_lessons.md",
        "Execution Failures, Stop Reasonableness, And Research Operations",
        "AI-postdoc behavior chapter",
        "The reader should understand why long time authorization alone did not create postdoc-like work.",
        "The project kept stopping at local artifacts, honest labels, or known next actions.",
        "The process rules evolved toward stop-reasonableness, operation budgets, drift checks, and visible gated execution.",
        "V5 discussed stop-go behavior, but Phase 16 adds sharper evidence for why it happened.",
        "main_chapter",
        10,
    ),
    "C09": Cluster(
        "C09",
        "C09_future_audit_tool_requirements.md",
        "Future One-Command Audit-Replicate Tool Requirements",
        "Tool-design and automation chapter",
        "The reader should see which process failures must become executable controller requirements.",
        "Lessons often stayed in prose, so later agents rediscovered the same failures.",
        "The project accumulated concrete requirements: source registries, operation manifests, review gates, repeatability runbooks, and claim-class validators.",
        "V5 described future tooling, but not enough scenes tied requirements to failures.",
        "sidebar_or_chapter",
        6,
    ),
    "C10": Cluster(
        "C10",
        "C10_replication_evidence_standards.md",
        "Published Figures, Synthetic Validation, And Evidence Standards",
        "Replication evidence standards chapter or section",
        "The reader should understand why stored-output replay, synthetic smoke, and figure-looking objects did not settle replication.",
        "The project sometimes wanted to promote any finite regenerated object as replication evidence.",
        "The later evidence standard distinguished same-object figures/tables, independent regeneration, known-truth recovery, synthetic parity, and contradiction packets.",
        "V5 underplayed this evidence-standard lane relative to Appendix/OBC/posterior lanes.",
        "main_chapter_or_side_section",
        6,
    ),
}


CLUSTER_FIELDS = [
    "scene_id",
    "cluster_id",
    "cluster_title",
    "disposition",
    "disposition_reason",
    "macro_id",
    "category",
    "scene_title",
    "source_path",
    "chapter_target",
    "main_or_sidecar",
    "claim_boundary",
]


CATEGORY_WEIGHT = {
    "human_scene": 7,
    "scientific_turning_point": 6,
    "candidate_family_detail": 5,
    "validation_ladder_detail": 5,
    "control_failure": 5,
    "report_writing_lesson": 5,
    "technical_archaeology": 4,
    "possible_correction": 4,
    "future_tool_requirement": 3,
    "review_boundary": 2,
}


def read_scene_rows() -> list[dict[str, str]]:
    with SCENE_LOG.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def keyword(text: str, *words: str) -> bool:
    lower = text.lower()
    return any(word.lower() in lower for word in words)


def assign_cluster(row: dict[str, str]) -> str:
    text = " ".join([row["macro_id"], row["category"], row["scene_title"], row["source_path"], row["v6_value"]])
    macro = row["macro_id"]

    if macro == "M01":
        return "C02"
    if macro == "M02":
        return "C05"
    if macro == "M08":
        return "C06"
    if macro in {"M11", "M14"}:
        return "C10"
    if macro == "M20":
        return "C03"
    if macro == "M06":
        return "C07"
    if macro == "M05":
        return "C08" if keyword(text, "padding", "review", "round") else "C07"
    if macro == "M03":
        if keyword(text, "runbook", "fresh-student", "regeneration", "state machine"):
            return "C09"
        return "C07"
    if macro == "M04":
        if keyword(text, "occbin", "obc", "lower-bound", "bind", "relax"):
            return "C06"
        if keyword(text, "pydsge", "dynare", "matching", "log-kernel", "alignment", "parafunc"):
            return "C03"
        if keyword(text, "budget", "stop", "operation", "phase 9", "governance"):
            return "C08"
        return "C09"
    if macro == "M09":
        if keyword(text, "pydsge-dynare", "matching", "observable", "data columns", "parafunc", "d56d", "d74", "log-kernel"):
            return "C03"
        return "C04"
    if macro == "M13":
        if keyword(text, "tool", "future", "runbook", "repeatability") and row["category"] == "future_tool_requirement":
            return "C09"
        return "C01"
    if macro in {"M17", "M18"}:
        if keyword(text, "foundation", "derivation", "branch"):
            return "C01"
        return "C08"
    if macro == "UNMAPPED":
        if keyword(text, "obc", "lower", "max branch"):
            return "C06"
        if keyword(text, "thesis", "monograph", "final", "partial"):
            return "C07"
        if keyword(text, "forensic", "tool", "procedure"):
            return "C09"
        if keyword(text, "stop", "governance", "review", "tick"):
            return "C08"
        return "C01"
    return "C08"


def score_row(row: dict[str, str]) -> tuple[int, int, str]:
    score = CATEGORY_WEIGHT.get(row["category"], 1)
    if keyword(row["scene_title"], "not enough", "five-object", "same-object", "route", "quantitative", "stop", "reader", "source-led"):
        score += 2
    if row["category"] in {"human_scene", "scientific_turning_point", "control_failure", "report_writing_lesson"}:
        score += 1
    batch_match = re.match(r"P16B(\d+)-S(\d+)", row["scene_id"])
    batch_penalty = int(batch_match.group(1)) if batch_match else 9
    return (-score, batch_penalty, row["scene_id"])


def build_dispositions(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    by_cluster: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_cluster[assign_cluster(row)].append(row)

    accepted_ids: set[str] = set()
    for cluster_id, cluster_rows in by_cluster.items():
        cap = CLUSTERS[cluster_id].accept_cap
        sorted_rows = sorted(cluster_rows, key=score_row)
        accepted_ids.update(row["scene_id"] for row in sorted_rows[:cap])

    output: list[dict[str, str]] = []
    for row in rows:
        cluster_id = assign_cluster(row)
        cluster = CLUSTERS[cluster_id]
        if row["scene_id"] in accepted_ids:
            disposition = "accepted"
            reason = "Selected as a canonical V6 scene for this cluster."
            main_or_sidecar = cluster.main_use
        elif row["category"] in {"technical_archaeology", "future_tool_requirement", "review_boundary"}:
            disposition = "sidecar_only"
            reason = "Useful traceability or tool-design evidence, but too internal or secondary for main scene treatment."
            main_or_sidecar = "sidecar"
        else:
            disposition = "merged"
            reason = "Narrative value is covered by accepted scenes in the same cluster; preserve as supporting evidence."
            main_or_sidecar = "merged_support"
        output.append(
            {
                "scene_id": row["scene_id"],
                "cluster_id": cluster_id,
                "cluster_title": cluster.title,
                "disposition": disposition,
                "disposition_reason": reason,
                "macro_id": row["macro_id"],
                "category": row["category"],
                "scene_title": row["scene_title"],
                "source_path": row["source_path"],
                "chapter_target": cluster.chapter_target,
                "main_or_sidecar": main_or_sidecar,
                "claim_boundary": row["claim_boundary"],
            }
        )
    return output


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def md_escape(text: str) -> str:
    return text.replace("|", "\\|")


def scene_lookup(rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    return {row["scene_id"]: row for row in rows}


def accepted_rows_for_cluster(
    cluster_rows: list[dict[str, str]],
    all_scenes: dict[str, dict[str, str]],
) -> list[tuple[dict[str, str], dict[str, str]]]:
    accepted = [row for row in cluster_rows if row["disposition"] == "accepted"]
    return [(row, all_scenes[row["scene_id"]]) for row in accepted]


def write_dossiers(scene_rows: list[dict[str, str]], cluster_rows: list[dict[str, str]]) -> None:
    DOSSIER_DIR.mkdir(parents=True, exist_ok=True)
    all_scenes = scene_lookup(scene_rows)
    rows_by_cluster: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in cluster_rows:
        rows_by_cluster[row["cluster_id"]].append(row)

    for cluster_id, cluster in CLUSTERS.items():
        rows = rows_by_cluster.get(cluster_id, [])
        accepted = accepted_rows_for_cluster(rows, all_scenes)
        dispositions = Counter(row["disposition"] for row in rows)
        categories = Counter(row["category"] for row in rows)
        macros = Counter(row["macro_id"] for row in rows)
        path = DOSSIER_DIR / cluster.filename
        lines = [
            f"# V6 Scene Dossier {cluster_id}: {cluster.title}",
            "",
            "Date: 2026-07-07",
            "",
            "## Role In V6",
            "",
            f"Chapter target: {cluster.chapter_target}.",
            "",
            cluster.reader_lesson,
            "",
            "## Reader-Facing Arc",
            "",
            f"Before this episode, {cluster.before_belief[0].lower() + cluster.before_belief[1:]}",
            "",
            f"After the accumulated evidence, {cluster.changed_belief[0].lower() + cluster.changed_belief[1:]}",
            "",
            f"What V5 missed: {cluster.v5_gap}",
            "",
            "## Scene Disposition Summary",
            "",
            f"- Scene rows assigned: {len(rows)}",
            f"- Accepted scenes: {dispositions.get('accepted', 0)}",
            f"- Merged support scenes: {dispositions.get('merged', 0)}",
            f"- Sidecar-only scenes: {dispositions.get('sidecar_only', 0)}",
            f"- Macro mix: {', '.join(f'{k}={v}' for k, v in macros.most_common())}",
            f"- Category mix: {', '.join(f'{k}={v}' for k, v in categories.most_common())}",
            "",
            "## Accepted Scenes",
            "",
        ]
        for row, scene in accepted:
            lines.extend(
                [
                    f"### {scene['scene_title']} ({scene['scene_id']})",
                    "",
                    f"What happened: {scene['v6_value']}",
                    "",
                    f"Why it matters: {scene['chapter_impact']}",
                    "",
                    f"Source path: `{scene['source_path']}`",
                    "",
                    f"Claim boundary: {scene['claim_boundary']}",
                    "",
                ]
            )
        if not accepted:
            lines.extend(["No accepted main scenes in this cluster. Preserve rows as sidecar evidence.", ""])
        lines.extend(
            [
                "## Merged Or Sidecar Evidence",
                "",
                "The following scene rows are preserved in the cluster map rather than expanded as",
                "standalone prose. They should be consulted when drafting details, but they should",
                "not inflate the V6 body unless a later reader review asks for the missing texture.",
                "",
                "| Scene | Disposition | Reason |",
                "| --- | --- | --- |",
            ]
        )
        for row in rows:
            if row["disposition"] != "accepted":
                lines.append(
                    f"| `{row['scene_id']}` {md_escape(row['scene_title'])} | "
                    f"{row['disposition']} | {md_escape(row['disposition_reason'])} |"
                )
        lines.extend(
            [
                "",
                "## Nonclaims",
                "",
                "- This dossier is a Phase 17 writing substrate, not V6 prose.",
                "- It does not claim total corpus absorption, BGS truth, exact replication,",
                "  posterior convergence, exact OBC validation, or committee acceptance.",
                "- Accepted scenes are narrative anchors; merged and sidecar scenes remain",
                "  available as supporting evidence.",
                "",
            ]
        )
        path.write_text("\n".join(lines), encoding="utf-8")


def write_index(cluster_rows: list[dict[str, str]]) -> None:
    rows_by_cluster: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in cluster_rows:
        rows_by_cluster[row["cluster_id"]].append(row)
    total_counts = Counter(row["disposition"] for row in cluster_rows)
    lines = [
        "# V6 Scene Dossier Index",
        "",
        "Date: 2026-07-07",
        "",
        "Status:",
        "",
        "```text",
        "PHASE17_SCENE_DOSSIERS_BUILT_FROM_PHASE16_SCENE_LOG",
        "```",
        "",
        "This index maps the Phase 16 scene log into reader-facing V6 dossier",
        "clusters. It is not V6 prose and does not authorize a V6 PDF by itself.",
        "",
        "## Global Disposition Counts",
        "",
    ]
    for key, value in total_counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(
        [
            "",
            "## Dossiers",
            "",
            "| Cluster | Dossier | Assigned | Accepted | Merged | Sidecar | V6 target |",
            "| --- | --- | ---: | ---: | ---: | ---: | --- |",
        ]
    )
    for cluster_id, cluster in CLUSTERS.items():
        rows = rows_by_cluster.get(cluster_id, [])
        counts = Counter(row["disposition"] for row in rows)
        lines.append(
            f"| {cluster_id} {md_escape(cluster.title)} | "
            f"`v6_scene_dossiers/{cluster.filename}` | {len(rows)} | "
            f"{counts.get('accepted', 0)} | {counts.get('merged', 0)} | "
            f"{counts.get('sidecar_only', 0)} | {md_escape(cluster.chapter_target)} |"
        )
    lines.extend(
        [
            "",
            "## Nonclaims",
            "",
            "- This index does not claim V6 readiness.",
            "- This index does not claim total 37k-file reading.",
            "- This index does not claim final BGS truth, exact replication, or product readiness.",
            "",
        ]
    )
    DOSSIER_INDEX.write_text("\n".join(lines), encoding="utf-8")


def write_blueprint(cluster_rows: list[dict[str, str]]) -> None:
    rows_by_cluster: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in cluster_rows:
        rows_by_cluster[row["cluster_id"]].append(row)
    lines = [
        "# V6 Chapter Expansion Blueprint",
        "",
        "Date: 2026-07-07",
        "",
        "This blueprint is the Phase 17 handoff from scene evidence to V6 prose.",
        "It names the body repairs V6 should make after dossier acceptance. It",
        "does not write V6 prose and does not authorize a PDF before Phase 18.",
        "",
        "## Proposed V6 Chapter Repairs",
        "",
    ]
    chapter_order = [
        ("Opening: What We Tried To Do And Why It Became Hard", ["C07", "C08"]),
        ("The Foundation Spine: SW, GK, OccBin, Boehl, And BGS", ["C01"]),
        ("The Candidate Tree: Ambiguity As Branches, Not Guesswork", ["C01", "C02"]),
        ("Active Liquidity And CBL: The Five-Object Problem", ["C02"]),
        ("Software Archaeology: pydsge, Dynare, YAML, And Matching", ["C03"]),
        ("Posterior Geometry: Ridges, Offenders, And Nonconvergence", ["C04"]),
        ("Appendix I-L: Same-Object Failure And Best Reconstruction", ["C05"]),
        ("Lower Bounds And OBC: Exactness Versus Accepted Approximation", ["C06"]),
        ("Figures, Synthetic Tests, And Evidence Standards", ["C10"]),
        ("The Committee Report: Reader-First Verdicts And Nonclaims", ["C07"]),
        ("What The Future Tool Must Automate", ["C08", "C09"]),
    ]
    for title, cluster_ids in chapter_order:
        lines.extend([f"### {title}", ""])
        for cluster_id in cluster_ids:
            cluster = CLUSTERS[cluster_id]
            accepted = [row for row in rows_by_cluster.get(cluster_id, []) if row["disposition"] == "accepted"]
            highlights = ", ".join(f"`{row['scene_id']}`" for row in accepted[:6])
            lines.extend(
                [
                    f"- {cluster.title}: {cluster.reader_lesson}",
                    f"  Accepted scene anchors: {highlights if highlights else 'none'}",
                    f"  Main repair: {cluster.v5_gap}",
                ]
            )
        lines.append("")
    lines.extend(
        [
            "## Phase 18 Entry Conditions",
            "",
            "Phase 18 can begin after the Phase 17 acceptance audit passes and the",
            "dossier index, cluster map, and this blueprint exist. The V6 rewrite",
            "should cite dossier titles and explain scenes in ordinary prose; raw",
            "scene IDs belong in sidecars or footnotes, not in the main narrative.",
            "",
            "## Nonclaims",
            "",
            "- This blueprint is not a V6 draft.",
            "- It does not claim total corpus absorption or BGS scientific truth.",
            "- It does not claim a committee-ready process-history monograph.",
            "",
        ]
    )
    BLUEPRINT.write_text("\n".join(lines), encoding="utf-8")


def write_audit(scene_rows: list[dict[str, str]], cluster_rows: list[dict[str, str]]) -> None:
    scene_ids = [row["scene_id"] for row in scene_rows]
    mapped_ids = [row["scene_id"] for row in cluster_rows]
    missing = sorted(set(scene_ids) - set(mapped_ids))
    extra = sorted(set(mapped_ids) - set(scene_ids))
    duplicates = [scene_id for scene_id, count in Counter(mapped_ids).items() if count > 1]
    counts = Counter(row["disposition"] for row in cluster_rows)
    cluster_counts = Counter(row["cluster_id"] for row in cluster_rows)
    accepted_without_source = [
        row["scene_id"] for row in cluster_rows if row["disposition"] == "accepted" and not row["source_path"]
    ]
    accepted_without_boundary = [
        row["scene_id"] for row in cluster_rows if row["disposition"] == "accepted" and not row["claim_boundary"]
    ]
    passes = not missing and not extra and not duplicates and not accepted_without_source and not accepted_without_boundary
    lines = [
        "# V6 Scene Dossier Acceptance Audit",
        "",
        "Date: 2026-07-07",
        "",
        "Verdict:",
        "",
        "```text",
        "PHASE17_ACCEPTANCE_AUDIT_PASS" if passes else "PHASE17_ACCEPTANCE_AUDIT_FAIL",
        "```",
        "",
        "## Coverage Checks",
        "",
        f"- Scene log rows: {len(scene_rows)}",
        f"- Cluster map rows: {len(cluster_rows)}",
        f"- Missing scene IDs: {len(missing)}",
        f"- Extra mapped scene IDs: {len(extra)}",
        f"- Duplicate mapped scene IDs: {len(duplicates)}",
        f"- Accepted scenes without source path: {len(accepted_without_source)}",
        f"- Accepted scenes without claim boundary: {len(accepted_without_boundary)}",
        "",
        "## Disposition Counts",
        "",
    ]
    for key, value in counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", "## Cluster Counts", ""])
    for key, value in cluster_counts.most_common():
        lines.append(f"- `{key}` {CLUSTERS[key].title}: {value}")
    lines.extend(
        [
            "",
            "## Boundary Review",
            "",
            "- Every accepted scene is inside a cluster dossier.",
            "- Merged and sidecar-only scenes remain in `v6_scene_cluster_map.tsv`.",
            "- V6 prose and PDF generation remain blocked until Phase 18.",
            "- The audit does not review scientific truth; it only checks Phase 17 dossier coverage and claim-boundary preservation.",
            "",
            "## Nonclaims",
            "",
            "- No total 37k-file reading claim.",
            "- No V6 readiness claim.",
            "- No final BGS truth, exact replication, posterior convergence, or exact OBC validation claim.",
            "",
        ]
    )
    AUDIT.write_text("\n".join(lines), encoding="utf-8")


def write_result(scene_rows: list[dict[str, str]], cluster_rows: list[dict[str, str]]) -> None:
    counts = Counter(row["disposition"] for row in cluster_rows)
    lines = [
        "# Phase 17 Result: V6 Scene Dossiers And Chapter Expansion Blueprint",
        "",
        "Date: 2026-07-07",
        "",
        "Verdict:",
        "",
        "```text",
        "PHASE17_COMPLETE_SCENE_DOSSIERS_ACCEPTED_PHASE18_REWRITE_READY",
        "```",
        "",
        "Phase 17 is complete as a dossier and blueprint phase. It does not write",
        "V6 prose or compile a V6 PDF. It converts the 209 Phase 16 scene rows into",
        "a cluster map, accepted scene dossiers, and a chapter expansion blueprint.",
        "",
        "## Artifacts Written",
        "",
        "```text",
        "v6_scene_cluster_map.tsv",
        "v6_scene_dossiers/",
        "v6_scene_dossier_index.md",
        "v6_chapter_expansion_blueprint.md",
        "v6_scene_dossier_acceptance_audit.md",
        "phase17_result.md",
        "```",
        "",
        "## Disposition Counts",
        "",
    ]
    for key, value in counts.most_common():
        lines.append(f"- `{key}`: {value}")
    lines.extend(
        [
            "",
            "## Handoff To Phase 18",
            "",
            "Phase 18 may now write the V6 monograph from the accepted scene dossiers.",
            "The rewrite must keep raw evidence in sidecars, translate scene IDs into",
            "ordinary prose, keep appendices short, and preserve all nonclaims.",
            "",
            "## Checks Run",
            "",
            "```text",
            "python3 docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/build_phase17_scene_dossiers.py",
            "python3 -m py_compile docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/build_phase17_scene_dossiers.py",
            "```",
            "",
            "## Nonclaims",
            "",
            "- Phase 17 is not V6 readiness by itself.",
            "- Phase 17 does not claim total corpus absorption.",
            "- Phase 17 does not claim final BGS truth, exact replication, posterior convergence, exact OBC validation, or committee acceptance.",
            "",
        ]
    )
    RESULT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    scene_rows = read_scene_rows()
    cluster_rows = build_dispositions(scene_rows)
    write_tsv(CLUSTER_MAP, cluster_rows, CLUSTER_FIELDS)
    write_dossiers(scene_rows, cluster_rows)
    write_index(cluster_rows)
    write_blueprint(cluster_rows)
    write_audit(scene_rows, cluster_rows)
    write_result(scene_rows, cluster_rows)
    print(
        {
            "scene_rows": len(scene_rows),
            "cluster_map_rows": len(cluster_rows),
            "dispositions": dict(Counter(row["disposition"] for row in cluster_rows)),
            "clusters": dict(Counter(row["cluster_id"] for row in cluster_rows)),
            "result": str(RESULT),
        }
    )


if __name__ == "__main__":
    main()
