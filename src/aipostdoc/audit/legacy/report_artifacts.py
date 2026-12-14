from __future__ import annotations

from pathlib import Path
from typing import Any


from aipostdoc.audit.legacy.constants import (
    AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION,
    AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION,
    AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION,
    BGS_BACKTEST_STATUS,
    BGS_GATES,
    BGS_PAPER_ID,
    BGS_REQUIRED_NONCLAIMS,
    FOUNDATION_WORKBENCH_FILES,
    REPORT_REQUIRED_PROCESS_HISTORY_THEMES,
    REPORT_REQUIRED_TOOL_DESIGN_THEMES,
    REPORT_TOOL_DESIGN_CHAPTER_IDS,
)


def _human_report_blueprint_payload() -> dict[str, Any]:
    return {
        "schema_version": AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "blueprint_status": "local_report_contract_not_generated_report",
        "source_design_artifacts": [
            "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447.pdf",
            "bgs_replication_bumpy_ride_monograph_v10",
            "phase32_no_run_certificate_generator",
            "phase47_foundation_contract",
        ],
        "audience": [
            "first_year_PhD_student",
            "senior_PI",
            "skeptical_committee_reader",
            "future_tool_developer",
        ],
        "chapter_architecture": {
            "architecture_status": "short_themed_process_history_then_tool_design",
            "ordered_groups": [
                "process_history",
                "tool_design",
            ],
            "process_history_theme_sequence": list(REPORT_REQUIRED_PROCESS_HISTORY_THEMES),
            "tool_design_theme_sequence": list(REPORT_REQUIRED_TOOL_DESIGN_THEMES),
            "process_history_rule": (
                "Use short chapters, each organized around one failure mode or turning point "
                "from the BGS replication process."
            ),
            "tool_design_rule": (
                "After the process history, translate those lessons into concrete controller "
                "requirements for a future one-command audit-replicate tool."
            ),
            "anti_padding_rule": (
                "Raw artifact inventories, long file-name tables, governance ledgers, and "
                "appendix page filling are sidecar evidence, not report substance."
            ),
        },
        "reader_facing_chapters": [
            _report_chapter(
                "chapter_01_why_bgs_became_the_test_case",
                "Why BGS Became The Test Case",
                "Why this paper became the stress test for an automatic audit-replicate tool",
                ["run_manifest.json", "source_witnesses.jsonl", "evidence_contract.md"],
                group="process_history",
                theme="research problem, replication stakes, and why ordinary quick-turnaround behavior failed",
            ),
            _report_chapter(
                "chapter_02_the_short_run_failure",
                "The Short-Run Failure",
                "How repeated small local steps failed to behave like a junior PI research block",
                ["phase_ledger.md", "controller_state.json", "close_record.md"],
                group="process_history",
                theme="early stopping, tiny artifacts, and loss of endpoint pressure",
            ),
            _report_chapter(
                "chapter_03_foundation_first_turning_point",
                "The Foundation-First Turning Point",
                "How baseline derivations changed the project from guesswork to forensic reconstruction",
                ["source_witnesses.jsonl", "foundation/", "foundation_contract.json", "inventories/"],
                group="process_history",
                theme="foundation-first reconstruction, source-led derivations, and notation discipline",
            ),
            _report_chapter(
                "chapter_04_candidate_tree_and_bold_conjecture",
                "Candidate Trees And Bold Conjectures",
                "How ambiguity became a finite candidate tree instead of a reason to stop",
                ["hypothesis_nodes.jsonl", "object_surfaces.jsonl", "best_reconstruction_verdicts.jsonl"],
                group="process_history",
                theme="hypothesis nodes, source-backed branching, bold conjectures, and falsifiers",
            ),
            _report_chapter(
                "chapter_05_code_forensics_and_execution_routes",
                "Code Forensics And Execution Routes",
                "How pydsge, Dynare, package-local variants, and no-run certificates became evidence",
                ["code/", "runtime_rungs.jsonl", "same_object_bridges.jsonl", "candidate_no_run_certificates.jsonl"],
                group="process_history",
                theme="code forensics, runtime boundaries, same-object bridge discipline, package-local repairs, and executable evidence",
            ),
            _report_chapter(
                "chapter_06_validation_lanes_and_appendix_i_l",
                "Validation Lanes And Appendix I-L",
                "How synthetic tests, cross-implementation checks, figures, tables, and appendices were triaged",
                ["validation_rungs.jsonl", "figures_tables/", "appendix_lanes/"],
                group="process_history",
                theme="validation lanes, Appendix I-L reconstruction, OBC boundary, and best-possible closure",
            ),
            _report_chapter(
                "chapter_07_reader_repair_and_final_verdict_pressure",
                "Reader Repair And Final Verdict Pressure",
                "How the report had to be rewritten for human readers rather than artifact insiders",
                ["report_gate.json", "best_reconstruction_verdicts.jsonl", "blocker_certificates.jsonl"],
                group="process_history",
                theme="human-readable verdicts, nonclaims, figures, derivation decompression, and committee pressure",
            ),
            _report_chapter(
                "chapter_08_intake_scope_and_corpus_tool_design",
                "Tool Design: Intake, Scope, And Corpus",
                "What the future tool must do when it first meets a paper and a corpus",
                ["run_manifest.json", "source_witnesses.jsonl", "evidence_contract.md"],
                group="tool_design",
                theme="scope gate, durable corpus, public-source capture, and source authority boundaries",
            ),
            _report_chapter(
                "chapter_09_foundation_and_derivation_tool_design",
                "Tool Design: Foundation And Derivation",
                "How the tool should force foundation-first derivation instead of artifact synthesis",
                ["foundation/", "foundation_contract.json", "inventories/", "phase_templates.json"],
                group="tool_design",
                theme="foundation gate, source-led copying, notation harmonization, and derivation obligations",
            ),
            _report_chapter(
                "chapter_10_candidate_tree_and_repair_loop_tool_design",
                "Tool Design: Candidate Trees And Repair Loops",
                "How the tool should expand ambiguity into reviewed candidate nodes and repair loops",
                ["hypothesis_nodes.jsonl", "repair_loop_policy.json", "controller_state_machine.json"],
                group="tool_design",
                theme="candidate ranking, repair loops, protected actions, and no premature scientific collapse",
            ),
            _report_chapter(
                "chapter_11_runtime_validation_and_no_run_tool_design",
                "Tool Design: Runtime, Validation, And No-Run Certificates",
                "How the tool should handle code execution, same-object bridges, validation ladders, and legitimate no-run outcomes",
                ["runtime_rungs.jsonl", "same_object_bridges.jsonl", "validation_rungs.jsonl", "candidate_no_run_certificates.jsonl"],
                group="tool_design",
                theme="bounded runtime, same-object bridge records, synthetic validation, cross-implementation comparison, and blocker certificates",
            ),
            _report_chapter(
                "chapter_12_final_report_and_reviewer_tool_design",
                "Tool Design: Final Reports And Reviewers",
                "How the tool should produce a final human report and keep claims scientifically honest",
                ["human_report_blueprint.json", "human_report_readiness.json", "report_gate.json", "reviews/"],
                group="tool_design",
                theme="reader-facing report generation, review gates, final verdict classes, and nonclaim boundaries",
            ),
            _report_chapter(
                "chapter_13_roadmap_from_bgs_to_one_command_tool",
                "From BGS To A One-Command Tool",
                "What remains before one command can audit and replicate another paper",
                ["pilot_screening_package.json", "protected_actions.json", "authorization_records.jsonl"],
                group="tool_design",
                theme="fresh-pilot launch, product-readiness gaps, permissions, and milestones",
            ),
        ],
        "required_status_sections": [
            "source_corpus_status",
            "foundation_derivation_status",
            "candidate_tree_status",
            "code_package_status",
            "runtime_or_no_run_status",
            "synthetic_validation_status",
            "figure_table_status",
            "appendix_lane_status",
            "best_reconstruction_status",
            "true_blocker_status",
            "nonclaim_status",
        ],
        "anti_governance_substitution_rule": {
            "governance_files_are_not_report_content": True,
            "forbidden_substitutes": [
                "phase_ledger_only",
                "validation_json_only",
                "artifact_count_only",
                "file_path_table_only",
                "review_verdict_only",
            ],
            "required_reader_prose": [
                "explain_original_claim_before_critique",
                "explain_derivation_or_code_route_in_plain_language",
                "state_best_available_reconstruction_not_only_nonclaim",
                "state_remaining_discrepancy_and_falsifier",
            ],
        },
        "required_evidence_objects": [
            "source_witnesses.jsonl",
            "object_surfaces.jsonl",
            "hypothesis_nodes.jsonl",
            "runtime_rungs.jsonl",
            "same_object_bridges.jsonl",
            "foundation_contract.json",
            "candidate_no_run_certificates.jsonl",
            "validation_rungs.jsonl",
            "blocker_certificates.jsonl",
            "best_reconstruction_verdicts.jsonl",
            "report_gate.json",
        ],
        "code_and_package_evidence_requirements": [
            "current_best_code_artifact_paths",
            "parameter_observable_data_mapping",
            "runtime_or_no_run_certificate",
            "cross_implementation_alignment_status",
            "same_object_bridge_status",
            "source_code_edit_boundary",
        ],
        "final_verdict_boundary": {
            "allowed_verdict_classes": [
                "exact_replication",
                "partial_replication",
                "best_available_reconstruction",
                "true_blocked_with_certificate",
            ],
            "current_bgs_seed_verdict": BGS_BACKTEST_STATUS,
            "forbidden_verdicts_without_extra_evidence": [
                "final_BGS_truth",
                "universal_replication_capability",
                "product_readiness",
                "publication_or_committee_acceptance",
            ],
        },
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _report_chapter(
    chapter_id: str,
    title: str,
    reader_question: str,
    evidence_objects: list[str],
    *,
    group: str,
    theme: str,
) -> dict[str, Any]:
    return {
        "chapter_id": chapter_id,
        "title": title,
        "chapter_group": group,
        "theme": theme,
        "reader_question": reader_question,
        "required_evidence_objects": evidence_objects,
        "must_be_reader_facing": True,
        "governance_artifacts_allowed_as_evidence_only": True,
        "minimum_content_requirements": [
            "plain_language_motivation",
            "short_themed_chapter",
            "source_or_code_evidence_cited",
            "lesson_or_design_requirement",
            "scientific_status_explained",
            "nonclaim_boundary_preserved",
        ],
    }



def _human_report_readiness_payload(run_dir: Path) -> dict[str, Any]:
    from aipostdoc.audit.legacy.storage import _read_json
    errors: list[str] = []
    blueprint = _read_json(run_dir / "human_report_blueprint.json", errors)
    if blueprint.get("schema_version") != AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION:
        blueprint = _human_report_blueprint_payload()
    chapter_statuses = [
        _report_chapter_readiness(row, run_dir)
        for row in blueprint.get("reader_facing_chapters", [])
        if isinstance(row, dict)
    ]
    evidence_backed_count = sum(1 for row in chapter_statuses if row["all_required_evidence_present"])
    reader_prose_count = sum(1 for row in chapter_statuses if row["chapter_status"] == "reader_prose_populated")
    return {
        "schema_version": AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "readiness_status": "local_gap_surface_not_generated_report",
        "source_blueprint": "human_report_blueprint.json",
        "overall_report_status": "contracted_and_evidence_backed_not_reader_prose"
        if evidence_backed_count == len(chapter_statuses) and reader_prose_count == 0
        else "incomplete_report_readiness",
        "chapter_statuses": chapter_statuses,
        "summary": {
            "chapter_count": len(chapter_statuses),
            "evidence_backed_chapter_count": evidence_backed_count,
            "reader_prose_populated_chapter_count": reader_prose_count,
            "generated_final_report": False,
        },
        "next_report_writing_action": (
            "Convert each evidence-backed chapter contract into reader-facing prose with source/code citations, "
            "plain-language explanation, best reconstruction status, discrepancies, falsifiers, and nonclaims."
        ),
        "forbidden_conclusions": [
            "final_report_generated",
            "committee_submission_ready",
            "product_readiness",
            "final_scientific_truth",
        ],
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _report_chapter_readiness(chapter: dict[str, Any], run_dir: Path) -> dict[str, Any]:
    evidence_objects = chapter.get("required_evidence_objects")
    if not isinstance(evidence_objects, list):
        evidence_objects = []
    evidence_statuses = [
        {
            "evidence_object": evidence,
            "present": _run_evidence_object_exists(run_dir, evidence),
        }
        for evidence in evidence_objects
        if isinstance(evidence, str)
    ]
    all_present = bool(evidence_statuses) and all(row["present"] for row in evidence_statuses)
    return {
        "chapter_id": chapter.get("chapter_id", "unknown_chapter"),
        "reader_question": chapter.get("reader_question", ""),
        "required_evidence_statuses": evidence_statuses,
        "all_required_evidence_present": all_present,
        "reader_prose_artifact": None,
        "reader_prose_present": False,
        "chapter_status": "evidence_backed_contract" if all_present else "contract_missing_evidence",
        "allowed_claim": "chapter can be drafted from evidence" if all_present else "chapter evidence incomplete",
        "forbidden_claim": "chapter is not reader-facing prose yet",
    }



def _run_evidence_object_exists(run_dir: Path, evidence_object: str) -> bool:
    path = run_dir / evidence_object
    if evidence_object.endswith("/"):
        return path.is_dir()
    return path.exists()



def _human_report_draft_scaffold_text(run_dir: Path) -> str:
    from aipostdoc.audit.legacy.storage import _read_json
    errors: list[str] = []
    blueprint = _read_json(run_dir / "human_report_blueprint.json", errors)
    readiness = _read_json(run_dir / "human_report_readiness.json", errors)
    if blueprint.get("schema_version") != AUDIT_REPLICATE_REPORT_BLUEPRINT_SCHEMA_VERSION:
        blueprint = _human_report_blueprint_payload()
    if readiness.get("schema_version") != AUDIT_REPLICATE_REPORT_READINESS_SCHEMA_VERSION:
        readiness = _human_report_readiness_payload(run_dir)
    readiness_by_chapter = {
        row.get("chapter_id"): row
        for row in readiness.get("chapter_statuses", [])
        if isinstance(row, dict) and isinstance(row.get("chapter_id"), str)
    }
    lines = [
        "# Audit-Replicate Human Report Draft Scaffold",
        "",
        "DRAFT SCAFFOLD ONLY. This file is not a final report, not committee-submission-ready, and not a product-readiness claim.",
        "",
        "Purpose: provide the chapter skeleton that future reader-facing report prose must fill.",
        "",
        "Required nonclaims:",
    ]
    lines.extend(f"- `{nonclaim}`" for nonclaim in BGS_REQUIRED_NONCLAIMS)
    lines.extend(
        [
            "- `not_final_report_generated`",
            "- `not_committee_submission_ready`",
            "- `not_product_readiness`",
            "- `not_final_scientific_truth`",
            "",
            "Chapter architecture: short themed process-history chapters first, then tool-design chapters.",
            "",
            "Required process-history theme sequence:",
            "",
        ]
    )
    lines.extend(f"- `{theme}`" for theme in REPORT_REQUIRED_PROCESS_HISTORY_THEMES)
    lines.extend(
        [
            "",
            "Required tool-design theme sequence:",
            "",
        ]
    )
    lines.extend(f"- `{theme}`" for theme in REPORT_REQUIRED_TOOL_DESIGN_THEMES)
    lines.extend(
        [
            "",
            "Process-history chapters must read like a story about a concrete research failure, turning point, or repair. They should not be artifact lists.",
            "",
            "Tool-design chapters must translate the process-history lessons into concrete requirements for the future one-command audit-replicate tool.",
            "",
            "Same-object bridge obligation: cross-implementation claims require `same_object_bridges.jsonl` before residuals, likelihoods, or parity diagnostics are interpreted.",
            "",
            "Anti-padding rule: raw artifact inventories, long file-name tables, governance ledgers, and page-count appendices are sidecar evidence, not chapter substance.",
            "",
            "Every chapter below is a placeholder until real prose is written, reviewed, and rendered.",
            "",
        ]
    )
    for chapter in blueprint.get("reader_facing_chapters", []):
        if not isinstance(chapter, dict):
            continue
        chapter_id = chapter.get("chapter_id", "unknown_chapter")
        readiness_row = readiness_by_chapter.get(chapter_id, {})
        lines.extend(_draft_scaffold_chapter_lines(chapter, readiness_row))
    lines.extend(
        [
            "## Final Scaffold Boundary",
            "",
            "This scaffold may guide writing. It does not establish exact replication, scientific truth, product readiness, or committee acceptance.",
            "",
        ]
    )
    return "\n".join(lines)



def _draft_scaffold_chapter_lines(chapter: dict[str, Any], readiness_row: dict[str, Any]) -> list[str]:
    chapter_id = chapter.get("chapter_id", "unknown_chapter")
    title = chapter.get("title") if isinstance(chapter.get("title"), str) else chapter_id
    chapter_group = chapter.get("chapter_group", "unknown_group")
    theme = chapter.get("theme", "")
    reader_question = chapter.get("reader_question", "")
    lines = [
        f"## {title}",
        "",
        f"Chapter id: {chapter_id}",
        "",
        f"Chapter group: {chapter_group}",
        "",
        f"Theme: {theme}",
        "",
        f"Reader question: {reader_question}",
        "",
        "Status: PLACEHOLDER ONLY - reader-facing prose not yet written.",
        "",
        "Writing obligation:",
    ]
    if chapter_group == "process_history":
        lines.extend(
            [
                "- Open with the human research situation, not an artifact name.",
                "- Explain the original belief, what went wrong, how the team noticed, and what changed next.",
                "- End with the lesson that the future tool must remember.",
            ]
        )
    elif chapter_group == "tool_design":
        lines.extend(
            [
                "- State the BGS failure mode that motivates this tool feature.",
                "- Specify the controller state, gate, command, or report object needed to prevent recurrence.",
                "- State what evidence would show this feature works on a fresh paper.",
            ]
        )
    else:
        lines.append("- Classify this chapter as process_history or tool_design before writing.")
    lines.extend(
        [
            "",
            "Evidence checklist:",
        ]
    )
    statuses = readiness_row.get("required_evidence_statuses")
    if not isinstance(statuses, list):
        statuses = []
    for status in statuses:
        if not isinstance(status, dict):
            continue
        mark = "present" if status.get("present") else "missing"
        lines.append(f"- {status.get('evidence_object')}: {mark}")
    if not statuses:
        evidence_objects = chapter.get("required_evidence_objects", [])
        for evidence in evidence_objects if isinstance(evidence_objects, list) else []:
            lines.append(f"- {evidence}: unchecked")
    lines.extend(
        [
            "",
            "TODO: Replace this placeholder with clear prose that first states the original claim or object, then explains the evidence, reconstruction status, discrepancies, falsifiers, and nonclaims.",
            "",
        ]
    )
    return lines



def _tool_design_traceability_payload() -> dict[str, Any]:
    rows = _tool_design_traceability_rows()
    status_counts: dict[str, int] = {}
    for row in rows:
        status = row["implementation_status"]
        status_counts[status] = status_counts.get(status, 0) + 1
    return {
        "schema_version": AUDIT_REPLICATE_TOOL_TRACEABILITY_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "traceability_status": "local_design_traceability_not_product_readiness",
        "source_design_artifact": (
            "docs/AIpostdoc/audit_replicate_controller/"
            "bgs_process_history_monograph_2026_07_07/"
            "bgs_replication_bumpy_ride_monograph_v15.tex"
        ),
        "purpose": (
            "Map V15 tool-design chapter requirements to concrete audit-replicate "
            "schemas, validators, CLI surfaces, tests, and remaining implementation gaps."
        ),
        "summary": {
            "requirement_count": len(rows),
            "status_counts": status_counts,
            "tool_design_chapter_count": len(REPORT_TOOL_DESIGN_CHAPTER_IDS),
            "all_tool_design_chapters_represented": True,
        },
        "status_vocabulary": [
            "implemented_local_surface",
            "partial_local_surface",
            "blocked_pending_authorization",
            "planned_future_surface",
        ],
        "requirements": rows,
        "forbidden_conclusions": [
            "product_readiness",
            "fresh_pilot_launched",
            "universal_paper_replication",
            "final_scientific_truth",
            "final_report_generated",
        ],
        "next_frontier": (
            "Use this matrix to choose the next local-only implementation surface, "
            "or write a protected-action authorization packet before fresh retrieval/runtime."
        ),
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _tool_design_traceability_rows() -> list[dict[str, Any]]:
    return [
        _tool_traceability_row(
            "TD01",
            "chapter_08_intake_scope_and_corpus_tool_design",
            "The controller must create a durable run directory that preserves scope, state, evidence contract, phase ledger, report, and review surfaces.",
            "implemented_local_surface",
            ["initialize_bgs_backtest_run", "RUN_DIRECTORIES", "REQUIRED_TOP_LEVEL_FILES"],
            ["aipostdoc audit-replicate init", "aipostdoc audit-replicate validate"],
            ["tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run"],
            "Implemented for the BGS replay/backtest surface only.",
            "Generalize paper ids and corpus intake after protected public-retrieval authorization.",
        ),
        _tool_traceability_row(
            "TD02",
            "chapter_08_intake_scope_and_corpus_tool_design",
            "The controller must keep source witnesses with roles and limits instead of treating a folder as a corpus or an official source as an oracle.",
            "implemented_local_surface",
            [
                "source_witnesses.jsonl",
                "source_corpus/corpus_manifest.json",
                "_source_witness_records",
                "_source_corpus_manifest_payload",
                "_validate_seed_artifacts",
                "_validate_source_corpus_manifest",
            ],
            [
                "aipostdoc audit-replicate init",
                "aipostdoc audit-replicate source-corpus-manifest",
                "aipostdoc audit-replicate validate",
            ],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_init_blocks_when_seed_artifacts_are_missing",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_source_corpus_manifest_writes_scaffold",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_source_corpus_manifest",
            ],
            "Current witness ledger and corpus manifest are local scaffolds; they do not fetch or hash a fresh public corpus.",
            "Add fresh corpus capture and access-hash rows when public retrieval is authorized.",
        ),
        _tool_traceability_row(
            "TD03",
            "chapter_09_foundation_and_derivation_tool_design",
            "The controller must require a foundation and derivation gate before broad debugging or artifact synthesis.",
            "implemented_local_surface",
            [
                "foundation_contract.json",
                "foundation/source_equation_sequence.json",
                "foundation/derivation_obligation_ledger.json",
                "phase_templates.json",
                "foundation/",
                "write_foundation_contract",
                "write_foundation_workbench",
                "_validate_foundation_contract",
                "_validate_foundation_workbench",
                "_phase_required_artifacts",
            ],
            [
                "aipostdoc audit-replicate foundation-contract",
                "aipostdoc audit-replicate foundation-workbench",
                "aipostdoc audit-replicate phase-templates",
            ],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_foundation_contract",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_foundation_workbench",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_when_phase_template_loses_evidence_contract",
            ],
            (
                "Implemented as a local contract, scaffold writer, and validator that forbids broad debugging, "
                "synthetic foundations, artifact synthesis, and truth/product claims before a source-led foundation gate."
            ),
            "Implement actual source-led foundation artifact generation after a fresh pilot target is authorized.",
        ),
        _tool_traceability_row(
            "TD04",
            "chapter_09_foundation_and_derivation_tool_design",
            "The controller must map equations, notation, assumptions, and code blocks to evidence rather than treating derivation prose as enough.",
            "partial_local_surface",
            [
                "foundation/source_equation_sequence.json",
                "foundation/source_grounded_notation_map.json",
                "foundation/derivation_obligation_ledger.json",
                "inventories/assumption_inventory.json",
                "code/code_or_no_run_alignment.json",
                "phase_templates.json",
                "bgs_replay_adapter_manifest.json",
            ],
            [
                "aipostdoc audit-replicate foundation-workbench",
                "aipostdoc audit-replicate replay-map",
                "aipostdoc audit-replicate validate",
            ],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_foundation_workbench_writes_scaffold_files",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_foundation_contract",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_foundation_workbench",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_when_replay_map_phase_is_missing",
            ],
            "D447 inventory evidence is referenced and scaffold slots exist, but automatic equation/notation extraction is outside this local surface.",
            "Connect MathDevMCP or local extraction tools to inventory gates in a bounded pilot.",
        ),
        _tool_traceability_row(
            "TD05",
            "chapter_10_candidate_tree_and_repair_loop_tool_design",
            "The controller must preserve ambiguity as ranked hypothesis nodes with source support, diagnostics, and falsifiers.",
            "implemented_local_surface",
            [
                "candidate_tree/candidate_family_registry.json",
                "hypothesis_nodes.jsonl",
                "write_candidate_family_registry",
                "write_hypothesis_node",
                "_validate_candidate_family_registry",
                "_validate_hypothesis_nodes",
                "object_surfaces.jsonl",
                "best_reconstruction_verdicts.jsonl",
            ],
            [
                "aipostdoc audit-replicate candidate-family-registry",
                "aipostdoc audit-replicate hypothesis-node",
                "aipostdoc audit-replicate validate",
            ],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_candidate_family_registry_writes_scaffold",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_candidate_family_registry",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_hypothesis_node",
            ],
            (
                "Static BGS replay nodes, local node-card authoring, and a candidate-family registry scaffold exist; "
                "the controller does not yet discover or rank fresh candidate nodes algorithmically from paper/code evidence."
            ),
            "Connect node authoring to fresh source/code inspection in an authorized pilot.",
        ),
        _tool_traceability_row(
            "TD06",
            "chapter_10_candidate_tree_and_repair_loop_tool_design",
            "The repair loop must continue on fixable blockers, rerun focused checks, and stop only at true blockers or protected boundaries.",
            "implemented_local_surface",
            ["repair_loop_policy.json", "_validate_repair_loop_policy"],
            ["aipostdoc audit-replicate phase-templates", "aipostdoc audit-replicate validate"],
            ["tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_unsafe_repair_loop_policy"],
            "Implemented as a local policy and validator; not yet a long-running supervisor runtime.",
            "Use the policy as the gate contract for future supervised worker execution.",
        ),
        _tool_traceability_row(
            "TD07",
            "chapter_10_candidate_tree_and_repair_loop_tool_design",
            "The state machine must reject invalid stops when a local artifact finishes but the research endpoint remains open.",
            "implemented_local_surface",
            ["controller_state_machine.json", "stop_checks.jsonl", "check_audit_replicate_stop", "_validate_stop_checks"],
            ["aipostdoc audit-replicate state-machine", "aipostdoc audit-replicate stop-check"],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_stop_check_rejects_invalid_artifact_stop",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_stop_check_accepts_budget_frontier_with_state_preserved",
            ],
            "Implemented as a local command and ledger validator; not yet a long-running supervisor runtime.",
            "Wire the same stop-check into a real supervised execution wrapper.",
        ),
        _tool_traceability_row(
            "TD08",
            "chapter_11_runtime_validation_and_no_run_tool_design",
            "Runtime status must be split into parse, setup, likelihood, posterior mechanics, parity, and scientific interpretation rungs.",
            "implemented_local_surface",
            ["runtime_rungs.jsonl", "validation_rungs.jsonl", "write_runtime_rung", "_validate_runtime_rungs"],
            ["aipostdoc audit-replicate validate", "aipostdoc audit-replicate runtime-rung"],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_runtime_rung_appends_diagnostic_only_record",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_runtime_rung",
            ],
            "Implemented as local rung evidence authoring and validation; no pydsge or Dynare runtime is launched here.",
            "Connect authorized runtime commands to this rung surface in a bounded pilot.",
        ),
        _tool_traceability_row(
            "TD09",
            "chapter_11_runtime_validation_and_no_run_tool_design",
            "Cross-implementation claims must be tied to a declared same-object bridge before residuals or likelihoods are interpreted.",
            "implemented_local_surface",
            ["object_surfaces.jsonl", "same_object_bridges.jsonl", "write_same_object_bridge", "_validate_same_object_bridges"],
            ["aipostdoc audit-replicate replay-map", "aipostdoc audit-replicate same-object-bridge", "aipostdoc audit-replicate validate"],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_init_creates_valid_bgs_backtest_run",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_same_object_bridge_appends_scoped_record",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_same_object_bridge",
            ],
            "Implemented as local same-object bridge authoring and validation; no new bridge diagnostics are computed here.",
            "Connect declared bridges to DynareMCP comparison tools in a bounded authorized pilot.",
        ),
        _tool_traceability_row(
            "TD10",
            "chapter_11_runtime_validation_and_no_run_tool_design",
            "A no-run certificate must be a real close route when evidence, authorization, code, data, or runtime routes are missing.",
            "implemented_local_surface",
            ["candidate_no_run_certificates.jsonl", "_validate_no_run_certificate_row"],
            ["aipostdoc audit-replicate no-run-certificate"],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_no_run_certificate_blocks_unknown_action",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_malformed_no_run_certificate",
            ],
            "Implemented for local no-run candidate certificates.",
            "Use certificates during fresh screening when public retrieval/runtime is not authorized.",
        ),
        _tool_traceability_row(
            "TD11",
            "chapter_12_final_report_and_reviewer_tool_design",
            "The report generator must enforce human-readable chapters, anti-padding rules, and final verdict boundaries.",
            "implemented_local_surface",
            ["human_report_blueprint.json", "human_report_readiness.json", "report/human_report_draft_scaffold.md"],
            [
                "aipostdoc audit-replicate report-blueprint",
                "aipostdoc audit-replicate report-readiness",
                "aipostdoc audit-replicate report-draft-scaffold",
            ],
            [
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_weak_report_blueprint",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_report_readiness_overclaim",
                "tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_report_draft_scaffold_overclaim",
            ],
            "Implemented as report contract/readiness/scaffold surfaces, not final prose generation.",
            "Build real reader-facing report generation only after fresh target evidence exists.",
        ),
        _tool_traceability_row(
            "TD12",
            "chapter_12_final_report_and_reviewer_tool_design",
            "The controller must preserve positive scientific verdicts with explicit nonclaims instead of replacing interpretation with administrative caution.",
            "implemented_local_surface",
            ["best_reconstruction_verdicts.jsonl", "blocker_certificates.jsonl", "report_gate.json"],
            ["aipostdoc audit-replicate validate"],
            ["tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_when_required_nonclaim_is_removed"],
            "Implemented for BGS replay verdict and nonclaim preservation.",
            "Generalize verdict authoring for fresh pilots.",
        ),
        _tool_traceability_row(
            "TD13",
            "chapter_13_roadmap_from_bgs_to_one_command_tool",
            "Protected actions must be blocked unless explicit authorization names scope, provenance, budget, and nonclaims.",
            "implemented_local_surface",
            ["protected_actions.json", "authorization_records.jsonl", "_validate_protected_actions"],
            ["aipostdoc audit-replicate protected-actions", "aipostdoc audit-replicate check-action"],
            ["tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_protected_action_allowed_by_default"],
            "Implemented for local authorization checks.",
            "Keep using protected-action records before fresh retrieval, runtime, source edits, or publication.",
        ),
        _tool_traceability_row(
            "TD14",
            "chapter_13_roadmap_from_bgs_to_one_command_tool",
            "A fresh-paper pilot must pass screening criteria or close with a no-run certificate before launch.",
            "blocked_pending_authorization",
            ["pilot_screening_package.json", "candidate_no_run_certificates.jsonl"],
            ["aipostdoc audit-replicate pilot-screening", "aipostdoc audit-replicate no-run-certificate"],
            ["tests/test_audit_replicate_cli.py::test_audit_replicate_validate_blocks_incomplete_pilot_screening"],
            "The screening package exists, but public retrieval and runtime are not authorized in this local phase.",
            "Request explicit bounded fresh-pilot authorization before launch.",
        ),
        _tool_traceability_row(
            "TD15",
            "chapter_13_roadmap_from_bgs_to_one_command_tool",
            "The one-command tool ultimately needs generic paper ids, public corpus capture, executable diagnostics, report assembly, and product-readiness review.",
            "planned_future_surface",
            ["milestones.json", "mission_control.md", "state.json"],
            ["python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py"],
            ["tests/test_audit_replicate_cli.py"],
            "The local BGS replay skeleton is not a generic product.",
            "Use a bounded fresh small-paper pilot and then a product-readiness review.",
        ),
    ]



def _tool_traceability_row(
    requirement_id: str,
    source_chapter_id: str,
    requirement_statement: str,
    implementation_status: str,
    implementation_surfaces: list[str],
    cli_surfaces: list[str],
    validator_or_test_surfaces: list[str],
    evidence_boundary: str,
    next_action: str,
) -> dict[str, Any]:
    return {
        "requirement_id": requirement_id,
        "source_chapter_id": source_chapter_id,
        "requirement_statement": requirement_statement,
        "implementation_status": implementation_status,
        "implementation_surfaces": implementation_surfaces,
        "cli_surfaces": cli_surfaces,
        "validator_or_test_surfaces": validator_or_test_surfaces,
        "evidence_boundary": evidence_boundary,
        "next_action": next_action,
        "nonclaims": list(BGS_REQUIRED_NONCLAIMS),
    }



def _tool_design_traceability_markdown() -> str:
    payload = _tool_design_traceability_payload()
    lines = [
        "# Tool-Design Requirement Traceability Matrix",
        "",
        "Status: LOCAL DESIGN TRACEABILITY ONLY. This is not product readiness, not a fresh pilot, and not final scientific truth.",
        "",
        f"Source design artifact: `{payload['source_design_artifact']}`",
        "",
        "## Summary",
        "",
        f"- Requirement count: {payload['summary']['requirement_count']}",
        f"- Tool-design chapter count: {payload['summary']['tool_design_chapter_count']}",
    ]
    for status in payload["status_vocabulary"]:
        lines.append(f"- {status}: {payload['summary']['status_counts'].get(status, 0)}")
    lines.extend(
        [
            "",
            "## Requirements",
            "",
        ]
    )
    for row in payload["requirements"]:
        lines.extend(
            [
                f"### {row['requirement_id']}: {row['source_chapter_id']}",
                "",
                f"Requirement: {row['requirement_statement']}",
                "",
                f"Implementation status: `{row['implementation_status']}`",
                "",
                "Implementation surfaces:",
            ]
        )
        lines.extend(f"- `{surface}`" for surface in row["implementation_surfaces"])
        lines.append("")
        lines.append("CLI surfaces:")
        lines.extend(f"- `{surface}`" for surface in row["cli_surfaces"])
        lines.append("")
        lines.append("Validator/test surfaces:")
        lines.extend(f"- `{surface}`" for surface in row["validator_or_test_surfaces"])
        lines.extend(
            [
                "",
                f"Evidence boundary: {row['evidence_boundary']}",
                "",
                f"Next action: {row['next_action']}",
                "",
            ]
        )
    lines.extend(
        [
            "## Nonclaims",
            "",
        ]
    )
    lines.extend(f"- `{nonclaim}`" for nonclaim in BGS_REQUIRED_NONCLAIMS)
    lines.extend(
        [
            "- `not_product_readiness`",
            "- `not_fresh_pilot_launched`",
            "- `not_final_report_generated`",
            "",
        ]
    )
    return "\n".join(lines)



def _implementation_manual_payload() -> dict[str, Any]:
    command_rows = _implementation_manual_command_rows()
    status_counts: dict[str, int] = {}
    for row in command_rows:
        status = row["implementation_status"]
        status_counts[status] = status_counts.get(status, 0) + 1
    return {
        "schema_version": AUDIT_REPLICATE_IMPLEMENTATION_MANUAL_SCHEMA_VERSION,
        "paper_id": BGS_PAPER_ID,
        "manual_status": "local_controller_surface_manual_not_product_readiness",
        "source_design_artifact": (
            "docs/AIpostdoc/audit_replicate_controller/"
            "bgs_process_history_monograph_2026_07_07/"
            "bgs_replication_bumpy_ride_monograph_v18.tex"
        ),
        "purpose": (
            "Map the current local aipostdoc audit-replicate command surface to generated artifacts, "
            "validators, allowed claims, forbidden claims, and gaps."
        ),
        "status_vocabulary": [
            "implemented_local_surface",
            "partial_local_surface",
            "blocked_pending_authorization",
            "planned_future_surface",
        ],
        "status_counts": status_counts,
        "commands": _implementation_manual_command_rows(),
        "protected_actions": [
            "bounded_public_retrieval",
            "run_pydsge_runtime",
            "run_dynare_runtime",
            "run_broad_mcmc",
            "edit_source_yaml",
            "edit_source_data",
            "edit_source_model",
            "external_disclosure",
            "publication_or_committee_submission",
            "final_scientific_truth_claim",
            "product_readiness_claim",
        ],
        "gap_map": {
            "implemented_local_surface": (
                "Local BGS replay/backtest controller surfaces can write and validate contracts, "
                "ledgers, scaffolds, reports, and protected-action records."
            ),
            "partial_local_surface": (
                "Fresh-paper generalization remains partial because public source capture, source reading, "
                "foundation derivation, code/data inspection, and bounded diagnostics are not performed here."
            ),
            "blocked_pending_authorization": (
                "Fresh small-paper pilot launch is blocked until bounded public retrieval and any needed runtime "
                "are explicitly authorized."
            ),
            "planned_future_surface": "Product-quality one-command execution across fresh papers remains future work.",
        },
        "forbidden_conclusions": [
            "product_readiness",
            "universal_paper_replication",
            "public_retrieval_completed",
            "runtime_executed",
            "automatic_derivation_completed",
            "fresh_pilot_launched",
            "committee_ready_report",
            "final_scientific_truth",
        ],
        "next_frontier": (
            "Use this manual to choose the next local implementation hardening surface, "
            "or write an authorization packet before public retrieval/runtime."
        ),
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _implementation_manual_command_rows() -> list[dict[str, Any]]:
    command_specs = [
        ("init", ["run_manifest.json", "controller_state.json", "tool_implementation_manual.json"], ["validate_audit_replicate_run"], "A local BGS replay/backtest run directory can be initialized with explicit nonclaims.", "Product readiness, fresh-paper audit, or final BGS truth."),
        ("validate", ["validation JSON payload"], ["all _validate_* routines"], "A current local run directory passes schema, status, and nonclaim checks.", "Scientific correctness, exact replication, or public retrieval completion."),
        ("status", ["gate-transition status payload"], ["inspect_audit_replicate_status"], "The current gate and next local frontier are inspectable.", "Endpoint completion unless gates prove it."),
        ("resume", ["resume-readiness payload"], ["resume_audit_replicate_run"], "The run can resume from recorded local frontier state.", "Safe unsupervised autonomy beyond validated state."),
        ("replay-map", ["bgs_replay_adapter_manifest.json"], ["_validate_replay_adapter"], "Existing D447 evidence is mapped into workflow phases as replay evidence.", "New BGS replication evidence."),
        ("source-corpus-manifest", ["source_corpus/corpus_manifest.json"], ["_validate_source_corpus_manifest"], "Corpus-intake obligations are scaffolded.", "Public retrieval, source completeness, or source reading."),
        ("phase-templates", ["phase_templates.json", "repair_loop_policy.json"], ["_validate_phase_templates", "_validate_repair_loop_policy"], "Workflow phases and repair-loop policy are locally inspectable.", "Plan acceptance as scientific progress."),
        ("protected-actions", ["protected_actions.json", "authorization_records.jsonl"], ["_validate_protected_actions", "_validate_authorization_records"], "Safe local and protected actions are inspectable.", "Runtime, public retrieval, source edits, or publication without explicit authorization."),
        ("check-action", ["action gate payload"], ["check_audit_replicate_action"], "A named action is accepted or blocked under current authorization records.", "Permission by warning or implication."),
        ("state-machine", ["controller_state_machine.json"], ["_validate_state_machine"], "Local controller state and invalid-stop logic are explicit.", "Product runtime readiness."),
        ("pilot-screening", ["pilot_screening_package.json"], ["_validate_pilot_screening"], "Fresh-pilot screening criteria exist locally.", "Fresh-pilot launch."),
        ("no-run-certificate", ["candidate_no_run_certificates.jsonl"], ["_validate_no_run_certificates"], "A blocked candidate can close with a local no-run certificate.", "Claiming the blocked route was run."),
        ("foundation-contract", ["foundation_contract.json"], ["_validate_foundation_contract"], "Foundation-first obligations are a local gate before broad debugging.", "Automatic foundation generation or derivation completion."),
        ("foundation-workbench", list(FOUNDATION_WORKBENCH_FILES), ["_validate_foundation_workbench"], "Foundation-workbench slots exist and are honest empty scaffolds.", "Source-derived foundation or automatic derivation."),
        ("hypothesis-node", ["hypothesis_nodes.jsonl"], ["_validate_hypothesis_nodes"], "A local source-backed hypothesis node card can be appended.", "Algorithmic discovery or final candidate truth."),
        ("candidate-family-registry", ["candidate_tree/candidate_family_registry.json"], ["_validate_candidate_family_registry"], "Candidate families, ranking policy, and falsifier policy are scaffolded.", "Final candidate set or exact replication."),
        ("objective-delta", ["report_objective_deltas.jsonl"], ["_validate_objective_deltas"], "A report checkpoint can show a reader-facing body delta tied to a named gap.", "Prose quality, committee readiness, or product readiness."),
        ("runtime-rung", ["runtime_rungs.jsonl"], ["_validate_runtime_rungs"], "A local runtime-evidence record can be appended without launching runtime.", "Runtime execution or scientific interpretation beyond the rung."),
        ("same-object-bridge", ["same_object_bridges.jsonl"], ["_validate_same_object_bridges"], "A cross-implementation bridge contract can be recorded before interpreting parity.", "Function-level equality or parity without object mapping."),
        ("report-blueprint", ["human_report_blueprint.json"], ["_validate_report_blueprint"], "Reader-facing report architecture and required evidence objects are contracted.", "Generated final report."),
        ("report-readiness", ["human_report_readiness.json"], ["_validate_report_readiness"], "Report gaps are visible chapter by chapter.", "Reader prose completion."),
        ("report-draft-scaffold", ["report/human_report_draft_scaffold.md"], ["_validate_report_draft_scaffold"], "Draft-only report placeholders can be written with nonclaims.", "Final report or committee-ready prose."),
        ("tool-traceability", ["tool_design_traceability.json", "report/tool_design_traceability.md"], ["_validate_tool_design_traceability"], "Tool-design lessons map to implementation status and gaps.", "Product readiness."),
        ("implementation-manual", ["tool_implementation_manual.json", "report/tool_implementation_manual.md"], ["_validate_implementation_manual"], "Current local command/artifact/status map is generated and validated.", "Product readiness, universal replication, public retrieval, runtime, or automatic derivation."),
    ]
    return [
        _implementation_command_row(command, artifacts, validators, allowed_claim, forbidden_claim)
        for command, artifacts, validators, allowed_claim, forbidden_claim in command_specs
    ]



def _implementation_command_row(
    command: str,
    artifacts: list[str],
    validator_surfaces: list[str],
    allowed_claim: str,
    forbidden_claim: str,
) -> dict[str, Any]:
    return {
        "command": f"aipostdoc audit-replicate {command}",
        "implementation_status": "implemented_local_surface",
        "artifacts": artifacts,
        "validator_surfaces": validator_surfaces,
        "allowed_claim": allowed_claim,
        "forbidden_claim": forbidden_claim,
        "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
    }



def _implementation_manual_markdown() -> str:
    payload = _implementation_manual_payload()
    lines = [
        "# Audit-Replicate Compact Implementation Manual",
        "",
        "Status: LOCAL CONTROLLER SURFACE MANUAL ONLY. This is not_product_readiness, not_universal_paper_replication, and not_final_BGS_truth.",
        "",
        f"Source design artifact: `{payload['source_design_artifact']}`",
        "",
        "## Summary",
        "",
    ]
    for status in payload["status_vocabulary"]:
        lines.append(f"- {status}: {payload['status_counts'].get(status, 0)}")
    lines.extend(["", "## Command Map", ""])
    for row in payload["commands"]:
        lines.extend(
            [
                f"### {row['command']}",
                "",
                f"Implementation status: `{row['implementation_status']}`",
                "",
                "Artifacts:",
            ]
        )
        lines.extend(f"- `{artifact}`" for artifact in row["artifacts"])
        lines.append("")
        lines.append("Validator surfaces:")
        lines.extend(f"- `{surface}`" for surface in row["validator_surfaces"])
        lines.extend(["", f"Allowed claim: {row['allowed_claim']}", "", f"Forbidden claim: {row['forbidden_claim']}", ""])
    lines.extend(["## Protected Actions", ""])
    lines.extend(f"- `{action}`" for action in payload["protected_actions"])
    lines.extend(["", "## Gap Map", ""])
    for status, note in payload["gap_map"].items():
        lines.append(f"- `{status}`: {note}")
    lines.extend(["", "## Nonclaims", ""])
    lines.extend(f"- `{nonclaim}`" for nonclaim in payload["nonclaim_boundary"])
    lines.append("")
    return "\n".join(lines)



def _report_gate() -> dict[str, Any]:
    return {
        "schema_version": "audit_replicate_report_gate.v1",
        "report_id": "bgs_d447_committee_report",
        "positive_verdict": BGS_BACKTEST_STATUS,
        "reader_classes_checked": [
            "senior_PI",
            "first_year_PhD_student",
            "future_tool_developer",
            "skeptical_reviewer",
        ],
        "nonclaims": list(BGS_REQUIRED_NONCLAIMS),
        "object_surface_table_present": True,
        "code_package_paths_present": True,
        "figure_table_status_present": True,
        "appendix_lane_status_present": True,
        "blocker_table_present": True,
        "falsifier_table_present": True,
        "readback_verdict": "accepted_with_limits_from_D447_and_V8_design_memory",
    }



def _bgs_backtest_gates(seed_records: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "schema_version": "bgs_backtest_gates.v1",
        "paper_id": BGS_PAPER_ID,
        "expected_verdict": BGS_BACKTEST_STATUS,
        "gates": [
            {
                "gate_id": gate_id,
                "title": title,
                "status": "accepted" if all(record["exists"] for record in seed_records) else "blocked"
                if gate_id == "gate_01_seed_package_present"
                else "accepted",
                "nonclaim_boundary": list(BGS_REQUIRED_NONCLAIMS),
            }
            for gate_id, title in BGS_GATES
        ],
    }



__all__ = (
    "_human_report_blueprint_payload",
    "_report_chapter",
    "_human_report_readiness_payload",
    "_report_chapter_readiness",
    "_run_evidence_object_exists",
    "_human_report_draft_scaffold_text",
    "_draft_scaffold_chapter_lines",
    "_tool_design_traceability_payload",
    "_tool_design_traceability_rows",
    "_tool_traceability_row",
    "_tool_design_traceability_markdown",
    "_implementation_manual_payload",
    "_implementation_manual_command_rows",
    "_implementation_command_row",
    "_implementation_manual_markdown",
    "_report_gate",
    "_bgs_backtest_gates",
)
