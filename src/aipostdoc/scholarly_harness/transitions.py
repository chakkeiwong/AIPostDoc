from __future__ import annotations

import json
from collections.abc import Mapping
from datetime import UTC, datetime
from typing import Any

from .models import ARGUMENT_UNIT_TRANSITIONS, ArgumentUnitState, ValidationResult
from .store import HarnessStore, StoreError
from .validators import (
    validate_changed_anchors,
    validate_diagnosis,
    validate_readback,
    validate_semantic_verification,
)


class HarnessController:
    def __init__(self, store: HarnessStore):
        self.store = store

    def _active(self, node_id: str) -> dict[str, Any]:
        work = self.store.active_work()
        if work is None or work["node_id"] != node_id:
            raise StoreError(f"{node_id} is not the active frontier")
        return work

    def _expect(self, node_id: str, state: ArgumentUnitState) -> None:
        actual = self.store.state(node_id)
        if actual != state.value:
            raise StoreError(f"{node_id} requires state {state.value}, found {actual}")

    def _advance(self, node_id: str, current: ArgumentUnitState, *, payload: dict[str, Any] | None = None) -> None:
        self._expect(node_id, current)
        next_state = ARGUMENT_UNIT_TRANSITIONS[current]
        self.store.set_state(node_id, next_state.value, payload=payload)

    def _equation_ids(self, node_id: str) -> list[str]:
        return [
            str(row["node_id"])
            for row in self.store.descendants(node_id)
            if row["kind"] == "equation"
        ]

    def record_baseline_render(self, node_id: str, *, source_hash: str, pdf_hash: str, pages: list[int]) -> None:
        work = self._active(node_id)
        self._expect(node_id, ArgumentUnitState.BASELINE_RENDER_REQUIRED)
        if not source_hash or not pdf_hash or not pages:
            raise StoreError("baseline render requires source/PDF hashes and pages")
        with self.store.transaction() as conn:
            conn.execute(
                "UPDATE work_items SET baseline_source_hash=?, baseline_pdf_hash=?, updated_at=? WHERE work_id=?",
                (source_hash, pdf_hash, datetime.now(UTC).isoformat(), work["work_id"]),
            )
        self.store.set_state(
            node_id,
            ArgumentUnitState.FRONTIER_DIAGNOSIS_REQUIRED.value,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            event_type="baseline_render_recorded",
            payload={"pages": pages},
        )

    def record_diagnosis(self, node_id: str, payload: Mapping[str, Any], *, current_source_hash: str) -> ValidationResult:
        work = self._active(node_id)
        self._expect(node_id, ArgumentUnitState.FRONTIER_DIAGNOSIS_REQUIRED)
        if current_source_hash != work["baseline_source_hash"]:
            raise StoreError("target changed during diagnosis-only phase")
        result = validate_diagnosis(
            payload,
            expected_node_id=node_id,
            expected_source_hash=str(work["baseline_source_hash"]),
            expected_pdf_hash=str(work["baseline_pdf_hash"]),
        )
        if not result.accepted:
            return result
        self.store.record_parent_obligation(node_id, str(payload["parent_obligation"]))
        with self.store.transaction() as conn:
            conn.execute(
                "UPDATE work_items SET allowed_anchors_json=?, packet_hash=?, updated_at=? WHERE work_id=?",
                (
                    json.dumps(result.details["allowed_edit_anchors"], sort_keys=True),
                    str(payload.get("packet_hash", "")),
                    datetime.now(UTC).isoformat(),
                    work["work_id"],
                ),
            )
        self._advance(node_id, ArgumentUnitState.FRONTIER_DIAGNOSIS_REQUIRED, payload=dict(payload))
        return result

    def mark_proposal_ready(self, node_id: str) -> None:
        self._active(node_id)
        self._advance(node_id, ArgumentUnitState.RENDERED_DIAGNOSIS_RECORDED)

    def validate_proposal(self, node_id: str, *, proposed_anchors: list[str]) -> ValidationResult:
        work = self._active(node_id)
        self._expect(node_id, ArgumentUnitState.PROPOSAL_READY)
        allowed = json.loads(work["allowed_anchors_json"])
        result = validate_changed_anchors(proposed_anchors, allowed)
        if result.accepted:
            self._advance(node_id, ArgumentUnitState.PROPOSAL_READY, payload={"proposed_anchors": proposed_anchors})
        return result

    def record_edit(
        self,
        node_id: str,
        *,
        changed_anchors: list[str],
        candidate_source_hash: str,
        no_change_justification: str | None = None,
    ) -> ValidationResult:
        work = self._active(node_id)
        self._expect(node_id, ArgumentUnitState.PROPOSAL_VALIDATED)
        allowed = json.loads(work["allowed_anchors_json"])
        no_change = candidate_source_hash == work["baseline_source_hash"]
        result = validate_changed_anchors(changed_anchors, allowed, allow_empty=no_change)
        if not result.accepted:
            return result
        if no_change and not (no_change_justification or "").strip():
            return ValidationResult(False, ("byte-identical no-change path requires a justification",))
        if not no_change and not changed_anchors:
            return ValidationResult(False, ("a changed candidate requires at least one changed anchor",))
        with self.store.transaction() as conn:
            conn.execute(
                "UPDATE work_items SET candidate_source_hash=?, updated_at=? WHERE work_id=?",
                (candidate_source_hash, datetime.now(UTC).isoformat(), work["work_id"]),
            )
        self._advance(
            node_id,
            ArgumentUnitState.PROPOSAL_VALIDATED,
            payload={"changed_anchors": changed_anchors, "no_change_justification": no_change_justification},
        )
        return result

    def require_fresh_render(self, node_id: str) -> None:
        self._active(node_id)
        self._advance(node_id, ArgumentUnitState.EDIT_RECORDED)

    def record_candidate_render(self, node_id: str, *, source_hash: str, pdf_hash: str, pages: list[int]) -> None:
        work = self._active(node_id)
        self._expect(node_id, ArgumentUnitState.FRESH_RENDER_REQUIRED)
        if source_hash != work["candidate_source_hash"]:
            raise StoreError("candidate render source hash does not match the recorded edit")
        if not pdf_hash or not pages:
            raise StoreError("candidate render requires PDF hash and rendered pages")
        with self.store.transaction() as conn:
            conn.execute(
                "UPDATE work_items SET candidate_pdf_hash=?, updated_at=? WHERE work_id=?",
                (pdf_hash, datetime.now(UTC).isoformat(), work["work_id"]),
            )
        self.store.set_state(
            node_id,
            ArgumentUnitState.RENDERED_READBACK_REQUIRED.value,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            event_type="candidate_render_recorded",
            payload={"pages": pages},
        )
        self.store.set_metadata("candidate_source_hash", source_hash)
        self.store.set_metadata("candidate_pdf_hash", pdf_hash)

    def record_readback(self, node_id: str, payload: Mapping[str, Any]) -> ValidationResult:
        work = self._active(node_id)
        self._expect(node_id, ArgumentUnitState.RENDERED_READBACK_REQUIRED)
        result = validate_readback(
            payload,
            expected_node_id=node_id,
            expected_source_hash=str(work["candidate_source_hash"]),
            expected_pdf_hash=str(work["candidate_pdf_hash"]),
            expected_equation_ids=self._equation_ids(node_id),
        )
        if result.accepted:
            with self.store.transaction() as conn:
                conn.execute(
                    "INSERT INTO anti_local_tests(node_id,payload_json,status) VALUES (?, ?, 'candidate') "
                    "ON CONFLICT(node_id) DO UPDATE SET payload_json=excluded.payload_json,status='candidate'",
                    (node_id, json.dumps(payload["anti_local_test_verdicts"], sort_keys=True)),
                )
                for row in payload.get("equation_role_verdicts", []):
                    conn.execute(
                        "INSERT INTO equation_roles(node_id,classification,payload_json,status) VALUES (?, ?, ?, 'candidate') "
                        "ON CONFLICT(node_id) DO UPDATE SET classification=excluded.classification,payload_json=excluded.payload_json,status='candidate'",
                        (row["node_id"], row["classification"], json.dumps(row, sort_keys=True)),
                    )
                for row in payload.get("content_dispositions_after", []):
                    disposition_node_id = str(row.get("node_id", node_id))
                    conn.execute(
                        "INSERT INTO content_dispositions(node_id,classification,retained_location,preservation_hash,status) "
                        "VALUES (?, ?, ?, ?, 'candidate') ON CONFLICT(node_id) DO UPDATE SET "
                        "classification=excluded.classification,retained_location=excluded.retained_location,"
                        "preservation_hash=excluded.preservation_hash,status='candidate'",
                        (
                            disposition_node_id,
                            row["classification"],
                            row.get("retained_location"),
                            row.get("preservation_hash"),
                        ),
                    )
            self._advance(node_id, ArgumentUnitState.RENDERED_READBACK_REQUIRED, payload=dict(payload))
        return result

    def record_local_regression(self, node_id: str, payload: Mapping[str, Any]) -> ValidationResult:
        work = self._active(node_id)
        self._expect(node_id, ArgumentUnitState.LOCAL_REGRESSION_REQUIRED)
        if payload.get("candidate_tex_hash") != work["candidate_source_hash"] or payload.get("candidate_pdf_hash") != work["candidate_pdf_hash"]:
            return ValidationResult(False, ("local regression hashes do not bind the current candidate",))
        if payload.get("status") != "accepted":
            return ValidationResult(False, ("local regression is not accepted",))
        self._advance(node_id, ArgumentUnitState.LOCAL_REGRESSION_REQUIRED, payload=dict(payload))
        return ValidationResult(True)

    def record_semantic_verification(self, node_id: str, payload: Mapping[str, Any], *, verifier_condition: str) -> ValidationResult:
        work = self._active(node_id)
        self._expect(node_id, ArgumentUnitState.FRESH_SEMANTIC_VERIFICATION_REQUIRED)
        if verifier_condition == "author":
            return ValidationResult(False, ("author cannot verify its own rendered readback",))
        result = validate_semantic_verification(
            payload,
            expected_node_id=node_id,
            expected_source_hash=str(work["candidate_source_hash"]),
            expected_pdf_hash=str(work["candidate_pdf_hash"]),
            expected_equation_ids=self._equation_ids(node_id),
        )
        with self.store.transaction() as conn:
            conn.execute(
                "INSERT INTO verifications(node_id,source_hash,pdf_hash,verifier_condition,status,payload_json,created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    node_id,
                    work["candidate_source_hash"],
                    work["candidate_pdf_hash"],
                    verifier_condition,
                    result.status,
                    json.dumps(dict(payload), sort_keys=True),
                    datetime.now(UTC).isoformat(),
                ),
            )
        if result.accepted:
            with self.store.transaction() as conn:
                conn.execute("UPDATE anti_local_tests SET status='verified' WHERE node_id=?", (node_id,))
                for equation_id in self._equation_ids(node_id):
                    conn.execute("UPDATE equation_roles SET status='verified' WHERE node_id=?", (equation_id,))
                    conn.execute(
                        "UPDATE node_states SET state=?, updated_at=? WHERE node_id=?",
                        ("rendered_exposition_tested", datetime.now(UTC).isoformat(), equation_id),
                    )
                conn.execute("UPDATE content_dispositions SET status='verified' WHERE node_id=?", (node_id,))
            self._advance(node_id, ArgumentUnitState.FRESH_SEMANTIC_VERIFICATION_REQUIRED, payload=dict(payload))
        else:
            with self.store.transaction() as conn:
                conn.execute(
                    "UPDATE work_items SET attempts=attempts+1, updated_at=? WHERE work_id=?",
                    (datetime.now(UTC).isoformat(), work["work_id"]),
                )
            attempts = int(self._active(node_id)["attempts"])
            if attempts >= 2:
                self.store.record_event(
                    "semantic_nonconvergence_requires_harness_or_source_diagnosis",
                    node_id,
                    {"attempts": attempts, "errors": list(result.errors)},
                )
        return result

    def verify_parent_contribution(self, node_id: str, *, evidence_anchor: str) -> None:
        self._active(node_id)
        self._expect(node_id, ArgumentUnitState.PARENT_CONTRIBUTION_REQUIRED)
        if not evidence_anchor.strip():
            raise StoreError("parent contribution requires an evidence anchor")
        with self.store.transaction() as conn:
            updated = conn.execute(
                "UPDATE parent_obligations SET evidence_anchor=?, status='verified' WHERE child_id=?",
                (evidence_anchor, node_id),
            ).rowcount
            if updated != 1:
                raise StoreError("parent obligation is missing")
            for equation_id in self._equation_ids(node_id):
                conn.execute(
                    "UPDATE node_states SET state=?, updated_at=? WHERE node_id=?",
                    ("section_contribution_verified", datetime.now(UTC).isoformat(), equation_id),
                )
        self._advance(node_id, ArgumentUnitState.PARENT_CONTRIBUTION_REQUIRED, payload={"evidence_anchor": evidence_anchor})
        with self.store.transaction() as conn:
            conn.execute(
                "UPDATE work_items SET status='accepted', updated_at=? WHERE node_id=? AND status='active'",
                (datetime.now(UTC).isoformat(), node_id),
            )

    def reopen_accepted_unit(self, node_id: str, *, reason: str) -> int:
        if self.store.active_work() is not None:
            raise StoreError("cannot reopen a unit while another frontier is active")
        if self.store.state(node_id) != ArgumentUnitState.UNIT_ACCEPTED.value:
            raise StoreError("only an accepted unit can be reopened")
        self.store.invalidate_aggregate_evidence(reason=reason, changed_node_ids=[node_id])
        return self.store.begin_work(node_id, allowed_anchors=[node_id])
