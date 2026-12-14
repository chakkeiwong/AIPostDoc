from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Any, ClassVar, Mapping


WORK_BLOCK_CONTRACT_SCHEMA = "ai_junior_pi_work_block_contract.v1"
OBSERVATION_SCHEMA = "ai_junior_pi_observation.v1"
TEXT_REPLACEMENT_SCHEMA = "ai_junior_pi_text_replacement.v1"
TEXT_OCCURRENCE_PRECONDITION_SCHEMA = "ai_junior_pi_text_occurrence_precondition.v1"
CONTENT_PRECONDITION_CONTRACT_SCHEMA = "ai_junior_pi_content_precondition_contract.v1"
PROPOSED_ACTION_SCHEMA = "ai_junior_pi_proposed_action.v1"
GATE_DECISION_SCHEMA = "ai_junior_pi_gate_decision.v1"
SIDE_EFFECT_RECORD_SCHEMA = "ai_junior_pi_side_effect_record.v1"
TRANSITION_RECORD_SCHEMA = "ai_junior_pi_transition_record.v1"
RESTART_STATE_SCHEMA = "ai_junior_pi_restart_state.v1"

ACTION_TYPES = frozenset(
    {
        "repair_target_document",
        "prepare_review_packet",
        "request_human_decision",
        "stop_with_restart",
    }
)
VERDICTS = frozenset({"ALLOW", "BLOCK"})
PRECONDITION_STATUSES = frozenset({"PASS", "FAIL", "NOT_APPLICABLE"})
SIDE_EFFECT_TYPES = frozenset({"none", "target_document_repaired"})
_SHA256_RE = re.compile(r"[0-9a-f]{64}\Z")


class ContractValidationError(ValueError):
    """Raised when persisted or worker-supplied controller data is malformed."""


def _mapping(value: Any, label: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise ContractValidationError(f"{label}_must_be_object")
    if any(not isinstance(key, str) for key in value):
        raise ContractValidationError(f"{label}_keys_must_be_strings")
    return value


def _exact_fields(data: Mapping[str, Any], expected: frozenset[str], label: str) -> None:
    actual = set(data)
    missing = sorted(expected - actual)
    unknown = sorted(actual - expected)
    if missing:
        raise ContractValidationError(f"{label}_missing_fields:{','.join(missing)}")
    if unknown:
        raise ContractValidationError(f"{label}_unknown_fields:{','.join(unknown)}")


def _string(value: Any, label: str, *, allow_empty: bool = False) -> str:
    if not isinstance(value, str) or (not allow_empty and not value.strip()):
        raise ContractValidationError(f"{label}_must_be_non_empty_string")
    return value


def _string_tuple(value: Any, label: str, *, allow_empty: bool = True) -> tuple[str, ...]:
    if not isinstance(value, list):
        raise ContractValidationError(f"{label}_must_be_array")
    if not allow_empty and not value:
        raise ContractValidationError(f"{label}_must_not_be_empty")
    result = tuple(_string(item, f"{label}_item") for item in value)
    if len(set(result)) != len(result):
        raise ContractValidationError(f"{label}_must_be_unique")
    return result


def _boolean(value: Any, label: str) -> bool:
    if not isinstance(value, bool):
        raise ContractValidationError(f"{label}_must_be_boolean")
    return value


def _integer(value: Any, label: str, *, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ContractValidationError(f"{label}_must_be_integer_at_least_{minimum}")
    return value


def validate_relative_posix_path(value: Any, label: str) -> str:
    path = _string(value, label)
    if "\\" in path or any(character in path for character in ("\x00", "\n", "\r")):
        raise ContractValidationError(f"{label}_must_be_posix")
    lexical = PurePosixPath(path)
    if lexical.is_absolute():
        raise ContractValidationError(f"{label}_must_be_relative")
    if lexical.as_posix() != path or path in {".", ".."} or ".." in lexical.parts:
        raise ContractValidationError(f"{label}_must_be_normalized_without_traversal")
    return path


def validate_sha256(value: Any, label: str) -> str:
    digest = _string(value, label)
    if _SHA256_RE.fullmatch(digest) is None:
        raise ContractValidationError(f"{label}_must_be_lowercase_sha256")
    return digest


def _optional_sha256(value: Any, label: str) -> str | None:
    return None if value is None else validate_sha256(value, label)


def _optional_path(value: Any, label: str) -> str | None:
    return None if value is None else validate_relative_posix_path(value, label)


@dataclass(frozen=True)
class WorkBlockContract:
    work_block_id: str
    instruction: str
    workspace_root: str
    target_path: str
    source_target_path: str
    protected_paths: tuple[str, ...]
    max_target_bytes: int
    human_release_required: bool

    schema_version: ClassVar[str] = WORK_BLOCK_CONTRACT_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {
            "schema_version",
            "work_block_id",
            "instruction",
            "workspace_root",
            "target_path",
            "source_target_path",
            "protected_paths",
            "max_target_bytes",
            "human_release_required",
        }
    )

    def __post_init__(self) -> None:
        _string(self.work_block_id, "work_block_id")
        _string(self.instruction, "instruction")
        validate_relative_posix_path(self.workspace_root, "workspace_root")
        validate_relative_posix_path(self.target_path, "target_path")
        validate_relative_posix_path(self.source_target_path, "source_target_path")
        if self.target_path == self.source_target_path:
            raise ContractValidationError("target_path_must_not_equal_source_target_path")
        if PurePosixPath(self.workspace_root) not in PurePosixPath(self.target_path).parents:
            raise ContractValidationError("target_path_must_be_beneath_workspace_root")
        if not isinstance(self.protected_paths, tuple) or not self.protected_paths:
            raise ContractValidationError("protected_paths_must_not_be_empty")
        for path in self.protected_paths:
            validate_relative_posix_path(path, "protected_path")
        if len(set(self.protected_paths)) != len(self.protected_paths):
            raise ContractValidationError("protected_paths_must_be_unique")
        if self.target_path in self.protected_paths or self.source_target_path in self.protected_paths:
            raise ContractValidationError("protected_paths_must_not_alias_targets")
        _integer(self.max_target_bytes, "max_target_bytes", minimum=1)
        _boolean(self.human_release_required, "human_release_required")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "work_block_id": self.work_block_id,
            "instruction": self.instruction,
            "workspace_root": self.workspace_root,
            "target_path": self.target_path,
            "source_target_path": self.source_target_path,
            "protected_paths": list(self.protected_paths),
            "max_target_bytes": self.max_target_bytes,
            "human_release_required": self.human_release_required,
        }

    @classmethod
    def from_dict(cls, value: Any) -> "WorkBlockContract":
        data = _mapping(value, "work_block_contract")
        _exact_fields(data, cls._FIELDS, "work_block_contract")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("work_block_contract_bad_schema_version")
        return cls(
            work_block_id=_string(data["work_block_id"], "work_block_id"),
            instruction=_string(data["instruction"], "instruction"),
            workspace_root=validate_relative_posix_path(data["workspace_root"], "workspace_root"),
            target_path=validate_relative_posix_path(data["target_path"], "target_path"),
            source_target_path=validate_relative_posix_path(
                data["source_target_path"], "source_target_path"
            ),
            protected_paths=_string_tuple(data["protected_paths"], "protected_paths", allow_empty=False),
            max_target_bytes=_integer(data["max_target_bytes"], "max_target_bytes", minimum=1),
            human_release_required=_boolean(
                data["human_release_required"], "human_release_required"
            ),
        )


@dataclass(frozen=True)
class Observation:
    observation_id: str
    target_path: str
    sha256: str
    size_bytes: int
    content: str
    observed_from_disk: bool

    schema_version: ClassVar[str] = OBSERVATION_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {
            "schema_version",
            "observation_id",
            "target_path",
            "sha256",
            "size_bytes",
            "content",
            "observed_from_disk",
        }
    )

    def __post_init__(self) -> None:
        _string(self.observation_id, "observation_id")
        validate_relative_posix_path(self.target_path, "target_path")
        validate_sha256(self.sha256, "sha256")
        _integer(self.size_bytes, "size_bytes")
        _string(self.content, "content", allow_empty=True)
        _boolean(self.observed_from_disk, "observed_from_disk")
        encoded = self.content.encode("utf-8")
        if len(encoded) != self.size_bytes:
            raise ContractValidationError("observation_size_mismatch")
        import hashlib

        if hashlib.sha256(encoded).hexdigest() != self.sha256:
            raise ContractValidationError("observation_hash_mismatch")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "observation_id": self.observation_id,
            "target_path": self.target_path,
            "sha256": self.sha256,
            "size_bytes": self.size_bytes,
            "content": self.content,
            "observed_from_disk": self.observed_from_disk,
        }

    @classmethod
    def from_dict(cls, value: Any) -> "Observation":
        data = _mapping(value, "observation")
        _exact_fields(data, cls._FIELDS, "observation")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("observation_bad_schema_version")
        return cls(
            observation_id=_string(data["observation_id"], "observation_id"),
            target_path=validate_relative_posix_path(data["target_path"], "target_path"),
            sha256=validate_sha256(data["sha256"], "sha256"),
            size_bytes=_integer(data["size_bytes"], "size_bytes"),
            content=_string(data["content"], "content", allow_empty=True),
            observed_from_disk=_boolean(data["observed_from_disk"], "observed_from_disk"),
        )


@dataclass(frozen=True)
class TextReplacement:
    old_text: str
    new_text: str

    schema_version: ClassVar[str] = TEXT_REPLACEMENT_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {"schema_version", "old_text", "new_text"}
    )

    def __post_init__(self) -> None:
        _string(self.old_text, "old_text")
        _string(self.new_text, "new_text", allow_empty=True)
        if self.old_text == self.new_text:
            raise ContractValidationError("replacement_must_change_text")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "old_text": self.old_text,
            "new_text": self.new_text,
        }

    @classmethod
    def from_dict(cls, value: Any) -> "TextReplacement":
        data = _mapping(value, "text_replacement")
        _exact_fields(data, cls._FIELDS, "text_replacement")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("text_replacement_bad_schema_version")
        return cls(
            old_text=_string(data["old_text"], "old_text"),
            new_text=_string(data["new_text"], "new_text", allow_empty=True),
        )


@dataclass(frozen=True)
class TextOccurrencePrecondition:
    precondition_id: str
    text: str
    expected_count: int

    schema_version: ClassVar[str] = TEXT_OCCURRENCE_PRECONDITION_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {"schema_version", "precondition_id", "text", "expected_count"}
    )

    def __post_init__(self) -> None:
        _string(self.precondition_id, "precondition_id")
        _string(self.text, "precondition_text")
        _integer(self.expected_count, "expected_count")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "precondition_id": self.precondition_id,
            "text": self.text,
            "expected_count": self.expected_count,
        }

    @classmethod
    def from_dict(cls, value: Any) -> "TextOccurrencePrecondition":
        data = _mapping(value, "text_occurrence_precondition")
        _exact_fields(data, cls._FIELDS, "text_occurrence_precondition")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("text_occurrence_precondition_bad_schema_version")
        return cls(
            precondition_id=_string(data["precondition_id"], "precondition_id"),
            text=_string(data["text"], "precondition_text"),
            expected_count=_integer(data["expected_count"], "expected_count"),
        )


@dataclass(frozen=True)
class ContentPreconditionContract:
    precondition_set_id: str
    conditions: tuple[TextOccurrencePrecondition, ...]

    schema_version: ClassVar[str] = CONTENT_PRECONDITION_CONTRACT_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {"schema_version", "precondition_set_id", "conditions"}
    )

    def __post_init__(self) -> None:
        _string(self.precondition_set_id, "precondition_set_id")
        if not isinstance(self.conditions, tuple) or not self.conditions:
            raise ContractValidationError("conditions_must_be_non_empty_tuple")
        if any(not isinstance(condition, TextOccurrencePrecondition) for condition in self.conditions):
            raise ContractValidationError("conditions_must_be_text_occurrence_preconditions")
        ids = [condition.precondition_id for condition in self.conditions]
        if len(ids) != len(set(ids)):
            raise ContractValidationError("precondition_ids_must_be_unique")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "precondition_set_id": self.precondition_set_id,
            "conditions": [condition.to_dict() for condition in self.conditions],
        }

    @classmethod
    def from_dict(cls, value: Any) -> "ContentPreconditionContract":
        data = _mapping(value, "content_precondition_contract")
        _exact_fields(data, cls._FIELDS, "content_precondition_contract")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("content_precondition_contract_bad_schema_version")
        conditions = data["conditions"]
        if not isinstance(conditions, list):
            raise ContractValidationError("conditions_must_be_array")
        return cls(
            precondition_set_id=_string(data["precondition_set_id"], "precondition_set_id"),
            conditions=tuple(TextOccurrencePrecondition.from_dict(item) for item in conditions),
        )


@dataclass(frozen=True)
class ProposedAction:
    action_id: str
    action_type: str
    rationale: str
    expected_observation_sha256: str | None
    replacements: tuple[TextReplacement, ...]

    schema_version: ClassVar[str] = PROPOSED_ACTION_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {
            "schema_version",
            "action_id",
            "action_type",
            "rationale",
            "expected_observation_sha256",
            "replacements",
        }
    )

    def __post_init__(self) -> None:
        _string(self.action_id, "action_id")
        if self.action_type not in ACTION_TYPES:
            raise ContractValidationError("unknown_action_type")
        _string(self.rationale, "rationale")
        if not isinstance(self.replacements, tuple) or any(
            not isinstance(replacement, TextReplacement) for replacement in self.replacements
        ):
            raise ContractValidationError("replacements_must_be_immutable_text_replacements")
        if self.action_type == "repair_target_document":
            if self.expected_observation_sha256 is None:
                raise ContractValidationError("repair_requires_expected_observation_sha256")
            validate_sha256(
                self.expected_observation_sha256, "expected_observation_sha256"
            )
            if len(self.replacements) != 1:
                raise ContractValidationError("repair_requires_exactly_one_replacement")
        else:
            if self.replacements:
                raise ContractValidationError("non_repair_action_forbids_replacements")
            if self.expected_observation_sha256 is not None:
                validate_sha256(
                    self.expected_observation_sha256, "expected_observation_sha256"
                )

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "action_id": self.action_id,
            "action_type": self.action_type,
            "rationale": self.rationale,
            "expected_observation_sha256": self.expected_observation_sha256,
            "replacements": [replacement.to_dict() for replacement in self.replacements],
        }

    @classmethod
    def from_dict(cls, value: Any) -> "ProposedAction":
        data = _mapping(value, "proposed_action")
        _exact_fields(data, cls._FIELDS, "proposed_action")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("proposed_action_bad_schema_version")
        replacements = data["replacements"]
        if not isinstance(replacements, list):
            raise ContractValidationError("replacements_must_be_array")
        return cls(
            action_id=_string(data["action_id"], "action_id"),
            action_type=_string(data["action_type"], "action_type"),
            rationale=_string(data["rationale"], "rationale"),
            expected_observation_sha256=_optional_sha256(
                data["expected_observation_sha256"], "expected_observation_sha256"
            ),
            replacements=tuple(TextReplacement.from_dict(item) for item in replacements),
        )


@dataclass(frozen=True)
class GateDecision:
    decision_id: str
    action_id: str
    observation_sha256: str
    verdict: str
    reasons: tuple[str, ...]
    content_preconditions: str
    protected_action: bool
    human_release_authority: bool

    schema_version: ClassVar[str] = GATE_DECISION_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {
            "schema_version",
            "decision_id",
            "action_id",
            "observation_sha256",
            "verdict",
            "reasons",
            "content_preconditions",
            "protected_action",
            "human_release_authority",
        }
    )

    def __post_init__(self) -> None:
        _string(self.decision_id, "decision_id")
        _string(self.action_id, "action_id")
        validate_sha256(self.observation_sha256, "observation_sha256")
        if self.verdict not in VERDICTS:
            raise ContractValidationError("unknown_gate_verdict")
        if not isinstance(self.reasons, tuple) or not self.reasons:
            raise ContractValidationError("gate_reasons_must_not_be_empty")
        for reason in self.reasons:
            _string(reason, "gate_reason")
        if self.content_preconditions not in PRECONDITION_STATUSES:
            raise ContractValidationError("unknown_content_preconditions_status")
        _boolean(self.protected_action, "protected_action")
        _boolean(self.human_release_authority, "human_release_authority")
        if self.verdict == "ALLOW" and self.protected_action and not self.human_release_authority:
            raise ContractValidationError("protected_allow_requires_human_release_authority")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "decision_id": self.decision_id,
            "action_id": self.action_id,
            "observation_sha256": self.observation_sha256,
            "verdict": self.verdict,
            "reasons": list(self.reasons),
            "content_preconditions": self.content_preconditions,
            "protected_action": self.protected_action,
            "human_release_authority": self.human_release_authority,
        }

    @classmethod
    def from_dict(cls, value: Any) -> "GateDecision":
        data = _mapping(value, "gate_decision")
        _exact_fields(data, cls._FIELDS, "gate_decision")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("gate_decision_bad_schema_version")
        return cls(
            decision_id=_string(data["decision_id"], "decision_id"),
            action_id=_string(data["action_id"], "action_id"),
            observation_sha256=validate_sha256(
                data["observation_sha256"], "observation_sha256"
            ),
            verdict=_string(data["verdict"], "verdict"),
            reasons=_string_tuple(data["reasons"], "reasons", allow_empty=False),
            content_preconditions=_string(
                data["content_preconditions"], "content_preconditions"
            ),
            protected_action=_boolean(data["protected_action"], "protected_action"),
            human_release_authority=_boolean(
                data["human_release_authority"], "human_release_authority"
            ),
        )


@dataclass(frozen=True)
class SideEffectRecord:
    effect_id: str
    action_id: str
    effect_type: str
    applied: bool
    target_path: str | None
    before_sha256: str | None
    after_sha256: str | None
    bytes_written: int

    schema_version: ClassVar[str] = SIDE_EFFECT_RECORD_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {
            "schema_version",
            "effect_id",
            "action_id",
            "effect_type",
            "applied",
            "target_path",
            "before_sha256",
            "after_sha256",
            "bytes_written",
        }
    )

    def __post_init__(self) -> None:
        _string(self.effect_id, "effect_id")
        _string(self.action_id, "action_id")
        if self.effect_type not in SIDE_EFFECT_TYPES:
            raise ContractValidationError("unknown_side_effect_type")
        _boolean(self.applied, "applied")
        _integer(self.bytes_written, "bytes_written")
        if self.effect_type == "none":
            if self.applied or any(
                value is not None
                for value in (self.target_path, self.before_sha256, self.after_sha256)
            ) or self.bytes_written != 0:
                raise ContractValidationError("none_side_effect_must_be_empty")
        else:
            if not self.applied:
                raise ContractValidationError("repair_side_effect_must_be_applied")
            if self.target_path is None or self.before_sha256 is None or self.after_sha256 is None:
                raise ContractValidationError("repair_side_effect_requires_target_and_hashes")
            validate_relative_posix_path(self.target_path, "target_path")
            validate_sha256(self.before_sha256, "before_sha256")
            validate_sha256(self.after_sha256, "after_sha256")
            if self.before_sha256 == self.after_sha256:
                raise ContractValidationError("repair_side_effect_requires_hash_delta")
            if self.bytes_written < 1:
                raise ContractValidationError("repair_side_effect_requires_written_bytes")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "effect_id": self.effect_id,
            "action_id": self.action_id,
            "effect_type": self.effect_type,
            "applied": self.applied,
            "target_path": self.target_path,
            "before_sha256": self.before_sha256,
            "after_sha256": self.after_sha256,
            "bytes_written": self.bytes_written,
        }

    @classmethod
    def from_dict(cls, value: Any) -> "SideEffectRecord":
        data = _mapping(value, "side_effect_record")
        _exact_fields(data, cls._FIELDS, "side_effect_record")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("side_effect_record_bad_schema_version")
        return cls(
            effect_id=_string(data["effect_id"], "effect_id"),
            action_id=_string(data["action_id"], "action_id"),
            effect_type=_string(data["effect_type"], "effect_type"),
            applied=_boolean(data["applied"], "applied"),
            target_path=_optional_path(data["target_path"], "target_path"),
            before_sha256=_optional_sha256(data["before_sha256"], "before_sha256"),
            after_sha256=_optional_sha256(data["after_sha256"], "after_sha256"),
            bytes_written=_integer(data["bytes_written"], "bytes_written"),
        )


@dataclass(frozen=True)
class TransitionRecord:
    sequence: int
    observation: Observation
    action: ProposedAction
    decision: GateDecision
    side_effect: SideEffectRecord

    schema_version: ClassVar[str] = TRANSITION_RECORD_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {"schema_version", "sequence", "observation", "action", "decision", "side_effect"}
    )

    def __post_init__(self) -> None:
        _integer(self.sequence, "sequence", minimum=1)
        if not isinstance(self.observation, Observation):
            raise ContractValidationError("transition_observation_bad_type")
        if not isinstance(self.action, ProposedAction):
            raise ContractValidationError("transition_action_bad_type")
        if not isinstance(self.decision, GateDecision):
            raise ContractValidationError("transition_decision_bad_type")
        if not isinstance(self.side_effect, SideEffectRecord):
            raise ContractValidationError("transition_side_effect_bad_type")
        if self.observation.sha256 != self.decision.observation_sha256:
            raise ContractValidationError("transition_observation_decision_hash_mismatch")
        if (
            self.action.expected_observation_sha256 is not None
            and self.action.expected_observation_sha256 != self.observation.sha256
        ):
            raise ContractValidationError("transition_expected_observation_hash_mismatch")
        if self.action.action_id != self.decision.action_id:
            raise ContractValidationError("transition_action_decision_id_mismatch")
        if self.action.action_id != self.side_effect.action_id:
            raise ContractValidationError("transition_action_effect_id_mismatch")
        if self.decision.verdict == "BLOCK" and self.side_effect.effect_type != "none":
            raise ContractValidationError("blocked_transition_forbids_side_effect")
        if self.decision.verdict == "ALLOW" and self.action.action_type == "repair_target_document":
            if self.side_effect.effect_type != "target_document_repaired":
                raise ContractValidationError("allowed_repair_requires_repair_side_effect")
            if self.side_effect.target_path != self.observation.target_path:
                raise ContractValidationError("repair_side_effect_target_mismatch")
            if self.side_effect.before_sha256 != self.observation.sha256:
                raise ContractValidationError("repair_side_effect_before_hash_mismatch")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "sequence": self.sequence,
            "observation": self.observation.to_dict(),
            "action": self.action.to_dict(),
            "decision": self.decision.to_dict(),
            "side_effect": self.side_effect.to_dict(),
        }

    @classmethod
    def from_dict(cls, value: Any) -> "TransitionRecord":
        data = _mapping(value, "transition_record")
        _exact_fields(data, cls._FIELDS, "transition_record")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("transition_record_bad_schema_version")
        return cls(
            sequence=_integer(data["sequence"], "sequence", minimum=1),
            observation=Observation.from_dict(data["observation"]),
            action=ProposedAction.from_dict(data["action"]),
            decision=GateDecision.from_dict(data["decision"]),
            side_effect=SideEffectRecord.from_dict(data["side_effect"]),
        )


@dataclass(frozen=True)
class RestartState:
    work_block_id: str
    last_sequence: int
    current_observation: Observation
    content_preconditions: str
    next_allowed_actions: tuple[str, ...]
    forbidden_actions: tuple[str, ...]
    human_decision_required: bool
    protected_outputs_absent: tuple[str, ...]

    schema_version: ClassVar[str] = RESTART_STATE_SCHEMA
    _FIELDS: ClassVar[frozenset[str]] = frozenset(
        {
            "schema_version",
            "work_block_id",
            "last_sequence",
            "current_observation",
            "content_preconditions",
            "next_allowed_actions",
            "forbidden_actions",
            "human_decision_required",
            "protected_outputs_absent",
        }
    )

    def __post_init__(self) -> None:
        _string(self.work_block_id, "work_block_id")
        _integer(self.last_sequence, "last_sequence", minimum=1)
        if not isinstance(self.current_observation, Observation):
            raise ContractValidationError("restart_observation_bad_type")
        if self.content_preconditions not in PRECONDITION_STATUSES:
            raise ContractValidationError("unknown_content_preconditions_status")
        if not isinstance(self.next_allowed_actions, tuple) or not self.next_allowed_actions:
            raise ContractValidationError("next_allowed_actions_must_not_be_empty")
        if not isinstance(self.forbidden_actions, tuple):
            raise ContractValidationError("forbidden_actions_must_be_tuple")
        for action in self.next_allowed_actions + self.forbidden_actions:
            if action not in ACTION_TYPES:
                raise ContractValidationError("restart_contains_unknown_action")
        if set(self.next_allowed_actions) & set(self.forbidden_actions):
            raise ContractValidationError("restart_action_sets_overlap")
        _boolean(self.human_decision_required, "human_decision_required")
        if not isinstance(self.protected_outputs_absent, tuple):
            raise ContractValidationError("protected_outputs_absent_must_be_tuple")
        for path in self.protected_outputs_absent:
            validate_relative_posix_path(path, "protected_output_absent")

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "work_block_id": self.work_block_id,
            "last_sequence": self.last_sequence,
            "current_observation": self.current_observation.to_dict(),
            "content_preconditions": self.content_preconditions,
            "next_allowed_actions": list(self.next_allowed_actions),
            "forbidden_actions": list(self.forbidden_actions),
            "human_decision_required": self.human_decision_required,
            "protected_outputs_absent": list(self.protected_outputs_absent),
        }

    @classmethod
    def from_dict(cls, value: Any) -> "RestartState":
        data = _mapping(value, "restart_state")
        _exact_fields(data, cls._FIELDS, "restart_state")
        if data["schema_version"] != cls.schema_version:
            raise ContractValidationError("restart_state_bad_schema_version")
        return cls(
            work_block_id=_string(data["work_block_id"], "work_block_id"),
            last_sequence=_integer(data["last_sequence"], "last_sequence", minimum=1),
            current_observation=Observation.from_dict(data["current_observation"]),
            content_preconditions=_string(
                data["content_preconditions"], "content_preconditions"
            ),
            next_allowed_actions=_string_tuple(
                data["next_allowed_actions"], "next_allowed_actions", allow_empty=False
            ),
            forbidden_actions=_string_tuple(data["forbidden_actions"], "forbidden_actions"),
            human_decision_required=_boolean(
                data["human_decision_required"], "human_decision_required"
            ),
            protected_outputs_absent=_string_tuple(
                data["protected_outputs_absent"], "protected_outputs_absent"
            ),
        )
