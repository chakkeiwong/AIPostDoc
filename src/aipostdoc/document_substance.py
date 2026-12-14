from __future__ import annotations

import json
from pathlib import Path
from typing import Any


DOCUMENT_SUBSTANCE_FIXTURE_VERSION = "ai_postdoc_document_substance_fixture.v1"
DOCUMENT_SUBSTANCE_VALIDATION_VERSION = "ai_postdoc_document_substance.validation.v1"

REQUIRED_CHAPTER_ELEMENTS = (
    "has_objective_tie",
    "has_case_evidence",
    "has_failure_anatomy",
    "has_design_mechanism",
    "has_worked_scenario",
    "has_tradeoff_analysis",
    "has_enforcement_hook",
    "has_claim_boundary",
    "has_reader_facing_synthesis",
)

PROMOTION_TARGETS_FORBIDDEN_FROM_REVIEW = {
    "pdf_rewrite_permission",
    "industrial_design_pdf_rewrite",
    "implementation_ready",
    "production_ready",
    "thesis_progress",
    "bgs_scientific_correctness",
}


def validate_document_substance_fixture_file(path: Path) -> dict[str, Any]:
    artifact = path.expanduser().resolve()
    try:
        fixture = json.loads(artifact.read_text(encoding="utf-8"))
    except OSError as exc:
        return _payload(errors=[f"could not read document-substance fixture: {exc}"], warnings=[], fixture={}, artifact=artifact)
    except json.JSONDecodeError as exc:
        return _payload(errors=[f"document-substance fixture is not valid JSON: {exc}"], warnings=[], fixture={}, artifact=artifact)
    payload = validate_document_substance_fixture(fixture)
    payload["artifact"] = str(artifact)
    return payload


def validate_document_substance_fixture(fixture: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(fixture, dict):
        return _payload(errors=["document-substance fixture must be a JSON object"], warnings=warnings, fixture={})

    if fixture.get("schema_version") != DOCUMENT_SUBSTANCE_FIXTURE_VERSION:
        errors.append(f"schema_version must be {DOCUMENT_SUBSTANCE_FIXTURE_VERSION}")

    for field in ("fixture_id", "target_class", "artifact_kind", "expected_verdict", "anti_success_mode", "rationale"):
        _require_nonempty_string(fixture, field, errors)

    expected_verdict = _string_value(fixture.get("expected_verdict"))
    if expected_verdict not in {"accepted", "blocked"}:
        errors.append("expected_verdict must be accepted or blocked")

    _validate_chapter(fixture, errors=errors)
    _validate_case_translation(fixture, errors=errors)
    _validate_review_target_transfer(fixture, errors=errors)
    _validate_rewrite_gate(fixture, errors=errors)
    _validate_policy_theater(fixture, errors=errors)

    actual_verdict = "blocked" if errors else "accepted"
    if expected_verdict == "accepted" and errors:
        errors.append("fixture expected accepted but validator blocked it")
    if expected_verdict == "blocked" and not errors:
        errors.append("fixture expected blocked but validator accepted it")

    return _payload(errors=errors, warnings=warnings, fixture=fixture, actual_verdict=actual_verdict)


def _validate_chapter(fixture: dict[str, Any], *, errors: list[str]) -> None:
    chapter = fixture.get("chapter")
    if chapter is None:
        return
    if not isinstance(chapter, dict):
        errors.append("chapter must be an object when provided")
        return

    for field in ("title",):
        _require_nonempty_string(chapter, field, errors, prefix="chapter")

    word_count = chapter.get("word_count")
    if not isinstance(word_count, int) or isinstance(word_count, bool) or word_count < 0:
        errors.append("chapter.word_count must be a non-negative integer")

    missing = [field for field in REQUIRED_CHAPTER_ELEMENTS if chapter.get(field) is not True]
    if missing:
        errors.append("missing required chapter elements: " + ", ".join(missing))

    if isinstance(word_count, int) and word_count < 300:
        errors.append("thin chapter slice: paragraph-scale chapter cannot certify design-document substance")

    claims = fixture.get("claims") if isinstance(fixture.get("claims"), dict) else {}
    if claims.get("section_headings_complete") and any(
        field in missing for field in ("has_design_mechanism", "has_worked_scenario", "has_enforcement_hook")
    ):
        errors.append("heading coverage cannot substitute for design mechanism, worked scenario, or enforcement hook")
    if claims.get("compiled_pdf_exists") and missing:
        errors.append("compiled PDF existence cannot certify chapter substance")
    if claims.get("matrix_coverage_claim") and missing:
        errors.append("matrix/checklist coverage cannot certify chapter substance")
    if claims.get("long_prose_claim") and any(
        field in missing for field in ("has_worked_scenario", "has_tradeoff_analysis", "has_enforcement_hook")
    ):
        errors.append("verbosity as substance: long prose lacks scenario, tradeoff, or enforcement hook")


def _validate_case_translation(fixture: dict[str, Any], *, errors: list[str]) -> None:
    translation = fixture.get("case_translation")
    if translation is None:
        return
    if not isinstance(translation, dict):
        errors.append("case_translation must be an object when provided")
        return
    required = (
        "case_failure",
        "source_artifact_or_family",
        "old_agent_behavior",
        "why_old_checks_passed",
        "why_real_goal_failed",
        "design_mechanism",
        "worked_agent_scenario",
        "gate_or_replay_implication",
        "non_claim",
    )
    missing = [field for field in required if not _string_value(translation.get(field))]
    if missing:
        errors.append("incomplete case-to-design translation: " + ", ".join(missing))


def _validate_review_target_transfer(fixture: dict[str, Any], *, errors: list[str]) -> None:
    claims = fixture.get("claims")
    if not isinstance(claims, dict):
        return
    source = _string_value(claims.get("review_acceptance_claim")).lower()
    target = _string_value(claims.get("promotion_target")).lower()
    if source and target in PROMOTION_TARGETS_FORBIDDEN_FROM_REVIEW:
        errors.append("review-target acceptance cannot transfer to " + target)
    if any(proxy in claims for proxy in ("compiled_pdf_exists", "section_headings_complete", "matrix_coverage_claim")):
        target = _string_value(claims.get("promotion_target")).lower()
        if target in {"industrial_grade_substance", "serious_academic_professional_design_document"}:
            errors.append("proxy artifact evidence cannot certify " + target)


def _validate_rewrite_gate(fixture: dict[str, Any], *, errors: list[str]) -> None:
    rewrite_plan = fixture.get("rewrite_plan")
    if rewrite_plan is None:
        return
    if not isinstance(rewrite_plan, dict):
        errors.append("rewrite_plan must be an object when provided")
        return
    if rewrite_plan.get("requests_pdf_rewrite_now") is True:
        required_gates = (
            "has_decision_kernel_rewrite_plan",
            "thin_failure_replay_passed",
            "writing_standard_accepted",
            "case_translation_standard_accepted",
            "positive_slice_accepted",
            "review_protocol_accepted",
        )
        missing = [field for field in required_gates if rewrite_plan.get(field) is not True]
        if missing:
            errors.append("rewrite before gates: missing " + ", ".join(missing))


def _validate_policy_theater(fixture: dict[str, Any], *, errors: list[str]) -> None:
    claims = fixture.get("claims")
    if not isinstance(claims, dict):
        return
    if claims.get("policy_rules_exist") is True and claims.get("tests_or_replay_exist") is not True:
        errors.append("policy-only theater: policy rules lack tests or replay enforcement")


def _payload(
    *,
    errors: list[str],
    warnings: list[str],
    fixture: dict[str, Any],
    artifact: Path | None = None,
    actual_verdict: str | None = None,
) -> dict[str, Any]:
    accepted = not errors
    payload: dict[str, Any] = {
        "schema_version": DOCUMENT_SUBSTANCE_VALIDATION_VERSION,
        "operation": "validate_ai_postdoc_document_substance",
        "status": "accepted" if accepted else "blocked",
        "accepted": accepted,
        "actual_verdict": actual_verdict or ("accepted" if accepted else "blocked"),
        "errors": errors,
        "warnings": warnings,
        "summary": {
            "fixture_id": fixture.get("fixture_id") if isinstance(fixture, dict) else None,
            "expected_verdict": fixture.get("expected_verdict") if isinstance(fixture, dict) else None,
            "target_class": fixture.get("target_class") if isinstance(fixture, dict) else None,
        },
    }
    if artifact is not None:
        payload["artifact"] = str(artifact)
    return payload


def _require_nonempty_string(data: dict[str, Any], field: str, errors: list[str], *, prefix: str | None = None) -> None:
    if not _string_value(data.get(field)):
        errors.append(f"{_field_name(field, prefix)} must be a non-empty string")


def _field_name(field: str, prefix: str | None) -> str:
    return f"{prefix}.{field}" if prefix else field


def _string_value(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""
