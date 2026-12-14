from __future__ import annotations

import json
from collections.abc import Iterable, Mapping
from typing import Any

from .models import (
    ArgumentUnitState,
    DocumentState,
    EquationState,
    NodeKind,
    PartState,
    ValidationResult,
)
from .store import HarnessStore, StoreError
from .validators import LEDGERS


SCHEDULER_SCHEMA_VERSION = "dynaremcp.scholarly_harness.scheduler.v1"


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _expected_pages(row: Mapping[str, Any]) -> list[int]:
    start = row.get("page_start")
    end = row.get("page_end")
    if start is None or end is None:
        raise StoreError(f"{row.get('node_id', 'scope')} has no frozen rendered page span")
    return list(range(int(start), int(end) + 1))


def _validate_ledgers(payload: Mapping[str, Any]) -> list[str]:
    errors: list[str] = []
    ledgers = payload.get("ledger_verdicts")
    if not isinstance(ledgers, Mapping):
        return ["rendered read requires four separate ledger verdicts"]
    for ledger in LEDGERS:
        if not _nonempty(ledgers.get(ledger)):
            errors.append(f"rendered read ledger {ledger} must be non-empty")
    return errors


def validate_continuous_read_manifest(
    manifest: Mapping[str, Any],
    *,
    expected_source_hash: str,
    expected_pdf_hash: str,
    expected_pages: Iterable[int],
) -> ValidationResult:
    errors: list[str] = []
    pages = list(expected_pages)
    if manifest.get("source_hash") != expected_source_hash:
        errors.append("continuous read source hash is stale or wrong")
    if manifest.get("pdf_hash") != expected_pdf_hash:
        errors.append("continuous read PDF hash is stale or wrong")
    inspected = manifest.get("pages_inspected")
    if not isinstance(inspected, list) or inspected != pages:
        errors.append(f"continuous rendered read must cover exactly {pages}, found {inspected}")
    segments = manifest.get("segments")
    flattened: list[int] = []
    if not isinstance(segments, list) or not segments:
        errors.append("continuous rendered read requires at least one ordered segment")
    else:
        previous_exit: str | None = None
        for index, segment in enumerate(segments):
            if not isinstance(segment, Mapping):
                errors.append(f"continuous read segment {index} must be an object")
                continue
            segment_pages = segment.get("pages")
            if not isinstance(segment_pages, list) or not segment_pages:
                errors.append(f"continuous read segment {index} requires ordered pages")
                continue
            if segment_pages != sorted(set(segment_pages)):
                errors.append(f"continuous read segment {index} pages must be unique and ordered")
            flattened.extend(int(page) for page in segment_pages if isinstance(page, int))
            for field in ("extracted_text_path", "rendered_image_path", "entry_belief", "exit_belief"):
                if not _nonempty(segment.get(field)):
                    errors.append(f"continuous read segment {index}.{field} must be non-empty")
            if index and segment.get("entry_belief") != previous_exit:
                errors.append(f"continuous read segment {index} does not preserve the prior exit belief")
            previous_exit = str(segment.get("exit_belief", ""))
    if flattened != pages:
        errors.append(f"continuous read segments must cover each scoped page once in order, found {flattened}")
    anchors = manifest.get("findings")
    if not isinstance(anchors, list):
        errors.append("continuous rendered read findings must be a list")
    else:
        for index, finding in enumerate(anchors):
            if not isinstance(finding, Mapping):
                errors.append(f"continuous read finding {index} must be an object")
                continue
            if finding.get("page") not in pages or not _nonempty(finding.get("finding")):
                errors.append(f"continuous read finding {index} needs an in-scope page and exact finding")
    errors.extend(_validate_ledgers(manifest))
    return ValidationResult(not errors, tuple(errors), details={"pages": pages})


class RegressionScheduler:
    def __init__(self, store: HarnessStore):
        self.store = store

    def _hashes(self) -> tuple[str, str]:
        source_hash = self.store.get_metadata("candidate_source_hash")
        pdf_hash = self.store.get_metadata("candidate_pdf_hash")
        if not source_hash or not pdf_hash:
            raise StoreError("candidate TeX/PDF hashes must be recorded before aggregate regression")
        return source_hash, pdf_hash

    def _parts(self) -> list[dict[str, Any]]:
        return self.store.node_rows(kind=NodeKind.PART)

    def _part_number(self, part_id: str) -> int:
        for index, row in enumerate(self._parts(), start=1):
            if row["node_id"] == part_id:
                return index
        raise StoreError(f"unknown Part {part_id}")

    def verify_part_children(self, part_id: str) -> ValidationResult:
        if self.store.state(part_id) != PartState.OBLIGATION_FROZEN.value:
            raise StoreError(f"{part_id} is not awaiting child verification")
        errors: list[str] = []
        descendants = self.store.descendants(part_id)
        units = [row for row in descendants if row["kind"] in {NodeKind.SECTION.value, NodeKind.SUBSECTION.value}]
        equations = [row for row in descendants if row["kind"] == NodeKind.EQUATION.value]
        if not units:
            errors.append("Part has no indexed argument unit")
        for unit in units:
            node_id = str(unit["node_id"])
            if unit["state"] != ArgumentUnitState.UNIT_ACCEPTED.value:
                errors.append(f"Part child {node_id} is not parent-verified")
            obligation = self.store.connection.execute(
                "SELECT status,evidence_anchor FROM parent_obligations WHERE child_id=?", (node_id,)
            ).fetchone()
            if not obligation or obligation["status"] != "verified" or not obligation["evidence_anchor"]:
                errors.append(f"Part child {node_id} lacks a current parent-contribution verdict")
            anti_local = self.store.connection.execute(
                "SELECT status FROM anti_local_tests WHERE node_id=?", (node_id,)
            ).fetchone()
            if not anti_local or anti_local["status"] != "verified":
                errors.append(f"Part child {node_id} lacks verified six-test evidence")
            disposition = self.store.connection.execute(
                "SELECT status FROM content_dispositions WHERE node_id=?", (node_id,)
            ).fetchone()
            if not disposition or disposition["status"] != "verified":
                errors.append(f"Part child {node_id} lacks a current content disposition")
        for equation in equations:
            equation_id = str(equation["node_id"])
            if equation["state"] != EquationState.SECTION_CONTRIBUTION_VERIFIED.value:
                errors.append(f"Part equation {equation_id} lacks section-contribution verification")
            role = self.store.connection.execute(
                "SELECT status FROM equation_roles WHERE node_id=?", (equation_id,)
            ).fetchone()
            if not role or role["status"] != "verified":
                errors.append(f"Part equation {equation_id} lacks a verified purpose classification")
        if errors:
            return ValidationResult(False, tuple(errors))
        self.store.set_state(part_id, PartState.ALL_REQUIRED_CHILDREN_VERIFIED.value)
        return ValidationResult(True, details={"unit_count": len(units), "equation_count": len(equations)})

    def record_part_read(self, part_id: str, manifest: Mapping[str, Any]) -> ValidationResult:
        if self.store.state(part_id) != PartState.ALL_REQUIRED_CHILDREN_VERIFIED.value:
            raise StoreError(f"{part_id} is not ready for a continuous Part read")
        source_hash, pdf_hash = self._hashes()
        result = validate_continuous_read_manifest(
            manifest,
            expected_source_hash=source_hash,
            expected_pdf_hash=pdf_hash,
            expected_pages=_expected_pages(self.store.node(part_id)),
        )
        if not result.accepted:
            return result
        self.store.record_regression(
            scope="part",
            scope_id=part_id,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            status="current",
            payload=dict(manifest),
        )
        self.store.set_state(
            part_id,
            PartState.CONTINUOUS_PART_READ_CURRENT.value,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
        )
        return result

    def verify_part_document_contribution(self, part_id: str, *, evidence_anchor: str) -> ValidationResult:
        if self.store.state(part_id) != PartState.CONTINUOUS_PART_READ_CURRENT.value:
            raise StoreError(f"{part_id} has no current continuous Part read")
        if not _nonempty(evidence_anchor):
            return ValidationResult(False, ("Part-to-document contribution requires an exact evidence anchor",))
        source_hash, pdf_hash = self._hashes()
        if not self.store.regression_current("part", part_id, source_hash=source_hash, pdf_hash=pdf_hash):
            return ValidationResult(False, ("Part regression does not bind the current candidate",))
        self.store.set_state(
            part_id,
            PartState.DOCUMENT_CONTRIBUTION_VERIFIED.value,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            payload={"evidence_anchor": evidence_anchor},
        )
        return ValidationResult(True, details={"part_number": self._part_number(part_id)})

    def cumulative_due_after(self, part_id: str) -> bool:
        part_number = self._part_number(part_id)
        return part_number % 2 == 0 or part_number == len(self._parts())

    def record_cumulative_read(self, through_part_id: str, manifest: Mapping[str, Any]) -> ValidationResult:
        part_number = self._part_number(through_part_id)
        if not self.cumulative_due_after(through_part_id):
            return ValidationResult(False, (f"no cumulative regression is scheduled after Part {part_number}",))
        parts = self._parts()[:part_number]
        if any(part["state"] != PartState.DOCUMENT_CONTRIBUTION_VERIFIED.value for part in parts):
            return ValidationResult(False, ("cumulative regression requires every included Part to be accepted",))
        source_hash, pdf_hash = self._hashes()
        document = self.store.node("document")
        start = int(document["page_start"] or parts[0]["page_start"])
        end = int(parts[-1]["page_end"])
        scope_id = f"through-part-{part_number:03d}"
        result = validate_continuous_read_manifest(
            manifest,
            expected_source_hash=source_hash,
            expected_pdf_hash=pdf_hash,
            expected_pages=range(start, end + 1),
        )
        if not result.accepted:
            return result
        self.store.record_regression(
            scope="cumulative",
            scope_id=scope_id,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            status="current",
            payload=dict(manifest),
        )
        return ValidationResult(True, details={"scope_id": scope_id, "through_part": part_number})

    def mark_all_parts_current(self) -> ValidationResult:
        parts = self._parts()
        errors: list[str] = []
        if any(part["state"] != PartState.DOCUMENT_CONTRIBUTION_VERIFIED.value for part in parts):
            errors.append("not every Part has a current document-contribution verdict")
        for number in range(2, len(parts) + 1, 2):
            if not self.store.regression_current("cumulative", f"through-part-{number:03d}"):
                errors.append(f"cumulative regression through Part {number} is stale or missing")
        if len(parts) % 2 == 1 and not self.store.regression_current(
            "cumulative", f"through-part-{len(parts):03d}"
        ):
            errors.append("final odd-Part cumulative regression is stale or missing")
        required_units = [
            row
            for row in self.store.node_rows()
            if row["kind"] in {NodeKind.SECTION.value, NodeKind.SUBSECTION.value}
        ]
        if any(row["state"] != ArgumentUnitState.UNIT_ACCEPTED.value for row in required_units):
            errors.append("at least one required argument unit remains unaccepted")
        if errors:
            return ValidationResult(False, tuple(errors))
        self.store.set_state("document", DocumentState.ALL_REQUIRED_PARTS_VERIFIED.value)
        self.store.set_state("document", DocumentState.CUMULATIVE_CROSS_PART_REGRESSIONS_CURRENT.value)
        self.store.set_metadata("document_state", DocumentState.CUMULATIVE_CROSS_PART_REGRESSIONS_CURRENT.value)
        return ValidationResult(True)

    def record_complete_document_read(self, manifest: Mapping[str, Any]) -> ValidationResult:
        if self.store.state("document") != DocumentState.CUMULATIVE_CROSS_PART_REGRESSIONS_CURRENT.value:
            raise StoreError("complete-document read requires all Part and cumulative evidence current")
        source_hash, pdf_hash = self._hashes()
        result = validate_continuous_read_manifest(
            manifest,
            expected_source_hash=source_hash,
            expected_pdf_hash=pdf_hash,
            expected_pages=_expected_pages(self.store.node("document")),
        )
        if not result.accepted:
            return result
        self.store.record_regression(
            scope="global_read",
            scope_id="document",
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            status="current",
            payload=dict(manifest),
        )
        self.store.set_state(
            "document",
            DocumentState.COMPLETE_DOCUMENT_READ_CURRENT.value,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
        )
        self.store.set_metadata("document_state", DocumentState.COMPLETE_DOCUMENT_READ_CURRENT.value)
        return result

    def record_global_comparison(self, payload: Mapping[str, Any]) -> ValidationResult:
        if self.store.state("document") != DocumentState.COMPLETE_DOCUMENT_READ_CURRENT.value:
            raise StoreError("global comparison requires a current complete-document read")
        source_hash, pdf_hash = self._hashes()
        errors: list[str] = []
        if payload.get("source_hash") != source_hash or payload.get("pdf_hash") != pdf_hash:
            errors.append("global comparison hashes do not bind the current candidate")
        for field in ("motivation_chain", "necessity_chain", "introduction_conclusion_comparison", "remaining_tensions"):
            if not _nonempty(payload.get(field)):
                errors.append(f"global comparison {field} must be non-empty")
        if not isinstance(payload.get("part_handoffs"), list) or not payload.get("part_handoffs"):
            errors.append("global comparison requires every Part handoff")
        if errors:
            return ValidationResult(False, tuple(errors))
        self.store.record_regression(
            scope="global_comparison",
            scope_id="document",
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            status="current",
            payload=dict(payload),
        )
        self.store.set_state(
            "document",
            DocumentState.GLOBAL_COMPARISON_CURRENT.value,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
        )
        self.store.set_metadata("document_state", DocumentState.GLOBAL_COMPARISON_CURRENT.value)
        return ValidationResult(True)

    def record_promise_payoff(self, promise_id: str, *, payoff_node_id: str, evidence_anchor: str) -> None:
        self.store.node(payoff_node_id)
        row = self.store.connection.execute(
            "SELECT payload_json FROM scholarly_facts WHERE kind='promise' AND fact_id=?", (promise_id,)
        ).fetchone()
        if row is None:
            raise StoreError(f"unknown promise {promise_id}")
        expected = set(json.loads(row["payload_json"])["payoff_ids"])
        if payoff_node_id not in expected:
            raise StoreError(f"{payoff_node_id} is not a frozen payoff for {promise_id}")
        if not _nonempty(evidence_anchor):
            raise StoreError("promise payoff requires an exact evidence anchor")
        with self.store.transaction() as conn:
            conn.execute(
                "UPDATE scholarly_facts SET status='paid',payload_json=? WHERE kind='promise' AND fact_id=?",
                (json.dumps({"payoff_ids": sorted(expected), "paid_by": payoff_node_id, "evidence_anchor": evidence_anchor}), promise_id),
            )

    def record_independent_reader(self, payload: Mapping[str, Any]) -> ValidationResult:
        if self.store.state("document") != DocumentState.GLOBAL_COMPARISON_CURRENT.value:
            raise StoreError("independent reader requires a current global comparison")
        source_hash, pdf_hash = self._hashes()
        errors: list[str] = []
        if payload.get("source_hash") != source_hash or payload.get("pdf_hash") != pdf_hash:
            errors.append("independent-reader hashes do not bind the current candidate")
        if payload.get("condition") != "fresh_low_context_rendered_artifact_only":
            errors.append("independent reader must use the frozen low-context condition")
        if not isinstance(payload.get("answers"), list) or not payload.get("answers"):
            errors.append("independent reader requires answers to the frozen reader questions")
        if not _nonempty(payload.get("remaining_failure")):
            errors.append("independent reader must state the remaining failure or explicit none verdict")
        if errors:
            return ValidationResult(False, tuple(errors))
        self.store.record_regression(
            scope="independent_reader",
            scope_id="document",
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            status="current",
            payload=dict(payload),
        )
        self.store.set_state("document", DocumentState.INDEPENDENT_READER_COMPLETE.value)
        self.store.set_metadata("document_state", DocumentState.INDEPENDENT_READER_COMPLETE.value)
        return ValidationResult(True)

    def record_pi_verdict(self, *, verdict: str, rationale: str) -> ValidationResult:
        if self.store.state("document") != DocumentState.INDEPENDENT_READER_COMPLETE.value:
            raise StoreError("PI verdict requires a completed independent-reader record")
        if verdict not in {"retain", "revise", "retire"}:
            return ValidationResult(False, ("PI verdict must be retain, revise, or retire",))
        if not _nonempty(rationale):
            return ValidationResult(False, ("PI verdict requires a rationale",))
        self.store.record_event("pi_verdict_recorded", "document", {"verdict": verdict, "rationale": rationale})
        self.store.set_state("document", DocumentState.PI_VERDICT_RECORDED.value)
        self.store.set_metadata("document_state", DocumentState.PI_VERDICT_RECORDED.value)
        return self.completion_status()

    def completion_status(self) -> ValidationResult:
        source_hash, pdf_hash = self._hashes()
        errors: list[str] = []
        if self.store.state("document") != DocumentState.PI_VERDICT_RECORDED.value:
            errors.append("PI verdict is not recorded")
        for row in self.store.node_rows(kind=NodeKind.PART):
            if row["state"] != PartState.DOCUMENT_CONTRIBUTION_VERIFIED.value:
                errors.append(f"Part {row['node_id']} is not current")
            if not self.store.regression_current("part", str(row["node_id"]), source_hash=source_hash, pdf_hash=pdf_hash):
                errors.append(f"Part {row['node_id']} read is stale")
        for scope in ("global_read", "global_comparison", "independent_reader"):
            if not self.store.regression_current(scope, "document", source_hash=source_hash, pdf_hash=pdf_hash):
                errors.append(f"{scope} evidence is stale or missing")
        open_promises = self.store.connection.execute(
            "SELECT fact_id FROM scholarly_facts WHERE kind='promise' AND status NOT IN ('paid','explicitly_unresolved')"
        ).fetchall()
        if open_promises:
            errors.append("opening or Part promises remain without payoff or explicit unresolved verdict")
        stale_evidence = self.store.connection.execute(
            "SELECT COUNT(*) FROM equation_roles WHERE status!='verified'"
        ).fetchone()[0]
        stale_evidence += self.store.connection.execute(
            "SELECT COUNT(*) FROM anti_local_tests WHERE status!='verified'"
        ).fetchone()[0]
        stale_evidence += self.store.connection.execute(
            "SELECT COUNT(*) FROM content_dispositions WHERE status!='verified'"
        ).fetchone()[0]
        if stale_evidence:
            errors.append("type-specific scholarly evidence remains stale")
        accepted = not errors
        return ValidationResult(
            accepted,
            tuple(errors),
            details={
                "label": (
                    "whole_document_program_evidence_complete_with_pi_verdict_recorded"
                    if accepted
                    else "whole_document_program_incomplete"
                ),
                "certification_boundary": "process_and_evidence_completeness_only_not_readability_or_scientific_truth",
            },
        )
