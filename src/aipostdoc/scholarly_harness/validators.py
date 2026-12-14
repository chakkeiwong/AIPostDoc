from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any

from .models import ValidationResult


ANTI_LOCAL_TESTS = (
    "removal",
    "swap",
    "entry",
    "exit",
    "promise",
    "distinct_contribution",
)

LEDGERS = (
    "reader_comprehension",
    "mathematical_integrity",
    "source_fidelity",
    "typography_and_rendering",
)

EQUATION_ROLE_FIELDS = (
    "why_needed_here",
    "section_obligation",
    "role_and_equality_status",
    "notation_and_assumptions",
    "source_or_derivation_boundary",
    "plain_language_meaning",
    "implication_or_limiting_case",
    "establishes",
    "does_not_establish",
    "next_connection",
    "code_alignment_or_no_run_boundary",
)

CONTENT_CLASSES = {
    "main_argument",
    "technical_support",
    "provenance_or_audit_support",
    "redundant_duplication_candidate",
}


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _string_list(value: Any) -> list[str] | None:
    if not isinstance(value, list) or any(not _nonempty(item) for item in value):
        return None
    return [str(item).strip() for item in value]


def _mapping(value: Any) -> Mapping[str, Any] | None:
    return value if isinstance(value, Mapping) else None


def validate_rendered_pages(pages: Any, *, allowed_pages: Iterable[int] | None = None) -> ValidationResult:
    errors: list[str] = []
    if not isinstance(pages, list) or not pages or any(not isinstance(page, int) or page < 1 for page in pages):
        errors.append("rendered_pages_inspected must be a non-empty list of positive integers")
        return ValidationResult(False, tuple(errors))
    if pages != sorted(set(pages)):
        errors.append("rendered_pages_inspected must be unique and ordered")
    if allowed_pages is not None:
        allowed = set(allowed_pages)
        outside = [page for page in pages if page not in allowed]
        if outside:
            errors.append("rendered pages outside the allowed scope: " + ", ".join(map(str, outside)))
    return ValidationResult(not errors, tuple(errors), details={"pages": pages})


def validate_diagnosis(
    payload: Mapping[str, Any],
    *,
    expected_node_id: str,
    expected_source_hash: str,
    expected_pdf_hash: str,
    allowed_pages: Iterable[int] | None = None,
) -> ValidationResult:
    errors: list[str] = []
    if payload.get("frontier_id") != expected_node_id:
        errors.append("diagnosis frontier_id does not match the active frontier")
    if payload.get("baseline_tex_hash") != expected_source_hash:
        errors.append("diagnosis baseline TeX hash is stale or wrong")
    if payload.get("baseline_pdf_hash") != expected_pdf_hash:
        errors.append("diagnosis baseline PDF hash is stale or wrong")
    page_result = validate_rendered_pages(payload.get("rendered_pages_inspected"), allowed_pages=allowed_pages)
    errors.extend(page_result.errors)
    anchors = payload.get("reader_failure_anchors")
    if not isinstance(anchors, list) or not anchors:
        errors.append("diagnosis requires at least one exact reader failure or no-change anchor")
    else:
        required = ("page", "node_id", "reader_question", "missing_bridge", "repair_type", "veto_risk")
        inspected = set(page_result.details.get("pages", []))
        for index, anchor in enumerate(anchors):
            row = _mapping(anchor)
            if row is None:
                errors.append(f"reader failure anchor {index} must be an object")
                continue
            if any(field not in row for field in required):
                errors.append(f"reader failure anchor {index} is incomplete")
                continue
            if row.get("node_id") != expected_node_id:
                errors.append(f"reader failure anchor {index} targets the wrong node")
            if row.get("page") not in inspected:
                errors.append(f"reader failure anchor {index} cites an uninspected page")
            for field in required[2:]:
                if not _nonempty(row.get(field)):
                    errors.append(f"reader failure anchor {index}.{field} must be non-empty")
    for field in ("parent_obligation", "why_next_section_becomes_necessary"):
        if not _nonempty(payload.get(field)):
            errors.append(f"diagnosis {field} must be non-empty")
    anchors_list = _string_list(payload.get("allowed_edit_anchors"))
    if anchors_list is None:
        errors.append("diagnosis allowed_edit_anchors must be a non-empty string list")
    if _string_list(payload.get("scientific_nonchanges")) is None:
        errors.append("diagnosis scientific_nonchanges must be a non-empty string list")
    return ValidationResult(not errors, tuple(errors), details={"allowed_edit_anchors": anchors_list or []})


def validate_anti_local_tests(payload: Any) -> ValidationResult:
    errors: list[str] = []
    rows = _mapping(payload)
    if rows is None:
        return ValidationResult(False, ("anti_local_test_verdicts must be an object",))
    for name in ANTI_LOCAL_TESTS:
        value = rows.get(name)
        if isinstance(value, Mapping):
            if not _nonempty(value.get("verdict")) or not _nonempty(value.get("evidence_anchor")):
                errors.append(f"anti-local test {name} needs a verdict and evidence anchor")
        elif not _nonempty(value):
            errors.append(f"anti-local test {name} must be non-empty")
    return ValidationResult(not errors, tuple(errors))


def validate_equation_role(payload: Mapping[str, Any]) -> ValidationResult:
    classification = payload.get("classification")
    if classification == "non_mechanism_display":
        if not _nonempty(payload.get("classification_reason")):
            return ValidationResult(False, ("non-mechanism display classification requires a reason",))
        return ValidationResult(True)
    if classification != "mechanism_bearing":
        return ValidationResult(False, ("equation classification must be mechanism_bearing or non_mechanism_display",))
    missing = [field for field in EQUATION_ROLE_FIELDS if not _nonempty(payload.get(field))]
    return ValidationResult(not missing, tuple(f"equation role field {field} must be non-empty" for field in missing))


def validate_content_disposition(payload: Mapping[str, Any]) -> ValidationResult:
    errors: list[str] = []
    classification = payload.get("classification")
    if classification not in CONTENT_CLASSES:
        errors.append("content disposition has an unsupported classification")
    if classification in {"technical_support", "provenance_or_audit_support", "redundant_duplication_candidate"}:
        if not _nonempty(payload.get("retained_location")):
            errors.append("layered or duplicate content requires a retained location")
        if not _nonempty(payload.get("preservation_hash")):
            errors.append("layered or duplicate content requires a preservation hash")
    if payload.get("removed") is True and not _nonempty(payload.get("lost_content_verdict")):
        errors.append("removed content requires an explicit lost-content verdict")
    return ValidationResult(not errors, tuple(errors))


def validate_readback(
    payload: Mapping[str, Any],
    *,
    expected_node_id: str,
    expected_source_hash: str,
    expected_pdf_hash: str,
    allowed_pages: Iterable[int] | None = None,
    expected_equation_ids: Iterable[str] | None = None,
) -> ValidationResult:
    errors: list[str] = []
    if payload.get("frontier_id") != expected_node_id:
        errors.append("readback frontier_id does not match the active frontier")
    if payload.get("candidate_tex_hash") != expected_source_hash:
        errors.append("readback candidate TeX hash is stale or wrong")
    if payload.get("candidate_pdf_hash") != expected_pdf_hash:
        errors.append("readback candidate PDF hash is stale or wrong")
    errors.extend(validate_rendered_pages(payload.get("rendered_pages_inspected"), allowed_pages=allowed_pages).errors)
    errors.extend(validate_anti_local_tests(payload.get("anti_local_test_verdicts")).errors)
    for field in ("parent_contribution_after", "reader_entry_after", "reader_exit_after", "remaining_failure", "next_question"):
        if not _nonempty(payload.get(field)):
            errors.append(f"readback {field} must be non-empty")
    ledgers = _mapping(payload.get("ledger_verdicts"))
    if ledgers is None:
        errors.append("readback ledger_verdicts must be an object")
    else:
        for ledger in LEDGERS:
            if not _nonempty(ledgers.get(ledger)):
                errors.append(f"readback ledger {ledger} must be non-empty")
    equation_rows = payload.get("equation_role_verdicts", [])
    expected_ids = set(expected_equation_ids or ())
    observed_ids: set[str] = set()
    if not isinstance(equation_rows, list):
        errors.append("equation_role_verdicts must be a list")
    else:
        for index, row in enumerate(equation_rows):
            mapping = _mapping(row)
            if mapping is None:
                errors.append(f"equation role verdict {index} must be an object")
                continue
            node_id = mapping.get("node_id")
            if expected_equation_ids is not None and not _nonempty(node_id):
                errors.append(f"equation role verdict {index} requires node_id")
            elif _nonempty(node_id):
                observed_ids.add(str(node_id))
            errors.extend(f"equation role verdict {index}: {error}" for error in validate_equation_role(mapping).errors)
    if expected_equation_ids is not None and observed_ids != expected_ids:
        errors.append(
            "equation role verdicts do not cover the active unit equations: "
            f"expected={sorted(expected_ids)} observed={sorted(observed_ids)}"
        )
    disposition_rows = payload.get("content_dispositions_after", [])
    if not isinstance(disposition_rows, list):
        errors.append("content_dispositions_after must be a list")
    else:
        for index, row in enumerate(disposition_rows):
            mapping = _mapping(row)
            if mapping is None:
                errors.append(f"content disposition {index} must be an object")
                continue
            errors.extend(f"content disposition {index}: {error}" for error in validate_content_disposition(mapping).errors)
    return ValidationResult(not errors, tuple(errors))


def validate_semantic_verification(
    payload: Mapping[str, Any],
    *,
    expected_node_id: str,
    expected_source_hash: str,
    expected_pdf_hash: str,
    expected_equation_ids: Iterable[str] | None = None,
) -> ValidationResult:
    errors: list[str] = []
    if payload.get("frontier_id") != expected_node_id:
        errors.append("verification frontier_id does not match the active frontier")
    if payload.get("candidate_tex_hash") != expected_source_hash or payload.get("candidate_pdf_hash") != expected_pdf_hash:
        errors.append("verification hashes do not bind the current candidate")
    if "author_self_assessment" in payload or "desired_verdict" in payload:
        errors.append("verification input leaks author self-assessment or desired verdict")
    verdict = payload.get("verdict")
    if verdict not in {"accepted", "rejected", "abstain"}:
        errors.append("verification verdict must be accepted, rejected, or abstain")
    findings = payload.get("findings")
    if not isinstance(findings, list):
        errors.append("verification findings must be a list")
    elif verdict != "accepted" and not findings:
        errors.append("rejection or abstention requires an exact finding")
    if verdict == "accepted":
        errors.extend(validate_anti_local_tests(payload.get("anti_local_test_verdicts")).errors)
        if not _nonempty(payload.get("parent_contribution_verdict")):
            errors.append("accepted verification requires a parent contribution verdict")
        equation_rows = payload.get("equation_role_verdicts", [])
        if not isinstance(equation_rows, list):
            errors.append("accepted verification equation_role_verdicts must be a list")
        else:
            observed = {
                str(row.get("node_id"))
                for row in equation_rows
                if isinstance(row, Mapping) and _nonempty(row.get("node_id"))
            }
            expected = set(expected_equation_ids or ())
            if expected_equation_ids is not None and observed != expected:
                errors.append(
                    "semantic verification does not cover the active unit equations: "
                    f"expected={sorted(expected)} observed={sorted(observed)}"
                )
            for index, row in enumerate(equation_rows):
                if not isinstance(row, Mapping):
                    errors.append(f"verified equation role {index} must be an object")
                    continue
                errors.extend(f"verified equation role {index}: {error}" for error in validate_equation_role(row).errors)
    accepted = not errors and verdict == "accepted"
    return ValidationResult(accepted, tuple(errors), details={"verdict": verdict, "hard_block": verdict != "accepted"})


def validate_changed_anchors(changed: Any, allowed: Iterable[str], *, allow_empty: bool = False) -> ValidationResult:
    if allow_empty and changed == []:
        return ValidationResult(True, details={"changed": []})
    changed_list = _string_list(changed)
    if changed_list is None:
        return ValidationResult(False, ("changed anchors must be a non-empty string list",))
    allowed_set = set(allowed)
    outside = [anchor for anchor in changed_list if anchor not in allowed_set]
    return ValidationResult(
        not outside,
        tuple("changed anchor outside the active frontier: " + anchor for anchor in outside),
        details={"changed": changed_list},
    )
