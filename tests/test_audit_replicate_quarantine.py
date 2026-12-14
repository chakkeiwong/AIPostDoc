from __future__ import annotations

import ast
from contextlib import contextmanager
import json
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
import sys
import ctypes
import errno
import fcntl
import shutil
import threading

import pytest

from aipostdoc.audit_replicate import initialize_audit_replicate_run
from aipostdoc.audit_replicate_quarantine import (
    CONTROLLER_NONCLAIMS,
    _run_tree_manifest,
    build_worker_output_run_binding,
    ingest_audit_replicate_worker_output,
    project_audit_replicate_quarantine,
    _quarantine_lock_path,
    _quarantine_root_for_run,
    MAXIMUM_QUARANTINE_BYTES,
    _authority_outputs,
)


REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURE_ROOT = REPO_ROOT / "tests" / "fixtures" / "audit_replicate_phase03a"


def _generic_run(tmp_path: Path, name: str = "generic_run") -> Path:
    run_dir = tmp_path / name
    result = initialize_audit_replicate_run(
        run_dir,
        profile_id="generic_paper_v1",
        paper_id=f"paper.{name}",
        paper_title=f"Synthetic {name}",
    )
    assert result["accepted"] is True, result
    return run_dir


def _bound_envelope(run_dir: Path, tmp_path: Path, fixture_name: str) -> Path:
    payload = json.loads((FIXTURE_ROOT / fixture_name).read_text(encoding="utf-8"))
    payload["run_binding"] = build_worker_output_run_binding(run_dir)
    path = tmp_path / f"bound_{fixture_name}"
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return path


def _load_bound_payload(run_dir: Path, fixture_name: str = "generic_valid_envelope.json") -> dict:
    payload = json.loads((FIXTURE_ROOT / fixture_name).read_text(encoding="utf-8"))
    payload["run_binding"] = build_worker_output_run_binding(run_dir)
    return payload


def _write_payload(tmp_path: Path, name: str, payload: object) -> Path:
    path = tmp_path / name
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return path


def _forge_proposal_interpretation(
    run_dir: Path,
    operation_id: str,
    *,
    rewrite_ledgers: bool,
    rewrite_finalization: bool,
) -> None:
    import aipostdoc.audit_replicate_quarantine as quarantine

    root = _quarantine_root_for_run(run_dir)
    operation_path = root / "operations" / f"{operation_id}.json"
    operation = json.loads(operation_path.read_text(encoding="utf-8"))
    original_payload_base64 = operation["payload_base64"]
    proposal_rows = operation["proposal_rows"]
    proposal_rows[0]["proposal_payload"]["authorization_status"] = "forged_allow"

    prior_hash = None
    for index, row in enumerate(proposal_rows):
        proposal_payload = row["proposal_payload"]
        row["prior_proposal_row_sha256"] = prior_hash
        row["proposal_payload_sha256"] = quarantine._sha256_canonical(proposal_payload)
        row["proposal_id"] = "qprop_" + quarantine._sha256_canonical(
            [row["receipt_id"], index, proposal_payload]
        )
        prior_hash = quarantine._sha256_canonical(row)

    receipt = operation["receipt_row"]
    receipt["proposal_ids"] = [row["proposal_id"] for row in proposal_rows]
    receipt_bytes = quarantine._canonical_jsonl_row(receipt)
    proposal_bytes = b"".join(
        quarantine._canonical_jsonl_row(row) for row in proposal_rows
    )
    operation["post_receipt_ledger"] = quarantine._ledger_state(
        receipt_bytes, [receipt]
    ).as_dict()
    operation["post_proposal_ledger"] = quarantine._ledger_state(
        proposal_bytes, proposal_rows
    ).as_dict()
    operation_bytes = quarantine._canonical_json(operation)
    operation_path.write_bytes(operation_bytes)

    if rewrite_ledgers:
        (root / "worker_output_receipts.jsonl").write_bytes(receipt_bytes)
        (root / "frontier_node_proposals.jsonl").write_bytes(proposal_bytes)
    if rewrite_finalization:
        finalization = quarantine._expected_finalization_from_operation(
            operation, operation_bytes
        )
        (root / "finalizations" / f"{operation_id}.json").write_bytes(
            quarantine._canonical_json(finalization)
        )

    assert operation["payload_base64"] == original_payload_base64


def _bgs_run(tmp_path: Path) -> Path:
    run_dir = tmp_path / "bgs_run"
    result = initialize_audit_replicate_run(
        run_dir,
        profile_id="bgs_d447_replay_v1",
        seed_root=REPO_ROOT / "docs" / "AIpostdoc" / "finalBGS" / "archive" / "2026_08_12",
    )
    assert result["accepted"] is True, result
    return run_dir


def test_valid_generic_envelope_is_quarantined_without_run_tree_delta(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    before = _run_tree_manifest(run_dir)

    result = ingest_audit_replicate_worker_output(run_dir, envelope)
    after = _run_tree_manifest(run_dir)
    projection = project_audit_replicate_quarantine(run_dir)

    assert result["accepted"] is True, result
    assert result["disposition"] == "accepted_quarantined_structured_output"
    assert len(result["proposal_ids"]) == 2
    assert before == after
    assert projection["accepted"] is True, projection
    assert len(projection["receipts"]) == 1
    assert len(projection["proposals"]) == 2
    assert projection["nonclaims"] == list(CONTROLLER_NONCLAIMS)


def test_identical_retry_is_zero_history_append(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    first = ingest_audit_replicate_worker_output(run_dir, envelope)
    projection_before = project_audit_replicate_quarantine(run_dir)

    second = ingest_audit_replicate_worker_output(run_dir, envelope)
    projection_after = project_audit_replicate_quarantine(run_dir)

    assert first["accepted"] is True
    assert second["accepted"] is True
    assert second["idempotent_retry"] is True
    assert second["receipt_id"] == first["receipt_id"]
    assert projection_after == projection_before


def test_safe_untyped_output_creates_rejected_receipt_only(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    before = _run_tree_manifest(run_dir)

    result = ingest_audit_replicate_worker_output(
        run_dir,
        FIXTURE_ROOT / "untyped_worker_output.txt",
    )
    projection = project_audit_replicate_quarantine(run_dir)

    assert result["accepted"] is False
    assert result["disposition"] == "blocked_untyped_worker_output"
    assert result["rejection_reasons"] == ["input_not_json"]
    assert projection["accepted"] is True
    assert len(projection["receipts"]) == 1
    assert projection["proposals"] == []
    assert _run_tree_manifest(run_dir) == before


def test_invalid_structured_envelope_archives_rejected_receipt_only(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    payload = _load_bound_payload(run_dir)
    payload["proposals"][0]["true_blocker"] = True
    envelope = _write_payload(tmp_path, "invalid_reserved.json", payload)

    result = ingest_audit_replicate_worker_output(run_dir, envelope)
    projection = project_audit_replicate_quarantine(run_dir)

    assert result["accepted"] is False
    assert result["disposition"] == "blocked_invalid_structured_envelope"
    assert "proposal_reserved_field" in result["rejection_reasons"]
    assert projection["accepted"] is True
    assert len(projection["receipts"]) == 1
    assert projection["receipts"][0]["producer_claim"] is None
    assert projection["proposals"] == []


def test_cross_run_binding_is_rejected_without_authority_effect(tmp_path: Path) -> None:
    run_a = _generic_run(tmp_path, "run_a")
    run_b = _generic_run(tmp_path, "run_b")
    envelope = _bound_envelope(run_a, tmp_path, "generic_valid_envelope.json")
    before = _run_tree_manifest(run_b)

    result = ingest_audit_replicate_worker_output(run_b, envelope)
    projection = project_audit_replicate_quarantine(run_b)

    assert result["accepted"] is False
    assert result["disposition"] == "blocked_invalid_structured_envelope"
    assert result["rejection_reasons"] == ["run_binding_mismatch"]
    assert projection["proposals"] == []
    assert _run_tree_manifest(run_b) == before


def test_conflicting_worker_output_id_is_zero_write(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    first_payload = _load_bound_payload(run_dir)
    first = _write_payload(tmp_path, "first.json", first_payload)
    first_result = ingest_audit_replicate_worker_output(run_dir, first)
    projection_before = project_audit_replicate_quarantine(run_dir)

    second_payload = _load_bound_payload(run_dir)
    second_payload["proposals"][0]["task"] = "Different payload with reused ID."
    second = _write_payload(tmp_path, "second.json", second_payload)
    second_result = ingest_audit_replicate_worker_output(run_dir, second)
    projection_after = project_audit_replicate_quarantine(run_dir)

    assert first_result["accepted"] is True
    assert second_result["accepted"] is False
    assert second_result["disposition"] == "conflicting_worker_output_id_rejected_no_write"
    assert projection_after == projection_before


def test_protected_action_request_does_not_authorize_action(tmp_path: Path) -> None:
    from aipostdoc.audit_replicate import check_audit_replicate_action

    run_dir = _generic_run(tmp_path)
    payload = _load_bound_payload(run_dir)
    payload["proposals"] = [
        {
            "proposal_class": "protected_action_request",
            "title": "Request a protected action without authority",
            "evidence_refs": ["/proposals/0/action_id"],
            "action_id": "run_scientific_runtime",
            "justification": "Synthetic request only.",
            "required_authority": "Separate explicit human authorization.",
        }
    ]
    envelope = _write_payload(tmp_path, "protected_request.json", payload)
    before = check_audit_replicate_action(run_dir, "run_scientific_runtime")

    result = ingest_audit_replicate_worker_output(run_dir, envelope)
    after = check_audit_replicate_action(run_dir, "run_scientific_runtime")

    assert result["accepted"] is True
    assert before == after
    assert after["allowed"] is False


def test_symlink_input_rejects_before_lock_or_quarantine_creation(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    source = tmp_path / "source.json"
    source.write_text("{}", encoding="utf-8")
    link = tmp_path / "input_link.json"
    link.symlink_to(source)

    result = ingest_audit_replicate_worker_output(run_dir, link)

    assert result["disposition"] == "unsafe_input_rejected_no_write"
    assert result["rejection_reasons"] == ["input_symlink_forbidden"]
    assert not _quarantine_root_for_run(run_dir).exists()
    assert not _quarantine_lock_path(run_dir).exists()


def test_invalid_utf8_and_oversized_input_reject_before_quarantine(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    invalid = tmp_path / "invalid.bin"
    invalid.write_bytes(b"\xff")
    invalid_result = ingest_audit_replicate_worker_output(run_dir, invalid)
    assert invalid_result["rejection_reasons"] == ["input_invalid_utf8"]
    assert not _quarantine_root_for_run(run_dir).exists()

    oversized = tmp_path / "oversized.bin"
    with oversized.open("wb") as handle:
        handle.truncate(1_048_577)
    oversized_result = ingest_audit_replicate_worker_output(run_dir, oversized)
    assert oversized_result["rejection_reasons"] == ["input_too_large"]
    assert not _quarantine_root_for_run(run_dir).exists()


def test_fifo_input_rejects_without_blocking_or_quarantine(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    fifo = tmp_path / "input.fifo"
    os.mkfifo(fifo)

    result = ingest_audit_replicate_worker_output(run_dir, fifo)

    assert result["rejection_reasons"] == ["input_special_file_forbidden"]
    assert not _quarantine_root_for_run(run_dir).exists()


def test_explicit_bgs_envelope_is_quarantined_without_authority_delta(tmp_path: Path) -> None:
    run_dir = _bgs_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "bgs_valid_envelope.json")
    before = _run_tree_manifest(run_dir)

    result = ingest_audit_replicate_worker_output(run_dir, envelope)
    projection = project_audit_replicate_quarantine(run_dir)

    assert result["accepted"] is True, result
    assert len(projection["proposals"]) == 1
    assert projection["proposals"][0]["proposal_class"] == "candidate_branch"
    assert _run_tree_manifest(run_dir) == before


@pytest.mark.parametrize(
    "fault_after",
    [
        "operation_fsync",
        "payload_fsync",
        "receipt_fsync",
        "proposal_fsync",
        "post_run_verification",
        "finalization_fsync",
    ],
)
def test_interrupted_transaction_recovers_exact_stored_operation(
    tmp_path: Path,
    fault_after: str,
) -> None:
    run_dir = _generic_run(tmp_path, f"run_{fault_after}")
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    before = _run_tree_manifest(run_dir)

    interrupted = ingest_audit_replicate_worker_output(
        run_dir,
        envelope,
        _fault_after=fault_after,
    )
    first_projection = project_audit_replicate_quarantine(run_dir)
    recovered = ingest_audit_replicate_worker_output(run_dir, envelope)
    final_projection = project_audit_replicate_quarantine(run_dir)

    if fault_after == "finalization_fsync":
        assert interrupted["disposition"] == "quarantine_recovery_required"
        assert recovered["idempotent_retry"] is True
    else:
        assert interrupted["disposition"] == "quarantine_recovery_required"
        assert first_projection["accepted"] is False
        assert recovered["recovered"] is True
    assert recovered["accepted"] is True
    assert final_projection["accepted"] is True
    assert len(final_projection["receipts"]) == 1
    assert len(final_projection["proposals"]) == 2
    assert _run_tree_manifest(run_dir) == before


def test_recovery_uses_stored_operation_not_changed_retry_input(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    original_payload = _load_bound_payload(run_dir)
    original = _write_payload(tmp_path, "original.json", original_payload)
    interrupted = ingest_audit_replicate_worker_output(
        run_dir,
        original,
        _fault_after="operation_fsync",
    )
    changed_payload = _load_bound_payload(run_dir)
    changed_payload["proposals"][0]["task"] = "This retry must be ignored during recovery."
    changed = _write_payload(tmp_path, "changed.json", changed_payload)

    recovered = ingest_audit_replicate_worker_output(run_dir, changed)
    projection = project_audit_replicate_quarantine(run_dir)

    assert interrupted["accepted"] is False
    assert recovered["recovered"] is True
    assert projection["proposals"][0]["proposal_payload"]["task"] == original_payload["proposals"][0]["task"]


def test_concurrent_identical_ingestion_deduplicates(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")

    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(
            executor.map(
                lambda _: ingest_audit_replicate_worker_output(run_dir, envelope),
                range(2),
            )
        )
    projection = project_audit_replicate_quarantine(run_dir)

    assert all(result["accepted"] is True for result in results)
    assert {result["receipt_id"] for result in results} == {results[0]["receipt_id"]}
    assert sum(bool(result["idempotent_retry"]) for result in results) == 1
    assert len(projection["receipts"]) == 1


def test_concurrent_distinct_ingestion_serializes_two_operations(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    first_payload = _load_bound_payload(run_dir)
    second_payload = _load_bound_payload(run_dir)
    second_payload["worker_output_id"] = "synthetic.generic.output.second"
    second_payload["producer_claim"]["invocation_id"] = "generic.invocation.second"
    first = _write_payload(tmp_path, "first_distinct.json", first_payload)
    second = _write_payload(tmp_path, "second_distinct.json", second_payload)

    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(lambda path: ingest_audit_replicate_worker_output(run_dir, path), [first, second]))
    projection = project_audit_replicate_quarantine(run_dir)

    assert all(result["accepted"] is True for result in results)
    assert len({result["operation_id"] for result in results}) == 2
    assert len(projection["receipts"]) == 2
    assert len(projection["finalized_operation_ids"]) == 2


@pytest.mark.parametrize(
    "target_kind",
    ["payload", "receipt", "proposal", "operation", "finalization"],
)
def test_retained_store_tamper_invalidates_projection(
    tmp_path: Path,
    target_kind: str,
) -> None:
    run_dir = _generic_run(tmp_path, f"tamper_{target_kind}")
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    before = _run_tree_manifest(run_dir)
    result = ingest_audit_replicate_worker_output(run_dir, envelope)
    root = _quarantine_root_for_run(run_dir)
    operation_id = result["operation_id"]
    payload_sha = json.loads(
        (root / "operations" / f"{operation_id}.json").read_text(encoding="utf-8")
    )["payload_sha256"]
    targets = {
        "payload": root / "payloads" / f"{payload_sha}.payload",
        "receipt": root / "worker_output_receipts.jsonl",
        "proposal": root / "frontier_node_proposals.jsonl",
        "operation": root / "operations" / f"{operation_id}.json",
        "finalization": root / "finalizations" / f"{operation_id}.json",
    }
    with targets[target_kind].open("ab") as handle:
        handle.write(b"tamper")

    projection = project_audit_replicate_quarantine(run_dir)

    assert projection["accepted"] is False
    assert projection["receipts"] == []
    assert projection["proposals"] == []
    assert _run_tree_manifest(run_dir) == before


def test_self_consistent_forged_proposal_with_unchanged_payload_is_not_projected(
    tmp_path: Path,
) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    result = ingest_audit_replicate_worker_output(run_dir, envelope)

    _forge_proposal_interpretation(
        run_dir,
        result["operation_id"],
        rewrite_ledgers=True,
        rewrite_finalization=True,
    )
    projection = project_audit_replicate_quarantine(run_dir)

    assert projection["accepted"] is False
    assert projection["receipts"] == []
    assert projection["proposals"] == []
    assert projection["finalized_operation_ids"] == []
    assert "quarantine_operation_proposal_semantic_mismatch" in projection["errors"][0]


def test_incomplete_forged_proposal_with_unchanged_payload_is_not_recovered(
    tmp_path: Path,
) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    interrupted = ingest_audit_replicate_worker_output(
        run_dir,
        envelope,
        _fault_after="payload_fsync",
    )
    root = _quarantine_root_for_run(run_dir)
    operation_paths = list((root / "operations").glob("qop_*.json"))
    assert len(operation_paths) == 1
    operation_id = operation_paths[0].stem

    _forge_proposal_interpretation(
        run_dir,
        operation_id,
        rewrite_ledgers=False,
        rewrite_finalization=False,
    )
    recovery = ingest_audit_replicate_worker_output(run_dir, envelope)
    projection = project_audit_replicate_quarantine(run_dir)

    assert recovery["accepted"] is False
    assert recovery["disposition"] == "quarantine_recovery_required"
    assert not (root / "finalizations" / f"{operation_id}.json").exists()
    assert projection["accepted"] is False
    assert projection["receipts"] == []
    assert projection["proposals"] == []
    assert projection["finalized_operation_ids"] == []
    assert "quarantine_operation_proposal_semantic_mismatch" in projection["errors"][0]


def test_reordered_or_duplicated_receipt_rows_invalidate_projection(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    first_payload = _load_bound_payload(run_dir)
    second_payload = _load_bound_payload(run_dir)
    second_payload["worker_output_id"] = "synthetic.generic.output.second"
    first = _write_payload(tmp_path, "row_first.json", first_payload)
    second = _write_payload(tmp_path, "row_second.json", second_payload)
    ingest_audit_replicate_worker_output(run_dir, first)
    ingest_audit_replicate_worker_output(run_dir, second)
    ledger = _quarantine_root_for_run(run_dir) / "worker_output_receipts.jsonl"
    rows = ledger.read_bytes().splitlines(keepends=True)
    ledger.write_bytes(rows[1] + rows[0] + rows[0])

    projection = project_audit_replicate_quarantine(run_dir)

    assert projection["accepted"] is False
    assert projection["receipts"] == []


def test_hardlinked_payload_and_mode_drift_invalidate_projection(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    result = ingest_audit_replicate_worker_output(run_dir, envelope)
    root = _quarantine_root_for_run(run_dir)
    operation = json.loads(
        (root / "operations" / f"{result['operation_id']}.json").read_text(encoding="utf-8")
    )
    payload = root / "payloads" / f"{operation['payload_sha256']}.payload"
    hardlink = tmp_path / "payload_hardlink"
    os.link(payload, hardlink)

    hardlink_projection = project_audit_replicate_quarantine(run_dir)
    assert hardlink_projection["accepted"] is False
    hardlink.unlink()

    payload.chmod(0o644)
    mode_projection = project_audit_replicate_quarantine(run_dir)
    assert mode_projection["accepted"] is False
    assert mode_projection["receipts"] == []


def test_unexpected_orphan_file_invalidates_projection(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    ingest_audit_replicate_worker_output(run_dir, envelope)
    orphan = _quarantine_root_for_run(run_dir) / "operations" / "unexpected.json"
    orphan.write_text("{}", encoding="utf-8")
    orphan.chmod(0o600)

    projection = project_audit_replicate_quarantine(run_dir)

    assert projection["accepted"] is False
    assert projection["proposals"] == []


@pytest.mark.parametrize("hostile_row", [b'{"x":NaN}\n', b'{"x":' + b"9" * 5000 + b'}\n'])
def test_hostile_numeric_ledger_tamper_returns_blocked_zero_projection(
    tmp_path: Path,
    hostile_row: bytes,
) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    ingest_audit_replicate_worker_output(run_dir, envelope)
    ledger = _quarantine_root_for_run(run_dir) / "worker_output_receipts.jsonl"
    ledger.write_bytes(hostile_row)

    projection = project_audit_replicate_quarantine(run_dir)

    assert projection["accepted"] is False
    assert projection["receipts"] == []
    assert projection["proposals"] == []


def test_run_tree_change_invalidates_existing_quarantine_projection(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    ingest_audit_replicate_worker_output(run_dir, envelope)
    (run_dir / "diagnostics" / "local_change.txt").write_text("changed\n", encoding="utf-8")

    projection = project_audit_replicate_quarantine(run_dir)

    assert projection["accepted"] is False
    assert projection["receipts"] == []
    assert projection["errors"] == ["run_validation_not_accepted"]


def test_cli_quarantine_ingest_and_status(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    environment = {**os.environ, "PYTHONPATH": str(REPO_ROOT / "src")}

    ingest = subprocess.run(
        [
            sys.executable,
            "-m",
            "aipostdoc.cli",
            "audit-replicate",
            "worker-output-quarantine",
            str(run_dir),
            str(envelope),
        ],
        cwd=REPO_ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    status = subprocess.run(
        [
            sys.executable,
            "-m",
            "aipostdoc.cli",
            "audit-replicate",
            "quarantine-status",
            str(run_dir),
        ],
        cwd=REPO_ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )

    assert ingest.returncode == 0, ingest.stderr
    assert json.loads(ingest.stdout)["accepted"] is True
    assert status.returncode == 0, status.stderr
    assert len(json.loads(status.stdout)["proposals"]) == 2


def test_cli_untyped_rejection_returns_nonzero_but_preserves_receipt(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    environment = {**os.environ, "PYTHONPATH": str(REPO_ROOT / "src")}
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "aipostdoc.cli",
            "audit-replicate",
            "worker-output-quarantine",
            str(run_dir),
            str(FIXTURE_ROOT / "untyped_worker_output.txt"),
        ],
        cwd=REPO_ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )

    assert result.returncode == 1
    assert json.loads(result.stdout)["disposition"] == "blocked_untyped_worker_output"
    assert len(project_audit_replicate_quarantine(run_dir)["receipts"]) == 1


def test_cli_has_no_worker_launcher_or_promotion_surface() -> None:
    cli_text = (REPO_ROOT / "src" / "aipostdoc" / "cli.py").read_text(encoding="utf-8")
    forbidden = (
        "launch-worker",
        "call-worker",
        "proposal-promotion",
        "promote-proposal",
        "definition-evolution",
        "scheduler-adoption",
        "stop-adoption",
        "authorization-adoption",
        "final-packet",
    )
    assert all(token not in cli_text for token in forbidden)


@pytest.mark.parametrize(
    "fault_after",
    [
        "bootstrap_root_fsync",
        "bootstrap_directories_fsync",
        "bootstrap_ledgers_fsync",
        "bootstrap_manifest_temp_fsync",
        "bootstrap_before_commit",
        "bootstrap_commit",
    ],
)
def test_interrupted_bootstrap_is_cleanly_recoverable(
    tmp_path: Path,
    fault_after: str,
) -> None:
    run_dir = _generic_run(tmp_path, f"bootstrap_{fault_after}")
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    before = _run_tree_manifest(run_dir)

    interrupted = ingest_audit_replicate_worker_output(
        run_dir,
        envelope,
        _fault_after=fault_after,
    )
    recovered = ingest_audit_replicate_worker_output(run_dir, envelope)
    projection = project_audit_replicate_quarantine(run_dir)

    assert interrupted["accepted"] is False
    assert interrupted["disposition"] == "quarantine_recovery_required"
    assert recovered["accepted"] is True
    assert projection["accepted"] is True
    assert len(projection["receipts"]) == 1
    assert _run_tree_manifest(run_dir) == before


def test_unexpected_partial_bootstrap_entry_blocks_cleanup(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    interrupted = ingest_audit_replicate_worker_output(
        run_dir,
        envelope,
        _fault_after="bootstrap_root_fsync",
    )
    root = _quarantine_root_for_run(run_dir)
    unexpected = root / "unexpected"
    unexpected.write_text("do not delete\n", encoding="utf-8")
    unexpected.chmod(0o600)

    blocked = ingest_audit_replicate_worker_output(run_dir, envelope)

    assert interrupted["accepted"] is False
    assert blocked["accepted"] is False
    assert blocked["disposition"] == "quarantine_recovery_required"
    assert unexpected.read_text(encoding="utf-8") == "do not delete\n"


def test_bootstrap_no_replace_race_preserves_raced_destination(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import aipostdoc.audit_replicate_quarantine as quarantine

    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    original = quarantine._libc_renameat2
    raced_bytes = b"raced destination must remain unchanged"

    def raced_rename(
        olddirfd: int,
        oldpath: bytes,
        newdirfd: int,
        newpath: bytes,
        flags: int,
    ) -> int:
        if oldpath == b"":
            return original(olddirfd, oldpath, newdirfd, newpath, flags)
        fd = os.open(
            newpath.decode("utf-8"),
            os.O_WRONLY | os.O_CREAT | os.O_EXCL,
            0o600,
            dir_fd=newdirfd,
        )
        try:
            os.write(fd, raced_bytes)
            os.fsync(fd)
        finally:
            os.close(fd)
        ctypes.set_errno(errno.EEXIST)
        return -1

    monkeypatch.setattr(quarantine, "_libc_renameat2", raced_rename)
    result = ingest_audit_replicate_worker_output(run_dir, envelope)
    manifest = _quarantine_root_for_run(run_dir) / "quarantine_manifest.json"

    assert result["accepted"] is False
    assert manifest.read_bytes() == raced_bytes
    assert project_audit_replicate_quarantine(run_dir)["receipts"] == []


def _assert_unsafe_zero_write(run_dir: Path, input_path: Path) -> dict:
    result = ingest_audit_replicate_worker_output(run_dir, input_path)
    assert result["disposition"] == "unsafe_input_rejected_no_write"
    assert not _quarantine_root_for_run(run_dir).exists()
    assert not _quarantine_lock_path(run_dir).exists()
    return result


@pytest.mark.parametrize(
    ("name", "content", "expected_code"),
    [
        ("bom.json", b"\xef\xbb\xbf{}", "input_bom_forbidden"),
        ("duplicate.json", b'{"a":1,"a":2}', "input_duplicate_json_key"),
        ("number.json", b'{"a":1}', "input_json_limit_exceeded"),
        ("float.json", b'{"a":1.5}', "input_json_limit_exceeded"),
        ("huge_number.json", b'{"a":' + b"9" * 5000 + b'}', "input_json_limit_exceeded"),
        ("nan.json", b'{"a":NaN}', "input_json_limit_exceeded"),
    ],
)
def test_unsafe_json_forms_reject_before_lock(
    tmp_path: Path,
    name: str,
    content: bytes,
    expected_code: str,
) -> None:
    run_dir = _generic_run(tmp_path)
    path = tmp_path / name
    path.write_bytes(content)

    result = _assert_unsafe_zero_write(run_dir, path)

    assert result["rejection_reasons"] == [expected_code]


def test_json_depth_boundary_accepts_16_and_rejects_17(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)

    def nested(depth: int) -> object:
        value: object = "leaf"
        for _ in range(depth):
            value = [value]
        return value

    at_limit = _write_payload(tmp_path, "depth16.json", nested(16))
    accepted = ingest_audit_replicate_worker_output(run_dir, at_limit)
    assert accepted["disposition"] == "blocked_untyped_worker_output"

    second_run = _generic_run(tmp_path, "depth17_run")
    above = _write_payload(tmp_path, "depth17.json", nested(17))
    rejected = _assert_unsafe_zero_write(second_run, above)
    assert rejected["rejection_reasons"] == ["input_json_limit_exceeded"]


@pytest.mark.parametrize(
    ("name", "payload"),
    [
        ("members257.json", {f"k{index}": "v" for index in range(257)}),
        ("array65.json", ["v"] * 65),
        ("nodes.json", [["v"] * 64 for _ in range(64)] + ["extra"]),
    ],
)
def test_json_member_array_and_node_limits_reject_before_lock(
    tmp_path: Path,
    name: str,
    payload: object,
) -> None:
    run_dir = _generic_run(tmp_path, name.replace(".json", "_run"))
    path = _write_payload(tmp_path, name, payload)

    result = _assert_unsafe_zero_write(run_dir, path)

    assert result["rejection_reasons"] == ["input_json_limit_exceeded"]


def test_proposal_title_reference_and_count_limits_reject_before_lock(tmp_path: Path) -> None:
    cases: list[dict] = []
    run = _generic_run(tmp_path, "limit_template")
    base = _load_bound_payload(run)
    proposal_count = json.loads(json.dumps(base))
    proposal_count["proposals"] = [proposal_count["proposals"][0]] * 33
    cases.append(proposal_count)
    title = json.loads(json.dumps(base))
    title["proposals"][0]["title"] = "é" * 129
    cases.append(title)
    references = json.loads(json.dumps(base))
    references["proposals"][0]["evidence_refs"] = ["/proposals/0/task"] * 17
    cases.append(references)
    reference_bytes = json.loads(json.dumps(base))
    reference_bytes["proposals"][0]["evidence_refs"] = ["/" + "é" * 256]
    cases.append(reference_bytes)

    for index, payload in enumerate(cases):
        run_dir = _generic_run(tmp_path, f"limit_case_{index}")
        payload["run_binding"] = build_worker_output_run_binding(run_dir)
        path = _write_payload(tmp_path, f"limit_case_{index}.json", payload)
        result = _assert_unsafe_zero_write(run_dir, path)
        assert result["rejection_reasons"] == ["input_json_limit_exceeded"]


def test_string_byte_limit_at_4096_is_not_character_limit(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    payload = _load_bound_payload(run_dir)
    payload["proposals"][0]["task"] = "é" * 2048
    at_limit = _write_payload(tmp_path, "string4096.json", payload)
    result = ingest_audit_replicate_worker_output(run_dir, at_limit)
    assert result["accepted"] is True

    above_run = _generic_run(tmp_path, "string4098_run")
    payload["run_binding"] = build_worker_output_run_binding(above_run)
    payload["proposals"][0]["task"] = "é" * 2049
    above = _write_payload(tmp_path, "string4098.json", payload)
    rejected = _assert_unsafe_zero_write(above_run, above)
    assert rejected["rejection_reasons"] == ["input_json_limit_exceeded"]


def test_identifier_boundary_and_invalid_identifier_disposition(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    payload = _load_bound_payload(run_dir)
    payload["worker_output_id"] = "a" + "b" * 127
    at_limit = _write_payload(tmp_path, "identifier128.json", payload)
    assert ingest_audit_replicate_worker_output(run_dir, at_limit)["accepted"] is True

    second_run = _generic_run(tmp_path, "identifier129_run")
    payload["run_binding"] = build_worker_output_run_binding(second_run)
    payload["worker_output_id"] = "a" + "b" * 128
    above = _write_payload(tmp_path, "identifier129.json", payload)
    result = ingest_audit_replicate_worker_output(second_run, above)
    assert result["disposition"] == "blocked_invalid_structured_envelope"
    assert "worker_output_id_invalid" in result["rejection_reasons"]


def test_exact_projected_capacity_rejects_before_bootstrap(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import aipostdoc.audit_replicate_quarantine as quarantine

    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    monkeypatch.setattr(quarantine, "MAXIMUM_QUARANTINE_BYTES", 1)

    result = ingest_audit_replicate_worker_output(run_dir, envelope)

    assert result["disposition"] == "quarantine_capacity_rejected_no_write"
    assert result["rejection_reasons"] == ["quarantine_capacity_exceeded"]
    assert not _quarantine_root_for_run(run_dir).exists()


def test_capacity_constant_matches_reviewed_one_gibibyte() -> None:
    assert MAXIMUM_QUARANTINE_BYTES == 1_073_741_824


def test_independently_measured_below_at_above_logical_byte_cap(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import aipostdoc.audit_replicate_quarantine as quarantine

    baseline_run = _generic_run(tmp_path, "capbase")
    baseline_envelope = _bound_envelope(
        baseline_run,
        tmp_path,
        "generic_valid_envelope.json",
    )
    baseline = ingest_audit_replicate_worker_output(baseline_run, baseline_envelope)
    assert baseline["accepted"] is True
    baseline_root = _quarantine_root_for_run(baseline_run)
    measured_size = sum(
        path.stat().st_size
        for path in baseline_root.rglob("*")
        if path.is_file() and not path.is_symlink()
    )

    for suffix, cap, expected in (
        ("belowx", measured_size + 1, True),
        ("atcapxx", measured_size, True),
        ("abovexx", measured_size - 1, False),
    ):
        run_dir = _generic_run(tmp_path, suffix)
        envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
        monkeypatch.setattr(quarantine, "MAXIMUM_QUARANTINE_BYTES", cap)
        result = ingest_audit_replicate_worker_output(run_dir, envelope)
        assert result["accepted"] is expected, (suffix, cap, measured_size, result)
        if not expected:
            assert result["disposition"] == "quarantine_capacity_rejected_no_write"
            assert not _quarantine_root_for_run(run_dir).exists()


def test_operation_count_cap_rejects_second_operation_without_history_delta(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import aipostdoc.audit_replicate_quarantine as quarantine

    run_dir = _generic_run(tmp_path)
    first_payload = _load_bound_payload(run_dir)
    second_payload = _load_bound_payload(run_dir)
    second_payload["worker_output_id"] = "synthetic.generic.output.second"
    first = _write_payload(tmp_path, "count_first.json", first_payload)
    second = _write_payload(tmp_path, "count_second.json", second_payload)
    assert ingest_audit_replicate_worker_output(run_dir, first)["accepted"] is True
    before = project_audit_replicate_quarantine(run_dir)
    monkeypatch.setattr(quarantine, "MAXIMUM_FINALIZED_OPERATIONS", 1)

    result = ingest_audit_replicate_worker_output(run_dir, second)
    after = project_audit_replicate_quarantine(run_dir)

    assert result["disposition"] == "quarantine_capacity_rejected_no_write"
    assert after == before


def test_zero_deadline_frontier_lock_contention_returns_no_write(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import aipostdoc.audit_replicate as controller
    import aipostdoc.audit_replicate_quarantine as quarantine

    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    acquired = threading.Event()
    release = threading.Event()

    def hold_lock() -> None:
        with controller._frontier_mutation_lock(run_dir):
            acquired.set()
            release.wait(timeout=5)

    thread = threading.Thread(target=hold_lock)
    thread.start()
    assert acquired.wait(timeout=5)
    monkeypatch.setattr(quarantine, "LOCK_WAIT_SECONDS", 0.0)
    try:
        result = ingest_audit_replicate_worker_output(run_dir, envelope)
    finally:
        release.set()
        thread.join(timeout=5)

    assert result["disposition"] == "quarantine_lock_timeout_no_write"
    assert not _quarantine_root_for_run(run_dir).exists()
    assert not _quarantine_lock_path(run_dir).exists()


def test_disk_full_before_operation_write_leaves_history_unchanged(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import aipostdoc.audit_replicate_quarantine as quarantine

    run_dir = _generic_run(tmp_path)
    first_payload = _load_bound_payload(run_dir)
    second_payload = _load_bound_payload(run_dir)
    second_payload["worker_output_id"] = "synthetic.generic.output.second"
    first = _write_payload(tmp_path, "disk_first.json", first_payload)
    second = _write_payload(tmp_path, "disk_second.json", second_payload)
    assert ingest_audit_replicate_worker_output(run_dir, first)["accepted"] is True
    before_projection = project_audit_replicate_quarantine(run_dir)
    before_run = _run_tree_manifest(run_dir)
    original = quarantine._QuarantineCapability.write_once

    def fail_operation(
        self: object,
        directory: str,
        name: str,
        payload: bytes,
        *,
        idempotent: bool = False,
    ) -> bool:
        if directory == "operations":
            raise OSError(errno.ENOSPC, "synthetic disk full")
        return original(self, directory, name, payload, idempotent=idempotent)

    monkeypatch.setattr(quarantine._QuarantineCapability, "write_once", fail_operation)
    result = ingest_audit_replicate_worker_output(run_dir, second)

    assert result["disposition"] == "quarantine_recovery_required"
    assert project_audit_replicate_quarantine(run_dir) == before_projection
    assert _run_tree_manifest(run_dir) == before_run


def test_recovery_attempts_once_per_invocation(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    ingest_audit_replicate_worker_output(run_dir, envelope, _fault_after="operation_fsync")

    failed_recovery = ingest_audit_replicate_worker_output(
        run_dir,
        envelope,
        _fault_after="payload_fsync",
    )
    blocked_projection = project_audit_replicate_quarantine(run_dir)
    recovered = ingest_audit_replicate_worker_output(run_dir, envelope)

    assert failed_recovery["disposition"] == "quarantine_recovery_required"
    assert blocked_projection["accepted"] is False
    assert recovered["recovered"] is True


def test_per_row_proposal_interruption_recovers_remaining_rows(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")

    interrupted = ingest_audit_replicate_worker_output(
        run_dir,
        envelope,
        _fault_after="proposal_row_0_fsync",
    )
    recovered = ingest_audit_replicate_worker_output(run_dir, envelope)
    projection = project_audit_replicate_quarantine(run_dir)

    assert interrupted["disposition"] == "quarantine_recovery_required"
    assert recovered["recovered"] is True
    assert len(projection["proposals"]) == 2


def test_raw_v38_run_is_not_migrated_or_quarantined(tmp_path: Path) -> None:
    fixture_root = REPO_ROOT / "tests" / "fixtures" / "audit_replicate_v38_golden"
    run_dir = tmp_path / "legacy_v38"
    shutil.copytree(fixture_root / "run", run_dir)
    input_file = FIXTURE_ROOT / "untyped_worker_output.txt"
    before = _run_tree_manifest(run_dir)

    result = ingest_audit_replicate_worker_output(run_dir, input_file)

    assert result["accepted"] is False
    assert result["disposition"] == "quarantine_recovery_required"
    assert not _quarantine_root_for_run(run_dir).exists()
    assert _run_tree_manifest(run_dir) == before


def test_coherent_local_tail_rollback_is_not_distinguishable_without_external_head(
    tmp_path: Path,
) -> None:
    run_dir = _generic_run(tmp_path)
    first_payload = _load_bound_payload(run_dir)
    second_payload = _load_bound_payload(run_dir)
    second_payload["worker_output_id"] = "synthetic.generic.output.second"
    first = _write_payload(tmp_path, "rollback_first.json", first_payload)
    second = _write_payload(tmp_path, "rollback_second.json", second_payload)
    ingest_audit_replicate_worker_output(run_dir, first)
    root = _quarantine_root_for_run(run_dir)
    one_operation_history = tmp_path / "one_operation_history"
    shutil.copytree(root, one_operation_history)
    ingest_audit_replicate_worker_output(run_dir, second)
    two_operation_history = tmp_path / "two_operation_history"
    shutil.copytree(root, two_operation_history)
    full_projection = project_audit_replicate_quarantine(run_dir)

    shutil.rmtree(root)
    shutil.copytree(one_operation_history, root)
    rolled_back_projection = project_audit_replicate_quarantine(run_dir)

    assert full_projection["accepted"] is True
    assert len(full_projection["receipts"]) == 2
    assert rolled_back_projection["accepted"] is True
    assert len(rolled_back_projection["receipts"]) == 1
    assert (
        rolled_back_projection["coherent_local_history_rewrite_detection"]
        == "not_claimed_without_external_head"
    )
    assert two_operation_history.is_dir()


def test_exact_object_array_and_node_limits_are_accepted(tmp_path: Path) -> None:
    object_run = _generic_run(tmp_path, "object_limit")
    object_input = _write_payload(
        tmp_path,
        "object256.json",
        {f"k{index}": "v" for index in range(256)},
    )
    object_result = ingest_audit_replicate_worker_output(object_run, object_input)
    assert object_result["disposition"] == "blocked_invalid_structured_envelope"

    array_run = _generic_run(tmp_path, "array_limit")
    array_input = _write_payload(tmp_path, "array64.json", ["v"] * 64)
    array_result = ingest_audit_replicate_worker_output(array_run, array_input)
    assert array_result["disposition"] == "blocked_untyped_worker_output"

    node_run = _generic_run(tmp_path, "node_limit")
    node4096 = [["v"] * (62 if index == 0 else 63) for index in range(64)]
    node_input = _write_payload(tmp_path, "node4096.json", node4096)
    node_result = ingest_audit_replicate_worker_output(node_run, node_input)
    assert node_result["disposition"] == "blocked_untyped_worker_output"


def test_exact_input_byte_cap_is_accepted_and_cap_plus_one_rejected(tmp_path: Path) -> None:
    at_run = _generic_run(tmp_path, "input_at_cap")
    at_path = tmp_path / "input_at_cap.txt"
    at_path.write_bytes(b"x" * 1_048_576)
    at_result = ingest_audit_replicate_worker_output(at_run, at_path)
    assert at_result["disposition"] == "blocked_untyped_worker_output"

    above_run = _generic_run(tmp_path, "input_above_cap")
    above_path = tmp_path / "input_above_cap.txt"
    above_path.write_bytes(b"x" * 1_048_577)
    above_result = _assert_unsafe_zero_write(above_run, above_path)
    assert above_result["rejection_reasons"] == ["input_too_large"]


def test_exact_title_and_reference_byte_checks() -> None:
    from aipostdoc.audit_replicate_quarantine import (
        _json_pointer_resolves,
        _nonempty_string,
    )

    assert _nonempty_string("é" * 128, maximum_bytes=256)
    assert not _nonempty_string("é" * 129, maximum_bytes=256)
    key = "k" * 511
    document = {key: "value"}
    assert _json_pointer_resolves(document, "/" + key)
    assert not _json_pointer_resolves({"k" * 512: "value"}, "/" + "k" * 512)


def test_created_modes_ignore_process_umask(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    previous_umask = os.umask(0)
    try:
        result = ingest_audit_replicate_worker_output(run_dir, envelope)
    finally:
        os.umask(previous_umask)
    root = _quarantine_root_for_run(run_dir)
    operation_id = result["operation_id"]

    assert stat_mode(root) == 0o700
    assert stat_mode(_quarantine_lock_path(run_dir)) == 0o600
    for dirname in ("payloads", "operations", "finalizations"):
        assert stat_mode(root / dirname) == 0o700
    for path in (
        root / "quarantine_manifest.json",
        root / "worker_output_receipts.jsonl",
        root / "frontier_node_proposals.jsonl",
        root / "operations" / f"{operation_id}.json",
        root / "finalizations" / f"{operation_id}.json",
    ):
        assert stat_mode(path) == 0o600


def stat_mode(path: Path) -> int:
    return path.stat().st_mode & 0o777


def test_records_contain_no_timestamp_fields(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    ingest_audit_replicate_worker_output(run_dir, envelope)
    root = _quarantine_root_for_run(run_dir)

    def keys(value: object) -> set[str]:
        if isinstance(value, dict):
            return set(value) | set().union(*(keys(item) for item in value.values()))
        if isinstance(value, list):
            return set().union(*(keys(item) for item in value), set())
        return set()

    for path in root.rglob("*"):
        if not path.is_file() or path.suffix == ".payload":
            continue
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        assert all("timestamp" not in key.lower() for row in rows for key in keys(row))


@pytest.mark.parametrize("profile", ["generic", "bgs"])
def test_all_authority_probes_are_identical_before_and_after_ingestion(
    tmp_path: Path,
    profile: str,
) -> None:
    run_dir = _generic_run(tmp_path) if profile == "generic" else _bgs_run(tmp_path)
    fixture = "generic_valid_envelope.json" if profile == "generic" else "bgs_valid_envelope.json"
    envelope = _bound_envelope(run_dir, tmp_path, fixture)
    before_outputs, before_hash = _authority_outputs(run_dir)

    result = ingest_audit_replicate_worker_output(run_dir, envelope)
    after_outputs, after_hash = _authority_outputs(run_dir)

    assert result["accepted"] is True
    assert after_outputs == before_outputs
    assert after_hash == before_hash


def test_dynamic_attempted_write_trace_is_sibling_only(tmp_path: Path) -> None:
    run_dir = _generic_run(tmp_path)
    envelope = _bound_envelope(run_dir, tmp_path, "generic_valid_envelope.json")
    result = ingest_audit_replicate_worker_output(run_dir, envelope)

    assert result["accepted"] is True
    assert result["attempted_quarantine_targets"]
    assert all(not target.startswith("/") and ".." not in target.split("/") for target in result["attempted_quarantine_targets"])
    assert all(str(run_dir) not in target for target in result["attempted_quarantine_targets"])


def test_quarantine_module_raw_mutation_surface_is_capability_confined() -> None:
    source_path = REPO_ROOT / "src" / "aipostdoc" / "audit_replicate_quarantine.py"
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    parent_map = {
        child: parent
        for parent in ast.walk(tree)
        for child in ast.iter_child_nodes(parent)
    }
    mutation_methods = {
        "fchmod",
        "fsync",
        "mkdir",
        "rmdir",
        "unlink",
        "write",
    }
    raw_mutations: set[tuple[str, str | None, str]] = set()
    for call in (node for node in ast.walk(tree) if isinstance(node, ast.Call)):
        if not isinstance(call.func, ast.Attribute) or call.func.attr not in mutation_methods:
            continue
        current: ast.AST | None = call
        function_name: str | None = None
        class_name: str | None = None
        while current in parent_map:
            current = parent_map[current]
            if function_name is None and isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef)):
                function_name = current.name
            if isinstance(current, ast.ClassDef):
                class_name = current.name
                break
        raw_mutations.add((function_name or "<module>", class_name, ast.unparse(call.func)))

    assert raw_mutations
    assert all(
        class_name == "_QuarantineCapability"
        or function_name == "_quarantine_lock"
        for function_name, class_name, _ in raw_mutations
    )


def test_quarantine_module_has_no_path_write_helpers_or_unrestricted_open() -> None:
    source = (REPO_ROOT / "src" / "aipostdoc" / "audit_replicate_quarantine.py").read_text(
        encoding="utf-8"
    )
    tree = ast.parse(source)
    forbidden_calls = []
    for call in (node for node in ast.walk(tree) if isinstance(node, ast.Call)):
        name = ast.unparse(call.func)
        if name in {"open", "Path.write_text", "Path.write_bytes", "shutil.rmtree"}:
            forbidden_calls.append(name)
        if isinstance(call.func, ast.Attribute) and call.func.attr in {"write_text", "write_bytes", "replace", "rename"}:
            forbidden_calls.append(name)
    assert forbidden_calls == []


@pytest.mark.parametrize(
    ("writer_class", "profile", "private_name", "public_name"),
    [
        (
            "initialization",
            "generic",
            "_initialize_generic_audit_replicate_run_locked",
            "initialize_audit_replicate_run",
        ),
        (
            "legacy_refresh",
            "bgs",
            "_write_state_machine_locked",
            "write_state_machine",
        ),
        (
            "close",
            "generic",
            "_close_audit_replicate_frontier_node_locked",
            "close_audit_replicate_frontier_node",
        ),
        (
            "migration",
            "bgs",
            "_migrate_audit_replicate_frontier_v39_locked",
            "migrate_audit_replicate_frontier_v39",
        ),
        (
            "scheduler",
            "generic",
            "_run_audit_replicate_scheduler_once_locked",
            "run_audit_replicate_scheduler_once",
        ),
        (
            "stop",
            "generic",
            "_check_audit_replicate_stop_locked",
            "check_audit_replicate_stop",
        ),
    ],
)
@pytest.mark.parametrize("quarantine_surface", ["ingest", "projection"])
def test_every_bound_writer_class_serializes_quarantine_surfaces(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    writer_class: str,
    profile: str,
    private_name: str,
    public_name: str,
    quarantine_surface: str,
) -> None:
    import aipostdoc.audit_replicate as controller
    import aipostdoc.audit_replicate_quarantine as quarantine

    run_dir = _generic_run(tmp_path) if profile == "generic" else _bgs_run(tmp_path)
    fixture = "generic_valid_envelope.json" if profile == "generic" else "bgs_valid_envelope.json"
    envelope = _bound_envelope(run_dir, tmp_path, fixture)
    if quarantine_surface == "projection":
        assert ingest_audit_replicate_worker_output(run_dir, envelope)["accepted"] is True

    original_private = getattr(controller, private_name)
    writer_holds_lock = threading.Event()
    release_writer = threading.Event()
    quarantine_got_lock = threading.Event()

    def delayed_private(*args: object, **kwargs: object) -> object:
        writer_holds_lock.set()
        assert release_writer.wait(timeout=5)
        return original_private(*args, **kwargs)

    monkeypatch.setattr(controller, private_name, delayed_private)
    original_freeze = quarantine._freeze_run

    def observed_freeze(path: Path) -> object:
        quarantine_got_lock.set()
        return original_freeze(path)

    monkeypatch.setattr(quarantine, "_freeze_run", observed_freeze)

    def invoke_writer() -> object:
        if writer_class == "initialization":
            return getattr(controller, public_name)(
                run_dir,
                profile_id="generic_paper_v1",
                paper_id="paper.generic_run",
                paper_title="Synthetic generic_run",
            )
        if writer_class == "close":
            return getattr(controller, public_name)(
                run_dir,
                node_id="generic_intake_scope_evidence",
                evidence_manifest="diagnostics/missing.json",
            )
        if writer_class == "scheduler":
            return getattr(controller, public_name)(run_dir, mode="continue_once")
        if writer_class == "stop":
            return getattr(controller, public_name)(
                run_dir,
                endpoint_status="endpoint_open",
                safe_frontier_status="safe_frontier_open",
                senior_pi_boundary_status="no_senior_PI_boundary",
                budget_frontier_status="budget_frontier_not_reached",
                next_safe_node_or_true_blocker="generic_intake_scope_evidence",
            )
        return getattr(controller, public_name)(run_dir)

    with ThreadPoolExecutor(max_workers=2) as executor:
        writer_future = executor.submit(invoke_writer)
        assert writer_holds_lock.wait(timeout=5)
        if quarantine_surface == "ingest":
            quarantine_future = executor.submit(
                ingest_audit_replicate_worker_output,
                run_dir,
                envelope,
            )
        else:
            quarantine_future = executor.submit(project_audit_replicate_quarantine, run_dir)
        assert not quarantine_got_lock.wait(timeout=0.1)
        release_writer.set()
        writer_future.result(timeout=10)
        quarantine_future.result(timeout=10)
    assert quarantine_got_lock.is_set()


def test_os_open_write_capability_is_closed_by_function_and_class() -> None:
    source_path = REPO_ROOT / "src" / "aipostdoc" / "audit_replicate_quarantine.py"
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    parent_map = {
        child: parent
        for parent in ast.walk(tree)
        for child in ast.iter_child_nodes(parent)
    }
    for call in (node for node in ast.walk(tree) if isinstance(node, ast.Call)):
        if ast.unparse(call.func) != "os.open":
            continue
        current: ast.AST | None = call
        function_name: str | None = None
        class_name: str | None = None
        while current in parent_map:
            current = parent_map[current]
            if function_name is None and isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef)):
                function_name = current.name
            if isinstance(current, ast.ClassDef):
                class_name = current.name
                break
        flag_text = ast.unparse(call.args[1]) if len(call.args) > 1 else ""
        writes = any(token in flag_text for token in ("O_WRONLY", "O_RDWR", "O_CREAT"))
        if writes:
            assert class_name == "_QuarantineCapability" or function_name == "_quarantine_lock"
        else:
            assert class_name == "_QuarantineCapability" or function_name in {
                "_safe_input_screen",
                "_regular_file_bytes",
                "_quarantine_lock",
            }
