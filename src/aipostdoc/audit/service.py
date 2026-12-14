from __future__ import annotations

import json
from pathlib import Path
import platform
import os
import secrets
import shutil
import subprocess
from datetime import datetime, timezone
from typing import Any

from aipostdoc.audit.cases import default_case_registry
from aipostdoc.audit.cases.manifest import ManifestRecipePlugin
from aipostdoc.audit.domain import WORKFLOW_ORDER, AuditContractError, WorkflowStage
from aipostdoc.audit.recipe import (
    MANIFEST_PLUGIN_ID,
    PaperMetadata,
    ResearchRecipe,
    load_paper_and_recipe,
)
from aipostdoc.audit.reviewed_recipe import (
    compile_reviewed_recipe,
    load_reviewed_recipe_candidate,
    validate_reviewed_recipe_candidate,
)
from aipostdoc.audit.draft import produce_scientific_draft
from aipostdoc.audit.reporting import (
    build_run_report,
    validate_final_outputs,
    write_run_report,
)
from aipostdoc.audit.store import AuditRunStore
from aipostdoc.audit.store import canonical_json_bytes, sha256_file
from aipostdoc.audit.workflow import AuditWorkflow


def is_core_run(root: Path) -> bool:
    manifest = root / "manifest.json"
    if not manifest.is_file():
        return False
    try:
        value = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return isinstance(value, dict) and value.get("schema_version") == AuditRunStore.manifest_schema


def run_case(*, plugin_id: str, root: Path, run_id: str | None = None) -> dict[str, Any]:
    plugin = default_case_registry().resolve(plugin_id)
    git_provenance = _resolve_git_provenance()
    store = AuditRunStore.create(
        root,
        run_id=run_id or f"audit-{plugin.paper_id}",
        paper_id=plugin.paper_id,
        paper_title=plugin.paper_title,
        case_plugin=plugin.plugin_id,
        nonclaims=plugin.evidence_contract.nonclaims,
        evidence_contract=plugin.evidence_contract,
        run_context={
            "command": f"aipostdoc audit-replicate run --case {plugin_id} --out {root}",
            "environment": {
                "python": platform.python_version(),
                "cpu_only": True,
                "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
            },
            "git_commit": git_provenance["commit"],
            "git_provenance": git_provenance,
            "started_at_utc": datetime.now(timezone.utc).isoformat(),
            "data_version": "promoted reviewed-evidence witnesses",
            "random_seeds": "N/A: deterministic reviewed-evidence replay",
            "plan_file": "docs/plans/audit_replicate_refactor_program_2026_07_15.md",
            "result_file": (
                "docs/plans/audit_replicate_refactor_program_2026_07_15/"
                "results/T9_result.md"
            ),
            "scientific_execution": False,
        },
    )
    result = _resume_plugin(store)
    if result["status"] == "closed":
        paths = write_run_report(store)
        result["report_paths"] = {key: str(path) for key, path in paths.items()}
    return result


def run_manifest(
    *,
    paper_path: Path,
    corpus_root: Path,
    root: Path,
    run_id: str | None = None,
    stop_after: WorkflowStage | None = None,
    repair_parent: dict[str, Any] | None = None,
    reviewed_candidate_root: Path | None = None,
    allow_reviewed_command_runtime: bool = False,
    invocation_command: str | None = None,
) -> dict[str, Any]:
    paper_path = paper_path.expanduser().resolve(strict=True)
    corpus_root = corpus_root.expanduser().resolve(strict=True)
    if not corpus_root.is_dir() or corpus_root.is_symlink():
        raise AuditContractError("manifest_corpus_must_be_regular_directory")
    reviewed_candidate: dict[str, Any] | None = None
    reviewed_validation: dict[str, Any] | None = None
    if reviewed_candidate_root is None:
        paper, source_recipe = load_paper_and_recipe(paper_path, corpus_root)
        recipe_file_sha256 = sha256_file(corpus_root / "audit_recipe.json")
        input_mode = "manifest_recipe"
    else:
        reviewed_candidate_root = reviewed_candidate_root.expanduser().resolve(strict=True)
        recipe_value, reviewed_validation = load_reviewed_recipe_candidate(
            reviewed_candidate_root, corpus_root=corpus_root
        )
        reviewed_candidate = json.loads(
            (reviewed_candidate_root / "reviewed_recipe_candidate.json").read_text(
                encoding="utf-8"
            )
        )
        paper = PaperMetadata.from_path(paper_path)
        source_recipe = ResearchRecipe(recipe_value, corpus_root)
        if sha256_file(paper_path) != reviewed_candidate.get("bindings", {}).get(
            "paper_sha256"
        ):
            raise AuditContractError("reviewed_candidate_paper_sha256_mismatch")
        if paper.paper_id != source_recipe.paper_id:
            raise AuditContractError("paper_recipe_identity_mismatch")
        source_ids = {row.object_id for row in source_recipe.sources}
        if not set(paper.primary_source_ids) <= source_ids:
            raise AuditContractError("paper_primary_source_not_in_recipe")
        if source_recipe.runtime.mode == "command" and not allow_reviewed_command_runtime:
            raise AuditContractError("reviewed_command_runtime_operator_opt_in_required")
        recipe_file_sha256 = __import__("hashlib").sha256(
            canonical_json_bytes(source_recipe.value)
        ).hexdigest()
        input_mode = "reviewed_recipe_candidate"
    git_provenance = _resolve_git_provenance()
    root = root.expanduser().resolve()
    if root == corpus_root or corpus_root in root.parents:
        raise AuditContractError("manifest_output_must_be_outside_corpus")
    if root.exists():
        raise FileExistsError("audit_run_root_must_not_exist")
    staging = root.with_name(f".{root.name}-bootstrap-{secrets.token_hex(6)}")
    command_text = invocation_command or (
        "aipostdoc audit-replicate run "
        f"--paper {paper_path} --corpus {corpus_root} --out {root}"
        if reviewed_candidate_root is None
        else (
            "aipostdoc audit-replicate run-reviewed "
            f"--paper {paper_path} --corpus {corpus_root} "
            f"--candidate {reviewed_candidate_root} --out {root}"
            + (
                " --allow-command-runtime"
                if allow_reviewed_command_runtime
                else ""
            )
        )
    )
    try:
        store = AuditRunStore.create(
            staging,
            run_id=run_id or f"audit-{paper.paper_id}",
            paper_id=paper.paper_id,
            paper_title=paper.title,
            case_plugin=MANIFEST_PLUGIN_ID,
            nonclaims=source_recipe.evidence_contract.nonclaims,
            evidence_contract=source_recipe.evidence_contract,
            run_context={
                "command": command_text,
                "environment": {
                    "python": platform.python_version(),
                    "cpu_only": True,
                    "cuda_visible_devices": "-1",
                },
                "git_commit": git_provenance["commit"],
                "git_provenance": git_provenance,
                "started_at_utc": datetime.now(timezone.utc).isoformat(),
                "data_version": source_recipe.run_manifest.data_version,
                "random_seeds": source_recipe.run_manifest.random_seeds,
                "plan_file": source_recipe.run_manifest.plan_file,
                "result_file": source_recipe.run_manifest.result_file,
                "scientific_execution": source_recipe.runtime.mode == "command",
                "input_mode": input_mode,
                "paper_input_name": paper_path.name,
                "recipe_sha256": source_recipe.sha256,
                "recipe_file_sha256": recipe_file_sha256,
                "reviewed_candidate": (
                    None
                    if reviewed_candidate is None
                    else {
                        "root_name": reviewed_candidate_root.name,
                        "candidate_sha256": sha256_file(
                            reviewed_candidate_root / "reviewed_recipe_candidate.json"
                        ),
                        "manifest_sha256": sha256_file(
                            reviewed_candidate_root / "manifest.json"
                        ),
                        "review_sha256": reviewed_candidate["bindings"]["review_sha256"],
                        "review_status": reviewed_candidate["review_status"],
                        "runtime_mode": reviewed_validation["runtime_mode"],
                        "command_runtime_operator_opt_in": bool(
                            allow_reviewed_command_runtime
                        ),
                    }
                ),
                "repair_parent": dict(repair_parent or {}),
            },
        )
        inputs = store.root / "inputs"
        inputs.mkdir()
        if repair_parent:
            parent_root = Path(repair_parent["run_dir"])
            repair_inputs = inputs / "repair_parent"
            repair_inputs.mkdir()
            for name in ("manifest.json", "state.json", "events.jsonl", "artifacts.jsonl"):
                source = parent_root / name
                expected = repair_parent[f"{Path(name).stem}_sha256"]
                if sha256_file(source) != expected:
                    raise AuditContractError(f"manifest_repair_parent_drift:{name}")
                shutil.copyfile(source, repair_inputs / name)
        shutil.copyfile(paper_path, inputs / "paper.json")
        _copy_corpus(corpus_root, inputs / "corpus")
        if reviewed_candidate_root is not None:
            (inputs / "audit_recipe.json").write_bytes(
                canonical_json_bytes(source_recipe.value)
            )
            _copy_corpus(reviewed_candidate_root, inputs / "reviewed_candidate")
        else:
            shutil.copyfile(
                inputs / "corpus" / "audit_recipe.json", inputs / "audit_recipe.json"
            )
        snapshot_paper = PaperMetadata.from_path(inputs / "paper.json")
        snapshot_recipe = ResearchRecipe(
            json.loads((inputs / "audit_recipe.json").read_text(encoding="utf-8")),
            inputs / "corpus",
        )
        if snapshot_paper != paper or snapshot_recipe.sha256 != source_recipe.sha256:
            raise AuditContractError("manifest_bootstrap_snapshot_mismatch")
        root.parent.mkdir(parents=True, exist_ok=True)
        os.replace(staging, root)
    except Exception:
        if staging.exists():
            shutil.rmtree(staging)
        raise
    store = AuditRunStore(root)
    result = _resume_plugin(store, stop_after=stop_after)
    if result["status"] == "closed":
        paths = write_run_report(store)
        result["report_paths"] = {key: str(path) for key, path in paths.items()}
    return result


def run_reviewed_from_source(
    *,
    paper_path: Path,
    corpus_root: Path,
    review_path: Path,
    root: Path,
    work_root: Path,
    run_id: str | None = None,
    allow_reviewed_command_runtime: bool = False,
) -> dict[str, Any]:
    """Run draft, review compilation, and the reviewed workflow in one command.

    The review remains a supplied input. This function does not author or
    approve scientific findings or infer reviewer independence.
    """

    paper_path = paper_path.expanduser().resolve(strict=True)
    corpus_root = corpus_root.expanduser().resolve(strict=True)
    review_path = review_path.expanduser().resolve(strict=True)
    root = root.expanduser().resolve()
    work_root = work_root.expanduser().resolve()
    if root.exists():
        raise FileExistsError("audit_run_root_must_not_exist")
    if work_root.exists():
        raise FileExistsError("audit_work_root_must_not_exist")
    if root == work_root or root in work_root.parents or work_root in root.parents:
        raise AuditContractError("reviewed_source_work_and_run_roots_must_be_separate")
    draft_root = work_root / "draft"
    candidate_root = work_root / "candidate"
    try:
        draft = produce_scientific_draft(
            paper_path=paper_path,
            corpus_root=corpus_root,
            root=draft_root,
        )
        if not draft["accepted"] or draft["status"] != "complete":
            raise AuditContractError("reviewed_source_draft_not_complete")
        candidate = compile_reviewed_recipe(
            draft_root=draft_root,
            review_path=review_path,
            corpus_root=corpus_root,
            root=candidate_root,
        )
        if not candidate["accepted"]:
            raise AuditContractError("reviewed_source_candidate_not_accepted")
        run = run_manifest(
            paper_path=paper_path,
            corpus_root=corpus_root,
            root=root,
            run_id=run_id,
            reviewed_candidate_root=candidate_root,
            allow_reviewed_command_runtime=allow_reviewed_command_runtime,
            invocation_command=(
                "aipostdoc audit-replicate run-reviewed-from-source "
                f"--paper {paper_path} --corpus {corpus_root} "
                f"--review {review_path} --work {work_root} --out {root}"
                + (f" --run-id {run_id}" if run_id is not None else "")
                + (
                    " --allow-command-runtime"
                    if allow_reviewed_command_runtime
                    else ""
                )
            ),
        )
    except Exception:
        if not root.exists() and work_root.exists():
            shutil.rmtree(work_root)
        raise
    return {
        "schema_version": "audit_reviewed_source_run_result.v1",
        "accepted": bool(run.get("accepted")),
        "paper_id": run.get("paper_id"),
        "status": run.get("status"),
        "scientific_outcome": run.get("scientific_outcome"),
        "draft_root": str(draft_root),
        "candidate_root": str(candidate_root),
        "run_root": str(root),
        "review_authority": "supplied_scientific_review",
        "review_generated": False,
        "run": run,
        "nonclaims": [
            "orchestration_success_is_not_scientific_correctness",
            "supplied_review_is_not_universal_scientific_authority",
        ],
    }


def repair_manifest_run(
    *,
    parent_root: Path,
    paper_path: Path,
    corpus_root: Path,
    root: Path,
    reason: str,
    run_id: str | None = None,
    reviewed_candidate_root: Path | None = None,
    allow_reviewed_command_runtime: bool = False,
) -> dict[str, Any]:
    if not reason.strip():
        raise AuditContractError("manifest_repair_reason_missing")
    parent = AuditRunStore(parent_root)
    parent_validation = validate_core_run(parent.root)
    if not parent_validation["accepted"]:
        raise AuditContractError("manifest_repair_parent_invalid")
    parent_manifest = parent.manifest()
    if parent_manifest.get("case_plugin") != MANIFEST_PLUGIN_ID:
        raise AuditContractError("manifest_repair_parent_must_be_manifest_recipe")
    if parent.state().get("outcome") not in {
        "true_blocked_with_reconstruction",
        "no_defensible_reconstruction",
    }:
        raise AuditContractError("manifest_repair_parent_not_repairable_terminal")
    parent_binding = {
        "run_id": parent_manifest["run_id"],
        "run_dir": str(parent.root),
        "manifest_sha256": sha256_file(parent.manifest_path),
        "state_sha256": sha256_file(parent.state_path),
        "artifacts_sha256": sha256_file(parent.artifacts_path),
        "events_sha256": sha256_file(parent.events_path),
        "reason": reason.strip(),
    }
    result = run_manifest(
        paper_path=paper_path,
        corpus_root=corpus_root,
        root=root,
        run_id=run_id,
        repair_parent=parent_binding,
        reviewed_candidate_root=reviewed_candidate_root,
        allow_reviewed_command_runtime=allow_reviewed_command_runtime,
    )
    result["repair_parent"] = parent_binding
    return result


def validate_core_run(root: Path) -> dict[str, Any]:
    store = AuditRunStore(root)
    errors = store.validate()
    manifest: dict[str, Any] = {}
    state: dict[str, Any] = {}
    try:
        manifest = store.manifest()
        state = store.state()
        _plugin_for_store(store)
        errors.extend(validate_final_outputs(store))
    except (OSError, json.JSONDecodeError, AuditContractError) as exc:
        errors.append(str(exc))
    errors = sorted(set(errors))
    return {
        "schema_version": "audit_core_validation.v1",
        "accepted": not errors,
        "run_dir": str(store.root),
        "run_id": manifest.get("run_id"),
        "case_plugin": manifest.get("case_plugin"),
        "status": state.get("status"),
        "completed_stage_count": len(state.get("completed_stages", [])),
        "expected_stage_count": len(WORKFLOW_ORDER),
        "errors": errors,
    }


def inspect_core_status(root: Path) -> dict[str, Any]:
    validation = validate_core_run(root)
    if not validation["accepted"]:
        return {
            "schema_version": "audit_core_status.v1",
            **validation,
            "next_action": "repair_validation_errors",
        }
    store = AuditRunStore(root)
    state = store.state()
    manifest = store.manifest()
    workflow = AuditWorkflow(store, _plugin_for_store(store).evidence_contract)
    next_stage = workflow.next_stage()
    return {
        "schema_version": "audit_core_status.v1",
        "accepted": True,
        "run_dir": str(store.root),
        "run_id": manifest["run_id"],
        "paper_id": manifest["paper_id"],
        "case_plugin": manifest["case_plugin"],
        "status": state["status"],
        "revision": state["revision"],
        "completed_stages": list(state["completed_stages"]),
        "next_stage": None if next_stage is None else next_stage.value,
        "next_action": state["next_action"],
        "scientific_outcome": state["outcome"],
        "nonclaims": list(state["nonclaims"]),
        "errors": [],
    }


def resume_core_run(root: Path) -> dict[str, Any]:
    store = AuditRunStore(root)
    try:
        with store.locked():
            store.recover_materialized_state()
    except (OSError, json.JSONDecodeError, AuditContractError) as exc:
        return {
            "schema_version": "audit_core_validation.v1",
            "accepted": False,
            "run_dir": str(store.root),
            "errors": [str(exc)],
            "resumed": False,
            "next_action": "repair_recovery_error",
        }
    validation = validate_core_run(root)
    if not validation["accepted"]:
        return {**validation, "resumed": False, "next_action": "repair_validation_errors"}
    result = _resume_plugin(store)
    result["resumed"] = True
    if result["status"] == "closed":
        paths = write_run_report(store)
        result["report_paths"] = {key: str(path) for key, path in paths.items()}
    return result


def report_core_run(root: Path) -> dict[str, Any]:
    store = AuditRunStore(root)
    paths = write_run_report(store)
    report = build_run_report(store)
    return {
        "schema_version": "audit_core_report_result.v1",
        "accepted": True,
        "run_dir": str(store.root),
        "report_paths": {key: str(path) for key, path in paths.items()},
        "report": report,
    }


def _resume_plugin(
    store: AuditRunStore,
    *,
    stop_after: WorkflowStage | None = None,
) -> dict[str, Any]:
    manifest = store.manifest()
    plugin = _plugin_for_store(store)
    if manifest["paper_id"] != plugin.paper_id or manifest["paper_title"] != plugin.paper_title:
        raise AuditContractError("case_plugin_manifest_identity_mismatch")
    if manifest.get("evidence_contract") != plugin.evidence_contract.to_dict():
        raise AuditContractError("case_plugin_evidence_contract_drift")
    workflow = AuditWorkflow(store, plugin.evidence_contract)
    stopped_after: WorkflowStage | None = None
    while (stage := workflow.next_stage()) is not None:
        workflow.execute_next(plugin.adapter_for(stage))
        if store.state()["status"] in {"blocked", "indeterminate"}:
            break
        if stage == stop_after:
            stopped_after = stage
            break
    if store.state()["status"] == "closed":
        write_run_report(store)
    status = inspect_core_status(store.root)
    status["accepted"] = not status["errors"] and (
        status["status"] == "closed" or stopped_after is not None
    )
    if stopped_after is not None:
        status["paused"] = True
        status["stopped_after"] = stopped_after.value
    return status


def _plugin_for_store(store: AuditRunStore):
    manifest = store.manifest()
    plugin_id = manifest.get("case_plugin")
    if plugin_id != MANIFEST_PLUGIN_ID:
        return default_case_registry().resolve(plugin_id)
    inputs = store.root / "inputs"
    paper = PaperMetadata.from_path(inputs / "paper.json")
    recipe = ResearchRecipe(
        json.loads((inputs / "audit_recipe.json").read_text(encoding="utf-8")),
        inputs / "corpus",
    )
    recipe_file_sha256 = sha256_file(inputs / "audit_recipe.json")
    if manifest.get("run_context", {}).get("input_mode") == "manifest_recipe":
        recipe_copy = ResearchRecipe.from_corpus(inputs / "corpus")
        if recipe.sha256 != recipe_copy.sha256:
            raise AuditContractError("manifest_recipe_snapshot_copy_mismatch")
        if recipe_file_sha256 != sha256_file(inputs / "corpus" / "audit_recipe.json"):
            raise AuditContractError("manifest_recipe_snapshot_copy_mismatch")
    if manifest.get("run_context", {}).get("recipe_sha256") != recipe.sha256:
        raise AuditContractError("manifest_recipe_snapshot_hash_mismatch")
    if manifest.get("run_context", {}).get("recipe_file_sha256") != recipe_file_sha256:
        raise AuditContractError("manifest_recipe_snapshot_file_hash_mismatch")
    reviewed = manifest.get("run_context", {}).get("reviewed_candidate")
    if manifest.get("run_context", {}).get("input_mode") == "reviewed_recipe_candidate":
        if not isinstance(reviewed, dict):
            raise AuditContractError("reviewed_candidate_run_binding_missing")
        candidate_root = inputs / "reviewed_candidate"
        validation = validate_reviewed_recipe_candidate(
            candidate_root, corpus_root=inputs / "corpus"
        )
        if not validation["accepted"]:
            raise AuditContractError("reviewed_candidate_run_snapshot_invalid")
        if reviewed.get("candidate_sha256") != sha256_file(
            candidate_root / "reviewed_recipe_candidate.json"
        ):
            raise AuditContractError("reviewed_candidate_run_snapshot_hash_mismatch")
        if reviewed.get("manifest_sha256") != sha256_file(candidate_root / "manifest.json"):
            raise AuditContractError("reviewed_candidate_run_manifest_hash_mismatch")
        if validation.get("recipe_sha256") != recipe.sha256:
            raise AuditContractError("reviewed_candidate_run_recipe_mismatch")
    return ManifestRecipePlugin(paper, recipe)


def _copy_corpus(source: Path, destination: Path) -> None:
    for path in source.rglob("*"):
        if path.is_symlink():
            raise AuditContractError(
                f"manifest_corpus_symlink_forbidden:{path.relative_to(source)}"
            )
        if not path.is_dir() and not path.is_file():
            raise AuditContractError(
                f"manifest_corpus_special_file_forbidden:{path.relative_to(source)}"
            )
    shutil.copytree(source, destination, symlinks=False)


def _resolve_git_provenance() -> dict[str, Any]:
    for candidate in (Path.cwd(), *Path(__file__).resolve().parents):
        try:
            root = subprocess.run(
                ("git", "-C", str(candidate), "rev-parse", "--show-toplevel"),
                capture_output=True,
                text=True,
                timeout=5,
                check=True,
            ).stdout.strip()
            commit = subprocess.run(
                ("git", "-C", root, "rev-parse", "HEAD"),
                capture_output=True,
                text=True,
                timeout=5,
                check=True,
            ).stdout.strip()
            dirty = bool(
                subprocess.run(
                    ("git", "-C", root, "status", "--porcelain", "--untracked-files=no"),
                    capture_output=True,
                    text=True,
                    timeout=5,
                    check=True,
                ).stdout.strip()
            )
        except (OSError, subprocess.SubprocessError):
            continue
        return {
            "schema_version": "audit_git_provenance.v1",
            "commit": commit,
            "status": "git_worktree_dirty" if dirty else "git_worktree_clean",
            "worktree_root": root,
        }
    return {
        "schema_version": "audit_git_provenance.v1",
        "commit": "source_archive_without_git_metadata",
        "status": "source_archive_without_git_metadata",
        "worktree_root": None,
    }
