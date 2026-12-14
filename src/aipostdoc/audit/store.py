from __future__ import annotations

from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
from typing import Any, Iterator, Mapping

from aipostdoc.audit.contracts import EvidenceContract
from aipostdoc.audit.domain import ArtifactRecord, AuditContractError, EvidenceClass, WorkflowStage


def canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


class RevisionConflict(AuditContractError):
    """Raised when a writer attempts to commit from stale state."""


class AuditRunStore:
    manifest_schema = "audit_run_manifest.v2"
    state_schema = "audit_run_state.v2"
    event_schema = "audit_run_event.v2"

    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.manifest_path = self.root / "manifest.json"
        self.state_path = self.root / "state.json"
        self.events_path = self.root / "events.jsonl"
        self.artifacts_path = self.root / "artifacts.jsonl"
        self.lock_path = self.root / ".audit.lock"

    @classmethod
    def create(
        cls,
        root: Path,
        *,
        run_id: str,
        paper_id: str,
        paper_title: str,
        case_plugin: str,
        nonclaims: tuple[str, ...],
        evidence_contract: EvidenceContract,
        run_context: Mapping[str, Any] | None = None,
    ) -> "AuditRunStore":
        if root.exists():
            raise FileExistsError("audit_run_root_must_not_exist")
        root.mkdir(parents=True)
        for directory in ("workspace", "evidence", "report"):
            (root / directory).mkdir()
        store = cls(root)
        manifest = {
            "schema_version": cls.manifest_schema,
            "run_id": run_id,
            "paper_id": paper_id,
            "paper_title": paper_title,
            "case_plugin": case_plugin,
            "nonclaims": list(nonclaims),
            "evidence_contract": evidence_contract.to_dict(),
            "run_context": dict(run_context or {}),
            "manifest_identity_sha256": "",
        }
        manifest["manifest_identity_sha256"] = hashlib.sha256(
            canonical_json_bytes(manifest)
        ).hexdigest()
        state = store._initial_state(manifest)
        store._atomic_json(store.manifest_path, manifest)
        store._write_state(state)
        store.events_path.write_bytes(b"")
        store.artifacts_path.write_bytes(b"")
        store.lock_path.touch(exist_ok=False)
        return store

    @contextmanager
    def locked(self, *, blocking: bool = True) -> Iterator[None]:
        self.root.mkdir(parents=True, exist_ok=True)
        with self.lock_path.open("a+b") as lock:
            flags = fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB)
            try:
                fcntl.flock(lock.fileno(), flags)
            except BlockingIOError as exc:
                raise RevisionConflict("audit_run_locked") from exc
            try:
                yield
            finally:
                fcntl.flock(lock.fileno(), fcntl.LOCK_UN)

    def manifest(self) -> dict[str, Any]:
        value = self._read_json(self.manifest_path)
        if value.get("schema_version") != self.manifest_schema:
            raise AuditContractError("audit_manifest_bad_schema")
        expected = value.get("manifest_identity_sha256")
        if expected is not None:
            payload = dict(value)
            payload["manifest_identity_sha256"] = ""
            if expected != hashlib.sha256(canonical_json_bytes(payload)).hexdigest():
                raise AuditContractError("audit_manifest_identity_hash_mismatch")
        return value

    def state(self) -> dict[str, Any]:
        value = self._read_json(self.state_path)
        if value.get("schema_version") != self.state_schema:
            raise AuditContractError("audit_state_bad_schema")
        expected = value.get("state_sha256")
        payload = dict(value)
        payload["state_sha256"] = ""
        if expected != hashlib.sha256(canonical_json_bytes(payload)).hexdigest():
            raise AuditContractError("audit_state_hash_mismatch")
        return value

    def events(self) -> list[dict[str, Any]]:
        return self._read_jsonl(self.events_path)

    def artifacts(self) -> list[ArtifactRecord]:
        return [ArtifactRecord.from_dict(row) for row in self._read_jsonl(self.artifacts_path)]

    def commit_event(
        self,
        *,
        expected_revision: int,
        event_type: str,
        request_id: str | None,
        payload: Mapping[str, Any],
        state_updates: Mapping[str, Any],
    ) -> dict[str, Any]:
        state = self.state()
        if state["revision"] != expected_revision:
            raise RevisionConflict(
                f"audit_revision_conflict:expected={expected_revision}:actual={state['revision']}"
            )
        sequence = expected_revision + 1
        event = {
            "schema_version": self.event_schema,
            "sequence": sequence,
            "event_type": event_type,
            "request_id": request_id,
            "payload": dict(payload),
            "state_updates": dict(state_updates),
            "previous_event_sha256": (
                self.events()[-1]["event_sha256"] if expected_revision else None
            ),
            "event_sha256": "",
        }
        event["event_sha256"] = hashlib.sha256(canonical_json_bytes(event)).hexdigest()
        self._append_jsonl(self.events_path, event)
        updated = {**state, **dict(state_updates), "revision": sequence}
        self._write_state(updated)
        return updated

    def recover_materialized_state(self) -> dict[str, Any]:
        """Replay committed event updates when state lags an atomic event append."""

        state = self.state()
        events = self.events()
        event_errors = self._event_chain_errors(events)
        if event_errors:
            raise AuditContractError(
                "event_recovery_log_invalid:" + ",".join(event_errors)
            )
        if state["revision"] > len(events):
            raise AuditContractError("state_revision_ahead_of_event_log")
        if state["revision"] == len(events):
            return state
        recovered = dict(state)
        for event in events[state["revision"] :]:
            expected = recovered["revision"] + 1
            if event.get("sequence") != expected:
                raise AuditContractError("event_recovery_sequence_mismatch")
            updates = event.get("state_updates")
            if not isinstance(updates, dict):
                raise AuditContractError("event_recovery_updates_missing")
            recovered.update(updates)
            recovered["revision"] = expected
        self._write_state(recovered)
        return self.state()

    def promote_artifact(
        self,
        source: Path,
        *,
        role: str,
        producer: str,
        input_artifact_ids: tuple[str, ...],
        evidence_class: EvidenceClass,
        validator_ids: tuple[str, ...] = (),
        claims_supported: tuple[str, ...] = (),
        claims_forbidden: tuple[str, ...] = (),
    ) -> ArtifactRecord:
        source = source.resolve(strict=True)
        if not source.is_file() or source.is_symlink():
            raise AuditContractError("promoted_artifact_must_be_regular_file")
        digest = sha256_file(source)
        identity = {
            "sha256": digest,
            "role": role,
            "producer": producer,
            "input_artifact_ids": list(input_artifact_ids),
            "evidence_class": evidence_class.value,
            "validator_ids": list(validator_ids),
            "claims_supported": list(claims_supported),
            "claims_forbidden": list(claims_forbidden),
        }
        artifact_id = (
            "artifact-" + hashlib.sha256(canonical_json_bytes(identity)).hexdigest()[:24]
        )
        relative = Path("evidence") / f"{artifact_id}-{source.name}"
        destination = self.root / relative
        if not destination.exists():
            temp = destination.with_name(f".{destination.name}-{secrets.token_hex(6)}.tmp")
            shutil.copyfile(source, temp)
            os.replace(temp, destination)
        record = ArtifactRecord(
            artifact_id=artifact_id,
            role=role,
            path=relative.as_posix(),
            sha256=digest,
            size_bytes=source.stat().st_size,
            producer=producer,
            input_artifact_ids=input_artifact_ids,
            evidence_class=evidence_class,
            validator_ids=validator_ids,
            claims_supported=claims_supported,
            claims_forbidden=claims_forbidden,
        )
        existing = {row.artifact_id: row for row in self.artifacts()}
        if artifact_id in existing:
            if existing[artifact_id] != record:
                raise AuditContractError("artifact_id_metadata_conflict")
            return record
        self._append_jsonl(self.artifacts_path, record.to_dict())
        return record

    def validate(self) -> list[str]:
        errors: list[str] = []
        try:
            manifest = self.manifest()
            state = self.state()
            events = self.events()
            artifacts = self.artifacts()
        except (OSError, json.JSONDecodeError, AuditContractError) as exc:
            return [str(exc)]
        if state["revision"] != len(events):
            errors.append("state_event_revision_mismatch")
        if state.get("run_id") != manifest.get("run_id"):
            errors.append("manifest_state_run_id_mismatch")
        event_errors = self._event_chain_errors(events)
        errors.extend(event_errors)
        replayed_state = self._initial_state(manifest)
        for sequence, event in enumerate(events, start=1):
            updates = event.get("state_updates")
            if isinstance(updates, dict):
                replayed_state.update(updates)
                replayed_state["revision"] = sequence
        observed_state = dict(state)
        observed_state["state_sha256"] = ""
        replayed_state["state_sha256"] = ""
        if observed_state != replayed_state:
            errors.append("materialized_state_event_replay_mismatch")
        artifact_ids: set[str] = set()
        for record in artifacts:
            path = self.root / record.path
            if record.artifact_id in artifact_ids:
                errors.append(f"artifact_duplicate_id:{record.artifact_id}")
            if Path(record.path).parts[:1] != ("evidence",):
                errors.append(f"artifact_outside_evidence:{record.artifact_id}")
            if not path.is_file() or path.is_symlink() or sha256_file(path) != record.sha256:
                errors.append(f"artifact_content_mismatch:{record.artifact_id}")
            missing_inputs = set(record.input_artifact_ids) - artifact_ids
            if missing_inputs:
                errors.append(f"artifact_missing_inputs:{record.artifact_id}")
            artifact_ids.add(record.artifact_id)
        return errors

    def _event_chain_errors(self, events: list[dict[str, Any]]) -> list[str]:
        errors: list[str] = []
        previous = None
        for sequence, event in enumerate(events, start=1):
            payload = dict(event)
            digest = payload.pop("event_sha256", None)
            payload["event_sha256"] = ""
            if event.get("sequence") != sequence:
                errors.append(f"event_sequence_mismatch:{sequence}")
            if event.get("schema_version") != self.event_schema:
                errors.append(f"event_schema_mismatch:{sequence}")
            if event.get("previous_event_sha256") != previous:
                errors.append(f"event_chain_mismatch:{sequence}")
            if digest != hashlib.sha256(canonical_json_bytes(payload)).hexdigest():
                errors.append(f"event_hash_mismatch:{sequence}")
            if not isinstance(event.get("state_updates"), dict):
                errors.append(f"event_state_updates_invalid:{sequence}")
            previous = digest
        return errors

    def _initial_state(self, manifest: Mapping[str, Any]) -> dict[str, Any]:
        state = {
            "schema_version": self.state_schema,
            "run_id": manifest["run_id"],
            "revision": 0,
            "status": "active",
            "current_stage": WorkflowStage.INTAKE.value,
            "completed_stages": [],
            "last_request_id": None,
            "outcome": None,
            "next_action": "execute_intake",
            "nonclaims": list(manifest["nonclaims"]),
            "completed_at_utc": None,
            "wall_time_seconds": None,
            "state_sha256": "",
        }
        manifest_identity = manifest.get("manifest_identity_sha256")
        if manifest_identity is not None:
            state["manifest_identity_sha256"] = manifest_identity
        return state

    def _write_state(self, state: Mapping[str, Any]) -> None:
        payload = dict(state)
        payload["state_sha256"] = ""
        payload["state_sha256"] = hashlib.sha256(canonical_json_bytes(payload)).hexdigest()
        self._atomic_json(self.state_path, payload)

    @staticmethod
    def _read_json(path: Path) -> dict[str, Any]:
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise AuditContractError(f"json_object_required:{path.name}")
        return value

    @staticmethod
    def _read_jsonl(path: Path) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise AuditContractError(f"jsonl_object_required:{path.name}")
            rows.append(value)
        return rows

    @staticmethod
    def _append_jsonl(path: Path, value: Mapping[str, Any]) -> None:
        with path.open("ab") as stream:
            stream.write(canonical_json_bytes(dict(value)))
            stream.flush()
            os.fsync(stream.fileno())

    @staticmethod
    def _atomic_json(path: Path, value: Mapping[str, Any]) -> None:
        temp = path.with_name(f".{path.name}-{secrets.token_hex(6)}.tmp")
        with temp.open("xb") as stream:
            stream.write(json.dumps(dict(value), indent=2, sort_keys=True).encode() + b"\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
