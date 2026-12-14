from __future__ import annotations

"""Resumable local orchestration for the generic scientific audit middle."""

import json
import os
from pathlib import Path
import platform
import secrets
import shlex
import shutil
import subprocess
from typing import Any, Mapping

from aipostdoc.audit.evidence_obligations import (
    generate_evidence_obligations,
    validate_evidence_obligations,
)
from aipostdoc.audit.mathdev_sidecar import (
    build_mathdev_sidecar,
    validate_mathdev_sidecar,
)
from aipostdoc.audit.scientific_graphs import (
    build_code_artifact_graph,
    build_paper_claim_graph,
    validate_code_artifact_graph,
    validate_paper_claim_graph,
)
from aipostdoc.audit.source_graph import (
    build_normalized_source_graph,
    validate_normalized_source_graph,
)
from aipostdoc.audit.specialist_review import (
    build_specialist_packets,
    validate_specialist_packets,
)
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


ENGINE_MANIFEST_SCHEMA = "audit_scientific_engine_manifest.v1"
ENGINE_STATE_SCHEMA = "audit_scientific_engine_state.v1"
ENGINE_STAGES = (
    "source_graph",
    "paper_graph",
    "code_graph",
    "evidence_obligations",
    "specialist_packets",
)
_STAGE_FILES = {
    "source_graph": "artifacts/01_source_graph.json",
    "paper_graph": "artifacts/02_paper_graph.json",
    "code_graph": "artifacts/03_code_graph.json",
    "evidence_obligations": "artifacts/04_evidence_obligations.json",
    "specialist_packets": "artifacts/05_specialist_packets.json",
}
_MATHDEV_SIDECAR_FILE = "artifacts/03b_mathdev_sidecar.json"


def prepare_scientific_engine_run(
    *,
    corpus_root: Path,
    root: Path,
    stop_after: str | None = None,
    mathdev_root: Path | None = None,
) -> dict[str, Any]:
    corpus = corpus_root.expanduser().resolve(strict=True)
    run_root = root.expanduser().resolve()
    mathdev = mathdev_root.expanduser().resolve(strict=True) if mathdev_root is not None else None
    if stop_after is not None and stop_after not in ENGINE_STAGES:
        raise ValueError("scientific_engine_stop_after_invalid")
    if run_root.exists():
        validation = validate_scientific_engine_run(run_root, corpus_root=corpus)
        if not validation["accepted"]:
            raise RuntimeError("scientific_engine_resume_invalid:" + ",".join(validation["errors"]))
        manifest = _read_json(run_root / "manifest.json")
        state = _read_json(run_root / "state.json")
        if manifest["corpus_root"] != str(corpus):
            raise RuntimeError("scientific_engine_resume_corpus_mismatch")
        configured_mathdev = manifest.get("mathdev_sidecar_config")
        if (configured_mathdev is None) != (mathdev is None):
            raise RuntimeError("scientific_engine_resume_mathdev_mode_mismatch")
        if mathdev is not None and configured_mathdev.get("mathdev_root") != str(mathdev):
            raise RuntimeError("scientific_engine_resume_mathdev_root_mismatch")
    else:
        if run_root == corpus or corpus in run_root.parents:
            raise RuntimeError("scientific_engine_output_must_be_outside_corpus")
        staging = run_root.with_name(f".{run_root.name}-prepare-{secrets.token_hex(6)}")
        try:
            (staging / "artifacts").mkdir(parents=True)
            command_argv = [
                "aipostdoc",
                "audit-replicate",
                "scientific-engine-prepare",
                "--corpus",
                str(corpus),
                "--out",
                str(run_root),
            ]
            if stop_after is not None:
                command_argv.extend(["--stop-after", stop_after])
            if mathdev is not None:
                command_argv.extend(["--mathdev-root", str(mathdev)])
            manifest = {
                "schema_version": ENGINE_MANIFEST_SCHEMA,
                "corpus_root": str(corpus),
                "git_commit": _git_commit(),
                "environment": {
                    "python": platform.python_version(),
                    "cpu_only": True,
                    "gpu_execution_performed": False,
                },
                "command": shlex.join(command_argv),
                "plan_file": "docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md",
                "author_code_execution": False,
                "external_worker_launch_count": 0,
                "artifacts": {},
                "nonclaims": [
                    "local_preparation_is_not_independent_scientific_review",
                    "prepared_packets_are_not_findings",
                    "no_runtime_or_generic_capability_claim",
                ],
            }
            if mathdev is not None:
                manifest["mathdev_sidecar_config"] = {
                    "mode": "optional_static_diagnostic",
                    "mathdev_root": str(mathdev),
                    "path": _MATHDEV_SIDECAR_FILE,
                }
            state = {
                "schema_version": ENGINE_STATE_SCHEMA,
                "status": "in_progress",
                "completed_stages": [],
                "next_stage": ENGINE_STAGES[0],
                "external_boundary": None,
            }
            _write_json(staging / "manifest.json", manifest)
            _write_json(staging / "state.json", state)
            run_root.parent.mkdir(parents=True, exist_ok=True)
            os.replace(staging, run_root)
        except Exception:
            if staging.exists():
                shutil.rmtree(staging)
            raise

    while state["next_stage"] is not None:
        stage = state["next_stage"]
        output = run_root / _STAGE_FILES[stage]
        if stage == "source_graph":
            build_normalized_source_graph(corpus_root=corpus, output_path=output)
        elif stage == "paper_graph":
            build_paper_claim_graph(
                source_graph_path=run_root / _STAGE_FILES["source_graph"],
                corpus_root=corpus,
                output_path=output,
            )
        elif stage == "code_graph":
            build_code_artifact_graph(
                source_graph_path=run_root / _STAGE_FILES["source_graph"],
                corpus_root=corpus,
                output_path=output,
            )
        elif stage == "evidence_obligations":
            sidecar_path = None
            if mathdev is not None:
                sidecar_path = run_root / _MATHDEV_SIDECAR_FILE
                sidecar = build_mathdev_sidecar(
                    corpus_root=corpus,
                    mathdev_root=mathdev,
                    output_path=sidecar_path,
                )
                manifest["artifacts"]["mathdev_sidecar"] = {
                    "path": _MATHDEV_SIDECAR_FILE,
                    "sha256": sha256_file(sidecar_path),
                    "dependency": sidecar["dependency"],
                }
            generate_evidence_obligations(
                paper_graph_path=run_root / _STAGE_FILES["paper_graph"],
                code_graph_path=run_root / _STAGE_FILES["code_graph"],
                mathdev_sidecar_path=sidecar_path,
                output_path=output,
            )
        elif stage == "specialist_packets":
            build_specialist_packets(
                obligation_path=run_root / _STAGE_FILES["evidence_obligations"],
                output_path=output,
            )
        manifest["artifacts"][stage] = {
            "path": _STAGE_FILES[stage],
            "sha256": sha256_file(output),
        }
        completed = [*state["completed_stages"], stage]
        next_stage = None if len(completed) == len(ENGINE_STAGES) else ENGINE_STAGES[len(completed)]
        state = {
            **state,
            "completed_stages": completed,
            "next_stage": next_stage,
            "status": "awaiting_specialist_results" if next_stage is None else "in_progress",
            "external_boundary": (
                {
                    "required": "fresh specialist results for all four packets",
                    "controller_worker_launch_count": 0,
                    "authority": "external workers are not launched by local preparation",
                }
                if next_stage is None
                else None
            ),
        }
        _write_json(run_root / "manifest.json", manifest)
        _write_json(run_root / "state.json", state)
        if stop_after == stage:
            break
    validation = validate_scientific_engine_run(run_root, corpus_root=corpus)
    if not validation["accepted"]:
        raise RuntimeError("scientific_engine_post_run_invalid:" + ",".join(validation["errors"]))
    return {
        "schema_version": "audit_scientific_engine_prepare_result.v1",
        "accepted": True,
        "root": str(run_root),
        "status": state["status"],
        "completed_stages": state["completed_stages"],
        "next_stage": state["next_stage"],
        "external_boundary": state["external_boundary"],
        "validation": validation,
    }


def validate_scientific_engine_run(
    root: Path, *, corpus_root: Path | None = None
) -> dict[str, Any]:
    run_root = root.expanduser().resolve(strict=True)
    errors: list[str] = []
    try:
        manifest = _read_json(run_root / "manifest.json")
        state = _read_json(run_root / "state.json")
        if manifest.get("schema_version") != ENGINE_MANIFEST_SCHEMA:
            errors.append("scientific_engine_manifest_bad_schema")
        if state.get("schema_version") != ENGINE_STATE_SCHEMA:
            errors.append("scientific_engine_state_bad_schema")
        _validate_manifest_command(manifest, run_root, errors)
        completed = state.get("completed_stages")
        if not isinstance(completed, list) or completed != list(ENGINE_STAGES[: len(completed)]):
            errors.append("scientific_engine_completed_stage_order_invalid")
            completed = []
        expected_next = None if len(completed) == len(ENGINE_STAGES) else ENGINE_STAGES[len(completed)]
        if state.get("next_stage") != expected_next:
            errors.append("scientific_engine_next_stage_invalid")
        artifacts = manifest.get("artifacts")
        if not isinstance(artifacts, Mapping):
            errors.append("scientific_engine_artifact_manifest_missing")
            artifacts = {}
        for stage in completed:
            row = artifacts.get(stage)
            path = run_root / _STAGE_FILES[stage]
            if not isinstance(row, Mapping) or row.get("path") != _STAGE_FILES[stage]:
                errors.append(f"scientific_engine_artifact_binding_missing:{stage}")
            elif not path.is_file() or sha256_file(path) != row.get("sha256"):
                errors.append(f"scientific_engine_artifact_hash_mismatch:{stage}")
                continue
            value = _read_json(path)
            if stage == "source_graph":
                validation = validate_normalized_source_graph(
                    value, corpus_root=corpus_root if corpus_root is not None else Path(manifest["corpus_root"])
                )
            elif stage == "paper_graph":
                validation = validate_paper_claim_graph(value)
            elif stage == "code_graph":
                validation = validate_code_artifact_graph(value)
            elif stage == "evidence_obligations":
                validation = validate_evidence_obligations(value)
            else:
                validation = validate_specialist_packets(value)
            if not validation["accepted"]:
                errors.extend(f"scientific_engine_stage_invalid:{stage}:{item}" for item in validation["errors"])
        sidecar_config = manifest.get("mathdev_sidecar_config")
        sidecar_row = artifacts.get("mathdev_sidecar")
        obligations_complete = "evidence_obligations" in completed
        if sidecar_config is None:
            if sidecar_row is not None:
                errors.append("scientific_engine_mathdev_artifact_without_config")
        elif not isinstance(sidecar_config, Mapping):
            errors.append("scientific_engine_mathdev_config_invalid")
        elif sidecar_config.get("mode") != "optional_static_diagnostic" or sidecar_config.get("path") != _MATHDEV_SIDECAR_FILE:
            errors.append("scientific_engine_mathdev_config_invalid")
        elif obligations_complete:
            sidecar_path = run_root / _MATHDEV_SIDECAR_FILE
            if not isinstance(sidecar_row, Mapping) or sidecar_row.get("path") != _MATHDEV_SIDECAR_FILE:
                errors.append("scientific_engine_mathdev_artifact_binding_missing")
            elif not sidecar_path.is_file() or sha256_file(sidecar_path) != sidecar_row.get("sha256"):
                errors.append("scientific_engine_mathdev_artifact_hash_mismatch")
            else:
                sidecar = _read_json(sidecar_path)
                mathdev_validation = validate_mathdev_sidecar(
                    sidecar,
                    corpus_root=(
                        corpus_root
                        if corpus_root is not None
                        else Path(manifest["corpus_root"])
                    ),
                    mathdev_root=Path(str(sidecar_config.get("mathdev_root"))),
                )
                if not mathdev_validation["accepted"]:
                    errors.extend(
                        f"scientific_engine_mathdev_invalid:{item}"
                        for item in mathdev_validation["errors"]
                    )
                if sidecar_row.get("dependency") != sidecar.get("dependency"):
                    errors.append("scientific_engine_mathdev_dependency_binding_mismatch")
        if state.get("status") == "awaiting_specialist_results":
            boundary = state.get("external_boundary")
            if not isinstance(boundary, Mapping) or boundary.get("controller_worker_launch_count") != 0:
                errors.append("scientific_engine_external_boundary_invalid")
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        errors.append(str(exc))
    return {
        "schema_version": "audit_scientific_engine_validation.v1",
        "accepted": not errors,
        "root": str(run_root),
        "status": locals().get("state", {}).get("status"),
        "completed_stage_count": len(locals().get("state", {}).get("completed_stages", [])),
        "errors": sorted(set(errors)),
    }


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise TypeError(f"json_object_required:{path}")
    return value


def _validate_manifest_command(
    manifest: Mapping[str, Any], run_root: Path, errors: list[str]
) -> None:
    command = manifest.get("command")
    if not isinstance(command, str):
        errors.append("scientific_engine_manifest_command_invalid")
        return
    try:
        argv = shlex.split(command)
    except ValueError:
        errors.append("scientific_engine_manifest_command_invalid")
        return
    if argv[:3] not in (
        ["aipostdoc", "audit-replicate", "scientific-engine-prepare"],
        ["dynaremcp", "audit-replicate", "scientific-engine-prepare"],
    ):
        errors.append("scientific_engine_manifest_command_invalid")
        return
    expected = {
        "--corpus": str(manifest.get("corpus_root")),
        "--out": str(run_root),
    }
    sidecar = manifest.get("mathdev_sidecar_config")
    if isinstance(sidecar, Mapping):
        expected["--mathdev-root"] = str(sidecar.get("mathdev_root"))
    elif "--mathdev-root" in argv:
        errors.append("scientific_engine_manifest_command_mathdev_unbound")
    for flag, value in expected.items():
        if flag not in argv:
            errors.append(f"scientific_engine_manifest_command_missing:{flag}")
            continue
        index = argv.index(flag)
        if index + 1 >= len(argv) or argv[index + 1] != value:
            errors.append(f"scientific_engine_manifest_command_value_mismatch:{flag}")


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    temporary = path.with_name(f".{path.name}.tmp-{secrets.token_hex(6)}")
    try:
        temporary.write_bytes(canonical_json_bytes(value))
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def _git_commit() -> str | None:
    try:
        return subprocess.run(
            ["git", "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None
