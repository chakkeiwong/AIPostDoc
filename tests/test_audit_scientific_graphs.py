from __future__ import annotations

import copy
from pathlib import Path

from aipostdoc.audit.scientific_graphs import (
    build_code_artifact_graph,
    build_paper_claim_graph,
    validate_code_artifact_graph,
    validate_paper_claim_graph,
)
from aipostdoc.audit.source_graph import build_normalized_source_graph
from aipostdoc.audit.store import canonical_json_bytes
from aipostdoc.cli import main


def _fixture(root: Path) -> None:
    root.mkdir()
    (root / "paper.md").write_text(
        "# Method\n"
        "We prove that the estimator targets the stated objective under Assumption 1.\n"
        "Algorithm 1 first initializes the state, then updates each observation.\n"
        "Table 1 reports the mean and standard deviation versus the baseline using 100 particles.\n",
        encoding="utf-8",
    )
    (root / "driver.py").write_text(
        "from pathlib import Path\n"
        "PARTICLES = 50\n"
        "def update(state):\n    return state + 1\n"
        "def main():\n    data = Path('data.csv').read_text()\n    Path('out/table.csv').write_text(data)\n",
        encoding="utf-8",
    )
    (root / "test_driver.py").write_text("def test_update():\n    assert True\n", encoding="utf-8")


def test_paper_and_code_graphs_are_deterministic_and_typed(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    source_path = tmp_path / "source.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source_path)
    paper = build_paper_claim_graph(source_graph_path=source_path, corpus_root=corpus)
    code = build_code_artifact_graph(source_graph_path=source_path, corpus_root=corpus)
    assert canonical_json_bytes(paper) == canonical_json_bytes(
        build_paper_claim_graph(source_graph_path=source_path, corpus_root=corpus)
    )
    assert validate_paper_claim_graph(paper)["accepted"] is True
    assert validate_code_artifact_graph(code)["accepted"] is True
    paper_types = {kind for row in paper["nodes"] for kind in row["candidate_types"]}
    assert {"claimed_target", "assumption", "algorithm_step", "reported_result", "comparison", "uncertainty", "experiment"} <= paper_types
    code_types = {row["candidate_type"] for row in code["nodes"]}
    assert {"parameter_or_default", "state_update", "entrypoint", "data_read", "artifact_write", "test"} <= code_types
    assert all(row["asserted_as_fact"] is False for row in paper["nodes"])
    assert all(row["runtime_status"] == "not_executed" for row in code["nodes"])
    relation_types = {row["relation_type"] for row in code["relations"]}
    assert {
        "contains_operation",
        "invokes",
        "reads_data",
        "writes_artifact",
        "returns",
    } <= relation_types
    assert all(
        row["review_status"] == "static_source_observation"
        and row["runtime_status"] == "not_executed"
        for row in code["relations"]
    )


def test_python_relations_connect_assignment_condition_call_and_return(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.md").write_text(
        "The algorithm computes a loss and reports the result.\n", encoding="utf-8"
    )
    (corpus / "run.py").write_text(
        "def compute(values):\n"
        "    estimate = summarize(values)\n"
        "    if estimate > 0:\n"
        "        save_result(estimate)\n"
        "    return estimate\n",
        encoding="utf-8",
    )
    source_path = tmp_path / "source.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source_path)
    code = build_code_artifact_graph(
        source_graph_path=source_path, corpus_root=corpus
    )

    relation_types = {row["relation_type"] for row in code["relations"]}
    assert {
        "assigns_from",
        "condition_depends_on",
        "derives_from_call",
        "returns",
    } <= relation_types
    derived = next(
        row for row in code["relations"] if row["relation_type"] == "derives_from_call"
    )
    assert derived["target_ref"] == "summarize"
    assert derived["source_anchor"] == "run.py:2"


def test_graph_validation_rejects_fact_and_runtime_promotion(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    source_path = tmp_path / "source.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source_path)
    paper = build_paper_claim_graph(source_graph_path=source_path, corpus_root=corpus)
    broken = copy.deepcopy(paper)
    broken["nodes"][0]["asserted_as_fact"] = True
    assert any("candidate_promoted" in item for item in validate_paper_claim_graph(broken)["errors"])
    code = build_code_artifact_graph(source_graph_path=source_path, corpus_root=corpus)
    broken_code = copy.deepcopy(code)
    broken_code["nodes"][0]["runtime_status"] = "passed"
    assert any("runtime_overclaim" in item for item in validate_code_artifact_graph(broken_code)["errors"])
    broken_relation = copy.deepcopy(code)
    broken_relation["relations"][0]["runtime_status"] = "passed"
    assert any(
        "relation_runtime_overclaim" in item
        for item in validate_code_artifact_graph(broken_relation)["errors"]
    )


def test_binary_paper_is_preserved_as_unresolved(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.pdf").write_bytes(b"%PDF-1.4\x00binary")
    source_path = tmp_path / "source.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source_path)
    paper = build_paper_claim_graph(source_graph_path=source_path, corpus_root=corpus)
    assert paper["nodes"] == []
    assert paper["unresolved"] == [
        {"path": "paper.pdf", "reason": "binary_scholarly_source_requires_external_text_extraction"}
    ]


def test_form_feed_does_not_shift_physical_source_anchors(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    paper_path = corpus / "paper.txt"
    paper_path.write_text(
        "First algorithm step.\n\fSecond experiment uses 10 particles.\n",
        encoding="utf-8",
    )
    source_path = tmp_path / "source.json"
    source = build_normalized_source_graph(
        corpus_root=corpus, output_path=source_path
    )
    paper = build_paper_claim_graph(
        source_graph_path=source_path, corpus_root=corpus
    )

    file_row = source["files"][0]
    assert file_row["line_count"] == 2
    assert {row["start_line"] for row in paper["nodes"]} == {1, 2}
    assert all(row["end_line"] <= file_row["line_count"] for row in paper["nodes"])


def test_scientific_graph_cli_build_and_validate(tmp_path: Path, capsys) -> None:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    source_path = tmp_path / "source.json"
    paper_path = tmp_path / "paper.json"
    code_path = tmp_path / "code.json"
    build_normalized_source_graph(corpus_root=corpus, output_path=source_path)
    for operation, output in (("paper-graph-build", paper_path), ("code-graph-build", code_path)):
        assert main(
            [
                "audit-replicate",
                operation,
                "--source-graph",
                str(source_path),
                "--corpus",
                str(corpus),
                "--out",
                str(output),
            ]
        ) == 0
        assert "\"accepted\": true" in capsys.readouterr().out
        assert main(
            ["audit-replicate", "scientific-graph-validate", "--graph", str(output)]
        ) == 0
        assert "\"accepted\": true" in capsys.readouterr().out
