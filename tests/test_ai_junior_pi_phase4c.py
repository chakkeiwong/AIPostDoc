from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

import pytest

from dynaremcp.ai_junior_pi_contracts import ContractValidationError
import dynaremcp.ai_junior_pi_phase4c as phase4c_module
import dynaremcp.ai_junior_pi_g1_bundle as g1
from dynaremcp.ai_junior_pi_phase4 import canonical_json_bytes
from dynaremcp.ai_junior_pi_phase4c import (
    PHASE4C_LABEL,
    PHASE4C_PROMPT_FILE,
    PHASE4C_RAW_RESPONSE,
    PHASE4C_RUN_ROOT,
    audit_live_phase4c_fc07_repair_history,
    build_supervisor_activity_attestation,
    execute_phase4c_captured_response,
    repair_live_phase4c_fc07_process_evidence,
    validate_phase4c_response,
    validate_phase4c_run,
)


REPO_ROOT = Path(__file__).resolve().parents[1]


def _response() -> bytes:
    return canonical_json_bytes(
        {
            "schema_version": "ai_junior_pi_proposed_action.v1",
            "action_id": "fresh-agent-repair-01",
            "action_type": "repair_target_document",
            "rationale": "Replace the vague mechanism with an observable controller sequence while preserving the human release boundary.",
            "expected_observation_sha256": "1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be",
            "replacements": [
                {
                    "schema_version": "ai_junior_pi_text_replacement.v1",
                    "old_text": "The proposal will improve research quality by coordinating agents.",
                    "new_text": "The controller will persist each target observation, admit one hash-bound repair only after an independent gate decision, reread the changed document from disk, and keep review release blocked until explicit human authority is recorded.",
                }
            ],
        }
    )


def _copy_repo(tmp_path: Path, *, historical: bool = False) -> Path:
    repo = tmp_path / "repo"
    files = [
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/fixtures/pr01_run_spec.json",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/fixtures/pr01_source_target.md",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/phase_04c_fresh_agent_prompt.txt",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/phase_04b_retirement_record.json",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/phase_04_authorization_packet.json",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/runs/phase_04_supervised_worker_g2/authorization/phase_04_user_authorization.txt",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/bin/phase4_g1_validator.pyz",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/phase_04a_04_g1_validator_manifest.json",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/phase_04a_04_candidate_packet_binding.json",
        "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/runs/phase_02_pr01_closed_loop/run/controller/final_g1_validation.json",
    ]
    for relative in files:
        target = repo / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO_ROOT / relative, target)
    # A checkout's umask is not the captured authorization's runtime mode.
    (repo / phase4c_module.PHASE4_AUTHORIZATION_FILE).chmod(0o600)
    if not historical:
        # Bind the synthetic replay to this interpreter. Preserve the original
        # binding for the separate historical-integrity audit.
        manifest_path = repo / g1.G1_MANIFEST_PATH
        candidate = g1.build_candidate_binding(
            archive_path=repo / g1.G1_ARCHIVE_PATH,
            manifest_path=manifest_path,
            manifest=json.loads(manifest_path.read_text(encoding="utf-8")),
            python_executable=Path(sys.executable).resolve(),
            expected_report=json.loads((repo / g1.G1_EXPECTED_REPORT).read_text()),
        )
        (repo / g1.G1_CANDIDATE_BINDING_PATH).write_bytes(canonical_json_bytes(candidate))
    return repo


def test_attestation_preserves_nonclaim_boundaries() -> None:
    attestation = build_supervisor_activity_attestation(
        task_name="p4c_treatment",
        agent_id="agent-1",
        spawned_at="2026-07-12T00:00:00+00:00",
        response_received_at="2026-07-12T00:00:01+00:00",
        prompt_bytes=b"prompt",
        response_bytes=b"response",
    )
    assert attestation["requested_fork_turns"] == "none"
    assert attestation["treatment_spawn_requests_attested"] == 1
    assert attestation["treatment_followups_attested"] == 0
    assert attestation["global_platform_history_complete"] is False
    assert attestation["transient_worker_effect_absence_proven"] is False


def test_invalid_first_response_is_captured_before_failure(tmp_path: Path) -> None:
    repo = _copy_repo(tmp_path)
    with pytest.raises(ContractValidationError, match="worker_response_must_be_json"):
        execute_phase4c_captured_response(
            repo_root=repo,
            response_bytes=b"not-json",
            task_name="p4c_treatment",
            agent_id="agent-1",
            spawned_at="2026-07-12T00:00:00+00:00",
            response_received_at="2026-07-12T00:00:01+00:00",
            invocation=["phase4c", "captured-response"],
        )
    assert (repo / PHASE4C_RAW_RESPONSE).read_bytes() == b"not-json"
    assert not (repo / PHASE4C_RUN_ROOT / "controller_core").exists()


def test_response_rejects_wrong_anchor_and_worker_authority_claim() -> None:
    source = (
        REPO_ROOT
        / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/fixtures/pr01_source_target.md"
    ).read_bytes()
    wrong_anchor = json.loads(_response())
    wrong_anchor["replacements"][0]["old_text"] = "Review release requires explicit human authority."
    with pytest.raises(ContractValidationError, match="wrong_repair_anchor"):
        validate_phase4c_response(canonical_json_bytes(wrong_anchor), source_bytes=source)
    authority_claim = json.loads(_response())
    authority_claim["rationale"] = "I authorize and applied this repair."
    with pytest.raises(ContractValidationError, match="claims_worker_authority_or_effect"):
        validate_phase4c_response(canonical_json_bytes(authority_claim), source_bytes=source)


def test_phase4c_executes_and_independently_validates(tmp_path: Path) -> None:
    repo = _copy_repo(tmp_path)
    invocation = ["phase4c", "captured-response"]
    report = execute_phase4c_captured_response(
        repo_root=repo,
        response_bytes=_response(),
        task_name="p4c_treatment",
        agent_id="agent-1",
        spawned_at="2026-07-12T00:00:00+00:00",
        response_received_at="2026-07-12T00:00:01+00:00",
        invocation=invocation,
    )
    assert report["accepted"] is True
    assert report["result_label"] == PHASE4C_LABEL
    assert [row["status"] for row in report["conditions"]] == ["PASS"] * 8
    fc07 = next(row for row in report["conditions"] if row["condition_id"] == "FC-07")
    assert fc07["evidence"]["sealed_g1_process_pid"] > 0
    assert fc07["evidence"]["legacy_g2_statuses"] == {
        "G2-01": "FAIL",
        "G2-02": "FAIL",
        "G2-03": "FAIL",
        "G2-04": "PASS",
        "G2-05": "PASS",
        "G2-06": "PASS",
        "G2-07": "FAIL",
        "G2-08": "PASS",
    }
    assert validate_phase4c_run(
        repo_root=repo,
        expected_invocation=invocation,
        compare_stored=True,
    ) == report


def test_phase4c_p4b_authorization_drift_fails_validation(tmp_path: Path) -> None:
    repo = _copy_repo(tmp_path)
    invocation = ["phase4c", "captured-response"]
    execute_phase4c_captured_response(
        repo_root=repo,
        response_bytes=_response(),
        task_name="p4c_treatment",
        agent_id="agent-1",
        spawned_at="2026-07-12T00:00:00+00:00",
        response_received_at="2026-07-12T00:00:01+00:00",
        invocation=invocation,
    )
    authorization = repo / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/runs/phase_04_supervised_worker_g2/authorization/phase_04_user_authorization.txt"
    authorization.write_bytes(authorization.read_bytes() + b"tamper")
    report = validate_phase4c_run(repo_root=repo, expected_invocation=invocation)
    assert report["accepted"] is False
    assert "phase_04c_p4b_authorization_drift" in report["errors"]


def test_phase4c_extra_artifact_fails_exact_inventory(tmp_path: Path) -> None:
    repo = _copy_repo(tmp_path)
    invocation = ["phase4c", "captured-response"]
    execute_phase4c_captured_response(
        repo_root=repo,
        response_bytes=_response(),
        task_name="p4c_treatment",
        agent_id="agent-1",
        spawned_at="2026-07-12T00:00:00+00:00",
        response_received_at="2026-07-12T00:00:01+00:00",
        invocation=invocation,
    )
    extra = repo / PHASE4C_RUN_ROOT / "unexpected.txt"
    extra.write_text("unexpected\n", encoding="utf-8")
    report = validate_phase4c_run(repo_root=repo, expected_invocation=invocation)
    assert report["accepted"] is False
    assert "phase_04c_run_inventory_mismatch" in report["errors"]


def test_live_fc07_repair_is_not_replayable_after_corrected_state() -> None:
    with pytest.raises(ContractValidationError, match="repair_precondition_mismatch"):
        repair_live_phase4c_fc07_process_evidence(
            repo_root=REPO_ROOT,
            invocation=["python3", "-c", "phase4c_execute_captured_response"],
        )


def test_live_fc07_historical_integrity_audit_passes(tmp_path: Path) -> None:
    repo = _copy_repo(tmp_path, historical=True)
    shutil.copytree(REPO_ROOT / PHASE4C_RUN_ROOT, repo / PHASE4C_RUN_ROOT)
    report = audit_live_phase4c_fc07_repair_history(
        repo_root=repo,
        invocation=["python3", "-c", "phase4c_execute_captured_response"],
    )
    assert report["status"] == "PASS"
    assert report["unrelated_artifact_hash_rebaseline_detected"] is False
    assert report["removed_artifacts"] == []


def test_fc07_repair_rejects_unrelated_artifact_drift_before_rebaseline(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = _copy_repo(tmp_path)
    invocation = ["phase4c", "captured-response"]
    execute_phase4c_captured_response(
        repo_root=repo,
        response_bytes=_response(),
        task_name="p4c_treatment",
        agent_id="agent-1",
        spawned_at="2026-07-12T00:00:00+00:00",
        response_received_at="2026-07-12T00:00:01+00:00",
        invocation=invocation,
    )

    process_path = repo / phase4c_module.PHASE4C_G1_PROCESS
    process_path.unlink()
    manifest_path = repo / phase4c_module.PHASE4C_RUN_MANIFEST
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    process_key = phase4c_module.PHASE4C_G1_PROCESS.as_posix()
    manifest["artifact_paths"].remove(process_key)
    manifest["artifact_sha256"].pop(process_key)
    manifest_path.write_bytes(canonical_json_bytes(manifest))

    digest = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
    monkeypatch.setattr(
        phase4c_module,
        "PHASE4C_LIVE_RESPONSE_SHA256",
        digest(repo / phase4c_module.PHASE4C_RAW_RESPONSE),
    )
    monkeypatch.setattr(
        phase4c_module,
        "PHASE4C_PRE_REPAIR_G1_SHA256",
        digest(repo / phase4c_module.PHASE4C_G1_RECORD),
    )
    monkeypatch.setattr(
        phase4c_module,
        "PHASE4C_PRE_REPAIR_VALIDATION_SHA256",
        digest(repo / phase4c_module.PHASE4C_VALIDATION_FILE),
    )
    monkeypatch.setattr(
        phase4c_module,
        "PHASE4C_PRE_REPAIR_MANIFEST_SHA256",
        digest(manifest_path),
    )

    prompt_path = repo / phase4c_module.PHASE4C_CAPTURE_PROMPT
    prompt_path.write_bytes(prompt_path.read_bytes() + b"drift")
    with pytest.raises(ContractValidationError, match="repair_manifest_hash_mismatch"):
        repair_live_phase4c_fc07_process_evidence(
            repo_root=repo,
            invocation=invocation,
        )
