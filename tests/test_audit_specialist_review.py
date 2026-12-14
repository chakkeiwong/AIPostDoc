from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.evidence_obligations import generate_evidence_obligations
from aipostdoc.audit.mathdev_sidecar import build_mathdev_sidecar
from aipostdoc.audit.scientific_graphs import build_code_artifact_graph, build_paper_claim_graph
from aipostdoc.audit.source_graph import build_normalized_source_graph
from aipostdoc.audit.specialist_review import (
    RESULT_SCHEMA,
    adapt_specialist_result,
    build_specialist_packets,
    validate_specialist_packets,
    validate_specialist_result,
)
from aipostdoc.audit.store import canonical_json_bytes
from aipostdoc.cli import main


def _packet_set(tmp_path: Path, *, mathdev_root: Path | None = None) -> tuple[Path, dict]:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.md").write_text(
        "Algorithm 1 first updates observation 1.\nThe experiment uses 100 particles and Table 1 reports a mean and standard deviation versus the baseline.\nProposition 2 assumes compact state and proves consistency of the objective.\n",
        encoding="utf-8",
    )
    (corpus / "run.py").write_text(
        "from pathlib import Path\nPARTICLES=50\ndef objective(x): return x.mean()\n"
        "def update(x): return x+1\n"
        "def main():\n    Path('table.csv').write_text('x')\n"
        "    Path('chart.csv').write_text('x')\n",
        encoding="utf-8",
    )
    (corpus / "test_run.py").write_text("def test_update(): assert True\n", encoding="utf-8")
    source = tmp_path / "source.json"
    paper = tmp_path / "paper.json"
    code = tmp_path / "code.json"
    obligations = tmp_path / "obligations.json"
    packets = tmp_path / "packets.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source)
    build_paper_claim_graph(source_graph_path=source, corpus_root=corpus, output_path=paper)
    build_code_artifact_graph(source_graph_path=source, corpus_root=corpus, output_path=code)
    sidecar = None
    if mathdev_root is not None:
        sidecar = tmp_path / "sidecar.json"
        build_mathdev_sidecar(
            corpus_root=corpus,
            mathdev_root=mathdev_root,
            output_path=sidecar,
        )
    generate_evidence_obligations(
        paper_graph_path=paper,
        code_graph_path=code,
        mathdev_sidecar_path=sidecar,
        output_path=obligations,
    )
    value = build_specialist_packets(obligation_path=obligations, output_path=packets)
    return packets, value


def _result(packet: dict) -> dict:
    return {
        "schema_version": RESULT_SCHEMA,
        "packet_id": packet["packet_id"],
        "packet_sha256": packet["packet_sha256"],
        "role": packet["role"],
        "worker_receipt": {
            "session_id": "fresh-session-001",
            "worker_id": "specialist-worker-001",
            "model": "test-model",
            "provider": "test-provider",
            "fresh_context": True,
            "inherited_transcript": False,
        },
        "obligation_reviews": [
            {
                "obligation_id": row["obligation_id"],
                "status": "runtime_required",
                "claimed_target": row["question"],
                "computed_quantity": "Static source candidates do not close the question.",
                "source_anchors": [row["paper_source_anchor"]],
                "consequence": "Runtime consequence remains not checked.",
                "smallest_discriminating_check": row["smallest_discriminating_check"],
                "nonclaim_boundary": "No runtime result or paper error is claimed.",
                **(
                    {
                        "member_dispositions": [
                            {
                                "nomination_id": member["nomination_id"],
                                "status": "runtime_required",
                                "source_anchors": member["source_anchors"],
                                "assessment": "Synthetic member fixture remains unresolved.",
                            }
                            for member in row.get("candidate_provenance", {}).get(
                                "members", []
                            )
                        ]
                    }
                    if row.get("candidate_source") == "mathdev_sidecar"
                    else {}
                ),
            }
            for row in packet["obligations"]
        ],
        "summary": "Synthetic envelope fixture only.",
        "nonclaims": ["synthetic_result_is_not_scientific_evidence"],
    }


def test_packets_are_orthogonal_complete_and_cross_review_material_rows(tmp_path: Path) -> None:
    _, value = _packet_set(tmp_path)
    assert validate_specialist_packets(value)["accepted"] is True
    packets = {row["role"]: row for row in value["packets"]}
    assert len({row["primary_question"] for row in packets.values()}) == 4
    assert len({tuple(row["required_evidence"]) for row in packets.values()}) == 4
    assert value["unowned_obligation_ids"] == []
    assert value["single_owner_promotion_veto_ids"] == []
    assert all("development_reference" in row["source_boundary"]["forbidden"] for row in packets.values())


def test_adapter_repairs_only_lossless_envelope_fields(tmp_path: Path) -> None:
    _, value = _packet_set(tmp_path)
    packet = value["packets"][0]
    packet_path = tmp_path / "packet.json"
    packet_path.write_bytes(canonical_json_bytes(packet))
    result = _result(packet)
    del result["packet_sha256"]
    if len(result["obligation_reviews"]) == 1:
        result["obligation_reviews"] = result["obligation_reviews"][0]
    result_path = tmp_path / "result.json"
    result_path.write_bytes(canonical_json_bytes(result))
    receipt = adapt_specialist_result(packet_path=packet_path, result_path=result_path)
    assert receipt["accepted"] is True
    assert receipt["scientific_content_changed"] is False
    assert "fill_bound_packet_sha256" in receipt["repair_operations"]
    assert receipt["input_scientific_payload_sha256"] == receipt["output_scientific_payload_sha256"]


def test_adapter_rejects_missing_science_and_invalid_status(tmp_path: Path) -> None:
    _, value = _packet_set(tmp_path)
    packet = value["packets"][0]
    packet_path = tmp_path / "packet.json"
    packet_path.write_bytes(canonical_json_bytes(packet))
    result = _result(packet)
    result["obligation_reviews"][0]["status"] = "correct"
    result_path = tmp_path / "bad.json"
    result_path.write_bytes(canonical_json_bytes(result))
    with pytest.raises(AuditContractError, match="specialist_result_invalid"):
        adapt_specialist_result(packet_path=packet_path, result_path=result_path)
    missing = _result(packet)
    del missing["obligation_reviews"][0]["computed_quantity"]
    assert validate_specialist_result(packet=packet, value=missing)["accepted"] is False


def test_packet_hash_and_role_tamper_reject(tmp_path: Path) -> None:
    _, value = _packet_set(tmp_path)
    broken = copy.deepcopy(value)
    broken["packets"][0]["primary_question"] = "Use the same generic checklist."
    result = validate_specialist_packets(broken)
    assert result["accepted"] is False
    assert any("primary_question_mismatch" in item for item in result["errors"])


def test_grouped_sidecar_result_requires_complete_member_dispositions(tmp_path: Path, mathdev_root: Path) -> None:
    _, value = _packet_set(tmp_path, mathdev_root=mathdev_root)
    packet = next(
        packet
        for packet in value["packets"]
        if any(
            row.get("candidate_source") == "mathdev_sidecar"
            for row in packet["obligations"]
        )
    )
    result = _result(packet)
    assert validate_specialist_result(packet=packet, value=result)["accepted"] is True
    grouped = next(
        row
        for row in result["obligation_reviews"]
        if "member_dispositions" in row
    )
    grouped["member_dispositions"] = grouped["member_dispositions"][:-1]
    validation = validate_specialist_result(packet=packet, value=result)
    assert validation["accepted"] is False
    assert any("member_coverage_invalid" in item for item in validation["errors"])


def test_specialist_packet_cli_build_and_validate(tmp_path: Path, capsys) -> None:
    packets_path, value = _packet_set(tmp_path)
    assert main(
        ["audit-replicate", "specialist-packets-validate", "--packets", str(packets_path)]
    ) == 0
    assert "\"accepted\": true" in capsys.readouterr().out
    packet_path = tmp_path / "one-packet.json"
    result_path = tmp_path / "worker-result.json"
    receipt_path = tmp_path / "receipt.json"
    packet = value["packets"][0]
    packet_path.write_bytes(canonical_json_bytes(packet))
    worker = _result(packet)
    del worker["packet_sha256"]
    result_path.write_bytes(canonical_json_bytes(worker))
    assert main(
        [
            "audit-replicate",
            "specialist-result-adapt",
            "--packet",
            str(packet_path),
            "--result",
            str(result_path),
            "--out",
            str(receipt_path),
        ]
    ) == 0
    output = capsys.readouterr().out
    assert "\"scientific_content_changed\": false" in output
