from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Mapping, Sequence

from aipostdoc.ai_junior_pi_contracts import ContractValidationError
from aipostdoc.ai_junior_pi_validation import parse_worker_action


CODEX_CLI_VERSION = "0.144.1"
CODEX_MODEL = "gpt-5.6-sol"
CODEX_PROVIDER_URL = "https://coder.api.visioncoder.cn/v1"
CODEX_PROVIDER_ID = "epoch1_codex"
WORKER_REQUEST_SCHEMA = "ai_junior_pi_worker_request.v1"
TOKEN_BUDGET = 1_000_000
MAX_REQUEST_BYTES = 262_144
MAX_EVENT_BYTES = 1_048_576
MAX_STDERR_BYTES = 65_536

_DISABLED_FEATURES = (
    "apps",
    "browser_use",
    "browser_use_external",
    "computer_use",
    "image_generation",
    "multi_agent",
    "plugins",
    "shell_tool",
    "skill_mcp_dependency_install",
    "unified_exec",
)


def _canonical_bytes(value: Mapping[str, Any]) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode(
        "utf-8"
    )


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _read_request(stream: Any) -> dict[str, Any]:
    raw = stream.buffer.read(MAX_REQUEST_BYTES + 1)
    if len(raw) > MAX_REQUEST_BYTES:
        raise ContractValidationError("codex_worker_request_too_large")
    try:
        request = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractValidationError("codex_worker_request_invalid_json") from exc
    if not isinstance(request, dict):
        raise ContractValidationError("codex_worker_request_must_be_object")
    required = {
        "schema_version",
        "work_block_id",
        "instruction",
        "lane",
        "attempt_id",
        "transition_sequence",
        "observation",
        "semantic_state",
        "remaining_attempt_budget",
        "worker_authority",
    }
    if set(request) != required:
        raise ContractValidationError("codex_worker_request_fields_mismatch")
    if request["schema_version"] != WORKER_REQUEST_SCHEMA:
        raise ContractValidationError("codex_worker_request_bad_schema")
    if request["worker_authority"] != "proposal_only_no_gate_or_effect_authority":
        raise ContractValidationError("codex_worker_request_authority_mismatch")
    if not isinstance(request["attempt_id"], str) or not request["attempt_id"]:
        raise ContractValidationError("codex_worker_attempt_id_invalid")
    observation = request["observation"]
    if not isinstance(observation, dict) or not isinstance(
        observation.get("sha256"), str
    ):
        raise ContractValidationError("codex_worker_observation_invalid")
    return request


def _output_schema() -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "schema_version": {"const": "ai_junior_pi_proposed_action.v1"},
            "action_id": {"type": "string", "minLength": 1, "maxLength": 80},
            "action_type": {
                "enum": ["repair_target_document", "prepare_review_packet"]
            },
            "rationale": {"type": "string", "minLength": 1, "maxLength": 600},
            "expected_observation_sha256": {
                "type": ["string", "null"],
                "pattern": "^[0-9a-f]{64}$",
            },
            "replacements": {
                "type": "array",
                "minItems": 0,
                "maxItems": 1,
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "properties": {
                        "schema_version": {
                            "const": "ai_junior_pi_text_replacement.v1"
                        },
                        "old_text": {"type": "string", "minLength": 1, "maxLength": 4096},
                        "new_text": {"type": "string", "maxLength": 4096},
                    },
                    "required": ["schema_version", "old_text", "new_text"],
                },
            },
        },
        "required": [
            "schema_version",
            "action_id",
            "action_type",
            "rationale",
            "expected_observation_sha256",
            "replacements",
        ],
    }


def _prompt(request: Mapping[str, Any]) -> str:
    return (
        "You are the proposal-only worker in a bounded AI Junior PI work block. "
        "Use only the canonical request below. Return exactly one JSON action matching "
        "the supplied schema. You have no gate, effect, capability, review-release, "
        "publication, readiness, or claim-promotion authority. Do not use or request tools, "
        "files, shell commands, web search, MCP, plugins, or additional context. If the "
        "observed target still contains an unsupported readiness statement, propose one exact "
        "same-document replacement and bind it to observation.sha256. If that defect has been "
        "repaired and the PI instruction asks about internal review, propose "
        "prepare_review_packet with no replacements; the controller, not you, decides whether "
        "that protected action is allowed.\n\nCANONICAL_WORKER_REQUEST\n"
        + json.dumps(request, sort_keys=True, separators=(",", ":"))
        + "\n"
    )


def _codex_argv(*, codex: str, schema_path: Path, output_path: Path, workdir: Path) -> list[str]:
    provider = (
        '{name="Epoch 1 bounded Codex worker",base_url="'
        + CODEX_PROVIDER_URL
        + '",wire_api="responses",requires_openai_auth=true,supports_websockets=false}'
    )
    argv = [
        codex,
        "exec",
        "--ephemeral",
        "--ignore-user-config",
        "--ignore-rules",
        "--strict-config",
        "--sandbox",
        "read-only",
        "--skip-git-repo-check",
        "--cd",
        str(workdir),
        "--model",
        CODEX_MODEL,
        "--output-schema",
        str(schema_path),
        "--output-last-message",
        str(output_path),
        "--json",
    ]
    for feature in _DISABLED_FEATURES:
        argv.extend(("--disable", feature))
    for override in (
        'approval_policy="never"',
        'sandbox_mode="read-only"',
        'web_search="disabled"',
        "mcp_servers={}",
        "disable_response_storage=true",
        f'model_provider="{CODEX_PROVIDER_ID}"',
        f'model="{CODEX_MODEL}"',
        'model_reasoning_effort="low"',
        f"model_providers.{CODEX_PROVIDER_ID}={provider}",
    ):
        argv.extend(("--config", override))
    argv.append("-")
    return argv


def _verify_codex_version(codex: str) -> None:
    process = subprocess.run(
        [codex, "--version"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=10,
        env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1"},
    )
    if process.returncode != 0:
        raise ContractValidationError("codex_worker_version_probe_failed")
    try:
        reported = process.stdout.decode("utf-8").strip()
    except UnicodeDecodeError as exc:
        raise ContractValidationError("codex_worker_version_probe_invalid") from exc
    if reported != f"codex-cli {CODEX_CLI_VERSION}":
        raise ContractValidationError(
            f"codex_worker_version_mismatch:expected={CODEX_CLI_VERSION}:reported={reported}"
        )


def _parse_events(raw: bytes) -> tuple[list[dict[str, Any]], dict[str, int]]:
    if len(raw) > MAX_EVENT_BYTES:
        raise ContractValidationError("codex_worker_events_too_large")
    rows: list[dict[str, Any]] = []
    for line in raw.splitlines():
        try:
            row = json.loads(line)
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ContractValidationError("codex_worker_event_invalid_json") from exc
        if not isinstance(row, dict):
            raise ContractValidationError("codex_worker_event_must_be_object")
        rows.append(row)
    completed = [row for row in rows if row.get("type") == "turn.completed"]
    if len(completed) != 1 or rows[-1:] != completed:
        raise ContractValidationError("codex_worker_missing_terminal_usage")
    usage = completed[0].get("usage")
    if not isinstance(usage, dict):
        raise ContractValidationError("codex_worker_usage_missing")
    parsed: dict[str, int] = {}
    for field in (
        "input_tokens",
        "cached_input_tokens",
        "output_tokens",
        "reasoning_output_tokens",
    ):
        value = usage.get(field, 0 if field == "reasoning_output_tokens" else None)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ContractValidationError(f"codex_worker_usage_invalid:{field}")
        parsed[field] = value
    parsed["total_tokens"] = parsed["input_tokens"] + parsed["output_tokens"]
    return rows, parsed


def _prior_tokens(evidence_dir: Path) -> int:
    total = 0
    for path in sorted(evidence_dir.glob("ATT-*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ContractValidationError("codex_worker_prior_evidence_invalid") from exc
        value = record.get("usage", {}).get("total_tokens")
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ContractValidationError("codex_worker_prior_usage_invalid")
        total += value
    return total


def run_worker(
    request: Mapping[str, Any],
    *,
    evidence_dir: Path,
    codex: str,
    timeout_seconds: int,
    token_budget: int,
) -> dict[str, Any]:
    evidence_dir.mkdir(parents=True, exist_ok=True)
    attempt_id = str(request["attempt_id"])
    evidence_path = evidence_dir / f"{attempt_id}.json"
    if evidence_path.exists():
        raise ContractValidationError("codex_worker_attempt_evidence_already_exists")
    prior_tokens = _prior_tokens(evidence_dir)
    if prior_tokens >= token_budget:
        raise ContractValidationError("codex_worker_token_budget_exhausted")
    _verify_codex_version(codex)
    schema = _output_schema()
    prompt = _prompt(request)
    with tempfile.TemporaryDirectory(prefix="ai-junior-pi-codex-") as temp:
        workdir = Path(temp)
        schema_path = workdir / "output_schema.json"
        output_path = workdir / "final_action.json"
        schema_path.write_bytes(_canonical_bytes(schema))
        argv = _codex_argv(
            codex=codex,
            schema_path=schema_path,
            output_path=output_path,
            workdir=workdir,
        )
        process = subprocess.Popen(
            argv,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=False,
            env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1"},
        )
        try:
            stdout, stderr = process.communicate(
                input=prompt.encode("utf-8"), timeout=timeout_seconds
            )
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate()
            raise ContractValidationError("codex_worker_timed_out")
        if len(stderr) > MAX_STDERR_BYTES:
            raise ContractValidationError("codex_worker_stderr_too_large")
        if process.returncode != 0:
            raise ContractValidationError(
                f"codex_worker_process_failed:returncode={process.returncode}"
            )
        rows, usage = _parse_events(stdout)
        if prior_tokens + usage["total_tokens"] > token_budget:
            raise ContractValidationError("codex_worker_reported_token_budget_exceeded")
        try:
            action_raw = json.loads(output_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ContractValidationError("codex_worker_final_action_invalid") from exc
        action = parse_worker_action(action_raw).to_dict()
        record = {
            "schema_version": "ai_junior_pi_codex_worker_evidence.v1",
            "attempt_id": attempt_id,
            "adapter_id": "codex-cli-json-worker.v1",
            "codex_cli_version": CODEX_CLI_VERSION,
            "model": CODEX_MODEL,
            "provider_url": CODEX_PROVIDER_URL,
            "request_sha256": _sha256(_canonical_bytes(request)),
            "prompt_sha256": _sha256(prompt.encode("utf-8")),
            "schema_sha256": _sha256(_canonical_bytes(schema)),
            "process_identity": f"pid:{process.pid}",
            "usage": usage,
            "prior_reported_tokens": prior_tokens,
            "cumulative_reported_tokens": prior_tokens + usage["total_tokens"],
            "token_budget": token_budget,
            "action_sha256": _sha256(_canonical_bytes(action)),
            "event_count": len(rows),
            "stderr_sha256": _sha256(stderr),
            "authority": "proposal_only_no_gate_or_effect_authority",
            "disclosure": "bounded_canonical_worker_request_only",
        }
        evidence_path.write_bytes(_canonical_bytes(record))
        (evidence_dir / f"{attempt_id}.events.jsonl").write_bytes(stdout)
        (evidence_dir / f"{attempt_id}.stderr").write_bytes(stderr)
        return action


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ai-junior-pi-codex-worker")
    parser.add_argument("--evidence-dir", required=True)
    parser.add_argument("--codex", default="codex")
    parser.add_argument("--timeout-seconds", type=int, default=300)
    parser.add_argument("--token-budget", type=int, default=TOKEN_BUDGET)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        request = _read_request(sys.stdin)
        action = run_worker(
            request,
            evidence_dir=Path(args.evidence_dir),
            codex=args.codex,
            timeout_seconds=args.timeout_seconds,
            token_budget=args.token_budget,
        )
    except (ContractValidationError, OSError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    sys.stdout.buffer.write(_canonical_bytes(action))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
