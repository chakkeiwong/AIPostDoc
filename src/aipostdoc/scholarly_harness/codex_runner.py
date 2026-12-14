from __future__ import annotations

import hashlib
import json
import os
import subprocess
import time
from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from .models import ValidationResult


RUNNER_SCHEMA_VERSION = "dynaremcp.scholarly_harness.codex_runner.v1"
READ_ONLY_MODES = {"diagnosis", "readback", "verifier"}
RUN_MODES = READ_ONLY_MODES | {"edit"}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _snapshot(root: Path, ignored: set[Path]) -> dict[str, str]:
    result: dict[str, str] = {}
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        resolved = path.resolve()
        if resolved in ignored:
            continue
        result[str(resolved.relative_to(root))] = _sha256(resolved)
    return result


def _changed_paths(before: Mapping[str, str], after: Mapping[str, str]) -> list[str]:
    return sorted(path for path in set(before) | set(after) if before.get(path) != after.get(path))


def _packet_hash(packet: Mapping[str, Any]) -> str:
    unhashed = {key: value for key, value in packet.items() if key != "packet_hash"}
    encoded = json.dumps(unhashed, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def output_schema(mode: str) -> dict[str, Any]:
    if mode not in RUN_MODES:
        raise ValueError(f"unsupported Codex runner mode {mode}")
    common = {
        "type": "object",
        "properties": {
            "frontier_id": {"type": "string"},
            "packet_hash": {"type": "string"},
            "status": {"type": "string", "enum": ["completed", "blocked"]},
            "summary": {"type": "string"},
        },
        "required": ["frontier_id", "packet_hash", "status", "summary"],
        "additionalProperties": True,
    }
    if mode == "edit":
        common["properties"].update({
            "changed_paths": {"type": "array", "items": {"type": "string"}},
            "changed_anchors": {"type": "array", "items": {"type": "string"}},
        })
        common["required"].extend(["changed_paths", "changed_anchors"])
    elif mode == "diagnosis":
        common["properties"].update({
            "baseline_tex_hash": {"type": "string"},
            "baseline_pdf_hash": {"type": "string"},
            "rendered_pages_inspected": {"type": "array", "items": {"type": "integer"}},
            "reader_failure_anchors": {"type": "array", "items": {"type": "object"}},
        })
        common["required"].extend([
            "baseline_tex_hash", "baseline_pdf_hash", "rendered_pages_inspected", "reader_failure_anchors"
        ])
    elif mode == "readback":
        common["properties"].update({
            "candidate_tex_hash": {"type": "string"},
            "candidate_pdf_hash": {"type": "string"},
            "rendered_pages_inspected": {"type": "array", "items": {"type": "integer"}},
            "anti_local_test_verdicts": {"type": "object"},
            "equation_role_verdicts": {"type": "array", "items": {"type": "object"}},
        })
        common["required"].extend([
            "candidate_tex_hash", "candidate_pdf_hash", "rendered_pages_inspected",
            "anti_local_test_verdicts", "equation_role_verdicts",
        ])
    else:
        common["properties"].update({
            "candidate_tex_hash": {"type": "string"},
            "candidate_pdf_hash": {"type": "string"},
            "verdict": {"type": "string", "enum": ["accepted", "rejected", "abstain"]},
            "findings": {"type": "array", "items": {"type": "object"}},
            "anti_local_test_verdicts": {"type": "object"},
            "equation_role_verdicts": {"type": "array", "items": {"type": "object"}},
            "parent_contribution_verdict": {"type": "string"},
        })
        common["required"].extend([
            "candidate_tex_hash", "candidate_pdf_hash", "verdict", "findings",
            "anti_local_test_verdicts", "equation_role_verdicts", "parent_contribution_verdict",
        ])
    return common


def build_codex_argv(
    *,
    codex_command: Sequence[str],
    mode: str,
    workdir: Path,
    schema_path: Path,
    output_path: Path,
    model: str = "gpt-5.6-sol",
    reasoning_effort: str = "xhigh",
    fresh: bool = True,
    thread_id: str | None = None,
) -> list[str]:
    if mode not in RUN_MODES:
        raise ValueError(f"unsupported Codex runner mode {mode}")
    sandbox = "read-only" if mode in READ_ONLY_MODES else "workspace-write"
    common = [
        "--ignore-rules",
        "--skip-git-repo-check",
        "--model",
        model,
        "--output-schema",
        str(schema_path.resolve()),
        "--output-last-message",
        str(output_path.resolve()),
        "--json",
        "--config",
        'model_provider="codex"',
        "--config",
        f'model="{model}"',
        "--config",
        f'model_reasoning_effort="{reasoning_effort}"',
        "--config",
        'web_search="disabled"',
        "--config",
        "mcp_servers={}",
        "--config",
        f'sandbox_mode="{sandbox}"',
    ]
    if thread_id:
        return [*codex_command, "exec", "resume", *common, thread_id, "-"]
    persistence = ["--ephemeral"] if fresh else []
    return [
        *codex_command,
        "exec",
        *persistence,
        "--sandbox",
        sandbox,
        "--cd",
        str(workdir.resolve()),
        *common,
        "-",
    ]


def _prompt(mode: str, packet: Mapping[str, Any]) -> str:
    authority = {
        "diagnosis": "Inspect rendered evidence and diagnose only. Do not edit any file.",
        "edit": "Edit only the packet's allowed files and anchors. Do not accept your own work.",
        "readback": "Inspect the fresh rendered candidate and report the required ledgers. Do not edit.",
        "verifier": (
            "Act as a fresh low-context read-only verifier. Do not use or infer the author's self-assessment. "
            "Accept, reject with exact rendered anchors, or abstain. Do not edit."
        ),
    }[mode]
    return (
        "You are one bounded worker in the DynareMCP scholarly authoring harness. "
        + authority
        + " Return exactly one JSON object matching the supplied schema. Compilation and filled fields do not prove "
        "readability or scientific truth. Preserve mathematical, source, typography, and reader-comprehension ledgers "
        "separately.\n\nAUTHORITATIVE_PACKET\n"
        + json.dumps(packet, sort_keys=True, separators=(",", ":"))
        + "\n"
    )


def run_codex(
    *,
    packet_path: Path,
    mode: str,
    workdir: Path,
    run_dir: Path,
    allowed_write_paths: Sequence[Path] = (),
    codex_command: Sequence[str] = ("codex",),
    timeout_seconds: int = 900,
    model: str = "gpt-5.6-sol",
    reasoning_effort: str = "xhigh",
    fresh: bool = True,
    thread_id: str | None = None,
) -> tuple[dict[str, Any] | None, ValidationResult]:
    if mode not in RUN_MODES:
        return None, ValidationResult(False, (f"unsupported Codex runner mode {mode}",))
    packet = json.loads(packet_path.read_text(encoding="utf-8"))
    if packet.get("packet_hash") != _packet_hash(packet):
        return None, ValidationResult(False, ("packet hash is stale or invalid",))
    if mode == "verifier" and any(
        key in packet for key in ("self_assessment_non_authoritative", "author_self_assessment", "desired_verdict")
    ):
        return None, ValidationResult(False, ("verifier packet leaks author self-assessment or desired verdict",))

    workdir = workdir.expanduser().resolve()
    run_dir = run_dir.expanduser().resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    schema_path = run_dir / f"{mode}_output_schema.json"
    output_path = run_dir / f"{mode}_output.json"
    stdout_path = run_dir / f"{mode}_events.jsonl"
    stderr_path = run_dir / f"{mode}_stderr.txt"
    manifest_path = run_dir / f"{mode}_manifest.json"
    schema_path.write_text(json.dumps(output_schema(mode), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    ignored = {path.resolve() for path in (schema_path, output_path, stdout_path, stderr_path, manifest_path)}
    before = _snapshot(workdir, ignored)
    argv = build_codex_argv(
        codex_command=codex_command,
        mode=mode,
        workdir=workdir,
        schema_path=schema_path,
        output_path=output_path,
        model=model,
        reasoning_effort=reasoning_effort,
        fresh=fresh,
        thread_id=thread_id,
    )
    started = datetime.now(UTC).isoformat()
    start = time.monotonic()
    timed_out = False
    try:
        process = subprocess.run(
            argv,
            input=_prompt(mode, packet).encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            cwd=workdir,
            timeout=timeout_seconds,
            env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1"},
        )
        returncode = process.returncode
        stdout = process.stdout
        stderr = process.stderr
    except subprocess.TimeoutExpired as error:
        timed_out = True
        returncode = None
        stdout = error.stdout or b""
        stderr = error.stderr or b""
    wall_time = time.monotonic() - start
    stdout_path.write_bytes(stdout)
    stderr_path.write_bytes(stderr)
    after = _snapshot(workdir, ignored)
    changed = _changed_paths(before, after)
    allowed = {
        str(path.expanduser().resolve().relative_to(workdir))
        for path in allowed_write_paths
        if path.expanduser().resolve().is_relative_to(workdir)
    }
    unauthorized = changed if mode in READ_ONLY_MODES else [path for path in changed if path not in allowed]
    errors: list[str] = []
    if timed_out:
        errors.append(f"Codex worker timed out after {timeout_seconds} seconds")
    elif returncode != 0:
        errors.append(f"Codex worker exited with status {returncode}")
    if unauthorized:
        errors.append("unauthorized worker mutations: " + ", ".join(unauthorized))
    payload: dict[str, Any] | None = None
    if not output_path.is_file():
        errors.append("Codex worker did not produce its structured output")
    else:
        try:
            payload = json.loads(output_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            errors.append("Codex worker output is not valid JSON")
        if payload is not None:
            for field in output_schema(mode)["required"]:
                if field not in payload:
                    errors.append(f"Codex worker output is missing required field {field}")
            if payload.get("frontier_id") != packet.get("frontier_id"):
                errors.append("Codex worker output targets the wrong frontier")
            if payload.get("packet_hash") != packet.get("packet_hash"):
                errors.append("Codex worker output does not bind the current packet")
            if payload.get("status") != "completed":
                errors.append("Codex worker reported a blocked result")
    manifest = {
        "schema_version": RUNNER_SCHEMA_VERSION,
        "mode": mode,
        "started_at": started,
        "wall_time_seconds": wall_time,
        "timeout_seconds": timeout_seconds,
        "timed_out": timed_out,
        "returncode": returncode,
        "packet_path": str(packet_path.resolve()),
        "packet_hash": packet.get("packet_hash"),
        "workdir": str(workdir),
        "sandbox": "read-only" if mode in READ_ONLY_MODES else "workspace-write",
        "allowed_write_paths": sorted(allowed),
        "changed_paths": changed,
        "unauthorized_mutations": unauthorized,
        "output_path": str(output_path),
        "output_sha256": _sha256(output_path) if output_path.is_file() else None,
        "stdout_path": str(stdout_path),
        "stderr_path": str(stderr_path),
        "accepted": not errors,
        "errors": errors,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return payload, ValidationResult(
        not errors,
        tuple(errors),
        details={"manifest_path": str(manifest_path), "changed_paths": changed},
    )


def parse_codex_events(stdout: bytes) -> dict[str, Any]:
    events: list[dict[str, Any]] = []
    thread_id: str | None = None
    usage: dict[str, int] = {}
    for raw_line in stdout.decode("utf-8", errors="replace").splitlines():
        if not raw_line.strip():
            continue
        try:
            event = json.loads(raw_line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        events.append(event)
        if event.get("type") == "thread.started" and isinstance(event.get("thread_id"), str):
            thread_id = event["thread_id"]
        if event.get("type") == "turn.completed" and isinstance(event.get("usage"), dict):
            usage = {
                str(key): int(value)
                for key, value in event["usage"].items()
                if isinstance(value, int)
            }
    return {"events": events, "thread_id": thread_id, "usage": usage}
