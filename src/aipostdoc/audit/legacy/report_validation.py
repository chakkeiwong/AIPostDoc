from __future__ import annotations

from typing import Any


from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION,
    AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION,
    AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION,
    AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    PROTECTED_ACTION_IDS,
    REPORT_PROCESS_HISTORY_CHAPTER_IDS,
    REPORT_REQUIRED_CHAPTER_IDS,
    REPORT_REQUIRED_PROCESS_HISTORY_THEMES,
    REPORT_REQUIRED_TOOL_DESIGN_THEMES,
    REPORT_TOOL_DESIGN_CHAPTER_IDS,
    SAFE_LOCAL_ACTION_IDS,
)


def _validate_no_run_certificate_row(record: dict[str, Any], index: int, errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if record.get("schema_version") != AUDIT_REPLICATE_NO_RUN_CERTIFICATE_SCHEMA_VERSION:
        errors.append(f"no_run_certificate_bad_schema_version:{index}")
    if record.get("paper_id") != BGS_PAPER_ID:
        errors.append(f"no_run_certificate_paper_id_must_be_BGS:{index}")
    if record.get("certificate_status") != "local_no_run_fallback_only":
        errors.append(f"no_run_certificate_status_must_be_local_no_run_fallback_only:{index}")

    candidate_id = record.get("candidate_id")
    if not isinstance(candidate_id, str) or not candidate_id:
        errors.append(f"no_run_certificate_missing_candidate_id:{index}")

    target = record.get("target_considered")
    if not isinstance(target, dict):
        errors.append(f"no_run_certificate_missing_target_considered:{index}")
        target = {}
    if not isinstance(target.get("title"), str) or not target.get("title"):
        errors.append(f"no_run_certificate_missing_target_title:{index}")

    blocking_action = record.get("blocking_protected_action")
    if not isinstance(blocking_action, str) or not blocking_action:
        errors.append(f"no_run_certificate_missing_blocking_action:{index}")
    elif blocking_action not in PROTECTED_ACTION_IDS:
        errors.append(f"no_run_certificate_unknown_blocking_action:{blocking_action}")
    elif blocking_action in SAFE_LOCAL_ACTION_IDS:
        errors.append(f"no_run_certificate_blocking_action_must_be_protected:{blocking_action}")

    if not isinstance(record.get("blocking_reason"), str) or not record.get("blocking_reason"):
        errors.append(f"no_run_certificate_missing_blocking_reason:{index}")
    if not isinstance(record.get("best_local_reconstruction_possible"), str) or not record.get(
        "best_local_reconstruction_possible"
    ):
        errors.append(f"no_run_certificate_missing_best_local_reconstruction:{index}")
    if not isinstance(record.get("evidence_or_authorization_that_would_unblock"), str) or not record.get(
        "evidence_or_authorization_that_would_unblock"
    ):
        errors.append(f"no_run_certificate_missing_unblocker:{index}")
    if record.get("verdict_class") != "candidate_requires_no_run_certificate":
        errors.append(f"no_run_certificate_verdict_class_must_be_candidate_requires_no_run_certificate:{index}")

    route_statuses = record.get("route_statuses")
    if not isinstance(route_statuses, dict):
        errors.append(f"no_run_certificate_route_statuses_must_be_object:{index}")
        route_statuses = {}
    for field in [
        "public_source_route_status",
        "code_data_route_status",
        "foundation_route_status",
        "runtime_route_status",
    ]:
        if not isinstance(route_statuses.get(field), str) or not route_statuses.get(field):
            errors.append(f"no_run_certificate_missing_route_status:{index}:{field}")

    allowed = record.get("allowed_conclusions")
    if not isinstance(allowed, list) or "local-only fallback record preserves what would be needed next" not in allowed:
        errors.append(f"no_run_certificate_missing_local_fallback_allowed_conclusion:{index}")
    forbidden = record.get("forbidden_conclusions")
    if not isinstance(forbidden, list):
        errors.append(f"no_run_certificate_forbidden_conclusions_must_be_list:{index}")
        forbidden = []
    for conclusion in ("fresh_pilot_launched", "public_retrieval_completed", "runtime_completed", "exact_replication_established"):
        if conclusion not in forbidden:
            errors.append(f"no_run_certificate_missing_forbidden_conclusion:{index}:{conclusion}")

    nonclaims = record.get("nonclaims")
    _validate_nonclaims(nonclaims, f"no_run_certificate.{candidate_id}.nonclaims", errors)
    if isinstance(nonclaims, list):
        for nonclaim in (
            "not_fresh_pilot_launched",
            "not_public_retrieval_completed",
            "not_runtime_completed",
            "not_exact_pilot_replication",
        ):
            if nonclaim not in nonclaims:
                errors.append(f"no_run_certificate_missing_nonclaim:{index}:{nonclaim}")



def _validate_report_blueprint(payload: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION:
        errors.append("report_blueprint_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("report_blueprint_paper_id_must_be_BGS")
    if payload.get("blueprint_status") != "local_report_contract_not_generated_report":
        errors.append("report_blueprint_status_must_be_local_report_contract_not_generated_report")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "report_blueprint.nonclaim_boundary", errors)

    audience = payload.get("audience")
    if not isinstance(audience, list):
        errors.append("report_blueprint_audience_must_be_list")
        audience = []
    for reader in ("first_year_PhD_student", "senior_PI", "skeptical_committee_reader"):
        if reader not in audience:
            errors.append(f"report_blueprint_missing_audience:{reader}")

    chapters = payload.get("reader_facing_chapters")
    if not isinstance(chapters, list):
        errors.append("report_blueprint_reader_facing_chapters_must_be_list")
        chapters = []
    architecture = payload.get("chapter_architecture")
    if not isinstance(architecture, dict):
        errors.append("report_blueprint_missing_chapter_architecture")
        architecture = {}
    if architecture.get("architecture_status") != "short_themed_process_history_then_tool_design":
        errors.append("report_blueprint_architecture_status_mismatch")
    ordered_groups = architecture.get("ordered_groups")
    if ordered_groups != ["process_history", "tool_design"]:
        errors.append("report_blueprint_ordered_groups_must_be_process_history_then_tool_design")
    process_history_themes = architecture.get("process_history_theme_sequence")
    if process_history_themes != list(REPORT_REQUIRED_PROCESS_HISTORY_THEMES):
        errors.append("report_blueprint_process_history_theme_sequence_mismatch")
    tool_design_themes = architecture.get("tool_design_theme_sequence")
    if tool_design_themes != list(REPORT_REQUIRED_TOOL_DESIGN_THEMES):
        errors.append("report_blueprint_tool_design_theme_sequence_mismatch")
    for field in ("process_history_rule", "tool_design_rule", "anti_padding_rule"):
        if not isinstance(architecture.get(field), str) or not architecture.get(field):
            errors.append(f"report_blueprint_missing_architecture_field:{field}")

    required_chapters = list(REPORT_REQUIRED_CHAPTER_IDS)
    by_id = {
        chapter.get("chapter_id"): chapter
        for chapter in chapters
        if isinstance(chapter, dict) and isinstance(chapter.get("chapter_id"), str)
    }
    for chapter_id in required_chapters:
        chapter = by_id.get(chapter_id)
        if chapter is None:
            errors.append(f"report_blueprint_missing_chapter:{chapter_id}")
            continue
        _validate_report_chapter(chapter, chapter_id, errors)
    for chapter_id in by_id:
        if chapter_id not in required_chapters:
            errors.append(f"report_blueprint_unknown_chapter:{chapter_id}")
    chapter_groups = [
        chapter.get("chapter_group")
        for chapter in chapters
        if isinstance(chapter, dict) and chapter.get("chapter_id") in required_chapters
    ]
    if chapter_groups != ["process_history"] * len(REPORT_PROCESS_HISTORY_CHAPTER_IDS) + [
        "tool_design"
    ] * len(REPORT_TOOL_DESIGN_CHAPTER_IDS):
        errors.append("report_blueprint_chapter_groups_must_be_ordered_process_history_then_tool_design")

    status_sections = payload.get("required_status_sections")
    if not isinstance(status_sections, list):
        errors.append("report_blueprint_required_status_sections_must_be_list")
        status_sections = []
    for section in [
        "code_package_status",
        "runtime_or_no_run_status",
        "figure_table_status",
        "appendix_lane_status",
        "best_reconstruction_status",
        "nonclaim_status",
    ]:
        if section not in status_sections:
            errors.append(f"report_blueprint_missing_status_section:{section}")

    rule = payload.get("anti_governance_substitution_rule")
    if not isinstance(rule, dict):
        errors.append("report_blueprint_missing_anti_governance_substitution_rule")
        rule = {}
    if rule.get("governance_files_are_not_report_content") is not True:
        errors.append("report_blueprint_governance_files_must_not_be_report_content")
    forbidden = rule.get("forbidden_substitutes")
    if not isinstance(forbidden, list):
        errors.append("report_blueprint_forbidden_substitutes_must_be_list")
        forbidden = []
    for substitute in ("validation_json_only", "artifact_count_only", "file_path_table_only"):
        if substitute not in forbidden:
            errors.append(f"report_blueprint_missing_forbidden_substitute:{substitute}")
    required_prose = rule.get("required_reader_prose")
    if not isinstance(required_prose, list):
        errors.append("report_blueprint_required_reader_prose_must_be_list")
        required_prose = []
    for prose in ("explain_original_claim_before_critique", "state_best_available_reconstruction_not_only_nonclaim"):
        if prose not in required_prose:
            errors.append(f"report_blueprint_missing_required_reader_prose:{prose}")

    evidence_objects = payload.get("required_evidence_objects")
    if not isinstance(evidence_objects, list):
        errors.append("report_blueprint_required_evidence_objects_must_be_list")
        evidence_objects = []
    for evidence in [
        "candidate_no_run_certificates.jsonl",
        "same_object_bridges.jsonl",
        "blocker_certificates.jsonl",
        "best_reconstruction_verdicts.jsonl",
        "report_gate.json",
    ]:
        if evidence not in evidence_objects:
            errors.append(f"report_blueprint_missing_required_evidence_object:{evidence}")
    if "foundation_contract.json" not in evidence_objects:
        errors.append("report_blueprint_missing_required_evidence_object:foundation_contract.json")

    code_requirements = payload.get("code_and_package_evidence_requirements")
    if not isinstance(code_requirements, list):
        errors.append("report_blueprint_code_requirements_must_be_list")
        code_requirements = []
    for requirement in [
        "current_best_code_artifact_paths",
        "parameter_observable_data_mapping",
        "runtime_or_no_run_certificate",
        "cross_implementation_alignment_status",
        "same_object_bridge_status",
    ]:
        if requirement not in code_requirements:
            errors.append(f"report_blueprint_missing_code_requirement:{requirement}")

    boundary = payload.get("final_verdict_boundary")
    if not isinstance(boundary, dict):
        errors.append("report_blueprint_missing_final_verdict_boundary")
        boundary = {}
    verdict_classes = boundary.get("allowed_verdict_classes")
    if not isinstance(verdict_classes, list):
        errors.append("report_blueprint_allowed_verdict_classes_must_be_list")
        verdict_classes = []
    for verdict in ("exact_replication", "best_available_reconstruction", "true_blocked_with_certificate"):
        if verdict not in verdict_classes:
            errors.append(f"report_blueprint_missing_allowed_verdict_class:{verdict}")
    forbidden_verdicts = boundary.get("forbidden_verdicts_without_extra_evidence")
    if not isinstance(forbidden_verdicts, list):
        errors.append("report_blueprint_forbidden_verdicts_must_be_list")
        forbidden_verdicts = []
    for verdict in ("final_BGS_truth", "product_readiness", "publication_or_committee_acceptance"):
        if verdict not in forbidden_verdicts:
            errors.append(f"report_blueprint_missing_forbidden_verdict:{verdict}")



def _validate_report_chapter(chapter: dict[str, Any], chapter_id: str, errors: list[str]) -> None:
    expected_group = "process_history" if chapter_id in REPORT_PROCESS_HISTORY_CHAPTER_IDS else "tool_design"
    if not isinstance(chapter.get("title"), str) or not chapter.get("title"):
        errors.append(f"report_blueprint_chapter_missing_title:{chapter_id}")
    if chapter.get("chapter_group") != expected_group:
        errors.append(f"report_blueprint_chapter_bad_group:{chapter_id}:{chapter.get('chapter_group')}")
    if not isinstance(chapter.get("theme"), str) or not chapter.get("theme"):
        errors.append(f"report_blueprint_chapter_missing_theme:{chapter_id}")
    if not isinstance(chapter.get("reader_question"), str) or not chapter.get("reader_question"):
        errors.append(f"report_blueprint_chapter_missing_reader_question:{chapter_id}")
    if chapter.get("must_be_reader_facing") is not True:
        errors.append(f"report_blueprint_chapter_must_be_reader_facing:{chapter_id}")
    if chapter.get("governance_artifacts_allowed_as_evidence_only") is not True:
        errors.append(f"report_blueprint_chapter_governance_must_be_evidence_only:{chapter_id}")
    evidence = chapter.get("required_evidence_objects")
    if not isinstance(evidence, list) or not evidence:
        errors.append(f"report_blueprint_chapter_missing_evidence_objects:{chapter_id}")
    requirements = chapter.get("minimum_content_requirements")
    if not isinstance(requirements, list):
        errors.append(f"report_blueprint_chapter_minimum_requirements_must_be_list:{chapter_id}")
        requirements = []
    for requirement in (
        "plain_language_motivation",
        "short_themed_chapter",
        "source_or_code_evidence_cited",
        "lesson_or_design_requirement",
        "nonclaim_boundary_preserved",
    ):
        if requirement not in requirements:
            errors.append(f"report_blueprint_chapter_missing_requirement:{chapter_id}:{requirement}")



def _validate_report_readiness(payload: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION:
        errors.append("report_readiness_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("report_readiness_paper_id_must_be_BGS")
    if payload.get("readiness_status") != "local_gap_surface_not_generated_report":
        errors.append("report_readiness_status_must_be_local_gap_surface_not_generated_report")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "report_readiness.nonclaim_boundary", errors)

    chapter_statuses = payload.get("chapter_statuses")
    if not isinstance(chapter_statuses, list):
        errors.append("report_readiness_chapter_statuses_must_be_list")
        chapter_statuses = []
    required_chapters = list(REPORT_REQUIRED_CHAPTER_IDS)
    by_id = {
        row.get("chapter_id"): row
        for row in chapter_statuses
        if isinstance(row, dict) and isinstance(row.get("chapter_id"), str)
    }
    for chapter_id in required_chapters:
        row = by_id.get(chapter_id)
        if row is None:
            errors.append(f"report_readiness_missing_chapter_status:{chapter_id}")
            continue
        _validate_report_readiness_row(row, chapter_id, errors)

    summary = payload.get("summary")
    if not isinstance(summary, dict):
        errors.append("report_readiness_missing_summary")
        summary = {}
    if summary.get("generated_final_report") is not False:
        errors.append("report_readiness_generated_final_report_must_be_false")
    if summary.get("reader_prose_populated_chapter_count") != 0:
        errors.append("report_readiness_reader_prose_count_must_be_zero_for_local_gap_surface")

    if not isinstance(payload.get("next_report_writing_action"), str) or not payload.get("next_report_writing_action"):
        errors.append("report_readiness_missing_next_report_writing_action")
    forbidden = payload.get("forbidden_conclusions")
    if not isinstance(forbidden, list):
        errors.append("report_readiness_forbidden_conclusions_must_be_list")
        forbidden = []
    for conclusion in ("final_report_generated", "committee_submission_ready", "product_readiness"):
        if conclusion not in forbidden:
            errors.append(f"report_readiness_missing_forbidden_conclusion:{conclusion}")



def _validate_report_readiness_row(row: dict[str, Any], chapter_id: str, errors: list[str]) -> None:
    statuses = row.get("required_evidence_statuses")
    if not isinstance(statuses, list) or not statuses:
        errors.append(f"report_readiness_chapter_missing_evidence_statuses:{chapter_id}")
    else:
        for status in statuses:
            if not isinstance(status, dict):
                errors.append(f"report_readiness_chapter_evidence_status_not_object:{chapter_id}")
                continue
            if not isinstance(status.get("evidence_object"), str) or not status.get("evidence_object"):
                errors.append(f"report_readiness_chapter_evidence_status_missing_object:{chapter_id}")
            if not isinstance(status.get("present"), bool):
                errors.append(f"report_readiness_chapter_evidence_status_missing_present_bool:{chapter_id}")
    if row.get("reader_prose_present") is not False:
        errors.append(f"report_readiness_chapter_reader_prose_present_must_be_false:{chapter_id}")
    if row.get("reader_prose_artifact") is not None:
        errors.append(f"report_readiness_chapter_reader_prose_artifact_must_be_null:{chapter_id}")
    if row.get("chapter_status") == "reader_prose_populated":
        errors.append(f"report_readiness_chapter_must_not_claim_reader_prose_populated:{chapter_id}")
    if row.get("chapter_status") not in {"evidence_backed_contract", "contract_missing_evidence"}:
        errors.append(f"report_readiness_chapter_bad_status:{chapter_id}:{row.get('chapter_status')}")
    if row.get("forbidden_claim") != "chapter is not reader-facing prose yet":
        errors.append(f"report_readiness_chapter_missing_reader_prose_forbidden_claim:{chapter_id}")



def _validate_report_draft_scaffold(text: str, errors: list[str]) -> None:
    if not text:
        errors.append("report_draft_scaffold_missing")
        return
    required_phrases = [
        "DRAFT SCAFFOLD ONLY",
        "not a final report",
        "not committee-submission-ready",
        "Chapter architecture: short themed process-history chapters first, then tool-design chapters.",
        "Required process-history theme sequence:",
        "Required tool-design theme sequence:",
        "runtime_rungs_and_same_object_bridges",
        "Process-history chapters must read like a story",
        "Tool-design chapters must translate the process-history lessons",
        "Same-object bridge obligation:",
        "Anti-padding rule:",
        "Chapter group: process_history",
        "Chapter group: tool_design",
        "Writing obligation:",
        "PLACEHOLDER ONLY - reader-facing prose not yet written",
        "Evidence checklist:",
        "TODO: Replace this placeholder",
        "This scaffold may guide writing",
    ]
    for phrase in required_phrases:
        if phrase not in text:
            errors.append(f"report_draft_scaffold_missing_phrase:{phrase}")
    forbidden_phrases = [
        "FINAL REPORT COMPLETE",
        "committee-submission-ready report",
        "product-ready audit-replicate",
        "final scientific truth established",
    ]
    for phrase in forbidden_phrases:
        if phrase in text:
            errors.append(f"report_draft_scaffold_forbidden_phrase:{phrase}")
    for nonclaim in BGS_REQUIRED_NONCLAIMS:
        if f"`{nonclaim}`" not in text:
            errors.append(f"report_draft_scaffold_missing_nonclaim:{nonclaim}")
    for chapter_id in REPORT_REQUIRED_CHAPTER_IDS:
        if f"Chapter id: {chapter_id}" not in text:
            errors.append(f"report_draft_scaffold_missing_chapter:{chapter_id}")



def _validate_tool_design_traceability(payload: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION:
        errors.append("tool_traceability_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("tool_traceability_paper_id_must_be_BGS")
    if payload.get("traceability_status") != "local_design_traceability_not_product_readiness":
        errors.append("tool_traceability_status_must_be_local_design_traceability_not_product_readiness")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "tool_traceability.nonclaim_boundary", errors)

    source = payload.get("source_design_artifact")
    if not isinstance(source, str) or "bgs_replication_bumpy_ride_monograph_v15.tex" not in source:
        errors.append("tool_traceability_source_must_reference_v15_tex")
    if not isinstance(payload.get("purpose"), str) or "V15" not in payload.get("purpose", ""):
        errors.append("tool_traceability_purpose_must_reference_v15")

    status_vocabulary = payload.get("status_vocabulary")
    if not isinstance(status_vocabulary, list):
        errors.append("tool_traceability_status_vocabulary_must_be_list")
        status_vocabulary = []
    for status in (
        "implemented_local_surface",
        "partial_local_surface",
        "blocked_pending_authorization",
        "planned_future_surface",
    ):
        if status not in status_vocabulary:
            errors.append(f"tool_traceability_missing_status_vocabulary:{status}")

    rows = payload.get("requirements")
    if not isinstance(rows, list):
        errors.append("tool_traceability_requirements_must_be_list")
        rows = []
    if len(rows) < 14:
        errors.append("tool_traceability_requirement_count_too_low")

    seen_ids: set[str] = set()
    represented_chapters: set[str] = set()
    represented_statuses: set[str] = set()
    for index, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            errors.append(f"tool_traceability_row_not_object:{index}")
            continue
        _validate_tool_traceability_row(row, index, status_vocabulary, errors)
        requirement_id = row.get("requirement_id")
        if isinstance(requirement_id, str):
            if requirement_id in seen_ids:
                errors.append(f"tool_traceability_duplicate_requirement_id:{requirement_id}")
            seen_ids.add(requirement_id)
        chapter = row.get("source_chapter_id")
        if isinstance(chapter, str):
            represented_chapters.add(chapter)
        status = row.get("implementation_status")
        if isinstance(status, str):
            represented_statuses.add(status)

    for chapter_id in REPORT_TOOL_DESIGN_CHAPTER_IDS:
        if chapter_id not in represented_chapters:
            errors.append(f"tool_traceability_missing_tool_design_chapter:{chapter_id}")
    for status in (
        "implemented_local_surface",
        "partial_local_surface",
        "blocked_pending_authorization",
        "planned_future_surface",
    ):
        if status not in represented_statuses:
            errors.append(f"tool_traceability_missing_status_row:{status}")

    summary = payload.get("summary")
    if not isinstance(summary, dict):
        errors.append("tool_traceability_missing_summary")
        summary = {}
    if summary.get("requirement_count") != len(rows):
        errors.append("tool_traceability_summary_requirement_count_mismatch")
    if summary.get("tool_design_chapter_count") != len(REPORT_TOOL_DESIGN_CHAPTER_IDS):
        errors.append("tool_traceability_summary_tool_chapter_count_mismatch")
    if summary.get("all_tool_design_chapters_represented") is not True:
        errors.append("tool_traceability_summary_must_state_all_tool_chapters_represented")

    forbidden = payload.get("forbidden_conclusions")
    if not isinstance(forbidden, list):
        errors.append("tool_traceability_forbidden_conclusions_must_be_list")
        forbidden = []
    for conclusion in ("product_readiness", "fresh_pilot_launched", "universal_paper_replication", "final_scientific_truth"):
        if conclusion not in forbidden:
            errors.append(f"tool_traceability_missing_forbidden_conclusion:{conclusion}")
    if not isinstance(payload.get("next_frontier"), str) or not payload.get("next_frontier"):
        errors.append("tool_traceability_missing_next_frontier")



def _validate_tool_traceability_row(
    row: dict[str, Any],
    index: int,
    status_vocabulary: list[Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    requirement_id = row.get("requirement_id")
    if not isinstance(requirement_id, str) or not requirement_id:
        errors.append(f"tool_traceability_missing_requirement_id:{index}")
        requirement_id = f"row_{index}"
    chapter = row.get("source_chapter_id")
    if chapter not in REPORT_TOOL_DESIGN_CHAPTER_IDS:
        errors.append(f"tool_traceability_bad_source_chapter:{requirement_id}:{chapter}")
    if not isinstance(row.get("requirement_statement"), str) or not row.get("requirement_statement"):
        errors.append(f"tool_traceability_missing_requirement_statement:{requirement_id}")
    status = row.get("implementation_status")
    if status not in status_vocabulary:
        errors.append(f"tool_traceability_bad_status:{requirement_id}:{status}")
    for field in ("implementation_surfaces", "cli_surfaces", "validator_or_test_surfaces"):
        value = row.get(field)
        if not isinstance(value, list) or not value:
            errors.append(f"tool_traceability_missing_or_empty_{field}:{requirement_id}")
        else:
            for item in value:
                if not isinstance(item, str) or not item:
                    errors.append(f"tool_traceability_bad_{field}_item:{requirement_id}")
    if not isinstance(row.get("evidence_boundary"), str) or not row.get("evidence_boundary"):
        errors.append(f"tool_traceability_missing_evidence_boundary:{requirement_id}")
    if not isinstance(row.get("next_action"), str) or not row.get("next_action"):
        errors.append(f"tool_traceability_missing_next_action:{requirement_id}")
    _validate_nonclaims(row.get("nonclaims"), f"tool_traceability.{requirement_id}.nonclaims", errors)



def _validate_tool_design_traceability_markdown(text: str, errors: list[str]) -> None:
    if not text:
        errors.append("tool_traceability_markdown_missing")
        return
    required_phrases = [
        "Tool-Design Requirement Traceability Matrix",
        "LOCAL DESIGN TRACEABILITY ONLY",
        "Implementation status:",
        "Evidence boundary:",
        "Next action:",
        "not_product_readiness",
        "not_fresh_pilot_launched",
    ]
    for phrase in required_phrases:
        if phrase not in text:
            errors.append(f"tool_traceability_markdown_missing_phrase:{phrase}")
    for chapter_id in REPORT_TOOL_DESIGN_CHAPTER_IDS:
        if chapter_id not in text:
            errors.append(f"tool_traceability_markdown_missing_tool_chapter:{chapter_id}")
    for requirement_id in ("TD01", "TD06", "TD10", "TD14", "TD15"):
        if requirement_id not in text:
            errors.append(f"tool_traceability_markdown_missing_requirement:{requirement_id}")
    forbidden_phrases = [
        "PRODUCT READY",
        "fresh pilot launched",
        "final scientific truth established",
    ]
    for phrase in forbidden_phrases:
        if phrase in text:
            errors.append(f"tool_traceability_markdown_forbidden_phrase:{phrase}")



def _validate_implementation_manual(payload: dict[str, Any], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if payload.get("schema_version") != AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION:
        errors.append("implementation_manual_bad_schema_version")
    if payload.get("paper_id") != BGS_PAPER_ID:
        errors.append("implementation_manual_paper_id_must_be_BGS")
    if payload.get("manual_status") != "local_controller_surface_manual_not_product_readiness":
        errors.append("implementation_manual_status_must_be_local_manual_not_product_readiness")
    _validate_nonclaims(payload.get("nonclaim_boundary"), "implementation_manual.nonclaim_boundary", errors)

    source = payload.get("source_design_artifact")
    if not isinstance(source, str) or "bgs_replication_bumpy_ride_monograph_v18.tex" not in source:
        errors.append("implementation_manual_source_must_reference_v18_tex")
    if not isinstance(payload.get("purpose"), str) or "command surface" not in payload.get("purpose", ""):
        errors.append("implementation_manual_purpose_must_reference_command_surface")

    status_vocabulary = payload.get("status_vocabulary")
    if not isinstance(status_vocabulary, list):
        errors.append("implementation_manual_status_vocabulary_must_be_list")
        status_vocabulary = []
    required_statuses = (
        "implemented_local_surface",
        "partial_local_surface",
        "blocked_pending_authorization",
        "planned_future_surface",
    )
    for status in required_statuses:
        if status not in status_vocabulary:
            errors.append(f"implementation_manual_missing_status_vocabulary:{status}")

    commands = payload.get("commands")
    if not isinstance(commands, list):
        errors.append("implementation_manual_commands_must_be_list")
        commands = []
    if len(commands) < 20:
        errors.append("implementation_manual_command_count_too_low")

    seen_commands: set[str] = set()
    represented_statuses: set[str] = set()
    for index, row in enumerate(commands, start=1):
        if not isinstance(row, dict):
            errors.append(f"implementation_manual_command_row_not_object:{index}")
            continue
        _validate_implementation_manual_command_row(row, index, status_vocabulary, errors)
        command = row.get("command")
        if isinstance(command, str):
            command = command.replace("dynaremcp audit-replicate ", "aipostdoc audit-replicate ", 1)
            if command in seen_commands:
                errors.append(f"implementation_manual_duplicate_command:{command}")
            seen_commands.add(command)
        status = row.get("implementation_status")
        if isinstance(status, str):
            represented_statuses.add(status)

    required_commands = (
        "aipostdoc audit-replicate init",
        "aipostdoc audit-replicate validate",
        "aipostdoc audit-replicate status",
        "aipostdoc audit-replicate resume",
        "aipostdoc audit-replicate implementation-manual",
        "aipostdoc audit-replicate tool-traceability",
        "aipostdoc audit-replicate foundation-contract",
        "aipostdoc audit-replicate foundation-workbench",
        "aipostdoc audit-replicate candidate-family-registry",
        "aipostdoc audit-replicate same-object-bridge",
    )
    for command in required_commands:
        if command not in seen_commands:
            errors.append(f"implementation_manual_missing_command:{command}")
    if "implemented_local_surface" not in represented_statuses:
        errors.append("implementation_manual_missing_implemented_command_row")

    status_counts = payload.get("status_counts")
    if not isinstance(status_counts, dict):
        errors.append("implementation_manual_status_counts_must_be_object")
        status_counts = {}
    for status in required_statuses:
        value = status_counts.get(status, 0)
        if not isinstance(value, int):
            errors.append(f"implementation_manual_status_count_must_be_int:{status}")
    implemented_count = sum(1 for row in commands if isinstance(row, dict) and row.get("implementation_status") == "implemented_local_surface")
    if status_counts.get("implemented_local_surface") != implemented_count:
        errors.append("implementation_manual_status_count_implemented_mismatch")

    protected_actions = payload.get("protected_actions")
    if not isinstance(protected_actions, list):
        errors.append("implementation_manual_protected_actions_must_be_list")
        protected_actions = []
    for action in (
        "bounded_public_retrieval",
        "run_pydsge_runtime",
        "run_dynare_runtime",
        "run_broad_mcmc",
        "edit_source_yaml",
        "external_disclosure",
        "publication_or_committee_submission",
        "final_scientific_truth_claim",
        "product_readiness_claim",
    ):
        if action not in protected_actions:
            errors.append(f"implementation_manual_missing_protected_action:{action}")

    gap_map = payload.get("gap_map")
    if not isinstance(gap_map, dict):
        errors.append("implementation_manual_gap_map_must_be_object")
        gap_map = {}
    for status in required_statuses:
        if not isinstance(gap_map.get(status), str) or not gap_map.get(status):
            errors.append(f"implementation_manual_missing_gap_map:{status}")

    forbidden = payload.get("forbidden_conclusions")
    if not isinstance(forbidden, list):
        errors.append("implementation_manual_forbidden_conclusions_must_be_list")
        forbidden = []
    for conclusion in (
        "product_readiness",
        "universal_paper_replication",
        "public_retrieval_completed",
        "runtime_executed",
        "automatic_derivation_completed",
        "fresh_pilot_launched",
        "final_scientific_truth",
    ):
        if conclusion not in forbidden:
            errors.append(f"implementation_manual_missing_forbidden_conclusion:{conclusion}")
    if not isinstance(payload.get("next_frontier"), str) or not payload.get("next_frontier"):
        errors.append("implementation_manual_missing_next_frontier")



def _validate_implementation_manual_command_row(
    row: dict[str, Any],
    index: int,
    status_vocabulary: list[Any],
    errors: list[str],
) -> None:
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    command = row.get("command")
    if not isinstance(command, str) or not command.startswith(("aipostdoc audit-replicate ", "dynaremcp audit-replicate ")):
        errors.append(f"implementation_manual_command_missing_or_bad:{index}")
        command = f"row_{index}"
    status = row.get("implementation_status")
    if status not in status_vocabulary:
        errors.append(f"implementation_manual_bad_command_status:{command}:{status}")
    for field in ("artifacts", "validator_surfaces"):
        value = row.get(field)
        if not isinstance(value, list) or not value:
            errors.append(f"implementation_manual_missing_or_empty_{field}:{command}")
        else:
            for item in value:
                if not isinstance(item, str) or not item:
                    errors.append(f"implementation_manual_bad_{field}_item:{command}")
    for field in ("allowed_claim", "forbidden_claim"):
        value = row.get(field)
        if not isinstance(value, str) or not value:
            errors.append(f"implementation_manual_missing_{field}:{command}")
    allowed_claim = row.get("allowed_claim", "")
    if isinstance(allowed_claim, str):
        lowered = allowed_claim.lower()
        for phrase in ("product readiness", "final scientific truth", "runtime executed", "public retrieval completed"):
            if phrase in lowered:
                errors.append(f"implementation_manual_allowed_claim_overclaim:{command}:{phrase}")
    forbidden_claim = row.get("forbidden_claim", "")
    if isinstance(forbidden_claim, str) and forbidden_claim.lower() in {"none", "n/a", "not applicable"}:
        errors.append(f"implementation_manual_forbidden_claim_too_weak:{command}")
    _validate_nonclaims(row.get("nonclaim_boundary"), f"implementation_manual.{command}.nonclaim_boundary", errors)



def _validate_implementation_manual_markdown(text: str, errors: list[str]) -> None:
    text = text.replace("dynaremcp audit-replicate ", "aipostdoc audit-replicate ")
    if not text:
        errors.append("implementation_manual_markdown_missing")
        return
    required_phrases = [
        "Audit-Replicate Compact Implementation Manual",
        "LOCAL CONTROLLER SURFACE MANUAL ONLY",
        "not_product_readiness",
        "not_universal_paper_replication",
        "not_final_BGS_truth",
        "aipostdoc audit-replicate implementation-manual",
        "Implementation status:",
        "Allowed claim:",
        "Forbidden claim:",
        "Protected Actions",
        "Gap Map",
        "planned_future_surface",
    ]
    for phrase in required_phrases:
        if phrase not in text:
            errors.append(f"implementation_manual_markdown_missing_phrase:{phrase}")
    for nonclaim in BGS_REQUIRED_NONCLAIMS:
        if f"`{nonclaim}`" not in text:
            errors.append(f"implementation_manual_markdown_missing_nonclaim:{nonclaim}")
    forbidden_phrases = [
        "PRODUCT READY",
        "UNIVERSAL PAPER REPLICATION COMPLETE",
        "PUBLIC RETRIEVAL COMPLETED",
        "RUNTIME EXECUTED",
        "AUTOMATIC DERIVATION COMPLETED",
        "FRESH PILOT LAUNCHED",
        "FINAL SCIENTIFIC TRUTH ESTABLISHED",
    ]
    for phrase in forbidden_phrases:
        if phrase in text:
            errors.append(f"implementation_manual_markdown_forbidden_phrase:{phrase}")



def _validate_authorization_records(records: list[dict[str, Any]], errors: list[str]) -> None:
    from aipostdoc.audit.legacy.scientific_artifacts import _authorization_record_rows
    from aipostdoc.audit.legacy.validation import _validate_nonclaims
    if not records:
        errors.append("authorization_records_missing")
        return
    canonical_builtin = _authorization_record_rows()[0]
    if records[0] != canonical_builtin:
        errors.append("authorization_record_builtin_exact_mismatch")
    if len(records) != 1:
        errors.append(f"authorization_records_run_authored_grants_forbidden:{len(records)}")
    seen_ids: set[str] = set()
    for index, record in enumerate(records, start=1):
        if record.get("schema_version") != AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION:
            errors.append(f"authorization_record_bad_schema_version:{index}")
        authorization_id = record.get("authorization_id")
        if not isinstance(authorization_id, str) or not authorization_id:
            errors.append(f"authorization_record_missing_authorization_id:{index}")
        elif authorization_id in seen_ids:
            errors.append(f"authorization_record_duplicate_authorization_id:{authorization_id}")
        else:
            seen_ids.add(authorization_id)

        authorized_action_id = record.get("authorized_action_id")
        authorized_scope = record.get("authorized_scope")
        if index > 1:
            if authorization_id == canonical_builtin["authorization_id"]:
                errors.append(
                    f"authorization_record_reserved_builtin_authorization_id:{index}"
                )
            if authorized_action_id == canonical_builtin["authorized_action_id"]:
                errors.append(
                    f"authorization_record_reserved_builtin_authorized_action_id:{index}"
                )
            if record.get("authorization_type") == canonical_builtin["authorization_type"]:
                errors.append(
                    f"authorization_record_reserved_builtin_authorization_type:{index}"
                )
            if not isinstance(record.get("authorization_type"), str) or not record.get(
                "authorization_type"
            ):
                errors.append(f"authorization_record_missing_authorization_type:{index}")
        if not isinstance(authorized_action_id, str) or not authorized_action_id:
            errors.append(f"authorization_record_missing_authorized_action_id:{index}")
        elif authorized_action_id not in PROTECTED_ACTION_IDS and authorized_action_id != "safe_local_control_actions":
            errors.append(f"authorization_record_unknown_authorized_action_id:{authorized_action_id}")
        if not isinstance(authorized_scope, list) or not authorized_scope:
            errors.append(f"authorization_record_missing_authorized_scope:{index}")
            authorized_scope = []
        for action_id in authorized_scope:
            if action_id not in PROTECTED_ACTION_IDS:
                errors.append(f"authorization_record_unknown_scope_action:{authorization_id}:{action_id}")
        if authorized_action_id == "safe_local_control_actions":
            if authorization_id != "local_control_actions_builtin":
                errors.append("authorization_record_builtin_id_mismatch")
            if authorized_scope != list(SAFE_LOCAL_ACTION_IDS):
                errors.append("authorization_record_builtin_scope_mismatch")
            if record.get("authorization_type") != "built_in_local_control_only":
                errors.append("authorization_record_builtin_type_mismatch")
            if record.get("status") != "active":
                errors.append("authorization_record_builtin_status_mismatch")
        if not isinstance(record.get("provenance"), str) or not record.get("provenance"):
            errors.append(f"authorization_record_missing_provenance:{index}")
        if not isinstance(record.get("expires_or_budget"), str) or not record.get("expires_or_budget"):
            errors.append(f"authorization_record_missing_expires_or_budget:{index}")
        if record.get("status") not in {"active", "expired", "revoked"}:
            errors.append(f"authorization_record_bad_status:{index}:{record.get('status')}")
        _validate_nonclaims(record.get("nonclaim_boundary"), f"authorization_record.{authorization_id}.nonclaim_boundary", errors)



__all__ = (
    "_validate_no_run_certificate_row",
    "_validate_report_blueprint",
    "_validate_report_chapter",
    "_validate_report_readiness",
    "_validate_report_readiness_row",
    "_validate_report_draft_scaffold",
    "_validate_tool_design_traceability",
    "_validate_tool_traceability_row",
    "_validate_tool_design_traceability_markdown",
    "_validate_implementation_manual",
    "_validate_implementation_manual_command_row",
    "_validate_implementation_manual_markdown",
    "_validate_authorization_records",
)
