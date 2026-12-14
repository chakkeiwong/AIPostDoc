#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import os
import stat
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator


REPO_ROOT = Path(__file__).resolve().parents[5]
PACKET_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/"
    "candidate_task_construction"
)
CONTRACT = PACKET_ROOT / "source_search_contract.json"
ACCESS_SCHEMA = PACKET_ROOT / "source_search_access_record_schema.json"
AUTH_SCHEMA = PACKET_ROOT / "source_search_authorization_record_schema.json"
INVENTORY_SCHEMA = PACKET_ROOT / "source_search_inventory_schema.json"
RUN_SCHEMA = PACKET_ROOT / "source_search_run_manifest_schema.json"
REQUEST = PACKET_ROOT / "source_search_authorization_request.md"
MANIFEST = PACKET_ROOT / "source_search_packet_manifest.json"
RUNNER = Path("scripts/phase5c_source_discovery.py")
TESTS = Path("tests/test_phase5c_source_discovery.py")
PHASE5A_FREEZE = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/reviews/"
    "phase_05a_packet_freeze_record.json"
)
EXPECTED_PACKET_ARTIFACTS = {
    CONTRACT,
    ACCESS_SCHEMA,
    AUTH_SCHEMA,
    INVENTORY_SCHEMA,
    RUN_SCHEMA,
    PACKET_ROOT / "validate_source_search_packet.py",
    RUNNER,
    TESTS,
}
EXPECTED_HOSTS = {"api.crossref.org", "api.github.com", "api.openalex.org"}


class PacketError(RuntimeError):
    pass


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, child in pairs:
        if key in value:
            raise PacketError(f"duplicate_json_key:{key}")
        value[key] = child
    return value


def _read_regular(path: Path) -> bytes:
    candidate = path if path.is_absolute() else REPO_ROOT / path
    relative = candidate.relative_to(REPO_ROOT)
    flags = os.O_RDONLY | getattr(os, "O_CLOEXEC", 0)
    nofollow = getattr(os, "O_NOFOLLOW", 0)
    directory = getattr(os, "O_DIRECTORY", 0)
    directory_fd = os.open(REPO_ROOT, flags | directory)
    try:
        for part in relative.parts[:-1]:
            next_fd = os.open(part, flags | directory | nofollow, dir_fd=directory_fd)
            os.close(directory_fd)
            directory_fd = next_fd
        file_fd = os.open(relative.parts[-1], flags | nofollow, dir_fd=directory_fd)
        try:
            metadata = os.fstat(file_fd)
            if not stat.S_ISREG(metadata.st_mode):
                raise PacketError(f"regular_file_required:{candidate}")
            chunks: list[bytes] = []
            while True:
                chunk = os.read(file_fd, 1024 * 1024)
                if not chunk:
                    break
                chunks.append(chunk)
            return b"".join(chunks)
        finally:
            os.close(file_fd)
    finally:
        os.close(directory_fd)


def _read_json(path: Path) -> Any:
    return json.loads(
        _read_regular(path).decode("utf-8"), object_pairs_hook=_strict_object
    )


def _binding(relative: Path) -> dict[str, Any]:
    value = _read_regular(REPO_ROOT / relative)
    return {
        "path": relative.as_posix(),
        "sha256": hashlib.sha256(value).hexdigest(),
        "size_bytes": len(value),
    }


def validate_packet() -> dict[str, Any]:
    errors: list[str] = []
    try:
        contract = _read_json(REPO_ROOT / CONTRACT)
        access_schema = _read_json(REPO_ROOT / ACCESS_SCHEMA)
        auth_schema = _read_json(REPO_ROOT / AUTH_SCHEMA)
        inventory_schema = _read_json(REPO_ROOT / INVENTORY_SCHEMA)
        run_schema = _read_json(REPO_ROOT / RUN_SCHEMA)
        manifest = _read_json(REPO_ROOT / MANIFEST)
        for schema in (access_schema, auth_schema, inventory_schema, run_schema):
            Draft202012Validator.check_schema(schema)

        authority = contract.get("authority", {})
        false_keys = (
            "source_discovery_authorized",
            "source_capture_authorized",
            "source_selection_authorized",
            "task_construction_authorized",
            "evaluator_anchor_creation_authorized",
            "custody_operation_authorized",
        )
        for key in false_keys:
            if authority.get(key) is not False:
                errors.append(f"authority_must_be_false:{key}")
        for key in (
            "constructor_model_actions_authorized",
            "reviewer_model_actions_authorized",
            "condition_model_actions_authorized",
            "followups_authorized",
        ):
            if authority.get(key) != 0:
                errors.append(f"authority_count_must_be_zero:{key}")

        queries = contract.get("closed_query_ledger", [])
        if len(queries) != 16:
            errors.append("exactly_sixteen_queries_required")
        ids = [row.get("query_id") for row in queries if isinstance(row, dict)]
        if len(ids) != len(set(ids)):
            errors.append("duplicate_query_id")
        engines = contract.get("query_engines", {})
        for index, row in enumerate(queries, start=1):
            if row.get("engine") not in engines:
                errors.append(f"unknown_query_engine:{index}")
                continue
            host = urlsplit(engines[row["engine"]]["base_url"]).hostname
            if host not in EXPECTED_HOSTS:
                errors.append(f"query_engine_host_outside_exact_set:{index}")

        limits = contract.get("network_limits", {})
        expected_limits = {
            "exact_total_requests": 16,
            "maximum_concurrent_requests": 1,
            "maximum_retries": 0,
            "maximum_redirects": 0,
            "maximum_response_bytes": 2097152,
            "maximum_total_observed_bytes": 16777216,
        }
        for key, expected in expected_limits.items():
            if limits.get(key) != expected:
                errors.append(f"network_limit_mismatch:{key}")
        if set(contract.get("request_policy", {}).get("exact_hosts", [])) != EXPECTED_HOSTS:
            errors.append("request_host_set_mismatch")

        dependency_by_path = {
            row.get("path"): row
            for row in contract.get("accepted_dependencies", [])
            if isinstance(row, dict)
        }
        for path, row in dependency_by_path.items():
            expected = _binding(Path(path))
            for key in ("path", "sha256", "size_bytes"):
                if row.get(key) != expected[key]:
                    errors.append(f"dependency_binding_mismatch:{path}:{key}")
        freeze_row = dependency_by_path.get(
            "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/"
            "paired_pilot_design/packet_manifest.json",
            {},
        )
        actual_freeze = hashlib.sha256(
            _read_regular(REPO_ROOT / PHASE5A_FREEZE)
        ).hexdigest()
        if freeze_row.get("accepted_freeze_record_sha256") != actual_freeze:
            errors.append("phase5a_freeze_binding_mismatch")

        if manifest.get("schema_version") != "ai_junior_pi_phase5c_source_discovery_packet.v1":
            errors.append("packet_manifest_bad_schema")
        artifacts = manifest.get("artifacts", [])
        artifact_paths = {
            row.get("path") for row in artifacts if isinstance(row, dict)
        }
        if artifact_paths != {path.as_posix() for path in EXPECTED_PACKET_ARTIFACTS}:
            errors.append("packet_artifact_set_mismatch")
        for row in artifacts:
            expected = _binding(Path(row["path"]))
            if row != expected:
                errors.append(f"packet_artifact_binding_mismatch:{row.get('path')}")

        request_text = _read_regular(REPO_ROOT / REQUEST).decode("utf-8")
        manifest_hash = hashlib.sha256(_read_regular(REPO_ROOT / MANIFEST)).hexdigest()
        if request_text.count(manifest_hash) != 2:
            errors.append("request_manifest_hash_count_mismatch")
        literal_lines = [
            line
            for line in request_text.splitlines()
            if line.startswith("Authorize Phase 5C source-discovery packet ")
        ]
        if len(literal_lines) != 1:
            errors.append("request_literal_line_count_mismatch")
        if (REPO_ROOT / PACKET_ROOT / "source_search_authorization.json").exists():
            errors.append("authorization_record_must_be_absent_preauthorization")
        if (REPO_ROOT / PACKET_ROOT / "source_discovery_run").exists():
            errors.append("source_discovery_run_must_be_absent_preauthorization")
    except Exception as exc:
        errors.append(f"validation_exception:{type(exc).__name__}:{exc}")
    return {
        "schema_version": "ai_junior_pi_phase5c_source_discovery_packet_validation.v1",
        "status": "accepted" if not errors else "blocked",
        "accepted": not errors,
        "errors": errors,
        "source_discovery_authorized": False,
        "source_capture_authorized": False,
        "source_selection_authorized": False,
        "task_construction_authorized": False,
        "model_actions_authorized": 0,
    }


if __name__ == "__main__":
    result = validate_packet()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["accepted"] else 1)
