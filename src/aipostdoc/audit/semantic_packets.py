from __future__ import annotations

"""Bounded evaluation for source-bound semantic audit packets.

This module deliberately evaluates only explicitly supplied term evidence. It
does not parse a paper, prove a theorem, or infer semantic correctness from a
packet's existence. Specialist routes such as temporal and assumption audits
remain ``not_checked`` until their adapter supplies a result.
"""

from collections.abc import Mapping
from pathlib import Path
from typing import Any

from aipostdoc.audit.recipe import resolve_regular_file


SCHEMA_VERSION = "audit_semantic_audit_packets_result.v1"
PACKET_SCHEMA_VERSION = "audit_semantic_audit_packets.v1"


def evaluate_semantic_packets(
    payload: Mapping[str, Any], *, corpus_root: Path | None = None
) -> dict[str, Any]:
    """Evaluate the bounded evidence present in a semantic packet document."""

    if payload.get("schema_version") != PACKET_SCHEMA_VERSION:
        return {
            "schema_version": SCHEMA_VERSION,
            "accepted": False,
            "status": "invalid_input",
            "errors": ["semantic_packets_bad_schema"],
            "packets": [],
            "coverage": {"packet_count": 0, "checked_count": 0, "mismatch_count": 0},
            "nonclaims": ["packet_presence_is_not_semantic_proof"],
        }
    rows = payload.get("packets")
    if not isinstance(rows, list) or not rows:
        return {
            "schema_version": SCHEMA_VERSION,
            "accepted": False,
            "status": "invalid_input",
            "errors": ["semantic_packets_missing"],
            "packets": [],
            "coverage": {"packet_count": 0, "checked_count": 0, "mismatch_count": 0},
            "nonclaims": ["packet_presence_is_not_semantic_proof"],
        }

    results: list[dict[str, Any]] = []
    errors: list[str] = []
    for index, raw in enumerate(rows):
        if not isinstance(raw, Mapping):
            errors.append(f"semantic_packet_not_object:{index}")
            continue
        packet_id = raw.get("packet_id")
        if not isinstance(packet_id, str) or not packet_id.strip():
            errors.append(f"semantic_packet_id_missing:{index}")
            continue
        required = raw.get("required_terms", [])
        observed = raw.get("observed_terms", [])
        if not isinstance(required, list) or any(
            not isinstance(item, str) or not item.strip() for item in required
        ):
            errors.append(f"semantic_packet_required_terms_invalid:{packet_id}")
            continue
        if not isinstance(observed, list) or any(
            not isinstance(item, str) or not item.strip() for item in observed
        ):
            errors.append(f"semantic_packet_observed_terms_invalid:{packet_id}")
            continue
        required_set = {item.strip() for item in required}
        observed_set = {item.strip() for item in observed}
        missing = sorted(required_set - observed_set)
        has_term_evidence = bool(required or observed)
        declared_status = raw.get("status")
        witness_results, witness_errors = _evaluate_witnesses(
            raw, packet_id=packet_id, corpus_root=corpus_root
        )
        errors.extend(witness_errors)
        if has_term_evidence:
            computed_status = "mismatch" if missing else "match"
            consistency_error = (
                declared_status
                if declared_status in {"match", "mismatch"}
                and declared_status != computed_status
                else None
            )
            if consistency_error:
                errors.append(
                    f"semantic_packet_declared_status_mismatch:{packet_id}"
                )
            status = computed_status
            checked = True
        else:
            status = "not_checked"
            checked = False
        results.append(
            {
                "packet_id": packet_id,
                "kind": raw.get("kind"),
                "declared_status": declared_status,
                "status": status,
                "checked": checked,
                "required_terms": sorted(required_set),
                "observed_terms": sorted(observed_set),
                "missing_terms": missing,
                "diagnostic_only": True,
                "witnesses": witness_results,
                "witnesses_bound": bool(witness_results),
            }
        )
    checked_count = sum(bool(row["checked"]) for row in results)
    mismatch_count = sum(row["status"] == "mismatch" for row in results)
    return {
        "schema_version": SCHEMA_VERSION,
        "accepted": not errors,
        "status": "accepted" if not errors else "invalid_input",
        "errors": sorted(set(errors)),
        "packets": results,
        "coverage": {
            "packet_count": len(results),
            "checked_count": checked_count,
            "mismatch_count": mismatch_count,
            "witness_count": sum(len(row["witnesses"]) for row in results),
            "witness_failure_count": sum(
                not witness["passed"]
                for row in results
                for witness in row["witnesses"]
            ),
        },
        "nonclaims": [
            "packet_presence_is_not_semantic_proof",
            "term_matching_is_not_equation_equivalence",
            "not_checked_specialist_routes_are_not_cleared",
        ],
    }


def _evaluate_witnesses(
    raw: Mapping[str, Any], *, packet_id: str, corpus_root: Path | None
) -> tuple[list[dict[str, Any]], list[str]]:
    checks = raw.get("witness_checks", [])
    if not checks:
        return [], []
    if corpus_root is None:
        return [], [f"semantic_packet_witness_corpus_missing:{packet_id}"]
    results: list[dict[str, Any]] = []
    errors: list[str] = []
    for check in checks:
        witness_id = str(check["witness_id"])
        path = resolve_regular_file(
            corpus_root, check["path"], label=f"semantic_packet_witness:{packet_id}"
        )
        lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
        start_line = int(check["start_line"])
        end_line = int(check["end_line"])
        excerpt = "\n".join(lines[start_line - 1 : end_line])
        missing = [
            literal
            for literal in check.get("required_literals", [])
            if literal not in excerpt
        ]
        forbidden_found = [
            literal
            for literal in check.get("forbidden_literals", [])
            if literal in excerpt
        ]
        passed = not missing and not forbidden_found
        if not passed:
            errors.append(f"semantic_packet_witness_failed:{packet_id}:{witness_id}")
        results.append(
            {
                "witness_id": witness_id,
                "path": check["path"],
                "start_line": start_line,
                "end_line": end_line,
                "missing_literals": missing,
                "forbidden_literals_found": forbidden_found,
                "passed": passed,
            }
        )
    return results, errors
