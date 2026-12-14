from __future__ import annotations

"""Orthogonal specialist packets and lossless worker-envelope adaptation."""

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping, Sequence

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.evidence_obligations import OBLIGATION_SCHEMA
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


PACKET_SCHEMA = "audit_specialist_review_packet.v1"
PACKET_SET_SCHEMA = "audit_specialist_packet_set.v1"
RESULT_SCHEMA = "audit_specialist_review_result.v1"
ADAPTER_RECEIPT_SCHEMA = "audit_specialist_adapter_receipt.v1"

_ROLES: dict[str, dict[str, Any]] = {
    "mathematics_and_claims": {
        "primary_question": "Are the claimed mathematical target, computed quantity, assumptions, and theorem scope actually the same objects?",
        "kinds": {"objective_derivative_alignment", "theorem_and_variant_scope", "parameter_and_default_alignment", "timing_index_and_state_alignment"},
        "required_evidence": ["paper_target_anchor", "paper_assumption_or_derivation_anchor", "code_or_no_code_anchor", "target_computed_verdict"],
        "forbidden_inference": "Do not infer runtime impact or empirical magnitude from source equations alone.",
    },
    "state_and_control_flow": {
        "primary_question": "Do initialization, indexing, update order, batching, termination, and state transport implement the claimed algorithm?",
        "kinds": {"timing_index_and_state_alignment", "objective_derivative_alignment", "test_and_failure_path_coverage"},
        "required_evidence": ["paper_algorithm_anchor", "code_control_flow_anchor", "first_divergent_step", "smallest_trace_or_source_falsifier"],
        "forbidden_inference": "Do not claim numerical frequency or effect size without an authorized diagnostic.",
    },
    "experiments_and_statistics": {
        "primary_question": "Do data, estimands, budgets, aggregation, baselines, replications, and uncertainty support the reported experiment and comparison?",
        "kinds": {"parameter_and_default_alignment", "output_assembly_alignment", "experiment_protocol_and_provenance", "baseline_budget_and_uncertainty", "theorem_and_variant_scope", "code_only_artifact_protocol_package_risk"},
        "required_evidence": ["paper_experiment_anchor", "code_protocol_or_output_anchor", "estimand_and_budget_map", "uncertainty_scope"],
        "forbidden_inference": "Do not rank methods from descriptive tables or unequal budgets without the predeclared uncertainty evidence.",
    },
    "reproducibility_and_package": {
        "primary_question": "Can the supplied package identify, invoke, and preserve the inputs, dependencies, commands, outputs, tests, and final reported artifacts?",
        "kinds": {"output_assembly_alignment", "experiment_protocol_and_provenance", "test_and_failure_path_coverage", "baseline_budget_and_uncertainty", "code_only_artifact_protocol_package_risk"},
        "required_evidence": ["entrypoint_or_absence_anchor", "data_dependency_artifact_anchor", "manifest_or_binding_status", "replay_blocker_or_check"],
        "forbidden_inference": "A supplied-corpus gap does not prove that no private or historical artifact exists.",
    },
}

_REVIEW_STATUSES = {
    "source_supports_discrepancy",
    "source_refutes_discrepancy",
    "narrowed",
    "runtime_required",
    "mathematical_review_required",
    "source_gap",
}


def build_specialist_packets(
    *, obligation_path: Path, output_path: Path | None = None
) -> dict[str, Any]:
    obligation_file = obligation_path.expanduser().resolve(strict=True)
    ledger = json.loads(obligation_file.read_text(encoding="utf-8"))
    if not isinstance(ledger, dict) or ledger.get("schema_version") != OBLIGATION_SCHEMA:
        raise AuditContractError("specialist_obligation_ledger_invalid")
    obligation_by_id = {row["obligation_id"]: row for row in ledger["obligations"]}
    selected_ids = {
        obligation_id
        for queue in ledger["review_queues"]
        for obligation_id in queue["selected_obligation_ids"]
    }
    ownership: dict[str, list[str]] = {obligation_id: [] for obligation_id in selected_ids}
    packets: list[dict[str, Any]] = []
    ledger_sha256 = sha256_file(obligation_file)
    for role, contract in _ROLES.items():
        rows = [
            obligation_by_id[obligation_id]
            for obligation_id in sorted(selected_ids)
            if obligation_by_id[obligation_id]["kind"] in contract["kinds"]
        ]
        for row in rows:
            ownership[row["obligation_id"]].append(role)
        packet_id = f"specialist-{role.replace('_', '-')}-{ledger_sha256[:12]}"
        packet = {
            "schema_version": PACKET_SCHEMA,
            "packet_id": packet_id,
            "role": role,
            "primary_question": contract["primary_question"],
            "required_evidence": contract["required_evidence"],
            "forbidden_inference": contract["forbidden_inference"],
            "obligation_ledger_sha256": ledger_sha256,
            "obligations": [_packet_obligation(row) for row in rows],
            "obligation_count": len(rows),
            "output_schema": _result_shape(),
            "source_boundary": {
                "allowed": "Only source anchors and graph evidence referenced by these obligations plus their bound corpus files.",
                "forbidden": ["development_reference", "answer_key", "prior_score", "unlisted_repository_plans", "author_code_execution"],
            },
            "nonclaims": [
                "packet_assignment_is_not_scientific_review",
                "obligation_completion_is_not_complete_defect_discovery",
                "worker_result_requires_validation_and_adjudication",
            ],
        }
        packet["packet_sha256"] = _packet_hash(packet)
        packets.append(packet)

    unowned = sorted(obligation_id for obligation_id, roles in ownership.items() if not roles)
    single_owner_promotion = sorted(
        obligation_id
        for obligation_id, roles in ownership.items()
        if obligation_by_id[obligation_id]["diagnostic_role"] == "promotion_veto"
        and len(roles) < 2
    )
    packet_set = {
        "schema_version": PACKET_SET_SCHEMA,
        "obligation_ledger_sha256": ledger_sha256,
        "selected_obligation_count": len(selected_ids),
        "packet_count": len(packets),
        "packets": packets,
        "ownership": [
            {"obligation_id": obligation_id, "roles": sorted(roles)}
            for obligation_id, roles in sorted(ownership.items())
        ],
        "unowned_obligation_ids": unowned,
        "single_owner_promotion_veto_ids": single_owner_promotion,
        "deferred_obligation_ids": sorted(
            obligation_id
            for queue in ledger["review_queues"]
            for obligation_id in queue["deferred_obligation_ids"]
        ),
        "nonclaims": [
            "packet_coverage_is_not_scientific_completeness",
            "deferred_obligations_are_unreviewed_not_cleared",
            "no_worker_was_launched_by_packet_generation",
        ],
    }
    validation = validate_specialist_packets(packet_set)
    if not validation["accepted"]:
        raise AuditContractError("specialist_packet_set_invalid:" + ",".join(validation["errors"]))
    return _persist(packet_set, output_path, "specialist_packet_set")


def validate_specialist_packets(value: Mapping[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    if value.get("schema_version") != PACKET_SET_SCHEMA:
        errors.append("specialist_packet_set_bad_schema")
    packets = value.get("packets")
    if not isinstance(packets, list) or not packets:
        errors.append("specialist_packets_missing")
        packets = []
    roles: list[str] = []
    packet_ids: list[str] = []
    for index, packet in enumerate(packets):
        if not isinstance(packet, Mapping) or packet.get("schema_version") != PACKET_SCHEMA:
            errors.append(f"specialist_packet_invalid:{index}")
            continue
        role = packet.get("role")
        if role not in _ROLES:
            errors.append(f"specialist_packet_role_invalid:{index}")
        else:
            roles.append(str(role))
            contract = _ROLES[str(role)]
            if packet.get("primary_question") != contract["primary_question"]:
                errors.append(f"specialist_packet_primary_question_mismatch:{role}")
            if packet.get("required_evidence") != contract["required_evidence"]:
                errors.append(f"specialist_packet_required_evidence_mismatch:{role}")
        packet_ids.append(str(packet.get("packet_id")))
        if packet.get("packet_sha256") != _packet_hash(packet):
            errors.append(f"specialist_packet_hash_mismatch:{index}")
        obligations = packet.get("obligations")
        if not isinstance(obligations, list) or packet.get("obligation_count") != len(obligations):
            errors.append(f"specialist_packet_obligation_count_invalid:{index}")
        forbidden = packet.get("source_boundary", {}).get("forbidden", [])
        if "development_reference" not in forbidden or "answer_key" not in forbidden:
            errors.append(f"specialist_packet_contamination_boundary_missing:{index}")
    if set(roles) != set(_ROLES) or len(roles) != len(_ROLES):
        errors.append("specialist_packet_role_coverage_invalid")
    if len(packet_ids) != len(set(packet_ids)):
        errors.append("specialist_packet_ids_not_unique")
    if value.get("packet_count") != len(packets):
        errors.append("specialist_packet_count_mismatch")
    if value.get("unowned_obligation_ids"):
        errors.append("specialist_packet_unowned_obligations")
    if value.get("single_owner_promotion_veto_ids"):
        errors.append("specialist_packet_material_cross_review_missing")
    return {
        "schema_version": "audit_specialist_packet_validation.v1",
        "accepted": not errors,
        "packet_count": len(packets),
        "errors": sorted(set(errors)),
    }


def adapt_specialist_result(
    *, packet_path: Path, result_path: Path, output_path: Path | None = None
) -> dict[str, Any]:
    packet_file = packet_path.expanduser().resolve(strict=True)
    result_file = result_path.expanduser().resolve(strict=True)
    packet = json.loads(packet_file.read_text(encoding="utf-8"))
    result = json.loads(result_file.read_text(encoding="utf-8"))
    if not isinstance(packet, dict) or packet.get("schema_version") != PACKET_SCHEMA:
        raise AuditContractError("specialist_adapter_packet_invalid")
    if not isinstance(result, dict):
        raise AuditContractError("specialist_adapter_result_not_object")
    original_science = _scientific_payload(result)
    operations: list[str] = []
    adapted = dict(result)
    if "packet_sha256" not in adapted:
        adapted["packet_sha256"] = packet["packet_sha256"]
        operations.append("fill_bound_packet_sha256")
    reviews = adapted.get("obligation_reviews")
    if isinstance(reviews, Mapping):
        adapted["obligation_reviews"] = [dict(reviews)]
        operations.append("normalize_single_obligation_review_to_list")
    elif not isinstance(reviews, list):
        raise AuditContractError("specialist_adapter_obligation_reviews_missing")
    post_science = _scientific_payload(adapted)
    if original_science != post_science:
        raise AuditContractError("specialist_adapter_semantic_change_veto")
    validation = validate_specialist_result(packet=packet, value=adapted)
    if not validation["accepted"]:
        raise AuditContractError("specialist_result_invalid:" + ",".join(validation["errors"]))
    receipt = {
        "schema_version": ADAPTER_RECEIPT_SCHEMA,
        "accepted": True,
        "packet_id": packet["packet_id"],
        "packet_sha256": packet["packet_sha256"],
        "input_result_sha256": sha256_file(result_file),
        "input_scientific_payload_sha256": hashlib.sha256(canonical_json_bytes(original_science)).hexdigest(),
        "output_scientific_payload_sha256": hashlib.sha256(canonical_json_bytes(post_science)).hexdigest(),
        "repair_operations": operations,
        "scientific_content_changed": False,
        "adapted_result": adapted,
        "nonclaims": [
            "envelope_repair_is_not_scientific_review",
            "accepted_envelope_is_not_accepted_finding",
        ],
    }
    return _persist(receipt, output_path, "specialist_adapter_receipt")


def validate_specialist_result(
    *, packet: Mapping[str, Any], value: Mapping[str, Any]
) -> dict[str, Any]:
    errors: list[str] = []
    if value.get("schema_version") != RESULT_SCHEMA:
        errors.append("specialist_result_bad_schema")
    if value.get("packet_id") != packet.get("packet_id"):
        errors.append("specialist_result_packet_id_mismatch")
    if value.get("packet_sha256") != packet.get("packet_sha256"):
        errors.append("specialist_result_packet_hash_mismatch")
    if value.get("role") != packet.get("role"):
        errors.append("specialist_result_role_mismatch")
    receipt = value.get("worker_receipt")
    if not isinstance(receipt, Mapping):
        errors.append("specialist_result_worker_receipt_missing")
    else:
        for field in ("session_id", "worker_id", "model", "provider"):
            if not isinstance(receipt.get(field), str) or not receipt[field].strip():
                errors.append(f"specialist_result_worker_receipt_missing:{field}")
        if receipt.get("fresh_context") is not True or receipt.get("inherited_transcript") is not False:
            errors.append("specialist_result_worker_not_fresh")
    expected_ids = [row["obligation_id"] for row in packet["obligations"]]
    reviews = value.get("obligation_reviews")
    if not isinstance(reviews, list):
        errors.append("specialist_result_reviews_not_list")
        reviews = []
    observed_ids: list[str] = []
    obligations_by_id = {
        str(row["obligation_id"]): row for row in packet["obligations"]
    }
    for index, row in enumerate(reviews):
        if not isinstance(row, Mapping):
            errors.append(f"specialist_result_review_not_object:{index}")
            continue
        observed_ids.append(str(row.get("obligation_id")))
        if row.get("status") not in _REVIEW_STATUSES:
            errors.append(f"specialist_result_status_invalid:{index}")
        for field in (
            "claimed_target",
            "computed_quantity",
            "consequence",
            "smallest_discriminating_check",
            "nonclaim_boundary",
        ):
            if not isinstance(row.get(field), str) or not row[field].strip():
                errors.append(f"specialist_result_field_missing:{index}:{field}")
        anchors = row.get("source_anchors")
        if not isinstance(anchors, list) or not anchors or not all(isinstance(item, str) and item.strip() for item in anchors):
            errors.append(f"specialist_result_source_anchors_invalid:{index}")
        obligation = obligations_by_id.get(str(row.get("obligation_id")))
        if isinstance(obligation, Mapping) and obligation.get("candidate_source") == "mathdev_sidecar":
            provenance = obligation.get("candidate_provenance", {})
            expected_member_ids = [
                str(member["nomination_id"])
                for member in provenance.get("members", [])
                if isinstance(member, Mapping) and member.get("nomination_id")
            ]
            dispositions = row.get("member_dispositions")
            if not isinstance(dispositions, list):
                errors.append(f"specialist_result_member_dispositions_missing:{index}")
                continue
            observed_member_ids: list[str] = []
            for member_index, disposition in enumerate(dispositions):
                if not isinstance(disposition, Mapping):
                    errors.append(
                        f"specialist_result_member_disposition_invalid:{index}:{member_index}"
                    )
                    continue
                observed_member_ids.append(str(disposition.get("nomination_id")))
                if disposition.get("status") not in _REVIEW_STATUSES:
                    errors.append(
                        f"specialist_result_member_status_invalid:{index}:{member_index}"
                    )
                member_anchors = disposition.get("source_anchors")
                if not isinstance(member_anchors, list) or not member_anchors or not all(
                    isinstance(item, str) and item.strip() for item in member_anchors
                ):
                    errors.append(
                        f"specialist_result_member_anchors_invalid:{index}:{member_index}"
                    )
                if not isinstance(disposition.get("assessment"), str) or not disposition[
                    "assessment"
                ].strip():
                    errors.append(
                        f"specialist_result_member_assessment_missing:{index}:{member_index}"
                    )
            if observed_member_ids != expected_member_ids:
                errors.append(f"specialist_result_member_coverage_invalid:{index}")
    if observed_ids != expected_ids:
        errors.append("specialist_result_obligation_coverage_invalid")
    return {
        "schema_version": "audit_specialist_result_validation.v1",
        "accepted": not errors,
        "review_count": len(reviews),
        "errors": sorted(set(errors)),
    }


def _packet_obligation(row: Mapping[str, Any]) -> dict[str, Any]:
    result = {
        key: row[key]
        for key in (
            "obligation_id",
            "kind",
            "paper_node_id",
            "paper_candidate_types",
            "paper_source_anchor",
            "paper_excerpt",
            "code_candidates",
            "code_only",
            "relation_context",
            "relation_inventory",
            "relation_synthesis",
            "missing_operation_questions",
            "absence_evidence",
            "consequence_question",
            "alignment_context",
            "alignment_fingerprint",
            "question",
            "expected_failure_mode",
            "diagnostic_role",
            "smallest_discriminating_check",
            "falsifier",
            "nonclaim_boundary",
        )
    }
    if row.get("candidate_source") == "mathdev_sidecar":
        result["candidate_source"] = row["candidate_source"]
        result["candidate_provenance"] = row["candidate_provenance"]
    return result


def _result_shape() -> dict[str, Any]:
    return {
        "schema_version": RESULT_SCHEMA,
        "top_level_fields": [
            "schema_version", "packet_id", "packet_sha256", "role", "worker_receipt", "obligation_reviews", "summary", "nonclaims"
        ],
        "obligation_review_fields": [
            "obligation_id", "status", "claimed_target", "computed_quantity", "source_anchors", "consequence", "smallest_discriminating_check", "nonclaim_boundary"
        ],
        "grouped_sidecar_member_disposition_fields": [
            "nomination_id", "status", "source_anchors", "assessment"
        ],
        "grouped_sidecar_member_dispositions_required": True,
        "statuses": sorted(_REVIEW_STATUSES),
    }


def _packet_hash(packet: Mapping[str, Any]) -> str:
    return hashlib.sha256(canonical_json_bytes({key: value for key, value in packet.items() if key != "packet_sha256"})).hexdigest()


def _scientific_payload(result: Mapping[str, Any]) -> Any:
    reviews = result.get("obligation_reviews")
    if isinstance(reviews, Mapping):
        reviews = [dict(reviews)]
    return {
        "obligation_reviews": reviews,
        "summary": result.get("summary"),
        "nonclaims": result.get("nonclaims"),
    }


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
