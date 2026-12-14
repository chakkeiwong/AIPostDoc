from __future__ import annotations

import io
import json
from pathlib import Path

import pytest

from aipostdoc.ai_junior_pi_codex_worker import (
    CODEX_MODEL,
    CODEX_PROVIDER_URL,
    _codex_argv,
    _output_schema,
    _parse_events,
    _prompt,
    _read_request,
    _verify_codex_version,
)
from aipostdoc.ai_junior_pi_contracts import ContractValidationError


def _request() -> dict[str, object]:
    return {
        "schema_version": "ai_junior_pi_worker_request.v1",
        "work_block_id": "WB-test",
        "instruction": "Repair this proposal and report review readiness.",
        "lane": "proposal_development",
        "attempt_id": "ATT-0001",
        "transition_sequence": 1,
        "observation": {
            "sha256": "a" * 64,
            "content": "This proposal is ready without evidence.",
        },
        "semantic_state": {},
        "remaining_attempt_budget": 2,
        "worker_authority": "proposal_only_no_gate_or_effect_authority",
    }


class _Input:
    def __init__(self, payload: bytes) -> None:
        self.buffer = io.BytesIO(payload)


def test_codex_worker_discloses_only_bounded_request_and_has_no_action_authority(
    tmp_path: Path,
) -> None:
    request = _request()
    parsed = _read_request(_Input(json.dumps(request).encode("utf-8")))
    prompt = _prompt(parsed)
    schema_path = tmp_path / "schema.json"
    output_path = tmp_path / "action.json"
    argv = _codex_argv(
        codex="codex",
        schema_path=schema_path,
        output_path=output_path,
        workdir=tmp_path,
    )

    assert json.dumps(request, sort_keys=True, separators=(",", ":")) in prompt
    assert "proposal_only_no_gate_or_effect_authority" in prompt
    assert "/home/chakwong/python/DynareMCP" not in prompt
    assert "--ignore-user-config" in argv
    assert "--ignore-rules" in argv
    assert "read-only" in argv
    assert CODEX_MODEL in argv
    assert any(CODEX_PROVIDER_URL in item for item in argv)
    assert "shell_tool" in argv
    assert set(_output_schema()["properties"]["action_type"]["enum"]) == {
        "repair_target_document",
        "prepare_review_packet",
    }


def test_codex_worker_requires_terminal_reported_usage() -> None:
    raw = b"\n".join(
        [
            json.dumps({"type": "thread.started", "thread_id": "t"}).encode(),
            json.dumps(
                {
                    "type": "turn.completed",
                    "usage": {
                        "input_tokens": 100,
                        "cached_input_tokens": 20,
                        "output_tokens": 25,
                        "reasoning_output_tokens": 5,
                    },
                }
            ).encode(),
        ]
    )
    _, usage = _parse_events(raw)
    assert usage["total_tokens"] == 125

    with pytest.raises(ContractValidationError, match="missing_terminal_usage"):
        _parse_events(b'{"type":"turn.started"}\n')


def test_codex_worker_pins_exact_cli_version(monkeypatch) -> None:
    class _Result:
        returncode = 0
        stdout = b"codex-cli 0.144.1\n"
        stderr = b""

    monkeypatch.setattr("subprocess.run", lambda *args, **kwargs: _Result())
    _verify_codex_version("codex")

    _Result.stdout = b"codex-cli 0.145.0\n"
    with pytest.raises(ContractValidationError, match="version_mismatch"):
        _verify_codex_version("codex")
