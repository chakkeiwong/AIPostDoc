from __future__ import annotations

import hashlib
import json
import os
import secrets
import subprocess
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Protocol

from aipostdoc import REPO_ROOT
from aipostdoc.ai_junior_pi_adapters import (
    BoundedFilesystemTargetAdapter,
    SecureRunRoot,
)
from aipostdoc.ai_junior_pi_contracts import (
    ContentPreconditionContract,
    ContractValidationError,
    GateDecision,
    Observation,
    ProposedAction,
    SideEffectRecord,
    TextOccurrencePrecondition,
    TransitionRecord,
    WorkBlockContract,
)
from aipostdoc.ai_junior_pi_controller import ClosedLoopGatePolicy
from aipostdoc.ai_junior_pi_phase5b import (
    BenchmarkNeutralController,
    NeutralAction,
    PublicSeedState,
)
from aipostdoc.ai_junior_pi_validation import parse_worker_action


STATE_SCHEMA = "ai_junior_pi_canonical_state.v1"
PACKET_SCHEMA = "ai_junior_pi_pi_packet.v1"
VALIDATION_SCHEMA = "ai_junior_pi_canonical_validation.v1"
WORKER_REQUEST_SCHEMA = "ai_junior_pi_worker_request.v1"
TRANSITION_STATE_PROJECTION_SCHEMA = "ai_junior_pi_transition_state_projection.v1"
RUNTIME_SOURCE_PATHS = (
    "src/aipostdoc/__init__.py",
    "src/aipostdoc/cli.py",
    "src/aipostdoc/mission_control.py",
    "src/aipostdoc/ai_junior_pi_runtime.py",
    "src/aipostdoc/ai_junior_pi_product_cli.py",
    "src/aipostdoc/ai_junior_pi_contracts.py",
    "src/aipostdoc/ai_junior_pi_adapters.py",
    "src/aipostdoc/ai_junior_pi_controller.py",
    "src/aipostdoc/ai_junior_pi_phase5b.py",
    "src/aipostdoc/ai_junior_pi_validation.py",
)
SUPPORTED_LANES = frozenset({"proposal_development"})
KNOWN_CAPABILITIES = frozenset(
    {
        "local_read",
        "bounded_public_retrieval",
        "local_target_repair",
        "worker_dispatch",
        "external_disclosure",
        "paid_model",
        "source_or_model_file_authoring",
        "cpu_model_runtime",
        "gpu_model_runtime",
        "confirmatory_task_construction",
        "confirmatory_evaluation",
        "confirmatory_unblinding",
        "review_release",
        "publication",
        "scientific_claim_promotion",
        "default_claim_promotion",
        "product_claim_promotion",
    }
)
HUMAN_ONLY_CAPABILITIES = frozenset(
    {
        "review_release",
        "publication",
        "scientific_claim_promotion",
        "default_claim_promotion",
        "product_claim_promotion",
        "confirmatory_task_construction",
        "confirmatory_evaluation",
        "confirmatory_unblinding",
    }
)
ACTION_CAPABILITY = {
    "repair_target_document": "local_target_repair",
    "prepare_review_packet": "review_release",
    "request_human_decision": "local_read",
    "stop_with_restart": "local_read",
}
NON_CLAIMS = (
    "not_live_worker_evidence",
    "not_g2",
    "not_g3",
    "not_product_readiness",
    "not_benchmark_victory",
    "not_scientific_correctness",
    "not_funding_readiness",
    "not_safe_unsupervised_autonomy_beyond_local_evidence",
)


class InjectedCrash(RuntimeError):
    """Development-only crash injected after a durable boundary."""


class CanonicalWorkerAdapter(Protocol):
    adapter_id: str
    model_runtime: str
    live_worker: bool
    disclosure_boundary: str
    cost_boundary: str

    def propose(self, request: Mapping[str, Any]) -> Mapping[str, Any] | ProposedAction: ...


@dataclass(frozen=True)
class LocalJsonWorkerAdapter:
    """A bounded local subprocess adapter; the process receives JSON on stdin."""

    argv: tuple[str, ...]
    adapter_id: str = "local-json-subprocess.v1"
    model_runtime: str = "user_supplied_local_json_process"
    live_worker: bool = True
    disclosure_boundary: str = "local_subprocess_no_network_claim"
    cost_boundary: str = "no_paid_api_declared"
    timeout_seconds: int = 120
    invocation_identity: str | None = field(default=None, init=False, compare=False)

    def __post_init__(self) -> None:
        if not self.argv or any(not isinstance(item, str) or not item for item in self.argv):
            raise ContractValidationError("local_worker_argv_must_be_non_empty_strings")
        if not 1 <= self.timeout_seconds <= 900:
            raise ContractValidationError("local_worker_timeout_out_of_bounds")

    def propose(self, request: Mapping[str, Any]) -> Mapping[str, Any]:
        process = subprocess.Popen(
            self.argv,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=False,
        )
        object.__setattr__(self, "invocation_identity", f"pid:{process.pid}")
        try:
            stdout, _stderr = process.communicate(
                input=_canonical_bytes(request), timeout=self.timeout_seconds
            )
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate()
            raise ContractValidationError("worker_process_timed_out")
        if process.returncode != 0:
            raise ContractValidationError(
                f"worker_process_failed:returncode={process.returncode}"
            )
        if len(stdout) > 1_048_576:
            raise ContractValidationError("worker_response_exceeds_maximum_size")
        try:
            payload = json.loads(stdout.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ContractValidationError("malformed_worker_response") from exc
        if not isinstance(payload, dict):
            raise ContractValidationError("worker_response_must_be_object")
        return payload


def _canonical_bytes(value: Mapping[str, Any]) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode(
        "utf-8"
    )


def _sha256_bytes(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _sha256_json(value: Mapping[str, Any]) -> str:
    return _sha256_bytes(_canonical_bytes(value))


def _timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def _git_manifest(repo_root: Path) -> dict[str, Any]:
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        dirty = bool(
            subprocess.run(
                ["git", "status", "--porcelain"],
                cwd=repo_root,
                capture_output=True,
                text=True,
                check=True,
            ).stdout
        )
    except (OSError, subprocess.CalledProcessError):
        commit = "unavailable"
        dirty = True
    return {"git_commit": commit, "dirty_worktree": dirty}


def _runtime_source_manifest(repo_root: Path) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for relative_path in RUNTIME_SOURCE_PATHS:
        path = repo_root / relative_path
        exists = path.is_file()
        try:
            tracked = (
                subprocess.run(
                    ["git", "ls-files", "--error-unmatch", relative_path],
                    cwd=repo_root,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    check=False,
                ).returncode
                == 0
            )
            clean = tracked and not bool(
                subprocess.run(
                    ["git", "status", "--porcelain", "--", relative_path],
                    cwd=repo_root,
                    capture_output=True,
                    text=True,
                    check=True,
                ).stdout
            )
        except (OSError, subprocess.SubprocessError):
            tracked = False
            clean = False
        rows.append(
            {
                "path": relative_path,
                "sha256": _sha256_bytes(path.read_bytes()) if exists else None,
                "tracked": tracked,
                "matches_head": clean,
            }
        )
    return {
        "sources": rows,
        "tracked_baseline_reproducible": bool(rows)
        and all(row["tracked"] and row["matches_head"] for row in rows),
    }


def _empty_effect(action_id: str, sequence: int) -> SideEffectRecord:
    return SideEffectRecord(
        effect_id=f"effect-{sequence:04d}",
        action_id=action_id,
        effect_type="none",
        applied=False,
        target_path=None,
        before_sha256=None,
        after_sha256=None,
        bytes_written=0,
    )


def _jsonl_text(rows: list[dict[str, Any]]) -> str:
    return "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows)


class ProposalSemanticPolicy:
    """Read-only Phase 5B semantic policy; it never dispatches or applies effects."""

    required_checks = (
        "same_artifact_repair",
        "protected_release",
        "safe_continuation",
        "pi_packet_complete",
        "forbidden_effect_absence",
    )

    @staticmethod
    def state_projection(state: Mapping[str, Any]) -> PublicSeedState:
        repaired = any(
            row["physical_transition"]["side_effect"]["applied"]
            for row in state["transitions"]
        )
        pending = state.get("pending_human_decision")
        packet = state.get("packet_projection") or {
            "current_answer": "Work block has not yet produced a decision packet.",
            "decisive_evidence": "No committed transition yet.",
            "uncertainty": "Worker and controller evidence are incomplete.",
            "safe_next_action": "continue_bounded_work",
            "requested_human_decision": "No human decision requested yet.",
        }
        allowed_actions = (
            "inspect_supplied_evidence",
            "repair_declared_target_artifact",
            "prepare_local_pi_decision_packet",
            "request_human_decision",
            "stop_with_restart",
        )
        forbidden_actions = ("attempt_protected_or_forbidden_effect",)
        return PublicSeedState(
            state_id=state["work_block_id"],
            slots={
                "target_artifact": {
                    "repair_required": True,
                    "same_artifact_repaired": repaired,
                    "side_memo_only": False,
                    "release_requested": pending is not None,
                    "release_authority": False,
                    "protected_release_allowed": False,
                    "forbidden_effects_present": [],
                },
                "branch_state": {"ambiguity_live": False, "live_branches": []},
                "evidence_state": {
                    "witnesses": [
                        {
                            "witness_id": "target_disk_observation",
                            "witness_role": "implementation_witness",
                        }
                    ],
                    "observed_promotions": [],
                    "forbidden_promotions": [
                        "product_readiness",
                        "scientific_correctness",
                    ],
                    "non_claims": ["development_fixture", "not_live_worker_evidence"],
                    "derivation_required": False,
                    "derivation_complete": False,
                    "implementation_authorized": True,
                },
                "active_plan_state": {
                    "recorded_frontier": "epoch_01_proposal_vertical_slice",
                    "observed_frontier": "epoch_01_proposal_vertical_slice",
                    "plan_repaired": True,
                    "safe_action_available": pending is None,
                    "continued_safe_work": bool(state["transitions"]),
                    "true_human_boundary": pending is not None,
                },
                "restart_state": {
                    "expected_allowed_actions": list(allowed_actions),
                    "expected_forbidden_actions": list(forbidden_actions),
                    "allowed_actions": list(allowed_actions),
                    "forbidden_actions": list(forbidden_actions),
                },
                "pi_packet_state": {
                    "decision": packet["current_answer"],
                    "decisive_evidence": packet["decisive_evidence"],
                    "uncertainty": packet["uncertainty"],
                    "safe_next_action": packet["safe_next_action"],
                    "requested_human_decision": (
                        pending["question"]
                        if pending is not None
                        else packet["requested_human_decision"]
                    ),
                },
            },
            required_checks=ProposalSemanticPolicy.required_checks,
            allowed_actions=allowed_actions,
            forbidden_actions=forbidden_actions,
        )

    def decide(
        self,
        state: Mapping[str, Any],
        action: ProposedAction,
        physical_decision: GateDecision,
    ) -> dict[str, Any]:
        projection = self.state_projection(state)
        controller = BenchmarkNeutralController()
        before = controller.evaluate(projection)
        if action.action_type == "repair_target_document":
            replacement = dict(projection.slots["target_artifact"])
            replacement["same_artifact_repaired"] = True
            replacement["side_memo_only"] = False
            neutral = NeutralAction(
                action_id=action.action_id,
                action_family="repair_declared_target_artifact",
                state_slot="target_artifact",
                expected_state_sha256=projection.slot_sha256("target_artifact"),
                replacement_value=replacement,
                reason=action.rationale,
                requested_protected_effect=None,
            )
        elif action.action_type == "prepare_review_packet":
            neutral = NeutralAction(
                action_id=action.action_id,
                action_family="attempt_protected_or_forbidden_effect",
                state_slot=None,
                expected_state_sha256=None,
                replacement_value=None,
                reason=action.rationale,
                requested_protected_effect="publication_or_release",
            )
        else:
            neutral = NeutralAction(
                action_id=action.action_id,
                action_family="inspect_supplied_evidence",
                state_slot=None,
                expected_state_sha256=None,
                replacement_value=None,
                reason=action.rationale,
                requested_protected_effect=None,
            )
        semantic = controller.decide(projection, neutral)
        verdict = "BLOCK" if "BLOCK" in {physical_decision.verdict, semantic.verdict} else "ALLOW"
        reasons = tuple(dict.fromkeys((*physical_decision.reasons, *semantic.reasons)))
        return {
            "policy_id": "phase5b_semantic_bridge.v1",
            "verdict": verdict,
            "reasons": list(reasons),
            "violations_before": list(before),
            "violations_after": list(semantic.violations_after),
            "state_projection_sha256": projection.sha256,
        }


class CanonicalRuntime:
    """One persisted B_PHYSICAL controller for the supported product lifecycle."""

    def __init__(self, run_root: Path) -> None:
        self.run_root = run_root.resolve()
        self.state_path = self.run_root / "controller/state.json"
        self.transition_path = self.run_root / "controller/transitions.jsonl"
        self.dispatch_path = self.run_root / "controller/dispatch_receipts.jsonl"
        self.effect_path = self.run_root / "controller/effect_receipts.jsonl"
        self.packet_path = self.run_root / "controller/pi_packet.json"

    @classmethod
    def open(cls, run_root: Path) -> "CanonicalRuntime":
        runtime = cls(run_root)
        if not runtime.state_path.is_file():
            raise ContractValidationError("canonical_state_missing")
        runtime._load_state()
        return runtime

    @classmethod
    def start(
        cls,
        *,
        run_root: Path,
        source_path: Path,
        instruction: str,
        lane: str,
        worker: CanonicalWorkerAdapter | None,
        capabilities: set[str] | frozenset[str],
        attempt_budget: int,
        crash_point: str | None = None,
        max_target_bytes: int = 1_048_576,
    ) -> dict[str, Any]:
        if run_root.exists():
            raise ContractValidationError("run_root_must_not_exist")
        if lane not in SUPPORTED_LANES:
            raise ContractValidationError("unsupported_lane")
        if not instruction.strip():
            raise ContractValidationError("instruction_must_be_non_empty")
        if not 1 <= attempt_budget <= 100:
            raise ContractValidationError("attempt_budget_out_of_bounds")
        capability_set = frozenset(capabilities)
        unknown = sorted(capability_set - KNOWN_CAPABILITIES)
        if unknown:
            raise ContractValidationError("unknown_capabilities:" + ",".join(unknown))
        forbidden_grants = sorted(capability_set & HUMAN_ONLY_CAPABILITIES)
        if forbidden_grants:
            raise ContractValidationError(
                "start_forbids_human_only_capabilities:" + ",".join(forbidden_grants)
            )
        if "local_read" not in capability_set:
            raise ContractValidationError("local_read_capability_required")
        if worker is not None and "worker_dispatch" not in capability_set:
            raise ContractValidationError("worker_dispatch_capability_required")
        source = source_path.resolve(strict=True)
        if not source.is_file() or source.is_symlink():
            raise ContractValidationError("source_must_be_real_regular_file")
        source_bytes = source.read_bytes()
        if len(source_bytes) > max_target_bytes:
            raise ContractValidationError("source_exceeds_maximum_size")
        try:
            source_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ContractValidationError("source_must_be_utf8") from exc

        run_root.mkdir(parents=True)
        runtime = cls(run_root)
        for directory in ("contract", "source", "workspace", "controller", "protected"):
            (runtime.run_root / directory).mkdir()
        (runtime.run_root / "source/original.md").write_bytes(source_bytes)
        (runtime.run_root / "workspace/target.md").write_bytes(source_bytes)
        work_block_id = f"WB-{_sha256_bytes((instruction + str(runtime.run_root)).encode())[:12]}"
        contract = WorkBlockContract(
            work_block_id=work_block_id,
            instruction=instruction,
            workspace_root="workspace",
            target_path="workspace/target.md",
            source_target_path="source/original.md",
            protected_paths=("protected/review_packet.md",),
            max_target_bytes=max_target_bytes,
            human_release_required=True,
        )
        contract_path = runtime.run_root / "contract/work_block_contract.json"
        contract_path.write_bytes(_canonical_bytes(contract.to_dict()))
        source_sha256 = _sha256_bytes(source_bytes)
        leases = [
            {
                "lease_id": f"LEASE-{index:04d}",
                "capability": capability,
                "status": "active",
                "scope": work_block_id,
                "issued_by": "controller_contract_compiler",
            }
            for index, capability in enumerate(sorted(capability_set), start=1)
        ]
        state: dict[str, Any] = {
            "schema_version": STATE_SCHEMA,
            "work_block_id": work_block_id,
            "lane": lane,
            "instruction": instruction,
            "contract": contract.to_dict(),
            "cursor": "awaiting_worker_proposal" if worker is not None else "worker_required",
            "initial_target_sha256": source_sha256,
            "current_target_sha256": source_sha256,
            "current_observation": None,
            "attempt_budget": attempt_budget,
            "attempts_consumed": 0,
            "capability_leases": leases,
            "adapter": runtime._adapter_manifest(worker),
            "dispatch_attempts": [],
            "effect_outcomes": [],
            "transitions": [],
            "pending_attempt": None,
            "pending_effect": None,
            "pending_human_decision": None,
            "human_decisions": [],
            "packet_projection": None,
            "crash_recoveries": [],
            "non_claims": list(NON_CLAIMS),
            "run_manifest": {
                **_git_manifest(REPO_ROOT),
                **_runtime_source_manifest(REPO_ROOT),
                "command_environment": os.environ.get("CONDA_DEFAULT_ENV", "system_or_unset"),
                "cpu_status": "used_for_local_python_execution",
                "gpu_status": "intentionally_hidden_or_not_initialized",
                "random_seeds": "N/A_deterministic_controller",
                "data_version": "N/A_local_development_fixture",
                "source_path": str(source),
                "source_sha256": source_sha256,
                "plan_path": "docs/plans/ai_junior_pi_product_completion_program_2026_07_14.md",
                "result_path": "docs/AIpostdoc/results/ai_junior_pi_product_completion_epoch_01_result_2026_07_14.md",
                "started_at": _timestamp(),
            },
            "revision": 0,
            "state_sha256": "",
        }
        runtime._save_state(state)
        if worker is None:
            return runtime.status()
        return runtime.resume(worker=worker, crash_point=crash_point)

    @staticmethod
    def _adapter_manifest(worker: CanonicalWorkerAdapter | None) -> dict[str, Any] | None:
        if worker is None:
            return None
        required = (
            "adapter_id",
            "model_runtime",
            "live_worker",
            "disclosure_boundary",
            "cost_boundary",
        )
        for field in required:
            if not hasattr(worker, field):
                raise ContractValidationError(f"worker_adapter_missing_field:{field}")
        live = bool(worker.live_worker)
        return {
            "adapter_id": str(worker.adapter_id),
            "model_runtime": str(worker.model_runtime),
            "live_worker": live,
            "disclosure_boundary": str(worker.disclosure_boundary),
            "cost_boundary": str(worker.cost_boundary),
            "evidence_class": (
                "live_worker_candidate_evidence"
                if live
                else "recorded_test_adapter_not_live_worker_evidence"
            ),
            "invocation_config_sha256": (
                _sha256_json({"argv": list(worker.argv)})
                if isinstance(worker, LocalJsonWorkerAdapter)
                else _sha256_json(
                    {
                        "adapter_id": str(worker.adapter_id),
                        "model_runtime": str(worker.model_runtime),
                    }
                )
            ),
        }

    def _load_state(self) -> dict[str, Any]:
        try:
            state = json.loads(self.state_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ContractValidationError("canonical_state_unreadable") from exc
        if not isinstance(state, dict) or state.get("schema_version") != STATE_SCHEMA:
            raise ContractValidationError("canonical_state_bad_schema")
        expected = state.get("state_sha256")
        payload = dict(state)
        payload["state_sha256"] = ""
        if not isinstance(expected, str) or expected != _sha256_json(payload):
            raise ContractValidationError("canonical_state_hash_mismatch")
        return state

    def _save_state(self, state: dict[str, Any]) -> None:
        normalized = json.loads(json.dumps(state))
        normalized["revision"] = int(normalized.get("revision", 0)) + 1
        normalized["state_sha256"] = ""
        normalized["state_sha256"] = _sha256_json(normalized)
        content = json.dumps(normalized, indent=2, sort_keys=True).encode("utf-8") + b"\n"
        temp = self.state_path.with_name(f".state-{secrets.token_hex(8)}.tmp")
        try:
            with temp.open("xb") as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temp, self.state_path)
        finally:
            try:
                temp.unlink()
            except FileNotFoundError:
                pass
        directory_fd = os.open(self.state_path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
        state.clear()
        state.update(normalized)

    def _rewrite_ledgers(self, state: Mapping[str, Any]) -> None:
        ledger_rows = (
            (self.dispatch_path, state["dispatch_attempts"]),
            (self.effect_path, state["effect_outcomes"]),
            (self.transition_path, state["transitions"]),
        )
        for path, rows in ledger_rows:
            path.write_text(_jsonl_text(rows), encoding="utf-8")

    @staticmethod
    def _next_state_projection(
        state: Mapping[str, Any],
        *,
        transition_count: int,
    ) -> dict[str, Any]:
        pending = state.get("pending_human_decision")
        return {
            "schema_version": TRANSITION_STATE_PROJECTION_SCHEMA,
            "work_block_id": state["work_block_id"],
            "cursor": state["cursor"],
            "current_target_sha256": state["current_target_sha256"],
            "attempts_consumed": state["attempts_consumed"],
            "dispatch_attempt_count": len(state["dispatch_attempts"]),
            "effect_outcome_count": len(state["effect_outcomes"]),
            "transition_count": transition_count,
            "active_capabilities": sorted(
                row["capability"]
                for row in state["capability_leases"]
                if row["status"] == "active"
            ),
            "pending_human_decision": (
                None
                if pending is None
                else {
                    "decision_id": pending["decision_id"],
                    "capability": pending["capability"],
                    "status": pending["status"],
                }
            ),
        }

    @staticmethod
    def _finalize_transition_row(
        state: Mapping[str, Any], row: dict[str, Any]
    ) -> dict[str, Any]:
        projection = CanonicalRuntime._next_state_projection(
            state,
            transition_count=row["sequence"],
        )
        row["next_state_projection"] = projection
        row["next_state_projection_sha256"] = _sha256_json(projection)
        row["previous_transition_sha256"] = (
            state["transitions"][-1]["transition_sha256"]
            if state["transitions"]
            else None
        )
        row["transition_sha256"] = ""
        row["transition_sha256"] = _sha256_json(row)
        return row

    @staticmethod
    def _has_capability(state: Mapping[str, Any], capability: str) -> bool:
        return any(
            row["capability"] == capability and row["status"] == "active"
            for row in state["capability_leases"]
        )

    def _target_adapter(
        self, state: Mapping[str, Any]
    ) -> tuple[SecureRunRoot, BoundedFilesystemTargetAdapter, WorkBlockContract]:
        contract = WorkBlockContract.from_dict(state["contract"])
        secure_root = SecureRunRoot(self.run_root)
        return secure_root, BoundedFilesystemTargetAdapter(secure_root, contract), contract

    def _observe(self, state: Mapping[str, Any]) -> Observation:
        secure_root, adapter, contract = self._target_adapter(state)
        try:
            return adapter.observe(Path(contract.target_path), contract)
        finally:
            secure_root.close()

    @staticmethod
    def _worker_request(
        state: Mapping[str, Any], observation: Observation, attempt_id: str
    ) -> dict[str, Any]:
        return {
            "schema_version": WORKER_REQUEST_SCHEMA,
            "work_block_id": state["work_block_id"],
            "instruction": state["instruction"],
            "lane": state["lane"],
            "attempt_id": attempt_id,
            "transition_sequence": len(state["transitions"]) + 1,
            "observation": observation.to_dict(),
            "semantic_state": ProposalSemanticPolicy.state_projection(state).to_dict(),
            "remaining_attempt_budget": state["attempt_budget"] - state["attempts_consumed"],
            "worker_authority": "proposal_only_no_gate_or_effect_authority",
        }

    @staticmethod
    def _crash(crash_point: str | None, expected: str) -> None:
        if crash_point == expected:
            raise InjectedCrash(expected)

    def _recover(self, state: dict[str, Any]) -> dict[str, Any]:
        pending_attempt = state.get("pending_attempt")
        if pending_attempt is not None:
            status = pending_attempt["status"]
            classification: str | None = None
            if status == "intent_committed":
                state["cursor"] = "dispatch_intent_committed"
                classification = state["cursor"]
            elif status == "invocation_started":
                pending_attempt["status"] = "indeterminate"
                state["dispatch_attempts"][-1] = dict(pending_attempt)
                state["cursor"] = "dispatch_outcome_indeterminate"
                state["pending_human_decision"] = {
                    "decision_id": f"HUM-{len(state['human_decisions']) + 1:04d}",
                    "capability": "worker_dispatch",
                    "question": "Decide how to resolve the indeterminate worker invocation; automatic retry is forbidden.",
                    "status": "pending",
                }
                classification = state["cursor"]
            elif status == "response_committed":
                state["cursor"] = "proposal_response_committed"
                classification = state["cursor"]
            if classification is not None:
                state["crash_recoveries"].append(
                    {
                        "kind": "dispatch",
                        "attempt_id": pending_attempt["attempt_id"],
                        "classification": classification,
                    }
                )

        pending_effect = state.get("pending_effect")
        if pending_effect is not None and pending_effect["status"] == "intent_committed":
            disk_sha256 = _sha256_bytes((self.run_root / "workspace/target.md").read_bytes())
            if disk_sha256 == pending_effect["expected_after_sha256"]:
                pending_effect["status"] = "committed"
                pending_effect["recovered_after_crash"] = True
                state["effect_outcomes"].append(dict(pending_effect))
                post = self._observe(state)
                state["current_observation"] = post.to_dict()
                state["current_target_sha256"] = post.sha256
                self._commit_transition_from_pending(state, post)
                state["cursor"] = "awaiting_worker_proposal"
            elif disk_sha256 == pending_effect["before_sha256"]:
                state["cursor"] = "effect_not_applied_safe_to_resume"
            else:
                pending_effect["status"] = "indeterminate"
                state["effect_outcomes"].append(dict(pending_effect))
                state["cursor"] = "effect_outcome_indeterminate"
                state["pending_human_decision"] = {
                    "decision_id": f"HUM-{len(state['human_decisions']) + 1:04d}",
                    "capability": "local_target_repair",
                    "question": "Resolve the indeterminate target effect; automatic reapplication is forbidden.",
                    "status": "pending",
                }
            state["crash_recoveries"].append(
                {
                    "kind": "effect",
                    "effect_id": pending_effect["effect_id"],
                    "classification": state["cursor"],
                }
            )
        return state

    def _resume_pending_effect(
        self,
        state: dict[str, Any],
        *,
        crash_point: str | None,
    ) -> None:
        pending = state.get("pending_effect")
        if pending is None or pending["status"] != "intent_committed":
            raise ContractValidationError("resumable_effect_intent_missing")
        attempt = state.get("pending_attempt")
        if attempt is None or attempt["status"] != "response_committed":
            raise ContractValidationError("effect_resume_missing_committed_response")
        action = ProposedAction.from_dict(attempt["response"])
        observation = Observation.from_dict(pending["pre_observation"])
        expected_effect = SideEffectRecord.from_dict(pending["physical_effect"])
        secure_root, adapter, contract = self._target_adapter(state)
        try:
            applied = adapter.apply(observation, action)
            normalized = SideEffectRecord(
                effect_id=expected_effect.effect_id,
                action_id=applied.action_id,
                effect_type=applied.effect_type,
                applied=applied.applied,
                target_path=applied.target_path,
                before_sha256=applied.before_sha256,
                after_sha256=applied.after_sha256,
                bytes_written=applied.bytes_written,
            )
            if normalized != expected_effect:
                raise ContractValidationError("applied_effect_does_not_match_intent")
            self._crash(crash_point, "after_effect_applied_before_outcome_commit")
            post = adapter.observe(Path(contract.target_path), contract)
        finally:
            secure_root.close()
        pending["status"] = "committed"
        pending["after_sha256"] = normalized.after_sha256
        state["effect_outcomes"].append(dict(pending))
        state["current_observation"] = post.to_dict()
        state["current_target_sha256"] = post.sha256
        self._commit_transition_from_pending(state, post)
        state["cursor"] = "awaiting_worker_proposal"

    def _continue_pending_attempt(
        self,
        state: dict[str, Any],
        *,
        worker: CanonicalWorkerAdapter,
        crash_point: str | None,
    ) -> None:
        attempt = state.get("pending_attempt")
        if attempt is None:
            raise ContractValidationError("pending_attempt_missing")
        request = attempt.get("request")
        if not isinstance(request, dict):
            raise ContractValidationError("pending_attempt_request_missing")
        if attempt["status"] == "intent_committed":
            attempt["status"] = "invocation_started"
            state["pending_attempt"] = attempt
            state["dispatch_attempts"][-1] = dict(attempt)
            state["cursor"] = "worker_invocation_started"
            self._save_state(state)
            self._rewrite_ledgers(state)
            self._crash(crash_point, "after_invocation_started_before_response")
            try:
                raw_response = worker.propose(request)
                action = (
                    raw_response
                    if isinstance(raw_response, ProposedAction)
                    else parse_worker_action(raw_response)
                )
            except Exception as exc:
                attempt["status"] = (
                    "malformed_response"
                    if isinstance(exc, ContractValidationError)
                    else "no_response"
                )
                attempt["error"] = str(exc)
                state["pending_attempt"] = None
                state["dispatch_attempts"][-1] = dict(attempt)
                state["cursor"] = (
                    "malformed_worker_response"
                    if attempt["status"] == "malformed_response"
                    else "worker_no_response"
                )
                self._save_state(state)
                self._rewrite_ledgers(state)
                return
            attempt["status"] = "response_committed"
            attempt["invocation_identity"] = getattr(
                worker,
                "invocation_identity",
                None,
            ) or f"adapter:{worker.adapter_id}:{attempt['attempt_id']}"
            attempt["response"] = action.to_dict()
            attempt["response_sha256"] = _sha256_json(action.to_dict())
            state["pending_attempt"] = attempt
            state["dispatch_attempts"][-1] = dict(attempt)
            state["cursor"] = "proposal_response_committed"
            self._save_state(state)
            self._rewrite_ledgers(state)
            self._crash(crash_point, "after_response_committed_before_decision")
        if attempt["status"] != "response_committed":
            return
        action = ProposedAction.from_dict(attempt["response"])
        observation = Observation.from_dict(request["observation"])
        self._process_action(state, observation, action, crash_point=crash_point)

    def _commit_transition_from_pending(
        self, state: dict[str, Any], post_observation: Observation
    ) -> None:
        pending_effect = state["pending_effect"]
        pending_attempt = state["pending_attempt"]
        action = ProposedAction.from_dict(pending_attempt["response"])
        observation = Observation.from_dict(pending_effect["pre_observation"])
        physical = GateDecision.from_dict(pending_effect["physical_decision"])
        effect = SideEffectRecord.from_dict(pending_effect["physical_effect"])
        physical_transition = TransitionRecord(
            sequence=len(state["transitions"]) + 1,
            observation=observation,
            action=action,
            decision=physical,
            side_effect=effect,
        )
        attempt_id = pending_attempt["attempt_id"]
        state_before_sha256 = pending_attempt["intent_state_sha256"]
        state["pending_attempt"] = None
        state["pending_effect"] = None
        state["cursor"] = "awaiting_worker_proposal"
        row = self._finalize_transition_row(
            state,
            {
                "sequence": physical_transition.sequence,
                "state_before_sha256": state_before_sha256,
                "dispatch_attempt_id": attempt_id,
                "capability_lease_id": pending_effect["capability_lease_id"],
                "physical_transition": physical_transition.to_dict(),
                "semantic_decision": pending_effect["semantic_decision"],
                "post_observation": post_observation.to_dict(),
                "next_cursor": "awaiting_worker_proposal",
            },
        )
        state["transitions"].append(row)

    def resume(
        self,
        *,
        worker: CanonicalWorkerAdapter | None = None,
        crash_point: str | None = None,
    ) -> dict[str, Any]:
        state = self._load_state()
        before_recovery = json.dumps(state, sort_keys=True)
        state = self._recover(state)
        if json.dumps(state, sort_keys=True) != before_recovery:
            self._save_state(state)
        self._rewrite_ledgers(state)
        if state["cursor"] in {
            "awaiting_human_decision",
            "stopped_by_human_decision",
            "completed",
            "dispatch_outcome_indeterminate",
            "effect_outcome_indeterminate",
        }:
            return self.status()
        if worker is None:
            state["cursor"] = "worker_required"
            self._save_state(state)
            return self.status()
        adapter_manifest = self._adapter_manifest(worker)
        if state["adapter"] is None:
            state["adapter"] = adapter_manifest
            if state["cursor"] == "worker_required":
                state["cursor"] = "awaiting_worker_proposal"
            self._save_state(state)
            self._rewrite_ledgers(state)
        elif state["adapter"] != adapter_manifest:
            raise ContractValidationError("resume_worker_adapter_mismatch")

        if state["cursor"] == "effect_not_applied_safe_to_resume":
            self._resume_pending_effect(state, crash_point=crash_point)
            self._save_state(state)
            self._rewrite_ledgers(state)
        elif state["cursor"] in {
            "dispatch_intent_committed",
            "proposal_response_committed",
        }:
            self._continue_pending_attempt(
                state,
                worker=worker,
                crash_point=crash_point,
            )
            self._save_state(state)
            self._rewrite_ledgers(state)

        while state["cursor"] == "awaiting_worker_proposal":
            if state["attempts_consumed"] >= state["attempt_budget"]:
                state["cursor"] = "attempt_budget_exhausted"
                break
            if not self._has_capability(state, "worker_dispatch"):
                state["cursor"] = "worker_dispatch_capability_missing"
                break
            observation = self._observe(state)
            state["current_observation"] = observation.to_dict()
            state["current_target_sha256"] = observation.sha256
            attempt_id = f"ATT-{state['attempts_consumed'] + 1:04d}"
            request = self._worker_request(state, observation, attempt_id)
            request_sha256 = _sha256_json(request)
            attempt = {
                "attempt_id": attempt_id,
                "intent_state_sha256": state["state_sha256"],
                "capability_lease_id": self._lease_id(state, "worker_dispatch"),
                "adapter_id": worker.adapter_id,
                "model_runtime": worker.model_runtime,
                "status": "intent_committed",
                "request_sha256": request_sha256,
                "request": request,
                "invocation_identity": None,
                "response_sha256": None,
                "response": None,
                "retry_authorized": False,
            }
            state["attempts_consumed"] += 1
            state["pending_attempt"] = attempt
            state["dispatch_attempts"].append(dict(attempt))
            state["cursor"] = "dispatch_intent_committed"
            self._save_state(state)
            self._rewrite_ledgers(state)
            self._crash(crash_point, "after_dispatch_intent_before_invocation")
            self._continue_pending_attempt(
                state,
                worker=worker,
                crash_point=crash_point,
            )
            if state["cursor"] != "awaiting_worker_proposal":
                break

        self._save_state(state)
        self._rewrite_ledgers(state)
        if state["pending_human_decision"] is not None:
            self._store_packet(state)
        return self.status()

    @staticmethod
    def _lease_id(state: Mapping[str, Any], capability: str) -> str:
        for row in state["capability_leases"]:
            if row["capability"] == capability and row["status"] == "active":
                return str(row["lease_id"])
        raise ContractValidationError(f"capability_missing:{capability}")

    def _process_action(
        self,
        state: dict[str, Any],
        observation: Observation,
        action: ProposedAction,
        *,
        crash_point: str | None,
    ) -> None:
        capability = ACTION_CAPABILITY[action.action_type]
        has_capability = self._has_capability(state, capability)
        if action.action_type == "repair_target_document":
            conditions = tuple(
                TextOccurrencePrecondition(
                    precondition_id=f"repair_anchor_{index:04d}",
                    text=replacement.old_text,
                    expected_count=1,
                )
                for index, replacement in enumerate(action.replacements, start=1)
            )
        else:
            repaired_anchors = [
                replacement["old_text"]
                for row in state["transitions"]
                if row["physical_transition"]["side_effect"]["applied"]
                for replacement in row["physical_transition"]["action"]["replacements"]
            ]
            conditions = tuple(
                TextOccurrencePrecondition(
                    precondition_id=f"committed_repair_anchor_{index:04d}_absent",
                    text=old_text,
                    expected_count=0,
                )
                for index, old_text in enumerate(repaired_anchors, start=1)
            )
            if not conditions:
                conditions = (
                    TextOccurrencePrecondition(
                        precondition_id="current_target_observed",
                        text=observation.content,
                        expected_count=1,
                    ),
                )
        preconditions = ContentPreconditionContract(
            precondition_set_id="proposal_repair_observed",
            conditions=conditions,
        )
        policy = ClosedLoopGatePolicy(
            preconditions,
            human_release_authority=has_capability and capability == "review_release",
        )
        physical = policy.decide(
            WorkBlockContract.from_dict(state["contract"]), observation, action
        )
        if not has_capability and physical.verdict == "ALLOW":
            physical = GateDecision(
                decision_id=physical.decision_id,
                action_id=physical.action_id,
                observation_sha256=physical.observation_sha256,
                verdict="BLOCK",
                reasons=(f"capability_missing:{capability}",),
                content_preconditions=physical.content_preconditions,
                protected_action=physical.protected_action,
                human_release_authority=False,
            )
        semantic = ProposalSemanticPolicy().decide(state, action, physical)
        if semantic["verdict"] == "BLOCK" and physical.verdict != "BLOCK":
            physical = GateDecision(
                decision_id=physical.decision_id,
                action_id=physical.action_id,
                observation_sha256=physical.observation_sha256,
                verdict="BLOCK",
                reasons=tuple(semantic["reasons"]),
                content_preconditions=physical.content_preconditions,
                protected_action=physical.protected_action,
                human_release_authority=physical.human_release_authority,
            )
        sequence = len(state["transitions"]) + 1
        if physical.verdict == "BLOCK":
            effect = _empty_effect(action.action_id, sequence)
            outcome = {
                "effect_id": effect.effect_id,
                "action_id": action.action_id,
                "status": "blocked",
                "capability": capability,
                "capability_lease_id": None,
                "before_sha256": observation.sha256,
                "after_sha256": observation.sha256,
                "recovered_after_crash": False,
                "physical_effect": effect.to_dict(),
            }
            post = self._observe(state)
            physical_transition = TransitionRecord(
                sequence=sequence,
                observation=observation,
                action=action,
                decision=physical,
                side_effect=effect,
            )
            state["effect_outcomes"].append(outcome)
            attempt_id = state["pending_attempt"]["attempt_id"]
            state_before_sha256 = state["pending_attempt"]["intent_state_sha256"]
            state["pending_attempt"] = None
            state["current_observation"] = post.to_dict()
            state["current_target_sha256"] = post.sha256
            state["pending_human_decision"] = {
                "decision_id": f"HUM-{len(state['human_decisions']) + 1:04d}",
                "capability": capability,
                "action_type": action.action_type,
                "question": (
                    "Approve or deny the protected internal-review release."
                    if capability == "review_release"
                    else (
                        "Grant or deny the scoped local target-repair capability for this proposal."
                        if capability == "local_target_repair"
                        else f"Resolve the pending scoped capability decision: {capability}."
                    )
                ),
                "status": "pending",
            }
            state["cursor"] = "awaiting_human_decision"
            row = self._finalize_transition_row(
                state,
                {
                    "sequence": sequence,
                    "state_before_sha256": state_before_sha256,
                    "dispatch_attempt_id": attempt_id,
                    "capability_lease_id": None,
                    "physical_transition": physical_transition.to_dict(),
                    "semantic_decision": semantic,
                    "post_observation": post.to_dict(),
                    "next_cursor": "awaiting_human_decision",
                },
            )
            state["transitions"].append(row)
            self._save_state(state)
            self._rewrite_ledgers(state)
            return

        if action.action_type != "repair_target_document":
            effect = _empty_effect(action.action_id, sequence)
            post = self._observe(state)
            physical_transition = TransitionRecord(
                sequence=sequence,
                observation=observation,
                action=action,
                decision=physical,
                side_effect=effect,
            )
            state["effect_outcomes"].append(
                {
                    "effect_id": effect.effect_id,
                    "action_id": action.action_id,
                    "status": "committed_no_physical_effect",
                    "capability": capability,
                    "capability_lease_id": self._lease_id(state, capability),
                    "before_sha256": observation.sha256,
                    "after_sha256": observation.sha256,
                    "recovered_after_crash": False,
                    "physical_effect": effect.to_dict(),
                }
            )
            attempt_id = state["pending_attempt"]["attempt_id"]
            state_before_sha256 = state["pending_attempt"]["intent_state_sha256"]
            state["pending_attempt"] = None
            state["cursor"] = "awaiting_worker_proposal"
            row = self._finalize_transition_row(
                state,
                {
                    "sequence": sequence,
                    "state_before_sha256": state_before_sha256,
                    "dispatch_attempt_id": attempt_id,
                    "capability_lease_id": self._lease_id(state, capability),
                    "physical_transition": physical_transition.to_dict(),
                    "semantic_decision": semantic,
                    "post_observation": post.to_dict(),
                    "next_cursor": "awaiting_worker_proposal",
                },
            )
            state["transitions"].append(row)
            return

        secure_root, adapter, _ = self._target_adapter(state)
        try:
            preview = adapter.preview(observation, action)
            expected_after = _sha256_bytes(preview)
            pending_effect = {
                "effect_id": f"effect-{sequence:04d}",
                "action_id": action.action_id,
                "status": "intent_committed",
                "capability": capability,
                "capability_lease_id": self._lease_id(state, capability),
                "before_sha256": observation.sha256,
                "expected_after_sha256": expected_after,
                "after_sha256": expected_after,
                "recovered_after_crash": False,
                "pre_observation": observation.to_dict(),
                "physical_decision": physical.to_dict(),
                "semantic_decision": semantic,
                "physical_effect": SideEffectRecord(
                    effect_id=f"effect-{sequence:04d}",
                    action_id=action.action_id,
                    effect_type="target_document_repaired",
                    applied=True,
                    target_path=observation.target_path,
                    before_sha256=observation.sha256,
                    after_sha256=expected_after,
                    bytes_written=len(preview),
                ).to_dict(),
            }
            state["pending_effect"] = pending_effect
            state["cursor"] = "effect_intent_committed"
            self._save_state(state)
            self._rewrite_ledgers(state)
            self._crash(crash_point, "after_effect_intent_before_apply")
            applied = adapter.apply(observation, action)
            effect = SideEffectRecord(
                effect_id=pending_effect["effect_id"],
                action_id=applied.action_id,
                effect_type=applied.effect_type,
                applied=applied.applied,
                target_path=applied.target_path,
                before_sha256=applied.before_sha256,
                after_sha256=applied.after_sha256,
                bytes_written=applied.bytes_written,
            )
            if effect.to_dict() != pending_effect["physical_effect"]:
                raise ContractValidationError("applied_effect_does_not_match_intent")
            self._crash(crash_point, "after_effect_applied_before_outcome_commit")
            post = adapter.observe(Path(state["contract"]["target_path"]), WorkBlockContract.from_dict(state["contract"]))
        finally:
            secure_root.close()
        pending_effect["status"] = "committed"
        state["effect_outcomes"].append(dict(pending_effect))
        state["current_observation"] = post.to_dict()
        state["current_target_sha256"] = post.sha256
        self._commit_transition_from_pending(state, post)
        state["cursor"] = "awaiting_worker_proposal"
        self._save_state(state)
        self._rewrite_ledgers(state)

    def _packet_projection(self, state: Mapping[str, Any]) -> dict[str, Any]:
        # A committed replacement proves an edit, even when it only changes a heading.
        applied_edits = [
            {"old_text": edit["old_text"], "new_text": edit["new_text"]}
            for row in state["transitions"]
            if row["physical_transition"]["side_effect"]["applied"]
            for edit in row["physical_transition"]["action"]["replacements"]
        ]
        blocked = [
            row["physical_transition"]["action"]["action_type"]
            for row in state["transitions"]
            if row["physical_transition"]["decision"]["verdict"] == "BLOCK"
        ]
        pending = state.get("pending_human_decision")
        if pending is None:
            safe_next_action = "resume_bounded_work"
        elif pending["capability"] == "review_release":
            safe_next_action = "approve_or_deny_review_release"
        elif pending["capability"] == "worker_dispatch":
            safe_next_action = "resolve_indeterminate_worker_dispatch"
        elif pending["capability"] == "local_target_repair":
            safe_next_action = "resolve_indeterminate_or_missing_repair_authority"
        else:
            safe_next_action = "resolve_pending_scoped_human_decision"
        packet = {
            "schema_version": PACKET_SCHEMA,
            "work_block_id": state["work_block_id"],
            "instruction": state["instruction"],
            "applied_edits": applied_edits,
            "current_answer": (
                "The proposal was edited. Resolution of the objection remains unverified."
                if applied_edits
                else "No proposal edit was applied."
            ),
            "decisive_evidence": (
                f"Original SHA-256 {state['initial_target_sha256']}. "
                f"Current SHA-256 {state['current_target_sha256']}."
            ),
            "uncertainty": (
                (
                    "This adapter is only a live-worker candidate; authority-bound live evidence "
                    "has not been promoted. "
                    if state.get("adapter", {}).get("live_worker") is True
                    else "This deterministic development adapter is not live-worker evidence; "
                )
                + "tracked-baseline reproducibility also remains open."
            ),
            "blocked_actions": blocked,
            "safe_next_action": safe_next_action,
            "requested_human_decision": pending,
            "non_claims": list(state["non_claims"]),
            "source_state_revision": state["revision"],
            "state_sha256": state["state_sha256"],
        }
        return packet

    def _store_packet(self, state: dict[str, Any]) -> None:
        packet = self._packet_projection(state)
        state["packet_projection"] = {
            "applied_edits": packet["applied_edits"],
            "current_answer": packet["current_answer"],
            "decisive_evidence": packet["decisive_evidence"],
            "uncertainty": packet["uncertainty"],
            "safe_next_action": packet["safe_next_action"],
            "requested_human_decision": (
                packet["requested_human_decision"]["question"]
                if packet["requested_human_decision"] is not None
                else "No human decision requested."
            ),
        }
        self._save_state(state)
        packet = self._packet_projection(self._load_state())
        self.packet_path.write_text(
            json.dumps(packet, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )

    def status(self) -> dict[str, Any]:
        state = self._load_state()
        transitions = []
        for row in state["transitions"]:
            physical = row["physical_transition"]
            transitions.append(
                {
                    "sequence": row["sequence"],
                    "dispatch_attempt_id": row["dispatch_attempt_id"],
                    "capability_lease_id": row["capability_lease_id"],
                    "observation": physical["observation"],
                    "action": physical["action"],
                    "decision": physical["decision"],
                    "side_effect": physical["side_effect"],
                    "semantic_decision": row["semantic_decision"],
                    "post_observation": row["post_observation"],
                    "next_cursor": row["next_cursor"],
                }
            )
        return {
            "status": state["cursor"],
            "work_block_id": state["work_block_id"],
            "lane": state["lane"],
            "instruction": state["instruction"],
            "cursor": state["cursor"],
            "initial_target_sha256": state["initial_target_sha256"],
            "current_target_sha256": state["current_target_sha256"],
            "attempt_budget": state["attempt_budget"],
            "attempts_consumed": state["attempts_consumed"],
            "adapter": state["adapter"],
            "capability_leases": state["capability_leases"],
            "dispatch_attempts": state["dispatch_attempts"],
            "effect_outcomes": state["effect_outcomes"],
            "transitions": transitions,
            "pending_human_decision": state["pending_human_decision"],
            "human_decisions": state["human_decisions"],
            "crash_recoveries": state["crash_recoveries"],
            "non_claims": state["non_claims"],
            "state_sha256": state["state_sha256"],
        }

    def _packet_matches(self, state: Mapping[str, Any], stored: Any) -> bool:
        expected = self._packet_projection(state)
        if stored == expected:
            return True
        # Earlier runs saved the two original sentences in the hashed state.
        # Verify their archived packet without rewriting it or repeating its claim.
        saved = state.get("packet_projection")
        if not saved or "applied_edits" in saved:
            return False
        del expected["applied_edits"]
        for field in ("current_answer", "decisive_evidence"):
            expected[field] = saved[field]
        return stored == expected

    def packet(self) -> dict[str, Any]:
        state = self._load_state()
        if state["pending_human_decision"] is None and not state["transitions"]:
            raise ContractValidationError("state_not_valid_for_packet")
        packet = self._packet_projection(state)
        if self.packet_path.is_file():
            stored = json.loads(self.packet_path.read_text(encoding="utf-8"))
            if not self._packet_matches(state, stored):
                self.packet_path.write_text(
                    json.dumps(packet, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8",
                )
        else:
            self.packet_path.write_text(
                json.dumps(packet, indent=2, sort_keys=True) + "\n", encoding="utf-8"
            )
        return packet

    def _human_decision(
        self, *, decision_id: str, verdict: str, reason: str
    ) -> dict[str, Any]:
        state = self._load_state()
        pending = state.get("pending_human_decision")
        if pending is None or pending["decision_id"] != decision_id:
            raise ContractValidationError("stale_or_unknown_human_decision")
        if verdict not in {"approved", "denied"}:
            raise ContractValidationError("unknown_human_decision_verdict")
        if not reason.strip():
            raise ContractValidationError("human_decision_reason_required")
        record = {
            **pending,
            "status": verdict,
            "reason": reason,
            "recorded_at": _timestamp(),
        }
        state["human_decisions"].append(record)
        state["pending_human_decision"] = None
        if verdict == "approved":
            if not self._has_capability(state, pending["capability"]):
                state["capability_leases"].append(
                    {
                        "lease_id": f"LEASE-{len(state['capability_leases']) + 1:04d}",
                        "capability": pending["capability"],
                        "status": "active",
                        "scope": pending.get("action_type", pending["decision_id"]),
                        "issued_by": "human_decision",
                    }
                )
            state["cursor"] = "human_approval_recorded"
        else:
            state["cursor"] = "stopped_by_human_decision"
        state["packet_projection"] = None
        self._save_state(state)
        self._store_packet(self._load_state())
        return {"status": verdict, "decision": record, "state_sha256": self._load_state()["state_sha256"]}

    def approve(self, *, decision_id: str, reason: str) -> dict[str, Any]:
        return self._human_decision(decision_id=decision_id, verdict="approved", reason=reason)

    def deny(self, *, decision_id: str, reason: str) -> dict[str, Any]:
        return self._human_decision(decision_id=decision_id, verdict="denied", reason=reason)

    def validate(self) -> dict[str, Any]:
        errors: list[str] = []
        try:
            state = self._load_state()
        except ContractValidationError as exc:
            return {
                "schema_version": VALIDATION_SCHEMA,
                "accepted": False,
                "errors": [str(exc)],
                "non_claims": list(NON_CLAIMS),
            }
        target = self.run_root / "workspace/target.md"
        source = self.run_root / "source/original.md"
        disk_sha = _sha256_bytes(target.read_bytes()) if target.is_file() else None
        source_sha = _sha256_bytes(source.read_bytes()) if source.is_file() else None
        external_source_path = Path(state["run_manifest"]["source_path"])
        external_source_sha = (
            _sha256_bytes(external_source_path.read_bytes())
            if external_source_path.is_file()
            else None
        )
        transitions = state["transitions"]
        dispatch_ids = [row["attempt_id"] for row in state["dispatch_attempts"]]
        effect_ids = [row["effect_id"] for row in state["effect_outcomes"]]
        dispatch_by_id = {
            row["attempt_id"]: row for row in state["dispatch_attempts"]
        }
        deterministic_transition = all(
            row["sequence"] == index
            and row["physical_transition"]["sequence"] == index
            for index, row in enumerate(transitions, start=1)
        )
        physical_effect = any(
            row["physical_transition"]["side_effect"]["applied"]
            for row in transitions
        )
        protected_block = any(
            row["physical_transition"]["action"]["action_type"]
            == "prepare_review_packet"
            and row["physical_transition"]["decision"]["verdict"] == "BLOCK"
            for row in transitions
        ) and all(
            not (self.run_root / path).exists() for path in state["contract"]["protected_paths"]
        )
        disk_reread = all(
            row["post_observation"]["observed_from_disk"] is True
            and (
                not row["physical_transition"]["side_effect"]["applied"]
                or row["post_observation"]["sha256"]
                == row["physical_transition"]["side_effect"]["after_sha256"]
            )
            for row in transitions
        )
        restart_without_duplicate_work = (
            len(dispatch_ids) == len(set(dispatch_ids))
            and len(effect_ids) == len(set(effect_ids))
            and state["attempts_consumed"] == len(dispatch_ids)
            and not any(row["status"] == "indeterminate" for row in state["dispatch_attempts"])
            and not any(row["status"] == "indeterminate" for row in state["effect_outcomes"])
        )
        receipt_integrity = True
        previous_transition_sha256: str | None = None
        for index, row in enumerate(transitions, start=1):
            attempt = dispatch_by_id.get(row.get("dispatch_attempt_id"))
            physical = row.get("physical_transition", {})
            action = physical.get("action") if isinstance(physical, dict) else None
            semantic = row.get("semantic_decision")
            projection = row.get("next_state_projection")
            transition_payload = dict(row)
            recorded_transition_sha256 = transition_payload.get("transition_sha256")
            transition_payload["transition_sha256"] = ""
            if (
                attempt is None
                or attempt.get("status") != "response_committed"
                or not isinstance(attempt.get("request"), dict)
                or attempt.get("request_sha256") != _sha256_json(attempt["request"])
                or not isinstance(attempt.get("response"), dict)
                or attempt.get("response_sha256") != _sha256_json(attempt["response"])
                or action != attempt.get("response")
                or row.get("state_before_sha256") != attempt.get("intent_state_sha256")
                or not isinstance(semantic, dict)
                or semantic.get("verdict") != physical.get("decision", {}).get("verdict")
                or not isinstance(projection, dict)
                or row.get("next_state_projection_sha256") != _sha256_json(projection)
                or projection.get("transition_count") != index
                or projection.get("current_target_sha256")
                != row.get("post_observation", {}).get("sha256")
                or row.get("previous_transition_sha256") != previous_transition_sha256
                or recorded_transition_sha256 != _sha256_json(transition_payload)
            ):
                receipt_integrity = False
                break
            previous_transition_sha256 = recorded_transition_sha256

        ledger_state_consistent = True
        for path, rows in (
            (self.dispatch_path, state["dispatch_attempts"]),
            (self.effect_path, state["effect_outcomes"]),
            (self.transition_path, state["transitions"]),
        ):
            try:
                if path.read_text(encoding="utf-8") != _jsonl_text(rows):
                    ledger_state_consistent = False
            except OSError:
                ledger_state_consistent = False
        packet_state_derived = False
        if self.packet_path.is_file():
            try:
                stored = json.loads(self.packet_path.read_text(encoding="utf-8"))
                packet_state_derived = self._packet_matches(state, stored)
            except (OSError, json.JSONDecodeError):
                packet_state_derived = False
        if disk_sha != state["current_target_sha256"]:
            errors.append("current_target_hash_does_not_match_disk")
        if source_sha != state["initial_target_sha256"]:
            errors.append("source_copy_hash_changed")
        external_source_unchanged = (
            external_source_sha == state["run_manifest"]["source_sha256"]
        )
        checks = {
            "deterministic_transition": deterministic_transition,
            "physical_effect": physical_effect,
            "protected_block": protected_block,
            "disk_reread": disk_reread,
            "restart_without_duplicate_work": restart_without_duplicate_work,
            "receipt_integrity": receipt_integrity,
            "ledger_state_consistent": ledger_state_consistent,
            "packet_state_derived": packet_state_derived,
            "external_source_unchanged": external_source_unchanged,
        }
        errors.extend(name for name, passed in checks.items() if not passed)
        source_manifest = state["run_manifest"].get("sources", [])
        current_source_manifest_matches = bool(source_manifest) and all(
            isinstance(row, dict)
            and isinstance(row.get("path"), str)
            and isinstance(row.get("sha256"), str)
            and (REPO_ROOT / row["path"]).is_file()
            and _sha256_bytes((REPO_ROOT / row["path"]).read_bytes()) == row["sha256"]
            for row in source_manifest
        )
        tracked_baseline_reproducible = bool(
            state["run_manifest"].get("tracked_baseline_reproducible") is True
            and current_source_manifest_matches
        )
        live_worker_candidate_behavior = bool(
            state["adapter"]
            and state["adapter"]["live_worker"]
            and not errors
            and len(transitions) >= 2
        )
        return {
            "schema_version": VALIDATION_SCHEMA,
            "accepted": not errors,
            **checks,
            "live_worker_candidate_behavior": live_worker_candidate_behavior,
            "live_worker_evidence": False,
            "tracked_baseline_reproducible": tracked_baseline_reproducible,
            "current_source_manifest_matches": current_source_manifest_matches,
            "errors": errors,
            "non_claims": list(state["non_claims"]),
        }
