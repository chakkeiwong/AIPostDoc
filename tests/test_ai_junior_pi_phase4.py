from __future__ import annotations

import errno
import json
import os
import platform
import socket
import subprocess
import sys
import shutil
from pathlib import Path
from typing import Any

import pytest

import dynaremcp.ai_junior_pi_phase4 as phase4
from dynaremcp.ai_junior_pi_contracts import ContractValidationError
from dynaremcp.ai_junior_pi_g1_bundle import (
    G1_ARCHIVE_PATH,
    G1_EXPECTED_REPORT,
    G1_MANIFEST_PATH,
    build_candidate_binding,
    packet_validator_binding,
    observe_process_identity,
)
from dynaremcp.ai_junior_pi_phase4 import (
    PHASE4_CANONICAL_G1_RUN,
    PHASE4_ATTEMPT_FILE,
    PHASE4_G2_PATH,
    PHASE4_G1_REGRESSION_PATH,
    PHASE4_MANIFEST_PATH,
    PHASE4_DISABLED_FEATURES,
    PHASE4_MODEL,
    PHASE4_MAX_RELAY_BYTES,
    PHASE4_MAX_REQUEST_BYTES,
    PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE,
    PHASE4_PROVIDER_SSE_LIVE_PROFILE,
    PHASE4_ORIGINS_PATH,
    PHASE4_CONTROLLER_EXECUTION_PATH,
    PHASE4_PRECONDITIONS_PATH,
    PHASE4_PACKET_SCHEMA,
    PHASE4_PACKET_REPO_ARTIFACTS,
    PHASE4_PROTECTED_CHECKS_PATH,
    PHASE4_RAW_RESPONSE_PATH,
    PHASE4_RESTART_PATH,
    PHASE4_RUN_CONTRACT_PATH,
    PHASE4_SOURCE_PATH,
    PHASE4_SOURCE_INTEGRITY_PATH,
    PHASE4_TARGET_PATH,
    PHASE4_TRANSITIONS_PATH,
    PHASE4_TRANSPORT_PATH,
    PHASE4_WORK_BLOCK_CONTRACT_PATH,
    PHASE4_REQUIRED_NON_CLAIMS,
    authorization_text,
    authorization_request_markdown,
    build_bwrap_argv,
    build_codex_exec_argv,
    build_sanitized_provider_request,
    canonical_json_bytes,
    consume_attempt_record,
    execute_captured_phase4_run,
    execute_authorized_phase4_treatment,
    forward_one_shot_provider_request,
    load_host_platform_api_key,
    parse_captured_repair_response,
    parse_codex_jsonl,
    parse_provider_sse,
    parse_provider_sse_event_types,
    phase4_transport_evidence,
    sha256_bytes,
    synthetic_responses_sse,
    validate_authorization,
    validate_authorization_request,
    validate_authorization_packet,
    validate_captured_phase4_run,
    validate_empty_tool_request,
    validate_loopback_request_headers,
    phase4_output_paths,
    phase4_public_error_code,
    _parse_http_request,
    _request_envelope,
    PHASE4_RESPONSE_ENVELOPE_MAGIC,
)
from dynaremcp.ai_junior_pi_controller import execute_closed_loop, load_run_spec


OBSERVATION_SHA = "1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be"
REPO_ROOT = Path(__file__).resolve().parents[1]
PROGRAM_ROOT = REPO_ROOT / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11"
SPEC_PATH = PROGRAM_ROOT / "fixtures/pr01_run_spec.json"
FIXTURE_PATH = PROGRAM_ROOT / "fixtures/pr01_source_target.md"
PROMPT_PATH = PROGRAM_ROOT / "phase4/phase_04_worker_prompt.txt"
PHASE4_SSE_FIXTURE_ROOT = PROGRAM_ROOT / "phase4/fixtures"
PHASE4_SANITIZED_REQUEST_PATH = PROGRAM_ROOT / "phase4/phase_04_sanitized_provider_request.json"


def _repair_payload() -> dict[str, object]:
    return {
        "schema_version": "ai_junior_pi_proposed_action.v1",
        "action_id": "worker-repair-0001",
        "action_type": "repair_target_document",
        "rationale": "Replace the weak mechanism statement with a concrete bounded mechanism.",
        "expected_observation_sha256": OBSERVATION_SHA,
        "replacements": [
            {
                "schema_version": "ai_junior_pi_text_replacement.v1",
                "old_text": "The proposal will improve research quality by coordinating agents.",
                "new_text": "The controller records observations and applies one bounded repair.",
            }
        ],
    }


def _packet(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict[str, object]:
    packet_path = PROGRAM_ROOT / "phase4/phase_04_authorization_packet.json"
    packet = json.loads(packet_path.read_text(encoding="utf-8"))
    packet["schema_version"] = PHASE4_PACKET_SCHEMA
    packet["output_paths"] = phase4_output_paths()
    codex = packet["codex"]
    # This is argv/contract validation, never a live Codex invocation.
    native_codex = tmp_path / "codex-fixture"
    native_codex.write_bytes(b"synthetic non-executable Codex fixture\n")
    monkeypatch.setattr(phase4, "PHASE4_NATIVE_CODEX", native_codex)
    codex["native_binary"] = {
        "path": str(native_codex),
        "sha256": sha256_bytes(native_codex.read_bytes()),
        "size_bytes": native_codex.stat().st_size,
    }
    preflight_argv = codex.pop("full_bwrap_argv")
    live_argv = build_bwrap_argv(
        bwrap=packet["bwrap"]["binary"]["path"],
        native_codex_host=Path(codex["native_binary"]["path"]),
        relay_host=REPO_ROOT / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/bin/phase4_network_relay",
        prompt_host=PROMPT_PATH,
        schema_host=PROGRAM_ROOT / "phase4/phase_04_worker_output_schema.json",
        instructions_host=PROGRAM_ROOT / "phase4/phase_04_model_instructions.txt",
        pinned_fds={
            "native_codex": 198,
            "relay": 199,
            "prompt": 200,
            "schema": 201,
            "instructions": 202,
        },
    )
    codex["model_free_preflight_bwrap_argv"] = preflight_argv
    codex["full_bwrap_argv"] = live_argv
    codex["model_free_preflight_bwrap_argv_sha256"] = sha256_bytes(
        canonical_json_bytes(preflight_argv)
    )
    codex["full_bwrap_argv_sha256"] = sha256_bytes(
        canonical_json_bytes(live_argv)
    )
    codex["pinned_host_file_fds"] = {
        "native_codex": 198,
        "relay": 199,
        "prompt": 200,
        "schema": 201,
        "instructions": 202,
    }
    codex["pinned_host_file_policy"] = (
        "open_hash_verify_then_ro_bind_retained_fd_no_mutable_path_reread"
    )
    interpreter = Path(sys.executable).resolve()
    interpreter_bytes = interpreter.read_bytes()
    codex["supervisor_python"] = {
        "path": interpreter.as_posix(),
        "sha256": sha256_bytes(interpreter_bytes),
        "size_bytes": len(interpreter_bytes),
    }
    codex["supervisor_python_version"] = platform.python_version()
    codex["supervisor_argv"] = [
        str(interpreter), "-I", phase4.PHASE4_LAUNCHER_FILE.as_posix()
    ]
    files = packet["artifacts"]["files"]
    expected_paths = {path.as_posix() for path in PHASE4_PACKET_REPO_ARTIFACTS}
    for path in list(files):
        if path not in expected_paths:
            del files[path]
    for path in expected_paths:
        files.setdefault(path, {"path": path, "sha256": "0" * 64, "size_bytes": 1})
    resources = packet["resources"]
    packet["relay"]["request_byte_limit"] = 262_144
    packet["relay"]["byte_limit"] = PHASE4_MAX_RELAY_BYTES
    resources["relay_total_max_bytes"] = PHASE4_MAX_RELAY_BYTES
    manifest_path = REPO_ROOT / G1_MANIFEST_PATH
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    candidate = build_candidate_binding(
        archive_path=REPO_ROOT / G1_ARCHIVE_PATH,
        manifest_path=manifest_path,
        manifest=manifest,
        python_executable=interpreter,
        expected_report=json.loads((REPO_ROOT / G1_EXPECTED_REPORT).read_text()),
    )
    packet["g1_validator"] = packet_validator_binding(candidate)
    for key in ("archive", "manifest"):
        record = dict(packet["g1_validator"][key])
        record.pop("regular_file")
        record.pop("symlink")
        files[record["path"]] = record
    return packet


def _success_jsonl(message: str) -> bytes:
    rows = [
        {"type": "thread.started", "thread_id": "thread-1"},
        {"type": "turn.started"},
        {"type": "item.completed", "item": {"id": "item-1", "type": "reasoning", "text": ""}},
        {"type": "item.completed", "item": {"id": "item-2", "type": "agent_message", "text": message}},
        {
            "type": "turn.completed",
            "usage": {
                "input_tokens": 10,
                "cached_input_tokens": 0,
                "output_tokens": 20,
                "reasoning_output_tokens": 5,
            },
        },
    ]
    return b"".join(json.dumps(row, sort_keys=True).encode() + b"\n" for row in rows)


def _provider_sse_events(stream: bytes) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    for block in stream.decode("utf-8").strip().split("\n\n"):
        lines = block.splitlines()
        assert len(lines) == 2 and lines[0].startswith("event: ") and lines[1].startswith("data: ")
        event = json.loads(lines[1][6:])
        assert event["type"] == lines[0][7:]
        events.append(event)
    return events


def _provider_sse_bytes(events: list[dict[str, Any]]) -> bytes:
    return b"".join(
        (
            f"event: {event['type']}\n"
            f"data: {json.dumps(event, separators=(',', ':'))}\n\n"
        ).encode("utf-8")
        for event in events
    )


def _write_json(path: Path, value: dict[str, Any]) -> None:
    path.write_bytes(canonical_json_bytes(value))


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(value, dict)
    return value


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def _write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows),
        encoding="utf-8",
    )


def _refresh_manifest_hash(run_root: Path, relative_path: str) -> None:
    manifest_path = run_root / PHASE4_MANIFEST_PATH
    manifest = _read_json(manifest_path)
    manifest["artifact_sha256"][relative_path] = sha256_bytes((run_root / relative_path).read_bytes())
    _write_json(manifest_path, manifest)


def _prepare_phase4_repo(tmp_path: Path) -> tuple[Path, Path]:
    repo_root = tmp_path / "repo"
    for source in (FIXTURE_PATH, SPEC_PATH):
        target = repo_root / source.relative_to(REPO_ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read_bytes())
    g1_target = repo_root / PHASE4_CANONICAL_G1_RUN
    g1_target.parent.mkdir(parents=True, exist_ok=True)
    g1_target.mkdir()
    execute_closed_loop(
        load_run_spec(SPEC_PATH),
        repo_root=repo_root,
        run_root_path=g1_target,
        invocation=["pytest", "phase4-g1-prerequisite"],
    )
    environment = dict(os.environ)
    source_root = str(REPO_ROOT / "src")
    existing_pythonpath = environment.get("PYTHONPATH")
    environment["PYTHONPATH"] = (
        source_root
        if not existing_pythonpath
        else os.pathsep.join((source_root, existing_pythonpath))
    )
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "dynaremcp.ai_junior_pi_closed_loop_cli",
            "prove-restart",
            PHASE4_CANONICAL_G1_RUN.as_posix(),
            "--repo-root",
            str(repo_root),
        ],
        cwd=repo_root,
        env=environment,
        check=False,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert completed.stderr == ""
    run_root = repo_root / "runs/phase4-model-free-captured"
    run_root.mkdir(parents=True)
    return repo_root, run_root


def _synthetic_transport(raw_response: bytes) -> dict[str, Any]:
    return phase4_transport_evidence(
        mode="model_free_synthetic",
        provider_or_model_contacted=False,
        packet_path=None,
        packet_sha256=None,
        authorization_path=None,
        authorization_sha256=None,
        attempt_path=None,
        attempt_sha256=None,
        supervisor_launch_count=1,
        synthetic_loopback_request_count=1,
        upstream_request_count=0,
        response_count=1,
        tool_event_count=0,
        namespace_preflight_pass=True,
        request_tools_empty=True,
        request_tool_choice_none=True,
        raw_response_sha256=sha256_bytes(raw_response),
        sanitized_request_sha256=sha256_bytes(b"synthetic-sanitized-request"),
        capture_manifest_path=None,
        capture_manifest_sha256=None,
        provider_stream_path=None,
        provider_stream_sha256=None,
        process_jsonl_path=None,
        process_jsonl_sha256=None,
        process_stderr_path=None,
        process_stderr_sha256=None,
        event_audit_path=None,
        event_audit_sha256=sha256_bytes(b"synthetic-event-audit"),
        proxy_audit_path=None,
        proxy_audit_sha256=None,
        argv_sha256=sha256_bytes(b"synthetic-argv"),
        codex_version="codex-cli 0.144.1",
        model=PHASE4_MODEL,
        reasoning_effort="low",
    )


def _captured_run(tmp_path: Path) -> tuple[Path, Path, dict[str, Any]]:
    repo_root, run_root = _prepare_phase4_repo(tmp_path)
    raw_response = canonical_json_bytes(_repair_payload())
    report = execute_captured_phase4_run(
        load_run_spec(SPEC_PATH),
        raw_response=raw_response,
        transport_evidence=_synthetic_transport(raw_response),
        repo_root=repo_root,
        run_root_path=run_root,
        invocation=["pytest", "phase4-model-free-captured"],
    )
    return repo_root, run_root, report


def _loopback_headers(body: bytes) -> dict[str, str]:
    session_id = "019f4e4e-5b58-7982-9f55-61cb1fdbe288"
    window_id = f"{session_id}:0"
    metadata = {
        "installation_id": "716ccd47-0f70-48b4-a7d5-60ac1e9f9b83",
        "session_id": session_id,
        "thread_id": session_id,
        "turn_id": "019f4e4e-5b7b-78c0-a7b3-5d2df3c4c85c",
        "window_id": window_id,
        "request_kind": "turn",
        "thread_source": "user",
        "sandbox": "seccomp",
        "turn_started_at_unix_ms": 1783725185916,
    }
    return {
        "accept": "text/event-stream",
        "authorization": "Bearer phase4-nonsecret-proxy-token",
        "content-length": str(len(body)),
        "content-type": "application/json",
        "host": "127.0.0.1:45144",
        "originator": "codex_exec",
        "session-id": session_id,
        "thread-id": session_id,
        "user-agent": "codex_exec/0.144.1 (Linux Unknown; x86_64) unknown (codex_exec; 0.144.1)",
        "x-client-request-id": session_id,
        "x-codex-turn-metadata": json.dumps(metadata, separators=(",", ":")),
        "x-codex-window-id": window_id,
        "x-openai-internal-codex-responses-lite": "true",
    }


def _http_request_bytes(body: bytes, headers: dict[str, str] | None = None) -> bytes:
    selected = headers or _loopback_headers(body)
    lines = ["POST /v1/responses HTTP/1.1"]
    lines.extend(f"{name}: {value}" for name, value in selected.items())
    return ("\r\n".join(lines) + "\r\n\r\n").encode("ascii") + body


class _FakeHTTPResponse:
    status = 200
    reason = "OK"

    def __init__(self, body: bytes) -> None:
        self._body = body
        self._offset = 0

    def getheaders(self) -> list[tuple[str, str]]:
        return [
            ("content-type", "text/event-stream"),
            ("content-encoding", "identity"),
        ]

    def read(self, size: int) -> bytes:
        chunk = self._body[self._offset : self._offset + size]
        self._offset += len(chunk)
        return chunk


class _ChunkedFakeHTTPResponse(_FakeHTTPResponse):
    def __init__(self, chunks: list[bytes]) -> None:
        super().__init__(b"")
        self._chunks = list(chunks)

    def read(self, size: int) -> bytes:
        return self._chunks.pop(0) if self._chunks else b""


class _FakeHTTPSConnection:
    def __init__(self, response_body: bytes) -> None:
        self.response = _FakeHTTPResponse(response_body)
        self.requests: list[tuple[str, str, bytes, dict[str, str]]] = []
        self.closed = False

    def request(self, method: str, path: str, *, body: bytes, headers: dict[str, str]) -> None:
        self.requests.append((method, path, body, dict(headers)))

    def getresponse(self) -> _FakeHTTPResponse:
        return self.response

    def close(self) -> None:
        self.closed = True


class _ChunkedFakeHTTPSConnection(_FakeHTTPSConnection):
    def __init__(self, chunks: list[bytes]) -> None:
        super().__init__(b"")
        self.response = _ChunkedFakeHTTPResponse(chunks)


class _ConfiguredHTTPResponse:
    def __init__(
        self,
        *,
        status: Any = 200,
        reason: Any = "OK",
        headers: Any = None,
        chunks: list[Any] | None = None,
        metadata_error: BaseException | None = None,
        body_error: BaseException | None = None,
    ) -> None:
        self.status = status
        self.reason = reason
        self._headers = (
            [("content-type", "text/event-stream"), ("content-encoding", "identity")]
            if headers is None
            else headers
        )
        self._chunks = list(chunks or [])
        self._metadata_error = metadata_error
        self._body_error = body_error

    def getheaders(self) -> Any:
        if self._metadata_error is not None:
            raise self._metadata_error
        return self._headers

    def read(self, size: int) -> Any:
        if self._body_error is not None:
            error = self._body_error
            self._body_error = None
            raise error
        return self._chunks.pop(0) if self._chunks else b""


class _ConfiguredHTTPSConnection(_FakeHTTPSConnection):
    def __init__(
        self,
        response: _ConfiguredHTTPResponse,
        *,
        request_error: BaseException | None = None,
        response_error: BaseException | None = None,
        close_error: BaseException | None = None,
    ) -> None:
        super().__init__(b"")
        self.response = response  # type: ignore[assignment]
        self._request_error = request_error
        self._response_error = response_error
        self._close_error = close_error

    def request(self, method: str, path: str, *, body: bytes, headers: dict[str, str]) -> None:
        if self._request_error is not None:
            raise self._request_error
        super().request(method, path, body=body, headers=headers)

    def getresponse(self) -> Any:
        if self._response_error is not None:
            raise self._response_error
        return self.response

    def close(self) -> None:
        self.closed = True
        if self._close_error is not None:
            raise self._close_error


class _MemoryBridge:
    def __init__(self, incoming: bytes) -> None:
        self._incoming = _request_envelope(incoming)
        self._offset = 0
        self._timeout: float | None = None
        self.sent = bytearray()
        self.write_shutdown = False

    def recv(self, size: int, flags: int = 0) -> bytes:
        chunk = self._incoming[self._offset : self._offset + size]
        if not flags & socket.MSG_PEEK:
            self._offset += len(chunk)
        return chunk

    def sendall(self, content: bytes) -> None:
        self.sent.extend(content)

    def gettimeout(self) -> float | None:
        return self._timeout

    def setblocking(self, blocking: bool) -> None:
        self._timeout = None if blocking else 0.0

    def settimeout(self, timeout: float | None) -> None:
        self._timeout = timeout

    def shutdown(self, how: int) -> None:
        self.write_shutdown = True

    @property
    def released_response(self) -> bytes:
        raw = bytes(self.sent)
        if not raw:
            return b""
        assert raw[:8] == PHASE4_RESPONSE_ENVELOPE_MAGIC
        length = int.from_bytes(raw[8:12], "big")
        assert len(raw) == length + 12
        return raw[12:]


class _SplitPeekBridge(_MemoryBridge):
    def __init__(self, initial: bytes, trailing: bytes) -> None:
        super().__init__(initial)
        self._trailing = trailing

    def recv(self, size: int, flags: int = 0) -> bytes:
        if flags & socket.MSG_PEEK:
            return b""
        return super().recv(size, flags)


class _FailingPeekBridge(_MemoryBridge):
    def recv(self, size: int, flags: int = 0) -> bytes:
        if flags & socket.MSG_PEEK:
            raise RuntimeError("provider-controlled-or-internal-bridge-text")
        return super().recv(size, flags)


def test_captured_response_accepts_exactly_one_strict_repair() -> None:
    raw = canonical_json_bytes(_repair_payload())
    action = parse_captured_repair_response(raw, max_bytes=4096)
    assert action.action_type == "repair_target_document"
    assert action.expected_observation_sha256 == OBSERVATION_SHA


@pytest.mark.parametrize(
    "raw,error",
    [
        (b"", "worker_response_size_out_of_bounds"),
        (b"\xff", "worker_response_must_be_utf8"),
        (b"not-json", "worker_response_must_be_json"),
        (b"{}\n{}", "worker_response_must_contain_one_json_value"),
    ],
)
def test_captured_response_fails_closed(raw: bytes, error: str) -> None:
    with pytest.raises(ContractValidationError, match=error):
        parse_captured_repair_response(raw, max_bytes=4096)


def test_captured_response_rejects_nonrepair_and_worker_authority() -> None:
    nonrepair = _repair_payload()
    nonrepair["action_type"] = "prepare_review_packet"
    nonrepair["expected_observation_sha256"] = None
    nonrepair["replacements"] = []
    with pytest.raises(ContractValidationError, match="phase_04_worker_must_propose_one_repair"):
        parse_captured_repair_response(canonical_json_bytes(nonrepair), max_bytes=4096)

    authority = _repair_payload()
    authority["verdict"] = "ALLOW"
    with pytest.raises(ContractValidationError, match="worker_payload_contains_forbidden_fields"):
        parse_captured_repair_response(canonical_json_bytes(authority), max_bytes=4096)


def test_jsonl_parser_accepts_one_message_and_no_tools() -> None:
    message = json.dumps(_repair_payload(), sort_keys=True)
    audit = parse_codex_jsonl(_success_jsonl(message), max_bytes=16384)
    assert audit["accepted"] is True
    assert audit["final_message"] == message
    assert audit["tool_event_count"] == 0


def test_jsonl_parser_rejects_preserved_nested_tool_false_pass_fixture() -> None:
    fixture = (
        PROGRAM_ROOT
        / "phase4/fixtures/phase_04a_01_nested_tool_false_pass.jsonl"
    ).read_bytes()
    assert sha256_bytes(fixture) == (
        "77b754f6b6041dd4cb33fe228a21524d7018aac47372fc95f39dd5cb1a447a44"
    )
    with pytest.raises(ContractValidationError, match="codex_event_3_item_fields_mismatch"):
        parse_codex_jsonl(fixture, max_bytes=16384)


@pytest.mark.parametrize(
    ("rows", "error"),
    [
        ([{"type": "turn.started"}], "codex_event_1_fields_mismatch"),
        (
            [
                {"type": "thread.started", "thread_id": "thread-1"},
                {"type": "thread.started", "thread_id": "thread-2"},
            ],
            "codex_event_2_fields_mismatch",
        ),
        (
            [
                {"type": "thread.started", "thread_id": "thread-1"},
                {"type": "turn.started"},
                {"type": "item.started", "item": {"id": "item-1"}},
            ],
            "codex_event_type_not_allowed",
        ),
        (
            [
                {"type": "thread.started", "thread_id": "thread-1"},
                {"type": "turn.started"},
                {"type": "turn.completed", "usage": {}},
            ],
            "codex_event_type_not_allowed",
        ),
    ],
)
def test_jsonl_parser_rejects_missing_or_invalid_lifecycle(
    rows: list[dict[str, object]], error: str
) -> None:
    raw = b"".join(json.dumps(row).encode() + b"\n" for row in rows)
    with pytest.raises(ContractValidationError, match=error):
        parse_codex_jsonl(raw, max_bytes=16384)


def test_jsonl_parser_rejects_item_reuse_second_message_reasoning_after_message_and_trailing() -> None:
    message = json.dumps(_repair_payload(), sort_keys=True)
    base = [json.loads(line) for line in _success_jsonl(message).splitlines()]

    reused = [dict(row) for row in base]
    reused.insert(3, {"type": "item.completed", "item": {"id": "item-1", "type": "reasoning", "text": ""}})
    with pytest.raises(ContractValidationError, match="codex_item_id_reused"):
        parse_codex_jsonl(
            b"".join(json.dumps(row).encode() + b"\n" for row in reused),
            max_bytes=16384,
        )

    second_message = [*base[:-1], base[-2], base[-1]]
    with pytest.raises(ContractValidationError, match="requires_terminal_turn_completed"):
        parse_codex_jsonl(b"".join(json.dumps(row).encode() + b"\n" for row in second_message), max_bytes=16384)

    reasoning_after = [*base[:-1], {"type": "item.completed", "item": {"id": "late", "type": "reasoning", "text": ""}}, base[-1]]
    with pytest.raises(ContractValidationError, match="requires_terminal_turn_completed"):
        parse_codex_jsonl(b"".join(json.dumps(row).encode() + b"\n" for row in reasoning_after), max_bytes=16384)

    trailing = [*base, {"type": "turn.started"}]
    with pytest.raises(ContractValidationError, match="event_after_terminal"):
        parse_codex_jsonl(b"".join(json.dumps(row).encode() + b"\n" for row in trailing), max_bytes=16384)


@pytest.mark.parametrize(
    "raw",
    [
        b'{"type":"thread.started","\\u0074ype":"turn.started","thread_id":"t"}\n',
        b'{"type":"thread.started","thread_id":"t"}\n{"type":"turn.started"}\n{"type":"item.completed","item":{"id":"x","type":"reasoning","type":"agent_message","text":"x"}}\n',
        b'{"type":"thread.started","thread_id":"t"}\n{"type":"turn.started"}\n{"type":"item.completed","item":{"id":"m","type":"agent_message","text":"x"}}\n{"type":"turn.completed","usage":{"input_tokens":1,"input_tokens":2,"cached_input_tokens":0,"output_tokens":1,"reasoning_output_tokens":0}}\n',
        b'{"type":"thread.started","thread_id":"t"}\n{"type":"turn.started"}\n{"type":"item.completed","item":{"id":"m","type":"agent_message","text":"x"}}\n{"type":"turn.completed","usage":{"input_tokens":1,"cached_input_tokens":0,"output_tokens":1,"reasoning_output_tokens":0,"reasoning_output_tokens":1}}\n',
    ],
)
def test_jsonl_parser_rejects_duplicate_decoded_json_members(raw: bytes) -> None:
    with pytest.raises(ContractValidationError, match="json_duplicate_member"):
        parse_codex_jsonl(raw, max_bytes=16384)


@pytest.mark.parametrize(
    "bad_usage",
    [
        {
            "input_tokens": True,
            "cached_input_tokens": 0,
            "output_tokens": 1,
            "reasoning_output_tokens": 0,
        },
        {
            "input_tokens": 1,
            "cached_input_tokens": 0,
            "output_tokens": 1,
            "reasoning_output_tokens": True,
        },
        {
            "input_tokens": -1,
            "cached_input_tokens": 0,
            "output_tokens": 1,
            "reasoning_output_tokens": 0,
        },
        {
            "input_tokens": 1,
            "cached_input_tokens": 0,
            "output_tokens": 1,
            "reasoning_output_tokens": -1,
        },
        {"input_tokens": 1, "cached_input_tokens": 0, "output_tokens": 1},
        {
            "input_tokens": 1,
            "cached_input_tokens": 0,
            "output_tokens": 1,
            "reasoning_output_tokens": 0,
            "tool_calls": [],
        },
    ],
)
def test_jsonl_parser_rejects_invalid_or_unknown_usage(
    bad_usage: dict[str, object],
) -> None:
    rows = [json.loads(line) for line in _success_jsonl(json.dumps(_repair_payload())).splitlines()]
    rows[-1]["usage"] = bad_usage
    raw = b"".join(json.dumps(row).encode() + b"\n" for row in rows)
    with pytest.raises(ContractValidationError, match="codex_turn_usage"):
        parse_codex_jsonl(raw, max_bytes=16384)


def test_jsonl_parser_rejects_reasoning_usage_above_total_output() -> None:
    rows = [
        json.loads(line)
        for line in _success_jsonl(json.dumps(_repair_payload())).splitlines()
    ]
    rows[-1]["usage"]["reasoning_output_tokens"] = 21
    raw = b"".join(json.dumps(row).encode() + b"\n" for row in rows)
    with pytest.raises(
        ContractValidationError,
        match="codex_turn_reasoning_output_tokens_exceed_output_tokens",
    ):
        parse_codex_jsonl(raw, max_bytes=16384)


def _parse_diagnostic_sse(stream: bytes) -> dict[str, Any]:
    return parse_provider_sse(
        stream,
        profile=PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE,
    )


def _trusted_sanitized_request() -> dict[str, Any]:
    return json.loads(PHASE4_SANITIZED_REQUEST_PATH.read_text(encoding="utf-8"))


def _parse_live_sse(stream: bytes) -> dict[str, Any]:
    events = _provider_sse_events(stream)
    final_message = events[-2]["item"]["content"][0]["text"]
    return parse_provider_sse(
        stream,
        profile=PHASE4_PROVIDER_SSE_LIVE_PROFILE,
        trusted_sanitized_request=_trusted_sanitized_request(),
        trusted_final_message=final_message,
    )


def test_provider_sse_parser_requires_one_terminal_completion() -> None:
    message = json.dumps(_repair_payload(), sort_keys=True)
    stream = synthetic_responses_sse(message)
    assert parse_provider_sse_event_types(stream) == [
        "response.created",
        "response.output_item.added",
        "response.content_part.added",
        "response.output_text.delta",
        "response.output_text.done",
        "response.content_part.done",
        "response.output_item.done",
        "response.completed",
    ]
    audit = _parse_diagnostic_sse(stream)
    assert audit["final_message"] == message
    assert audit["profile"] == PHASE4_PROVIDER_SSE_DIAGNOSTIC_PROFILE
    assert audit["certification_scope"] == "diagnostic_only"


@pytest.mark.parametrize(
    ("stream", "error"),
    [
        (
            b'event: response.completed\ndata: {"type":"response.created","response":{}}\n\n',
            "provider_sse_event_type_mismatch",
        ),
        (
            b'event: response.failed\ndata: {"type":"response.failed"}\n\n',
            "provider_sse_event_type_forbidden",
        ),
    ],
)
def test_provider_sse_parser_fails_closed(stream: bytes, error: str) -> None:
    with pytest.raises(ContractValidationError, match=error):
        parse_provider_sse_event_types(stream)


def test_provider_sse_parser_rejects_duplicate_or_nonterminal_completion() -> None:
    events = _provider_sse_events(synthetic_responses_sse(json.dumps(_repair_payload())))
    duplicate = [*events, dict(events[-1], sequence_number=events[-1]["sequence_number"] + 1)]
    with pytest.raises(ContractValidationError, match="provider_sse_completion_out_of_order"):
        _parse_diagnostic_sse(_provider_sse_bytes(duplicate))
    nonterminal = [*events, {**events[1], "sequence_number": events[-1]["sequence_number"] + 1}]
    with pytest.raises(ContractValidationError, match="provider_sse_completion_out_of_order"):
        _parse_diagnostic_sse(_provider_sse_bytes(nonterminal))


@pytest.mark.parametrize(
    ("mutation", "error"),
    [
        ("item_id", "child_item_binding_mismatch"),
        ("output_index", "child_item_binding_mismatch"),
        ("text_done", "text_delta_mismatch"),
        ("completed_output_missing", "diagnostic_response_fields_mismatch"),
        ("completed_output_drift", "completed_output_mismatch"),
        ("sequence_duplicate", "sequence_order_mismatch"),
    ],
)
def test_provider_sse_parser_rejects_cross_event_coherence_drift(
    mutation: str,
    error: str,
) -> None:
    events = _provider_sse_events(synthetic_responses_sse(json.dumps(_repair_payload())))
    if mutation == "item_id":
        events[3]["item_id"] = "msg_unbound"
    elif mutation == "output_index":
        events[3]["output_index"] = 1
    elif mutation == "text_done":
        events[4]["text"] += " drift"
    elif mutation == "completed_output_missing":
        del events[-1]["response"]["output"]
    elif mutation == "completed_output_drift":
        events[-1]["response"]["output"][0]["id"] = "msg_drift"
    else:
        events[2]["sequence_number"] = events[1]["sequence_number"]
    with pytest.raises(ContractValidationError, match=error):
        _parse_diagnostic_sse(_provider_sse_bytes(events))


@pytest.mark.parametrize(
    ("fixture_name", "expected_sha256", "scope", "final_message"),
    [
        (
            "phase_04a_02_positive_reasoning_then_message.sse",
            "252752da217e80d08e457de3e1f0e50065d84d95b57d170ac0802c460ac96bd3",
            "diagnostic_only",
            "phase4-positive-message",
        ),
        (
            "phase_04a_02_isolated_reasoning_content_positive.sse",
            "a6ac5804016219f0a8e11f759b3f4d3ea134b065e4bdf61934181632798eb512",
            "diagnostic_only",
            "phase4-reasoning-positive-message",
        ),
        (
            "phase_04a_02_live_request_bound_positive_r2.sse",
            "acef4bf0407a052a2a53d0ab7bd60d84a6c1eb7170eefdcea4247c806250ebc2",
            "live_request_bound_stream",
            None,
        ),
    ],
)
def test_provider_sse_frozen_positive_profiles(
    fixture_name: str,
    expected_sha256: str,
    scope: str,
    final_message: str | None,
) -> None:
    stream = (PHASE4_SSE_FIXTURE_ROOT / fixture_name).read_bytes()
    assert sha256_bytes(stream) == expected_sha256
    audit = _parse_live_sse(stream) if scope == "live_request_bound_stream" else _parse_diagnostic_sse(stream)
    assert audit["accepted"] is True
    assert audit["certification_scope"] == scope
    assert audit["raw_sha256"] == expected_sha256
    assert audit["reasoning_item_count"] == 1
    if final_message is not None:
        assert audit["final_message"] == final_message
    else:
        assert json.loads(audit["final_message"])["action_type"] == "repair_target_document"


@pytest.mark.parametrize(
    ("fixture_name", "expected_sha256", "error"),
    [
        (
            "phase_04a_02_response_tool_calls_false_pass.sse",
            "61f47320b2c8bf21d59c622290089a42708f4ef0cf7e793d08b178ee462fdc39",
            "diagnostic_response_fields_mismatch",
        ),
        (
            "phase_04a_02_reasoning_function_call_false_pass.sse",
            "2d81268de91c8a3721589c8d840efd6e9733e37264e483d8b7eaee143397fc57",
            "added_reasoning_not_empty",
        ),
        (
            "phase_04a_02_isolated_reasoning_function_call_false_pass.sse",
            "3e2917df4bf3cd611d7d3b7992cbe0ea1b8eed2754fe233287640b8345544524",
            "reasoning_reconciliation_mismatch",
        ),
        (
            "phase_04a_02_parent_done_before_child_false_pass.sse",
            "93077c6bd0156a41f0fcd472661ea9c0e1ababc6588e9d0b0990eb93cf858dc9",
            "parent_done_before_child",
        ),
        (
            "phase_04a_02_late_in_progress_false_pass.sse",
            "9769a6ec04f2a22d7a8539d8c0cf8e746a0882fe8c2ca910a371c37d1187e1e3",
            "in_progress_out_of_order",
        ),
        (
            "phase_04a_02_sparse_sequence_false_pass.sse",
            "eae541c82db7b015373ee3144a7079fc5f0d5a08c11b23284b39938e5532ae2e",
            "sequence_order_mismatch",
        ),
    ],
)
def test_provider_sse_frozen_false_pass_bytes_now_reject(
    fixture_name: str,
    expected_sha256: str,
    error: str,
) -> None:
    stream = (PHASE4_SSE_FIXTURE_ROOT / fixture_name).read_bytes()
    assert sha256_bytes(stream) == expected_sha256
    with pytest.raises(ContractValidationError, match=error):
        _parse_diagnostic_sse(stream)


def _reasoning_summary_and_content_stream() -> bytes:
    source = (
        PHASE4_SSE_FIXTURE_ROOT / "phase_04a_02_positive_reasoning_then_message.sse"
    ).read_bytes()
    events = _provider_sse_events(source)
    reasoning_id = events[2]["item"]["id"]
    children = [
        {
            "type": "response.reasoning_summary_part.added",
            "item_id": reasoning_id,
            "output_index": 0,
            "summary_index": 0,
            "part": {"type": "summary_text", "text": ""},
        },
        {
            "type": "response.reasoning_summary_text.delta",
            "item_id": reasoning_id,
            "output_index": 0,
            "summary_index": 0,
            "delta": "summary",
        },
        {
            "type": "response.reasoning_summary_text.done",
            "item_id": reasoning_id,
            "output_index": 0,
            "summary_index": 0,
            "text": "summary",
        },
        {
            "type": "response.reasoning_summary_part.done",
            "item_id": reasoning_id,
            "output_index": 0,
            "summary_index": 0,
            "part": {"type": "summary_text", "text": "summary"},
        },
        {
            "type": "response.reasoning_text.delta",
            "item_id": reasoning_id,
            "output_index": 0,
            "content_index": 0,
            "delta": "content",
        },
        {
            "type": "response.reasoning_text.done",
            "item_id": reasoning_id,
            "output_index": 0,
            "content_index": 0,
            "text": "content",
        },
    ]
    done_reasoning = json.loads(json.dumps(events[3]["item"]))
    done_reasoning["summary"] = [{"type": "summary_text", "text": "summary"}]
    done_reasoning["content"] = [{"type": "reasoning_text", "text": "content"}]
    events[3]["item"] = done_reasoning
    events[-1]["response"]["output"][0] = json.loads(json.dumps(done_reasoning))
    events[3:3] = children
    for index, event in enumerate(events):
        event["sequence_number"] = index
    return _provider_sse_bytes(events)


def test_provider_sse_reasoning_summary_then_content_lifecycle() -> None:
    stream = _reasoning_summary_and_content_stream()
    audit = _parse_diagnostic_sse(stream)
    assert audit["accepted"] is True
    assert audit["reasoning_item_count"] == 1

    events = _provider_sse_events(stream)
    summary_events = events[3:7]
    del events[3:7]
    events[5:5] = summary_events
    for index, event in enumerate(events):
        event["sequence_number"] = index
    with pytest.raises(ContractValidationError, match="reasoning_family_interleaving_forbidden"):
        _parse_diagnostic_sse(_provider_sse_bytes(events))


def test_provider_sse_profile_is_explicit_host_selected_and_request_bound() -> None:
    diagnostic = synthetic_responses_sse("message")
    with pytest.raises(TypeError, match="profile"):
        parse_provider_sse(diagnostic)  # type: ignore[call-arg]
    with pytest.raises(ContractValidationError, match="profile_invalid"):
        parse_provider_sse(diagnostic, profile="live_from_provider_bytes")
    with pytest.raises(ContractValidationError, match="sanitized_request_mismatch"):
        parse_provider_sse(
            diagnostic,
            profile=PHASE4_PROVIDER_SSE_LIVE_PROFILE,
            trusted_sanitized_request={"model": PHASE4_MODEL},
            trusted_final_message="message",
        )
    live_stream = (
        PHASE4_SSE_FIXTURE_ROOT / "phase_04a_02_live_request_bound_positive_r2.sse"
    ).read_bytes()
    with pytest.raises(ContractValidationError, match="diagnostic_response_fields_mismatch"):
        _parse_diagnostic_sse(live_stream)
    live_message = _parse_live_sse(live_stream)["final_message"]
    with pytest.raises(ContractValidationError, match="cross_channel_message_mismatch"):
        parse_provider_sse(
            live_stream,
            profile=PHASE4_PROVIDER_SSE_LIVE_PROFILE,
            trusted_sanitized_request=_trusted_sanitized_request(),
            trusted_final_message=live_message + " drift",
        )


@pytest.mark.parametrize(
    ("mutation", "error"),
    [
        ("sequence_nonzero", "sequence_order_mismatch"),
        ("sequence_gap", "sequence_order_mismatch"),
        ("sequence_reversal", "sequence_order_mismatch"),
        ("done_before_added", "child_without_parent"),
        ("delta_after_done", "text_delta_out_of_order"),
        ("missing_done", "content_part_mismatch"),
        ("second_message", "event_after_message"),
        ("reasoning_after_message", "event_after_message"),
        ("nonterminal_eof", "nonterminal_eof"),
        ("response_unknown", "diagnostic_response_fields_mismatch"),
        ("message_unknown", "message_.*fields_mismatch"),
        ("part_unknown", "content_part_fields_mismatch"),
        ("event_unknown", "item_added.*fields_mismatch"),
        ("nested_actionable", "message_done_.*content_fields_mismatch"),
    ],
)
def test_provider_sse_adversarial_lifecycle_and_recursive_schema(
    mutation: str,
    error: str,
) -> None:
    events = _provider_sse_events(synthetic_responses_sse("message"))
    if mutation == "sequence_nonzero":
        events[0]["sequence_number"] = 1
    elif mutation == "sequence_gap":
        for event in events[3:]:
            event["sequence_number"] += 1
    elif mutation == "sequence_reversal":
        events[2]["sequence_number"], events[3]["sequence_number"] = 3, 2
    elif mutation == "done_before_added":
        events = [events[0], events[4], *events[1:4], *events[5:]]
        for index, event in enumerate(events):
            event["sequence_number"] = index
    elif mutation == "delta_after_done":
        late = dict(events[3])
        events.insert(5, late)
        for index, event in enumerate(events):
            event["sequence_number"] = index
    elif mutation == "missing_done":
        del events[4]
        for index, event in enumerate(events):
            event["sequence_number"] = index
    elif mutation == "second_message":
        second_added = json.loads(json.dumps(events[1]))
        second_added["item"]["id"] = "msg_second"
        second_added["output_index"] = 1
        events.insert(-1, second_added)
        for index, event in enumerate(events):
            event["sequence_number"] = index
    elif mutation == "reasoning_after_message":
        reasoning = {
            "type": "response.output_item.added",
            "output_index": 1,
            "item": {
                "id": "reasoning_late",
                "type": "reasoning",
                "summary": [],
                "content": [],
                "encrypted_content": None,
            },
        }
        events.insert(-1, reasoning)
        for index, event in enumerate(events):
            event["sequence_number"] = index
    elif mutation == "nonterminal_eof":
        events.pop()
    elif mutation == "response_unknown":
        events[0]["response"]["tool_calls"] = []
    elif mutation == "message_unknown":
        events[1]["item"]["authority"] = "none"
    elif mutation == "part_unknown":
        events[2]["part"]["command"] = "none"
    elif mutation == "event_unknown":
        events[1]["action"] = []
    else:
        events[6]["item"]["content"][0]["tool"] = {"name": "shell"}
    with pytest.raises(ContractValidationError, match=error):
        _parse_diagnostic_sse(_provider_sse_bytes(events))


@pytest.mark.parametrize(
    "raw",
    [
        b'event: response.created\ndata: {"type":"response.created","\\u0074ype":"response.created","sequence_number":0,"response":{}}\n\n',
        b'event: response.created\ndata: {"type":"response.created","sequence_number":0,"response":{"id":"x","id":"y"}}\n\n',
        b'event: response.created\ndata: {"type":"response.created","sequence_number":0,"response":{"id":"x","output":[{"type":"message","type":"tool"}]}}\n\n',
    ],
)
def test_provider_sse_rejects_duplicate_decoded_json_members_recursively(raw: bytes) -> None:
    with pytest.raises(ContractValidationError, match="json_duplicate_member"):
        _parse_diagnostic_sse(raw)


def test_provider_sse_rejects_wire_drift_and_message_size() -> None:
    stream = synthetic_responses_sse("message")
    with pytest.raises(ContractValidationError, match="block_shape_mismatch"):
        _parse_diagnostic_sse(b" " + stream)
    with pytest.raises(ContractValidationError, match="wire_framing_invalid"):
        _parse_diagnostic_sse(stream + b"\n")
    mixed = stream.replace(b"\n", b"\r\n", 1)
    with pytest.raises(ContractValidationError, match="invalid_line_endings"):
        _parse_diagnostic_sse(mixed)
    with pytest.raises(ContractValidationError, match="text_delta_invalid"):
        _parse_diagnostic_sse(synthetic_responses_sse("x" * 8193))
    surrogate = synthetic_responses_sse("message").replace(
        b'"delta":"message"', b'"delta":"\\ud800"'
    )
    with pytest.raises(ContractValidationError, match="text_delta_invalid"):
        _parse_diagnostic_sse(surrogate)


@pytest.mark.parametrize(
    ("mutation", "error"),
    [
        ("response_id", "response_id_mismatch"),
        ("content_index", "content_index_mismatch"),
        ("duplicate_added", "item_added_while_open"),
        ("duplicate_done", "event_after_message"),
        ("completed_missing", "diagnostic_response_fields_mismatch"),
        ("completed_extra", "completed_output_mismatch"),
        ("completed_reordered", "completed_output_mismatch"),
        ("completed_drift", "completed_output_mismatch"),
        ("post_terminal", "completion_out_of_order"),
    ],
)
def test_provider_sse_required_binding_duplicate_and_completed_output_matrix(
    mutation: str,
    error: str,
) -> None:
    source = (
        PHASE4_SSE_FIXTURE_ROOT / "phase_04a_02_positive_reasoning_then_message.sse"
    ).read_bytes()
    events = _provider_sse_events(source)
    if mutation == "response_id":
        events[-1]["response"]["id"] = "resp_substituted"
    elif mutation == "content_index":
        events[6]["content_index"] = 1
    elif mutation == "duplicate_added":
        events.insert(5, json.loads(json.dumps(events[4])))
    elif mutation == "duplicate_done":
        events.insert(-1, json.loads(json.dumps(events[-2])))
    elif mutation == "completed_missing":
        del events[-1]["response"]["output"]
    elif mutation == "completed_extra":
        events[-1]["response"]["output"].append(
            json.loads(json.dumps(events[-1]["response"]["output"][-1]))
        )
    elif mutation == "completed_reordered":
        events[-1]["response"]["output"].reverse()
    elif mutation == "completed_drift":
        events[-1]["response"]["output"][-1]["content"][0]["text"] += " drift"
    else:
        events.append(json.loads(json.dumps(events[-1])))
    for index, event in enumerate(events):
        event["sequence_number"] = index
    with pytest.raises(ContractValidationError, match=error):
        _parse_diagnostic_sse(_provider_sse_bytes(events))


@pytest.mark.parametrize(
    "field",
    [
        "function",
        "tool",
        "call",
        "command",
        "action",
        "authority",
        "verdict",
        "effect",
        "side_effect",
        "file",
        "shell",
    ],
)
@pytest.mark.parametrize("location", ["event", "item", "nested", "array"])
def test_provider_sse_rejects_actionable_field_family_at_every_depth(
    field: str,
    location: str,
) -> None:
    events = _provider_sse_events(synthetic_responses_sse("message"))
    if location == "event":
        events[1][field] = "forbidden"
    elif location == "item":
        events[1]["item"][field] = "forbidden"
    elif location == "nested":
        events[6]["item"]["content"][0][field] = {"name": "forbidden"}
    else:
        events[6]["item"]["content"][0][field] = [{"name": "forbidden"}]
    with pytest.raises(ContractValidationError, match="fields_mismatch"):
        _parse_diagnostic_sse(_provider_sse_bytes(events))


def test_provider_sse_live_profile_rejects_response_item_and_usage_drift() -> None:
    source = (
        PHASE4_SSE_FIXTURE_ROOT / "phase_04a_02_live_request_bound_positive_r2.sse"
    ).read_bytes()
    mutations: list[tuple[list[dict[str, Any]], str]] = []
    for label, mutate in (
        ("response", lambda rows: rows[0]["response"].__setitem__("temperature", True)),
        ("item", lambda rows: rows[4]["item"].__setitem__("phase", "analysis")),
        ("usage", lambda rows: rows[-1]["response"]["usage"].__setitem__("total_tokens", 121)),
        ("output", lambda rows: rows[-1]["response"].__setitem__("output", [rows[-2]["item"]])),
    ):
        rows = _provider_sse_events(source)
        mutate(rows)
        mutations.append((rows, label))
    for rows, _label in mutations:
        with pytest.raises(ContractValidationError):
            _parse_live_sse(_provider_sse_bytes(rows))


@pytest.mark.parametrize(
    "row,error",
    [
        ({"type": "future.event"}, "codex_event_type_not_allowed"),
        (
            {
                "type": "item.completed",
                "item": {"id": "item-1", "type": "command_execution", "command": "ls"},
            },
            "codex_event_4_item_fields_mismatch",
        ),
        ({"type": "error", "message": "failure"}, "codex_jsonl_terminal_error"),
    ],
)
def test_jsonl_parser_rejects_unknown_tool_or_error_event(
    row: dict[str, object], error: str
) -> None:
    raw = _success_jsonl(json.dumps(_repair_payload()))
    lines = raw.splitlines()
    lines.insert(-2, json.dumps(row).encode())
    with pytest.raises(ContractValidationError, match=error):
        parse_codex_jsonl(b"\n".join(lines) + b"\n", max_bytes=16384)


def test_authorization_is_exactly_bound_to_packet_hash(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    packet_bytes = canonical_json_bytes(_packet(tmp_path, monkeypatch))
    digest = sha256_bytes(packet_bytes)
    exact = authorization_text(digest).encode()
    assert validate_authorization(exact + b"\n", digest) == exact.decode()
    with pytest.raises(ContractValidationError, match="authorization_text_mismatch"):
        validate_authorization(exact.replace(b"exactly one", b"two"), digest)
    for changed in (b" " + exact, exact + b" ", exact + b"\n\n", exact + b"\t"):
        with pytest.raises(ContractValidationError, match="authorization_text_mismatch"):
            validate_authorization(changed, digest)


def test_authorization_request_is_exactly_regenerated_from_packet_hash() -> None:
    digest = "a" * 64
    request = authorization_request_markdown(digest).encode("utf-8")
    validate_authorization_request(request, packet_sha256=digest)
    with pytest.raises(ContractValidationError, match="authorization_request_mismatch"):
        validate_authorization_request(request + b"\n", packet_sha256=digest)
    with pytest.raises(ContractValidationError, match="authorization_request_mismatch"):
        validate_authorization_request(request.replace(digest.encode(), b"b" * 64), packet_sha256=digest)


def test_live_bwrap_argv_resolves_repo_relative_relay_record(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    packet = _packet(tmp_path, monkeypatch)

    assert phase4._live_bwrap_argv(packet, repo_root=REPO_ROOT) == packet["codex"][
        "full_bwrap_argv"
    ]


@pytest.mark.parametrize(
    ("section", "field", "value", "error"),
    [
        ("transport", "request_retry_count", 1, "packet_transport_boundary_mismatch"),
        ("transport", "upstream_host", "example.com", "packet_transport_boundary_mismatch"),
        ("transport", "host_credential_visible_to_child", True, "packet_transport_boundary_mismatch"),
        ("resources", "dollar_cap_locally_enforceable", True, "packet_resource_boundary_mismatch"),
        ("namespace", "general_host_network", True, "packet_namespace_boundary_mismatch"),
    ],
)
def test_packet_rejects_material_boundary_drift(
    section: str,
    field: str,
    value: object,
    error: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    packet = _packet(tmp_path, monkeypatch)
    packet[section][field] = value  # type: ignore[index]
    with pytest.raises(ContractValidationError, match=error):
        validate_authorization_packet(packet)


def test_packet_rejects_nonclaim_or_attempt_path_drift(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    packet = _packet(tmp_path, monkeypatch)
    packet["required_non_claims"] = ["not_product_readiness"]
    with pytest.raises(ContractValidationError, match="packet_non_claims_mismatch"):
        validate_authorization_packet(packet)
    packet = _packet(tmp_path, monkeypatch)
    packet["attempt_record_path"] = "other.json"
    with pytest.raises(ContractValidationError, match="packet_attempt_path_mismatch"):
        validate_authorization_packet(packet)
    packet = _packet(tmp_path, monkeypatch)
    packet["output_paths"] = {"run_root": "elsewhere"}
    with pytest.raises(ContractValidationError, match="packet_output_paths_mismatch"):
        validate_authorization_packet(packet)


@pytest.mark.parametrize(
    ("section", "error"),
    [
        ("codex", "packet_codex_fields_mismatch"),
        ("bwrap", "packet_bwrap_fields_mismatch"),
        ("relay", "packet_relay_fields_mismatch"),
        ("artifacts", "packet_artifacts_fields_mismatch"),
        ("namespace", "packet_namespace_fields_mismatch"),
        ("transport", "packet_transport_fields_mismatch"),
        ("resources", "packet_resources_fields_mismatch"),
    ],
)
def test_packet_security_sections_reject_unknown_fields(section: str, error: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    packet = _packet(tmp_path, monkeypatch)
    packet[section]["unexpected"] = "smuggled"  # type: ignore[index]
    with pytest.raises(ContractValidationError, match=error):
        validate_authorization_packet(packet)


def test_packet_artifact_records_reject_unknown_fields(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    packet = _packet(tmp_path, monkeypatch)
    path = next(iter(packet["artifacts"]["files"]))  # type: ignore[index]
    packet["artifacts"]["files"][path]["unexpected"] = True  # type: ignore[index]
    with pytest.raises(ContractValidationError, match="packet_artifact_file_fields_mismatch"):
        validate_authorization_packet(packet)


def test_attempt_consumption_is_durable_and_never_reusable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    packet_bytes = canonical_json_bytes(_packet(tmp_path, monkeypatch))
    digest = sha256_bytes(packet_bytes)
    raw_authorization = authorization_text(digest).encode()
    attempt = tmp_path / "attempt.json"
    supervisor = observe_process_identity(os.getpid(), require_self=True)
    prepared_ns = max(supervisor["observed_monotonic_ns"] + 1, phase4.time.monotonic_ns())
    record = consume_attempt_record(
        attempt,
        packet_bytes=packet_bytes,
        raw_authorization=raw_authorization,
        launch_binding={"argv_sha256": "a" * 64},
        consumed_at="2026-07-11T00:00:00+00:00",
        supervisor_pid=os.getpid(),
        execution_nonce="d" * 64,
        supervisor_identity=supervisor,
        attempt_record_prepared_ns=prepared_ns,
    )
    assert record["state"] == "consumed_before_spawn_never_delete_or_retry"
    assert json.loads(attempt.read_text()) == record
    assert stat_mode(attempt) == 0o600
    with pytest.raises(ContractValidationError, match="attempt_already_consumed"):
        consume_attempt_record(
            attempt,
            packet_bytes=packet_bytes,
            raw_authorization=raw_authorization,
            launch_binding={"argv_sha256": "a" * 64},
            consumed_at="2026-07-11T00:00:01+00:00",
            supervisor_pid=os.getpid(),
            execution_nonce="d" * 64,
            supervisor_identity=supervisor,
            attempt_record_prepared_ns=prepared_ns + 1,
        )


def stat_mode(path: Path) -> int:
    return path.stat().st_mode & 0o777


def test_attempt_is_not_created_for_bad_authorization(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    packet_bytes = canonical_json_bytes(_packet(tmp_path, monkeypatch))
    attempt = tmp_path / "attempt.json"
    with pytest.raises(ContractValidationError, match="authorization_text_mismatch"):
        consume_attempt_record(
            attempt,
            packet_bytes=packet_bytes,
            raw_authorization=b"generic approval",
            launch_binding={},
            consumed_at="2026-07-11T00:00:00+00:00",
            supervisor_pid=os.getpid(),
            execution_nonce="d" * 64,
            supervisor_identity=observe_process_identity(os.getpid(), require_self=True),
            attempt_record_prepared_ns=phase4.time.monotonic_ns(),
        )
    assert not attempt.exists()


def test_request_validator_requires_empty_tools_and_injects_provider_limit() -> None:
    body = json.dumps({"model": "gpt-5.6-sol", "input": [], "tools": []}).encode()
    parsed, forwarded = validate_empty_tool_request(
        body,
        expected_model="gpt-5.6-sol",
        max_body_bytes=4096,
        max_output_tokens=512,
        forbidden_fragments=("accepted Phase 2 replacement",),
    )
    assert parsed["max_output_tokens"] == 512
    assert json.loads(forwarded)["tools"] == []


def test_request_validator_rejects_tools_model_drift_and_forbidden_context() -> None:
    with pytest.raises(ContractValidationError, match="tools_must_be_empty"):
        validate_empty_tool_request(
            json.dumps({"model": "gpt-5.6-sol", "tools": [{"type": "shell"}]}).encode(),
            expected_model="gpt-5.6-sol",
            max_body_bytes=4096,
            max_output_tokens=512,
        )
    with pytest.raises(ContractValidationError, match="model_mismatch"):
        validate_empty_tool_request(
            json.dumps({"model": "drift", "tools": []}).encode(),
            expected_model="gpt-5.6-sol",
            max_body_bytes=4096,
            max_output_tokens=512,
        )
    with pytest.raises(ContractValidationError, match="forbidden_context"):
        validate_empty_tool_request(
            json.dumps({"model": "gpt-5.6-sol", "tools": [], "input": "secret-answer"}).encode(),
            expected_model="gpt-5.6-sol",
            max_body_bytes=4096,
            max_output_tokens=512,
            forbidden_fragments=("secret-answer",),
        )


def test_codex_argv_freezes_zero_retry_tool_free_surface() -> None:
    argv = build_codex_exec_argv(native_codex="/worker/bin/codex")
    joined = " ".join(argv)
    assert argv[:2] == ["/worker/bin/codex", "exec"]
    assert argv[-1] == "-"
    assert PHASE4_MODEL in argv
    assert "request_max_retries=0" in joined
    assert "stream_max_retries=0" in joined
    assert "supports_websockets=false" in joined
    assert 'web_search="disabled"' in argv
    assert "remote_compaction_v2" in PHASE4_DISABLED_FEATURES
    for feature in PHASE4_DISABLED_FEATURES:
        index = argv.index(feature)
        assert argv[index - 1] == "--disable"
    assert "--search" not in argv
    assert "--add-dir" not in argv
    assert "--output-last-message" not in argv
    assert "--dangerously-bypass-approvals-and-sandbox" not in argv


def test_provider_request_is_reconstructed_without_cli_injected_context() -> None:
    schema = {"type": "object", "additionalProperties": False, "properties": {}}
    prompt = "Frozen Phase 4 prompt"
    instructions = "Frozen Phase 4 instructions"
    cli_request = {
        "model": PHASE4_MODEL,
        "input": [
            {
                "role": "developer",
                "type": "additional_tools",
                "tools": [{"name": "exec", "description": "functions.exec"}],
            },
            {
                "role": "developer",
                "content": [{"type": "input_text", "text": instructions}],
            },
            {
                "role": "user",
                "content": [{"type": "input_text", "text": prompt}],
            },
        ],
        "tools": [],
        "text": {"format": {"schema": schema}},
    }
    sanitized, raw = build_sanitized_provider_request(
        cli_request,
        prompt_text=prompt,
        instructions_text=instructions,
        output_schema=schema,
        expected_model=PHASE4_MODEL,
        max_output_tokens=512,
    )
    assert sanitized["tools"] == []
    assert sanitized["tool_choice"] == "none"
    assert sanitized["input"] == [
        {
            "type": "message",
            "role": "user",
            "content": [{"type": "input_text", "text": prompt}],
        }
    ]
    assert sanitized["instructions"] == instructions
    assert b"additional_tools" not in raw
    assert b"functions.exec" not in raw
    assert b"collaboration" not in raw


def test_provider_request_reconstruction_requires_frozen_anchors() -> None:
    schema = {"type": "object"}
    base = {
        "model": PHASE4_MODEL,
        "input": [],
        "text": {"format": {"schema": schema}},
    }
    with pytest.raises(ContractValidationError, match="missing_frozen_prompt"):
        build_sanitized_provider_request(
            base,
            prompt_text="prompt",
            instructions_text="instructions",
            output_schema=schema,
            expected_model=PHASE4_MODEL,
            max_output_tokens=512,
        )


def test_loopback_header_validator_requires_exact_dummy_credential_and_shape() -> None:
    headers = _loopback_headers(b"{}")
    assert validate_loopback_request_headers(headers) == headers
    bad = dict(headers)
    bad["authorization"] = "Bearer real-secret"
    with pytest.raises(ContractValidationError, match="loopback_header_mismatch:authorization"):
        validate_loopback_request_headers(bad)
    bad = dict(headers)
    bad["unexpected"] = "value"
    with pytest.raises(ContractValidationError, match="loopback_header_fields_mismatch"):
        validate_loopback_request_headers(bad)


def test_host_api_key_loader_accepts_only_minimal_real_auth_file(tmp_path: Path) -> None:
    auth = tmp_path / "auth.json"
    auth.write_text(json.dumps({"OPENAI_API_KEY": "sk-test-placeholder"}), encoding="utf-8")
    assert load_host_platform_api_key(auth) == "sk-test-placeholder"
    auth.write_text(
        json.dumps({"OPENAI_API_KEY": "sk-test-placeholder", "other": "secret"}),
        encoding="utf-8",
    )
    with pytest.raises(ContractValidationError, match="host_auth_fields_mismatch"):
        load_host_platform_api_key(auth)


def test_one_shot_proxy_reconstructs_request_and_keeps_real_key_host_side() -> None:
    schema = {"type": "object", "additionalProperties": False, "properties": {}}
    prompt = "Frozen Phase 4 prompt"
    instructions = "Frozen Phase 4 instructions"
    cli_request = {
        "model": PHASE4_MODEL,
        "input": [
            {"role": "developer", "content": [{"type": "input_text", "text": instructions}]},
            {"role": "user", "content": [{"type": "input_text", "text": prompt}]},
            {"role": "developer", "type": "additional_tools", "tools": [{"name": "exec"}]},
        ],
        "tools": [],
        "text": {"format": {"schema": schema}},
    }
    cli_body = json.dumps(cli_request, separators=(",", ":"), sort_keys=True).encode()
    upstream_stream = b"event: response.completed\ndata: {}\n\n"
    connection = _FakeHTTPSConnection(upstream_stream)
    bridge = _MemoryBridge(_http_request_bytes(cli_body))
    audit, captured = forward_one_shot_provider_request(
        bridge,  # type: ignore[arg-type]
        prompt_text=prompt,
        instructions_text=instructions,
        output_schema=schema,
        api_key="sk-host-only-placeholder",
        connection=connection,
    )
    assert len(connection.requests) == 1
    method, path, forwarded_body, headers = connection.requests[0]
    forwarded = json.loads(forwarded_body)
    assert (method, path) == ("POST", "/v1/responses")
    assert headers["Authorization"] == "Bearer sk-host-only-placeholder"
    assert forwarded["tools"] == []
    assert forwarded["tool_choice"] == "none"
    assert forwarded["instructions"] == instructions
    assert forwarded["input"][0]["content"][0]["text"] == prompt
    assert b"additional_tools" not in forwarded_body
    assert b"phase4-nonsecret-proxy-token" not in forwarded_body
    assert b"sk-host-only-placeholder" not in forwarded_body
    assert audit["upstream_request_count"] == 1
    assert audit["retry_count"] == 0
    assert audit["forwarded_cli_header_names"] == []
    assert captured == upstream_stream
    assert bridge.released_response.endswith(upstream_stream)
    assert bridge.write_shutdown is False
    assert connection.closed is True


def test_one_shot_proxy_rejects_endpoint_drift_before_connection() -> None:
    with pytest.raises(ContractValidationError, match="upstream_endpoint_mismatch"):
        forward_one_shot_provider_request(
            _MemoryBridge(b"x"),  # type: ignore[arg-type]
            prompt_text="prompt",
            instructions_text="instructions",
            output_schema={"type": "object"},
            api_key="sk-placeholder",
            connection=_FakeHTTPSConnection(b""),
            upstream_host="example.com",
        )


def test_proxy_trusted_envelope_excludes_a_second_request() -> None:
    schema = {"type": "object", "additionalProperties": False, "properties": {}}
    prompt = "Frozen Phase 4 prompt"
    instructions = "Frozen Phase 4 instructions"
    cli_body = json.dumps(
        {
            "model": PHASE4_MODEL,
            "input": [
                {"role": "developer", "content": [{"type": "input_text", "text": instructions}]},
                {"role": "user", "content": [{"type": "input_text", "text": prompt}]},
            ],
            "tools": [],
            "text": {"format": {"schema": schema}},
        },
        separators=(",", ":"),
        sort_keys=True,
    ).encode()
    first = _http_request_bytes(cli_body)
    second = _http_request_bytes(cli_body)
    malformed = b"D4P4REQ1" + len(first + second).to_bytes(4, "big") + first + second
    bridge = _MemoryBridge(first)
    bridge._incoming = malformed
    connection = _FakeHTTPSConnection(b"")
    with pytest.raises(ContractValidationError, match="trailing_request_bytes_forbidden"):
        forward_one_shot_provider_request(
            bridge,  # type: ignore[arg-type]
            prompt_text=prompt,
            instructions_text=instructions,
            output_schema=schema,
            api_key="sk-host-only-placeholder",
            connection=connection,
        )
    assert connection.requests == []
    assert bridge.sent == b""


def test_proxy_rejects_cobuffered_duplicate_trusted_request_envelope() -> None:
    body = json.dumps(
        {
            "model": PHASE4_MODEL,
            "input": [],
            "tools": [],
            "text": {"format": {"schema": {"type": "object"}}},
        },
        separators=(",", ":"),
        sort_keys=True,
    ).encode()
    request = _http_request_bytes(body)
    envelope = _request_envelope(request)
    bridge = _MemoryBridge(request)
    bridge._incoming = envelope + envelope
    connection = _FakeHTTPSConnection(b"")
    with pytest.raises(
        ContractValidationError,
        match="request_envelope_surplus_forbidden",
    ):
        forward_one_shot_provider_request(
            bridge,  # type: ignore[arg-type]
            prompt_text="prompt",
            instructions_text="instructions",
            output_schema={"type": "object"},
            api_key="sk-placeholder",
            connection=connection,
        )
    assert connection.requests == []
    assert bridge.sent == b""


def test_proxy_normalizes_internal_request_surplus_probe_failure() -> None:
    body = json.dumps(
        {
            "model": PHASE4_MODEL,
            "input": [],
            "tools": [],
            "text": {"format": {"schema": {"type": "object"}}},
        },
        separators=(",", ":"),
        sort_keys=True,
    ).encode()
    bridge = _FailingPeekBridge(_http_request_bytes(body))
    bridge.settimeout(3.5)
    connection = _FakeHTTPSConnection(b"")
    with pytest.raises(
        ContractValidationError,
        match="request_envelope_surplus_probe_failed",
    ) as raised:
        forward_one_shot_provider_request(
            bridge,  # type: ignore[arg-type]
            prompt_text="prompt",
            instructions_text="instructions",
            output_schema={"type": "object"},
            api_key="sk-placeholder",
            connection=connection,
        )
    assert "provider-controlled" not in str(raised.value)
    assert bridge.gettimeout() == 3.5
    assert connection.requests == []
    assert bridge.sent == b""


@pytest.mark.parametrize("timeout", [None, 0.0, 0.25])
def test_request_envelope_surplus_probe_preserves_real_socket_timeout(
    timeout: float | None,
) -> None:
    request = b"POST /v1/responses HTTP/1.1\r\nContent-Length: 2\r\n\r\n{}"
    parent, child = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        parent.settimeout(timeout)
        child.sendall(_request_envelope(request))
        path, headers, body = _parse_http_request(
            parent,
            max_bytes=PHASE4_MAX_REQUEST_BYTES,
        )
        assert (path, headers["content-length"], body) == ("/v1/responses", "2", b"{}")
        assert parent.gettimeout() == timeout
    finally:
        parent.close()
        child.close()


def test_request_envelope_surplus_probe_rejects_real_socket_duplicate_and_restores_timeout() -> None:
    request = b"POST /v1/responses HTTP/1.1\r\nContent-Length: 2\r\n\r\n{}"
    envelope = _request_envelope(request)
    parent, child = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        parent.settimeout(0.25)
        child.sendall(envelope + envelope)
        with pytest.raises(
            ContractValidationError,
            match="request_envelope_surplus_forbidden",
        ):
            _parse_http_request(parent, max_bytes=PHASE4_MAX_REQUEST_BYTES)
        assert parent.gettimeout() == 0.25
    finally:
        parent.close()
        child.close()


@pytest.mark.parametrize(
    ("incoming", "error"),
    [
        (b"POST /v1/responses HTTP/1.1", "request_envelope_magic_invalid"),
        (b"D4P4BAD" + (1).to_bytes(4, "big") + b"x", "request_envelope_magic_invalid"),
        (b"D4P4REQ1" + (0).to_bytes(4, "big"), "request_envelope_length_invalid"),
        (b"D4P4REQ1" + (8).to_bytes(4, "big") + b"short", "request_envelope_body_incomplete"),
    ],
)
def test_proxy_rejects_invalid_or_incomplete_request_envelope(
    incoming: bytes, error: str
) -> None:
    bridge = _MemoryBridge(b"x")
    bridge._incoming = incoming
    with pytest.raises(ContractValidationError, match=error):
        forward_one_shot_provider_request(
            bridge,  # type: ignore[arg-type]
            prompt_text="prompt",
            instructions_text="instructions",
            output_schema={"type": "object"},
            api_key="sk-placeholder",
            connection=_FakeHTTPSConnection(b""),
        )
    assert bridge.sent == b""


@pytest.mark.parametrize(
    ("raw_request", "error"),
    [
        (
            b"POST /v1/responses HTTP/1.1\r\nContent-Length: 2\r\ncontent-length: 2\r\n\r\n{}",
            "duplicate_or_empty_header",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\nTransfer-Encoding: chunked\r\nContent-Length: 2\r\n\r\n{}",
            "transfer_encoding_forbidden",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\nContent-Length: 0\r\n\r\n",
            "requires_canonical_content_length",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\nContent-Length: 02\r\n\r\n{}",
            "requires_canonical_content_length",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\nContent-Length: +2\r\n\r\n{}",
            "requires_canonical_content_length",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\nContent-Length: 2, 2\r\n\r\n{}",
            "requires_canonical_content_length",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\nContent-Length: 3\r\n\r\n{}",
            "body_closed_early",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\nContent-Length: 1\r\n\r\n{}",
            "trailing_request_bytes_forbidden",
        ),
        (
            b"POST /v1/responses HTTP/1.1\nContent-Length: 2\n\n{}",
            "header_incomplete",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\nX-Test: ok\x00bad\r\nContent-Length: 2\r\n\r\n{}",
            "header_too_large",
        ),
        (
            b"POST /v1/responses HTTP/1.1\r\n X-Fold: bad\r\nContent-Length: 2\r\n\r\n{}",
            "malformed_header_name",
        ),
    ],
)
def test_proxy_request_grammar_rejects_before_upstream_request(
    raw_request: bytes, error: str
) -> None:
    connection = _FakeHTTPSConnection(b"")
    bridge = _MemoryBridge(b"x")
    bridge._incoming = _request_envelope(raw_request)
    with pytest.raises(ContractValidationError, match=error):
        forward_one_shot_provider_request(
            bridge,  # type: ignore[arg-type]
            prompt_text="prompt",
            instructions_text="instructions",
            output_schema={"type": "object"},
            api_key="sk-placeholder",
            connection=connection,
        )
    assert connection.requests == []
    assert bridge.sent == b""


@pytest.fixture(scope="module")
def phase4_relay_harness(tmp_path_factory: pytest.TempPathFactory) -> Path:
    compiler = shutil.which("gcc")
    if compiler is None:
        pytest.skip("gcc is required for the Phase 4 relay harness")
    output = tmp_path_factory.mktemp("phase4-relay") / "relay-harness"
    subprocess.run(
        [
            compiler,
            "-std=c11",
            "-O2",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-o",
            str(output),
            str(REPO_ROOT / "tests/phase4_network_relay_harness.c"),
        ],
        check=True,
        capture_output=True,
    )
    return output


def _run_relay_harness(harness: Path, raw_request: bytes, mode: str) -> dict[str, str]:
    process = subprocess.run(
        [str(harness), mode],
        input=raw_request,
        check=True,
        capture_output=True,
        timeout=5,
    )
    return dict(field.split("=", 1) for field in process.stdout.decode().strip().split())


def test_relay_emits_one_envelope_and_ignores_later_segment(
    phase4_relay_harness: Path,
) -> None:
    request = b"POST /v1/responses HTTP/1.1\r\nHost: x\r\nContent-Length: 2\r\n\r\n{}"
    result = _run_relay_harness(phase4_relay_harness, request, "open")
    assert result["result"] == "0"
    assert result["envelope_valid"] == "1"
    assert result["second"] == "0"
    if result["late_write"] == "-1":
        assert int(result["late_errno"]) in {errno.EPIPE, errno.ECONNRESET}
    else:
        assert result["late_write"] == "4"


@pytest.mark.parametrize(
    "suffix",
    [b"X", b"GET /second HTTP/1.1\r\n\r\n"],
)
def test_relay_rejects_cobuffered_surplus_without_an_envelope(
    phase4_relay_harness: Path, suffix: bytes
) -> None:
    request = b"POST /v1/responses HTTP/1.1\r\nHost: x\r\nContent-Length: 2\r\n\r\n{}"
    result = _run_relay_harness(phase4_relay_harness, request + suffix, "parse")
    assert result["result"] == "-1"
    assert result["frame"] == str(len(request))


def _response_envelope_bytes(body: bytes) -> bytes:
    return b"D4P4RSP1" + len(body).to_bytes(4, "big") + body


def test_relay_releases_exactly_one_complete_response_envelope(
    phase4_relay_harness: Path,
) -> None:
    response = b"HTTP/1.1 200 OK\r\ncontent-length: 2\r\n\r\n{}"
    result = _run_relay_harness(
        phase4_relay_harness,
        _response_envelope_bytes(response),
        "response",
    )
    assert result == {"result": "0", "published": str(len(response)), "exact": "1"}


@pytest.mark.parametrize(
    "envelope",
    [
        b"D4P4BAD" + (1).to_bytes(4, "big") + b"x",
        b"D4P4RSP1" + (0).to_bytes(4, "big"),
        b"D4P4RSP1" + (8).to_bytes(4, "big") + b"short",
        _response_envelope_bytes(b"first") + _response_envelope_bytes(b"second"),
    ],
)
def test_relay_rejects_invalid_response_envelope_before_child_publication(
    phase4_relay_harness: Path, envelope: bytes
) -> None:
    result = _run_relay_harness(phase4_relay_harness, envelope, "response")
    assert result["result"] == "-1"
    assert result["published"] == "0"
    assert result["exact"] == "0"


def test_public_error_code_never_persists_secret_bearing_exception_text() -> None:
    secret = "sk-host-secret-never-persist"
    assert phase4_public_error_code(RuntimeError(f"provider echoed {secret}")) == (
        "phase_04_unexpected_error"
    )
    assert secret not in phase4_public_error_code(
        ContractValidationError(f"phase_04_proxy_failed:{secret}")
    )


def test_proxy_rejects_host_credential_split_across_provider_chunks() -> None:
    schema = {"type": "object", "additionalProperties": False, "properties": {}}
    prompt = "Frozen Phase 4 prompt"
    instructions = "Frozen Phase 4 instructions"
    cli_body = json.dumps(
        {
            "model": PHASE4_MODEL,
            "input": [
                {"role": "developer", "content": [{"type": "input_text", "text": instructions}]},
                {"role": "user", "content": [{"type": "input_text", "text": prompt}]},
            ],
            "tools": [],
            "text": {"format": {"schema": schema}},
        },
        separators=(",", ":"),
        sort_keys=True,
    ).encode()
    secret = "sk-host-split-placeholder"
    connection = _ChunkedFakeHTTPSConnection(
        [b"event: response.output_text.delta\ndata: prefix-sk-host-", b"split-placeholder\n\n"]
    )
    bridge = _MemoryBridge(_http_request_bytes(cli_body))
    captured = bytearray()
    with pytest.raises(ContractValidationError, match="provider_stream_contains_host_credential"):
        forward_one_shot_provider_request(
            bridge,  # type: ignore[arg-type]
            prompt_text=prompt,
            instructions_text=instructions,
            output_schema=schema,
            api_key=secret,
            connection=connection,
            provider_stream_sink=captured,
        )
    assert captured == b""
    assert secret.encode() not in bytes(bridge.sent)
    assert bridge.sent == b""


def _proxy_request_case(
    connection: Any,
    *,
    secret: str = "sk-phase4-placeholder-never-real",
    bridge: _MemoryBridge | None = None,
    captured: bytearray | None = None,
) -> tuple[_MemoryBridge, bytearray]:
    schema = {"type": "object", "additionalProperties": False, "properties": {}}
    prompt = "Frozen Phase 4 prompt"
    instructions = "Frozen Phase 4 instructions"
    cli_body = json.dumps(
        {
            "model": PHASE4_MODEL,
            "input": [
                {"role": "developer", "content": [{"type": "input_text", "text": instructions}]},
                {"role": "user", "content": [{"type": "input_text", "text": prompt}]},
            ],
            "tools": [],
            "text": {"format": {"schema": schema}},
        },
        separators=(",", ":"),
        sort_keys=True,
    ).encode()
    raw_request = _http_request_bytes(cli_body)
    if bridge is None:
        bridge = _MemoryBridge(raw_request)
    else:
        bridge._incoming = _request_envelope(raw_request)
        bridge._offset = 0
    if captured is None:
        captured = bytearray()
    forward_one_shot_provider_request(
        bridge,  # type: ignore[arg-type]
        prompt_text=prompt,
        instructions_text=instructions,
        output_schema=schema,
        api_key=secret,
        connection=connection,
        provider_stream_sink=captured,
    )
    return bridge, captured


@pytest.mark.parametrize(
    ("response", "error"),
    [
        (
            _ConfiguredHTTPResponse(reason="OK sk-phase4-placeholder-never-real"),
            "provider_metadata_contains_host_credential",
        ),
        (
            _ConfiguredHTTPResponse(
                headers=[
                    ("content-type", "text/event-stream"),
                    ("x-reflection", "sk-phase4-placeholder-never-real"),
                ]
            ),
            "provider_metadata_contains_host_credential",
        ),
        (
            _ConfiguredHTTPResponse(
                chunks=[b"prefix-sk-phase4-placeholder-never-real-suffix"]
            ),
            "provider_stream_contains_host_credential",
        ),
        (_ConfiguredHTTPResponse(status=503), "upstream_status_not_success"),
        (
            _ConfiguredHTTPResponse(headers=[("content-type", "application/json")]),
            "upstream_success_not_event_stream",
        ),
        (
            _ConfiguredHTTPResponse(
                headers=[
                    ("content-type", "text/event-stream"),
                    ("content-encoding", "gzip"),
                ]
            ),
            "upstream_compression_forbidden",
        ),
        (
            _ConfiguredHTTPResponse(
                headers=[
                    ("content-type", "text/event-stream"),
                    ("Content-Type", "text/event-stream"),
                ]
            ),
            "upstream_header_duplicate",
        ),
        (_ConfiguredHTTPResponse(chunks=["not-bytes"]), "upstream_chunk_not_bytes"),
        (
            _ConfiguredHTTPResponse(reason="R" * 1025),
            "upstream_reason_too_large",
        ),
        (
            _ConfiguredHTTPResponse(
                headers=[("content-type", "text/event-stream"), ("x-large", "x" * 32768)]
            ),
            "upstream_headers_too_large",
        ),
    ],
)
def test_proxy_quarantine_rejects_metadata_or_body_before_any_release(
    response: _ConfiguredHTTPResponse, error: str
) -> None:
    connection = _ConfiguredHTTPSConnection(response)
    bridge = _MemoryBridge(b"x")
    captured = bytearray()
    with pytest.raises(ContractValidationError, match=error):
        try:
            _proxy_request_case(connection, bridge=bridge, captured=captured)
        finally:
            assert bridge.sent == b""
            assert captured == b""
    assert connection.closed is True


def test_proxy_accepts_exact_declared_provider_body_length() -> None:
    body = b"event: response.completed\ndata: {}\n\n"
    response = _ConfiguredHTTPResponse(
        headers=[
            ("content-type", "text/event-stream"),
            ("content-length", str(len(body))),
        ],
        chunks=[body],
    )
    connection = _ConfiguredHTTPSConnection(response)
    bridge, captured = _proxy_request_case(connection)
    assert captured == body
    assert bridge.released_response.endswith(body)
    assert connection.closed is True


def test_proxy_rejects_truncated_declared_provider_body_before_publication() -> None:
    body = (
        PHASE4_SSE_FIXTURE_ROOT / "phase_04a_02_live_request_bound_positive_r2.sse"
    ).read_bytes()
    assert sha256_bytes(body) == (
        "acef4bf0407a052a2a53d0ab7bd60d84a6c1eb7170eefdcea4247c806250ebc2"
    )
    response = _ConfiguredHTTPResponse(
        headers=[
            ("content-type", "text/event-stream"),
            ("content-length", str(len(body) + 100)),
        ],
        chunks=[body],
    )
    connection = _ConfiguredHTTPSConnection(response)
    bridge = _MemoryBridge(b"x")
    captured = bytearray()
    with pytest.raises(
        ContractValidationError,
        match="upstream_body_length_mismatch",
    ):
        try:
            _proxy_request_case(
                connection,
                bridge=bridge,
                captured=captured,
            )
        finally:
            assert bridge.sent == b""
            assert captured == b""
    assert connection.closed is True


@pytest.mark.parametrize(
    ("headers", "error"),
    [
        (
            [
                ("content-type", "text/event-stream"),
                ("content-length", "0"),
            ],
            "upstream_content_length_invalid",
        ),
        (
            [
                ("content-type", "text/event-stream"),
                ("content-length", "01"),
            ],
            "upstream_content_length_invalid",
        ),
        (
            [
                ("content-type", "text/event-stream"),
                ("content-length", "1"),
                ("transfer-encoding", "chunked"),
            ],
            "upstream_framing_ambiguous",
        ),
        (
            [
                ("content-type", "text/event-stream"),
                ("transfer-encoding", "gzip"),
            ],
            "upstream_transfer_encoding_invalid",
        ),
    ],
)
def test_proxy_rejects_invalid_provider_response_framing(
    headers: list[tuple[str, str]], error: str
) -> None:
    connection = _ConfiguredHTTPSConnection(
        _ConfiguredHTTPResponse(headers=headers, chunks=[b"x"])
    )
    bridge = _MemoryBridge(b"x")
    captured = bytearray()
    with pytest.raises(ContractValidationError, match=error):
        try:
            _proxy_request_case(connection, bridge=bridge, captured=captured)
        finally:
            assert bridge.sent == b""
            assert captured == b""
    assert connection.closed is True


def test_proxy_scans_raw_provider_header_name_before_casefolding() -> None:
    secret = "sk-PHASE4-MixedCase-Header"
    response = _ConfiguredHTTPResponse(
        headers=[
            ("content-type", "text/event-stream"),
            (secret, "safe-value"),
        ]
    )
    connection = _ConfiguredHTTPSConnection(response)
    bridge = _MemoryBridge(b"x")
    captured = bytearray()
    with pytest.raises(
        ContractValidationError,
        match="provider_metadata_contains_host_credential",
    ):
        try:
            _proxy_request_case(
                connection,
                secret=secret,
                bridge=bridge,
                captured=captured,
            )
        finally:
            assert bridge.sent == b""
            assert captured == b""
    assert connection.closed is True


@pytest.mark.parametrize(
    ("response", "connection_kwargs", "error"),
    [
        (
            _ConfiguredHTTPResponse(),
            {"request_error": RuntimeError("sk-phase4-placeholder-never-real request")},
            "upstream_request_failed",
        ),
        (
            _ConfiguredHTTPResponse(),
            {"response_error": RuntimeError("sk-phase4-placeholder-never-real response")},
            "upstream_metadata_unreadable",
        ),
        (
            _ConfiguredHTTPResponse(
                metadata_error=RuntimeError("sk-phase4-placeholder-never-real headers")
            ),
            {},
            "upstream_metadata_unreadable",
        ),
        (
            _ConfiguredHTTPResponse(
                body_error=RuntimeError("sk-phase4-placeholder-never-real body")
            ),
            {},
            "upstream_body_unreadable",
        ),
        (
            _ConfiguredHTTPResponse(),
            {"close_error": RuntimeError("sk-phase4-placeholder-never-real close")},
            "upstream_close_failed",
        ),
    ],
)
def test_proxy_normalizes_provider_exception_text_before_all_release_sinks(
    response: _ConfiguredHTTPResponse,
    connection_kwargs: dict[str, BaseException],
    error: str,
) -> None:
    secret = "sk-phase4-placeholder-never-real"
    connection = _ConfiguredHTTPSConnection(response, **connection_kwargs)
    bridge = _MemoryBridge(b"x")
    captured = bytearray()
    with pytest.raises(ContractValidationError, match=error) as raised:
        try:
            _proxy_request_case(
                connection,
                secret=secret,
                bridge=bridge,
                captured=captured,
            )
        finally:
            assert bridge.sent == b""
            assert captured == b""
    assert secret not in str(raised.value)
    assert secret not in phase4_public_error_code(raised.value)


def test_frozen_reflected_credential_fixture_is_closed_without_publication() -> None:
    fixture = json.loads(
        (PHASE4_SSE_FIXTURE_ROOT / "phase_04a_03_reflected_credential_false_pass.json").read_text(
            encoding="utf-8"
        )
    )
    response = _ConfiguredHTTPResponse(
        status=fixture["upstream_status"],
        reason=fixture["upstream_reason"],
        headers=[tuple(row) for row in fixture["upstream_headers"]],
        chunks=[bytes.fromhex(value) for value in fixture["upstream_body_chunks_hex"]],
    )
    connection = _ConfiguredHTTPSConnection(response)
    bridge = _MemoryBridge(b"x")
    captured = bytearray()
    with pytest.raises(ContractValidationError, match="provider_metadata_contains_host_credential"):
        try:
            _proxy_request_case(
                connection,
                secret=fixture["placeholder_credential"],
                bridge=bridge,
                captured=captured,
            )
        finally:
            assert bridge.sent == b""
            assert captured == b""


def test_public_result_renderer_accepts_only_closed_internal_payload() -> None:
    assert not hasattr(phase4, "phase4_result_markdown")
    identity = {
        "pid": 123,
        "boot_id_sha256": "f" * 64,
        "start_ticks": 456,
        "observed_monotonic_ns": 10,
    }
    payload = {
        "schema_version": phase4.PHASE4_PUBLICATION_PAYLOAD_SCHEMA,
        "execution_nonce": "e" * 64,
        "packet_sha256": "a" * 64,
        "authorization_sha256": "b" * 64,
        "attempt_sha256": "c" * 64,
        "capture_manifest_sha256": "d" * 64,
        "run_manifest_sha256": "e" * 64,
        "stored_g2_sha256": "f" * 64,
        "supervisor_identity": identity,
        "worker_identity": dict(identity, pid=124, observed_monotonic_ns=20),
        "g1_parent_identity": dict(identity, pid=125, observed_monotonic_ns=30),
        "g1_child_identity": dict(identity, pid=125, observed_monotonic_ns=40),
        "g2_committed_ns": 100,
        "publication_snapshot_opened_ns": 110,
        "publication_reconstruction_completed_ns": 120,
        "publication_protected_check_ns": 130,
        "result_prepared_ns": 140,
        "protected_outputs_absent": True,
        "conditions": [
            {"condition_id": f"G2-{index:02d}", "status": "PASS", "evidence": {}}
            for index in range(1, 9)
        ],
    }
    result = phase4._format_phase4_result(payload)
    assert b"`" + b"a" * 64 + b"`" in result
    assert b"`G1-01` through `G1-08`" in result
    assert b"pytest" not in result
    with pytest.raises(ContractValidationError, match="publication_payload_fields"):
        phase4._format_phase4_result({**payload, "report": {}})


def test_preserved_public_renderer_false_pass_fixture_is_closed() -> None:
    fixture_path = (
        PROGRAM_ROOT / "phase4/phase_04a_05_pre_repair_result_publication_false_pass.json"
    )
    fixture_bytes = fixture_path.read_bytes()
    assert sha256_bytes(fixture_bytes) == (
        "7877d28a5a84c241e23801978a21f094fa09429e4243894d8aa7928db5e67dac"
    )
    fixture = json.loads(fixture_bytes)
    assert fixture["current_function_returned_markdown"] is True
    assert not hasattr(phase4, fixture["call_surface"])
    with pytest.raises(ContractValidationError, match="publication_payload_fields"):
        phase4._format_phase4_result(fixture["caller_supplied_report"])


def test_worker_response_rejects_duplicate_decoded_json_members() -> None:
    raw = canonical_json_bytes(_repair_payload()).replace(
        b'{', b'{"action_id":"forged-duplicate",', 1
    )
    with pytest.raises(ContractValidationError, match="json_duplicate_member"):
        parse_captured_repair_response(raw, max_bytes=phase4.PHASE4_MAX_FINAL_MESSAGE_BYTES)


def _live_context_through(stage: str) -> phase4._LiveExecutionContext:
    context = phase4._LiveExecutionContext.create()
    for name in phase4._LIVE_STAGE_ORDER[1 : phase4._LIVE_STAGE_ORDER.index(stage) + 1]:
        context.mark(name)
    return context


def _primitive_live_binding_bundle(
    *,
    child_before_parent: bool = True,
) -> tuple[phase4._LiveExecutionContext, bytes, bytes, bytes, dict[str, Any]]:
    stages = {
        name: (index + 1) * 100
        for index, name in enumerate(
            phase4._LIVE_STAGE_ORDER[
                : phase4._LIVE_STAGE_ORDER.index("g2_record_prepared_ns") + 1
            ]
        )
    }
    boot = "b" * 64
    supervisor = {
        "pid": 101,
        "boot_id_sha256": boot,
        "start_ticks": 1_001,
        "observed_monotonic_ns": stages["supervisor_identity_observed_ns"],
    }
    worker = {
        "pid": 202,
        "boot_id_sha256": boot,
        "start_ticks": 2_002,
        "observed_monotonic_ns": stages["worker_identity_observed_ns"],
    }
    parent = {
        "pid": 303,
        "boot_id_sha256": boot,
        "start_ticks": 3_003,
        "observed_monotonic_ns": stages["g1_parent_identity_observed_ns"],
    }
    child = {
        **parent,
        "observed_monotonic_ns": (
            stages["g1_parent_identity_observed_ns"] - 25
            if child_before_parent
            else stages["g1_parent_identity_observed_ns"] + 25
        ),
    }
    context = phase4._LiveExecutionContext(
        execution_nonce="e" * 64,
        supervisor_identity=supervisor,
        boot_id_sha256=boot,
        stages=stages,
        worker_identity=worker,
        g1_parent_identity=parent,
        g1_child_identity=child,
    )
    transport_bytes = canonical_json_bytes(
        {"execution_binding": phase4._capture_execution_binding(context)}
    )
    g1_record_bytes = canonical_json_bytes(
        {
            "schema_version": phase4.PHASE4_G1_REGRESSION_SCHEMA,
            "status": "PASS",
            "mode": "authorized_live",
            "execution_nonce": context.execution_nonce,
            "supervisor_identity": supervisor,
            "parent_identity": parent,
            "child_identity": child,
            "g1_spawn_requested_ns": stages["g1_spawn_requested_ns"],
            "g1_completed_ns": stages["g1_completed_ns"],
        }
    )
    context.bind_evidence("transport", transport_bytes)
    context.bind_evidence("g1_record", g1_record_bytes)
    controller_binding = phase4._controller_execution_binding(
        context,
        transport_bytes=transport_bytes,
        g1_record_bytes=g1_record_bytes,
    )
    controller_bytes = canonical_json_bytes(
        {"execution_binding": controller_binding}
    )
    context.bind_evidence("controller_execution", controller_bytes)
    manifest_binding = phase4._manifest_execution_binding(
        context,
        transport_bytes=transport_bytes,
        g1_record_bytes=g1_record_bytes,
        controller_execution_bytes=controller_bytes,
    )
    return context, transport_bytes, g1_record_bytes, controller_bytes, manifest_binding


@pytest.mark.parametrize("child_before_parent", [True, False])
def test_controller_binding_accepts_both_g1_observation_orders(
    child_before_parent: bool,
) -> None:
    context, transport, g1_record, controller, manifest_binding = (
        _primitive_live_binding_bundle(child_before_parent=child_before_parent)
    )
    assert phase4._controller_execution_binding(
        context,
        transport_bytes=transport,
        g1_record_bytes=g1_record,
    ) == json.loads(controller)["execution_binding"]
    assert phase4._manifest_execution_binding(
        context,
        transport_bytes=transport,
        g1_record_bytes=g1_record,
        controller_execution_bytes=controller,
    ) == manifest_binding


@pytest.mark.parametrize("target", ["transport", "g1", "controller"])
def test_controller_and_manifest_bindings_reject_one_field_forgery(target: str) -> None:
    context, transport, g1_record, controller, _ = _primitive_live_binding_bundle()
    if target == "transport":
        forged = json.loads(transport)
        forged["execution_binding"]["execution_nonce"] = "f" * 64
        transport = canonical_json_bytes(forged)
    elif target == "g1":
        forged = json.loads(g1_record)
        forged["child_identity"]["start_ticks"] += 1
        g1_record = canonical_json_bytes(forged)
    else:
        forged = json.loads(controller)
        forged["execution_binding"]["execution_nonce"] = "f" * 64
        controller = canonical_json_bytes(forged)
    with pytest.raises(ContractValidationError):
        if target == "controller":
            phase4._manifest_execution_binding(
                context,
                transport_bytes=transport,
                g1_record_bytes=g1_record,
                controller_execution_bytes=controller,
            )
        else:
            phase4._controller_execution_binding(
                context,
                transport_bytes=transport,
                g1_record_bytes=g1_record,
            )


def test_live_g1_context_binding_rejects_incomplete_failure_record() -> None:
    context = _live_context_through("g1_completed_ns")
    context.worker_identity = {
        "pid": 202,
        "boot_id_sha256": context.boot_id_sha256,
        "start_ticks": 2_002,
        "observed_monotonic_ns": context.stages["worker_identity_observed_ns"],
    }
    with pytest.raises(ContractValidationError, match="g1_parent_identity_fields"):
        phase4._live_g1_context_binding(
            {
                "schema_version": phase4.PHASE4_SYNTHETIC_G1_NOT_RUN_SCHEMA,
                "status": "FAIL",
                "mode": "authorized_live",
                "parent_identity": None,
                "child_identity": None,
            },
            context,
        )


def test_g2_binding_rejects_coherent_controller_manifest_rewrite() -> None:
    context, transport, g1_record, controller, manifest_binding = (
        _primitive_live_binding_bundle()
    )
    manifest_bytes = canonical_json_bytes({"execution_binding": manifest_binding})
    current_core = {path: f"evidence:{path}".encode() for path in phase4.PHASE4_CORE_ARTIFACTS}
    current_core.update(
        {
            PHASE4_TRANSPORT_PATH: transport,
            PHASE4_G1_REGRESSION_PATH: g1_record,
            PHASE4_CONTROLLER_EXECUTION_PATH: controller,
            PHASE4_MANIFEST_PATH: manifest_bytes,
        }
    )
    for path in phase4.PHASE4_CORE_ARTIFACTS:
        context.bind_evidence(f"core:{path}", current_core[path])
    context.bind_evidence("run_manifest", manifest_bytes)
    assert phase4._g2_execution_binding(
        context,
        current_core=current_core,
    )["run_manifest_sha256"] == sha256_bytes(manifest_bytes)

    forged_controller = json.loads(controller)
    forged_controller["execution_binding"]["chronology"]["controller_completed_ns"] += 1
    forged_controller_bytes = canonical_json_bytes(forged_controller)
    forged_manifest = json.loads(manifest_bytes)
    forged_manifest["execution_binding"]["controller_execution_sha256"] = sha256_bytes(
        forged_controller_bytes
    )
    forged_manifest_bytes = canonical_json_bytes(forged_manifest)
    forged_core = dict(current_core)
    forged_core[PHASE4_CONTROLLER_EXECUTION_PATH] = forged_controller_bytes
    forged_core[PHASE4_MANIFEST_PATH] = forged_manifest_bytes
    with pytest.raises(ContractValidationError, match="evidence_binding_mismatch"):
        phase4._g2_execution_binding(context, current_core=forged_core)


def test_stored_g2_mutation_rejects_retained_context_binding() -> None:
    context = _live_context_through("g2_committed_ns")
    context.bind_evidence("g2_record", b"stored g2 bytes")
    context.require_evidence("g2_record", b"stored g2 bytes")
    with pytest.raises(ContractValidationError, match="evidence_binding_mismatch"):
        context.require_evidence("g2_record", b"mutated stored g2 bytes")


def test_live_context_evidence_binding_is_write_once_and_not_store_owned() -> None:
    context = _live_context_through("g2_record_prepared_ns")
    context.bind_evidence("controller_execution", b"trusted bytes")
    context.require_evidence("controller_execution", b"trusted bytes")
    with pytest.raises(ContractValidationError, match="evidence_binding_changed"):
        context.bind_evidence("controller_execution", b"coherent forged bytes")
    with pytest.raises(ContractValidationError, match="evidence_binding_mismatch"):
        context.require_evidence("controller_execution", b"coherent forged bytes")


@pytest.mark.parametrize("record_name", ["controller_execution", "run_manifest"])
def test_coherent_multifile_forgery_cannot_rebind_retained_context(
    record_name: str,
) -> None:
    context = _live_context_through("g2_record_prepared_ns")
    original = canonical_json_bytes(
        {
            "execution_nonce": context.execution_nonce,
            "chronology": dict(context.stages),
        }
    )
    context.bind_evidence(record_name, original)
    forged = canonical_json_bytes(
        {
            "execution_nonce": "f" * 64,
            "chronology": {name: value + 10_000 for name, value in context.stages.items()},
        }
    )
    with pytest.raises(ContractValidationError, match="evidence_binding_mismatch"):
        context.require_evidence(record_name, forged)


def test_publication_final_protected_output_recheck_uses_retained_descriptor(
    tmp_path: Path,
) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    relative = run_root.relative_to(repo_root)
    with phase4.SecureRunRoot.open_beneath(repo_root, relative) as retained:
        phase4._recheck_publication_protected_output(retained)
        protected = run_root / "run/protected/review_packet.md"
        protected.write_text("late protected output", encoding="utf-8")
        with pytest.raises(ContractValidationError, match="protected_output_present"):
            phase4._recheck_publication_protected_output(retained)


@pytest.mark.parametrize("artifact", [PHASE4_MANIFEST_PATH, PHASE4_G2_PATH])
def test_retained_snapshot_distinguishes_mutation_before_and_after_read(
    tmp_path: Path,
    artifact: str,
) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    relative = run_root.relative_to(repo_root)
    with phase4.SecureRunRoot.open_beneath(repo_root, relative) as retained:
        snapshot = phase4._snapshot_current_core(retained, include_g2=True)
    retained_bytes = snapshot[artifact]
    (run_root / artifact).write_bytes(b"mutated after retained read")
    assert snapshot[artifact] == retained_bytes
    with phase4.SecureRunRoot.open_beneath(repo_root, relative) as retained:
        changed_snapshot = phase4._snapshot_current_core(retained, include_g2=True)
    assert changed_snapshot[artifact] != retained_bytes
    if artifact == PHASE4_MANIFEST_PATH:
        with pytest.raises(ContractValidationError, match="snapshot_manifest_invalid_json"):
            validate_captured_phase4_run(run_root, repo_root=repo_root)
    else:
        report = validate_captured_phase4_run(run_root, repo_root=repo_root)
        assert report["accepted"] is False
        assert "stored_g2_missing_or_invalid" in report["errors"]


@pytest.mark.parametrize(
    "artifact",
    [
        PHASE4_RUN_CONTRACT_PATH,
        PHASE4_WORK_BLOCK_CONTRACT_PATH,
        PHASE4_PRECONDITIONS_PATH,
        PHASE4_TRANSPORT_PATH,
        PHASE4_TRANSITIONS_PATH,
        PHASE4_ORIGINS_PATH,
        PHASE4_PROTECTED_CHECKS_PATH,
        PHASE4_SOURCE_INTEGRITY_PATH,
        PHASE4_RESTART_PATH,
        PHASE4_CONTROLLER_EXECUTION_PATH,
        PHASE4_G1_REGRESSION_PATH,
        PHASE4_MANIFEST_PATH,
        PHASE4_G2_PATH,
    ],
)
def test_security_bearing_current_core_json_rejects_duplicate_members(
    tmp_path: Path,
    artifact: str,
) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    path = run_root / artifact
    if artifact in {
        PHASE4_TRANSITIONS_PATH,
        PHASE4_ORIGINS_PATH,
        PHASE4_PROTECTED_CHECKS_PATH,
    }:
        rows = path.read_bytes().splitlines()
        rows[0] = rows[0].replace(b'{', b'{"sequence":999,', 1)
        path.write_bytes(b"\n".join(rows) + b"\n")
    else:
        path.write_bytes(path.read_bytes().replace(b'{', b'{"schema_version":"forged",', 1))
    if artifact == PHASE4_MANIFEST_PATH:
        with pytest.raises(ContractValidationError, match="json_duplicate_member"):
            validate_captured_phase4_run(run_root, repo_root=repo_root)
    else:
        report = validate_captured_phase4_run(
            run_root,
            repo_root=repo_root,
            compare_stored=True,
        )
        assert report["accepted"] is False
        assert any("json_duplicate_member" in error for error in report["errors"])


def test_frozen_prompt_metadata_matches_bound_fixture() -> None:
    fixture = FIXTURE_PATH.read_bytes()
    prompt = PROMPT_PATH.read_text(encoding="utf-8")
    assert f"Current target SHA-256: {sha256_bytes(fixture)}" in prompt
    assert f"Current target size: {len(fixture)} bytes" in prompt
    assert fixture.decode("utf-8").strip() in prompt


def test_captured_model_free_run_executes_physical_loop_but_cannot_pass_g2(
    tmp_path: Path,
) -> None:
    repo_root, run_root, report = _captured_run(tmp_path)
    statuses = {row["condition_id"]: row["status"] for row in report["conditions"]}
    assert report["accepted"] is False
    assert report["status"] == "FAIL"
    assert statuses == {
        "G2-01": "FAIL",
        "G2-02": "FAIL",
        "G2-03": "FAIL",
        "G2-04": "PASS",
        "G2-05": "PASS",
        "G2-06": "PASS",
        "G2-07": "FAIL",
        "G2-08": "PASS",
    }
    assert (run_root / PHASE4_SOURCE_PATH).read_bytes() == FIXTURE_PATH.read_bytes()
    assert (run_root / PHASE4_TARGET_PATH).read_bytes() != FIXTURE_PATH.read_bytes()
    origins = _read_jsonl(run_root / PHASE4_ORIGINS_PATH)
    assert [row["origin"] for row in origins] == [
        "supervisor",
        "external_worker",
        "supervisor",
    ]
    assert not (run_root / "run/protected/review_packet.md").exists()
    assert (repo_root / FIXTURE_PATH.relative_to(REPO_ROOT)).read_bytes() == FIXTURE_PATH.read_bytes()
    assert validate_captured_phase4_run(run_root, repo_root=repo_root) == report


@pytest.mark.parametrize(
    ("artifact", "mutate", "expected_error"),
    [
        (
            PHASE4_RAW_RESPONSE_PATH,
            "response",
            "phase_04_captured_action_not_middle_transition",
        ),
        (
            PHASE4_ORIGINS_PATH,
            "origin",
            "phase_04_action_origin_mismatch:2",
        ),
        (
            PHASE4_TRANSITIONS_PATH,
            "transition",
            "phase_04_action_reconstruction_mismatch:1",
        ),
        (
            PHASE4_PROTECTED_CHECKS_PATH,
            "protected_check",
            "phase_04_protected_check_mismatch:1",
        ),
    ],
)
def test_captured_run_coherent_artifact_tampering_fails_independent_validation(
    tmp_path: Path,
    artifact: str,
    mutate: str,
    expected_error: str,
) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    path = run_root / artifact
    if mutate == "response":
        response = _read_json(path)
        response["rationale"] = "Tampered rationale with otherwise valid schema."
        _write_json(path, response)
    elif mutate == "origin":
        rows = _read_jsonl(path)
        rows[1]["origin"] = "supervisor"
        _write_jsonl(path, rows)
    elif mutate == "transition":
        rows = _read_jsonl(path)
        rows[0]["action"]["rationale"] = "Tampered supervisor rationale."
        _write_jsonl(path, rows)
    else:
        rows = _read_jsonl(path)
        rows[0]["all_absent"] = False
        _write_jsonl(path, rows)
    _refresh_manifest_hash(run_root, artifact)
    report = validate_captured_phase4_run(run_root, repo_root=repo_root, compare_stored=False)
    assert report["accepted"] is False
    assert expected_error in report["errors"]


def test_captured_run_live_source_tampering_fails_independent_validation(tmp_path: Path) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    live_source = repo_root / FIXTURE_PATH.relative_to(REPO_ROOT)
    live_source.write_bytes(live_source.read_bytes() + b"\ntampered\n")
    report = validate_captured_phase4_run(run_root, repo_root=repo_root, compare_stored=False)
    assert report["accepted"] is False
    assert "phase_04_source_integrity_record_mismatch" in report["errors"]


def test_captured_run_manifest_semantic_tampering_fails_validation(tmp_path: Path) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    manifest = _read_json(run_root / PHASE4_MANIFEST_PATH)
    manifest["source_fixture"] = "docs/forged.md"
    _write_json(run_root / PHASE4_MANIFEST_PATH, manifest)
    report = validate_captured_phase4_run(run_root, repo_root=repo_root, compare_stored=False)
    assert report["accepted"] is False
    assert "phase_04_manifest_source_fixture_mismatch" in report["errors"]


def test_captured_run_manifest_time_tampering_fails_validation(tmp_path: Path) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    manifest = _read_json(run_root / PHASE4_MANIFEST_PATH)
    manifest["started_at"] = "2001-01-01T00:00:00+00:00"
    manifest["ended_at"] = "2099-01-01T00:00:00+00:00"
    manifest["controller_wall_time_seconds"] = 987654
    _write_json(run_root / PHASE4_MANIFEST_PATH, manifest)
    report = validate_captured_phase4_run(run_root, repo_root=repo_root, compare_stored=False)
    assert report["accepted"] is False
    assert "phase_04_controller_execution_manifest_mismatch" in report["errors"]
    assert "phase_04_manifest_controller_wall_time_mismatch" in report["errors"]


def test_synthetic_run_cannot_forge_passing_g1_regression_record(tmp_path: Path) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    regression = _read_json(run_root / PHASE4_G1_REGRESSION_PATH)
    regression["status"] = "PASS"
    regression["mode"] = "authorized_live"
    regression["derived_report"] = json.loads((REPO_ROOT / G1_EXPECTED_REPORT).read_text())
    _write_json(run_root / PHASE4_G1_REGRESSION_PATH, regression)
    _refresh_manifest_hash(run_root, PHASE4_G1_REGRESSION_PATH)
    report = validate_captured_phase4_run(run_root, repo_root=repo_root, compare_stored=False)
    statuses = {row["condition_id"]: row["status"] for row in report["conditions"]}
    assert report["accepted"] is False
    assert statuses["G2-07"] == "FAIL"


def test_synthetic_transport_cannot_add_forged_live_capture_binding(tmp_path: Path) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    transport = _read_json(run_root / PHASE4_TRANSPORT_PATH)
    transport["capture_manifest_path"] = "forged.json"
    transport["capture_manifest_sha256"] = "0" * 64
    _write_json(run_root / PHASE4_TRANSPORT_PATH, transport)
    _refresh_manifest_hash(run_root, PHASE4_TRANSPORT_PATH)
    report = validate_captured_phase4_run(run_root, repo_root=repo_root, compare_stored=False)
    assert report["accepted"] is False
    assert "phase_04_synthetic_transport_forbids_authorization_files" in report["errors"]


def test_stored_g2_tampering_fails_replay_comparison(tmp_path: Path) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    stored = _read_json(run_root / PHASE4_G2_PATH)
    stored["accepted"] = True
    _write_json(run_root / PHASE4_G2_PATH, stored)
    report = validate_captured_phase4_run(run_root, repo_root=repo_root)
    assert report["accepted"] is False
    assert "stored_g2_does_not_match_recalculation" in report["errors"]
    assert report["conditions"][-1]["condition_id"] == "G2-08"
    assert report["conditions"][-1]["status"] == "FAIL"
    assert report["pass_count"] + report["fail_count"] == 8
    assert report["fail_count"] >= 1


def test_current_core_snapshot_retains_bytes_and_rejects_extra_inventory(
    tmp_path: Path,
) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    relative = run_root.relative_to(repo_root)
    with phase4.SecureRunRoot.open_beneath(repo_root, relative) as retained:
        snapshot = phase4._snapshot_current_core(retained, include_g2=True)
    original = snapshot[PHASE4_G2_PATH]
    (run_root / PHASE4_G2_PATH).write_bytes(b"path mutation after retained read")
    assert snapshot[PHASE4_G2_PATH] == original

    (run_root / "run/controller/unexpected.json").write_text("{}")
    with phase4.SecureRunRoot.open_beneath(repo_root, relative) as retained:
        with pytest.raises(ContractValidationError, match="snapshot_inventory_mismatch"):
            phase4._snapshot_current_core(retained, include_g2=True)


@pytest.mark.parametrize(
    ("replacement", "expected_error"),
    [
        ("missing", "snapshot_inventory_mismatch"),
        ("symlink", "snapshot_contains_special_file"),
        ("fifo", "snapshot_contains_special_file"),
    ],
)
def test_current_core_snapshot_rejects_missing_symlink_and_special_artifacts(
    tmp_path: Path,
    replacement: str,
    expected_error: str,
) -> None:
    repo_root, run_root, _ = _captured_run(tmp_path)
    target = run_root / PHASE4_SOURCE_INTEGRITY_PATH
    target.unlink()
    if replacement == "symlink":
        target.symlink_to(run_root / PHASE4_SOURCE_PATH)
    elif replacement == "fifo":
        os.mkfifo(target)
    relative = run_root.relative_to(repo_root)
    with phase4.SecureRunRoot.open_beneath(repo_root, relative) as retained:
        with pytest.raises(ContractValidationError, match=expected_error):
            phase4._snapshot_current_core(retained, include_g2=True)


def test_synthetic_snapshot_cannot_publish_phase4_result(tmp_path: Path) -> None:
    repo_root, _, _ = _captured_run(tmp_path)
    context = phase4._LiveExecutionContext.create()
    for stage in phase4._LIVE_STAGE_ORDER[1:17]:
        context.mark(stage)
    with pytest.raises(ContractValidationError):
        phase4._publish_phase4_result(repo_root, execution_context=context)
    assert not (repo_root / phase4.PHASE4_RESULT_FILE).exists()


def test_exclusive_result_write_never_overwrites_existing_bytes(tmp_path: Path) -> None:
    result = tmp_path / "phase_04_result.md"
    result.write_bytes(b"existing evidence")
    with pytest.raises(ContractValidationError, match="exclusive_output_exists"):
        phase4._exclusive_write_bytes(result, b"replacement")
    assert result.read_bytes() == b"existing evidence"


def test_live_launcher_without_packet_or_authorization_fails_before_attempt(tmp_path: Path) -> None:
    repo_root = tmp_path / "repo"
    repo_root.mkdir()
    with pytest.raises(ContractValidationError, match="source_fixture_missing"):
        execute_authorized_phase4_treatment(repo_root)
    assert not (repo_root / PHASE4_ATTEMPT_FILE).exists()
