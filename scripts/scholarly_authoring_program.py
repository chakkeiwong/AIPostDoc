#!/usr/bin/env python3
"""Drive an ordered, content-preserving scholarly authoring pass.

This is a small evidence router, not a prose generator, controller, scorer, or
readability certifier. It deliberately treats the document topic as opaque.
"""

from __future__ import annotations

import argparse
import difflib
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
HIER_PATH = ROOT / "scholarly_hierarchical_readability.py"
SPEC = importlib.util.spec_from_file_location("scholarly_hierarchical_readability", HIER_PATH)
if SPEC is None or SPEC.loader is None:  # pragma: no cover
    raise RuntimeError(f"cannot load {HIER_PATH}")
HIER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(HIER)
WHOLE = HIER.WHOLE

SCHEMA_VERSION = "scholarly_authoring_program.v1"
SURFACE_TERMS = (
    (re.compile(r"\b([A-Za-z]+)\s+\1\b", re.I), "repeated_word"),
    (re.compile(r"\s+[,:;](?=\s|$)"), "space_before_punctuation"),
)
EQUATION_BLOCK = re.compile(
    r"(?:"
    r"\\begin\{(?:equation\*?|align\*?|gather\*?|multline\*?)\}.*?"
    r"\\end\{(?:equation\*?|align\*?|gather\*?|multline\*?)\}"
    r"|\\\[.*?\\\]"
    r")",
    re.S,
)


def _load(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _node_by_id(manifest: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {node["id"]: node for node in manifest.get("inventory", {}).get("nodes", [])}


def _review_order(manifest: dict[str, Any]) -> list[tuple[str, str, str]]:
    """Return review obligations in document order, never source/topic order."""
    nodes = manifest.get("inventory", {}).get("nodes", [])
    node_map = _node_by_id(manifest)
    obligations: list[tuple[str, str, str]] = []
    contract = manifest.get("contract", {})
    for field in HIER.DOCUMENT_FIELDS:
        if not _nonempty(contract.get(field)):
            obligations.append(("document_contract", field, "document"))
    reviews = manifest.get("reviews", {})
    document_review = reviews.get("document", {})
    for field in HIER.DOCUMENT_FIELDS:
        if not _nonempty(document_review.get(field)):
            obligations.append(("document_review", field, "document"))
    # Equation nodes are appended by the structural parser, so restore literal
    # source order before exposing a frontier.
    class_rank = {"part": 0, "chapter": 1, "argument_section": 2, "support_section": 3, "equation": 4}
    ordered_nodes = sorted(
        (node for node in nodes if node.get("node_class") != "document"),
        key=lambda node: (
            str(node.get("source_path") or ""),
            int(node.get("source_line") or 0),
            class_rank.get(str(node.get("node_class")), 9),
        ),
    )
    for node in ordered_nodes:
        node_id = node["id"]
        node_class = node.get("node_class")
        if node_class == "part":
            row = reviews.get("parts", {}).get(node_id, {})
            for field in HIER.PART_FIELDS:
                if not _nonempty(row.get(field)):
                    obligations.append(("part", field, node_id))
            if row.get("density_disposition") not in HIER.DISPOSITIONS:
                obligations.append(("part", "density_disposition", node_id))
        elif node_class == "chapter":
            row = reviews.get("chapters", {}).get(node_id, {})
            for field in HIER.CHAPTER_FIELDS:
                if not _nonempty(row.get(field)):
                    obligations.append(("chapter", field, node_id))
            if row.get("density_disposition") not in HIER.DISPOSITIONS:
                obligations.append(("chapter", "density_disposition", node_id))
        elif node_class == "argument_section":
            row = reviews.get("arguments", {}).get(node_id, {})
            for field in HIER.ARGUMENT_FIELDS:
                if not _nonempty(row.get(field)):
                    obligations.append(("argument", field, node_id))
            tests = row.get("anti_local_tests", {})
            for test in WHOLE.ANTI_LOCAL_TESTS:
                result = tests.get(test, {}) if isinstance(tests, dict) else {}
                for field in ("verdict", "rationale", "evidence_anchor"):
                    invalid_verdict = field == "verdict" and result.get(field) not in {
                        "pass", "fail", "not_applicable"
                    }
                    if invalid_verdict or not _nonempty(result.get(field)):
                        obligations.append(("anti_local", f"{test}.{field}", node_id))
        elif node_class == "support_section":
            row = reviews.get("supports", {}).get(node_id, {})
            for field in HIER.SUPPORT_FIELDS:
                if not _nonempty(row.get(field)):
                    obligations.append(("support", field, node_id))
            if row.get("rollup") not in HIER.ROLLUPS:
                obligations.append(("support", "rollup", node_id))
        elif node_class == "equation":
            row = reviews.get("equations", {}).get(node_id, {})
            if row.get("review_state") not in {
                "continuously_read",
                "repaired_and_regressed",
                "independent_reader_pending",
                "human_accepted",
            }:
                obligations.append(("equation", "review_state", node_id))
            if row.get("classification") not in {"mechanism_bearing", "non_mechanism_display"}:
                obligations.append(("equation", "classification", node_id))
            elif row.get("classification") == "mechanism_bearing":
                for field in WHOLE.MECHANISM_EQUATION_FIELDS:
                    if not _nonempty(row.get(field)):
                        obligations.append(("equation", field, node_id))
            else:
                for field in ("classification_reason", "evidence_anchor"):
                    if not _nonempty(row.get(field)):
                        obligations.append(("equation", field, node_id))
    for row in manifest.get("density_candidates", []):
        if row.get("disposition") not in HIER.DISPOSITIONS:
            obligations.append(("density", "disposition", row.get("id", "")))
        if not _nonempty(row.get("reader_route")):
            obligations.append(("density", "reader_route", row.get("id", "")))
    for name, row in manifest.get("global_audits", {}).items():
        if row.get("status") not in {"pass", "fail", "unresolved"}:
            obligations.append(("global_audit", name, "document"))
        if not _nonempty(row.get("evidence_anchor")):
            obligations.append(("global_audit", f"{name}.evidence_anchor", "document"))
    regressions = manifest.get("regressions", {})
    part_ids = [node["id"] for node in nodes if node.get("node_class") == "part"]
    if len(regressions.get("parts", [])) != len(part_ids):
        obligations.append(("regression", "parts", "document"))
    expected_prefixes = [part_ids[:end] for end in range(2, len(part_ids) + 1, 2)]
    if [row.get("part_ids") for row in regressions.get("cumulative", [])] != expected_prefixes:
        obligations.append(("regression", "cumulative", "document"))
    if not isinstance(regressions.get("document"), dict):
        obligations.append(("regression", "document", "document"))
    return obligations


def _context(manifest: dict[str, Any], node_id: str) -> dict[str, Any]:
    nodes = manifest.get("inventory", {}).get("nodes", [])
    ordered = [node for node in nodes if node.get("node_class") in {"part", "chapter", "argument_section"}]
    node_map = _node_by_id(manifest)
    current = node_map.get(node_id, {"id": node_id})
    ordered_ids = [node["id"] for node in ordered]
    if node_id == "document":
        previous = None
        following = ordered[0] if ordered else None
    elif node_id in ordered_ids:
        index = ordered_ids.index(node_id)
        previous = ordered[index - 1] if index else None
        following = ordered[index + 1] if index + 1 < len(ordered) else None
    else:
        # Support and equation nodes inherit the context of their nearest
        # argument-bearing ancestor rather than an arbitrary first section.
        anchor = current
        seen: set[str] = set()
        while anchor and anchor.get("id") not in seen and anchor.get("id") not in ordered_ids:
            seen.add(str(anchor.get("id")))
            anchor = node_map.get(anchor.get("parent_id"))
        if anchor and anchor.get("id") in ordered_ids:
            index = ordered_ids.index(anchor["id"])
            previous = ordered[index - 1] if index else None
            following = ordered[index + 1] if index + 1 < len(ordered) else None
        else:
            previous = None
            following = ordered[0] if ordered else None
    parent = node_map.get(current.get("parent_id"))
    return {
        "active": {key: current.get(key) for key in ("id", "node_class", "title", "page_start", "page_end", "source_path", "source_line", "parent_id")},
        "parent": {key: parent.get(key) for key in ("id", "node_class", "title", "page_start", "page_end")} if parent else None,
        "preceding_argument": {key: previous.get(key) for key in ("id", "node_class", "title", "page_start", "page_end")} if previous else None,
        "following_argument": {key: following.get(key) for key in ("id", "node_class", "title", "page_start", "page_end")} if following else None,
        "reading_boundary": "diagnose the preceding boundary, active unit, and following opening before editing",
    }


def frontier(manifest: dict[str, Any]) -> dict[str, Any]:
    obligations = _review_order(manifest)
    if not obligations:
        return {
            "schema_version": SCHEMA_VERSION,
            "status": "frontier_complete",
            "next": None,
            "note": "No unresolved process obligation remains; this is not a readability verdict.",
        }
    kind, field, node_id = obligations[0]
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "frontier_open",
        "next": {
            "ordinal": 1,
            "obligation": kind,
            "field": field,
            "node_id": node_id,
            "context": _context(manifest, node_id),
        },
        "remaining_obligations": len(obligations),
        "ordering_rule": "complete the earliest unresolved obligation before later units",
        "no_edit_diagnosis_boundary": True,
    }


def _body(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return text.split("\\begin{document}", 1)[1] if "\\begin{document}" in text else text


def _block_fingerprints(text: str, pattern: re.Pattern[str]) -> list[str]:
    import hashlib

    return [hashlib.sha256(block.encode("utf-8")).hexdigest() for block in pattern.findall(text)]


def delta(baseline: Path, candidate: Path) -> dict[str, Any]:
    before = _body(baseline)
    after = _body(candidate)
    before_lines = before.splitlines()
    after_lines = after.splitlines()
    diff = list(difflib.ndiff(before_lines, after_lines))
    deleted = [line[2:] for line in diff if line.startswith("- ")]
    added = [line[2:] for line in diff if line.startswith("+ ")]
    before_eq = _block_fingerprints(before, EQUATION_BLOCK)
    after_eq = _block_fingerprints(after, EQUATION_BLOCK)
    bibliography_marker = "\\begin{thebibliography}"
    bibliography_before = (
        before.split(bibliography_marker, 1)[-1]
        if bibliography_marker in before
        else None
    )
    bibliography_after = (
        after.split(bibliography_marker, 1)[-1]
        if bibliography_marker in after
        else None
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "baseline": {"path": str(baseline.resolve()), "sha256": WHOLE._sha256(baseline)},
        "candidate": {"path": str(candidate.resolve()), "sha256": WHOLE._sha256(candidate)},
        "body_changed": before != after,
        "added_body_lines": len(added),
        "deleted_body_lines": len(deleted),
        "deleted_lines_sample": deleted[:20],
        "added_lines_sample": added[:20],
        "equation_blocks_changed": before_eq != after_eq,
        "equation_block_count_before": len(before_eq),
        "equation_block_count_after": len(after_eq),
        "bibliography_changed": (
            (bibliography_before is None) != (bibliography_after is None)
            or (
                bibliography_before is not None
                and bibliography_after is not None
                and bibliography_before != bibliography_after
            )
        ),
        "content_preservation_status": (
            "hard_technical_change_requires_review"
            if before_eq != after_eq or bibliography_before != bibliography_after
            else "prose_recomposition_requires_semantic_review"
            if deleted
            else "no_deleted_lines_or_technical_changes_detected"
        ),
    }


def surface(tex: Path, pdf: Path) -> dict[str, Any]:
    text = tex.read_text(encoding="utf-8")
    candidates: list[dict[str, Any]] = []
    for pattern, kind in SURFACE_TERMS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            candidates.append({"kind": kind, "line": line, "text": match.group(0).strip()})
    equations = WHOLE._inventory(tex, pdf)["equations"]
    return {
        "schema_version": SCHEMA_VERSION,
        "tex": {"path": str(tex.resolve()), "sha256": WHOLE._sha256(tex)},
        "pdf": {"path": str(pdf.resolve()), "sha256": WHOLE._sha256(pdf), "pages": WHOLE._pdf_page_count(pdf)},
        "equation_count": len(equations),
        "unlabeled_equations": sum(row.get("label") is None for row in equations),
        "candidates": candidates,
        "disposition_required": True,
        "readability_certified": False,
    }


def validate(manifest_path: Path, baseline: Path, candidate: Path) -> dict[str, Any]:
    manifest = _load(manifest_path)
    errors: list[str] = []
    structural = HIER.validate_manifest(manifest_path)
    if not structural.get("accepted"):
        errors.extend(f"hierarchical: {error}" for error in structural.get("errors", []))
    computed = delta(baseline, candidate)
    if not computed["body_changed"]:
        errors.append("candidate has no computed reader-facing body delta")
    artifact_delta = manifest.get("artifact_delta", {})
    if computed["equation_blocks_changed"] and not _nonempty(
        artifact_delta.get("technical_change_review")
    ):
        errors.append("candidate changes protected equations; substantive human technical-change review required")
    if computed["bibliography_changed"] and not _nonempty(
        artifact_delta.get("bibliography_change_review")
    ):
        errors.append("candidate changes bibliography; substantive human bibliography-change review required")
    if computed["deleted_body_lines"] and not _nonempty(
        manifest.get("artifact_delta", {}).get("content_preservation_review")
    ):
        errors.append("prose recomposition requires a substantive content-preservation review")
    if manifest.get("document", {}).get("tex_path") != str(candidate.resolve()):
        errors.append("manifest candidate path does not match validation candidate")
    if manifest.get("document", {}).get("tex_sha256") != WHOLE._sha256(candidate):
        errors.append("manifest candidate hash is stale")
    if _review_order(manifest):
        errors.append("ordered scholarly obligations remain unresolved")
    return {
        "schema_version": SCHEMA_VERSION,
        "accepted": not errors,
        "certification": "process_complete_not_readability_certified" if not errors else "incomplete",
        "errors": errors,
        "computed_delta": computed,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("frontier")
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p = sub.add_parser("validate")
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--baseline-tex", type=Path, required=True)
    p.add_argument("--candidate-tex", type=Path, required=True)
    p = sub.add_parser("delta")
    p.add_argument("--baseline-tex", type=Path, required=True)
    p.add_argument("--candidate-tex", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p = sub.add_parser("surface")
    p.add_argument("--tex", type=Path, required=True)
    p.add_argument("--pdf", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "frontier":
            result = frontier(_load(args.manifest))
            _write(args.output, result)
            result = {"accepted": True, "output": str(args.output), **result}
        elif args.command == "delta":
            result = delta(args.baseline_tex, args.candidate_tex)
            _write(args.output, result)
            result = {"accepted": True, "output": str(args.output), **result}
        elif args.command == "surface":
            result = surface(args.tex, args.pdf)
            _write(args.output, result)
            result = {"accepted": True, "output": str(args.output), **result}
        else:
            result = validate(args.manifest, args.baseline_tex, args.candidate_tex)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        result = {"accepted": False, "errors": [str(error)]}
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result.get("accepted") else 1


if __name__ == "__main__":
    sys.exit(main())
