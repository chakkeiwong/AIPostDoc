#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import http.client
import ipaddress
import json
import os
import signal
import socket
import ssl
import stat
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlencode, urlsplit

from jsonschema import Draft202012Validator


REPO_ROOT = Path(__file__).resolve().parents[1]
PACKET_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/"
    "candidate_task_construction"
)
CONTRACT_PATH = PACKET_ROOT / "source_search_contract.json"
ACCESS_SCHEMA_PATH = PACKET_ROOT / "source_search_access_record_schema.json"
AUTH_SCHEMA_PATH = PACKET_ROOT / "source_search_authorization_record_schema.json"
INVENTORY_SCHEMA_PATH = PACKET_ROOT / "source_search_inventory_schema.json"
RUN_SCHEMA_PATH = PACKET_ROOT / "source_search_run_manifest_schema.json"
REQUEST_PATH = PACKET_ROOT / "source_search_authorization_request.md"
MANIFEST_PATH = PACKET_ROOT / "source_search_packet_manifest.json"
AUTHORIZATION_PATH = PACKET_ROOT / "source_search_authorization.json"
RUN_ROOT = PACKET_ROOT / "source_discovery_run"
ALLOWED_MEDIA = {"application/json", "application/vnd.github+json"}
NON_CLAIMS = [
    "source_novelty_not_established",
    "source_selection_not_performed",
    "task_not_created",
    "search_metadata_not_truth_or_authority",
]
INVENTORY_NON_CLAIMS = [
    "source_bytes_not_captured",
    "source_selection_not_performed",
    "task_not_created",
    "evaluator_custody_not_established",
    "model_action_not_performed",
    "F2_not_authorized",
    "F6_not_authorized",
]
PACKET_ARTIFACT_PATHS = {
    CONTRACT_PATH,
    ACCESS_SCHEMA_PATH,
    AUTH_SCHEMA_PATH,
    INVENTORY_SCHEMA_PATH,
    RUN_SCHEMA_PATH,
    PACKET_ROOT / "validate_source_search_packet.py",
    Path("scripts/phase5c_source_discovery.py"),
    Path("tests/test_phase5c_source_discovery.py"),
}


class DiscoveryError(RuntimeError):
    pass


def _error_code(exc: Exception) -> str:
    if isinstance(exc, DiscoveryError):
        candidate = str(exc).split(":", 1)[0]
        if candidate and candidate.replace("_", "").isalnum():
            return candidate[:80]
    return {
        socket.gaierror: "dns_resolution_failed",
        socket.timeout: "network_timeout",
        TimeoutError: "network_timeout",
        ssl.SSLError: "tls_failure",
        ConnectionError: "connection_failure",
        OSError: "local_or_network_os_error",
    }.get(type(exc), "unexpected_local_failure")


def _deadline_exceeded(signum: int, frame: Any) -> None:
    raise DiscoveryError("total_wall_deadline_exceeded")


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, child in pairs:
        if key in value:
            raise DiscoveryError(f"duplicate_json_key:{key}")
        value[key] = child
    return value


def _read_regular_snapshot(path: Path) -> tuple[bytes, os.stat_result]:
    candidate = path if path.is_absolute() else REPO_ROOT / path
    relative = candidate.relative_to(REPO_ROOT)
    if not relative.parts:
        raise DiscoveryError("regular_file_path_required")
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
                raise DiscoveryError(f"regular_file_required:{candidate}")
            chunks: list[bytes] = []
            while True:
                chunk = os.read(file_fd, 1024 * 1024)
                if not chunk:
                    break
                chunks.append(chunk)
            return b"".join(chunks), metadata
        finally:
            os.close(file_fd)
    except FileNotFoundError as exc:
        raise DiscoveryError(f"missing_file:{candidate}") from exc
    except OSError as exc:
        raise DiscoveryError(f"descriptor_open_failed:{candidate}") from exc
    finally:
        os.close(directory_fd)


def _read_regular(path: Path) -> bytes:
    return _read_regular_snapshot(path)[0]


def _parse_json_bytes(value: bytes, label: Path) -> Any:
    try:
        return json.loads(value.decode("utf-8"), object_pairs_hook=_strict_object)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise DiscoveryError(f"invalid_json:{label}") from exc


def _read_json(path: Path) -> Any:
    return _parse_json_bytes(_read_regular(path), path)


def _canonical_bytes(value: Any) -> bytes:
    return (
        json.dumps(
            value,
            ensure_ascii=True,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        )
        + "\n"
    ).encode("ascii")


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _binding(path: Path) -> dict[str, Any]:
    value = _read_regular(REPO_ROOT / path)
    return _binding_from_bytes(path, value)


def _binding_from_bytes(path: Path, value: bytes) -> dict[str, Any]:
    return {"path": path.as_posix(), "sha256": _sha256(value), "size_bytes": len(value)}


def _check_binding(binding: dict[str, Any]) -> None:
    expected = _binding(Path(binding["path"]))
    if binding != expected:
        raise DiscoveryError(f"binding_mismatch:{binding.get('path')}")


def _extract_authorization_line(request_bytes: bytes) -> str:
    lines = request_bytes.decode("utf-8").splitlines()
    matches = [line for line in lines if line.startswith("Authorize Phase 5C source-discovery packet ")]
    if len(matches) != 1:
        raise DiscoveryError("authorization_request_missing_unique_literal_line")
    return matches[0]


def _validate_packet_and_authorization() -> dict[str, Any]:
    manifest_bytes, _ = _read_regular_snapshot(REPO_ROOT / MANIFEST_PATH)
    manifest = _parse_json_bytes(manifest_bytes, MANIFEST_PATH)
    if manifest.get("schema_version") != "ai_junior_pi_phase5c_source_discovery_packet.v1":
        raise DiscoveryError("bad_packet_manifest_schema")
    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, list):
        raise DiscoveryError("bad_packet_artifacts")
    paths = [row.get("path") for row in artifacts if isinstance(row, dict)]
    if len(paths) != len(set(paths)):
        raise DiscoveryError("duplicate_packet_artifact_path")
    if set(paths) != {path.as_posix() for path in PACKET_ARTIFACT_PATHS}:
        raise DiscoveryError("packet_artifact_set_mismatch")
    snapshots: dict[Path, bytes] = {}
    for row in artifacts:
        artifact_path = Path(row["path"])
        value, _ = _read_regular_snapshot(REPO_ROOT / artifact_path)
        snapshots[artifact_path] = value
        if row != _binding_from_bytes(artifact_path, value):
            raise DiscoveryError(f"binding_mismatch:{artifact_path}")

    authorization_bytes, authorization_stat = _read_regular_snapshot(
        REPO_ROOT / AUTHORIZATION_PATH
    )
    authorization = _parse_json_bytes(authorization_bytes, AUTHORIZATION_PATH)
    schema = _parse_json_bytes(snapshots[AUTH_SCHEMA_PATH], AUTH_SCHEMA_PATH)
    errors = sorted(Draft202012Validator(schema).iter_errors(authorization), key=lambda e: list(e.path))
    if errors:
        raise DiscoveryError(f"authorization_schema_error:{errors[0].message}")
    fixed_authorization_bindings = {
        "authorization_request": REQUEST_PATH,
        "packet_manifest": MANIFEST_PATH,
        "source_search_contract": CONTRACT_PATH,
    }
    request_bytes, _ = _read_regular_snapshot(REPO_ROOT / REQUEST_PATH)
    fixed_bytes = {
        REQUEST_PATH: request_bytes,
        MANIFEST_PATH: manifest_bytes,
        CONTRACT_PATH: snapshots[CONTRACT_PATH],
    }
    for key, expected_path in fixed_authorization_bindings.items():
        if authorization[key].get("path") != expected_path.as_posix():
            raise DiscoveryError(f"authorization_binding_path_mismatch:{key}")
        if authorization[key] != _binding_from_bytes(
            expected_path, fixed_bytes[expected_path]
        ):
            raise DiscoveryError(f"authorization_binding_mismatch:{key}")
    if authorization["authorization_line"] != _extract_authorization_line(request_bytes):
        raise DiscoveryError("authorization_literal_mismatch")
    issued = datetime.fromisoformat(authorization["issued_at"].replace("Z", "+00:00"))
    if issued.tzinfo is None or issued > datetime.now(timezone.utc):
        raise DiscoveryError("authorization_time_invalid")
    return {
        "manifest": manifest,
        "manifest_binding": _binding_from_bytes(MANIFEST_PATH, manifest_bytes),
        "authorization": authorization,
        "authorization_binding": _binding_from_bytes(
            AUTHORIZATION_PATH, authorization_bytes
        ),
        "authorization_stat": authorization_stat,
        "contract": _parse_json_bytes(snapshots[CONTRACT_PATH], CONTRACT_PATH),
        "access_schema": _parse_json_bytes(
            snapshots[ACCESS_SCHEMA_PATH], ACCESS_SCHEMA_PATH
        ),
        "inventory_schema": _parse_json_bytes(
            snapshots[INVENTORY_SCHEMA_PATH], INVENTORY_SCHEMA_PATH
        ),
        "run_schema": _parse_json_bytes(snapshots[RUN_SCHEMA_PATH], RUN_SCHEMA_PATH),
    }


def _build_query_url(contract: dict[str, Any], row: dict[str, Any]) -> str:
    engine = contract["query_engines"][row["engine"]]
    parameters = dict(engine["fixed_parameters"])
    query_key = {
        "OPENALEX_WORKS": "search",
        "CROSSREF_WORKS": "query",
        "GITHUB_REPOSITORIES": "q",
    }[row["engine"]]
    parameters[query_key] = row["query"]
    return f"{engine['base_url']}?{urlencode(parameters, doseq=False)}"


def _global_addresses(host: str) -> list[str]:
    values = sorted(
        {
            item[4][0]
            for item in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
        }
    )
    if not values or any(not ipaddress.ip_address(value).is_global for value in values):
        raise DiscoveryError(f"host_has_non_global_address:{host}")
    return values


class _PinnedHTTPSConnection(http.client.HTTPSConnection):
    def __init__(self, host: str, ip: str, timeout: int) -> None:
        super().__init__(host, 443, timeout=timeout, context=ssl.create_default_context())
        self._pinned_ip = ip

    def connect(self) -> None:
        raw = socket.create_connection(
            (self._pinned_ip, self.port), self.timeout, self.source_address
        )
        self.sock = self._context.wrap_socket(raw, server_hostname=self.host)
        peer = self.sock.getpeername()[0]
        if ipaddress.ip_address(peer) != ipaddress.ip_address(self._pinned_ip):
            self.close()
            raise DiscoveryError("connected_peer_mismatch")


def _fetch_json(url: str, contract: dict[str, Any]) -> tuple[bytes, dict[str, Any]]:
    parsed = urlsplit(url)
    allowed_hosts = set(contract["request_policy"]["exact_hosts"])
    if (
        parsed.scheme != "https"
        or parsed.hostname not in allowed_hosts
        or parsed.username is not None
        or parsed.password is not None
        or parsed.port not in (None, 443)
        or parsed.fragment
    ):
        raise DiscoveryError("query_url_outside_contract")
    addresses = _global_addresses(parsed.hostname)
    connection = _PinnedHTTPSConnection(
        parsed.hostname,
        addresses[0],
        contract["network_limits"]["request_timeout_seconds"],
    )
    target = parsed.path or "/"
    if parsed.query:
        target += f"?{parsed.query}"
    headers = {
        "Accept": contract["request_policy"]["accept"],
        "Accept-Encoding": contract["request_policy"]["accept_encoding"],
        "Connection": "close",
        "User-Agent": contract["request_policy"]["user_agent"],
    }
    try:
        connection.request("GET", target, headers=headers)
        response = connection.getresponse()
        status = response.status
        media = (response.getheader("Content-Type") or "").split(";", 1)[0].strip().lower()
        encoding = (response.getheader("Content-Encoding") or "identity").strip().lower()
        length_header = response.getheader("Content-Length")
        maximum = contract["network_limits"]["maximum_response_bytes"]
        if status < 200 or status > 299:
            raise DiscoveryError(f"non_2xx_status:{status}")
        if media not in ALLOWED_MEDIA:
            raise DiscoveryError(f"response_media_type_forbidden:{media}")
        if encoding != "identity":
            raise DiscoveryError(f"response_encoding_forbidden:{encoding}")
        if length_header is not None:
            try:
                declared = int(length_header)
            except ValueError as exc:
                raise DiscoveryError("invalid_content_length") from exc
            if declared < 0 or declared > maximum:
                raise DiscoveryError("declared_response_too_large")
        value = response.read(maximum + 1)
        if len(value) > maximum:
            raise DiscoveryError("observed_response_too_large")
        try:
            json.loads(value.decode("utf-8"), object_pairs_hook=_strict_object)
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise DiscoveryError("response_not_strict_utf8_json") from exc
        return value, {
            "requested_host": parsed.hostname,
            "resolved_ips": addresses,
            "http_status": status,
            "media_type": media,
            "content_encoding": encoding,
        }
    finally:
        connection.close()


def _relative(path: Path) -> str:
    return path.relative_to(REPO_ROOT).as_posix()


def run_discovery() -> int:
    snapshot = _validate_packet_and_authorization()
    contract = snapshot["contract"]
    authorization = snapshot["authorization"]
    run_root = REPO_ROOT / RUN_ROOT
    if run_root.exists() or run_root.is_symlink():
        raise DiscoveryError("run_root_must_be_absent")
    auth_stat = snapshot["authorization_stat"]
    started_wall_ns = time.time_ns()
    if auth_stat.st_mtime_ns >= started_wall_ns:
        raise DiscoveryError("authorization_does_not_predate_run")
    run_root.mkdir(parents=False)
    (run_root / "access_records").mkdir()
    (run_root / "responses").mkdir()
    started_monotonic_ns = time.monotonic_ns()
    started_at = datetime.now(timezone.utc).isoformat()
    records: list[dict[str, Any]] = []
    total_bytes = 0
    status = "completed"
    blocker: str | None = None
    previous_end = started_monotonic_ns

    old_handler = signal.signal(signal.SIGALRM, _deadline_exceeded)
    signal.setitimer(
        signal.ITIMER_REAL, contract["network_limits"]["maximum_wall_seconds_total"]
    )
    try:
        for ordinal, row in enumerate(contract["closed_query_ledger"], start=1):
            url = _build_query_url(contract, row)
            request_start = time.monotonic_ns()
            if request_start < previous_end:
                raise DiscoveryError("nonmonotonic_request_start")
            access: dict[str, Any]
            try:
                value, metadata = _fetch_json(url, contract)
                total_bytes += len(value)
                if total_bytes > contract["network_limits"]["maximum_total_observed_bytes"]:
                    raise DiscoveryError("total_observed_bytes_exceeded")
                response_path = run_root / "responses" / f"{row['query_id']}.json"
                response_path.write_bytes(value)
                request_end = time.monotonic_ns()
                access = {
                "schema_version": "ai_junior_pi_phase5c_source_discovery_access_record.v2",
                "access_id": f"SSR-{ordinal:03d}",
                "request_ordinal": ordinal,
                "query_id": row["query_id"],
                "family_search_stratum": row["family_search_stratum"],
                "engine": row["engine"],
                "method": "GET",
                "requested_url": url,
                "final_url": url,
                **metadata,
                "redirect_count": 0,
                "started_monotonic_ns": request_start,
                "ended_monotonic_ns": request_end,
                "observed_bytes": len(value),
                "sha256": _sha256(value),
                "local_path": _relative(response_path),
                "access_status": "captured_metadata",
                "error_code": None,
                "credential_cookie_or_private_access_used": False,
                "selection_or_task_material_created": False,
                "non_claims": NON_CLAIMS,
                }
            except Exception as exc:
                request_end = time.monotonic_ns()
                access = {
                "schema_version": "ai_junior_pi_phase5c_source_discovery_access_record.v2",
                "access_id": f"SSR-{ordinal:03d}",
                "request_ordinal": ordinal,
                "query_id": row["query_id"],
                "family_search_stratum": row["family_search_stratum"],
                "engine": row["engine"],
                "method": "GET",
                "requested_url": url,
                "final_url": url,
                "requested_host": urlsplit(url).hostname,
                "resolved_ips": [],
                "redirect_count": 0,
                "started_monotonic_ns": request_start,
                "ended_monotonic_ns": request_end,
                "http_status": None,
                "media_type": None,
                "content_encoding": None,
                "observed_bytes": 0,
                "sha256": None,
                "local_path": None,
                "access_status": "blocked_or_failed_consumed",
                "error_code": _error_code(exc),
                "credential_cookie_or_private_access_used": False,
                "selection_or_task_material_created": False,
                "non_claims": NON_CLAIMS,
                }
                status = "blocked"
                blocker = access["error_code"]
            previous_end = request_end
            access_path = run_root / "access_records" / f"{row['query_id']}.json"
            access_path.write_bytes(_canonical_bytes(access))
            records.append(_binding(Path(_relative(access_path))))
            if status == "blocked":
                break
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_handler)

    finished_monotonic_ns = time.monotonic_ns()
    finished_wall_ns = time.time_ns()
    run_manifest = {
        "schema_version": "ai_junior_pi_phase5c_source_discovery_run.v1",
        "status": status,
        "blocker": blocker,
        "packet_manifest": snapshot["manifest_binding"],
        "authorization_record": snapshot["authorization_binding"],
        "authorization_issued_at": authorization["issued_at"],
        "authorization_file_mtime_ns": auth_stat.st_mtime_ns,
        "run_root_created_wall_ns": started_wall_ns,
        "finished_wall_ns": finished_wall_ns,
        "started_at": started_at,
        "started_monotonic_ns": started_monotonic_ns,
        "finished_monotonic_ns": finished_monotonic_ns,
        "attempted_request_count": len(records),
        "captured_response_count": sum(
            1
            for row in records
            if _read_json(REPO_ROOT / Path(row["path"])).get("access_status")
            == "captured_metadata"
        ),
        "total_observed_bytes": total_bytes,
        "access_records": records,
        "source_capture_performed": False,
        "source_selection_performed": False,
        "task_or_evaluator_material_created": False,
        "model_actions": 0,
        "non_claims": contract["non_claims"],
    }
    (run_root / "run_manifest.json").write_bytes(_canonical_bytes(run_manifest))
    inventory = {
        "schema_version": "ai_junior_pi_phase5c_source_discovery_inventory.v1",
        "status": status,
        "query_response_bindings": [
            _binding(Path(row["path"]).parent.parent / "responses" / (Path(row["path"]).stem + ".json"))
            for row in records
            if (_read_json(REPO_ROOT / Path(row["path"]))).get("access_status") == "captured_metadata"
        ],
        "source_capture_performed": False,
        "source_selection_performed": False,
        "task_construction_authorized": False,
        "task_or_evaluator_material_created": False,
        "evaluator_anchor_creation_authorized": False,
        "custody_operation_authorized": False,
        "model_actions": 0,
        "maximum_claim": "public_metadata_only_for_later_exclusion_review",
        "non_claims": INVENTORY_NON_CLAIMS,
    }
    (run_root / "source_discovery_inventory.json").write_bytes(_canonical_bytes(inventory))
    validation = validate_run(run_root)
    (run_root / "validation_result.json").write_bytes(_canonical_bytes(validation))
    return 0 if validation["accepted"] else 1


def validate_run(run_root: Path) -> dict[str, Any]:
    errors: list[str] = []
    try:
        snapshot = _validate_packet_and_authorization()
        contract = snapshot["contract"]
        authorization = snapshot["authorization"]
        manifest = _read_json(run_root / "run_manifest.json")
        inventory = _read_json(run_root / "source_discovery_inventory.json")
        schema = snapshot["access_schema"]
        inventory_schema = snapshot["inventory_schema"]
        run_schema = snapshot["run_schema"]
        rows = contract["closed_query_ledger"]
        bindings = manifest.get("access_records", [])
        records: list[dict[str, Any]] = []
        run_schema_errors = list(
            Draft202012Validator(run_schema).iter_errors(manifest)
        )
        if run_schema_errors:
            errors.append(f"run_schema_error:{run_schema_errors[0].message}")
        if manifest.get("packet_manifest") != snapshot["manifest_binding"]:
            errors.append("run_packet_manifest_binding_mismatch")
        if manifest.get("authorization_record") != snapshot["authorization_binding"]:
            errors.append("run_authorization_binding_mismatch")
        if manifest.get("authorization_issued_at") != authorization.get("issued_at"):
            errors.append("run_authorization_issued_at_mismatch")
        if manifest.get("status") != "completed":
            errors.append("run_not_completed")
        if manifest.get("status") == "completed" and len(bindings) != 16:
            errors.append("completed_run_requires_sixteen_records")
        if manifest.get("attempted_request_count") != len(bindings) or len(bindings) > 16:
            errors.append("request_count_mismatch")
        previous_end = manifest.get("started_monotonic_ns", 0)
        total = 0
        for index, binding in enumerate(bindings, start=1):
            expected_access_path = (
                RUN_ROOT
                / "access_records"
                / f"{rows[index - 1]['query_id']}.json"
            )
            if binding.get("path") != expected_access_path.as_posix():
                errors.append(f"access_record_path_mismatch:{index}")
                continue
            _check_binding(binding)
            record = _read_json(REPO_ROOT / Path(binding["path"]))
            schema_errors = list(Draft202012Validator(schema).iter_errors(record))
            if schema_errors:
                errors.append(f"access_schema_error:{index}:{schema_errors[0].message}")
                continue
            expected = rows[index - 1]
            expected_url = _build_query_url(contract, expected)
            parsed = urlsplit(record["requested_url"])
            if record["request_ordinal"] != index or record["access_id"] != f"SSR-{index:03d}":
                errors.append(f"ordinal_mismatch:{index}")
            for key in ("query_id", "family_search_stratum", "engine"):
                if record[key] != expected[key]:
                    errors.append(f"query_binding_mismatch:{index}:{key}")
            if record["requested_url"] != expected_url or record["final_url"] != expected_url:
                errors.append(f"exact_url_mismatch:{index}")
            if parsed.hostname != record["requested_host"]:
                errors.append(f"url_host_mismatch:{index}")
            if record["access_status"] == "captured_metadata":
                try:
                    if any(not ipaddress.ip_address(value).is_global for value in record["resolved_ips"]):
                        errors.append(f"nonglobal_resolved_ip:{index}")
                except ValueError:
                    errors.append(f"invalid_resolved_ip:{index}")
            if record["started_monotonic_ns"] < previous_end or record["ended_monotonic_ns"] < record["started_monotonic_ns"]:
                errors.append(f"chronology_mismatch:{index}")
            previous_end = record["ended_monotonic_ns"]
            if record["access_status"] == "captured_metadata":
                expected_response_path = (
                    RUN_ROOT / "responses" / f"{record['query_id']}.json"
                )
                if record.get("local_path") != expected_response_path.as_posix():
                    errors.append(f"response_path_mismatch:{index}")
                    continue
                response = _read_regular(REPO_ROOT / Path(record["local_path"]))
                if len(response) != record["observed_bytes"] or _sha256(response) != record["sha256"]:
                    errors.append(f"response_binding_mismatch:{index}")
                try:
                    json.loads(response.decode("utf-8"), object_pairs_hook=_strict_object)
                except Exception:
                    errors.append(f"response_json_invalid:{index}")
                total += len(response)
            elif manifest.get("status") == "completed":
                errors.append(f"completed_run_has_failed_record:{index}")
            records.append(record)
        captured_count = sum(
            record.get("access_status") == "captured_metadata" for record in records
        )
        if manifest.get("captured_response_count") != captured_count:
            errors.append("captured_response_count_mismatch")
        if total != manifest.get("total_observed_bytes") or total > contract["network_limits"]["maximum_total_observed_bytes"]:
            errors.append("aggregate_byte_mismatch")
        if manifest.get("source_capture_performed") is not False or manifest.get("source_selection_performed") is not False:
            errors.append("source_capture_or_selection_forbidden")
        if manifest.get("task_or_evaluator_material_created") is not False or manifest.get("model_actions") != 0:
            errors.append("task_evaluator_or_model_action_forbidden")
        if manifest.get("authorization_file_mtime_ns", 0) >= manifest.get("run_root_created_wall_ns", 0):
            errors.append("authorization_chronology_mismatch")
        wall_start = manifest.get("run_root_created_wall_ns", 0)
        wall_end = manifest.get("finished_wall_ns", 0)
        if (
            wall_end < wall_start
            or wall_end - wall_start
            > contract["network_limits"]["maximum_wall_seconds_total"]
            * 1_000_000_000
        ):
            errors.append("wall_duration_mismatch")
        monotonic_start = manifest.get("started_monotonic_ns", 0)
        monotonic_end = manifest.get("finished_monotonic_ns", 0)
        if monotonic_end < previous_end or monotonic_end < monotonic_start:
            errors.append("run_monotonic_chronology_mismatch")
        inventory_errors = list(
            Draft202012Validator(inventory_schema).iter_errors(inventory)
        )
        if inventory_errors:
            errors.append(f"inventory_schema_error:{inventory_errors[0].message}")
        if inventory.get("source_selection_performed") is not False or inventory.get("task_or_evaluator_material_created") is not False:
            errors.append("inventory_selection_or_task_material_forbidden")
        if inventory.get("status") != manifest.get("status"):
            errors.append("inventory_status_mismatch")
        allowed_names = {"access_records", "responses", "run_manifest.json", "source_discovery_inventory.json", "validation_result.json"}
        extras = {path.name for path in run_root.iterdir()} - allowed_names
        if extras:
            errors.append("unexpected_run_root_entries:" + ",".join(sorted(extras)))
        expected_access = {f"{row['query_id']}.json" for row in records}
        actual_access = {path.name for path in (run_root / "access_records").iterdir()}
        if actual_access != expected_access:
            errors.append("access_record_file_set_mismatch")
        expected_responses = {
            f"{record['query_id']}.json"
            for record in records
            if record.get("access_status") == "captured_metadata"
        }
        actual_responses = {path.name for path in (run_root / "responses").iterdir()}
        if actual_responses != expected_responses:
            errors.append("response_file_set_mismatch")
        expected_inventory_bindings = [
            _binding(Path(record["local_path"]))
            for record in records
            if record.get("access_status") == "captured_metadata"
        ]
        if inventory.get("query_response_bindings") != expected_inventory_bindings:
            errors.append("inventory_response_binding_mismatch")
    except Exception as exc:
        errors.append(f"validation_exception:{type(exc).__name__}:{exc}")
    return {
        "schema_version": "ai_junior_pi_phase5c_source_discovery_validation.v1",
        "status": "accepted" if not errors else "blocked",
        "accepted": not errors,
        "errors": errors,
        "maximum_claim": "bounded_public_metadata_discovery_completed_for_later_exclusion_review_only" if not errors else "none",
        "task_construction_authorized": False,
        "source_selection_performed": False,
        "model_actions": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("run", "validate"))
    parser.add_argument("--run-root", type=Path, default=REPO_ROOT / RUN_ROOT)
    args = parser.parse_args()
    if args.command == "run":
        return run_discovery()
    result = validate_run(args.run_root.resolve())
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
