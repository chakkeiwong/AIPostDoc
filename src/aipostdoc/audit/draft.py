from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import secrets
from typing import Any, Callable

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.recipe import PaperMetadata
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


DRAFT_BUNDLE_SCHEMA = "audit_scientific_draft_bundle.v1"
DRAFT_STATE_SCHEMA = "audit_scientific_draft_state.v1"
DRAFT_REVIEW_STATUS = "draft_unreviewed"
DRAFT_PRODUCER_ID = "dynaremcp_l2_draft_v1"
DRAFT_PRODUCER_ORDER = (
    "source_inventory",
    "technical_reading",
    "scientific_inventory",
    "code_alignment",
    "target_surfaces",
    "candidate_registry",
    "runtime_contract",
    "report",
)

_ARTIFACT_PATHS = {
    "source_inventory": "drafts/01_source_inventory.json",
    "technical_reading": "drafts/02_technical_reading.json",
    "scientific_inventory": "drafts/03_scientific_inventory.json",
    "code_alignment": "drafts/04_code_alignment.json",
    "target_surfaces": "drafts/05_target_surfaces.json",
    "candidate_registry": "drafts/06_candidate_registry.json",
    "runtime_contract": "drafts/07_runtime_contract.json",
    "report": "drafts/08_report.md",
}
_TEXT_SUFFIXES = {".md", ".txt", ".tex", ".rst", ".csv", ".json", ".jsonl"}
_CODE_SUFFIXES = {".mod", ".m", ".py", ".jl", ".r", ".do", ".ipynb"}
_SKIP_DIRS = {".git", ".pytest_cache", "__pycache__"}
_TECHNICAL_TERMS = re.compile(
    r"\b(model|method|assum|identif|estim|calibrat|equilibrium|constraint|"
    r"objective|solution|algorithm|data|sample|result|robust|limitation)\w*\b",
    re.IGNORECASE,
)
_ASSUMPTION_TERMS = re.compile(
    r"\b(assume|assumption|calibrat|fixed at|set to|normalized?|restriction|"
    r"subject to|conditional on)\b",
    re.IGNORECASE,
)
_TARGET_TERMS = re.compile(
    r"\b(table|figure|appendix|moment|coefficient|estimate|elasticity|response|"
    r"forecast|variance|likelihood|posterior)\b",
    re.IGNORECASE,
)
_CANDIDATE_TERMS = re.compile(
    r"\b(baseline|benchmark|candidate|alternative|specification|variant|model)\b",
    re.IGNORECASE,
)
_EQUATION_HINT = re.compile(r"(\\begin\{(?:equation|align)|\$[^$]*=[^$]*\$|[^=!<>]=[^=])")
_LATEX_SYMBOL = re.compile(r"\\[A-Za-z]+|(?<![A-Za-z])[A-Za-z](?:_[A-Za-z0-9{}]+)?")


def produce_scientific_draft(
    *,
    paper_path: Path,
    corpus_root: Path,
    root: Path,
    stop_after: str | None = None,
) -> dict[str, Any]:
    """Create or resume a deterministic, non-executable L2 scientific draft bundle."""
    if stop_after is not None and stop_after not in DRAFT_PRODUCER_ORDER:
        raise AuditContractError(f"draft_stop_after_invalid:{stop_after}")
    paper_path = paper_path.expanduser().resolve(strict=True)
    corpus_root = corpus_root.expanduser().resolve(strict=True)
    if not corpus_root.is_dir() or corpus_root.is_symlink():
        raise AuditContractError("draft_corpus_must_be_regular_directory")
    root = root.expanduser().resolve()
    if root == corpus_root or corpus_root in root.parents:
        raise AuditContractError("draft_output_must_be_outside_corpus")

    paper = PaperMetadata.from_path(paper_path)
    corpus_files = _inventory_corpus(corpus_root)
    corpus_sha256 = corpus_inventory_sha256(corpus_root, inventory=corpus_files)
    input_binding = {
        "paper_sha256": sha256_file(paper_path),
        "corpus_inventory_sha256": corpus_sha256,
    }
    if root.exists():
        _validate_resume_binding(root, input_binding)
    else:
        _initialize_bundle(root, paper, input_binding)

    state = _read_json(root / "state.json", "draft_state")
    completed = list(state["completed_producers"])
    for producer in DRAFT_PRODUCER_ORDER:
        if producer in completed:
            _validate_completed_artifact(root, state, producer)
            if producer == stop_after:
                break
            continue
        builder = _BUILDERS[producer]
        artifact_path = root / _ARTIFACT_PATHS[producer]
        artifact_path.parent.mkdir(parents=True, exist_ok=True)
        payload = builder(paper, corpus_root, corpus_files, root)
        if isinstance(payload, str):
            artifact_path.write_text(payload, encoding="utf-8")
        else:
            _write_json(artifact_path, payload)
        completed.append(producer)
        state["completed_producers"] = completed
        state["artifacts"][producer] = {
            "path": _ARTIFACT_PATHS[producer],
            "sha256": sha256_file(artifact_path),
        }
        state["status"] = (
            "complete" if len(completed) == len(DRAFT_PRODUCER_ORDER) else "active"
        )
        state["next_producer"] = _next_producer(completed)
        _write_json(root / "state.json", state)
        if producer == stop_after:
            break

    validation = validate_scientific_draft(root, check_inputs=True, corpus_root=corpus_root)
    state = _read_json(root / "state.json", "draft_state")
    return {
        "schema_version": "audit_scientific_draft_result.v1",
        "accepted": validation["accepted"],
        "status": state["status"],
        "capability_level": "L2_draft_production",
        "producer_id": DRAFT_PRODUCER_ID,
        "review_status": DRAFT_REVIEW_STATUS,
        "execution_performed": False,
        "exact_replication_eligible": False,
        "independent_scientific_review": False,
        "completed_producers": list(state["completed_producers"]),
        "next_producer": state["next_producer"],
        "out": str(root),
        "errors": validation["errors"],
    }


def validate_scientific_draft(
    root: Path,
    *,
    check_inputs: bool = False,
    corpus_root: Path | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    root = root.expanduser().resolve()
    try:
        manifest = _read_json(root / "manifest.json", "draft_manifest")
        state = _read_json(root / "state.json", "draft_state")
        if manifest.get("schema_version") != DRAFT_BUNDLE_SCHEMA:
            errors.append("draft_manifest_bad_schema")
        if state.get("schema_version") != DRAFT_STATE_SCHEMA:
            errors.append("draft_state_bad_schema")
        completed = state.get("completed_producers")
        if not isinstance(completed, list) or completed != list(DRAFT_PRODUCER_ORDER[: len(completed)]):
            errors.append("draft_completed_producers_not_ordered_prefix")
            completed = []
        for producer in completed:
            try:
                _validate_completed_artifact(root, state, producer)
            except (AuditContractError, OSError) as exc:
                errors.append(str(exc))
        if state.get("status") == "complete" and completed != list(DRAFT_PRODUCER_ORDER):
            errors.append("draft_complete_without_all_producers")
        if manifest.get("review_status") != DRAFT_REVIEW_STATUS:
            errors.append("draft_review_status_promoted")
        if manifest.get("producer_id") != DRAFT_PRODUCER_ID:
            errors.append("draft_producer_id_invalid")
        for field, expected in (
            ("execution_authorized", False),
            ("exact_replication_eligible", False),
            ("independent_scientific_review", False),
        ):
            if manifest.get(field) is not expected:
                errors.append(f"draft_{field}_must_be_false")
        if (root / "audit_recipe.json").exists():
            errors.append("draft_bundle_must_not_be_runnable_recipe")
        if check_inputs:
            if corpus_root is None:
                errors.append("draft_input_check_requires_corpus")
            else:
                current_root = corpus_root.resolve(strict=True)
                current_sha = corpus_inventory_sha256(current_root)
                if current_sha != manifest.get("input_binding", {}).get("corpus_inventory_sha256"):
                    errors.append("draft_corpus_drift")
    except (AuditContractError, OSError, json.JSONDecodeError) as exc:
        errors.append(str(exc))
    return {
        "schema_version": "audit_scientific_draft_validation.v1",
        "accepted": not errors,
        "status": None if errors else state.get("status"),
        "errors": sorted(set(errors)),
        "out": str(root),
    }


def _initialize_bundle(
    root: Path,
    paper: PaperMetadata,
    input_binding: dict[str, str],
) -> None:
    root.mkdir(parents=True)
    manifest = {
        "schema_version": DRAFT_BUNDLE_SCHEMA,
        "paper": {
            "paper_id": paper.paper_id,
            "title": paper.title,
            "authors": list(paper.authors),
            "year": paper.year,
            "stable_identifiers": list(paper.stable_identifiers),
            "primary_source_ids": list(paper.primary_source_ids),
        },
        "input_binding": input_binding,
        "capability_level": "L2_draft_production",
        "producer_id": DRAFT_PRODUCER_ID,
        "review_status": DRAFT_REVIEW_STATUS,
        "claim_authority": "none",
        "execution_authorized": False,
        "exact_replication_eligible": False,
        "independent_scientific_review": False,
        "nonclaims": [
            "not_a_reviewed_scientific_interpretation",
            "not_an_executable_research_recipe",
            "not_exact_replication_evidence",
            "not_independent_scientific_review",
            "not_product_readiness",
        ],
    }
    state = {
        "schema_version": DRAFT_STATE_SCHEMA,
        "status": "active",
        "completed_producers": [],
        "next_producer": DRAFT_PRODUCER_ORDER[0],
        "artifacts": {},
    }
    _write_json(root / "manifest.json", manifest)
    _write_json(root / "state.json", state)


def _validate_resume_binding(root: Path, binding: dict[str, str]) -> None:
    manifest = _read_json(root / "manifest.json", "draft_manifest")
    if manifest.get("schema_version") != DRAFT_BUNDLE_SCHEMA:
        raise AuditContractError("draft_resume_bad_schema")
    if manifest.get("input_binding") != binding:
        raise AuditContractError("draft_resume_input_drift")


def _validate_completed_artifact(root: Path, state: dict[str, Any], producer: str) -> None:
    row = state.get("artifacts", {}).get(producer)
    if not isinstance(row, dict) or row.get("path") != _ARTIFACT_PATHS[producer]:
        raise AuditContractError(f"draft_artifact_binding_missing:{producer}")
    path = root / row["path"]
    if not path.is_file() or path.is_symlink():
        raise AuditContractError(f"draft_artifact_missing:{producer}")
    if sha256_file(path) != row.get("sha256"):
        raise AuditContractError(f"draft_artifact_hash_mismatch:{producer}")
    text = path.read_text(encoding="utf-8")
    if DRAFT_REVIEW_STATUS not in text:
        raise AuditContractError(f"draft_artifact_watermark_missing:{producer}")


def _inventory_corpus(corpus_root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for current, dirnames, filenames in os.walk(corpus_root, followlinks=False):
        current_path = Path(current)
        for dirname in list(dirnames):
            candidate = current_path / dirname
            if dirname in _SKIP_DIRS:
                dirnames.remove(dirname)
            elif candidate.is_symlink():
                raise AuditContractError(
                    f"draft_corpus_symlink_not_supported:{candidate.relative_to(corpus_root)}"
                )
        for filename in sorted(filenames):
            path = current_path / filename
            relative = path.relative_to(corpus_root).as_posix()
            if path.is_symlink() or not path.is_file():
                raise AuditContractError(f"draft_corpus_file_not_regular:{relative}")
            suffix = path.suffix.lower()
            rows.append(
                {
                    "path": relative,
                    "sha256": sha256_file(path),
                    "size_bytes": path.stat().st_size,
                    "media_class": (
                        "code"
                        if suffix in _CODE_SUFFIXES
                        else "text"
                        if suffix in _TEXT_SUFFIXES
                        else "paper_binary"
                        if suffix == ".pdf"
                        else "binary_or_unclassified"
                    ),
                }
            )
    return sorted(rows, key=lambda row: row["path"])


def corpus_inventory_sha256(
    corpus_root: Path,
    *,
    inventory: list[dict[str, Any]] | None = None,
) -> str:
    rows = _inventory_corpus(corpus_root) if inventory is None else inventory
    return hashlib.sha256(canonical_json_bytes(rows)).hexdigest()


def _base_payload(schema_version: str, paper: PaperMetadata) -> dict[str, Any]:
    return {
        "schema_version": schema_version,
        "paper_id": paper.paper_id,
        "capability_level": "L2_draft_production",
        "review_status": DRAFT_REVIEW_STATUS,
        "claim_authority": "none",
        "execution_performed": False,
        "exact_replication_eligible": False,
        "independent_scientific_review": False,
    }


def _build_source_inventory(
    paper: PaperMetadata,
    _corpus_root: Path,
    corpus_files: list[dict[str, Any]],
    _root: Path,
) -> dict[str, Any]:
    payload = _base_payload("audit_draft_source_inventory.v1", paper)
    payload.update(
        {
            "files": corpus_files,
            "source_location_contract": "corpus-relative path plus SHA-256",
            "binary_reading_obligations": [
                {
                    "path": row["path"],
                    "status": "not_read_by_deterministic_draft_producer",
                }
                for row in corpus_files
                if row["media_class"] in {"paper_binary", "binary_or_unclassified"}
            ],
        }
    )
    return payload


def _build_technical_reading(
    paper: PaperMetadata,
    corpus_root: Path,
    corpus_files: list[dict[str, Any]],
    _root: Path,
) -> dict[str, Any]:
    observations = _matching_lines(
        corpus_root,
        corpus_files,
        predicate=lambda line: _TECHNICAL_TERMS.search(line) is not None,
        allowed={"text"},
        limit=120,
    )
    payload = _base_payload("audit_draft_technical_reading.v1", paper)
    payload.update(
        {
            "observations": observations,
            "unread_source_obligations": [
                row["path"]
                for row in corpus_files
                if row["media_class"] in {"paper_binary", "binary_or_unclassified"}
            ],
            "interpretation_limit": (
                "Keyword-selected source lines are navigation aids, not PI-style technical reading."
            ),
        }
    )
    return payload


def _build_scientific_inventory(
    paper: PaperMetadata,
    corpus_root: Path,
    corpus_files: list[dict[str, Any]],
    _root: Path,
) -> dict[str, Any]:
    equation_rows = _matching_lines(
        corpus_root,
        corpus_files,
        predicate=lambda line: _EQUATION_HINT.search(line) is not None,
        allowed={"text", "code"},
        limit=160,
    )
    assumption_rows = _matching_lines(
        corpus_root,
        corpus_files,
        predicate=lambda line: _ASSUMPTION_TERMS.search(line) is not None,
        allowed={"text", "code"},
        limit=120,
    )
    symbols: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for row in equation_rows:
        for symbol in _LATEX_SYMBOL.findall(row["excerpt"]):
            key = (symbol, row["source_location"])
            if key in seen or len(symbols) >= 160:
                continue
            seen.add(key)
            symbols.append(
                {
                    "symbol": symbol,
                    "source_location": row["source_location"],
                    "meaning": "unresolved_by_draft_producer",
                    "status": DRAFT_REVIEW_STATUS,
                }
            )
    payload = _base_payload("audit_draft_scientific_inventory.v1", paper)
    payload.update(
        {
            "equations": equation_rows,
            "notation": symbols,
            "assumptions": assumption_rows,
            "derivation_status": "not_verified",
        }
    )
    return payload


def _build_code_alignment(
    paper: PaperMetadata,
    _corpus_root: Path,
    corpus_files: list[dict[str, Any]],
    _root: Path,
) -> dict[str, Any]:
    routes = [
        {
            "code_path": row["path"],
            "sha256": row["sha256"],
            "source_equation_ids": [],
            "alignment_status": "unresolved_draft",
            "execution_authorized": False,
        }
        for row in corpus_files
        if row["media_class"] == "code"
    ]
    payload = _base_payload("audit_draft_code_alignment.v1", paper)
    payload.update(
        {
            "routes": routes,
            "no_code_found": not routes,
            "alignment_limit": "File discovery is not mathematical or runtime alignment.",
        }
    )
    return payload


def _build_target_surfaces(
    paper: PaperMetadata,
    corpus_root: Path,
    corpus_files: list[dict[str, Any]],
    _root: Path,
) -> dict[str, Any]:
    surfaces = _matching_lines(
        corpus_root,
        corpus_files,
        predicate=lambda line: _TARGET_TERMS.search(line) is not None,
        allowed={"text"},
        limit=120,
    )
    for index, row in enumerate(surfaces, start=1):
        row["surface_id"] = f"draft-target-{index:03d}"
        row["target_value_status"] = "not_independently_extracted"
    payload = _base_payload("audit_draft_target_surfaces.v1", paper)
    payload.update(
        {
            "surfaces": surfaces,
            "same_object_targets": [],
            "tolerance_contracts": [],
        }
    )
    return payload


def _build_candidate_registry(
    paper: PaperMetadata,
    corpus_root: Path,
    corpus_files: list[dict[str, Any]],
    _root: Path,
) -> dict[str, Any]:
    candidates = _matching_lines(
        corpus_root,
        corpus_files,
        predicate=lambda line: _CANDIDATE_TERMS.search(line) is not None,
        allowed={"text"},
        limit=80,
    )
    for index, row in enumerate(candidates, start=1):
        row["candidate_id"] = f"draft-candidate-{index:03d}"
        row["ranking_status"] = "not_ranked"
        row["falsifier"] = "requires_scientific_review"
    payload = _base_payload("audit_draft_candidate_registry.v1", paper)
    payload.update(
        {
            "candidates": candidates,
            "ranking": None,
            "declaration_order_has_scientific_meaning": False,
        }
    )
    return payload


def _build_runtime_contract(
    paper: PaperMetadata,
    _corpus_root: Path,
    corpus_files: list[dict[str, Any]],
    _root: Path,
) -> dict[str, Any]:
    payload = _base_payload("audit_draft_runtime_contract.v1", paper)
    payload.update(
        {
            "mode": "no_execution_draft",
            "code_routes": [
                {"path": row["path"], "sha256": row["sha256"]}
                for row in corpus_files
                if row["media_class"] == "code"
            ],
            "commands": [],
            "execution_authorized": False,
            "required_before_execution": [
                "source_specific_scientific_review",
                "explicit_runtime_question_and_comparator",
                "primary_criterion_and_veto_diagnostics",
                "environment_and_dependency_contract",
                "bounded_runtime_authority_when_required",
            ],
        }
    )
    return payload


def _build_report(
    paper: PaperMetadata,
    _corpus_root: Path,
    _corpus_files: list[dict[str, Any]],
    root: Path,
) -> str:
    source = _read_json(root / _ARTIFACT_PATHS["source_inventory"], "draft_sources")
    reading = _read_json(root / _ARTIFACT_PATHS["technical_reading"], "draft_reading")
    science = _read_json(root / _ARTIFACT_PATHS["scientific_inventory"], "draft_science")
    alignment = _read_json(root / _ARTIFACT_PATHS["code_alignment"], "draft_alignment")
    targets = _read_json(root / _ARTIFACT_PATHS["target_surfaces"], "draft_targets")
    candidates = _read_json(root / _ARTIFACT_PATHS["candidate_registry"], "draft_candidates")
    return (
        f"# Unreviewed Audit Draft: {paper.title}\n\n"
        f"Review status: `{DRAFT_REVIEW_STATUS}`  \n"
        "Capability: `L2_draft_production`  \n"
        "Claim authority: `none`\n\n"
        "## Inventory\n\n"
        f"- Corpus files: {len(source['files'])}\n"
        f"- Binary reading obligations: {len(source['binary_reading_obligations'])}\n"
        f"- Technical navigation observations: {len(reading['observations'])}\n"
        f"- Draft equation hints: {len(science['equations'])}\n"
        f"- Draft notation hints: {len(science['notation'])}\n"
        f"- Draft assumption hints: {len(science['assumptions'])}\n"
        f"- Code routes: {len(alignment['routes'])}\n"
        f"- Target-surface hints: {len(targets['surfaces'])}\n"
        f"- Candidate hints: {len(candidates['candidates'])}\n\n"
        "## Required Scientific Work\n\n"
        "The line-bound observations must be checked against the primary paper and relevant "
        "appendices. Equations, notation, assumptions, code alignment, target values, data "
        "identity, transformations, tolerances, candidate ranking, and runtime commands remain "
        "unverified. Binary sources have not been technically read by this deterministic producer.\n\n"
        "## Nonclaims\n\n"
        "This bundle is not a reviewed scientific interpretation, executable recipe, independent "
        "review, exact-replication result, or product-readiness artifact. No code was executed.\n"
    )


def _matching_lines(
    corpus_root: Path,
    corpus_files: list[dict[str, Any]],
    *,
    predicate: Callable[[str], bool],
    allowed: set[str],
    limit: int,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for file_row in corpus_files:
        if file_row["media_class"] not in allowed or file_row["size_bytes"] > 2_000_000:
            continue
        path = corpus_root / file_row["path"]
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for line_number, raw in enumerate(text.splitlines(), start=1):
            line = " ".join(raw.strip().split())
            if not line or not predicate(line):
                continue
            rows.append(
                {
                    "source_path": file_row["path"],
                    "source_sha256": file_row["sha256"],
                    "line": line_number,
                    "source_location": f"{file_row['path']}:{line_number}",
                    "excerpt": line[:500],
                    "status": DRAFT_REVIEW_STATUS,
                }
            )
            if len(rows) >= limit:
                return rows
    return rows


def _next_producer(completed: list[str]) -> str | None:
    return None if len(completed) == len(DRAFT_PRODUCER_ORDER) else DRAFT_PRODUCER_ORDER[len(completed)]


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


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    temporary = path.with_name(f".{path.name}.tmp-{secrets.token_hex(6)}")
    try:
        temporary.write_bytes(canonical_json_bytes(payload))
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


_BUILDERS: dict[
    str,
    Callable[[PaperMetadata, Path, list[dict[str, Any]], Path], dict[str, Any] | str],
] = {
    "source_inventory": _build_source_inventory,
    "technical_reading": _build_technical_reading,
    "scientific_inventory": _build_scientific_inventory,
    "code_alignment": _build_code_alignment,
    "target_surfaces": _build_target_surfaces,
    "candidate_registry": _build_candidate_registry,
    "runtime_contract": _build_runtime_contract,
    "report": _build_report,
}
