from __future__ import annotations

import json
from dataclasses import asdict
from datetime import UTC, datetime
from typing import Mapping

from .models import DocumentContract, DocumentIndex, DocumentState, NodeKind, PartState, ValidationResult
from .store import HarnessStore, StoreError


def freeze_document_spine(
    store: HarnessStore,
    *,
    contract: DocumentContract,
    part_obligations: Mapping[str, str],
    promises: Mapping[str, tuple[str, ...]],
) -> ValidationResult:
    errors = contract.validate()
    parts = store.node_rows(kind=NodeKind.PART)
    part_ids = {str(part["node_id"]) for part in parts}
    if set(part_obligations) != part_ids:
        missing = sorted(part_ids - set(part_obligations))
        extra = sorted(set(part_obligations) - part_ids)
        if missing:
            errors.append("missing Part obligations: " + ", ".join(missing))
        if extra:
            errors.append("unknown Part obligations: " + ", ".join(extra))
    for part_id, obligation in part_obligations.items():
        if not isinstance(obligation, str) or not obligation.strip():
            errors.append(f"Part obligation {part_id} must be non-empty")
    if not promises:
        errors.append("whole-document spine requires at least one opening or Part promise")
    for promise_id, payoff_ids in promises.items():
        if not promise_id.strip() or not payoff_ids:
            errors.append(f"promise {promise_id!r} requires at least one expected payoff")
    if errors:
        return ValidationResult(False, tuple(errors))

    with store.transaction() as conn:
        for part_id, obligation in part_obligations.items():
            conn.execute(
                "INSERT OR REPLACE INTO scholarly_facts(kind,fact_id,node_id,payload_json,status) VALUES ('part_obligation', ?, ?, ?, 'frozen')",
                (part_id, part_id, json.dumps({"obligation": obligation}, sort_keys=True)),
            )
            conn.execute(
                "UPDATE node_states SET state=?, updated_at=? WHERE node_id=?",
                (PartState.OBLIGATION_FROZEN.value, datetime.now(UTC).isoformat(), part_id),
            )
        for promise_id, payoff_ids in promises.items():
            conn.execute(
                "INSERT OR REPLACE INTO scholarly_facts(kind,fact_id,node_id,payload_json,status) VALUES ('promise', ?, 'document', ?, 'open')",
                (promise_id, json.dumps({"payoff_ids": list(payoff_ids)}, sort_keys=True)),
            )
    store.set_metadata("contract", json.dumps(asdict(contract), sort_keys=True, separators=(",", ":")))
    store.set_metadata("document_state", DocumentState.SPINE_AND_MOTIVATION_FROZEN.value)
    store.set_state(
        "document",
        DocumentState.SPINE_AND_MOTIVATION_FROZEN.value,
        event_type="spine_and_motivation_frozen",
        payload={"part_obligations": dict(part_obligations), "promises": {k: list(v) for k, v in promises.items()}},
    )
    return ValidationResult(True, details={"part_count": len(parts), "promise_count": len(promises)})


def assert_spine_frozen(store: HarnessStore) -> None:
    if store.state("document") != DocumentState.SPINE_AND_MOTIVATION_FROZEN.value:
        raise StoreError("whole-document spine and motivation must be frozen before issuing work")


def initialize_run(
    store: HarnessStore,
    index: DocumentIndex,
    contract: DocumentContract,
    *,
    part_obligations: Mapping[str, str],
    promises: Mapping[str, tuple[str, ...]],
) -> ValidationResult:
    store.initialize(index, contract)
    return freeze_document_spine(
        store,
        contract=contract,
        part_obligations=part_obligations,
        promises=promises,
    )
