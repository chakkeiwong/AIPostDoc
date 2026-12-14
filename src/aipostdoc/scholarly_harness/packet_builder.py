from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from .models import NodeKind, ValidationResult
from .state_builder import assert_spine_frozen
from .store import HarnessStore, StoreError


PACKET_SCHEMA_VERSION = "dynaremcp.scholarly_harness.packet.v1"


def _sha256_json(value: dict[str, Any]) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def _source_slice(repo_root: Path, node: dict[str, Any], *, tail: int | None = None, head: int | None = None) -> str:
    entry = Path(str(node["source_path"]))
    if not entry.is_absolute():
        entry_path = repo_root / entry
    else:
        entry_path = entry
    lines = entry_path.read_text(encoding="utf-8").splitlines()
    start = int(node["start_line"]) - 1
    end = int(node["end_line"])
    selected = lines[start:end]
    if tail is not None:
        selected = selected[-tail:]
    if head is not None:
        selected = selected[:head]
    return "\n".join(selected)


def _contract(store: HarnessStore) -> dict[str, Any]:
    raw = store.get_metadata("contract")
    if raw is None:
        raise StoreError("document contract is missing")
    return json.loads(raw)


def build_work_packet(
    store: HarnessStore,
    *,
    repo_root: Path | None = None,
    node_id: str,
    packet_kind: str,
    page_budget: tuple[int, int] = (6, 12),
    small_unit_reason: str | None = None,
) -> tuple[dict[str, Any], ValidationResult]:
    assert_spine_frozen(store)
    stored_root = store.get_metadata("source_root")
    if stored_root is None:
        raise StoreError("source root metadata is missing")
    source_root = Path(stored_root)
    if repo_root is not None and repo_root.resolve() != source_root.resolve():
        raise StoreError("packet source root does not match the initialized document")
    rows = store.node_rows()
    units = [row for row in rows if row["kind"] in {NodeKind.SECTION.value, NodeKind.SUBSECTION.value}]
    by_id = {str(row["node_id"]): row for row in rows}
    unit_index = next((index for index, row in enumerate(units) if row["node_id"] == node_id), None)
    if unit_index is None:
        raise StoreError(f"{node_id} is not an argument unit")
    active = units[unit_index]
    previous = units[unit_index - 1] if unit_index > 0 else None
    following = units[unit_index + 1] if unit_index + 1 < len(units) else None
    parent = by_id.get(str(active["parent_id"]))
    page_start = active.get("page_start")
    page_end = active.get("page_end")
    errors: list[str] = []
    page_count: int | None = None
    if page_start is not None and page_end is not None:
        page_count = int(page_end) - int(page_start) + 1
        if page_count < page_budget[0] and not (small_unit_reason or "").strip():
            errors.append("argument unit below the page floor requires a natural-boundary reason")
        if page_count > page_budget[1]:
            errors.append("argument unit exceeds the page ceiling and must be split at a natural boundary")
    elif not (small_unit_reason or "").strip():
        errors.append("argument unit without a page map requires a size/boundary reason")
    obligation = store.connection.execute(
        "SELECT payload_json FROM scholarly_facts WHERE kind='part_obligation' AND fact_id=?",
        (active["parent_id"],),
    ).fetchone()
    if active["parent_id"] == "document":
        parent_obligation = _contract(store)["motivation"]
    elif obligation:
        parent_obligation = json.loads(obligation["payload_json"])["obligation"]
    else:
        errors.append("active unit parent obligation is missing")
        parent_obligation = ""
    facts = [
        {**dict(row), "payload": json.loads(row["payload_json"])}
        for row in store.connection.execute(
            "SELECT * FROM scholarly_facts WHERE node_id IN (?, ?, 'document') ORDER BY kind,fact_id",
            (node_id, active["parent_id"]),
        )
    ]
    packet = {
        "schema_version": PACKET_SCHEMA_VERSION,
        "packet_kind": packet_kind,
        "frontier_id": node_id,
        "document_source_hash": store.get_metadata("document_source_hash"),
        "contract": _contract(store),
        "parent": {"node_id": active["parent_id"], "title": parent["title"] if parent else "document", "obligation": parent_obligation},
        "active_unit": {
            "node_id": node_id,
            "title": active["title"],
            "source_path": active["source_path"],
            "source_span": [active["start_line"], active["end_line"]],
            "page_span": [page_start, page_end] if page_start is not None else None,
            "source": _source_slice(source_root, active),
        },
        "rolling_context": {
            "preceding": None if previous is None else {
                "node_id": previous["node_id"],
                "title": previous["title"],
                "ending": _source_slice(source_root, previous, tail=12),
            },
            "following": None if following is None else {
                "node_id": following["node_id"],
                "title": following["title"],
                "opening": _source_slice(source_root, following, head=12),
            },
        },
        "scholarly_facts": facts,
        "unit_size": {"page_count": page_count, "boundary_reason": small_unit_reason},
        "required_outputs": {
            "diagnosis": "rendered anchors and parent obligation before edit",
            "readback": "six anti-local tests, equations, four ledgers, and parent contribution",
            "self_assessment_authoritative": False,
        },
    }
    packet["packet_hash"] = _sha256_json(packet)
    result = ValidationResult(not errors, tuple(errors), details={"packet_hash": packet["packet_hash"], "page_count": page_count})
    return packet, result


def write_packet(path: Path, packet: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(packet, indent=2, sort_keys=True) + "\n", encoding="utf-8")
