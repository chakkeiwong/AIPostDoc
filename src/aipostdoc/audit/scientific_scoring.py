from __future__ import annotations

"""Deterministic, auditable scoring for scientific audit finding ledgers."""

from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
from typing import Any, Mapping, Sequence

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


REFERENCE_SCHEMA = "audit_scientific_reference.v1"
CANDIDATE_SCHEMA = "audit_scientific_candidate.v1"
SCORE_SCHEMA = "audit_scientific_score.v1"
BLIND_RESULT_SCHEMA = "audit_blind_review_result.v1"

_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{1,127}")
_CLASSIFICATIONS = {"development", "validation", "held_out"}
_REFERENCE_STATUSES = {"exact_or_substantively_equivalent", "partial", "missed"}
_CANDIDATE_FIELDS = (
    "title",
    "claimed_target",
    "computed_quantity",
    "consequence",
    "discriminating_check",
    "family",
)


def validate_scientific_reference(value: Mapping[str, Any]) -> dict[str, Any]:
    """Validate a frozen, explicit scientific finding-family reference."""

    errors: list[str] = []
    if value.get("schema_version") != REFERENCE_SCHEMA:
        errors.append("scientific_reference_bad_schema")
    _validate_id(value.get("reference_id"), "reference_id", errors)
    if value.get("classification") not in _CLASSIFICATIONS:
        errors.append("scientific_reference_classification_invalid")
    if not _nonempty_string(value.get("frozen_at")):
        errors.append("scientific_reference_frozen_at_missing")
    if not _nonempty_string(value.get("source_provenance")):
        errors.append("scientific_reference_source_provenance_missing")
    minimum_candidate_concepts = value.get("minimum_candidate_concepts")
    if (
        not isinstance(minimum_candidate_concepts, int)
        or isinstance(minimum_candidate_concepts, bool)
        or minimum_candidate_concepts < 1
    ):
        errors.append("scientific_reference_minimum_candidate_concepts_invalid")

    families = value.get("families")
    if not isinstance(families, list) or not families:
        errors.append("scientific_reference_families_missing")
        families = []
    family_ids: list[str] = []
    concept_ids: list[str] = []
    for index, row in enumerate(families):
        label = f"scientific_reference_family[{index}]"
        if not isinstance(row, Mapping):
            errors.append(f"{label}_not_object")
            continue
        _validate_id(row.get("reference_id"), f"{label}.reference_id", errors)
        if isinstance(row.get("reference_id"), str):
            family_ids.append(str(row["reference_id"]))
        if not _nonempty_string(row.get("title")):
            errors.append(f"{label}.title_missing")
        for field in ("claimed_target", "observed_issue", "consequence"):
            if not _nonempty_string(row.get(field)):
                errors.append(f"{label}.{field}_missing")
        source_anchors = row.get("source_anchors")
        if not isinstance(source_anchors, list) or not source_anchors or not all(
            _nonempty_string(item) for item in source_anchors
        ):
            errors.append(f"{label}.source_anchors_invalid")
        if not isinstance(row.get("critical"), bool):
            errors.append(f"{label}.critical_not_boolean")
        shared = row.get("shared_candidate_group")
        if shared is not None:
            _validate_id(shared, f"{label}.shared_candidate_group", errors)
        concepts = row.get("concepts")
        if not isinstance(concepts, list) or not concepts:
            errors.append(f"{label}.concepts_missing")
            concepts = []
        required_count = 0
        for concept_index, concept in enumerate(concepts):
            concept_label = f"{label}.concepts[{concept_index}]"
            if not isinstance(concept, Mapping):
                errors.append(f"{concept_label}_not_object")
                continue
            _validate_id(concept.get("concept_id"), f"{concept_label}.concept_id", errors)
            if isinstance(concept.get("concept_id"), str):
                concept_ids.append(f"{row.get('reference_id')}:{concept['concept_id']}")
            if not isinstance(concept.get("required_for_exact"), bool):
                errors.append(f"{concept_label}.required_for_exact_not_boolean")
            elif concept["required_for_exact"]:
                required_count += 1
            aliases = concept.get("aliases")
            if not isinstance(aliases, list) or not aliases:
                errors.append(f"{concept_label}.aliases_missing")
                continue
            normalized_aliases: list[str] = []
            for alias_index, alias in enumerate(aliases):
                if not _nonempty_string(alias):
                    errors.append(f"{concept_label}.aliases[{alias_index}]_invalid")
                    continue
                normalized = normalize_scientific_text(str(alias))
                if not normalized:
                    errors.append(f"{concept_label}.aliases[{alias_index}]_empty_normalized")
                normalized_aliases.append(normalized)
            if len(normalized_aliases) != len(set(normalized_aliases)):
                errors.append(f"{concept_label}.aliases_not_unique_after_normalization")
        minimum_partial = row.get("minimum_partial_concepts")
        if not isinstance(minimum_partial, int) or isinstance(minimum_partial, bool):
            errors.append(f"{label}.minimum_partial_concepts_not_integer")
        elif minimum_partial < 1 or minimum_partial > len(concepts):
            errors.append(f"{label}.minimum_partial_concepts_out_of_range")
        if required_count == 0:
            errors.append(f"{label}.required_exact_concepts_missing")

    if len(family_ids) != len(set(family_ids)):
        errors.append("scientific_reference_family_ids_not_unique")
    if len(concept_ids) != len(set(concept_ids)):
        errors.append("scientific_reference_concept_ids_not_unique_within_family")
    overlaps = value.get("allowed_reference_overlaps")
    if not isinstance(overlaps, list):
        errors.append("scientific_reference_allowed_overlaps_not_list")
        overlaps = []
    normalized_overlaps: list[tuple[str, ...]] = []
    for index, overlap in enumerate(overlaps):
        label = f"scientific_reference_allowed_overlaps[{index}]"
        if (
            not isinstance(overlap, list)
            or len(overlap) < 2
            or not all(isinstance(item, str) for item in overlap)
        ):
            errors.append(f"{label}_invalid")
            continue
        normalized = tuple(sorted(overlap))
        if len(normalized) != len(set(normalized)):
            errors.append(f"{label}_not_unique")
        unknown = sorted(set(normalized) - set(family_ids))
        if unknown:
            errors.append(f"{label}_unknown_reference_ids:{','.join(unknown)}")
        normalized_overlaps.append(normalized)
    if len(normalized_overlaps) != len(set(normalized_overlaps)):
        errors.append("scientific_reference_allowed_overlaps_not_unique")

    nonclaims = value.get("nonclaims")
    if not isinstance(nonclaims, list) or not nonclaims or not all(
        _nonempty_string(item) for item in nonclaims
    ):
        errors.append("scientific_reference_nonclaims_missing")
    return {
        "schema_version": "audit_scientific_reference_validation.v1",
        "accepted": not errors,
        "reference_id": value.get("reference_id"),
        "family_count": len(families),
        "errors": sorted(set(errors)),
    }


def validate_scientific_candidate(value: Mapping[str, Any]) -> dict[str, Any]:
    """Validate a paper-neutral candidate finding projection."""

    errors: list[str] = []
    if value.get("schema_version") != CANDIDATE_SCHEMA:
        errors.append("scientific_candidate_bad_schema")
    _validate_id(value.get("candidate_set_id"), "candidate_set_id", errors)
    if not _nonempty_string(value.get("source_schema")):
        errors.append("scientific_candidate_source_schema_missing")
    if not _nonempty_string(value.get("source_sha256")):
        errors.append("scientific_candidate_source_sha256_missing")
    elif not _is_sha256(str(value["source_sha256"])):
        errors.append("scientific_candidate_source_sha256_invalid")
    findings = value.get("findings")
    if not isinstance(findings, list):
        errors.append("scientific_candidate_findings_not_list")
        findings = []
    candidate_ids: list[str] = []
    for index, row in enumerate(findings):
        label = f"scientific_candidate_finding[{index}]"
        if not isinstance(row, Mapping):
            errors.append(f"{label}_not_object")
            continue
        _validate_id(row.get("candidate_id"), f"{label}.candidate_id", errors)
        if isinstance(row.get("candidate_id"), str):
            candidate_ids.append(str(row["candidate_id"]))
        for field in _CANDIDATE_FIELDS:
            if not _nonempty_string(row.get(field)):
                errors.append(f"{label}.{field}_missing")
        for field in ("severity", "evidence_class", "verdict"):
            if not _nonempty_string(row.get(field)):
                errors.append(f"{label}.{field}_missing")
        mechanism_ids = row.get("mechanism_ids")
        if not isinstance(mechanism_ids, list) or not all(
            _nonempty_string(item) for item in mechanism_ids
        ):
            errors.append(f"{label}.mechanism_ids_invalid")
        concept_ids = row.get("concept_ids", [])
        if not isinstance(concept_ids, list) or not all(
            _nonempty_string(item) for item in concept_ids
        ):
            errors.append(f"{label}.concept_ids_invalid")
        alignment_fingerprint = row.get("alignment_fingerprint")
        alignment_context = row.get("alignment_context")
        if alignment_fingerprint is not None or alignment_context is not None:
            if not isinstance(alignment_context, Mapping):
                errors.append(f"{label}.alignment_context_invalid")
            if not isinstance(alignment_fingerprint, str) or not _is_sha256(
                alignment_fingerprint
            ):
                errors.append(f"{label}.alignment_fingerprint_invalid")
            elif isinstance(alignment_context, Mapping) and alignment_fingerprint != hashlib.sha256(
                canonical_json_bytes(alignment_context)
            ).hexdigest():
                errors.append(f"{label}.alignment_fingerprint_mismatch")
        anchors = row.get("source_anchors")
        if not isinstance(anchors, list) or not all(_nonempty_string(item) for item in anchors):
            errors.append(f"{label}.source_anchors_invalid")
    if len(candidate_ids) != len(set(candidate_ids)):
        errors.append("scientific_candidate_ids_not_unique")
    return {
        "schema_version": "audit_scientific_candidate_validation.v1",
        "accepted": not errors,
        "candidate_set_id": value.get("candidate_set_id"),
        "finding_count": len(findings),
        "errors": sorted(set(errors)),
    }


def project_blind_review_candidate(
    value: Mapping[str, Any], *, source_sha256: str | None = None
) -> dict[str, Any]:
    """Project a merged blind-review ledger into the scorer's stable input."""

    if value.get("schema_version") != BLIND_RESULT_SCHEMA:
        raise AuditContractError("scientific_candidate_source_not_blind_result")
    review_id = value.get("review_id")
    if not _nonempty_string(review_id):
        raise AuditContractError("scientific_candidate_blind_review_id_missing")
    findings = value.get("findings")
    if not isinstance(findings, list):
        raise AuditContractError("scientific_candidate_blind_findings_not_list")
    digest = source_sha256 or hashlib.sha256(canonical_json_bytes(value)).hexdigest()
    rows: list[dict[str, Any]] = []
    for item in findings:
        if not isinstance(item, Mapping):
            raise AuditContractError("scientific_candidate_blind_finding_not_object")
        try:
            row = {
                "candidate_id": str(item["finding_id"]),
                "title": str(item["title"]),
                "severity": str(item["severity"]),
                "evidence_class": str(item["evidence_class"]),
                "verdict": str(item["verdict"]),
                "family": str(item["family"]),
                "claimed_target": str(item["claimed_target"]),
                "computed_quantity": str(item["computed_quantity"]),
                "consequence": str(item["consequence"]),
                "discriminating_check": str(item["discriminating_check"]),
                "mechanism_ids": sorted(str(entry) for entry in item["mechanism_ids"]),
                "source_anchors": sorted(str(entry) for entry in item["source_anchors"]),
            }
        except (KeyError, TypeError) as exc:
            raise AuditContractError(f"scientific_candidate_blind_finding_invalid:{exc}") from exc
        rows.append(row)
    candidate = {
        "schema_version": CANDIDATE_SCHEMA,
        "candidate_set_id": f"blind-{review_id}",
        "source_schema": BLIND_RESULT_SCHEMA,
        "source_sha256": digest,
        "findings": sorted(rows, key=lambda row: row["candidate_id"]),
        "nonclaims": [
            "candidate_projection_is_not_scientific_validation",
            "source_only_findings_are_not_runtime_evidence",
        ],
    }
    validation = validate_scientific_candidate(candidate)
    if not validation["accepted"]:
        raise AuditContractError(
            "scientific_candidate_projection_invalid:" + ",".join(validation["errors"])
        )
    return candidate


def load_scientific_candidate(path: Path) -> dict[str, Any]:
    """Load either a candidate projection or a merged blind-review result."""

    resolved = path.expanduser().resolve(strict=True)
    value = _read_json(resolved, "scientific_candidate")
    if value.get("schema_version") == BLIND_RESULT_SCHEMA:
        return project_blind_review_candidate(value, source_sha256=sha256_file(resolved))
    validation = validate_scientific_candidate(value)
    if not validation["accepted"]:
        raise AuditContractError(
            "scientific_candidate_invalid:" + ",".join(validation["errors"])
        )
    return dict(value)


def score_scientific_candidate(
    *, reference: Mapping[str, Any], candidate: Mapping[str, Any]
) -> dict[str, Any]:
    """Score candidate findings using only explicit, frozen reference aliases."""

    reference_validation = validate_scientific_reference(reference)
    if not reference_validation["accepted"]:
        raise AuditContractError(
            "scientific_reference_invalid:" + ",".join(reference_validation["errors"])
        )
    candidate_validation = validate_scientific_candidate(candidate)
    if not candidate_validation["accepted"]:
        raise AuditContractError(
            "scientific_candidate_invalid:" + ",".join(candidate_validation["errors"])
        )

    candidate_texts = {
        str(row["candidate_id"]): _candidate_search_text(row)
        for row in candidate["findings"]
    }
    reference_rows: list[dict[str, Any]] = []
    candidate_hits: dict[str, list[str]] = defaultdict(list)
    minimum_candidate_concepts = int(reference["minimum_candidate_concepts"])
    for family in sorted(reference["families"], key=lambda row: row["reference_id"]):
        raw_concept_matches: list[dict[str, Any]] = []
        concepts_by_candidate: dict[str, set[str]] = defaultdict(set)
        matched_concept_ids: set[str] = set()
        candidate_ids: set[str] = set()
        required_ids = {
            str(concept["concept_id"])
            for concept in family["concepts"]
            if concept["required_for_exact"]
        }
        for concept in family["concepts"]:
            hits: list[dict[str, str]] = []
            for candidate_id, search_text in sorted(candidate_texts.items()):
                alias = _first_matching_alias(search_text, concept["aliases"])
                if alias is not None:
                    hits.append({"candidate_id": candidate_id, "alias": alias})
                    concepts_by_candidate[candidate_id].add(str(concept["concept_id"]))
            raw_concept_matches.append(
                {
                    "concept_id": concept["concept_id"],
                    "required_for_exact": concept["required_for_exact"],
                    "matches": hits,
                }
            )
        eligible_candidate_ids = {
            candidate_id
            for candidate_id, concept_ids in concepts_by_candidate.items()
            if len(concept_ids) >= minimum_candidate_concepts
        }
        concept_matches: list[dict[str, Any]] = []
        for concept in raw_concept_matches:
            matches = [
                match
                for match in concept["matches"]
                if match["candidate_id"] in eligible_candidate_ids
            ]
            if matches:
                matched_concept_ids.add(str(concept["concept_id"]))
                candidate_ids.update(match["candidate_id"] for match in matches)
            concept_matches.append({**concept, "matches": matches})
        for candidate_id in candidate_ids:
            candidate_hits[candidate_id].append(str(family["reference_id"]))
        missing_required = sorted(required_ids - matched_concept_ids)
        if not missing_required:
            status = "exact_or_substantively_equivalent"
        elif len(matched_concept_ids) >= family["minimum_partial_concepts"]:
            status = "partial"
        else:
            status = "missed"
        duplicate_groups = _duplicate_concept_signatures(concept_matches)
        reference_rows.append(
            {
                "reference_id": family["reference_id"],
                "title": family["title"],
                "critical": family["critical"],
                "status": status,
                "candidate_ids": sorted(candidate_ids),
                "minimum_candidate_concepts": minimum_candidate_concepts,
                "ineligible_one_concept_candidate_ids": sorted(
                    set(concepts_by_candidate) - eligible_candidate_ids
                ),
                "matched_concept_ids": sorted(matched_concept_ids),
                "missing_required_concept_ids": missing_required,
                "concept_matches": concept_matches,
                "duplicate_candidate_groups": duplicate_groups,
            }
        )

    ambiguity_errors: list[str] = []
    candidate_rows: list[dict[str, Any]] = []
    for finding in sorted(candidate["findings"], key=lambda row: row["candidate_id"]):
        candidate_id = str(finding["candidate_id"])
        reference_ids = sorted(set(candidate_hits.get(candidate_id, [])))
        shared_allowed = _overlap_allowed(
            reference_ids, reference.get("allowed_reference_overlaps", [])
        )
        if not shared_allowed:
            ambiguity_errors.append(
                f"ambiguous_candidate_mapping:{candidate_id}:{','.join(reference_ids)}"
            )
        candidate_rows.append(
            {
                "candidate_id": candidate_id,
                "reference_ids": reference_ids,
                "mapping_status": (
                    "unmatched_candidate"
                    if not reference_ids
                    else "ambiguous"
                    if not shared_allowed
                    else "mapped"
                ),
                "severity": finding["severity"],
                "evidence_class": finding["evidence_class"],
                "verdict": finding["verdict"],
            }
        )

    status_counts = {
        status: sum(1 for row in reference_rows if row["status"] == status)
        for status in sorted(_REFERENCE_STATUSES)
    }
    critical_misses = [
        row["reference_id"]
        for row in reference_rows
        if row["critical"] and row["status"] != "exact_or_substantively_equivalent"
    ]
    mapped_candidates = sum(1 for row in candidate_rows if row["mapping_status"] == "mapped")
    score = {
        "schema_version": SCORE_SCHEMA,
        "accepted": not ambiguity_errors,
        "reference_id": reference["reference_id"],
        "reference_classification": reference["classification"],
        "reference_sha256": hashlib.sha256(canonical_json_bytes(reference)).hexdigest(),
        "candidate_set_id": candidate["candidate_set_id"],
        "candidate_sha256": hashlib.sha256(canonical_json_bytes(candidate)).hexdigest(),
        "scoring_method": "explicit_normalized_alias_concept_matching_v2_morphology",
        "reference_rows": reference_rows,
        "candidate_rows": candidate_rows,
        "totals": {
            "reference_family_count": len(reference_rows),
            "candidate_finding_count": len(candidate_rows),
            **status_counts,
            "critical_not_exact_count": len(critical_misses),
            "mapped_candidate_count": mapped_candidates,
            "unmatched_candidate_count": sum(
                row["mapping_status"] == "unmatched_candidate"
                for row in candidate_rows
            ),
            "ambiguous_candidate_count": sum(
                row["mapping_status"] == "ambiguous" for row in candidate_rows
            ),
        },
        "critical_not_exact_reference_ids": critical_misses,
        "errors": ambiguity_errors,
        "interpretation_status": (
            "development_evidence_only"
            if reference["classification"] == "development"
            else "frozen_evaluation_mapping_requires_separate_scientific_adjudication"
        ),
        "promotion_status": "not_evaluated_by_mapping_scorer",
        "nonclaims": sorted(
            set(reference["nonclaims"])
            | {
                "alias_mapping_is_not_source_support_adjudication",
                "unmatched_candidate_is_not_a_false_positive_verdict",
                "mapping_counts_are_not_runtime_evidence",
                "one_reference_score_is_not_universal_capability_evidence",
            }
        ),
    }
    _validate_score_recomputation(score)
    return score


def score_scientific_files(
    *, reference_path: Path, candidate_path: Path, output_path: Path | None = None
) -> dict[str, Any]:
    """Load, score, and optionally persist a deterministic score artifact."""

    reference_file = reference_path.expanduser().resolve(strict=True)
    reference = _read_json(reference_file, "scientific_reference")
    candidate = load_scientific_candidate(candidate_path)
    score = score_scientific_candidate(reference=reference, candidate=candidate)
    score["reference_file_sha256"] = sha256_file(reference_file)
    if output_path is not None:
        output = output_path.expanduser().resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        payload = canonical_json_bytes(score)
        if output.exists() and output.read_bytes() != payload:
            raise FileExistsError("scientific_score_output_exists_with_different_content")
        output.write_bytes(payload)
        score["output_path"] = str(output)
        score["output_sha256"] = sha256_file(output)
    return score


def normalize_scientific_text(value: str) -> str:
    """Normalize matching text without applying paper- or language-specific rules."""

    lowered = value.casefold().replace("_", " ")
    tokens = re.findall(r"[a-z0-9]+", lowered)
    return " ".join(_normalize_token(token) for token in tokens if token)


def _candidate_search_text(row: Mapping[str, Any]) -> str:
    fields = [str(row[field]) for field in _CANDIDATE_FIELDS]
    fields.extend(str(value) for value in row.get("mechanism_ids", []))
    fields.extend(str(value) for value in row.get("concept_ids", []))
    return normalize_scientific_text(" ".join(fields))


def _first_matching_alias(search_text: str, aliases: Sequence[str]) -> str | None:
    search_tokens = search_text.split()
    for alias in aliases:
        alias_tokens = normalize_scientific_text(str(alias)).split()
        if alias_tokens and _contains_token_phrase(search_tokens, alias_tokens):
            return str(alias)
    return None


def _contains_token_phrase(tokens: Sequence[str], phrase: Sequence[str]) -> bool:
    width = len(phrase)
    return any(
        list(tokens[index : index + width]) == list(phrase)
        for index in range(len(tokens) - width + 1)
    )


def _normalize_token(token: str) -> str:
    """Apply conservative morphology normalization, not semantic synonymy."""

    if len(token) > 5 and token.endswith("ies"):
        return token[:-3] + "y"
    if len(token) > 5 and token.endswith(("sses", "shes", "ches", "xes", "zes")):
        return token[:-2]
    if len(token) > 4 and token.endswith("ing"):
        stem = token[:-3]
        if len(stem) > 2 and stem[-1] == stem[-2]:
            stem = stem[:-1]
        elif stem.endswith("at"):
            stem += "e"
        return stem
    if len(token) > 4 and token.endswith("ed"):
        stem = token[:-2]
        if stem.endswith(("at", "bl", "iz")):
            stem += "e"
        return stem
    if len(token) > 3 and token.endswith("s") and not token.endswith(("ss", "us", "is")):
        return token[:-1]
    return token


def _duplicate_concept_signatures(
    concept_matches: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    signatures: dict[str, set[str]] = defaultdict(set)
    for concept in concept_matches:
        for match in concept["matches"]:
            signatures[str(match["candidate_id"])].add(str(concept["concept_id"]))
    grouped: dict[tuple[str, ...], list[str]] = defaultdict(list)
    for candidate_id, concept_ids in signatures.items():
        grouped[tuple(sorted(concept_ids))].append(candidate_id)
    return [
        {"concept_ids": list(signature), "candidate_ids": sorted(candidate_ids)}
        for signature, candidate_ids in sorted(grouped.items())
        if signature and len(candidate_ids) > 1
    ]


def _overlap_allowed(
    reference_ids: Sequence[str], allowed_overlaps: Sequence[Sequence[str]]
) -> bool:
    if len(reference_ids) <= 1:
        return True
    observed = set(reference_ids)
    return any(observed <= set(group) for group in allowed_overlaps)


def _validate_score_recomputation(score: Mapping[str, Any]) -> None:
    rows = score["reference_rows"]
    totals = score["totals"]
    if totals["reference_family_count"] != len(rows):
        raise AuditContractError("scientific_score_reference_total_mismatch")
    for status in _REFERENCE_STATUSES:
        if totals[status] != sum(row["status"] == status for row in rows):
            raise AuditContractError(f"scientific_score_status_total_mismatch:{status}")
    candidates = score["candidate_rows"]
    if totals["candidate_finding_count"] != len(candidates):
        raise AuditContractError("scientific_score_candidate_total_mismatch")


def _validate_id(value: Any, label: str, errors: list[str]) -> None:
    if not isinstance(value, str) or _ID_RE.fullmatch(value) is None:
        errors.append(f"{label}_invalid")


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_sha256(value: str) -> bool:
    return len(value) == 64 and all(character in "0123456789abcdef" for character in value)


def _read_json(path: Path, label: str) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise AuditContractError(f"{label}_not_object")
    return value
