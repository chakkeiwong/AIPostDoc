from __future__ import annotations

"""Adjudicate specialist evidence and bridge it to the existing review path."""

from collections import defaultdict
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping, Sequence

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.draft import DRAFT_PRODUCER_ORDER
from aipostdoc.audit.recipe import ResearchRecipe
from aipostdoc.audit.scientific_scoring import (
    CANDIDATE_SCHEMA,
    validate_scientific_candidate,
)
from aipostdoc.audit.reviewed_recipe import (
    L2_PRODUCER_ID,
    REVIEWED_STATUS,
    SCIENTIFIC_REVIEW_SCHEMA,
    review_binding_for,
    validate_scientific_review,
)
from aipostdoc.audit.specialist_review import (
    ADAPTER_RECEIPT_SCHEMA,
    PACKET_SET_SCHEMA,
    validate_specialist_packets,
    validate_specialist_result,
)
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


ADJUDICATION_SCHEMA = "audit_specialist_adjudication.v1"
BRIDGE_CANDIDATE_SCHEMA = "audit_scientific_review_bridge_candidate.v1"
BRIDGE_DECISION_SCHEMA = "audit_scientific_review_bridge_decision.v1"

_SUPPORT = {"source_supports_discrepancy", "narrowed"}
_UNRESOLVED = {"runtime_required", "mathematical_review_required", "source_gap"}


def adjudicate_specialist_receipts(
    *, packet_set_path: Path, receipt_paths: Sequence[Path], output_path: Path | None = None
) -> dict[str, Any]:
    packet_file = packet_set_path.expanduser().resolve(strict=True)
    packet_set = _read_json(packet_file, "adjudication_packet_set")
    packet_validation = validate_specialist_packets(packet_set)
    if not packet_validation["accepted"]:
        raise AuditContractError("adjudication_packet_set_invalid:" + ",".join(packet_validation["errors"]))
    packets = {row["packet_id"]: row for row in packet_set["packets"]}
    obligations: dict[str, dict[str, Any]] = {}
    for packet in packets.values():
        for obligation in packet["obligations"]:
            obligation_id = str(obligation["obligation_id"])
            normalized = dict(obligation)
            previous = obligations.get(obligation_id)
            if previous is not None and previous != normalized:
                raise AuditContractError(
                    f"adjudication_obligation_payload_conflict:{obligation_id}"
                )
            obligations[obligation_id] = normalized
    receipts: dict[str, dict[str, Any]] = {}
    for receipt_path in receipt_paths:
        path = receipt_path.expanduser().resolve(strict=True)
        receipt = _read_json(path, "adjudication_receipt")
        if receipt.get("schema_version") != ADAPTER_RECEIPT_SCHEMA or receipt.get("accepted") is not True:
            raise AuditContractError("adjudication_receipt_invalid")
        if receipt.get("scientific_content_changed") is not False:
            raise AuditContractError("adjudication_receipt_semantic_change")
        packet_id = receipt.get("packet_id")
        packet = packets.get(packet_id)
        if packet is None:
            raise AuditContractError(f"adjudication_receipt_unknown_packet:{packet_id}")
        if packet_id in receipts:
            raise AuditContractError(f"adjudication_receipt_duplicate_packet:{packet_id}")
        result = receipt.get("adapted_result")
        if not isinstance(result, Mapping):
            raise AuditContractError("adjudication_adapted_result_missing")
        scientific_payload = {
            "obligation_reviews": result.get("obligation_reviews"),
            "summary": result.get("summary"),
            "nonclaims": result.get("nonclaims"),
        }
        scientific_sha256 = hashlib.sha256(
            canonical_json_bytes(scientific_payload)
        ).hexdigest()
        if scientific_sha256 != receipt.get("output_scientific_payload_sha256"):
            raise AuditContractError("adjudication_receipt_payload_hash_mismatch")
        if receipt.get("input_scientific_payload_sha256") != receipt.get(
            "output_scientific_payload_sha256"
        ):
            raise AuditContractError("adjudication_receipt_semantic_hash_mismatch")
        validation = validate_specialist_result(packet=packet, value=result)
        if not validation["accepted"]:
            raise AuditContractError("adjudication_specialist_result_invalid:" + ",".join(validation["errors"]))
        receipts[str(packet_id)] = {"receipt": receipt, "path": str(path)}
    missing_packet_ids = sorted(set(packets) - set(receipts))

    reviews_by_obligation: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for packet_id, bound in receipts.items():
        result = bound["receipt"]["adapted_result"]
        for review in result["obligation_reviews"]:
            reviews_by_obligation[str(review["obligation_id"])].append(
                {
                    **dict(review),
                    "packet_id": packet_id,
                    "role": result["role"],
                    "worker_receipt": result["worker_receipt"],
                    "adapter_receipt_path": bound["path"],
                    "adapter_receipt_sha256": sha256_file(Path(bound["path"])),
                }
            )

    rows: list[dict[str, Any]] = []
    for ownership in packet_set["ownership"]:
        obligation_id = ownership["obligation_id"]
        reviews = sorted(reviews_by_obligation.get(obligation_id, []), key=lambda row: row["role"])
        expected_roles = ownership["roles"]
        observed_roles = [row["role"] for row in reviews]
        if observed_roles != expected_roles:
            status = "review_incomplete"
            supported_member_ids: list[str] = []
        else:
            statuses = {row["status"] for row in reviews}
            supported_member_ids = _commonly_supported_member_ids(
                obligations[obligation_id], reviews
            )
            if statuses <= _SUPPORT and (
                obligations[obligation_id].get("candidate_source") != "mathdev_sidecar"
                or supported_member_ids
            ):
                status = "candidate_finding_supported"
            elif statuses == {"source_refutes_discrepancy"}:
                status = "candidate_rejected"
            elif statuses & _SUPPORT and "source_refutes_discrepancy" in statuses:
                status = "unresolved_specialist_conflict"
            elif statuses <= _UNRESOLVED:
                status = "unresolved_evidence_required"
            else:
                status = "unresolved_mixed_evidence"
        rows.append(
            {
                "obligation_id": obligation_id,
                "obligation": obligations[obligation_id],
                "status": status,
                "expected_roles": expected_roles,
                "observed_roles": observed_roles,
                "specialist_reviews": reviews,
                "supported_member_ids": supported_member_ids,
                "finding_authority": "review_required",
                "majority_vote_used": False,
                "nonclaim_boundary": "Deterministic adjudication organizes specialist evidence; it does not authorize a finding or resolve conflicts by vote.",
            }
        )
    rows.sort(key=lambda row: row["obligation_id"])
    result = {
        "schema_version": ADJUDICATION_SCHEMA,
        "packet_set_sha256": sha256_file(packet_file),
        "receipt_count": len(receipts),
        "missing_packet_ids": missing_packet_ids,
        "row_count": len(rows),
        "rows": rows,
        "status_counts": _counts(rows, "status"),
        "deferred_obligation_ids": packet_set["deferred_obligation_ids"],
        "nonclaims": [
            "adjudication_is_not_independent_scientific_review",
            "specialist_agreement_is_not_mathematical_proof",
            "specialist_conflict_is_not_resolved_by_majority_vote",
            "deferred_obligations_are_unreviewed_not_cleared",
        ],
    }
    validation = validate_adjudication(result)
    if not validation["accepted"]:
        raise AuditContractError("adjudication_post_build_invalid:" + ",".join(validation["errors"]))
    return _persist(result, output_path, "adjudication")


def validate_adjudication(value: Mapping[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    if value.get("schema_version") != ADJUDICATION_SCHEMA:
        errors.append("adjudication_bad_schema")
    rows = value.get("rows")
    if not isinstance(rows, list):
        errors.append("adjudication_rows_not_list")
        rows = []
    ids: list[str] = []
    for index, row in enumerate(rows):
        if not isinstance(row, Mapping):
            errors.append(f"adjudication_row_not_object:{index}")
            continue
        ids.append(str(row.get("obligation_id")))
        if row.get("finding_authority") != "review_required":
            errors.append(f"adjudication_authority_overclaim:{index}")
        if row.get("majority_vote_used") is not False:
            errors.append(f"adjudication_majority_vote_forbidden:{index}")
        expected = row.get("expected_roles")
        observed = row.get("observed_roles")
        if not isinstance(expected, list) or not isinstance(observed, list):
            errors.append(f"adjudication_role_inventory_invalid:{index}")
        obligation = row.get("obligation")
        if not isinstance(obligation, Mapping):
            errors.append(f"adjudication_obligation_missing:{index}")
        elif obligation.get("obligation_id") != row.get("obligation_id"):
            errors.append(f"adjudication_obligation_id_mismatch:{index}")
        else:
            context = obligation.get("alignment_context")
            fingerprint = obligation.get("alignment_fingerprint")
            if not isinstance(context, Mapping) or not isinstance(fingerprint, str):
                errors.append(f"adjudication_alignment_context_missing:{index}")
            elif fingerprint != hashlib.sha256(canonical_json_bytes(context)).hexdigest():
                errors.append(f"adjudication_alignment_fingerprint_mismatch:{index}")
            supported_member_ids = row.get("supported_member_ids")
            if not isinstance(supported_member_ids, list) or not all(
                isinstance(item, str) and item for item in supported_member_ids
            ):
                errors.append(f"adjudication_supported_member_ids_invalid:{index}")
            elif obligation.get("candidate_source") == "mathdev_sidecar":
                valid_ids = {
                    str(member["nomination_id"])
                    for member in obligation.get("candidate_provenance", {}).get(
                        "members", []
                    )
                    if isinstance(member, Mapping) and member.get("nomination_id")
                }
                if not set(supported_member_ids) <= valid_ids:
                    errors.append(f"adjudication_supported_member_ids_unknown:{index}")
                if row.get("status") == "candidate_finding_supported" and not supported_member_ids:
                    errors.append(f"adjudication_supported_group_members_missing:{index}")
                if expected == observed and supported_member_ids != _commonly_supported_member_ids(
                    obligation, row.get("specialist_reviews", [])
                ):
                    errors.append(f"adjudication_supported_member_ids_mismatch:{index}")
    if len(ids) != len(set(ids)):
        errors.append("adjudication_obligation_ids_not_unique")
    if value.get("row_count") != len(rows):
        errors.append("adjudication_row_count_mismatch")
    return {
        "schema_version": "audit_specialist_adjudication_validation.v1",
        "accepted": not errors,
        "row_count": len(rows),
        "errors": sorted(set(errors)),
    }


def project_adjudication_candidate(
    value: Mapping[str, Any], *, source_sha256: str
) -> dict[str, Any]:
    """Project source-supported rows without upgrading their review authority."""

    validation = validate_adjudication(value)
    if not validation["accepted"]:
        raise AuditContractError(
            "scientific_candidate_adjudication_invalid:"
            + ",".join(validation["errors"])
        )
    if len(source_sha256) != 64 or any(
        character not in "0123456789abcdef" for character in source_sha256
    ):
        raise AuditContractError("scientific_candidate_adjudication_hash_invalid")

    findings: list[dict[str, Any]] = []
    excluded: list[dict[str, str]] = []
    for row in value["rows"]:
        obligation_id = str(row["obligation_id"])
        if row["status"] != "candidate_finding_supported":
            excluded.append(
                {"obligation_id": obligation_id, "status": str(row["status"])}
            )
            continue
        obligation = row["obligation"]
        reviews = row["specialist_reviews"]
        findings.append(
            {
                "candidate_id": obligation_id,
                "title": str(obligation["question"]),
                "severity": "not_adjudicated",
                "evidence_class": "specialist_source_review",
                "verdict": "candidate_supported_pending_independent_review",
                "family": str(obligation["kind"]),
                "claimed_target": _join_review_field(reviews, "claimed_target"),
                "computed_quantity": _join_review_field(reviews, "computed_quantity"),
                "consequence": _join_review_field(reviews, "consequence"),
                "discriminating_check": _join_review_field(
                    reviews, "smallest_discriminating_check"
                ),
                "mechanism_ids": [str(obligation["kind"])],
                "alignment_fingerprint": str(obligation["alignment_fingerprint"]),
                "alignment_context": dict(obligation["alignment_context"]),
                "concept_ids": sorted(
                    {
                        str(obligation["kind"]),
                        *[
                            str(item)
                            for item in obligation.get("paper_candidate_types", [])
                        ],
                        *[
                            str(item["candidate_type"])
                            for item in obligation.get("code_candidates", [])
                        ],
                        *_supported_member_concepts(
                            obligation, row.get("supported_member_ids", [])
                        ),
                    }
                ),
                "source_anchors": sorted(
                    {
                        str(anchor)
                        for review in reviews
                        for anchor in review["source_anchors"]
                    }
                ),
                "adjudication_status": str(row["status"]),
                "finding_authority": "review_required",
                "specialist_statuses": sorted(
                    {
                        f"{review['role']}:{review['status']}"
                        for review in reviews
                    }
                ),
            }
        )
    candidate = {
        "schema_version": CANDIDATE_SCHEMA,
        "candidate_set_id": f"adjudication-{source_sha256[:16]}",
        "source_schema": ADJUDICATION_SCHEMA,
        "source_sha256": source_sha256,
        "findings": sorted(findings, key=lambda item: item["candidate_id"]),
        "excluded_rows": sorted(excluded, key=lambda item: item["obligation_id"]),
        "deferred_obligation_ids": list(value["deferred_obligation_ids"]),
        "nonclaims": [
            "scored_candidate_is_not_an_accepted_scientific_finding",
            "review_required_authority_is_unchanged",
            "unresolved_conflicted_incomplete_and_rejected_rows_are_not_scored",
            "deferred_obligations_are_unreviewed_not_cleared",
            "source_only_findings_are_not_runtime_evidence",
        ],
    }
    candidate_validation = validate_scientific_candidate(candidate)
    if not candidate_validation["accepted"]:
        raise AuditContractError(
            "scientific_candidate_projection_invalid:"
            + ",".join(candidate_validation["errors"])
        )
    return candidate


def project_adjudication_candidate_file(
    *, adjudication_path: Path, output_path: Path | None = None
) -> dict[str, Any]:
    adjudication_file = adjudication_path.expanduser().resolve(strict=True)
    value = _read_json(adjudication_file, "candidate_adjudication")
    candidate = project_adjudication_candidate(
        value, source_sha256=sha256_file(adjudication_file)
    )
    return _persist(candidate, output_path, "adjudication_candidate")


def build_review_bridge_candidate(
    *, adjudication_path: Path, draft_root: Path, output_path: Path | None = None
) -> dict[str, Any]:
    adjudication_file = adjudication_path.expanduser().resolve(strict=True)
    adjudication = _read_json(adjudication_file, "bridge_adjudication")
    validation = validate_adjudication(adjudication)
    if not validation["accepted"]:
        raise AuditContractError("bridge_adjudication_invalid")
    binding = review_binding_for(draft_root)
    retained = [
        row["obligation_id"]
        for row in adjudication["rows"]
        if row["status"] == "candidate_finding_supported"
    ]
    unresolved = [
        row["obligation_id"]
        for row in adjudication["rows"]
        if row["status"].startswith("unresolved") or row["status"] == "review_incomplete"
    ]
    rejected = [
        row["obligation_id"]
        for row in adjudication["rows"]
        if row["status"] == "candidate_rejected"
    ]
    candidate = {
        "schema_version": BRIDGE_CANDIDATE_SCHEMA,
        "candidate_id": f"review-bridge-{sha256_file(adjudication_file)[:16]}",
        "status": "review_required",
        "producer_id": L2_PRODUCER_ID,
        "draft_bindings": binding,
        "adjudication_path": str(adjudication_file),
        "adjudication_sha256": sha256_file(adjudication_file),
        "retained_candidate_obligation_ids": retained,
        "unresolved_obligation_ids": unresolved,
        "rejected_obligation_ids": rejected,
        "deferred_obligation_ids": adjudication["deferred_obligation_ids"],
        "required_reviewer_actions": [
            "disposition every retained and unresolved obligation",
            "verify source anchors and claimed-target/computed-quantity distinction",
            "supply or review a complete audit_research_recipe.v2",
            "review every deterministic draft artifact",
            "preserve unresolved and deferred nonclaims",
        ],
        "nonclaims": [
            "bridge_candidate_is_not_a_scientific_review",
            "bridge_candidate_cannot_compile_or_execute",
            "retained_candidate_is_not_an_accepted_finding",
        ],
    }
    return _persist(candidate, output_path, "review_bridge_candidate")


def finalize_review_bridge(
    *, candidate_path: Path, decision_path: Path, corpus_root: Path, draft_root: Path,
    output_path: Path,
) -> dict[str, Any]:
    candidate_file = candidate_path.expanduser().resolve(strict=True)
    decision_file = decision_path.expanduser().resolve(strict=True)
    candidate = _read_json(candidate_file, "bridge_candidate")
    decision = _read_json(decision_file, "bridge_decision")
    if candidate.get("schema_version") != BRIDGE_CANDIDATE_SCHEMA or candidate.get("status") != "review_required":
        raise AuditContractError("bridge_candidate_invalid")
    if decision.get("schema_version") != BRIDGE_DECISION_SCHEMA:
        raise AuditContractError("bridge_decision_bad_schema")
    if decision.get("candidate_id") != candidate.get("candidate_id"):
        raise AuditContractError("bridge_decision_candidate_mismatch")
    if decision.get("candidate_sha256") != sha256_file(candidate_file):
        raise AuditContractError("bridge_decision_candidate_hash_mismatch")
    reviewer = decision.get("reviewer")
    if not isinstance(reviewer, Mapping) or reviewer.get("reviewer_id") in {None, "", L2_PRODUCER_ID}:
        raise AuditContractError("bridge_decision_reviewer_invalid")
    if reviewer.get("independent_from_producer") is not True:
        raise AuditContractError("bridge_decision_independence_missing")
    required_ids = sorted(
        set(candidate["retained_candidate_obligation_ids"])
        | set(candidate["unresolved_obligation_ids"])
    )
    dispositions = decision.get("obligation_dispositions")
    if not isinstance(dispositions, list):
        raise AuditContractError("bridge_decision_dispositions_missing")
    observed_ids = sorted(str(row.get("obligation_id")) for row in dispositions if isinstance(row, Mapping))
    if observed_ids != required_ids:
        raise AuditContractError("bridge_decision_disposition_coverage_invalid")
    for row in dispositions:
        if row.get("disposition") not in {"accepted", "narrowed", "rejected", "unresolved"}:
            raise AuditContractError("bridge_decision_disposition_invalid")
        if not isinstance(row.get("reason"), str) or not row["reason"].strip():
            raise AuditContractError("bridge_decision_disposition_reason_missing")
    recipe_value = decision.get("recipe")
    if not isinstance(recipe_value, Mapping):
        raise AuditContractError("bridge_decision_recipe_missing")
    recipe = ResearchRecipe(recipe_value, corpus_root.expanduser().resolve(strict=True))
    bindings = review_binding_for(draft_root)
    if candidate.get("draft_bindings") != bindings:
        raise AuditContractError("bridge_candidate_draft_binding_drift")
    limitations = decision.get("limitations")
    nonclaims = decision.get("nonclaims")
    if not isinstance(limitations, list) or not limitations or not all(isinstance(item, str) and item.strip() for item in limitations):
        raise AuditContractError("bridge_decision_limitations_invalid")
    if not isinstance(nonclaims, list) or set(nonclaims) != set(recipe.evidence_contract.nonclaims):
        raise AuditContractError("bridge_decision_nonclaims_recipe_mismatch")
    required_repairs = [
        row["reason"] for row in dispositions if row["disposition"] == "unresolved"
    ]
    decision_status = REVIEWED_STATUS if not required_repairs and decision.get("accept_review") is True else "rejected"
    review = {
        "schema_version": SCIENTIFIC_REVIEW_SCHEMA,
        "review_id": decision["review_id"],
        "decision": decision_status,
        "producer_id": L2_PRODUCER_ID,
        "reviewer": dict(reviewer),
        "bindings": bindings,
        "artifact_reviews": [
            {
                "producer": row["producer"],
                "verdict": decision_status,
                "checked_evidence": [row["path"]],
                "findings": [
                    f"Reviewed with bridge candidate {candidate['candidate_id']} and adjudication {candidate['adjudication_sha256']}."
                ],
            }
            for row in bindings["artifacts"]
        ],
        "limitations": limitations,
        "required_repairs": required_repairs,
        "nonclaims": nonclaims,
        "recipe": dict(recipe_value),
        "bridge_provenance": {
            "candidate_id": candidate["candidate_id"],
            "candidate_sha256": sha256_file(candidate_file),
            "decision_sha256": sha256_file(decision_file),
            "adjudication_sha256": candidate["adjudication_sha256"],
            "obligation_dispositions": dispositions,
        },
    }
    output = output_path.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(canonical_json_bytes(review))
    validation = validate_scientific_review(
        draft_root=draft_root, review_path=output, corpus_root=corpus_root
    )
    if decision_status == REVIEWED_STATUS and not validation["accepted"]:
        raise AuditContractError("bridge_final_review_invalid:" + ",".join(validation["errors"]))
    return {
        "schema_version": "audit_review_bridge_finalize_result.v1",
        "accepted": validation["accepted"],
        "decision": decision_status,
        "review_path": str(output),
        "review_sha256": sha256_file(output),
        "validation": validation,
    }


def _counts(rows: Sequence[Mapping[str, Any]], field: str) -> dict[str, int]:
    result: dict[str, int] = defaultdict(int)
    for row in rows:
        result[str(row[field])] += 1
    return dict(sorted(result.items()))


def _join_review_field(reviews: Sequence[Mapping[str, Any]], field: str) -> str:
    values = {
        f"[{review['role']}] {str(review[field]).strip()}"
        for review in reviews
        if isinstance(review.get(field), str) and str(review[field]).strip()
    }
    if not values:
        raise AuditContractError(f"scientific_candidate_review_field_missing:{field}")
    return " ".join(sorted(values))


def _commonly_supported_member_ids(
    obligation: Mapping[str, Any], reviews: Sequence[Mapping[str, Any]]
) -> list[str]:
    if obligation.get("candidate_source") != "mathdev_sidecar":
        return []
    supported_by_role = [
        {
            str(member["nomination_id"])
            for member in review.get("member_dispositions", [])
            if isinstance(member, Mapping) and member.get("status") in _SUPPORT
        }
        for review in reviews
    ]
    if not supported_by_role:
        return []
    return sorted(set.intersection(*supported_by_role))


def _supported_member_concepts(
    obligation: Mapping[str, Any], supported_member_ids: Sequence[str]
) -> set[str]:
    if obligation.get("candidate_source") != "mathdev_sidecar":
        return set()
    retained = set(supported_member_ids)
    return {
        str(concept)
        for member in obligation.get("candidate_provenance", {}).get("members", [])
        if isinstance(member, Mapping) and member.get("nomination_id") in retained
        for concept in member.get("concept_ids", [])
    }


def _read_json(path: Path, label: str) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise AuditContractError(f"{label}_not_object")
    return value


def _persist(value: dict[str, Any], output_path: Path | None, label: str) -> dict[str, Any]:
    if output_path is None:
        return value
    output = output_path.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = canonical_json_bytes(value)
    if output.exists() and output.read_bytes() != payload:
        raise FileExistsError(f"{label}_output_exists_with_different_content")
    output.write_bytes(payload)
    return {**value, "output_path": str(output), "output_sha256": sha256_file(output)}
