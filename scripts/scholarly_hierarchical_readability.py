#!/usr/bin/env python3
"""Build and validate a hierarchy-aware scholarly readability manifest.

This program enforces coverage and evidence boundaries. It deliberately does
not score prose, generate edits, or certify readability, mathematics, or source
truth. The input topic is never interpreted by the program.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
WHOLE_DOCUMENT = ROOT / "scholarly_whole_document_audit.py"
SPEC = importlib.util.spec_from_file_location("scholarly_whole_document_audit", WHOLE_DOCUMENT)
if SPEC is None or SPEC.loader is None:  # pragma: no cover - installation failure
    raise RuntimeError(f"cannot load reusable parser: {WHOLE_DOCUMENT}")
WHOLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WHOLE)


SCHEMA_VERSION = "scholarly_hierarchical_readability.v2"
CLAIM_SCOPES = {
    "not_reviewed",
    "diagnosis_complete",
    "author_repaired_and_regressed_independent_reader_pending",
    "independent_reader_complete_pi_pending",
    "human_accepted",
}
NODE_CLASSES = {"document", "part", "chapter", "argument_section", "support_section", "equation"}
ROLLUPS = {"supports_parent", "qualifies_parent", "technical_detail", "appendix_candidate"}
DISPOSITIONS = {"retain_main", "layer_with_reader_route", "appendix_candidate", "unresolved"}
ARGUMENT_FIELDS = (
    "local_puzzle",
    "prior_insufficiency",
    "smallest_new_object",
    "contribution",
    "boundary",
    "exit_question",
)
PART_FIELDS = (
    "reader_need",
    "cumulative_update",
    "next_part_need",
    "evidence_anchor",
)
CHAPTER_FIELDS = PART_FIELDS
SUPPORT_FIELDS = ("local_role", "unresolved_question", "evidence_anchor")
DOCUMENT_FIELDS = (
    "target_reader",
    "document_purpose",
    "whole_document_question",
    "answer_target",
    "claim_boundary",
    "promise_payoff",
)


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _text_error(value: Any) -> str | None:
    return WHOLE._scholarly_text_error(value)


def _require_fields(row: dict[str, Any], fields: tuple[str, ...], label: str, errors: list[str]) -> None:
    for field in fields:
        if error := _text_error(row.get(field)):
            errors.append(f"{label}.{field} {error}")


def _node_maps(inventory: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    units = inventory["units"]
    nodes: list[dict[str, Any]] = [{
        "id": "document",
        "kind": "document",
        "title": "document",
        "parent_id": None,
        "node_class": "document",
        "page_start": 1,
        "page_end": None,
        "source_path": None,
        "source_line": 1,
        "equation_ids": [],
    }]
    by_id = {"document": nodes[0]}
    for unit in units:
        if unit["kind"] == "part":
            node_class = "part"
        elif unit["kind"] == "chapter":
            node_class = "chapter"
        elif unit["kind"] == "section":
            node_class = "argument_section"
        else:
            node_class = "support_section"
        node = {
            "id": unit["id"],
            "kind": unit["kind"],
            "title": unit["title"],
            "parent_id": unit["parent_id"],
            "node_class": node_class,
            "page_start": unit.get("page_start"),
            "page_end": unit.get("page_end"),
            "source_path": unit.get("source_path"),
            "source_line": unit.get("source_line"),
            "equation_ids": [],
        }
        nodes.append(node)
        by_id[node["id"]] = node
    for equation in inventory["equations"]:
        parent = equation["parent_id"]
        if parent in by_id:
            by_id[parent]["equation_ids"].append(equation["id"])
        node = {
            "id": equation["id"],
            "kind": "equation",
            "title": equation.get("label") or f"display at {equation['source_path']}:{equation['source_line']}",
            "parent_id": parent,
            "node_class": "equation",
            "page_start": equation.get("page"),
            "page_end": equation.get("page"),
            "source_path": equation.get("source_path"),
            "source_line": equation.get("source_line"),
            "equation_ids": [],
        }
        nodes.append(node)
        by_id[node["id"]] = node
    for node in reversed(nodes):
        if node["id"] == "document":
            continue
        descendants = _descendants(node["id"], nodes)
        pages = [
            page
            for descendant in [node, *descendants]
            for page in (descendant.get("page_start"), descendant.get("page_end"))
            if isinstance(page, int)
        ]
        if pages:
            node["page_start"] = min(pages)
            node["page_end"] = max(pages)
    return nodes, by_id


def _argument_ancestor(node_id: str, nodes: list[dict[str, Any]]) -> str | None:
    by_id = {node["id"]: node for node in nodes}
    current = by_id.get(node_id)
    seen: set[str] = set()
    while current is not None and current["id"] not in seen:
        seen.add(current["id"])
        parent = by_id.get(current.get("parent_id"))
        if parent is None:
            return None
        if parent.get("node_class") == "argument_section":
            return parent["id"]
        current = parent
    return None


def _descendants(node_id: str, nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    children: dict[str, list[dict[str, Any]]] = {}
    for node in nodes:
        parent = node.get("parent_id")
        if parent:
            children.setdefault(parent, []).append(node)
    result: list[dict[str, Any]] = []
    frontier = list(children.get(node_id, []))
    while frontier:
        current = frontier.pop(0)
        result.append(current)
        frontier[0:0] = children.get(current["id"], [])
    return result


def _source_interval_metrics(
    node: dict[str, Any], later_line: int | None, tex: Path
) -> dict[str, int]:
    if node.get("source_path") not in {None, tex.name}:
        return {"tables": 0, "list_items": 0, "callouts": 0}
    lines = tex.read_text(encoding="utf-8").splitlines()
    start = max(0, int(node.get("source_line") or 1) - 1)
    end = max(start + 1, (later_line - 1) if later_line else len(lines))
    text = "\n".join(lines[start:end])
    return {
        "tables": len(re.findall(r"\\begin\{(?:longtable|table\*?|tabularx?)\}", text)),
        "list_items": len(re.findall(r"^\s*\\item\b", text, flags=re.MULTILINE)),
        "callouts": len(re.findall(r"\\begin\{[^{}]*(?:box|quote)[^{}]*\}", text, flags=re.I)),
    }


def _density_candidates(
    nodes: list[dict[str, Any]], document_pages: int, tex: Path
) -> list[dict[str, Any]]:
    parts = [node for node in nodes if node["node_class"] == "part"]
    candidates: list[dict[str, Any]] = []
    for index, part in enumerate(parts, start=1):
        descendants = _descendants(part["id"], nodes)
        support_count = sum(node["node_class"] == "support_section" for node in descendants)
        equation_count = sum(len(node["equation_ids"]) for node in descendants)
        next_part_line = parts[index].get("source_line") if index < len(parts) else None
        metrics = _source_interval_metrics(part, next_part_line, tex)
        start = part.get("page_start") or 1
        end = part.get("page_end") or document_pages
        page_span = max(1, end - start + 1)
        structural_load = support_count + equation_count + 2 * metrics["tables"] + metrics["list_items"]
        if structural_load / page_span >= 1.5 or metrics["list_items"] >= 12 or metrics["tables"] >= 3:
            candidates.append({
                "id": f"density-part-{index}",
                "node_ids": [part["id"], *[node["id"] for node in descendants]],
                "evidence": (
                    f"structural run: {support_count} subordinate headings, "
                    f"{equation_count} displays, {metrics['tables']} tables, "
                    f"{metrics['list_items']} list items, {metrics['callouts']} callouts, "
                    f"pages {start}-{end}"
                ),
                "disposition": "",
                "reader_route": "",
            })
    return candidates


def _artifact_delta(tex: Path, baseline_tex: Path | None) -> dict[str, Any]:
    if baseline_tex is None:
        return {
            "baseline_tex_path": "",
            "baseline_tex_sha256": "",
            "baseline_source_tree_sha256": "",
            "candidate_tex_sha256": WHOLE._sha256(tex),
            "candidate_source_tree_sha256": WHOLE._source_tree_sha256(tex),
            "body_changed": False,
            "reader_facing_delta": "",
        }
    baseline = baseline_tex.resolve()
    return {
        "baseline_tex_path": str(baseline),
        "baseline_tex_sha256": WHOLE._sha256(baseline),
        "baseline_source_tree_sha256": WHOLE._source_tree_sha256(baseline),
        "candidate_tex_sha256": WHOLE._sha256(tex),
        "candidate_source_tree_sha256": WHOLE._source_tree_sha256(tex),
        "body_changed": WHOLE._source_tree_sha256(baseline) != WHOLE._source_tree_sha256(tex),
        "reader_facing_delta": "",
    }


def _new_manifest(tex: Path, pdf: Path, baseline_tex: Path | None = None) -> dict[str, Any]:
    inventory = WHOLE._inventory(tex, pdf)
    nodes, _ = _node_maps(inventory)
    document_pages = WHOLE._pdf_page_count(pdf)
    nodes[0]["page_end"] = document_pages
    parts = [node for node in nodes if node["node_class"] == "part"]
    chapters = [node for node in nodes if node["node_class"] == "chapter"]
    arguments = [node for node in nodes if node["node_class"] == "argument_section"]
    supports = [node for node in nodes if node["node_class"] == "support_section"]
    equations = inventory["equations"]
    return {
        "schema_version": SCHEMA_VERSION,
        "stage": "diagnosis",
        "claim_scope": "not_reviewed",
        "certification_boundary": "process_evidence_only_not_readability_mathematical_or_source_truth",
        "document": {
            "tex_path": str(tex.resolve()),
            "pdf_path": str(pdf.resolve()),
            "tex_sha256": WHOLE._sha256(tex),
            "source_tree_sha256": WHOLE._source_tree_sha256(tex),
            "pdf_sha256": WHOLE._sha256(pdf),
            "pdf_pages": document_pages,
        },
        "inventory": {"source": inventory, "nodes": nodes},
        "contract": {field: "" for field in DOCUMENT_FIELDS},
        "reviews": {
            "document": {field: "" for field in DOCUMENT_FIELDS},
            "parts": {
                node["id"]: {field: "" for field in PART_FIELDS} for node in parts
            },
            "chapters": {
                node["id"]: {field: "" for field in CHAPTER_FIELDS} for node in chapters
            },
            "arguments": {
                node["id"]: {
                    **{field: "" for field in ARGUMENT_FIELDS},
                    "anti_local_tests": {
                        name: {"verdict": "", "rationale": "", "evidence_anchor": ""}
                        for name in WHOLE.ANTI_LOCAL_TESTS
                    },
                }
                for node in arguments
            },
            "supports": {
                node["id"]: {
                    "parent_argument_id": _argument_ancestor(node["id"], nodes) or "",
                    "local_role": "",
                    "unresolved_question": "",
                    "rollup": "",
                    "evidence_anchor": "",
                }
                for node in supports
            },
            "equations": {
                equation["id"]: {
                    "review_state": "not_reviewed",
                    "classification": "pending",
                    "classification_reason": "",
                }
                for equation in equations
            },
        },
        "density_candidates": _density_candidates(nodes, document_pages, tex),
        "global_audits": {
            name: {"status": "pending", "evidence_anchor": ""}
            for name in WHOLE.GLOBAL_AUDITS
        },
        "artifact_delta": _artifact_delta(tex, baseline_tex),
        "regressions": {"parts": [], "cumulative": [], "document": None},
        "independent_reader": None,
        "pi_verdict": None,
    }


def _validate_hashes(manifest: dict[str, Any], errors: list[str]) -> None:
    document = manifest.get("document")
    if not isinstance(document, dict):
        errors.append("document binding is missing")
        return
    for kind in ("tex", "pdf"):
        path = Path(document.get(f"{kind}_path", ""))
        if not path.is_file() or WHOLE._sha256(path) != document.get(f"{kind}_sha256"):
            errors.append(f"{kind.upper()} binding is missing or stale")
    tex_path = Path(document.get("tex_path", ""))
    if tex_path.is_file() and WHOLE._source_tree_sha256(tex_path) != document.get("source_tree_sha256"):
        errors.append("active TeX source-tree binding is missing or stale")


def _validate_hierarchy(manifest: dict[str, Any], errors: list[str]) -> None:
    nodes = manifest.get("inventory", {}).get("nodes")
    if not isinstance(nodes, list) or not nodes or nodes[0].get("id") != "document":
        errors.append("hierarchy must contain a document root")
        return
    ids = [node.get("id") for node in nodes]
    if any(not isinstance(node_id, str) for node_id in ids) or len(ids) != len(set(ids)):
        errors.append("hierarchy node IDs must be unique")
    known = set(ids)
    for node in nodes:
        if node.get("node_class") not in NODE_CLASSES:
            errors.append(f"node {node.get('id')} has an unsupported node class")
        parent = node.get("parent_id")
        if node.get("id") != "document" and parent not in known:
            errors.append(f"node {node.get('id')} has an unknown parent")
    expected_classes = {
        "document": 1,
        "part": sum(node.get("kind") == "part" for node in nodes),
        "chapter": sum(node.get("kind") == "chapter" for node in nodes),
        "argument_section": sum(node.get("kind") == "section" for node in nodes),
        "support_section": sum(node.get("kind") in {"subsection", "subsubsection", "paragraph"} for node in nodes),
        "equation": len(manifest.get("inventory", {}).get("source", {}).get("equations", [])),
    }
    for node_class, count in expected_classes.items():
        actual = sum(node.get("node_class") == node_class for node in nodes)
        if actual != count:
            errors.append(f"hierarchy class {node_class} count does not match structural inventory")


def _validate_reviews(manifest: dict[str, Any], errors: list[str]) -> None:
    nodes = manifest["inventory"]["nodes"]
    by_class = {
        node_class: {node["id"] for node in nodes if node["node_class"] == node_class}
        for node_class in NODE_CLASSES
    }
    reviews = manifest.get("reviews")
    if not isinstance(reviews, dict):
        errors.append("reviews object is missing")
        return
    _require_fields(reviews.get("document", {}), DOCUMENT_FIELDS, "reviews.document", errors)
    for key, fields, label in (
        ("parts", PART_FIELDS, "part"),
        ("chapters", CHAPTER_FIELDS, "chapter"),
        ("arguments", ARGUMENT_FIELDS, "argument"),
        ("supports", SUPPORT_FIELDS, "support"),
    ):
        rows = reviews.get(key)
        expected = by_class["part" if key == "parts" else "chapter" if key == "chapters" else "argument_section" if key == "arguments" else "support_section"]
        if not isinstance(rows, dict) or set(rows) != expected:
            errors.append(f"{key} review coverage must exactly match hierarchy")
            continue
        for node_id, row in rows.items():
            if not isinstance(row, dict):
                errors.append(f"{label} review {node_id} must be an object")
                continue
            _require_fields(row, fields, f"{label} {node_id}", errors)
            if key in {"parts", "chapters"} and row.get("density_disposition") not in DISPOSITIONS:
                errors.append(f"{label} {node_id}.density_disposition must be a valid disposition")
            if key == "supports":
                if row.get("rollup") not in ROLLUPS:
                    errors.append(f"support {node_id}.rollup must be a valid parent rollup")
                parent = row.get("parent_argument_id")
                actual_parent = _argument_ancestor(node_id, nodes)
                if actual_parent is None:
                    errors.append(f"support {node_id} has no argument-section ancestor")
                elif parent != actual_parent:
                    errors.append(f"support {node_id} must link to its actual argument-section ancestor")
            if key == "arguments":
                tests = row.get("anti_local_tests")
                if not isinstance(tests, dict) or set(tests) != set(WHOLE.ANTI_LOCAL_TESTS):
                    errors.append(f"argument {node_id} requires all anti-local tests")
                else:
                    for name, result in tests.items():
                        if result.get("verdict") not in {"pass", "fail", "not_applicable"}:
                            errors.append(f"argument {node_id} anti-local {name} lacks a verdict")
                        if error := _text_error(result.get("rationale")):
                            errors.append(f"argument {node_id} anti-local {name}.rationale {error}")
                        if not WHOLE._nonempty(result.get("evidence_anchor")):
                            errors.append(f"argument {node_id} anti-local {name} lacks an evidence anchor")
        valid_rows = [(node_id, row) for node_id, row in rows.items() if isinstance(row, dict)]
        errors.extend(WHOLE._duplicate_evidence_errors(valid_rows, fields, label=key))

    equations = reviews.get("equations")
    expected_equations = {row["id"] for row in manifest["inventory"]["source"]["equations"]}
    if not isinstance(equations, dict) or set(equations) != expected_equations:
        errors.append("equation review coverage must exactly match inventory")
        return
    for equation_id, row in equations.items():
        if not isinstance(row, dict):
            errors.append(f"equation review {equation_id} must be an object")
            continue
        if row.get("review_state") not in {"continuously_read", "repaired_and_regressed", "independent_reader_pending", "human_accepted"}:
            errors.append(f"equation {equation_id} has not been reviewed")
        classification = row.get("classification")
        if classification == "non_mechanism_display":
            if not WHOLE._nonempty(row.get("classification_reason")) or not WHOLE._nonempty(row.get("evidence_anchor")):
                errors.append(f"equation {equation_id} non-mechanism classification lacks reason/anchor")
        elif classification == "mechanism_bearing":
            for field in WHOLE.MECHANISM_EQUATION_FIELDS:
                if error := _text_error(row.get(field)):
                    errors.append(f"equation {equation_id}.{field} {error}")
        else:
            errors.append(f"equation {equation_id} requires a classification")
    valid_equations = [
        (equation_id, row) for equation_id, row in equations.items() if isinstance(row, dict)
    ]
    errors.extend(WHOLE._duplicate_evidence_errors(valid_equations, WHOLE.MECHANISM_EQUATION_FIELDS, label="equations"))


def _validate_density(manifest: dict[str, Any], errors: list[str]) -> None:
    candidates = manifest.get("density_candidates")
    if not isinstance(candidates, list):
        errors.append("density_candidates must be a list")
        return
    node_ids = {node["id"] for node in manifest["inventory"]["nodes"]}
    for candidate in candidates:
        if not isinstance(candidate, dict):
            errors.append("density candidate must be an object")
            continue
        if candidate.get("disposition") not in DISPOSITIONS:
            errors.append(f"density candidate {candidate.get('id')} lacks a disposition")
        if not isinstance(candidate.get("node_ids"), list) or not set(candidate["node_ids"]).issubset(node_ids):
            errors.append(f"density candidate {candidate.get('id')} has invalid nodes")
        if not WHOLE._nonempty(candidate.get("evidence")) or not WHOLE._nonempty(candidate.get("reader_route")):
            errors.append(f"density candidate {candidate.get('id')} lacks structural evidence or reader route")


def _validate_global(manifest: dict[str, Any], errors: list[str]) -> None:
    audits = manifest.get("global_audits")
    if not isinstance(audits, dict) or set(audits) != set(WHOLE.GLOBAL_AUDITS):
        errors.append("global audits are incomplete")
        return
    for name, row in audits.items():
        if row.get("status") not in {"pass", "fail", "unresolved"}:
            errors.append(f"global audit {name} lacks a verdict")
        if not WHOLE._nonempty(row.get("evidence_anchor")):
            errors.append(f"global audit {name} lacks an evidence anchor")


def _validate_artifact_and_regressions(manifest: dict[str, Any], errors: list[str]) -> None:
    delta = manifest.get("artifact_delta")
    if manifest.get("stage") != "final":
        return
    current_hash = manifest["document"]["tex_sha256"]
    current_source_tree_hash = manifest["document"]["source_tree_sha256"]
    current_path = Path(manifest["document"]["tex_path"])
    baseline_path_value = delta.get("baseline_tex_path") if isinstance(delta, dict) else None
    baseline_path = Path(baseline_path_value) if WHOLE._nonempty(baseline_path_value) else None
    if baseline_path is None or not baseline_path.is_file():
        errors.append("candidate requires a readable baseline TeX binding")
    else:
        actual_baseline_hash = WHOLE._sha256(baseline_path)
        actual_baseline_source_tree_hash = WHOLE._source_tree_sha256(baseline_path)
        actual_body_changed = actual_baseline_source_tree_hash != WHOLE._source_tree_sha256(current_path)
        if delta.get("baseline_tex_sha256") != actual_baseline_hash:
            errors.append("artifact delta baseline hash is stale")
        if delta.get("baseline_source_tree_sha256") != actual_baseline_source_tree_hash:
            errors.append("artifact delta baseline source-tree hash is stale")
        if delta.get("candidate_tex_sha256") != current_hash:
            errors.append("artifact delta candidate hash is stale")
        if delta.get("candidate_source_tree_sha256") != current_source_tree_hash:
            errors.append("artifact delta candidate source-tree hash is stale")
        if delta.get("body_changed") is not actual_body_changed:
            errors.append("artifact delta body-change flag does not match the bound files")
        if not actual_body_changed:
            errors.append("candidate requires a reader-facing body delta (source-tree unchanged)")
        if not WHOLE._nonempty(delta.get("reader_facing_delta")):
            errors.append("artifact delta requires a reader-facing explanation")
    regressions = manifest.get("regressions")
    if not isinstance(regressions, dict):
        errors.append("final candidate requires regressions")
        return
    parts = [node for node in manifest["inventory"]["nodes"] if node["node_class"] == "part"]
    part_ids = [node["id"] for node in parts]
    part_rows = regressions.get("parts")
    if (
        not isinstance(part_rows, list)
        or len(part_rows) != len(parts)
        or any(not isinstance(row, dict) for row in part_rows)
        or [row.get("part_id") for row in part_rows] != part_ids
    ):
        errors.append("Part regressions must cover every Part")
    cumulative_rows = regressions.get("cumulative")
    expected_cumulative = [part_ids[:end] for end in range(2, len(part_ids) + 1, 2)]
    if (
        not isinstance(cumulative_rows, list)
        or any(not isinstance(row, dict) for row in cumulative_rows)
        or [row.get("part_ids") for row in cumulative_rows] != expected_cumulative
    ):
        errors.append("cumulative regressions must cover the exact ordered prefix after every two Parts")
    if not isinstance(regressions.get("document"), dict):
        errors.append("document regression is required")
    for key in ("parts", "cumulative"):
        rows = regressions.get(key, [])
        if not isinstance(rows, list):
            continue
        for row in rows:
            if not isinstance(row, dict):
                errors.append(f"{key} regression row must be an object")
                continue
            if row.get("tex_sha256") != manifest["document"]["tex_sha256"] or row.get("pdf_sha256") != manifest["document"]["pdf_sha256"]:
                errors.append(f"{key} regression is stale")
            if row.get("source_tree_sha256") != manifest["document"]["source_tree_sha256"]:
                errors.append(f"{key} regression source-tree binding is stale")
            if row.get("verdict") not in {"pass", "fail"}:
                errors.append(f"{key} regression lacks a verdict")
            elif row.get("verdict") != "pass":
                errors.append(f"{key} regression does not support a repaired-and-regressed claim")
            for field in ("entry_state", "contribution", "exit_state", "next_question", "evidence_anchor"):
                if error := _text_error(row.get(field)):
                    errors.append(f"{key} regression {field} {error}")
    if isinstance(regressions.get("document"), dict):
        if regressions["document"].get("tex_sha256") != manifest["document"]["tex_sha256"] or regressions["document"].get("pdf_sha256") != manifest["document"]["pdf_sha256"]:
            errors.append("document regression is stale")
        if regressions["document"].get("source_tree_sha256") != manifest["document"]["source_tree_sha256"]:
            errors.append("document regression source-tree binding is stale")
        if regressions["document"].get("verdict") != "pass":
            errors.append("document regression does not support a repaired-and-regressed claim")
        for field in ("entry_state", "contribution", "exit_state", "next_question", "evidence_anchor"):
            if error := _text_error(regressions["document"].get(field)):
                errors.append(f"document regression {field} {error}")


def validate_manifest(path: Path) -> dict[str, Any]:
    manifest = _load_json(path)
    errors: list[str] = []
    if manifest.get("schema_version") != SCHEMA_VERSION:
        errors.append("unsupported schema version")
    if manifest.get("stage") not in {"diagnosis", "final"}:
        errors.append("stage must be diagnosis or final")
    if manifest.get("claim_scope") not in CLAIM_SCOPES:
        errors.append("unsupported claim scope")
    if manifest.get("claim_scope") in {
        "author_repaired_and_regressed_independent_reader_pending",
        "independent_reader_complete_pi_pending",
        "human_accepted",
    } and manifest.get("stage") != "final":
        errors.append("repaired, reader-reviewed, and accepted claims require final stage")
    _validate_hashes(manifest, errors)
    _validate_hierarchy(manifest, errors)
    contract = manifest.get("contract")
    if not isinstance(contract, dict):
        errors.append("document contract is missing")
    else:
        _require_fields(contract, DOCUMENT_FIELDS, "contract", errors)
    _validate_reviews(manifest, errors)
    _validate_density(manifest, errors)
    _validate_global(manifest, errors)
    _validate_artifact_and_regressions(manifest, errors)
    scope = manifest.get("claim_scope")
    if scope in {"independent_reader_complete_pi_pending", "human_accepted"}:
        independent = manifest.get("independent_reader")
        if not isinstance(independent, dict) or independent.get("reviewer_role") != "independent_low_context_reader":
            errors.append("author cannot satisfy independent-reader boundary")
        else:
            if independent.get("verdict") not in {"pass", "revise", "fail"}:
                errors.append("independent reader requires an explicit verdict")
            for field in ("puzzle", "spine", "technical_accessibility", "remaining_confusion", "evidence_anchor"):
                if error := _text_error(independent.get(field)):
                    errors.append(f"independent_reader.{field} {error}")
    if scope == "human_accepted":
        pi = manifest.get("pi_verdict")
        if not isinstance(pi, dict) or pi.get("reviewer_role") != "principal_investigator" or pi.get("verdict") != "accept":
            errors.append("human acceptance requires PI acceptance")
        else:
            for field in ("rationale", "evidence_anchor"):
                if error := _text_error(pi.get(field)):
                    errors.append(f"pi_verdict.{field} {error}")
    return {
        "accepted": not errors,
        "schema_version": SCHEMA_VERSION,
        "stage": manifest.get("stage"),
        "claim_scope": scope,
        "certification": "hierarchical_process_evidence_complete_not_readability_certified" if not errors else "incomplete",
        "counts": {
            "nodes": len(manifest.get("inventory", {}).get("nodes", [])),
            "parts": sum(node.get("node_class") == "part" for node in manifest.get("inventory", {}).get("nodes", [])),
            "chapters": sum(node.get("node_class") == "chapter" for node in manifest.get("inventory", {}).get("nodes", [])),
            "argument_sections": sum(node.get("node_class") == "argument_section" for node in manifest.get("inventory", {}).get("nodes", [])),
            "support_sections": sum(node.get("node_class") == "support_section" for node in manifest.get("inventory", {}).get("nodes", [])),
            "equations": len(manifest.get("inventory", {}).get("source", {}).get("equations", [])),
            "density_candidates": len(manifest.get("density_candidates", [])),
        },
        "errors": errors,
    }


def _brief(manifest: dict[str, Any]) -> str:
    nodes = manifest["inventory"]["nodes"]
    lines = [
        "# Hierarchical Scholarly Authoring Brief",
        "",
        "> Navigation and repair obligations only. This brief cannot certify readability or scholarship.",
        "",
        f"Document pages: {manifest['document']['pdf_pages']}",
        f"Parts: {sum(node['node_class'] == 'part' for node in nodes)}",
        f"Chapters: {sum(node['node_class'] == 'chapter' for node in nodes)}",
        f"Argument sections: {sum(node['node_class'] == 'argument_section' for node in nodes)}",
        f"Support sections: {sum(node['node_class'] == 'support_section' for node in nodes)}",
        f"Displayed equations: {len(manifest['inventory']['source']['equations'])}",
        "",
        "## Ordered Frontier",
        "",
    ]
    for node in nodes:
        if node["node_class"] in {"part", "chapter", "argument_section"}:
            lines.append(f"- `{node['node_class']}` `{node['id']}` pages {node.get('page_start')}-{node.get('page_end')}: {node['title']}")
    lines.extend(["", "## Density Candidates", ""])
    for candidate in manifest.get("density_candidates", []):
        lines.append(f"- `{candidate['id']}`: {candidate['evidence']} Disposition required; no deletion is implied.")
    lines.extend([
        "",
        "## Unresolved Obligations",
        "",
        f"- Document contract fields remaining: {sum(not WHOLE._nonempty(value) for value in manifest.get('contract', {}).values())}",
        f"- Part reviews remaining: {sum(any(not WHOLE._nonempty(row.get(field)) for field in PART_FIELDS) for row in manifest.get('reviews', {}).get('parts', {}).values())}",
        f"- Argument reviews remaining: {sum(any(not WHOLE._nonempty(row.get(field)) for field in ARGUMENT_FIELDS) for row in manifest.get('reviews', {}).get('arguments', {}).values())}",
        f"- Support rollups remaining: {sum(row.get('rollup') not in ROLLUPS for row in manifest.get('reviews', {}).get('supports', {}).values())}",
        f"- Equation classifications remaining: {sum(row.get('classification') not in {'mechanism_bearing', 'non_mechanism_display'} for row in manifest.get('reviews', {}).get('equations', {}).values())}",
        f"- Bound baseline body delta present: {bool(manifest.get('artifact_delta', {}).get('body_changed'))}",
        "",
        "## Completion Boundary",
        "",
        "A final claim requires a reader-facing TeX delta bound to an actual baseline, current Part/cumulative/document regressions, and independent-reader/PI evidence only when claimed.",
    ])
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    init = subparsers.add_parser("init")
    init.add_argument("--tex", type=Path, required=True)
    init.add_argument("--pdf", type=Path, required=True)
    init.add_argument("--baseline-tex", type=Path)
    init.add_argument("--output", type=Path, required=True)
    validate = subparsers.add_parser("validate")
    validate.add_argument("--manifest", type=Path, required=True)
    brief = subparsers.add_parser("brief")
    brief.add_argument("--manifest", type=Path, required=True)
    brief.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            manifest = _new_manifest(args.tex, args.pdf, args.baseline_tex)
            _write_json(args.output, manifest)
            result = {"accepted": True, "output": str(args.output), "claim_scope": "not_reviewed", "nodes": len(manifest["inventory"]["nodes"]), "equations": len(manifest["inventory"]["source"]["equations"]), "density_candidates": len(manifest["density_candidates"])}
        elif args.command == "validate":
            result = validate_manifest(args.manifest)
        else:
            manifest = _load_json(args.manifest)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(_brief(manifest), encoding="utf-8")
            result = {"accepted": True, "output": str(args.output), "claim_scope": manifest.get("claim_scope")}
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        result = {"accepted": False, "errors": [str(error)]}
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    sys.exit(main())
