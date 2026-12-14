from aipostdoc.scholarly_harness.validators import (
    ANTI_LOCAL_TESTS,
    EQUATION_ROLE_FIELDS,
    validate_content_disposition,
    validate_diagnosis,
    validate_equation_role,
    validate_readback,
    validate_semantic_verification,
)


def _diagnosis() -> dict[str, object]:
    return {
        "frontier_id": "section-001",
        "baseline_tex_hash": "tex0",
        "baseline_pdf_hash": "pdf0",
        "rendered_pages_inspected": [1, 2],
        "reader_failure_anchors": [{
            "page": 1,
            "node_id": "section-001",
            "reader_question": "Why now?",
            "missing_bridge": "The prior limitation is absent.",
            "repair_type": "TeX prose",
            "veto_risk": "source drift",
        }],
        "parent_obligation": "Establish the observed pattern.",
        "why_next_section_becomes_necessary": "The mechanism remains unresolved.",
        "allowed_edit_anchors": ["section-001"],
        "scientific_nonchanges": ["Do not change the source result."],
    }


def _equation_role() -> dict[str, str]:
    return {"classification": "mechanism_bearing", **{field: f"value for {field}" for field in EQUATION_ROLE_FIELDS}}


def _anti_local() -> dict[str, str]:
    return {name: f"supported {name} verdict" for name in ANTI_LOCAL_TESTS}


def _readback() -> dict[str, object]:
    return {
        "frontier_id": "section-001",
        "candidate_tex_hash": "tex1",
        "candidate_pdf_hash": "pdf1",
        "rendered_pages_inspected": [1, 2],
        "anti_local_test_verdicts": _anti_local(),
        "parent_contribution_after": "The section supplies the pattern needed by Part I.",
        "reader_entry_after": "The reader knows the aggregate puzzle.",
        "reader_exit_after": "The reader can state the industrial sign pattern.",
        "remaining_failure": "The mechanism is unresolved.",
        "next_question": "Which mechanism produces the signs?",
        "ledger_verdicts": {
            "reader_comprehension": "candidate pass",
            "mathematical_integrity": "preserved not rederived",
            "source_fidelity": "preserved",
            "typography_and_rendering": "pages inspected",
        },
        "equation_role_verdicts": [_equation_role()],
        "content_dispositions_after": [{"classification": "main_argument"}],
    }


def test_complete_diagnosis_passes() -> None:
    result = validate_diagnosis(
        _diagnosis(),
        expected_node_id="section-001",
        expected_source_hash="tex0",
        expected_pdf_hash="pdf0",
    )
    assert result.accepted, result.errors


def test_diagnosis_without_rendered_anchor_blocks() -> None:
    payload = _diagnosis()
    payload["reader_failure_anchors"] = []
    assert not validate_diagnosis(
        payload,
        expected_node_id="section-001",
        expected_source_hash="tex0",
        expected_pdf_hash="pdf0",
    ).accepted


def test_readback_requires_all_six_tests() -> None:
    payload = _readback()
    del payload["anti_local_test_verdicts"]["promise"]  # type: ignore[index]
    result = validate_readback(
        payload,
        expected_node_id="section-001",
        expected_source_hash="tex1",
        expected_pdf_hash="pdf1",
    )
    assert not result.accepted
    assert any("promise" in error for error in result.errors)


def test_mechanism_equation_requires_reader_need() -> None:
    payload = _equation_role()
    payload["why_needed_here"] = ""
    result = validate_equation_role(payload)
    assert not result.accepted


def test_technical_content_move_requires_preservation() -> None:
    result = validate_content_disposition({"classification": "technical_support", "retained_location": "Appendix A"})
    assert not result.accepted


def test_author_self_verification_is_not_hidden_in_payload() -> None:
    payload = {
        "frontier_id": "section-001",
        "candidate_tex_hash": "tex1",
        "candidate_pdf_hash": "pdf1",
        "verdict": "accepted",
        "findings": [],
        "anti_local_test_verdicts": _anti_local(),
        "parent_contribution_verdict": "verified",
        "equation_role_verdicts": [],
        "author_self_assessment": "excellent",
    }
    result = validate_semantic_verification(
        payload,
        expected_node_id="section-001",
        expected_source_hash="tex1",
        expected_pdf_hash="pdf1",
    )
    assert not result.accepted
