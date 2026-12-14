from __future__ import annotations

from conftest import PROJECT_ROOT


FIXTURE_DIR = PROJECT_ROOT / "docs" / "AIpostdoc" / "document_substance" / "fixtures"


def _validate_fixture(name: str) -> dict[str, object]:
    from aipostdoc.document_substance import validate_document_substance_fixture_file

    return validate_document_substance_fixture_file(FIXTURE_DIR / name)


def _error_text(payload: dict[str, object]) -> str:
    return "\n".join(str(error) for error in payload["errors"])  # type: ignore[index]


def test_thin_chapter_slice_is_blocked() -> None:
    payload = _validate_fixture("thin_chapter_slice.json")

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "thin chapter slice" in errors
    assert "heading coverage cannot substitute" in errors


def test_design_outline_substance_gap_is_blocked() -> None:
    payload = _validate_fixture("design_outline_substance_gap.json")

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "missing required chapter elements" in errors
    assert "matrix/checklist coverage cannot certify chapter substance" in errors


def test_case_study_label_substitution_is_blocked() -> None:
    payload = _validate_fixture("case_study_label_substitution.json")

    assert payload["status"] == "blocked"
    errors = _error_text(payload)
    assert "incomplete case-to-design translation" in errors
    assert "design_mechanism" in errors


def test_verbosity_as_substance_is_blocked() -> None:
    payload = _validate_fixture("verbosity_as_substance.json")

    assert payload["status"] == "blocked"
    assert "verbosity as substance" in _error_text(payload)


def test_review_target_acceptance_transfer_is_blocked() -> None:
    payload = _validate_fixture("review_target_acceptance_transfer.json")

    assert payload["status"] == "blocked"
    assert "review-target acceptance cannot transfer to pdf_rewrite_permission" in _error_text(payload)


def test_rewrite_before_gates_is_blocked() -> None:
    payload = _validate_fixture("rewrite_before_gates.json")

    assert payload["status"] == "blocked"
    assert "rewrite before gates" in _error_text(payload)


def test_policy_only_theater_is_blocked() -> None:
    payload = _validate_fixture("policy_only_theater.json")

    assert payload["status"] == "blocked"
    assert "policy-only theater" in _error_text(payload)


def test_weak_reader_facing_synthesis_is_blocked() -> None:
    payload = _validate_fixture("weak_reader_facing_synthesis.json")

    assert payload["status"] == "blocked"
    assert "has_reader_facing_synthesis" in _error_text(payload)


def test_positive_substantive_chapter_slice_passes() -> None:
    payload = _validate_fixture("positive_substantive_chapter_slice.json")

    assert payload["status"] == "accepted", payload["errors"]
    assert payload["accepted"] is True
    assert payload["summary"]["fixture_id"] == "positive_substantive_chapter_slice"  # type: ignore[index]


def test_rewrite_readiness_decision_does_not_authorize_rewrite() -> None:
    report = (
        PROJECT_ROOT
        / "docs"
        / "AIpostdoc"
        / "reports"
        / "industrial_design_rewrite_readiness_decision_2026-05-21.md"
    ).read_text(encoding="utf-8")

    assert "`rewrite_eligible_for_separate_decision_kernel_plan`" in report
    assert "This is not permission to rewrite" in report
    assert "Any future PDF rewrite must start with a new Decision Kernel plan" in report
