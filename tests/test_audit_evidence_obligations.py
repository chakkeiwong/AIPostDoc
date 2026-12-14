from __future__ import annotations

import copy
from pathlib import Path

import pytest

from aipostdoc.audit.evidence_obligations import (
    generate_evidence_obligations,
    validate_evidence_obligations,
)
from aipostdoc.audit.mathdev_sidecar import build_mathdev_sidecar
from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.scientific_graphs import build_code_artifact_graph, build_paper_claim_graph
from aipostdoc.audit.source_graph import build_normalized_source_graph
from aipostdoc.audit.store import canonical_json_bytes
from aipostdoc.cli import main


def _fixture(root: Path) -> None:
    root.mkdir()
    (root / "paper.md").write_text(
        "# Study\n"
        "Algorithm 1 first initializes the state and then updates observation 1.\n"
        "The experiment uses particle count = 100 and compares the method versus a baseline.\n"
        "Table 1 reports the objective mean and standard deviation.\n"
        "Proposition 2 assumes a compact state space and proves consistency.\n",
        encoding="utf-8",
    )
    (root / "run_model.py").write_text(
        "from pathlib import Path\n"
        "PARTICLE_COUNT = 50\n"
        "def objective(x):\n    return x.mean()\n"
        "def update(state):\n    return state + 1\n"
        "def main():\n"
        "    Path('table.csv').write_text('result')\n"
        "    Path('chart.csv').write_text('result')\n",
        encoding="utf-8",
    )
    (root / "test_model.py").write_text("def test_update():\n    assert True\n", encoding="utf-8")


def _graphs(tmp_path: Path) -> tuple[Path, Path]:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    source = tmp_path / "source.json"
    paper = tmp_path / "paper.json"
    code = tmp_path / "code.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source)
    build_paper_claim_graph(source_graph_path=source, corpus_root=corpus, output_path=paper)
    build_code_artifact_graph(source_graph_path=source, corpus_root=corpus, output_path=code)
    return paper, code


def test_obligations_are_deterministic_questions_with_diagnostic_roles(tmp_path: Path) -> None:
    paper, code = _graphs(tmp_path)
    first = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    second = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    assert canonical_json_bytes(first) == canonical_json_bytes(second)
    assert validate_evidence_obligations(first)["accepted"] is True
    kinds = {row["kind"] for row in first["obligations"]}
    assert {
        "parameter_and_default_alignment",
        "timing_index_and_state_alignment",
        "objective_derivative_alignment",
        "output_assembly_alignment",
        "experiment_protocol_and_provenance",
        "theorem_and_variant_scope",
        "baseline_budget_and_uncertainty",
        "test_and_failure_path_coverage",
    } <= kinds
    assert all(row["authority"] == "unadjudicated_question" for row in first["obligations"])
    assert all("severity" not in row and "verdict" not in row for row in first["obligations"])
    assert any(
        row["numeric_comparison"]["conflicting_literal_pairs"]
        for row in first["obligations"]
        if row["kind"] == "parameter_and_default_alignment"
    )
    assert all(len(row["selected_obligation_ids"]) <= 12 for row in first["review_queues"])
    assert all(row["deferred_is_unreviewed_not_cleared"] is True for row in first["review_queues"])
    assert all(row["consequence_question"] for row in first["obligations"])
    assert all(
        row["absence_evidence"]["scope"] == "bound_graph_only"
        for row in first["obligations"]
    )
    assert any(row["relation_context"] for row in first["obligations"])
    assert all(
        row["relation_inventory"]["selected_relation_count"]
        == len(row["relation_context"])
        <= 24
        for row in first["obligations"]
    )
    assert all(row["relation_synthesis"]["step_count"] == len(row["relation_synthesis"]["steps"]) for row in first["obligations"])
    assert all(row["relation_synthesis"]["steps"] for row in first["obligations"])


def test_obligation_validation_rejects_premature_finding_promotion(tmp_path: Path) -> None:
    paper, code = _graphs(tmp_path)
    ledger = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    broken = copy.deepcopy(ledger)
    broken["obligations"][0]["authority"] = "source_proven_finding"
    broken["obligations"][0]["severity"] = "high"
    result = validate_evidence_obligations(broken)
    assert result["accepted"] is False
    assert any("authority_overclaim" in item for item in result["errors"])
    assert any("premature_finding_fields" in item for item in result["errors"])

    absence_overclaim = copy.deepcopy(ledger)
    absence_overclaim["obligations"][0]["absence_evidence"]["scope"] = (
        "all_public_and_private_artifacts"
    )
    absence_overclaim["obligations"][0]["alignment_context"], absence_overclaim[
        "obligations"
    ][0]["alignment_fingerprint"] = ({}, "invalidated")
    validation = validate_evidence_obligations(absence_overclaim)
    assert validation["accepted"] is False
    assert any("absence_scope_overclaim" in item for item in validation["errors"])


def test_missing_code_candidate_stays_question(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.md").write_text("Table 2 reports the statistic and standard deviation.\n", encoding="utf-8")
    source = tmp_path / "source.json"
    paper = tmp_path / "paper.json"
    code = tmp_path / "code.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source)
    build_paper_claim_graph(source_graph_path=source, corpus_root=corpus, output_path=paper)
    build_code_artifact_graph(source_graph_path=source, corpus_root=corpus, output_path=code)
    ledger = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    output_rows = [row for row in ledger["obligations"] if row["kind"] == "output_assembly_alignment"]
    assert output_rows[0]["status"] == "missing_code_candidate_requires_adjudication"
    assert output_rows[0]["authority"] == "unadjudicated_question"
    assert output_rows[0]["absence_evidence"]["status"] == (
        "compatible_operation_or_artifact_absent_from_bound_graph"
    )
    assert output_rows[0]["absence_evidence"]["available_candidate_count_by_type"] == {
        "artifact_write": 0,
        "computed_object": 0,
        "entrypoint": 0,
    }


def test_unaligned_candidate_is_not_misclassified_as_absent(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.md").write_text(
        "Table 2 reports the statistic and standard deviation.\n", encoding="utf-8"
    )
    (corpus / "run.py").write_text(
        "def main():\n    save_unrelated_chart('x')\n", encoding="utf-8"
    )
    source = tmp_path / "source.json"
    paper = tmp_path / "paper.json"
    code = tmp_path / "code.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source)
    build_paper_claim_graph(source_graph_path=source, corpus_root=corpus, output_path=paper)
    build_code_artifact_graph(source_graph_path=source, corpus_root=corpus, output_path=code)
    ledger = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    row = next(
        item for item in ledger["obligations"] if item["kind"] == "output_assembly_alignment"
    )
    assert row["absence_evidence"]["status"] == (
        "compatible_source_candidates_present_but_unaligned"
    )
    assert row["status"] == "candidate_mapping_absent_requires_adjudication"
    assert row["authority"] == "unadjudicated_question"
    assert {
        question["candidate_type"] for question in row["missing_operation_questions"]
    } == {"computed_object"}


def test_consequence_relation_synthesis_is_typed_and_source_bound(tmp_path: Path) -> None:
    paper, code = _graphs(tmp_path)
    ledger = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    row = next(
        item
        for item in ledger["obligations"]
        if item["kind"] == "objective_derivative_alignment"
        and item["code_candidates"]
        and item["relation_synthesis"]["step_count"] > 2
    )
    steps = row["relation_synthesis"]["steps"]
    assert steps[0]["step_type"] == "paper_target"
    assert any(step["step_type"] == "code_operation" for step in steps)
    assert any(step["step_type"] == "code_relation" for step in steps)
    assert steps[-2]["step_type"] == "derived_consequence"
    assert steps[-1]["step_type"] == "review_falsifier"
    assert row["relation_synthesis"]["nonclaims"]
    assert "source relation chain" in row["consequence_question"]


def test_absence_questions_do_not_overclaim_unsearched_surfaces(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.md").write_text(
        "Table 2 reports the assembled statistic and artifact.\n", encoding="utf-8"
    )
    source = tmp_path / "source.json"
    paper = tmp_path / "paper.json"
    code = tmp_path / "code.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source)
    build_paper_claim_graph(source_graph_path=source, corpus_root=corpus, output_path=paper)
    build_code_artifact_graph(source_graph_path=source, corpus_root=corpus, output_path=code)
    ledger = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    row = next(item for item in ledger["obligations"] if item["kind"] == "output_assembly_alignment")
    assert row["absence_evidence"]["status"] == "compatible_operation_or_artifact_absent_from_bound_graph"
    assert row["missing_operation_questions"]
    assert all("bound graph" in item["nonclaim"] for item in row["missing_operation_questions"])
    assert "public or private" not in row["consequence_question"]
    assert validate_evidence_obligations(ledger)["accepted"] is True


def test_sidecar_relation_synthesis_preserves_observed_consequences(tmp_path: Path, mathdev_root: Path) -> None:
    paper, code = _graphs(tmp_path)
    sidecar_path = tmp_path / "sidecar.json"
    build_mathdev_sidecar(
        corpus_root=tmp_path / "corpus",
        mathdev_root=mathdev_root,
        output_path=sidecar_path,
    )
    ledger = generate_evidence_obligations(
        paper_graph_path=paper,
        code_graph_path=code,
        mathdev_sidecar_path=sidecar_path,
    )
    row = next(
        item
        for item in ledger["obligations"]
        if item.get("candidate_source") == "mathdev_sidecar"
    )
    steps = row["relation_synthesis"]["steps"]
    assert not any(step["step_type"] == "missing_operation" for step in steps)
    assert any(step["step_type"] == "observed_static_quantity" for step in steps)
    assert all(
        member["possible_consequence"] in row["consequence_question"]
        for member in row["candidate_provenance"]["members"][:3]
    )


def test_unmatched_code_surface_becomes_code_only_question(tmp_path: Path) -> None:
    paper, code = _graphs(tmp_path)
    ledger = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    rows = [
        row
        for row in ledger["obligations"]
        if row["kind"] == "code_only_artifact_protocol_package_risk"
    ]
    assert rows
    assert all(row["authority"] == "unadjudicated_question" for row in rows)
    assert all(row["code_only"] is True for row in rows)
    assert all(row["paper_node_id"] is None for row in rows)
    assert all(row["paper_source_anchor"] for row in rows)
    assert all("not a finding" in row["nonclaim_boundary"] for row in rows)


def test_large_code_only_relation_context_is_bounded_with_full_inventory(
    tmp_path: Path,
) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.md").write_text(
        "We prove that the estimator targets the stated objective.\n",
        encoding="utf-8",
    )
    calls = "".join(f"    operation_{index}(value)\n" for index in range(40))
    (corpus / "run.py").write_text(
        "def main(value):\n" + calls + "    return value\n",
        encoding="utf-8",
    )
    source = tmp_path / "source.json"
    paper = tmp_path / "paper.json"
    code = tmp_path / "code.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source)
    build_paper_claim_graph(source_graph_path=source, corpus_root=corpus, output_path=paper)
    build_code_artifact_graph(source_graph_path=source, corpus_root=corpus, output_path=code)
    ledger = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)

    row = next(
        item
        for item in ledger["obligations"]
        if item["kind"] == "code_only_artifact_protocol_package_risk"
        and item["code_candidates"][0]["name"] == "main"
    )
    assert row["relation_inventory"]["total_relation_count"] > 24
    assert row["relation_inventory"]["selected_relation_count"] == 24
    assert len(row["relation_context"]) == 24
    assert len(row["code_candidates"][0]["relations"]) == 24
    assert validate_evidence_obligations(ledger)["accepted"] is True


def test_paper_code_nomination_matches_inflectional_variants(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.md").write_text(
        "The method computes particle losses.\n", encoding="utf-8"
    )
    (corpus / "run.py").write_text(
        "def update_particle_loss(x):\n    return x\n", encoding="utf-8"
    )
    source = tmp_path / "source.json"
    paper = tmp_path / "paper.json"
    code = tmp_path / "code.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source)
    build_paper_claim_graph(
        source_graph_path=source, corpus_root=corpus, output_path=paper
    )
    build_code_artifact_graph(
        source_graph_path=source, corpus_root=corpus, output_path=code
    )
    ledger = generate_evidence_obligations(
        paper_graph_path=paper, code_graph_path=code
    )
    row = next(
        row
        for row in ledger["obligations"]
        if row["kind"] == "objective_derivative_alignment"
    )
    assert any("particle" in candidate["lexical_overlap"] for candidate in row["code_candidates"])


def test_queue_selection_records_and_preserves_coverage_categories(tmp_path: Path) -> None:
    paper, code = _graphs(tmp_path)
    ledger = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    for queue in ledger["review_queues"]:
        assert set(queue["required_coverage_categories"]) <= set(
            queue["selected_coverage_categories"]
        )
        assert len(queue["selected_obligation_ids"]) <= 12
    code_queue = next(
        queue
        for queue in ledger["review_queues"]
        if queue["kind"] == "code_only_artifact_protocol_package_risk"
    )
    assert all(
        category.startswith("code_only_surface:")
        for category in code_queue["required_coverage_categories"]
    )
    broken = copy.deepcopy(ledger)
    queue = broken["review_queues"][0]
    queue["selected_coverage_categories"] = []
    assert validate_evidence_obligations(broken)["accepted"] is False


def test_obligation_cli_build_and_validate(tmp_path: Path, capsys) -> None:
    paper, code = _graphs(tmp_path)
    output = tmp_path / "obligations.json"
    assert main(
        [
            "audit-replicate",
            "obligations-build",
            "--paper-graph",
            str(paper),
            "--code-graph",
            str(code),
            "--out",
            str(output),
        ]
    ) == 0
    assert "\"accepted\": true" in capsys.readouterr().out
    assert main(
        ["audit-replicate", "obligations-validate", "--ledger", str(output)]
    ) == 0
    assert "\"accepted\": true" in capsys.readouterr().out


def test_sidecar_nominations_are_translated_owned_and_source_bound(tmp_path: Path, mathdev_root: Path) -> None:
    paper, code = _graphs(tmp_path)
    corpus = tmp_path / "corpus"
    sidecar_path = tmp_path / "sidecar.json"
    build_mathdev_sidecar(
        corpus_root=corpus,
        mathdev_root=mathdev_root,
        output_path=sidecar_path,
    )
    legacy = generate_evidence_obligations(paper_graph_path=paper, code_graph_path=code)
    merged = generate_evidence_obligations(
        paper_graph_path=paper,
        code_graph_path=code,
        mathdev_sidecar_path=sidecar_path,
    )
    assert "mathdev_sidecar" not in legacy
    assert merged["mathdev_sidecar"]["sha256"]
    rows = [
        row
        for row in merged["obligations"]
        if row.get("candidate_source") == "mathdev_sidecar"
    ]
    assert rows
    assert len(rows) == merged["mathdev_sidecar"]["obligation_group_count"]
    assert len(rows) < merged["mathdev_sidecar"]["nomination_count"]
    assert sum(
        row["candidate_provenance"]["member_count"] for row in rows
    ) == merged["mathdev_sidecar"]["nomination_count"]
    assert all(row["authority"] == "unadjudicated_question" for row in rows)
    assert all(row["candidate_provenance"]["original_kind"] for row in rows)
    assert all(row["kind"] != row["candidate_provenance"]["original_kind"] for row in rows)
    assert all(
        len(
            {
                anchor.rsplit(":", 1)[0]
                for member in row["candidate_provenance"]["members"]
                for anchor in member["source_anchors"]
            }
        )
        == 1
        for row in rows
    )
    assert any(
        category.startswith("mathdev_sidecar:")
        for queue in merged["review_queues"]
        for category in queue["required_coverage_categories"]
    )
    assert validate_evidence_obligations(merged)["accepted"] is True

    tampered = copy.deepcopy(merged)
    grouped = next(
        row
        for row in tampered["obligations"]
        if row.get("candidate_source") == "mathdev_sidecar"
        and row["candidate_provenance"]["member_count"] > 1
    )
    grouped["candidate_provenance"]["members"][0]["question"] += " tampered"
    validation = validate_evidence_obligations(tampered)
    assert validation["accepted"] is False
    assert any("group_hash_invalid" in item for item in validation["errors"])


def test_sidecar_corpus_mismatch_is_rejected(tmp_path: Path, mathdev_root: Path) -> None:
    paper, code = _graphs(tmp_path)
    other = tmp_path / "other"
    _fixture(other)
    (other / "paper.md").write_text("A different corpus.\n", encoding="utf-8")
    sidecar_path = tmp_path / "sidecar.json"
    build_mathdev_sidecar(
        corpus_root=other,
        mathdev_root=mathdev_root,
        output_path=sidecar_path,
    )
    with pytest.raises(AuditContractError, match="corpus_binding_mismatch"):
        generate_evidence_obligations(
            paper_graph_path=paper,
            code_graph_path=code,
            mathdev_sidecar_path=sidecar_path,
        )
