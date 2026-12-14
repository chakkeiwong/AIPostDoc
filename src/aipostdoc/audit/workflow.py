from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from aipostdoc.audit.adapters import StageAdapter
from aipostdoc.audit.contracts import EvidenceContract, StageRequest, StageResult
from aipostdoc.audit.domain import WORKFLOW_ORDER, AuditContractError, WorkflowStage
from aipostdoc.audit.store import AuditRunStore, canonical_json_bytes


class AuditWorkflow:
    """Target-neutral transition coordinator; adapters own stage-specific work."""

    def __init__(self, store: AuditRunStore, contract: EvidenceContract) -> None:
        self.store = store
        self.contract = contract
        if self.store.manifest().get("evidence_contract") != contract.to_dict():
            raise AuditContractError("workflow_evidence_contract_not_manifest_bound")

    def next_stage(self) -> WorkflowStage | None:
        state = self.store.state()
        completed = {WorkflowStage(value) for value in state["completed_stages"]}
        return next((stage for stage in WORKFLOW_ORDER if stage not in completed), None)

    def request_for(self, stage: WorkflowStage) -> StageRequest:
        state = self.store.state()
        manifest = self.store.manifest()
        if stage != self.next_stage():
            raise AuditContractError("workflow_stage_not_next")
        request_id = hashlib.sha256(
            canonical_json_bytes(
                {
                    "run_id": manifest["run_id"],
                    "stage": stage.value,
                }
            )
        ).hexdigest()[:24]
        return StageRequest(
            request_id=f"request-{request_id}",
            run_id=manifest["run_id"],
            paper_id=manifest["paper_id"],
            paper_title=manifest["paper_title"],
            stage=stage,
            run_root=str(self.store.root),
            input_artifact_ids=tuple(row.artifact_id for row in self.store.artifacts()),
            evidence_contract=self.contract,
            context={"case_plugin": manifest["case_plugin"]},
        )

    def execute_next(self, adapter: StageAdapter) -> dict[str, Any]:
        with self.store.locked():
            self.store.recover_materialized_state()
            stage = self.next_stage()
            if stage is None:
                return self.store.state()
            request = self.request_for(stage)
            prior_intent = next(
                (
                    event
                    for event in self.store.events()
                    if event.get("request_id") == request.request_id
                    and event.get("event_type") == "stage_intent_committed"
                ),
                None,
            )
            if prior_intent is not None:
                request = StageRequest.from_dict(prior_intent["payload"]["request"])
            before = self.store.state()
            request_events = [
                event
                for event in self.store.events()
                if event.get("request_id") == request.request_id
            ]
            received = next(
                (
                    event
                    for event in reversed(request_events)
                    if event.get("event_type") == "adapter_result_received"
                ),
                None,
            )
            invocation_unresolved = bool(
                request_events
                and request_events[-1].get("event_type") == "adapter_invocation_started"
            )
            if before["status"] == "indeterminate" and not bool(
                getattr(adapter, "replay_safe", False)
            ):
                raise AuditContractError("non_idempotent_stage_invocation_indeterminate")
            if invocation_unresolved and not bool(getattr(adapter, "replay_safe", False)):
                classified = self.store.state()
                self.store.commit_event(
                    expected_revision=classified["revision"],
                    event_type="adapter_invocation_indeterminate",
                    request_id=request.request_id,
                    payload={
                        "stage": stage.value,
                        "adapter_id": adapter.adapter_id,
                        "reason": "restart_after_started_without_received_result",
                    },
                    state_updates={
                        "status": "indeterminate",
                        "next_action": "human_review_indeterminate_invocation",
                    },
                )
                raise AuditContractError("non_idempotent_stage_invocation_indeterminate")
            if received is not None:
                result = StageResult.from_dict(received["payload"]["result"])
            else:
                self.store.commit_event(
                    expected_revision=before["revision"],
                    event_type="stage_intent_committed",
                    request_id=request.request_id,
                    payload={
                        "stage": stage.value,
                        "adapter_id": adapter.adapter_id,
                        "request": request.to_dict(),
                    },
                    state_updates={
                        "status": "running",
                        "current_stage": stage.value,
                        "last_request_id": request.request_id,
                        "next_action": "await_adapter_result",
                    },
                )
                intent = self.store.state()
                self.store.commit_event(
                    expected_revision=intent["revision"],
                    event_type="adapter_invocation_started",
                    request_id=request.request_id,
                    payload={"stage": stage.value, "adapter_id": adapter.adapter_id},
                    state_updates={"next_action": "await_adapter_result"},
                )
                try:
                    result = adapter.execute(request)
                except Exception as exc:
                    failed = self.store.state()
                    replay_safe = bool(getattr(adapter, "replay_safe", False))
                    self.store.commit_event(
                        expected_revision=failed["revision"],
                        event_type="adapter_invocation_failed",
                        request_id=request.request_id,
                        payload={
                            "stage": stage.value,
                            "adapter_id": adapter.adapter_id,
                            "error": type(exc).__name__,
                            "replay_safe": replay_safe,
                        },
                        state_updates={
                            "status": "active" if replay_safe else "indeterminate",
                            "next_action": (
                                "retry_idempotent_adapter"
                                if replay_safe
                                else "human_review_indeterminate_invocation"
                            ),
                        },
                    )
                    raise
                received_state = self.store.state()
                self.store.commit_event(
                    expected_revision=received_state["revision"],
                    event_type="adapter_result_received",
                    request_id=request.request_id,
                    payload={
                        "stage": stage.value,
                        "adapter_id": adapter.adapter_id,
                        "result": result.to_dict(),
                    },
                    state_updates={"next_action": "promote_adapter_result"},
                )
            if result.request_id != request.request_id or result.stage != stage:
                raise AuditContractError("adapter_result_request_mismatch")
            artifact_ids: list[str] = []
            for artifact in result.artifacts:
                record = self.store.promote_artifact(
                    Path(artifact.source_path),
                    role=artifact.role,
                    producer=result.adapter_id,
                    input_artifact_ids=request.input_artifact_ids,
                    evidence_class=artifact.evidence_class,
                    validator_ids=artifact.validator_ids,
                    claims_supported=artifact.claims_supported,
                    claims_forbidden=artifact.claims_forbidden,
                )
                artifact_ids.append(record.artifact_id)
            state = self.store.state()
            completed = list(state["completed_stages"])
            stage_completed = result.status in {
                "accepted",
                "diagnostic_failure",
                "scientific_blocker",
            }
            if stage_completed:
                if stage.value not in completed:
                    completed.append(stage.value)
            updates: dict[str, Any] = {
                "status": "active" if stage_completed else result.status,
                "completed_stages": completed,
                "next_action": result.next_action,
                "nonclaims": sorted(set(state["nonclaims"]) | set(result.nonclaims)),
            }
            if stage == WorkflowStage.RECONSTRUCTION_DECIDED and stage_completed:
                if self.store.manifest().get("case_plugin") == "manifest-recipe-v1":
                    decisions = [
                        artifact
                        for artifact in result.artifacts
                        if artifact.role == "reconstruction_decision"
                    ]
                    if len(decisions) != 1:
                        raise AuditContractError("controller_reconstruction_decision_missing")
                    decision = self.store._read_json(Path(decisions[0].source_path))
                    try:
                        derived_outcome = decision["derived_outcome"]
                    except KeyError as exc:
                        raise AuditContractError("controller_derived_outcome_missing") from exc
                    from aipostdoc.audit.domain import ScientificOutcome

                    updates["outcome"] = ScientificOutcome(derived_outcome).value
                else:
                    if self.contract.completion_outcome is None:
                        raise AuditContractError("reviewed_outcome_not_controller_bound")
                    updates["outcome"] = self.contract.completion_outcome.value
            if stage == WorkflowStage.CLOSED and result.status == "accepted":
                updates["status"] = "closed"
                updates["next_action"] = "none"
                completed_at = datetime.now(timezone.utc)
                updates["completed_at_utc"] = completed_at.isoformat()
                started_at = self.store.manifest().get("run_context", {}).get(
                    "started_at_utc"
                )
                if isinstance(started_at, str):
                    try:
                        started = datetime.fromisoformat(started_at)
                    except ValueError:
                        started = None
                    if started is not None:
                        updates["wall_time_seconds"] = max(
                            0.0, (completed_at - started).total_seconds()
                        )
            return self.store.commit_event(
                expected_revision=state["revision"],
                event_type="stage_result_committed",
                request_id=request.request_id,
                payload={
                    "stage": stage.value,
                    "adapter_id": result.adapter_id,
                    "result": result.to_dict(),
                    "artifact_ids": artifact_ids,
                },
                state_updates=updates,
            )
