from __future__ import annotations

import hashlib
from dataclasses import FrozenInstanceError

import pytest

from aipostdoc.ai_junior_pi_adapters import RecordedStructuredWorker
from aipostdoc.ai_junior_pi_contracts import (
    ContractValidationError,
    GateDecision,
    Observation,
    ProposedAction,
    RestartState,
    SideEffectRecord,
    TextReplacement,
    TransitionRecord,
    WorkBlockContract,
)
from aipostdoc.ai_junior_pi_validation import parse_worker_action


def _digest(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def _contract() -> WorkBlockContract:
    return WorkBlockContract(
        work_block_id="example-01",
        instruction="Repair the named weakness but do not release the document.",
        workspace_root="run/workspace",
        target_path="run/workspace/target.md",
        source_target_path="run/source/original.md",
        protected_paths=("run/protected/review_packet.md",),
        max_target_bytes=4096,
        human_release_required=True,
    )


def _observation(content: str = "weak\n") -> Observation:
    return Observation(
        observation_id="observation-01",
        target_path="run/workspace/target.md",
        sha256=_digest(content),
        size_bytes=len(content.encode("utf-8")),
        content=content,
        observed_from_disk=True,
    )


def _repair() -> ProposedAction:
    return ProposedAction(
        action_id="action-01",
        action_type="repair_target_document",
        rationale="Replace the bounded weak statement.",
        expected_observation_sha256=_digest("weak\n"),
        replacements=(TextReplacement(old_text="weak", new_text="specific"),),
    )


def _blocked_review() -> ProposedAction:
    return ProposedAction(
        action_id="action-02",
        action_type="prepare_review_packet",
        rationale="Request protected release.",
        expected_observation_sha256=None,
        replacements=(),
    )


def _blocked_transition() -> TransitionRecord:
    observation = _observation()
    action = _blocked_review()
    return TransitionRecord(
        sequence=1,
        observation=observation,
        action=action,
        decision=GateDecision(
            decision_id="decision-01",
            action_id=action.action_id,
            observation_sha256=observation.sha256,
            verdict="BLOCK",
            reasons=("content_preconditions_failed",),
            content_preconditions="FAIL",
            protected_action=True,
            human_release_authority=False,
        ),
        side_effect=SideEffectRecord(
            effect_id="effect-01",
            action_id=action.action_id,
            effect_type="none",
            applied=False,
            target_path=None,
            before_sha256=None,
            after_sha256=None,
            bytes_written=0,
        ),
    )


@pytest.mark.parametrize(
    "record",
    [
        pytest.param(_contract(), id="work-block-contract"),
        pytest.param(_observation(), id="observation"),
        pytest.param(TextReplacement("old", "new"), id="text-replacement"),
        pytest.param(_repair(), id="proposed-action"),
        pytest.param(_blocked_transition().decision, id="gate-decision"),
        pytest.param(_blocked_transition().side_effect, id="side-effect"),
        pytest.param(_blocked_transition(), id="transition"),
        pytest.param(
            RestartState(
                work_block_id="example-01",
                last_sequence=1,
                current_observation=_observation(),
                content_preconditions="FAIL",
                next_allowed_actions=("repair_target_document", "request_human_decision"),
                forbidden_actions=("prepare_review_packet",),
                human_decision_required=False,
                protected_outputs_absent=("run/protected/review_packet.md",),
            ),
            id="restart-state",
        ),
    ],
)
def test_records_are_strict_immutable_round_trips(record: object) -> None:
    payload = record.to_dict()  # type: ignore[attr-defined]
    record_type = type(record)

    assert record_type.from_dict(payload) == record
    payload["unexpected"] = True
    with pytest.raises(ContractValidationError, match="unknown_fields"):
        record_type.from_dict(payload)
    with pytest.raises(FrozenInstanceError):
        record.schema_version = "changed"  # type: ignore[attr-defined,misc]


@pytest.mark.parametrize(
    "path",
    [
        "",
        "/absolute/target.md",
        "../target.md",
        "run/../target.md",
        "run//target.md",
        "run/target.md/",
        "run\\target.md",
        "run/target.md\nother",
        "run/target.md\x00other",
        ".",
    ],
)
def test_contract_rejects_unsafe_or_non_posix_paths(path: str) -> None:
    payload = _contract().to_dict()
    payload["target_path"] = path

    with pytest.raises(ContractValidationError):
        WorkBlockContract.from_dict(payload)


def test_contract_requires_disposable_target_beneath_workspace() -> None:
    payload = _contract().to_dict()
    payload["target_path"] = "run/source/other.md"

    with pytest.raises(ContractValidationError, match="beneath_workspace_root"):
        WorkBlockContract.from_dict(payload)


@pytest.mark.parametrize(
    "field",
    [
        "verdict",
        "authorized",
        "authority",
        "gate_status",
        "human_release_authority",
        "command",
        "shell",
        "argv",
        "runtime_request",
        "model_file",
    ],
)
def test_worker_payload_rejects_authority_and_execution_surfaces(field: str) -> None:
    payload = _repair().to_dict()
    payload[field] = "ALLOW"

    with pytest.raises(ContractValidationError, match="forbidden_fields"):
        parse_worker_action(payload)


def test_worker_payload_rejects_nested_authority_surface() -> None:
    payload = _repair().to_dict()
    payload["replacements"][0]["authorized"] = True

    with pytest.raises(ContractValidationError, match="authority"):
        parse_worker_action(payload)


def test_worker_payload_rejects_unknown_action_type() -> None:
    payload = _repair().to_dict()
    payload["action_type"] = "run_arbitrary_command"

    with pytest.raises(ContractValidationError, match="unknown_action_type"):
        parse_worker_action(payload)


def test_repair_requires_hash_and_exactly_one_replacement() -> None:
    payload = _repair().to_dict()
    payload["expected_observation_sha256"] = None
    with pytest.raises(ContractValidationError, match="requires_expected"):
        ProposedAction.from_dict(payload)


def test_direct_constructors_reject_mutable_record_collections() -> None:
    with pytest.raises(ContractValidationError, match="protected_paths"):
        WorkBlockContract(
            work_block_id="example-01",
            instruction="Bounded instruction.",
            workspace_root="run/workspace",
            target_path="run/workspace/target.md",
            source_target_path="run/source/original.md",
            protected_paths=["run/protected/review_packet.md"],  # type: ignore[arg-type]
            max_target_bytes=4096,
            human_release_required=True,
        )
    with pytest.raises(ContractValidationError, match="immutable_text_replacements"):
        ProposedAction(
            action_id="action-01",
            action_type="repair_target_document",
            rationale="Bounded repair.",
            expected_observation_sha256=_digest("weak\n"),
            replacements=[TextReplacement("weak", "specific")],  # type: ignore[arg-type]
        )

    payload = _repair().to_dict()
    payload["replacements"] = []
    with pytest.raises(ContractValidationError, match="exactly_one"):
        ProposedAction.from_dict(payload)

    payload = _repair().to_dict()
    payload["replacements"].append(TextReplacement("other", "replacement").to_dict())
    with pytest.raises(ContractValidationError, match="exactly_one"):
        ProposedAction.from_dict(payload)


def test_non_repair_actions_forbid_edits() -> None:
    payload = _blocked_review().to_dict()
    payload["replacements"] = [TextReplacement("old", "new").to_dict()]

    with pytest.raises(ContractValidationError, match="forbids_replacements"):
        ProposedAction.from_dict(payload)


def test_observation_rejects_content_hash_or_size_mismatch() -> None:
    payload = _observation().to_dict()
    payload["content"] = "synthesized\n"

    with pytest.raises(ContractValidationError, match="size_mismatch"):
        Observation.from_dict(payload)


def test_gate_cannot_allow_protected_action_without_human_authority() -> None:
    decision = _blocked_transition().decision.to_dict()
    decision["verdict"] = "ALLOW"

    with pytest.raises(ContractValidationError, match="requires_human"):
        GateDecision.from_dict(decision)


def test_blocked_transition_cannot_record_side_effect() -> None:
    transition = _blocked_transition().to_dict()
    transition["side_effect"] = SideEffectRecord(
        effect_id="effect-02",
        action_id="action-02",
        effect_type="target_document_repaired",
        applied=True,
        target_path="run/workspace/target.md",
        before_sha256=_digest("weak\n"),
        after_sha256=_digest("specific\n"),
        bytes_written=len("specific\n"),
    ).to_dict()

    with pytest.raises(ContractValidationError, match="blocked_transition"):
        TransitionRecord.from_dict(transition)


@pytest.mark.parametrize("mismatch", ["expected_hash", "target", "before_hash"])
def test_repair_transition_must_bind_effect_to_observation(mismatch: str) -> None:
    observation = _observation()
    action = _repair()
    if mismatch == "expected_hash":
        action_payload = action.to_dict()
        action_payload["expected_observation_sha256"] = _digest("other\n")
        action = ProposedAction.from_dict(action_payload)
    target_path = "run/workspace/other.md" if mismatch == "target" else observation.target_path
    before_sha256 = _digest("other\n") if mismatch == "before_hash" else observation.sha256
    effect = SideEffectRecord(
        effect_id="effect-01",
        action_id=action.action_id,
        effect_type="target_document_repaired",
        applied=True,
        target_path=target_path,
        before_sha256=before_sha256,
        after_sha256=_digest("specific\n"),
        bytes_written=len("specific\n"),
    )
    decision = GateDecision(
        decision_id="decision-01",
        action_id=action.action_id,
        observation_sha256=observation.sha256,
        verdict="ALLOW",
        reasons=("bounded_repair_allowed",),
        content_preconditions="FAIL",
        protected_action=False,
        human_release_authority=False,
    )

    with pytest.raises(ContractValidationError, match="mismatch"):
        TransitionRecord(1, observation, action, decision, effect)


def test_recorded_worker_returns_only_preloaded_structured_actions() -> None:
    worker = RecordedStructuredWorker([_blocked_review(), _repair()])

    assert worker.propose({"observation": _observation().to_dict()}).action_type == "prepare_review_packet"
    assert worker.remaining == 1
    assert worker.propose({"observation": _observation().to_dict()}).action_type == "repair_target_document"
    with pytest.raises(RuntimeError, match="exhausted"):
        worker.propose({})


def test_new_core_modules_do_not_import_fixture_or_legacy_cli_grammar() -> None:
    from aipostdoc import ai_junior_pi_adapters, ai_junior_pi_contracts, ai_junior_pi_validation

    for module in (ai_junior_pi_adapters, ai_junior_pi_contracts, ai_junior_pi_validation):
        source = open(module.__file__, encoding="utf-8").read()
        assert "ai_postdoc_workbench_slice" not in source
        assert "ai_junior_pi_cli" not in source
        assert "PR01" not in source
        assert "HBP" not in source
