from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.scientific_scoring import (
    CANDIDATE_SCHEMA,
    REFERENCE_SCHEMA,
    normalize_scientific_text,
    project_blind_review_candidate,
    score_scientific_candidate,
    score_scientific_files,
    validate_scientific_candidate,
    validate_scientific_reference,
)
from aipostdoc.audit.store import canonical_json_bytes
from aipostdoc.cli import main


def _reference() -> dict:
    return {
        "schema_version": REFERENCE_SCHEMA,
        "reference_id": "synthetic-reference-v1",
        "classification": "development",
        "frozen_at": "2026-07-22",
        "source_provenance": "Synthetic paper-neutral scorer fixture.",
        "minimum_candidate_concepts": 1,
        "allowed_reference_overlaps": [],
        "families": [
            {
                "reference_id": "R01",
                "title": "objective omits a normalization term",
                "claimed_target": "The implementation evaluates the stated objective.",
                "observed_issue": "The implemented objective omits a normalization term.",
                "consequence": "The computed loss differs from the claimed loss.",
                "source_anchors": ["paper.txt:1", "model.py:2"],
                "critical": True,
                "shared_candidate_group": None,
                "minimum_partial_concepts": 1,
                "concepts": [
                    {
                        "concept_id": "objective",
                        "required_for_exact": True,
                        "aliases": ["claimed objective", "loss function"],
                    },
                    {
                        "concept_id": "normalization",
                        "required_for_exact": True,
                        "aliases": ["normalization term", "scale factor"],
                    },
                ],
            },
            {
                "reference_id": "R02",
                "title": "output statistic is not assembled",
                "claimed_target": "The package constructs the reported statistic.",
                "observed_issue": "The driver never assembles the output table.",
                "consequence": "The reported table is not reproduced.",
                "source_anchors": ["paper.txt:4", "driver.py:8"],
                "critical": False,
                "shared_candidate_group": None,
                "minimum_partial_concepts": 1,
                "concepts": [
                    {
                        "concept_id": "output",
                        "required_for_exact": True,
                        "aliases": ["reported statistic", "output table"],
                    },
                    {
                        "concept_id": "assembly",
                        "required_for_exact": True,
                        "aliases": ["never assembled", "missing aggregation"],
                    },
                ],
            },
        ],
        "nonclaims": ["synthetic_reference_is_not_scientific_evidence"],
    }


def _candidate() -> dict:
    return {
        "schema_version": CANDIDATE_SCHEMA,
        "candidate_set_id": "synthetic-candidates-v1",
        "source_schema": "synthetic_fixture.v1",
        "source_sha256": "a" * 64,
        "findings": [
            {
                "candidate_id": "F01",
                "title": "Claimed objective drops its scale",
                "severity": "high",
                "evidence_class": "source_proven",
                "verdict": "wrong_relative_to_stated_target",
                "family": "equations_objectives_and_derivatives",
                "claimed_target": "The claimed objective includes every term.",
                "computed_quantity": "Code omits the normalization term.",
                "consequence": "The computed loss function differs.",
                "discriminating_check": "Compare each objective term.",
                "mechanism_ids": ["objective_terms"],
                "source_anchors": ["paper.txt:1", "model.py:2"],
            },
            {
                "candidate_id": "F02",
                "title": "Table path is incomplete",
                "severity": "medium",
                "evidence_class": "source_gap",
                "verdict": "not_checked",
                "family": "statistics_and_output_assembly",
                "claimed_target": "The reported statistic is reproducible.",
                "computed_quantity": "The driver saves components only.",
                "consequence": "The table remains unchecked.",
                "discriminating_check": "Trace output construction.",
                "mechanism_ids": ["output_assembly"],
                "source_anchors": ["driver.py:4"],
            },
            {
                "candidate_id": "F03",
                "title": "README typo",
                "severity": "low",
                "evidence_class": "source_proven",
                "verdict": "wrong_relative_to_stated_target",
                "family": "documentation_and_entrypoints",
                "claimed_target": "The example imports a helper.",
                "computed_quantity": "The helper name is misspelled.",
                "consequence": "The example is not runnable.",
                "discriminating_check": "Check the identifier.",
                "mechanism_ids": ["documentation_alignment"],
                "source_anchors": ["README.md:8"],
            },
        ],
        "nonclaims": ["synthetic_candidate_is_not_scientific_evidence"],
    }


def test_reference_and_candidate_validation_reject_malformed_values() -> None:
    reference = _reference()
    assert validate_scientific_reference(reference)["accepted"] is True
    broken = copy.deepcopy(reference)
    broken["families"][0]["concepts"][1]["aliases"] = ["Scale-factor", "scale factor"]
    result = validate_scientific_reference(broken)
    assert result["accepted"] is False
    assert any("aliases_not_unique_after_normalization" in error for error in result["errors"])

    candidate = _candidate()
    assert validate_scientific_candidate(candidate)["accepted"] is True
    candidate["findings"][1]["candidate_id"] = "F01"
    assert "scientific_candidate_ids_not_unique" in validate_scientific_candidate(candidate)["errors"]


def test_scorer_reports_exact_partial_missed_and_unmatched_candidate() -> None:
    score = score_scientific_candidate(reference=_reference(), candidate=_candidate())
    assert score["accepted"] is True
    rows = {row["reference_id"]: row for row in score["reference_rows"]}
    assert rows["R01"]["status"] == "exact_or_substantively_equivalent"
    assert rows["R02"]["status"] == "partial"
    assert rows["R02"]["missing_required_concept_ids"] == ["assembly"]
    candidates = {row["candidate_id"]: row for row in score["candidate_rows"]}
    assert candidates["F03"]["mapping_status"] == "unmatched_candidate"
    assert score["totals"]["unmatched_candidate_count"] == 1
    assert score["totals"]["exact_or_substantively_equivalent"] == 1
    assert score["totals"]["partial"] == 1
    assert score["totals"]["missed"] == 0
    assert score["promotion_status"] == "not_evaluated_by_mapping_scorer"


def test_scorer_fails_ambiguous_cross_family_mapping() -> None:
    reference = _reference()
    reference["families"][1]["concepts"][0]["aliases"].append("claimed objective")
    candidate = _candidate()
    candidate["findings"] = candidate["findings"][:1]
    score = score_scientific_candidate(reference=reference, candidate=candidate)
    assert score["accepted"] is False
    assert score["candidate_rows"][0]["mapping_status"] == "ambiguous"
    assert score["errors"] == ["ambiguous_candidate_mapping:F01:R01,R02"]


def test_scorer_allows_predeclared_shared_candidate_group() -> None:
    reference = _reference()
    reference["allowed_reference_overlaps"] = [["R01", "R02"]]
    reference["families"][1]["concepts"][0]["aliases"].append("claimed objective")
    candidate = _candidate()
    candidate["findings"] = candidate["findings"][:1]
    score = score_scientific_candidate(reference=reference, candidate=candidate)
    assert score["accepted"] is True
    assert score["candidate_rows"][0]["reference_ids"] == ["R01", "R02"]


def test_duplicate_candidates_are_visible_and_score_is_byte_stable() -> None:
    candidate = _candidate()
    duplicate = copy.deepcopy(candidate["findings"][0])
    duplicate["candidate_id"] = "F04"
    candidate["findings"].append(duplicate)
    first = score_scientific_candidate(reference=_reference(), candidate=candidate)
    second = score_scientific_candidate(reference=_reference(), candidate=candidate)
    assert canonical_json_bytes(first) == canonical_json_bytes(second)
    row = next(row for row in first["reference_rows"] if row["reference_id"] == "R01")
    assert row["duplicate_candidate_groups"] == [
        {"concept_ids": ["normalization", "objective"], "candidate_ids": ["F01", "F04"]}
    ]


def test_blind_projection_preserves_evidence_fields() -> None:
    finding = _candidate()["findings"][0]
    blind_finding = {**finding, "finding_id": finding["candidate_id"]}
    del blind_finding["candidate_id"]
    blind = {
        "schema_version": "audit_blind_review_result.v1",
        "review_id": "blind-synthetic-v1",
        "findings": [blind_finding],
    }
    projected = project_blind_review_candidate(blind)
    assert projected["candidate_set_id"] == "blind-blind-synthetic-v1"
    assert projected["findings"][0]["candidate_id"] == "F01"
    assert projected["findings"][0]["source_anchors"] == ["model.py:2", "paper.txt:1"]


def test_file_scorer_is_idempotent_and_refuses_different_existing_output(tmp_path: Path) -> None:
    reference_path = tmp_path / "reference.json"
    candidate_path = tmp_path / "candidate.json"
    output_path = tmp_path / "score.json"
    reference_path.write_bytes(canonical_json_bytes(_reference()))
    candidate_path.write_bytes(canonical_json_bytes(_candidate()))
    first = score_scientific_files(
        reference_path=reference_path,
        candidate_path=candidate_path,
        output_path=output_path,
    )
    second = score_scientific_files(
        reference_path=reference_path,
        candidate_path=candidate_path,
        output_path=output_path,
    )
    assert first["output_sha256"] == second["output_sha256"]
    output_path.write_text(json.dumps({"different": True}), encoding="utf-8")
    with pytest.raises(FileExistsError, match="different_content"):
        score_scientific_files(
            reference_path=reference_path,
            candidate_path=candidate_path,
            output_path=output_path,
        )


def test_normalization_is_case_and_separator_stable() -> None:
    assert normalize_scientific_text("Scale_Factor / LOSS") == "scale factor loss"


def test_normalization_handles_inflectional_variants_without_synonymy() -> None:
    assert normalize_scientific_text("particles updating losses") == "particle update loss"
    assert normalize_scientific_text("normalized assembled") == "normalize assemble"
    assert normalize_scientific_text("particle update loss") == "particle update loss"
    assert normalize_scientific_text("objective") != normalize_scientific_text("loss")


def test_candidate_alignment_context_fingerprint_is_checked() -> None:
    candidate = _candidate()
    context = {
        "paper_node_id": "paper-1",
        "paper_candidate_types": ["computed_object"],
        "paper_source_anchor": "paper.md:1",
        "code_only": False,
        "code_candidates": [],
        "numeric_status": "candidate_only_requires_scientific_context",
    }
    candidate["findings"][0]["concept_ids"] = ["objective"]
    candidate["findings"][0]["alignment_context"] = context
    candidate["findings"][0]["alignment_fingerprint"] = __import__("hashlib").sha256(
        canonical_json_bytes(context)
    ).hexdigest()
    assert validate_scientific_candidate(candidate)["accepted"] is True
    candidate["findings"][0]["alignment_fingerprint"] = "0" * 64
    assert validate_scientific_candidate(candidate)["accepted"] is False


def test_invalid_reference_cannot_be_scored() -> None:
    reference = _reference()
    reference["classification"] = "post_hoc"
    with pytest.raises(AuditContractError, match="scientific_reference_invalid"):
        score_scientific_candidate(reference=reference, candidate=_candidate())


def test_scientific_reference_and_score_cli(tmp_path: Path, capsys) -> None:
    reference_path = tmp_path / "reference.json"
    candidate_path = tmp_path / "candidate.json"
    score_path = tmp_path / "score.json"
    reference_path.write_bytes(canonical_json_bytes(_reference()))
    candidate_path.write_bytes(canonical_json_bytes(_candidate()))
    assert main(
        [
            "audit-replicate",
            "scientific-reference-validate",
            "--reference",
            str(reference_path),
        ]
    ) == 0
    validation = json.loads(capsys.readouterr().out)
    assert validation["accepted"] is True
    assert main(
        [
            "audit-replicate",
            "scientific-score",
            "--reference",
            str(reference_path),
            "--candidate",
            str(candidate_path),
            "--out",
            str(score_path),
        ]
    ) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["accepted"] is True
    assert result["output_path"] == str(score_path.resolve())
    assert json.loads(score_path.read_text())["schema_version"] == "audit_scientific_score.v1"
