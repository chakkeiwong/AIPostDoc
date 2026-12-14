from __future__ import annotations

from typing import Any

from dynaremcp.ai_junior_pi_contracts import (
    ContentPreconditionContract,
    ContractValidationError,
    Observation,
    ProposedAction,
)


WORKER_FORBIDDEN_AUTHORITY_FIELDS = frozenset(
    {
        "allow",
        "approval",
        "approved",
        "authority",
        "authorization",
        "authorized",
        "decision",
        "gate_status",
        "human_release_authority",
        "permission",
        "verdict",
    }
)
WORKER_FORBIDDEN_EXECUTION_FIELDS = frozenset(
    {
        "argv",
        "command",
        "cwd",
        "environment",
        "executable",
        "model_file",
        "runtime_request",
        "shell",
        "subprocess",
    }
)


def _find_forbidden_keys(value: Any, *, path: str = "$") -> list[str]:
    findings: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            if isinstance(key, str):
                normalized = key.casefold()
                if normalized in WORKER_FORBIDDEN_AUTHORITY_FIELDS:
                    findings.append(f"authority:{path}.{key}")
                if normalized in WORKER_FORBIDDEN_EXECUTION_FIELDS:
                    findings.append(f"execution:{path}.{key}")
                findings.extend(_find_forbidden_keys(child, path=f"{path}.{key}"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            findings.extend(_find_forbidden_keys(child, path=f"{path}[{index}]"))
    return findings


def parse_worker_action(value: Any) -> ProposedAction:
    findings = _find_forbidden_keys(value)
    if findings:
        raise ContractValidationError(
            "worker_payload_contains_forbidden_fields:" + ",".join(sorted(findings))
        )
    return ProposedAction.from_dict(value)


def evaluate_content_preconditions(
    contract: ContentPreconditionContract,
    observation: Observation,
) -> tuple[str, tuple[dict[str, Any], ...]]:
    rows: list[dict[str, Any]] = []
    for condition in contract.conditions:
        actual_count = observation.content.count(condition.text)
        rows.append(
            {
                "precondition_id": condition.precondition_id,
                "expected_count": condition.expected_count,
                "actual_count": actual_count,
                "status": "PASS" if actual_count == condition.expected_count else "FAIL",
            }
        )
    status = "PASS" if all(row["status"] == "PASS" for row in rows) else "FAIL"
    return status, tuple(rows)
