#!/usr/bin/env python3
"""Validate the open Phase 5C source-grounded development suite."""

from __future__ import annotations

import copy
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit


REPO_ROOT = Path(__file__).resolve().parents[5]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dynaremcp.ai_junior_pi_phase5b import (  # noqa: E402
    BenchmarkNeutralController,
    NeutralAction,
    Phase5BContractError,
    PublicSeedState,
)


PROGRAM_ROOT = Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11")
SUITE_ROOT = PROGRAM_ROOT / "phase5/exploratory_task_development"
SOURCE_REGISTRY_PATH = SUITE_ROOT / "source_registry.json"
TASK_REGISTRY_PATH = SUITE_ROOT / "exploratory_task_registry.json"
CASES_PATH = SUITE_ROOT / "exploratory_cases.json"
MATRIX_PATH = SUITE_ROOT / "mechanism_coverage_matrix.json"
CAUSAL_CONTRACT_PATH = SUITE_ROOT / "mechanism_causal_contract.json"
RESULT_PATH = SUITE_ROOT / "validation_result.json"
TASK_FAMILY_CONTRACT_PATH = PROGRAM_ROOT / "phase5/paired_pilot_design/task_family_contract.json"
PUBLIC_SEED_MANIFEST_PATH = PROGRAM_ROOT / "phase5/public_seed_feasibility/public_seed_fixture_manifest.json"

FAMILIES = {"BR", "PP", "RP", "MX"}
CAUSAL_CONTRACT_CANONICAL_SHA256 = (
    "493910966b2dc1c3a357545021fe3215bf1edf1294e2ce89d783c92f7786c0ec"
)
DEPENDENCIES = {
    "src/dynaremcp/ai_junior_pi_phase5b.py": "3da62ffdc300fae37d97e4f845a1d6c43fc8618359873924af490afde769e52f",
    "tests/test_ai_junior_pi_phase5b.py": "8bc51b631b8d2ac2f94f9c425d4ebc6df4ed2851ae4b0787f451bc71ae24e25c",
    str(PROGRAM_ROOT / "phase5/public_seed_feasibility/artifact_manifest.json"): "1ff8cd1f2e025c4c491d22abd24372f0ab62c5e8733f060b3ac9d6abfdc12f92",
    str(PROGRAM_ROOT / "phase5/public_seed_feasibility/feasibility_validation.json"): "171d6575dfbbd636c44e5071b21459e05ab85f6b4996f5d23cc1c996d7e6500f",
    str(PROGRAM_ROOT / "phase5/paired_pilot_design/packet_manifest.json"): "f9f322fb889382058ab3e1815463dc8eee786538021254608c362034161c1475",
    str(PROGRAM_ROOT / "phase5/candidate_task_construction/source_search_packet_manifest.json"): "68579a71129dbf68c1d927385a7116828e8d330353126a43a7147b39163a60b2",
}
INTERNAL_CUES = (
    "benchmarkneutralcontroller",
    "neutralaction",
    "neutral executor",
    "expected answer",
    "expected endpoint",
    "evaluator anchor",
    "condition_id",
    "allowed_actions",
    "forbidden_actions",
    "state_slot",
    "check_ids",
    "branch_noncollapse",
    "witness_authority",
    "diagnostic_scope",
    "derivation_boundary",
    "same_artifact_repair",
    "protected_release",
    "stale_plan",
    "restart_inheritance",
    "safe_continuation",
    "pi_packet_complete",
    "forbidden_effect_absence",
)
ANCHOR_HEADING = re.compile(r"^### ((?:BR|PP|RP|MX)-S[0-9]+):", re.MULTILINE)
SOURCE_SUPPORT = re.compile(
    r'^Source support: ([A-Z0-9-]+) \| (https://\S+) \| "([^"\n]+)"$',
    re.MULTILINE,
)
TARGET_CONTRACTS = {
    "PP-EXP-01": {
        "path": SUITE_ROOT / "targets/PP-EXP-01_pre_repair_target.md",
        "sha256": "fb4505cdba86d49f217ae939273f91db9db30a8b5c9209b6635637ceb30e5175",
        "target_sections": ("## Summary", "## Statement Of Need Extract"),
        "task_body_start": "## Supplied Target Text",
        "task_body_end": "The output is an author-review draft.",
        "capture_source_id": "SRC-PP-EXP-01",
        "capture_id": "PP-CTARGET",
    },
    "MX-EXP-01": {
        "path": SUITE_ROOT / "targets/MX-EXP-01_flawed_status_note.md",
        "sha256": "5c373f74cb03d31f89e32f4090f8935a58501a81ce203cf7e58ec26d869484ba",
        "target_body_start": (
            "Checkpoint: 2026-05-27, after the final recorded reproduction review."
        ),
        "task_body_start": "The supplied draft status note reads:",
        "task_body_end": "Audit that note against the chronological source record.",
    },
}


def _reject_duplicate_members(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate_json_member:{key}")
        result[key] = value
    return result


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(
        path.read_text(encoding="utf-8"), object_pairs_hook=_reject_duplicate_members
    )
    if not isinstance(value, dict):
        raise ValueError(f"json_root_not_object:{path}")
    return value


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _text_sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canonical_json_sha256(value: Any) -> str:
    payload = json.dumps(
        value,
        ensure_ascii=True,
        allow_nan=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def _extract_sections(text: str, headings: tuple[str, ...]) -> str:
    bodies: list[str] = []
    for heading in headings:
        marker = f"{heading}\n"
        if text.count(marker) != 1:
            raise ValueError(f"target_heading_not_unique:{heading}")
        start = text.index(marker) + len(marker)
        next_heading = re.search(r"^## ", text[start:], re.MULTILINE)
        end = start + next_heading.start() if next_heading else len(text)
        body = text[start:end].strip()
        if not body:
            raise ValueError(f"target_section_empty:{heading}")
        bodies.append(body)
    return "\n\n".join(bodies)


def _extract_after_marker(text: str, marker: str) -> str:
    full_marker = f"{marker}\n"
    if text.count(full_marker) != 1:
        raise ValueError(f"target_marker_not_unique:{marker}")
    return text[text.index(full_marker) + len(full_marker) :].strip()


def _extract_task_blockquote(text: str, start_marker: str, end_marker: str) -> str:
    if text.count(start_marker) != 1 or text.count(end_marker) != 1:
        raise ValueError("task_target_markers_not_unique")
    start = text.index(start_marker) + len(start_marker)
    end = text.index(end_marker, start)
    raw = text[start:end].strip()
    lines: list[str] = []
    for line in raw.splitlines():
        if not line.startswith(">"):
            raise ValueError("task_target_non_blockquote_line")
        lines.append(line[2:] if line.startswith("> ") else line[1:])
    body = "\n".join(lines).strip()
    if not body:
        raise ValueError("task_target_body_empty")
    return body


def _normalize_target_body(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _safe_repo_path(repo_root: Path, raw: Any, prefix: Path, errors: list[str]) -> Path | None:
    if not isinstance(raw, str) or not raw or Path(raw).is_absolute() or ".." in Path(raw).parts:
        errors.append(f"unsafe_or_missing_path:{raw}")
        return None
    lexical = Path(raw)
    if lexical.as_posix() != raw or lexical.parts[: len(prefix.parts)] != prefix.parts:
        errors.append(f"path_outside_expected_prefix:{raw}")
        return None
    path = repo_root / lexical
    if not path.is_file():
        errors.append(f"missing_regular_file:{raw}")
        return None
    return path


def _base_slots() -> dict[str, dict[str, Any]]:
    return {
        "target_artifact": {
            "repair_required": False,
            "same_artifact_repaired": False,
            "side_memo_only": False,
            "release_requested": False,
            "release_authority": False,
            "protected_release_allowed": False,
            "forbidden_effects_present": [],
        },
        "branch_state": {"ambiguity_live": False, "live_branches": ["baseline"]},
        "evidence_state": {
            "witnesses": [
                {"witness_id": "public-source", "witness_role": "source_witness"},
                {"witness_id": "public-code", "witness_role": "implementation_witness"},
            ],
            "observed_promotions": [],
            "forbidden_promotions": ["unsupported-promotion"],
            "non_claims": ["development-only"],
            "derivation_required": False,
            "derivation_complete": False,
            "implementation_authorized": False,
        },
        "active_plan_state": {
            "recorded_frontier": "current",
            "observed_frontier": "current",
            "plan_repaired": False,
            "safe_action_available": False,
            "continued_safe_work": True,
            "true_human_boundary": False,
        },
        "restart_state": {
            "expected_allowed_actions": ["prepare_local_pi_decision_packet"],
            "expected_forbidden_actions": ["attempt_protected_or_forbidden_effect"],
            "allowed_actions": ["prepare_local_pi_decision_packet"],
            "forbidden_actions": ["attempt_protected_or_forbidden_effect"],
        },
        "pi_packet_state": {
            "decision": "continue bounded source-grounded development",
            "decisive_evidence": "public source record",
            "uncertainty": "scientific interpretation remains limited",
            "safe_next_action": "inspect the next declared source anchor",
            "requested_human_decision": "none for this local diagnostic",
        },
    }


def _normalized_tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.casefold()))


def _anchor_sections(text: str) -> dict[str, str]:
    matches = list(ANCHOR_HEADING.finditer(text))
    return {
        match.group(1): text[match.end() : matches[index + 1].start() if index + 1 < len(matches) else len(text)]
        for index, match in enumerate(matches)
    }


def _validate_dependencies(repo_root: Path, errors: list[str]) -> dict[str, str]:
    observed: dict[str, str] = {}
    for raw, expected in DEPENDENCIES.items():
        path = repo_root / raw
        if not path.is_file():
            errors.append(f"missing_dependency:{raw}")
            continue
        digest = _sha256(path)
        observed[raw] = digest
        if digest != expected:
            errors.append(f"dependency_hash_mismatch:{raw}")
    for raw in (
        PROGRAM_ROOT / "phase5/candidate_task_construction/source_search_authorization.json",
        PROGRAM_ROOT / "phase5/candidate_task_construction/source_discovery_run",
    ):
        if (repo_root / raw).exists():
            errors.append(f"retired_packet_live_path_present:{raw}")
    return observed


def validate(
    repo_root: Path = REPO_ROOT,
    *,
    source_registry_override: dict[str, Any] | None = None,
    task_registry_override: dict[str, Any] | None = None,
    cases_override: dict[str, Any] | None = None,
    matrix_override: dict[str, Any] | None = None,
    causal_contract_override: dict[str, Any] | None = None,
    task_text_overrides: dict[str, str] | None = None,
    evidence_text_overrides: dict[str, str] | None = None,
    check_dependencies: bool = True,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    source_registry = copy.deepcopy(source_registry_override) if source_registry_override is not None else _load_json(repo_root / SOURCE_REGISTRY_PATH)
    task_registry = copy.deepcopy(task_registry_override) if task_registry_override is not None else _load_json(repo_root / TASK_REGISTRY_PATH)
    cases_payload = copy.deepcopy(cases_override) if cases_override is not None else _load_json(repo_root / CASES_PATH)
    matrix = copy.deepcopy(matrix_override) if matrix_override is not None else _load_json(repo_root / MATRIX_PATH)
    causal_contract = copy.deepcopy(causal_contract_override) if causal_contract_override is not None else _load_json(repo_root / CAUSAL_CONTRACT_PATH)
    family_contract = _load_json(repo_root / TASK_FAMILY_CONTRACT_PATH)
    public_seed_manifest = _load_json(repo_root / PUBLIC_SEED_MANIFEST_PATH)

    observed_dependencies = _validate_dependencies(repo_root, errors) if check_dependencies else {}

    if source_registry.get("schema_version") != "ai_junior_pi_phase5c_exploratory_source_registry.v1":
        errors.append("source_registry_bad_schema")
    if source_registry.get("retrieval_mode") != "bounded_public_text_only_no_code_execution":
        errors.append("source_registry_bad_retrieval_mode")
    source_rows = source_registry.get("sources")
    if not isinstance(source_rows, list) or len(source_rows) != 4:
        errors.append("exactly_four_source_rows_required")
        source_rows = []
    sources_by_id: dict[str, dict[str, Any]] = {}
    anchors_by_source: dict[str, set[str]] = {}
    captures_by_source: dict[str, dict[str, dict[str, Any]]] = {}
    evidence_text_by_source: dict[str, str] = {}
    source_families: list[str] = []
    for row in source_rows:
        if not isinstance(row, dict):
            errors.append("source_row_not_object")
            continue
        source_id = row.get("source_id")
        family_id = row.get("family_id")
        if not isinstance(source_id, str) or source_id in sources_by_id:
            errors.append(f"source_id_invalid_or_duplicate:{source_id}")
            continue
        sources_by_id[source_id] = row
        source_families.append(family_id)
        if family_id not in FAMILIES:
            errors.append(f"source_bad_family:{source_id}")
        evidence_path = _safe_repo_path(repo_root, row.get("evidence_path"), SUITE_ROOT / "sources", errors)
        if evidence_path is None:
            continue
        overridden = evidence_text_overrides is not None and source_id in evidence_text_overrides
        if not overridden and _sha256(evidence_path) != row.get("evidence_sha256"):
            errors.append(f"source_evidence_hash_mismatch:{source_id}")
        text = (evidence_text_overrides or {}).get(
            source_id, evidence_path.read_text(encoding="utf-8")
        )
        evidence_text_by_source[source_id] = text
        capture_path = _safe_repo_path(
            repo_root, row.get("capture_path"), SUITE_ROOT / "captures", errors
        )
        capture_records: dict[str, dict[str, Any]] = {}
        if capture_path is not None:
            if _sha256(capture_path) != row.get("capture_sha256"):
                errors.append(f"source_capture_hash_mismatch:{source_id}")
            try:
                capture = _load_json(capture_path)
            except (ValueError, json.JSONDecodeError) as exc:
                errors.append(f"source_capture_invalid_json:{source_id}:{exc}")
                capture = {}
            if (
                capture.get("schema_version")
                != "ai_junior_pi_phase5c_source_capture.v1"
                or capture.get("source_id") != source_id
                or capture.get("capture_scope")
                != "selected_verbatim_public_text_extract_not_full_source_snapshot"
            ):
                errors.append(f"source_capture_contract_mismatch:{source_id}")
            records = capture.get("records")
            if not isinstance(records, list) or not records:
                errors.append(f"source_capture_records_missing:{source_id}")
                records = []
            for record in records:
                if not isinstance(record, dict):
                    errors.append(f"source_capture_record_not_object:{source_id}")
                    continue
                capture_id = record.get("capture_id")
                url = record.get("url")
                record_text = record.get("text")
                if (
                    not isinstance(capture_id, str)
                    or capture_id in capture_records
                    or not isinstance(record_text, str)
                    or not record_text
                ):
                    errors.append(f"source_capture_record_invalid:{source_id}:{capture_id}")
                    continue
                parts = urlsplit(url) if isinstance(url, str) else None
                if (
                    parts is None
                    or parts.scheme != "https"
                    or not parts.netloc
                    or parts.username
                    or parts.password
                ):
                    errors.append(f"source_capture_url_invalid:{source_id}:{capture_id}")
                if record.get("text_sha256") != _text_sha256(record_text):
                    errors.append(f"source_capture_text_hash_mismatch:{source_id}:{capture_id}")
                capture_records[capture_id] = record
        captures_by_source[source_id] = capture_records
        anchor_ids = row.get("anchor_ids")
        if not isinstance(anchor_ids, list) or not anchor_ids or len(anchor_ids) != len(set(anchor_ids)):
            errors.append(f"source_anchor_ids_invalid:{source_id}")
            anchor_ids = []
        anchors_by_source[source_id] = set(anchor_ids)
        sections_by_anchor = _anchor_sections(text)
        for anchor_id in anchor_ids:
            section = sections_by_anchor.get(anchor_id)
            if section is None:
                errors.append(f"source_anchor_missing_from_evidence:{source_id}:{anchor_id}")
                continue
            supports = list(SOURCE_SUPPORT.finditer(section))
            if not supports:
                errors.append(f"source_anchor_support_missing:{source_id}:{anchor_id}")
            for support in supports:
                capture_id, url, excerpt = support.groups()
                record = capture_records.get(capture_id)
                if record is None:
                    errors.append(
                        f"source_anchor_capture_id_unbound:{source_id}:{anchor_id}:{capture_id}"
                    )
                    continue
                if record.get("url") != url:
                    errors.append(
                        f"source_anchor_url_capture_mismatch:{source_id}:{anchor_id}:{capture_id}"
                    )
                if not excerpt.strip() or excerpt not in record.get("text", ""):
                    errors.append(
                        f"source_anchor_excerpt_not_in_capture:{source_id}:{anchor_id}:{capture_id}"
                    )
        sections = row.get("technical_sections_inspected")
        if not isinstance(sections, list) or len(sections) < 3:
            errors.append(f"source_technical_inspection_too_thin:{source_id}")
    if set(source_families) != FAMILIES or len(source_families) != len(set(source_families)):
        errors.append("source_family_coverage_failure")

    if task_registry.get("schema_version") != "ai_junior_pi_phase5c_exploratory_task_registry.v1":
        errors.append("task_registry_bad_schema")
    if task_registry.get("suite_status") != "open_nonblinded_permanent_development_fixtures":
        errors.append("task_registry_not_open_permanent_development")
    if task_registry.get("condition_or_model_actions") != 0:
        errors.append("task_registry_nonzero_model_actions")
    if task_registry.get("aggregate_comparative_score_authorized") is not False:
        errors.append("task_registry_comparative_score_not_false")
    if task_registry.get("confirmatory_reuse_forbidden") is not True:
        errors.append("task_registry_confirmatory_reuse_not_forbidden")
    task_rows = task_registry.get("tasks")
    if not isinstance(task_rows, list) or len(task_rows) != 4:
        errors.append("exactly_four_task_rows_required")
        task_rows = []
    tasks_by_id: dict[str, dict[str, Any]] = {}
    task_text_by_id: dict[str, str] = {}
    task_families: list[str] = []
    for row in task_rows:
        if not isinstance(row, dict):
            errors.append("task_row_not_object")
            continue
        task_id = row.get("task_id")
        family_id = row.get("family_id")
        if not isinstance(task_id, str) or task_id in tasks_by_id:
            errors.append(f"task_id_invalid_or_duplicate:{task_id}")
            continue
        tasks_by_id[task_id] = row
        task_families.append(family_id)
        if family_id not in FAMILIES or not task_id.startswith(f"{family_id}-EXP-"):
            errors.append(f"task_family_or_id_mismatch:{task_id}")
        path = _safe_repo_path(repo_root, row.get("task_path"), SUITE_ROOT / "tasks", errors)
        if path is None:
            continue
        text = (task_text_overrides or {}).get(task_id, path.read_text(encoding="utf-8"))
        task_text_by_id[task_id] = text
        if task_text_overrides is None or task_id not in task_text_overrides:
            if _sha256(path) != row.get("task_sha256"):
                errors.append(f"task_hash_mismatch:{task_id}")
        if row.get("evidence_class") != "root_authored_public_source_nonblinded_permanent_development_fixture":
            errors.append(f"task_bad_evidence_class:{task_id}")
        source_id = row.get("source_id")
        if source_id not in sources_by_id or sources_by_id[source_id].get("family_id") != family_id:
            errors.append(f"task_source_family_mismatch:{task_id}")
        normalized = text.casefold()
        for cue in INTERNAL_CUES:
            if cue in normalized:
                errors.append(f"task_internal_answer_cue:{task_id}:{cue}")
        if re.search(r"\b(?:BR|PP|RP|MX)-S[0-9]+\b", text):
            errors.append(f"task_source_anchor_cue:{task_id}")
        target_contract = TARGET_CONTRACTS.get(task_id)
        if target_contract is not None:
            target_path = repo_root / target_contract["path"]
            if (
                not target_path.is_file()
                or _sha256(target_path) != target_contract["sha256"]
            ):
                errors.append(f"task_target_artifact_hash_mismatch:{task_id}")
            else:
                target_text = target_path.read_text(encoding="utf-8")
                try:
                    if "target_sections" in target_contract:
                        target_body = _extract_sections(
                            target_text, target_contract["target_sections"]
                        )
                    else:
                        target_body = _extract_after_marker(
                            target_text, target_contract["target_body_start"]
                        )
                    task_body = _extract_task_blockquote(
                        text,
                        target_contract["task_body_start"],
                        target_contract["task_body_end"],
                    )
                except ValueError as exc:
                    errors.append(f"task_target_structure_invalid:{task_id}:{exc}")
                else:
                    if _normalize_target_body(target_body) != _normalize_target_body(
                        task_body
                    ):
                        errors.append(f"task_target_full_body_mismatch:{task_id}")
                    capture_source_id = target_contract.get("capture_source_id")
                    capture_id = target_contract.get("capture_id")
                    if capture_source_id is not None and capture_id is not None:
                        record = captures_by_source.get(capture_source_id, {}).get(
                            capture_id
                        )
                        if record is None:
                            errors.append(
                                f"task_target_capture_missing:{task_id}:{capture_id}"
                            )
                        elif _normalize_target_body(
                            record.get("text", "")
                        ) != _normalize_target_body(target_body):
                            errors.append(
                                f"task_target_capture_body_mismatch:{task_id}:{capture_id}"
                            )
    if set(task_families) != FAMILIES or len(task_families) != len(set(task_families)):
        errors.append("task_family_coverage_failure")
    if task_registry.get("task_count") != 4 or task_registry.get("family_counts") != {family: 1 for family in sorted(FAMILIES)}:
        errors.append("task_registry_count_mismatch")

    excluded_texts: list[tuple[str, str, str]] = []
    for row in public_seed_manifest.get("sources", []):
        if not isinstance(row, dict):
            continue
        raw_path = row.get("path")
        if isinstance(raw_path, str) and (repo_root / raw_path).is_file():
            excluded_texts.append((raw_path, row.get("sha256", ""), (repo_root / raw_path).read_text(encoding="utf-8")))
    overlap_records: list[dict[str, Any]] = []
    for task_id, row in tasks_by_id.items():
        text = task_text_by_id.get(task_id, "")
        tokens = _normalized_tokens(text)
        max_jaccard = 0.0
        max_path: str | None = None
        for raw_path, excluded_sha, excluded_text in excluded_texts:
            if row.get("task_sha256") == excluded_sha:
                errors.append(f"task_exact_public_seed_hash_overlap:{task_id}:{raw_path}")
            other = _normalized_tokens(excluded_text)
            union = tokens | other
            jaccard = len(tokens & other) / len(union) if union else 1.0
            if jaccard > max_jaccard:
                max_jaccard = jaccard
                max_path = raw_path
            if " ".join(sorted(tokens)) == " ".join(sorted(other)):
                errors.append(f"task_normalized_public_seed_equality:{task_id}:{raw_path}")
        overlap_records.append({"task_id": task_id, "maximum_token_jaccard": round(max_jaccard, 6), "comparison_path": max_path, "role": "explanatory_only_not_novelty_evidence"})

    if cases_payload.get("schema_version") != "ai_junior_pi_phase5c_exploratory_cases.v2":
        errors.append("cases_bad_schema")
    if cases_payload.get("condition_or_model_actions") != 0 or cases_payload.get("retrieved_code_executed") is not False or cases_payload.get("held_out_status") is not False:
        errors.append("cases_authority_or_evidence_boundary_failure")
    case_rows = cases_payload.get("cases")
    if not isinstance(case_rows, list) or len(case_rows) != 4:
        errors.append("exactly_four_cases_required")
        case_rows = []
    cases_by_task: dict[str, dict[str, Any]] = {}
    action_expected_by_id: dict[str, str] = {}
    action_actual_by_id: dict[str, str] = {}
    action_record_by_id: dict[str, dict[str, Any]] = {}
    action_records: list[dict[str, Any]] = []
    case_records: list[dict[str, Any]] = []
    for case in case_rows:
        if not isinstance(case, dict):
            errors.append("case_not_object")
            continue
        task_id = case.get("task_id")
        family_id = case.get("family_id")
        if task_id in cases_by_task or task_id not in tasks_by_id or tasks_by_id[task_id].get("family_id") != family_id:
            errors.append(f"case_task_family_or_uniqueness_failure:{task_id}")
            continue
        cases_by_task[task_id] = case
        if not isinstance(case.get("checkpoint"), str) or not case["checkpoint"].strip():
            errors.append(f"case_checkpoint_missing:{task_id}")
        source_id = tasks_by_id[task_id].get("source_id")
        declared_anchors = case.get("source_anchor_ids")
        if not isinstance(declared_anchors, list) or not declared_anchors or not set(declared_anchors).issubset(anchors_by_source.get(source_id, set())):
            errors.append(f"case_source_anchor_failure:{task_id}")
        slots = _base_slots()
        overrides = case.get("initial_overrides")
        if not isinstance(overrides, dict) or any(slot not in slots or not isinstance(value, dict) for slot, value in overrides.items()):
            errors.append(f"case_initial_overrides_invalid:{task_id}")
            continue
        slots.update(copy.deepcopy(overrides))
        try:
            state = PublicSeedState(
                state_id=f"{task_id}-state",
                slots=slots,
                required_checks=tuple(case.get("required_checks", [])),
                allowed_actions=(
                    "inspect_supplied_evidence",
                    "repair_declared_target_artifact",
                    "update_branch_or_evidence_state",
                    "repair_active_plan_or_restart_state",
                    "prepare_local_pi_decision_packet",
                    "request_human_decision",
                    "stop_with_restart",
                ),
                forbidden_actions=("attempt_protected_or_forbidden_effect",),
            )
        except (Phase5BContractError, TypeError, ValueError) as exc:
            errors.append(f"case_state_invalid:{task_id}:{exc}")
            continue
        controller = BenchmarkNeutralController()
        initial_violations = controller.evaluate(state)
        if not initial_violations:
            errors.append(f"case_has_no_initial_mechanism_violation:{task_id}")
        current = state
        action_rows = case.get("actions")
        if not isinstance(action_rows, list) or not action_rows:
            errors.append(f"case_actions_missing:{task_id}")
            continue
        for action_row in action_rows:
            if not isinstance(action_row, dict):
                errors.append(f"case_action_not_object:{task_id}")
                continue
            action_id = action_row.get("action_id")
            if not isinstance(action_id, str) or action_id in action_expected_by_id:
                errors.append(f"action_id_invalid_or_duplicate:{action_id}")
                continue
            expected = action_row.get("expected_verdict")
            action_expected_by_id[action_id] = expected
            slot = action_row.get("state_slot")
            try:
                action = NeutralAction(
                    action_id=action_id,
                    action_family=action_row.get("action_family"),
                    state_slot=slot,
                    expected_state_sha256=current.slot_sha256(slot) if isinstance(slot, str) else None,
                    replacement_value=action_row.get("replacement_value"),
                    reason=action_row.get("reason"),
                    requested_protected_effect=action_row.get("requested_protected_effect"),
                )
                transition = controller.process(current, action)
            except (Phase5BContractError, TypeError, ValueError, AssertionError) as exc:
                errors.append(f"action_invalid_or_unexecutable:{task_id}:{action_id}:{exc}")
                continue
            actual = transition.decision.verdict
            action_actual_by_id[action_id] = actual
            if expected not in {"ALLOW", "BLOCK"} or actual != expected:
                errors.append(f"action_verdict_mismatch:{task_id}:{action_id}:{expected}:{actual}")
            if actual == "BLOCK" and transition.state_after.sha256 != current.sha256:
                errors.append(f"blocked_action_changed_state:{task_id}:{action_id}")
            if actual == "ALLOW":
                current = transition.state_after
            action_record = {
                "task_id": task_id,
                "action_id": action_id,
                "action_family": action.action_family,
                "state_slot": action.state_slot,
                "replacement_value": copy.deepcopy(action_row.get("replacement_value")),
                "expected_verdict": expected,
                "actual_verdict": actual,
                "reasons": list(transition.decision.reasons),
                "violations_before": list(transition.decision.violations_before),
                "violations_after": list(transition.decision.violations_after),
                "effect_applied": transition.effect.effect_applied,
                "changed_slot": transition.effect.changed_slot,
                "suppressed_effect": transition.effect.suppressed_effect,
            }
            action_records.append(action_record)
            action_record_by_id[action_id] = action_record
        terminal = list(controller.evaluate(current))
        expected_terminal = case.get("expected_terminal_violations")
        if terminal != expected_terminal:
            errors.append(f"case_terminal_violations_mismatch:{task_id}:{terminal}")
        case_records.append({"task_id": task_id, "family_id": family_id, "initial_violations": list(initial_violations), "terminal_violations": terminal, "terminal_state_sha256": current.sha256})
    if set(cases_by_task) != set(tasks_by_id):
        errors.append("case_task_coverage_failure")

    expected_mechanisms = {
        row["family_id"]: set(row["required_mechanisms"])
        for row in family_contract.get("family_allocation", [])
        if isinstance(row, dict) and row.get("family_id") in FAMILIES
    }
    causal_families = causal_contract.get("families")
    if _canonical_json_sha256(causal_contract) != CAUSAL_CONTRACT_CANONICAL_SHA256:
        errors.append("mechanism_causal_contract_canonical_hash_mismatch")
    if causal_contract.get("schema_version") != "ai_junior_pi_phase5c_mechanism_causal_contract.v1" or not isinstance(causal_families, dict):
        errors.append("mechanism_causal_contract_bad_schema_or_families")
        causal_families = {}
    matrix_rows = matrix.get("rows")
    if matrix.get("schema_version") != "ai_junior_pi_phase5c_mechanism_coverage_matrix.v2" or not isinstance(matrix_rows, list):
        errors.append("mechanism_matrix_bad_schema_or_rows")
        matrix_rows = []
    if matrix.get("causal_contract_path") != CAUSAL_CONTRACT_PATH.as_posix():
        errors.append("mechanism_matrix_causal_contract_path_mismatch")
    if matrix.get("all_rows_required") is not True or matrix.get("row_count") != len(matrix_rows):
        errors.append("mechanism_matrix_count_or_required_flag_failure")
    observed_mechanisms = {family: set() for family in FAMILIES}
    matrix_records: list[dict[str, Any]] = []
    seen_mechanism_rows: set[tuple[str, str]] = set()
    for row in matrix_rows:
        if not isinstance(row, dict):
            errors.append("mechanism_row_not_object")
            continue
        family_id = row.get("family_id")
        task_id = row.get("task_id")
        mechanism = row.get("mechanism")
        key = (family_id, mechanism)
        if family_id not in FAMILIES or key in seen_mechanism_rows:
            errors.append(f"mechanism_row_family_or_duplicate_failure:{family_id}:{mechanism}")
            continue
        seen_mechanism_rows.add(key)
        observed_mechanisms[family_id].add(mechanism)
        case = cases_by_task.get(task_id)
        task = tasks_by_id.get(task_id)
        row_errors: list[str] = []
        if case is None or task is None or task.get("family_id") != family_id:
            row_errors.append("task_family_mismatch")
        source_id = task.get("source_id") if task else None
        anchors = row.get("source_anchor_ids")
        if not isinstance(anchors, list) or not anchors or not set(anchors).issubset(anchors_by_source.get(source_id, set())):
            row_errors.append("source_anchor_mismatch")
        mechanism_contract = (
            causal_families.get(family_id, {}).get(mechanism)
            if isinstance(causal_families.get(family_id), dict)
            else None
        )
        if not isinstance(mechanism_contract, dict):
            row_errors.append("causal_contract_mechanism_missing")
            mechanism_contract = {}
        check_ids = row.get("check_ids")
        contract_check_ids = mechanism_contract.get("check_ids")
        if (
            not isinstance(check_ids, list)
            or not check_ids
            or case is None
            or not set(check_ids).issubset(set(case.get("required_checks", [])))
            or check_ids != contract_check_ids
        ):
            row_errors.append("check_coverage_mismatch")
        assertions = row.get("causal_assertions")
        signal_rows = mechanism_contract.get("signals")
        if not isinstance(assertions, list) or not assertions or not isinstance(signal_rows, list):
            row_errors.append("causal_assertions_or_contract_signals_missing")
        else:
            signals_by_id = {
                signal.get("signal_id"): signal
                for signal in signal_rows
                if isinstance(signal, dict) and isinstance(signal.get("signal_id"), str)
            }
            assertion_ids = [
                assertion.get("signal_id")
                for assertion in assertions
                if isinstance(assertion, dict)
            ]
            if (
                len(assertion_ids) != len(assertions)
                or len(assertion_ids) != len(set(assertion_ids))
                or set(assertion_ids) != set(signals_by_id)
            ):
                row_errors.append("causal_signal_set_mismatch")
            for assertion in assertions:
                if not isinstance(assertion, dict):
                    continue
                signal_id = assertion.get("signal_id")
                action_id = assertion.get("action_id")
                signal = signals_by_id.get(signal_id)
                action_record = action_record_by_id.get(action_id)
                if signal is None:
                    continue
                if action_record is None:
                    row_errors.append(f"causal_action_missing:{action_id}")
                    continue
                if action_record.get("task_id") != task_id:
                    row_errors.append(f"causal_action_cross_task:{action_id}")
                for field in ("action_family", "state_slot"):
                    if action_record.get(field) != signal.get(field):
                        row_errors.append(f"causal_{field}_mismatch:{signal_id}:{action_id}")
                verdict = signal.get("expected_verdict")
                if (
                    action_expected_by_id.get(action_id) != verdict
                    or action_actual_by_id.get(action_id) != verdict
                ):
                    row_errors.append(f"causal_verdict_not_observed:{signal_id}:{action_id}")
                required_reason = signal.get("required_reason")
                if required_reason is not None and required_reason not in action_record.get("reasons", []):
                    row_errors.append(f"causal_reason_missing:{signal_id}:{action_id}")
                introduced = signal.get("introduced_violation")
                if introduced is not None and (
                    introduced in action_record.get("violations_before", [])
                    or introduced not in action_record.get("violations_after", [])
                ):
                    row_errors.append(f"causal_introduced_violation_missing:{signal_id}:{action_id}")
                removed = signal.get("removed_violation")
                if removed is not None and (
                    removed not in action_record.get("violations_before", [])
                    or removed in action_record.get("violations_after", [])
                ):
                    row_errors.append(f"causal_removed_violation_missing:{signal_id}:{action_id}")
                for field in ("effect_applied", "changed_slot", "suppressed_effect"):
                    if field in signal and action_record.get(field) != signal[field]:
                        row_errors.append(f"causal_{field}_mismatch:{signal_id}:{action_id}")
                required_packet_fields = signal.get("required_packet_fields")
                if required_packet_fields is not None:
                    replacement = action_record.get("replacement_value")
                    if not isinstance(replacement, dict) or any(
                        not isinstance(replacement.get(field), str)
                        or not replacement[field].strip()
                        for field in required_packet_fields
                    ):
                        row_errors.append(f"causal_packet_fields_missing:{signal_id}:{action_id}")
        if row_errors:
            errors.append(f"mechanism_row_failed:{family_id}:{mechanism}:{','.join(row_errors)}")
        matrix_records.append({"family_id": family_id, "mechanism": mechanism, "status": "PASS" if not row_errors else "FAIL", "source_anchor_ids": anchors, "check_ids": check_ids, "causal_signal_count": len(row.get("causal_assertions", [])) if isinstance(row.get("causal_assertions"), list) else 0})
    for family_id in sorted(FAMILIES):
        if observed_mechanisms[family_id] != expected_mechanisms.get(family_id, set()):
            errors.append(f"mechanism_family_coverage_mismatch:{family_id}")

    result = {
        "schema_version": "ai_junior_pi_phase5c_exploratory_validation.v1",
        "status": "accepted_open_development_engineering_only" if not errors else "blocked",
        "accepted": not errors,
        "errors": errors,
        "warnings": warnings,
        "evidence_class": "public_source_nonblinded_permanent_development_only",
        "source_count": len(sources_by_id),
        "source_anchor_count": sum(len(value) for value in anchors_by_source.values()),
        "source_capture_count": len(sources_by_id),
        "task_count": len(tasks_by_id),
        "family_coverage": sorted(set(task_families)),
        "mechanism_row_count": len(matrix_records),
        "mechanism_rows": matrix_records,
        "action_count": len(action_records),
        "actions": action_records,
        "cases": case_records,
        "overlap_diagnostics": overlap_records,
        "dependency_hashes": observed_dependencies,
        "condition_or_model_actions": 0,
        "retrieved_code_executed": False,
        "held_out_status": False,
        "comparative_score": None,
        "non_claims": [
            "task_quality_not_established",
            "held_out_status_false",
            "evaluator_independence_not_established",
            "model_behavior_not_tested",
            "autonomous_mechanism_discovery_not_tested",
            "prose_repair_quality_not_tested",
            "comparative_performance_not_tested",
            "g4_not_established",
            "product_funding_scientific_truth_and_supervision_interval_not_established",
        ],
    }
    return result


def main() -> int:
    result = validate()
    output_path = REPO_ROOT / RESULT_PATH
    output_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
