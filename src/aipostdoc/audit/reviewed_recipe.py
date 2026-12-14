from __future__ import annotations

import json
import os
from pathlib import Path
import secrets
import shutil
from typing import Any, Mapping

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.draft import (
    DRAFT_PRODUCER_ORDER,
    DRAFT_REVIEW_STATUS,
    corpus_inventory_sha256,
    validate_scientific_draft,
)
from aipostdoc.audit.recipe import ResearchRecipe, require_id
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


SCIENTIFIC_REVIEW_SCHEMA = "audit_scientific_review.v1"
REVIEWED_CANDIDATE_SCHEMA = "audit_reviewed_recipe_candidate.v1"
REVIEWED_CANDIDATE_MANIFEST_SCHEMA = "audit_reviewed_recipe_manifest.v1"
REVIEWED_CANDIDATE_STATE_SCHEMA = "audit_reviewed_recipe_state.v1"
REVIEWED_STATIC_VALIDATION_SCHEMA = "audit_reviewed_recipe_static_validation.v1"
REVIEWED_STATUS = "reviewed_with_limits"
L2_PRODUCER_ID = "dynaremcp_l2_draft_v1"
_REQUIRED_CANDIDATE_FILES = (
    "manifest.json",
    "state.json",
    "static_validation.json",
    "reviewed_recipe_candidate.json",
    "inputs/draft_manifest.json",
    "inputs/draft_state.json",
    "inputs/review.json",
)


def review_binding_for(draft_root: Path) -> dict[str, Any]:
    root = draft_root.expanduser().resolve(strict=True)
    manifest = _read_json(root / "manifest.json", "draft_manifest")
    state = _read_json(root / "state.json", "draft_state")
    artifacts = state.get("artifacts")
    if not isinstance(artifacts, Mapping):
        raise AuditContractError("review_draft_artifacts_missing")
    rows: list[dict[str, str]] = []
    for producer in DRAFT_PRODUCER_ORDER:
        row = artifacts.get(producer)
        if not isinstance(row, Mapping):
            raise AuditContractError(f"review_draft_artifact_missing:{producer}")
        path = row.get("path")
        sha256 = row.get("sha256")
        if not isinstance(path, str) or not isinstance(sha256, str):
            raise AuditContractError(f"review_draft_artifact_binding_invalid:{producer}")
        rows.append({"producer": producer, "path": path, "sha256": sha256})
    return {
        "paper_sha256": manifest.get("input_binding", {}).get("paper_sha256"),
        "corpus_inventory_sha256": manifest.get("input_binding", {}).get(
            "corpus_inventory_sha256"
        ),
        "draft_manifest_sha256": sha256_file(root / "manifest.json"),
        "draft_state_sha256": sha256_file(root / "state.json"),
        "artifacts": rows,
    }


def validate_scientific_review(
    *,
    draft_root: Path,
    review_path: Path,
    corpus_root: Path,
) -> dict[str, Any]:
    errors: list[str] = []
    review: dict[str, Any] = {}
    recipe: ResearchRecipe | None = None
    try:
        draft_root = draft_root.expanduser().resolve(strict=True)
        corpus_root = corpus_root.expanduser().resolve(strict=True)
        draft_validation = validate_scientific_draft(
            draft_root, check_inputs=True, corpus_root=corpus_root
        )
        if not draft_validation["accepted"] or draft_validation["status"] != "complete":
            errors.extend(
                f"review_draft_invalid:{item}" for item in draft_validation["errors"]
            )
            if draft_validation["status"] != "complete":
                errors.append("review_draft_not_complete")
        manifest = _read_json(draft_root / "manifest.json", "draft_manifest")
        if manifest.get("producer_id") != L2_PRODUCER_ID:
            errors.append("scientific_review_draft_producer_id_invalid")
        review = _read_json(review_path.expanduser().resolve(strict=True), "scientific_review")
        if review.get("schema_version") != SCIENTIFIC_REVIEW_SCHEMA:
            errors.append("scientific_review_bad_schema")
        try:
            require_id(review.get("review_id"), label="scientific_review")
        except (AuditContractError, TypeError) as exc:
            errors.append(str(exc))
        if review.get("decision") not in {REVIEWED_STATUS, "rejected"}:
            errors.append("scientific_review_decision_invalid")
        if review.get("producer_id") != L2_PRODUCER_ID:
            errors.append("scientific_review_producer_id_invalid")
        reviewer = review.get("reviewer")
        if not isinstance(reviewer, Mapping):
            errors.append("scientific_review_reviewer_missing")
            reviewer = {}
        reviewer_id = reviewer.get("reviewer_id")
        if not isinstance(reviewer_id, str) or not reviewer_id.strip():
            errors.append("scientific_review_reviewer_id_missing")
        if reviewer_id == review.get("producer_id"):
            errors.append("scientific_review_reviewer_producer_collision")
        if reviewer.get("independent_from_producer") is not True:
            errors.append("scientific_review_independence_not_declared")
        if not isinstance(reviewer.get("role"), str) or not reviewer.get("role", "").strip():
            errors.append("scientific_review_reviewer_role_missing")

        expected_binding = review_binding_for(draft_root)
        if review.get("bindings") != expected_binding:
            errors.append("scientific_review_draft_binding_mismatch")

        artifact_reviews = review.get("artifact_reviews")
        if not isinstance(artifact_reviews, list):
            errors.append("scientific_review_artifact_reviews_missing")
            artifact_reviews = []
        producers = [
            row.get("producer") for row in artifact_reviews if isinstance(row, Mapping)
        ]
        if producers != list(DRAFT_PRODUCER_ORDER):
            errors.append("scientific_review_producer_coverage_invalid")
        allowed_evidence = _allowed_review_evidence(draft_root, expected_binding)
        for index, row in enumerate(artifact_reviews):
            if not isinstance(row, Mapping):
                errors.append(f"scientific_review_artifact_row_invalid:{index}")
                continue
            producer = row.get("producer", f"row-{index}")
            if row.get("verdict") not in {REVIEWED_STATUS, "rejected"}:
                errors.append(f"scientific_review_artifact_verdict_invalid:{producer}")
            checked = _string_list(
                row.get("checked_evidence"),
                label=f"scientific_review_checked_evidence:{producer}",
                errors=errors,
            )
            if checked and not set(checked) <= allowed_evidence.get(str(producer), set()):
                errors.append(f"scientific_review_checked_evidence_unbound:{producer}")
            _string_list(
                row.get("findings"),
                label=f"scientific_review_findings:{producer}",
                errors=errors,
            )

        limitations = _string_list(
            review.get("limitations"), label="scientific_review_limitations", errors=errors
        )
        nonclaims = _string_list(
            review.get("nonclaims"), label="scientific_review_nonclaims", errors=errors
        )
        repairs = review.get("required_repairs")
        if not isinstance(repairs, list) or any(
            not isinstance(item, str) or not item.strip() for item in repairs
        ):
            errors.append("scientific_review_required_repairs_invalid")
            repairs = []
        accepted_rows = bool(artifact_reviews) and all(
            isinstance(row, Mapping) and row.get("verdict") == REVIEWED_STATUS
            for row in artifact_reviews
        )
        if review.get("decision") == REVIEWED_STATUS and (not accepted_rows or repairs):
            errors.append("scientific_review_acceptance_inconsistent")
        if not limitations:
            errors.append("scientific_review_limitations_missing")

        recipe_value = review.get("recipe")
        if not isinstance(recipe_value, Mapping):
            errors.append("scientific_review_recipe_missing")
        else:
            try:
                recipe = ResearchRecipe(recipe_value, corpus_root)
            except (AuditContractError, OSError, KeyError, TypeError, ValueError) as exc:
                errors.append(f"scientific_review_recipe_invalid:{exc}")
            else:
                paper = manifest.get("paper", {})
                if recipe.paper_id != paper.get("paper_id"):
                    errors.append("scientific_review_recipe_paper_mismatch")
                if set(recipe.evidence_contract.nonclaims) != set(nonclaims):
                    errors.append("scientific_review_recipe_nonclaims_mismatch")
    except (AuditContractError, OSError, json.JSONDecodeError) as exc:
        errors.append(str(exc))
    return {
        "schema_version": "audit_scientific_review_validation.v1",
        "accepted": not errors and review.get("decision") == REVIEWED_STATUS,
        "decision": review.get("decision"),
        "review_id": review.get("review_id"),
        "review_status": review.get("decision"),
        "recipe_sha256": None if recipe is None else recipe.sha256,
        "errors": sorted(set(errors)),
    }


def compile_reviewed_recipe(
    *,
    draft_root: Path,
    review_path: Path,
    corpus_root: Path,
    root: Path,
) -> dict[str, Any]:
    draft_root = draft_root.expanduser().resolve(strict=True)
    review_path = review_path.expanduser().resolve(strict=True)
    corpus_root = corpus_root.expanduser().resolve(strict=True)
    root = root.expanduser().resolve()
    if root == draft_root or draft_root in root.parents:
        raise AuditContractError("reviewed_candidate_output_must_be_outside_draft")
    if root == corpus_root or corpus_root in root.parents:
        raise AuditContractError("reviewed_candidate_output_must_be_outside_corpus")
    if root.exists():
        validation = validate_reviewed_recipe_candidate(root, corpus_root=corpus_root)
        if not validation["accepted"]:
            raise AuditContractError("reviewed_candidate_resume_invalid")
        return _compile_result(root, validation)

    review_validation = validate_scientific_review(
        draft_root=draft_root, review_path=review_path, corpus_root=corpus_root
    )
    if not review_validation["accepted"]:
        raise AuditContractError(
            "scientific_review_not_accepted:" + ",".join(review_validation["errors"])
        )
    review = _read_json(review_path, "scientific_review")
    recipe = ResearchRecipe(review["recipe"], corpus_root)
    staging = root.with_name(f".{root.name}-compile-{secrets.token_hex(6)}")
    try:
        inputs = staging / "inputs"
        inputs.mkdir(parents=True)
        shutil.copyfile(draft_root / "manifest.json", inputs / "draft_manifest.json")
        shutil.copyfile(draft_root / "state.json", inputs / "draft_state.json")
        shutil.copyfile(review_path, inputs / "review.json")
        draft_bundle = inputs / "draft_bundle"
        draft_bundle.mkdir()
        for row in review["bindings"]["artifacts"]:
            source = draft_root / row["path"]
            destination = draft_bundle / row["path"]
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
        bindings = {
            "paper_sha256": review["bindings"]["paper_sha256"],
            "draft_manifest_sha256": sha256_file(inputs / "draft_manifest.json"),
            "draft_state_sha256": sha256_file(inputs / "draft_state.json"),
            "review_sha256": sha256_file(inputs / "review.json"),
            "corpus_inventory_sha256": review["bindings"]["corpus_inventory_sha256"],
            "recipe_sha256": recipe.sha256,
        }
        candidate = {
            "schema_version": REVIEWED_CANDIDATE_SCHEMA,
            "capability_level": "reviewed_recipe_candidate_L3_unproven",
            "review_status": REVIEWED_STATUS,
            "execution_performed": False,
            "exact_replication_eligible": False,
            "same_object_contract_declared": bool(
                recipe.validation.same_object_check_ids
            ),
            "bindings": bindings,
            "recipe": review["recipe"],
            "nonclaims": sorted(
                set(review["nonclaims"])
                | {
                    "static_validation_is_not_runtime_success",
                    "review_is_not_universal_scientific_correctness",
                    "command_runtime_requires_explicit_operator_opt_in",
                }
            ),
        }
        _write_json(staging / "reviewed_recipe_candidate.json", candidate)
        static_validation = {
            "schema_version": REVIEWED_STATIC_VALIDATION_SCHEMA,
            "accepted": True,
            "review_status": REVIEWED_STATUS,
            "recipe_schema": recipe.value["schema_version"],
            "runtime_mode": recipe.runtime.mode,
            "source_count": len(recipe.sources),
            "foundation_role_count": len(recipe.foundation_artifacts),
            "candidate_count": len(recipe.candidates),
            "validation_check_count": len(recipe.validation.checks),
            "mission_gate_count": len(recipe.gate_coverage),
            "execution_performed": False,
            "nonclaims": [
                "static_validation_only",
                "not_runtime_success",
                "not_scientific_correctness",
            ],
        }
        _write_json(staging / "static_validation.json", static_validation)
        manifest = {
            "schema_version": REVIEWED_CANDIDATE_MANIFEST_SCHEMA,
            "paper_id": recipe.paper_id,
            "review_id": review["review_id"],
            "reviewer_id": review["reviewer"]["reviewer_id"],
            "producer_id": review["producer_id"],
            "review_status": REVIEWED_STATUS,
            "bindings": bindings,
            "files": {},
            "draft_artifacts": {},
        }
        for relative in _REQUIRED_CANDIDATE_FILES[2:]:
            path = staging / relative
            manifest["files"][relative] = sha256_file(path)
        for row in review["bindings"]["artifacts"]:
            path = staging / "inputs/draft_bundle" / row["path"]
            manifest["draft_artifacts"][row["producer"]] = {
                "path": f"inputs/draft_bundle/{row['path']}",
                "sha256": sha256_file(path),
            }
        _write_json(staging / "manifest.json", manifest)
        _write_json(
            staging / "state.json",
            {
                "schema_version": REVIEWED_CANDIDATE_STATE_SCHEMA,
                "status": "complete",
                "review_status": REVIEWED_STATUS,
                "execution_performed": False,
                "next_action": (
                    "explicit_command_runtime_opt_in_required"
                    if recipe.runtime.mode == "command"
                    else "run_no_run_classification_path"
                ),
            },
        )
        root.parent.mkdir(parents=True, exist_ok=True)
        os.replace(staging, root)
    except Exception:
        if staging.exists():
            shutil.rmtree(staging)
        raise
    validation = validate_reviewed_recipe_candidate(root, corpus_root=corpus_root)
    if not validation["accepted"]:
        raise AuditContractError("reviewed_candidate_post_compile_invalid")
    return _compile_result(root, validation)


def validate_reviewed_recipe_candidate(
    root: Path,
    *,
    corpus_root: Path,
) -> dict[str, Any]:
    errors: list[str] = []
    recipe: ResearchRecipe | None = None
    candidate: dict[str, Any] = {}
    try:
        root = root.expanduser().resolve(strict=True)
        corpus_root = corpus_root.expanduser().resolve(strict=True)
        manifest = _read_json(root / "manifest.json", "reviewed_candidate_manifest")
        state = _read_json(root / "state.json", "reviewed_candidate_state")
        static = _read_json(root / "static_validation.json", "reviewed_static_validation")
        candidate = _read_json(
            root / "reviewed_recipe_candidate.json", "reviewed_recipe_candidate"
        )
        if manifest.get("schema_version") != REVIEWED_CANDIDATE_MANIFEST_SCHEMA:
            errors.append("reviewed_candidate_manifest_bad_schema")
        if state.get("schema_version") != REVIEWED_CANDIDATE_STATE_SCHEMA:
            errors.append("reviewed_candidate_state_bad_schema")
        if static.get("schema_version") != REVIEWED_STATIC_VALIDATION_SCHEMA:
            errors.append("reviewed_candidate_static_validation_bad_schema")
        if candidate.get("schema_version") != REVIEWED_CANDIDATE_SCHEMA:
            errors.append("reviewed_candidate_bad_schema")
        if state.get("status") != "complete" or static.get("accepted") is not True:
            errors.append("reviewed_candidate_not_complete")
        for payload_name, payload in (
            ("manifest", manifest),
            ("state", state),
            ("static", static),
            ("candidate", candidate),
        ):
            if payload.get("review_status") != REVIEWED_STATUS:
                errors.append(f"reviewed_candidate_status_invalid:{payload_name}")
        if state.get("execution_performed") is not False:
            errors.append("reviewed_candidate_state_claims_execution")
        if candidate.get("execution_performed") is not False:
            errors.append("reviewed_candidate_claims_execution")
        if candidate.get("exact_replication_eligible") is not False:
            errors.append("reviewed_candidate_claims_exact_eligibility")

        files = manifest.get("files")
        if not isinstance(files, Mapping):
            errors.append("reviewed_candidate_file_manifest_missing")
            files = {}
        for relative in _REQUIRED_CANDIDATE_FILES[2:]:
            path = root / relative
            if not path.is_file() or path.is_symlink():
                errors.append(f"reviewed_candidate_file_missing:{relative}")
            elif files.get(relative) != sha256_file(path):
                errors.append(f"reviewed_candidate_file_hash_mismatch:{relative}")
        draft_artifacts = manifest.get("draft_artifacts")
        if not isinstance(draft_artifacts, Mapping):
            errors.append("reviewed_candidate_draft_artifact_manifest_missing")
            draft_artifacts = {}
        bindings = candidate.get("bindings")
        if not isinstance(bindings, Mapping) or bindings != manifest.get("bindings"):
            errors.append("reviewed_candidate_binding_mismatch")
            bindings = {}
        if bindings.get("corpus_inventory_sha256") != corpus_inventory_sha256(
            corpus_root
        ):
            errors.append("reviewed_candidate_corpus_inventory_mismatch")
        for relative, key in (
            ("inputs/draft_manifest.json", "draft_manifest_sha256"),
            ("inputs/draft_state.json", "draft_state_sha256"),
            ("inputs/review.json", "review_sha256"),
        ):
            path = root / relative
            if path.is_file() and bindings.get(key) != sha256_file(path):
                errors.append(f"reviewed_candidate_input_binding_mismatch:{key}")

        review = _read_json(root / "inputs/review.json", "reviewed_candidate_review")
        if bindings.get("paper_sha256") != review.get("bindings", {}).get(
            "paper_sha256"
        ):
            errors.append("reviewed_candidate_paper_binding_mismatch")
        draft_manifest = _read_json(
            root / "inputs/draft_manifest.json", "reviewed_candidate_draft_manifest"
        )
        draft_state = _read_json(
            root / "inputs/draft_state.json", "reviewed_candidate_draft_state"
        )
        if review.get("decision") != REVIEWED_STATUS:
            errors.append("reviewed_candidate_review_not_accepted")
        if review.get("bindings", {}).get("draft_manifest_sha256") != sha256_file(
            root / "inputs/draft_manifest.json"
        ):
            errors.append("reviewed_candidate_review_draft_manifest_mismatch")
        if review.get("bindings", {}).get("draft_state_sha256") != sha256_file(
            root / "inputs/draft_state.json"
        ):
            errors.append("reviewed_candidate_review_draft_state_mismatch")
        if review.get("bindings", {}).get("artifacts") != [
            {
                "producer": producer,
                "path": draft_state.get("artifacts", {}).get(producer, {}).get("path"),
                "sha256": draft_state.get("artifacts", {}).get(producer, {}).get("sha256"),
            }
            for producer in DRAFT_PRODUCER_ORDER
        ]:
            errors.append("reviewed_candidate_review_artifact_binding_mismatch")
        for row in review.get("bindings", {}).get("artifacts", []):
            if not isinstance(row, Mapping):
                continue
            producer = row.get("producer")
            snapshot = draft_artifacts.get(producer)
            if not isinstance(snapshot, Mapping):
                errors.append(f"reviewed_candidate_draft_artifact_missing:{producer}")
                continue
            expected_path = f"inputs/draft_bundle/{row.get('path')}"
            if snapshot.get("path") != expected_path:
                errors.append(f"reviewed_candidate_draft_artifact_path_mismatch:{producer}")
                continue
            path = root / expected_path
            if not path.is_file() or path.is_symlink():
                errors.append(f"reviewed_candidate_draft_artifact_missing:{producer}")
            elif snapshot.get("sha256") != row.get("sha256") or sha256_file(path) != row.get(
                "sha256"
            ):
                errors.append(f"reviewed_candidate_draft_artifact_hash_mismatch:{producer}")
        if draft_manifest.get("review_status") != DRAFT_REVIEW_STATUS:
            errors.append("reviewed_candidate_draft_status_invalid")
        if review.get("recipe") != candidate.get("recipe"):
            errors.append("reviewed_candidate_recipe_review_mismatch")
        try:
            recipe = ResearchRecipe(candidate.get("recipe", {}), corpus_root)
        except (AuditContractError, OSError, KeyError, TypeError, ValueError) as exc:
            errors.append(f"reviewed_candidate_recipe_invalid:{exc}")
        else:
            if recipe.sha256 != bindings.get("recipe_sha256"):
                errors.append("reviewed_candidate_recipe_hash_mismatch")
            if recipe.paper_id != manifest.get("paper_id"):
                errors.append("reviewed_candidate_paper_mismatch")
            if static.get("runtime_mode") != recipe.runtime.mode:
                errors.append("reviewed_candidate_runtime_mode_mismatch")
    except (AuditContractError, OSError, json.JSONDecodeError) as exc:
        errors.append(str(exc))
    return {
        "schema_version": "audit_reviewed_recipe_candidate_validation.v1",
        "accepted": not errors,
        "paper_id": None if recipe is None else recipe.paper_id,
        "recipe_sha256": None if recipe is None else recipe.sha256,
        "runtime_mode": None if recipe is None else recipe.runtime.mode,
        "review_status": candidate.get("review_status"),
        "errors": sorted(set(errors)),
        "out": str(root),
    }


def load_reviewed_recipe_candidate(
    root: Path, *, corpus_root: Path
) -> tuple[dict[str, Any], dict[str, Any]]:
    validation = validate_reviewed_recipe_candidate(root, corpus_root=corpus_root)
    if not validation["accepted"]:
        raise AuditContractError(
            "reviewed_candidate_invalid:" + ",".join(validation["errors"])
        )
    candidate = _read_json(
        root.expanduser().resolve(strict=True) / "reviewed_recipe_candidate.json",
        "reviewed_recipe_candidate",
    )
    return candidate["recipe"], validation


def _compile_result(root: Path, validation: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": "audit_reviewed_recipe_compile_result.v1",
        "accepted": validation["accepted"],
        "status": "complete" if validation["accepted"] else "invalid",
        "capability_level": "reviewed_recipe_candidate_L3_unproven",
        "review_status": REVIEWED_STATUS,
        "execution_performed": False,
        "runtime_mode": validation.get("runtime_mode"),
        "recipe_sha256": validation.get("recipe_sha256"),
        "out": str(root),
        "errors": list(validation["errors"]),
    }


def _allowed_review_evidence(
    draft_root: Path, binding: Mapping[str, Any]
) -> dict[str, set[str]]:
    result: dict[str, set[str]] = {}
    for row in binding["artifacts"]:
        producer = row["producer"]
        allowed = {row["path"]}
        path = draft_root / row["path"]
        if path.suffix == ".json":
            _collect_source_anchors(_read_json(path, f"draft_artifact:{producer}"), allowed)
        result[producer] = allowed
    return result


def _collect_source_anchors(value: Any, result: set[str]) -> None:
    if isinstance(value, Mapping):
        for key, item in value.items():
            if key in {"source_location", "source_path", "path", "code_path"} and isinstance(
                item, str
            ):
                result.add(item)
            _collect_source_anchors(item, result)
    elif isinstance(value, list):
        for item in value:
            _collect_source_anchors(item, result)


def _string_list(value: Any, *, label: str, errors: list[str]) -> tuple[str, ...]:
    if not isinstance(value, list) or not value or any(
        not isinstance(item, str) or not item.strip() for item in value
    ):
        errors.append(f"{label}_must_be_nonempty_string_list")
        return ()
    rows = tuple(item.strip() for item in value)
    if len(rows) != len(set(rows)):
        errors.append(f"{label}_must_be_unique")
    return rows


def _read_json(path: Path, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise AuditContractError(f"{label}_missing:{path}") from exc
    except json.JSONDecodeError as exc:
        raise AuditContractError(f"{label}_invalid_json:{exc}") from exc
    if not isinstance(value, dict):
        raise AuditContractError(f"{label}_must_be_object")
    return value


def _write_json(path: Path, payload: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.tmp-{secrets.token_hex(6)}")
    try:
        temporary.write_bytes(canonical_json_bytes(payload))
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()
