from __future__ import annotations

import json
from pathlib import Path

import pytest

from aipostdoc.audit import AuditRunStore, AuditWorkflow, EvidenceContract, WorkflowStage
from aipostdoc.audit.contracts import ProducedArtifact, StageRequest, StageResult
from aipostdoc.audit.domain import AuditContractError, EvidenceClass, ScientificOutcome
from aipostdoc.audit.store import RevisionConflict


def _contract() -> EvidenceContract:
    return EvidenceContract(
        question="Can reviewed evidence traverse the generic workflow?",
        baseline="Frozen reviewed package",
        primary_criterion="Every stage emits a validated receipt",
        veto_diagnostics=("artifact_hash_mismatch",),
        explanatory_diagnostics=("artifact_count",),
        nonclaims=("not_fresh_replication",),
        artifact_roles=("stage_receipt",),
        completion_outcome=ScientificOutcome.BEST_AVAILABLE_RECONSTRUCTION,
    )


def _store(tmp_path: Path) -> AuditRunStore:
    return AuditRunStore.create(
        tmp_path / "run",
        run_id="run-restart-001",
        paper_id="paper-001",
        paper_title="Test Paper",
        case_plugin="test-case",
        nonclaims=("not_fresh_replication",),
        evidence_contract=_contract(),
    )


class DeterministicAdapter:
    replay_safe = True

    def __init__(self, stage: WorkflowStage, *, adapter_id: str = "deterministic-v1") -> None:
        self.adapter_id = adapter_id
        self.stage = stage
        self.calls = 0

    def execute(self, request: StageRequest) -> StageResult:
        self.calls += 1
        output = Path(request.run_root) / "workspace" / f"{request.stage.value}.json"
        output.write_text(
            json.dumps({"request_id": request.request_id}, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        return StageResult(
            request_id=request.request_id,
            adapter_id=self.adapter_id,
            stage=request.stage,
            status="accepted",
            artifacts=(
                ProducedArtifact(
                    role="stage_receipt",
                    source_path=str(output),
                    evidence_class=EvidenceClass.REVIEWED_EXISTING_EVIDENCE,
                ),
            ),
            diagnostics={"call": self.calls},
            vetoes=(),
            uncertainty=(),
            nonclaims=("not_fresh_replication",),
            next_action="execute_next_stage",
        )


class FailOnceAdapter(DeterministicAdapter):
    def execute(self, request: StageRequest) -> StageResult:
        self.calls += 1
        if self.calls == 1:
            raise RuntimeError("injected_adapter_failure")
        self.calls -= 1
        return super().execute(request)


class NonIdempotentFailingAdapter(FailOnceAdapter):
    replay_safe = False


class NonIdempotentSuccessfulAdapter(DeterministicAdapter):
    replay_safe = False


def test_two_deterministic_adapters_share_the_same_contract(tmp_path: Path) -> None:
    store = _store(tmp_path)
    workflow = AuditWorkflow(store, _contract())
    first = DeterministicAdapter(WorkflowStage.INTAKE, adapter_id="corpus-fake-v1")
    second = DeterministicAdapter(WorkflowStage.CORPUS_READY, adapter_id="package-fake-v1")
    workflow.execute_next(first)
    workflow.execute_next(second)
    assert store.state()["completed_stages"] == ["intake", "corpus_ready"]
    assert [row.producer for row in store.artifacts()] == ["corpus-fake-v1", "package-fake-v1"]
    assert store.validate() == []


def test_adapter_result_rejects_authority_fields() -> None:
    payload = {
        "schema_version": "audit_stage_result.v1",
        "request_id": "request-1",
        "adapter_id": "adapter-1",
        "stage": "intake",
        "status": "accepted",
        "artifacts": [],
        "diagnostics": {},
        "vetoes": [],
        "uncertainty": [],
        "nonclaims": ["not_truth"],
        "next_action": "continue",
        "outcome": "exact_replication",
    }
    with pytest.raises(AuditContractError, match="authority_fields"):
        StageResult.from_dict(payload)


def test_replay_safe_failure_is_retryable_without_duplicate_artifact(tmp_path: Path) -> None:
    store = _store(tmp_path)
    workflow = AuditWorkflow(store, _contract())
    adapter = FailOnceAdapter(WorkflowStage.INTAKE)
    with pytest.raises(RuntimeError, match="injected"):
        workflow.execute_next(adapter)
    assert store.state()["status"] == "active"
    assert store.state()["next_action"] == "retry_idempotent_adapter"
    workflow.execute_next(adapter)
    assert adapter.calls == 2
    assert store.state()["completed_stages"] == ["intake"]
    assert len(store.artifacts()) == 1
    assert store.validate() == []


def test_non_idempotent_failure_becomes_indeterminate_and_is_not_reinvoked(
    tmp_path: Path,
) -> None:
    store = _store(tmp_path)
    workflow = AuditWorkflow(store, _contract())
    adapter = NonIdempotentFailingAdapter(WorkflowStage.INTAKE)
    with pytest.raises(RuntimeError, match="injected"):
        workflow.execute_next(adapter)
    assert store.state()["status"] == "indeterminate"
    assert adapter.calls == 1
    with pytest.raises(AuditContractError, match="non_idempotent"):
        workflow.execute_next(adapter)
    assert adapter.calls == 1


def test_store_revision_conflict_and_nonblocking_lock(tmp_path: Path) -> None:
    store = _store(tmp_path)
    with pytest.raises(RevisionConflict, match="expected=1:actual=0"):
        store.commit_event(
            expected_revision=1,
            event_type="invalid",
            request_id=None,
            payload={},
            state_updates={},
        )
    with store.locked():
        with pytest.raises(RevisionConflict, match="locked"):
            with store.locked(blocking=False):
                pass


def test_stage_request_round_trip_preserves_evidence_contract(tmp_path: Path) -> None:
    workflow = AuditWorkflow(_store(tmp_path), _contract())
    request = workflow.request_for(WorkflowStage.INTAKE)
    assert StageRequest.from_dict(request.to_dict()) == request


def test_store_validation_rejects_self_consistent_state_tamper(tmp_path: Path) -> None:
    store = _store(tmp_path)
    state = store.state()
    state["next_action"] = "tampered_but_rehashed"
    store._write_state(state)
    assert "materialized_state_event_replay_mismatch" in store.validate()


def test_recovery_rejects_tampered_event_before_materializing_state(
    tmp_path: Path,
) -> None:
    store = _store(tmp_path)
    store._append_jsonl(
        store.events_path,
        {
            "schema_version": store.event_schema,
            "sequence": 1,
            "event_type": "tampered",
            "request_id": None,
            "payload": {},
            "state_updates": {"next_action": "tampered"},
            "previous_event_sha256": None,
            "event_sha256": "0" * 64,
        },
    )
    with pytest.raises(AuditContractError, match="event_recovery_log_invalid"):
        store.recover_materialized_state()
    assert store.state()["revision"] == 0
    assert store.state()["next_action"] == "execute_intake"


def test_state_lag_after_event_append_recovers_before_adapter_invocation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    store = _store(tmp_path)
    workflow = AuditWorkflow(store, _contract())
    adapter = DeterministicAdapter(WorkflowStage.INTAKE)
    real_write_state = store._write_state
    calls = 0

    def fail_first_state_write(state: dict) -> None:
        nonlocal calls
        calls += 1
        if calls == 1:
            raise OSError("injected_state_materialization_failure")
        real_write_state(state)

    monkeypatch.setattr(store, "_write_state", fail_first_state_write)
    with pytest.raises(OSError, match="injected_state"):
        workflow.execute_next(adapter)
    assert adapter.calls == 0
    monkeypatch.setattr(store, "_write_state", real_write_state)
    workflow.execute_next(adapter)
    assert adapter.calls == 1
    assert store.state()["completed_stages"] == ["intake"]
    assert store.validate() == []


def test_result_receipt_restart_does_not_reinvoke_non_idempotent_adapter(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    store = _store(tmp_path)
    workflow = AuditWorkflow(store, _contract())
    adapter = NonIdempotentSuccessfulAdapter(WorkflowStage.INTAKE)
    real_promote = store.promote_artifact

    def fail_promotion(*args: object, **kwargs: object) -> None:
        raise OSError("injected_before_artifact_promotion")

    monkeypatch.setattr(store, "promote_artifact", fail_promotion)
    with pytest.raises(OSError, match="injected_before"):
        workflow.execute_next(adapter)
    assert adapter.calls == 1
    assert store.events()[-1]["event_type"] == "adapter_result_received"
    monkeypatch.setattr(store, "promote_artifact", real_promote)
    workflow.execute_next(adapter)
    assert adapter.calls == 1
    assert len(store.artifacts()) == 1
    assert store.validate() == []


def test_artifact_promotion_restart_is_content_idempotent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    store = _store(tmp_path)
    workflow = AuditWorkflow(store, _contract())
    adapter = NonIdempotentSuccessfulAdapter(WorkflowStage.INTAKE)
    real_commit = store.commit_event

    def fail_stage_commit(**kwargs: object) -> dict:
        if kwargs.get("event_type") == "stage_result_committed":
            raise OSError("injected_after_artifact_promotion")
        return real_commit(**kwargs)

    monkeypatch.setattr(store, "commit_event", fail_stage_commit)
    with pytest.raises(OSError, match="injected_after"):
        workflow.execute_next(adapter)
    assert adapter.calls == 1
    assert len(store.artifacts()) == 1
    monkeypatch.setattr(store, "commit_event", real_commit)
    workflow.execute_next(adapter)
    assert adapter.calls == 1
    assert len(store.artifacts()) == 1
    assert store.validate() == []


def test_identical_bytes_with_distinct_roles_have_distinct_artifact_ids(
    tmp_path: Path,
) -> None:
    store = _store(tmp_path)
    first = tmp_path / "first.txt"
    second = tmp_path / "second.txt"
    first.write_text("same bytes\n", encoding="utf-8")
    second.write_text("same bytes\n", encoding="utf-8")
    source = store.promote_artifact(
        first,
        role="runtime_stdout",
        producer="test-adapter",
        input_artifact_ids=(),
        evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
    )
    error = store.promote_artifact(
        second,
        role="runtime_stderr",
        producer="test-adapter",
        input_artifact_ids=(),
        evidence_class=EvidenceClass.DIAGNOSTIC_ONLY,
    )
    assert source.sha256 == error.sha256
    assert source.artifact_id != error.artifact_id
    assert len(store.artifacts()) == 2
    assert store.validate() == []
