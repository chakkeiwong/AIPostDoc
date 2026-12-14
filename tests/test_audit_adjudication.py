from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from aipostdoc.audit.adjudication import (
    BRIDGE_DECISION_SCHEMA,
    adjudicate_specialist_receipts,
    build_review_bridge_candidate,
    finalize_review_bridge,
    project_adjudication_candidate,
    validate_adjudication,
)
from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.specialist_review import adapt_specialist_result
from aipostdoc.audit.store import canonical_json_bytes
from test_audit_reviewed_recipe import _review_fixture
from aipostdoc.cli import main
from test_audit_specialist_review import _packet_set


def _receipts(
    tmp_path: Path,
    *,
    statuses: dict[tuple[str, str], str] | None = None,
    mathdev_root: Path | None = None,
    member_statuses: dict[tuple[str, str, str], str] | None = None,
) -> tuple[Path, list[Path]]:
    from test_audit_specialist_review import _packet_set, _result

    tmp_path.mkdir(parents=True, exist_ok=True)
    specialist_root = tmp_path / "specialists"
    specialist_root.mkdir()
    packet_set_path, packet_set = _packet_set(
        specialist_root, mathdev_root=mathdev_root
    )
    receipt_paths: list[Path] = []
    for index, packet in enumerate(packet_set["packets"]):
        packet_path = tmp_path / f"packet-{index}.json"
        result_path = tmp_path / f"result-{index}.json"
        receipt_path = tmp_path / f"receipt-{index}.json"
        packet_path.write_bytes(canonical_json_bytes(packet))
        result = _result(packet)
        for review in result["obligation_reviews"]:
            key = (str(packet["role"]), str(review["obligation_id"]))
            if statuses and key in statuses:
                review["status"] = statuses[key]
            for disposition in review.get("member_dispositions", []):
                member_key = (
                    str(packet["role"]),
                    str(review["obligation_id"]),
                    str(disposition["nomination_id"]),
                )
                if member_statuses and member_key in member_statuses:
                    disposition["status"] = member_statuses[member_key]
        result_path.write_bytes(canonical_json_bytes(result))
        adapt_specialist_result(
            packet_path=packet_path,
            result_path=result_path,
            output_path=receipt_path,
        )
        receipt_paths.append(receipt_path)
    return packet_set_path, receipt_paths


def test_adjudication_preserves_unresolved_and_requires_all_packets(tmp_path: Path) -> None:
    packet_set, receipts = _receipts(tmp_path)
    result = adjudicate_specialist_receipts(
        packet_set_path=packet_set, receipt_paths=receipts
    )
    assert validate_adjudication(result)["accepted"] is True
    assert result["missing_packet_ids"] == []
    assert set(result["status_counts"]) == {"unresolved_evidence_required"}
    assert all(row["finding_authority"] == "review_required" for row in result["rows"])
    assert all(row["majority_vote_used"] is False for row in result["rows"])
    incomplete = adjudicate_specialist_receipts(
        packet_set_path=packet_set, receipt_paths=receipts[:-1]
    )
    assert incomplete["missing_packet_ids"]
    assert "review_incomplete" in incomplete["status_counts"]


def test_specialist_conflict_is_not_resolved_by_vote(tmp_path: Path) -> None:
    source_root = tmp_path / "source"
    source_root.mkdir()
    _packet_set_path, packets = _packet_set(source_root)
    shared = next(row for row in packets["ownership"] if len(row["roles"]) >= 2)
    roles = shared["roles"]
    statuses = {
        (roles[0], shared["obligation_id"]): "source_supports_discrepancy",
        (roles[1], shared["obligation_id"]): "source_refutes_discrepancy",
    }
    packet_set, receipts = _receipts(tmp_path / "worker", statuses=statuses)
    result = adjudicate_specialist_receipts(packet_set_path=packet_set, receipt_paths=receipts)
    row = next(row for row in result["rows"] if row["obligation_id"] == shared["obligation_id"])
    assert row["status"] == "unresolved_specialist_conflict"
    assert row["majority_vote_used"] is False


def test_grouped_sidecar_support_requires_common_member_across_roles(tmp_path: Path, mathdev_root: Path) -> None:
    source_root = tmp_path / "source"
    source_root.mkdir()
    _packet_path, packets = _packet_set(source_root, mathdev_root=mathdev_root)
    grouped = next(
        obligation
        for packet in packets["packets"]
        for obligation in packet["obligations"]
        if obligation.get("candidate_source") == "mathdev_sidecar"
        and obligation["candidate_provenance"]["member_count"] > 1
    )
    ownership = next(
        row
        for row in packets["ownership"]
        if row["obligation_id"] == grouped["obligation_id"]
    )
    members = grouped["candidate_provenance"]["nomination_ids"]
    statuses = {
        (role, grouped["obligation_id"]): "source_supports_discrepancy"
        for role in ownership["roles"]
    }
    member_statuses = {}
    for index, role in enumerate(ownership["roles"]):
        selected = members[index % len(members)]
        for member in members:
            member_statuses[(role, grouped["obligation_id"], member)] = (
                "source_supports_discrepancy"
                if member == selected
                else "source_refutes_discrepancy"
            )
    packet_set, receipts = _receipts(
        tmp_path / "worker",
        statuses=statuses,
        mathdev_root=mathdev_root,
        member_statuses=member_statuses,
    )
    result = adjudicate_specialist_receipts(
        packet_set_path=packet_set, receipt_paths=receipts
    )
    row = next(
        row for row in result["rows"] if row["obligation_id"] == grouped["obligation_id"]
    )
    assert row["status"] == "unresolved_mixed_evidence"
    assert row["supported_member_ids"] == []


def test_adjudication_rejects_post_adapter_scientific_mutation(tmp_path: Path) -> None:
    packet_set, receipts = _receipts(tmp_path)
    receipt = json.loads(receipts[0].read_text())
    receipt["adapted_result"]["obligation_reviews"][0]["computed_quantity"] = "mutated"
    receipts[0].write_bytes(canonical_json_bytes(receipt))
    with pytest.raises(AuditContractError, match="payload_hash_mismatch"):
        adjudicate_specialist_receipts(packet_set_path=packet_set, receipt_paths=receipts)


def test_supported_adjudication_projects_without_authority_upgrade(tmp_path: Path) -> None:
    source_root = tmp_path / "source"
    source_root.mkdir()
    _packet_set_path, packet_value = _packet_set(source_root)
    supported = {
        (packet["role"], obligation["obligation_id"]): "source_supports_discrepancy"
        for packet in packet_value["packets"]
        for obligation in packet["obligations"]
    }
    packet_set, receipts = _receipts(tmp_path / "worker", statuses=supported)
    adjudication = adjudicate_specialist_receipts(
        packet_set_path=packet_set, receipt_paths=receipts
    )
    candidate = project_adjudication_candidate(adjudication, source_sha256="a" * 64)
    assert candidate["findings"]
    assert not candidate["excluded_rows"]
    assert all(row["finding_authority"] == "review_required" for row in candidate["findings"])
    assert all(row["severity"] == "not_adjudicated" for row in candidate["findings"])
    assert all(
        row["verdict"] == "candidate_supported_pending_independent_review"
        for row in candidate["findings"]
    )
    assert all(row["alignment_fingerprint"] for row in candidate["findings"])
    assert all(row["concept_ids"] for row in candidate["findings"])


def test_projection_rejects_alignment_context_tampering(tmp_path: Path) -> None:
    source_root = tmp_path / "source"
    source_root.mkdir()
    _packet_set_path, packet_value = _packet_set(source_root)
    supported = {
        (packet["role"], obligation["obligation_id"]): "source_supports_discrepancy"
        for packet in packet_value["packets"]
        for obligation in packet["obligations"]
    }
    packet_set, receipts = _receipts(tmp_path / "worker", statuses=supported)
    adjudication = adjudicate_specialist_receipts(
        packet_set_path=packet_set, receipt_paths=receipts
    )
    tampered = copy.deepcopy(adjudication)
    row = next(row for row in tampered["rows"] if row["status"] == "candidate_finding_supported")
    row["obligation"]["alignment_context"]["code_only"] = not row["obligation"]["alignment_context"]["code_only"]
    with pytest.raises(AuditContractError, match="adjudication_post_build_invalid|alignment"):
        project_adjudication_candidate(tampered, source_sha256="a" * 64)


def test_projection_excludes_conflicts_unresolved_and_incomplete(tmp_path: Path) -> None:
    packet_set, receipts = _receipts(tmp_path)
    adjudication = adjudicate_specialist_receipts(
        packet_set_path=packet_set, receipt_paths=receipts[:-1]
    )
    candidate = project_adjudication_candidate(adjudication, source_sha256="b" * 64)
    assert candidate["findings"] == []
    assert len(candidate["excluded_rows"]) == adjudication["row_count"]
    assert {
        row["status"] for row in candidate["excluded_rows"]
    } <= {"review_incomplete", "unresolved_evidence_required"}


def test_bridge_candidate_is_review_required_and_source_bound(tmp_path: Path) -> None:
    packet_set, receipts = _receipts(tmp_path / "worker")
    adjudication_path = tmp_path / "adjudication.json"
    adjudicate_specialist_receipts(
        packet_set_path=packet_set,
        receipt_paths=receipts,
        output_path=adjudication_path,
    )
    _paper, _corpus, draft, _review_path, _review = _review_fixture(tmp_path / "recipe")
    candidate = build_review_bridge_candidate(
        adjudication_path=adjudication_path, draft_root=draft
    )
    assert candidate["status"] == "review_required"
    assert candidate["retained_candidate_obligation_ids"] == []
    assert candidate["unresolved_obligation_ids"]
    assert "bridge_candidate_cannot_compile_or_execute" in candidate["nonclaims"]


def test_finalize_bridge_requires_independent_complete_review_and_existing_validator(
    tmp_path: Path,
) -> None:
    packet_set, receipts = _receipts(tmp_path / "worker")
    adjudication_path = tmp_path / "adjudication.json"
    adjudicate_specialist_receipts(
        packet_set_path=packet_set,
        receipt_paths=receipts,
        output_path=adjudication_path,
    )
    paper, corpus, draft, _review_path, source_review = _review_fixture(tmp_path / "recipe")
    candidate_path = tmp_path / "bridge-candidate.json"
    candidate = build_review_bridge_candidate(
        adjudication_path=adjudication_path,
        draft_root=draft,
        output_path=candidate_path,
    )
    dispositions = [
        {
            "obligation_id": obligation_id,
            "disposition": "rejected",
            "reason": "The synthetic specialist fixture provides no source-specific support.",
        }
        for obligation_id in sorted(
            set(candidate["retained_candidate_obligation_ids"])
            | set(candidate["unresolved_obligation_ids"])
        )
    ]
    decision = {
        "schema_version": BRIDGE_DECISION_SCHEMA,
        "candidate_id": candidate["candidate_id"],
        "candidate_sha256": __import__("hashlib").sha256(candidate_path.read_bytes()).hexdigest(),
        "review_id": "bridge-independent-review-001",
        "reviewer": {
            "reviewer_id": "bridge-reviewer-001",
            "role": "independent_source_specific_reviewer",
            "independent_from_producer": True,
        },
        "obligation_dispositions": dispositions,
        "accept_review": True,
        "limitations": ["synthetic bridge integration fixture only"],
        "nonclaims": source_review["nonclaims"],
        "recipe": source_review["recipe"],
    }
    decision_path = tmp_path / "decision.json"
    decision_path.write_bytes(canonical_json_bytes(decision))
    result = finalize_review_bridge(
        candidate_path=candidate_path,
        decision_path=decision_path,
        corpus_root=corpus,
        draft_root=draft,
        output_path=tmp_path / "final-review.json",
    )
    assert result["accepted"] is True
    assert result["decision"] == "reviewed_with_limits"

    collision = copy.deepcopy(decision)
    collision["reviewer"]["reviewer_id"] = "dynaremcp_l2_draft_v1"
    collision_path = tmp_path / "collision.json"
    collision_path.write_bytes(canonical_json_bytes(collision))
    with pytest.raises(AuditContractError, match="reviewer_invalid"):
        finalize_review_bridge(
            candidate_path=candidate_path,
            decision_path=collision_path,
            corpus_root=corpus,
            draft_root=draft,
            output_path=tmp_path / "collision-review.json",
        )


def test_adjudication_and_bridge_cli(tmp_path: Path, capsys) -> None:
    packet_set, receipts = _receipts(tmp_path / "worker")
    adjudication_path = tmp_path / "adjudication.json"
    args = [
        "audit-replicate",
        "specialist-adjudicate",
        "--packets",
        str(packet_set),
        "--out",
        str(adjudication_path),
    ]
    for receipt in receipts:
        args.extend(["--receipt", str(receipt)])
    assert main(args) == 0
    assert "\"accepted\": true" in capsys.readouterr().out
    projected = tmp_path / "scoring-candidate.json"
    assert main(
        [
            "audit-replicate",
            "adjudication-candidate-project",
            "--adjudication",
            str(adjudication_path),
            "--out",
            str(projected),
        ]
    ) == 0
    projection_summary = json.loads(capsys.readouterr().out)
    assert projection_summary["accepted"] is True
    assert projection_summary["finding_count"] == 0
    assert projection_summary["excluded_row_count"] > 0
    _paper, _corpus, draft, _review_path, _review = _review_fixture(tmp_path / "recipe")
    candidate = tmp_path / "candidate.json"
    assert main(
        [
            "audit-replicate",
            "review-bridge-build",
            "--adjudication",
            str(adjudication_path),
            "--draft",
            str(draft),
            "--out",
            str(candidate),
        ]
    ) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["status"] == "review_required"
