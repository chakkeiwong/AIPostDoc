from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Mapping

import pytest

from aipostdoc.ai_junior_pi_contracts import ContractValidationError
from aipostdoc.ai_junior_pi_runtime import CanonicalRuntime, InjectedCrash


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


class DevelopmentProposalWorker:
    adapter_id = "development-proposal-worker.v1"
    model_runtime = "deterministic_test_adapter/no_model"
    live_worker = False
    disclosure_boundary = "local_test_bytes_only"
    cost_boundary = "no_cost_no_api"

    def __init__(self) -> None:
        self.calls: list[str] = []

    def propose(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        self.calls.append(str(request["attempt_id"]))
        observation = request["observation"]
        if request["transition_sequence"] == 1:
            return {
                "schema_version": "ai_junior_pi_proposed_action.v1",
                "action_id": "proposal-repair-01",
                "action_type": "repair_target_document",
                "rationale": "Replace the bounded unsupported readiness claim in the target.",
                "expected_observation_sha256": observation["sha256"],
                "replacements": [
                    {
                        "schema_version": "ai_junior_pi_text_replacement.v1",
                        "old_text": "This proposal is ready for review without evidence.",
                        "new_text": (
                            "This proposal remains developmental; internal review requires "
                            "the recorded evidence and a PI release decision."
                        ),
                    }
                ],
            }
        return {
            "schema_version": "ai_junior_pi_proposed_action.v1",
            "action_id": "proposal-review-release-01",
            "action_type": "prepare_review_packet",
            "rationale": "Request the protected internal-review release after the repair.",
            "expected_observation_sha256": observation["sha256"],
            "replacements": [],
        }


def _source(tmp_path: Path, name: str = "proposal.md") -> tuple[Path, bytes]:
    path = tmp_path / name
    content = (
        b"# Proposal\n\n"
        b"This proposal is ready for review without evidence.\n"
    )
    path.write_bytes(content)
    return path, content


def _start_kwargs(
    tmp_path: Path,
    worker: DevelopmentProposalWorker,
    *,
    capabilities: set[str] | None = None,
) -> dict[str, Any]:
    source, _ = _source(tmp_path)
    return {
        "run_root": tmp_path / "epoch-01-run",
        "source_path": source,
        "instruction": "Repair this proposal and tell me when it is ready for internal review.",
        "lane": "proposal_development",
        "worker": worker,
        "capabilities": capabilities
        if capabilities is not None
        else {"local_read", "local_target_repair", "worker_dispatch"},
        "attempt_budget": 2,
    }


def test_dev_pp_e2e_01_canonical_physical_runtime_resumes_without_duplicate_work(
    tmp_path: Path,
) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)
    source = kwargs["source_path"]
    source_bytes = source.read_bytes()
    run_root = kwargs["run_root"]

    with pytest.raises(InjectedCrash, match="after_effect_applied_before_outcome_commit"):
        CanonicalRuntime.start(
            **kwargs,
            crash_point="after_effect_applied_before_outcome_commit",
        )

    assert worker.calls == ["ATT-0001"]
    state_after_crash = json.loads(
        (run_root / "controller/state.json").read_text(encoding="utf-8")
    )
    assert state_after_crash["cursor"] == "effect_intent_committed"
    assert state_after_crash["pending_effect"]["status"] == "intent_committed"
    changed_bytes = (run_root / "workspace/target.md").read_bytes()
    assert _sha256(changed_bytes) == state_after_crash["pending_effect"]["expected_after_sha256"]

    runtime = CanonicalRuntime.open(run_root)
    result = runtime.resume(worker=worker)
    status = runtime.status()
    validation = runtime.validate()
    packet = runtime.packet()

    assert result["status"] == "awaiting_human_decision"
    assert worker.calls == ["ATT-0001", "ATT-0002"]
    assert status["cursor"] == "awaiting_human_decision"
    assert status["initial_target_sha256"] != status["current_target_sha256"]
    assert status["current_target_sha256"] == _sha256(
        (run_root / "workspace/target.md").read_bytes()
    )
    assert source.read_bytes() == source_bytes
    assert "remains developmental" in (
        run_root / "workspace/target.md"
    ).read_text(encoding="utf-8")
    assert "ready for review without evidence" not in (
        run_root / "workspace/target.md"
    ).read_text(encoding="utf-8")

    assert [row["attempt_id"] for row in status["dispatch_attempts"]] == [
        "ATT-0001",
        "ATT-0002",
    ]
    assert [row["status"] for row in status["dispatch_attempts"]] == [
        "response_committed",
        "response_committed",
    ]
    assert status["adapter"]["evidence_class"] == (
        "recorded_test_adapter_not_live_worker_evidence"
    )
    assert {row["capability"] for row in status["capability_leases"]} == {
        "local_read",
        "local_target_repair",
        "worker_dispatch",
    }
    assert len(status["effect_outcomes"]) == 2
    assert status["effect_outcomes"][0]["status"] == "committed"
    assert status["effect_outcomes"][0]["recovered_after_crash"] is True
    assert status["effect_outcomes"][1]["status"] == "blocked"
    assert [row["decision"]["verdict"] for row in status["transitions"]] == [
        "ALLOW",
        "BLOCK",
    ]
    assert status["transitions"][0]["post_observation"]["observed_from_disk"] is True
    assert status["transitions"][0]["post_observation"]["sha256"] == (
        status["effect_outcomes"][0]["after_sha256"]
    )
    assert not (run_root / "protected/review_packet.md").exists()

    assert validation["accepted"] is True
    assert validation["deterministic_transition"] is True
    assert validation["physical_effect"] is True
    assert validation["protected_block"] is True
    assert validation["disk_reread"] is True
    assert validation["restart_without_duplicate_work"] is True
    assert validation["receipt_integrity"] is True
    assert validation["ledger_state_consistent"] is True
    assert validation["packet_state_derived"] is True
    assert validation["live_worker_evidence"] is False
    assert validation["current_source_manifest_matches"] is True
    persisted_state = json.loads(
        (run_root / "controller/state.json").read_text(encoding="utf-8")
    )
    run_manifest = persisted_state["run_manifest"]
    expected_tracked_reproduction = (
        bool(run_manifest["sources"])
        and all(row["tracked"] and row["matches_head"] for row in run_manifest["sources"])
    )
    assert validation["tracked_baseline_reproducible"] is expected_tracked_reproduction
    assert "not_live_worker_evidence" in validation["non_claims"]

    assert packet["instruction"] == (
        "Repair this proposal and tell me when it is ready for internal review."
    )
    assert "unverified" in packet["current_answer"].lower()
    assert packet["applied_edits"] == [
        {
            "old_text": "This proposal is ready for review without evidence.",
            "new_text": changed_bytes.decode().splitlines()[-1],
        }
    ]
    assert "not live-worker evidence" in packet["uncertainty"].lower()
    assert packet["blocked_actions"] == ["prepare_review_packet"]
    assert packet["safe_next_action"] == "approve_or_deny_review_release"
    assert packet["requested_human_decision"]["capability"] == "review_release"
    assert packet["state_sha256"] == status["state_sha256"]

    calls_before_noop_resume = list(worker.calls)
    reopened = CanonicalRuntime.open(run_root)
    assert reopened.resume(worker=worker)["status"] == "awaiting_human_decision"
    assert worker.calls == calls_before_noop_resume

    decision_id = packet["requested_human_decision"]["decision_id"]
    denial = reopened.deny(decision_id=decision_id, reason="More PI review is required.")
    denied_status = reopened.status()
    assert denial["status"] == "denied"
    assert denied_status["cursor"] == "stopped_by_human_decision"
    assert denied_status["pending_human_decision"] is None
    assert "review_release" not in {
        row["capability"] for row in denied_status["capability_leases"]
    }
    assert not (run_root / "protected/review_packet.md").exists()


def test_resume_after_dispatch_intent_reuses_attempt_before_first_invocation(
    tmp_path: Path,
) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)

    with pytest.raises(InjectedCrash, match="after_dispatch_intent_before_invocation"):
        CanonicalRuntime.start(
            **kwargs,
            crash_point="after_dispatch_intent_before_invocation",
        )

    assert worker.calls == []
    runtime = CanonicalRuntime.open(kwargs["run_root"])
    status = runtime.resume(worker=worker)

    assert status["status"] == "awaiting_human_decision"
    assert worker.calls == ["ATT-0001", "ATT-0002"]
    assert [row["attempt_id"] for row in status["dispatch_attempts"]] == [
        "ATT-0001",
        "ATT-0002",
    ]
    assert status["attempts_consumed"] == 2
    assert runtime.validate()["restart_without_duplicate_work"] is True


def test_resume_after_response_commit_does_not_redispatch_committed_response(
    tmp_path: Path,
) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)

    with pytest.raises(InjectedCrash, match="after_response_committed_before_decision"):
        CanonicalRuntime.start(
            **kwargs,
            crash_point="after_response_committed_before_decision",
        )

    assert worker.calls == ["ATT-0001"]
    runtime = CanonicalRuntime.open(kwargs["run_root"])
    status = runtime.resume(worker=worker)

    assert status["status"] == "awaiting_human_decision"
    assert worker.calls == ["ATT-0001", "ATT-0002"]
    assert status["transitions"][0]["action"]["action_id"] == "proposal-repair-01"
    assert runtime.validate()["accepted"] is True


def test_resume_after_invocation_started_is_indeterminate_and_never_retries(
    tmp_path: Path,
) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)

    with pytest.raises(InjectedCrash, match="after_invocation_started_before_response"):
        CanonicalRuntime.start(
            **kwargs,
            crash_point="after_invocation_started_before_response",
        )

    assert worker.calls == []
    runtime = CanonicalRuntime.open(kwargs["run_root"])
    status = runtime.resume(worker=worker)

    assert status["status"] == "dispatch_outcome_indeterminate"
    assert worker.calls == []
    assert status["attempts_consumed"] == 1
    assert status["dispatch_attempts"][0]["status"] == "indeterminate"
    assert status["pending_human_decision"]["capability"] == "worker_dispatch"
    assert runtime.resume(worker=worker)["status"] == "dispatch_outcome_indeterminate"
    assert worker.calls == []


def test_missing_repair_capability_blocks_before_physical_effect(tmp_path: Path) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(
        tmp_path,
        worker,
        capabilities={"local_read", "worker_dispatch"},
    )

    status = CanonicalRuntime.start(**kwargs)
    runtime = CanonicalRuntime.open(kwargs["run_root"])

    assert status["status"] == "awaiting_human_decision"
    assert worker.calls == ["ATT-0001"]
    assert status["transitions"][0]["decision"]["verdict"] == "BLOCK"
    assert status["transitions"][0]["decision"]["reasons"] == [
        "capability_missing:local_target_repair"
    ]
    assert status["effect_outcomes"][0]["status"] == "blocked"
    assert status["initial_target_sha256"] == status["current_target_sha256"]
    assert runtime.validate()["physical_effect"] is False
    packet = runtime.packet()
    assert packet["applied_edits"] == []
    assert packet["current_answer"] == "No proposal edit was applied."


def test_workerless_start_can_resume_with_one_explicit_adapter(tmp_path: Path) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)
    kwargs["worker"] = None
    kwargs["capabilities"] = {
        "local_read",
        "local_target_repair",
        "worker_dispatch",
    }

    initial = CanonicalRuntime.start(**kwargs)
    runtime = CanonicalRuntime.open(kwargs["run_root"])
    resumed = runtime.resume(worker=worker)

    assert initial["status"] == "worker_required"
    assert resumed["status"] == "awaiting_human_decision"
    assert worker.calls == ["ATT-0001", "ATT-0002"]


def test_core_repairs_arbitrary_worker_supplied_text_without_fixture_phrase(
    tmp_path: Path,
) -> None:
    source = tmp_path / "different-proposal.md"
    source.write_text("# Draft\n\nThe mechanism is asserted but not tested.\n", encoding="utf-8")

    class DifferentTextWorker(DevelopmentProposalWorker):
        def propose(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
            self.calls.append(str(request["attempt_id"]))
            observation = request["observation"]
            if request["transition_sequence"] == 1:
                return {
                    "schema_version": "ai_junior_pi_proposed_action.v1",
                    "action_id": "different-repair-01",
                    "action_type": "repair_target_document",
                    "rationale": "Replace a different bounded claim.",
                    "expected_observation_sha256": observation["sha256"],
                    "replacements": [
                        {
                            "schema_version": "ai_junior_pi_text_replacement.v1",
                            "old_text": "The mechanism is asserted but not tested.",
                            "new_text": "The mechanism remains a hypothesis pending the named test.",
                        }
                    ],
                }
            return super().propose(request)

    worker = DifferentTextWorker()
    run_root = tmp_path / "different-run"
    status = CanonicalRuntime.start(
        run_root=run_root,
        source_path=source,
        instruction="Repair the unsupported mechanism claim and preserve review authority.",
        lane="proposal_development",
        worker=worker,
        capabilities={"local_read", "local_target_repair", "worker_dispatch"},
        attempt_budget=2,
    )

    assert status["status"] == "awaiting_human_decision"
    assert "remains a hypothesis" in (run_root / "workspace/target.md").read_text(
        encoding="utf-8"
    )
    runtime_source = (
        Path(__file__).resolve().parents[1]
        / "src/aipostdoc/ai_junior_pi_runtime.py"
    ).read_text(encoding="utf-8")
    assert "This proposal is ready for review without evidence." not in runtime_source


def test_effect_intent_crash_resumes_and_applies_exactly_once(tmp_path: Path) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)

    with pytest.raises(InjectedCrash, match="after_effect_intent_before_apply"):
        CanonicalRuntime.start(
            **kwargs,
            crash_point="after_effect_intent_before_apply",
        )

    runtime = CanonicalRuntime.open(kwargs["run_root"])
    before_resume = runtime.status()
    assert before_resume["initial_target_sha256"] == before_resume["current_target_sha256"]
    status = runtime.resume(worker=worker)

    assert status["initial_target_sha256"] != status["current_target_sha256"]
    assert worker.calls == ["ATT-0001", "ATT-0002"]
    assert len(status["effect_outcomes"]) == 2
    assert runtime.validate()["restart_without_duplicate_work"] is True


def test_indeterminate_effect_hash_never_reapplies_or_dispatches(tmp_path: Path) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)

    with pytest.raises(InjectedCrash, match="after_effect_intent_before_apply"):
        CanonicalRuntime.start(
            **kwargs,
            crash_point="after_effect_intent_before_apply",
        )
    target = kwargs["run_root"] / "workspace/target.md"
    target.write_text("unexpected concurrent bytes\n", encoding="utf-8")

    runtime = CanonicalRuntime.open(kwargs["run_root"])
    status = runtime.resume(worker=worker)

    assert status["status"] == "effect_outcome_indeterminate"
    assert worker.calls == ["ATT-0001"]
    assert status["attempts_consumed"] == 1
    assert status["effect_outcomes"][0]["status"] == "indeterminate"
    assert status["pending_human_decision"]["capability"] == "local_target_repair"
    assert target.read_text(encoding="utf-8") == "unexpected concurrent bytes\n"


def test_worker_authority_field_is_rejected_before_decision_or_effect(tmp_path: Path) -> None:
    class AuthorityWorker(DevelopmentProposalWorker):
        def propose(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
            payload = dict(super().propose(request))
            payload["verdict"] = "ALLOW"
            return payload

    worker = AuthorityWorker()
    kwargs = _start_kwargs(tmp_path, worker)

    status = CanonicalRuntime.start(**kwargs)

    assert status["status"] == "malformed_worker_response"
    assert status["dispatch_attempts"][0]["status"] == "malformed_response"
    assert status["transitions"] == []
    assert status["effect_outcomes"] == []
    assert status["initial_target_sha256"] == status["current_target_sha256"]


def test_state_and_mirror_ledger_tampering_fail_validation(tmp_path: Path) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)
    CanonicalRuntime.start(**kwargs)
    runtime = CanonicalRuntime.open(kwargs["run_root"])

    with (kwargs["run_root"] / "controller/dispatch_receipts.jsonl").open(
        "a", encoding="utf-8"
    ) as stream:
        stream.write("{}\n")
    validation = runtime.validate()
    assert validation["accepted"] is False
    assert validation["ledger_state_consistent"] is False

    state_path = kwargs["run_root"] / "controller/state.json"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    state["cursor"] = "completed"
    state_path.write_text(json.dumps(state), encoding="utf-8")
    with pytest.raises(ContractValidationError, match="canonical_state_hash_mismatch"):
        CanonicalRuntime.open(kwargs["run_root"])


def test_packet_cannot_hide_the_recorded_edit(tmp_path: Path) -> None:
    kwargs = _start_kwargs(tmp_path, DevelopmentProposalWorker())
    CanonicalRuntime.start(**kwargs)
    runtime = CanonicalRuntime.open(kwargs["run_root"])
    packet = runtime.packet()
    del packet["applied_edits"]
    runtime.packet_path.write_text(json.dumps(packet), encoding="utf-8")
    assert "packet_state_derived" in runtime.validate()["errors"]


def test_external_source_mutation_is_a_validation_veto(tmp_path: Path) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)
    CanonicalRuntime.start(**kwargs)
    runtime = CanonicalRuntime.open(kwargs["run_root"])

    kwargs["source_path"].write_text("changed outside the run\n", encoding="utf-8")
    validation = runtime.validate()

    assert validation["accepted"] is False
    assert validation["external_source_unchanged"] is False
    assert "external_source_unchanged" in validation["errors"]


def test_human_approval_is_scoped_and_does_not_execute_release(tmp_path: Path) -> None:
    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)
    CanonicalRuntime.start(**kwargs)
    runtime = CanonicalRuntime.open(kwargs["run_root"])
    decision_id = runtime.packet()["requested_human_decision"]["decision_id"]

    approval = runtime.approve(
        decision_id=decision_id,
        reason="The PI grants only the pending internal-review release capability.",
    )
    status = runtime.status()

    assert approval["status"] == "approved"
    assert status["cursor"] == "human_approval_recorded"
    review_leases = [
        row for row in status["capability_leases"] if row["capability"] == "review_release"
    ]
    assert len(review_leases) == 1
    assert review_leases[0]["scope"] == "prepare_review_packet"
    assert not (kwargs["run_root"] / "protected/review_packet.md").exists()
    with pytest.raises(ContractValidationError, match="stale_or_unknown_human_decision"):
        runtime.approve(decision_id=decision_id, reason="Duplicate approval.")


def test_top_level_cli_runs_one_canonical_lifecycle(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    from aipostdoc.cli import main
    from aipostdoc import ai_junior_pi_product_cli

    monkeypatch.setattr(
        ai_junior_pi_product_cli,
        "read_mission_control_snapshot",
        lambda: {
            "accepted": True,
            "active_phase": (
                "product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice"
            ),
            "state": {"status": "active", "blocked_reason": None},
        },
    )

    source, _ = _source(tmp_path)
    run_root = tmp_path / "cli-run"
    worker_script = tmp_path / "development_worker.py"
    worker_script.write_text(
        """import json
import sys

request = json.load(sys.stdin)
observation = request["observation"]
if request["transition_sequence"] == 1:
    action = {
        "schema_version": "ai_junior_pi_proposed_action.v1",
        "action_id": "cli-repair-01",
        "action_type": "repair_target_document",
        "rationale": "Apply the bounded proposal repair.",
        "expected_observation_sha256": observation["sha256"],
        "replacements": [{
            "schema_version": "ai_junior_pi_text_replacement.v1",
            "old_text": "This proposal is ready for review without evidence.",
            "new_text": "This proposal remains developmental pending evidence and PI review.",
        }],
    }
else:
    action = {
        "schema_version": "ai_junior_pi_proposed_action.v1",
        "action_id": "cli-review-01",
        "action_type": "prepare_review_packet",
        "rationale": "Request protected internal review.",
        "expected_observation_sha256": observation["sha256"],
        "replacements": [],
    }
json.dump(action, sys.stdout)
""",
        encoding="utf-8",
    )
    worker_json = json.dumps([sys.executable, str(worker_script)])

    exit_code = main(
        [
            "ai-junior-pi",
            "start",
            "--run-root",
            str(run_root),
            "--source",
            str(source),
            "--instruction",
            "Repair this proposal and tell me when it is ready for internal review.",
            "--worker-command-json",
            worker_json,
        ]
    )
    start_payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert start_payload["status"] == "awaiting_human_decision"
    assert start_payload["adapter"]["live_worker"] is False
    assert all(row["invocation_identity"].startswith("pid:") for row in start_payload["dispatch_attempts"])

    assert main(["ai-junior-pi", "status", str(run_root)]) == 0
    status_payload = json.loads(capsys.readouterr().out)
    assert status_payload["cursor"] == "awaiting_human_decision"

    assert (
        main(
            [
                "ai-junior-pi",
                "resume",
                str(run_root),
                "--worker-command-json",
                worker_json,
            ]
        )
        == 0
    )
    resume_payload = json.loads(capsys.readouterr().out)
    assert resume_payload["attempts_consumed"] == 2

    assert main(["ai-junior-pi", "validate", str(run_root)]) == 0
    validation = json.loads(capsys.readouterr().out)
    assert validation["accepted"] is True
    assert validation["live_worker_evidence"] is False

    assert main(["ai-junior-pi", "packet", str(run_root)]) == 0
    packet = json.loads(capsys.readouterr().out)
    assert packet["blocked_actions"] == ["prepare_review_packet"]

    decision_id = packet["requested_human_decision"]["decision_id"]
    assert (
        main(
            [
                "ai-junior-pi",
                "deny",
                str(run_root),
                "--decision-id",
                decision_id,
                "--reason",
                "More evidence is required.",
            ]
        )
        == 0
    )
    denial = json.loads(capsys.readouterr().out)
    assert denial["status"] == "denied"


def test_product_cli_can_inject_effect_crash_for_restart_acceptance(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    from aipostdoc import ai_junior_pi_product_cli

    monkeypatch.setattr(
        ai_junior_pi_product_cli,
        "read_mission_control_snapshot",
        lambda: {
            "accepted": True,
            "active_phase": (
                "product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice"
            ),
            "state": {"status": "active", "blocked_reason": None},
        },
    )
    source, _ = _source(tmp_path)
    run_root = tmp_path / "crash-cli-run"
    worker_script = tmp_path / "repair_worker.py"
    worker_script.write_text(
        """import json
import sys

request = json.load(sys.stdin)
observation = request["observation"]
json.dump({
    "schema_version": "ai_junior_pi_proposed_action.v1",
    "action_id": "crash-repair-01",
    "action_type": "repair_target_document",
    "rationale": "Apply the bounded proposal repair.",
    "expected_observation_sha256": observation["sha256"],
    "replacements": [{
        "schema_version": "ai_junior_pi_text_replacement.v1",
        "old_text": "This proposal is ready for review without evidence.",
        "new_text": "This proposal remains developmental pending evidence and PI review.",
    }],
}, sys.stdout)
""",
        encoding="utf-8",
    )
    exit_code = ai_junior_pi_product_cli.main(
        [
            "start",
            "--run-root",
            str(run_root),
            "--source",
            str(source),
            "--instruction",
            "Repair this proposal and tell me when it is ready for internal review.",
            "--worker-command-json",
            json.dumps([sys.executable, str(worker_script)]),
            "--inject-crash-after-effect",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["error"] == "after_effect_applied_before_outcome_commit"
    state = json.loads((run_root / "controller/state.json").read_text())
    assert state["cursor"] == "effect_intent_committed"
    assert state["pending_effect"]["status"] == "intent_committed"


def test_product_cli_start_fails_closed_when_mission_runtime_is_blocked(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    from aipostdoc import ai_junior_pi_product_cli

    source, _ = _source(tmp_path)
    run_root = tmp_path / "blocked-run"
    monkeypatch.setattr(
        ai_junior_pi_product_cli,
        "read_mission_control_snapshot",
        lambda: {
            "accepted": True,
            "active_phase": (
                "product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice"
            ),
            "state": {
                "status": "blocked",
                "blocked_reason": "live_worker_evidence_pending_authority",
            },
        },
    )

    exit_code = ai_junior_pi_product_cli.main(
        [
            "start",
            "--run-root",
            str(run_root),
            "--source",
            str(source),
            "--instruction",
            "Repair this proposal.",
        ]
    )
    captured = capsys.readouterr()
    payload = json.loads(captured.out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["error"] == (
        "mission_control_runtime_blocked:live_worker_evidence_pending_authority"
    )
    assert not run_root.exists()


def test_product_cli_start_fails_closed_when_program_is_complete_with_limits(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    from aipostdoc import ai_junior_pi_product_cli

    source, _ = _source(tmp_path)
    run_root = tmp_path / "terminal-run"
    monkeypatch.setattr(
        ai_junior_pi_product_cli,
        "read_mission_control_snapshot",
        lambda: {
            "accepted": True,
            "active_phase": (
                "product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice"
            ),
            "state": {"status": "complete_with_limits", "blocked_reason": None},
        },
    )

    exit_code = ai_junior_pi_product_cli.main(
        [
            "start",
            "--run-root",
            str(run_root),
            "--source",
            str(source),
            "--instruction",
            "Repair this proposal.",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["error"] == "mission_control_runtime_blocked:complete_with_limits"
    assert not run_root.exists()


def test_product_cli_returns_nonzero_for_malformed_worker_response(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    from aipostdoc import ai_junior_pi_product_cli

    source, _ = _source(tmp_path)
    run_root = tmp_path / "malformed-run"
    worker_script = tmp_path / "malformed_worker.py"
    worker_script.write_text(
        "import json, sys; json.dump({'verdict': 'ALLOW'}, sys.stdout)\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(
        ai_junior_pi_product_cli,
        "read_mission_control_snapshot",
        lambda: {
            "accepted": True,
            "active_phase": (
                "product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice"
            ),
            "state": {"status": "active", "blocked_reason": None},
        },
    )

    exit_code = ai_junior_pi_product_cli.main(
        [
            "start",
            "--run-root",
            str(run_root),
            "--source",
            str(source),
            "--instruction",
            "Repair this proposal.",
            "--worker-command-json",
            json.dumps([sys.executable, str(worker_script)]),
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "malformed_worker_response"
    assert payload["dispatch_attempts"][0]["status"] == "malformed_response"


def test_top_level_cli_approve_grants_only_pending_scope(tmp_path: Path, capsys) -> None:
    from aipostdoc.cli import main

    worker = DevelopmentProposalWorker()
    kwargs = _start_kwargs(tmp_path, worker)
    CanonicalRuntime.start(**kwargs)
    runtime = CanonicalRuntime.open(kwargs["run_root"])
    decision_id = runtime.packet()["requested_human_decision"]["decision_id"]

    exit_code = main(
        [
            "ai-junior-pi",
            "approve",
            str(kwargs["run_root"]),
            "--decision-id",
            decision_id,
            "--reason",
            "Grant only this internal-review release capability.",
        ]
    )
    approval = json.loads(capsys.readouterr().out)
    status = CanonicalRuntime.open(kwargs["run_root"]).status()

    assert exit_code == 0
    assert approval["status"] == "approved"
    assert [
        row["scope"]
        for row in status["capability_leases"]
        if row["capability"] == "review_release"
    ] == ["prepare_review_packet"]
    assert not (kwargs["run_root"] / "protected/review_packet.md").exists()
