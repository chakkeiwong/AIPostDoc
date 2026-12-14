from __future__ import annotations

import copy
from pathlib import Path

import pytest

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.source_graph import (
    build_normalized_source_graph,
    validate_normalized_source_graph,
)
from aipostdoc.audit.store import canonical_json_bytes
from aipostdoc.cli import main


def _fixture(root: Path) -> None:
    (root / "paper").mkdir(parents=True)
    (root / "paper" / "paper.tex").write_text(
        "\\section{Method}\n\\input{appendix}\n\\label{eq:target}\n",
        encoding="utf-8",
    )
    (root / "code").mkdir()
    (root / "code" / "driver.py").write_text(
        "import json\nfrom pathlib import Path\n\ndef run(path):\n    data = Path(path).read_text()\n    Path('out/table.csv').write_text(data)\n    return json.loads(data)\n",
        encoding="utf-8",
    )
    (root / "code" / "model.m").write_text(
        "function y = model(x)\ny = x;\nsave('result.mat', 'y');\nend\n",
        encoding="utf-8",
    )
    (root / "code" / "analysis.R").write_text(
        "fit <- function(x) x\nd <- read.csv('data.csv')\nwrite.csv(d, 'out.csv')\n",
        encoding="utf-8",
    )
    (root / "code" / "model.jl").write_text(
        "using CSV\ninclude(\"helper.jl\")\nfunction fit(x)\n x\nend\n",
        encoding="utf-8",
    )
    (root / "code" / "run.sh").write_text(
        "#!/bin/sh\n. ./env.sh\npython driver.py > result.txt\n",
        encoding="utf-8",
    )
    (root / "code" / "model.mod").write_text(
        "var y;\nparameters rho;\nmodel;\ny = rho*y(-1);\nend;\n",
        encoding="utf-8",
    )
    (root / "README.md").write_text("# Reproduction\n[paper](paper/paper.tex)\n", encoding="utf-8")
    (root / "config.yaml").write_text("seed: 42\n", encoding="utf-8")
    (root / "data.csv").write_text("x,y\n1,2\n", encoding="utf-8")
    (root / "weights.bin").write_bytes(b"\x00\x01\x02")


def test_source_graph_covers_mixed_languages_and_is_deterministic(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    first = build_normalized_source_graph(corpus_root=corpus)
    second = build_normalized_source_graph(corpus_root=corpus)
    assert canonical_json_bytes(first) == canonical_json_bytes(second)
    assert first["file_count"] == 11
    languages = {row["language"] for row in first["files"]}
    assert {"python", "matlab_or_octave", "r", "julia", "shell", "latex", "markdown", "yaml", "tabular", "dynare", "unknown"} <= languages
    relations = {row["relation_type"] for row in first["edges"]}
    assert {"contains", "imports", "includes", "reads", "writes", "calls", "links"} <= relations
    assert any(row["reason"] == "binary_or_undecodable_file" for row in first["unresolved_relations"])
    assert validate_normalized_source_graph(first, corpus_root=corpus)["accepted"] is True


def test_source_graph_rejects_dangling_edges_and_path_escape(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    graph = build_normalized_source_graph(corpus_root=corpus)
    broken = copy.deepcopy(graph)
    broken["edges"][0]["target_node_id"] = "missing-node"
    broken["edges"][0]["target_ref"] = None
    result = validate_normalized_source_graph(broken)
    assert any("target_dangling" in error for error in result["errors"])
    broken = copy.deepcopy(graph)
    broken["files"][0]["path"] = "../escape"
    assert any("path_invalid" in error for error in validate_normalized_source_graph(broken)["errors"])


def test_source_graph_detects_corpus_drift(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    graph = build_normalized_source_graph(corpus_root=corpus)
    (corpus / "README.md").write_text("changed\n", encoding="utf-8")
    result = validate_normalized_source_graph(graph, corpus_root=corpus)
    assert result["accepted"] is False
    assert "source_graph_corpus_file_hash_mismatch:README.md" in result["errors"]


def test_source_graph_output_is_idempotent_and_outside_corpus(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    output = tmp_path / "graph.json"
    first = build_normalized_source_graph(corpus_root=corpus, output_path=output)
    second = build_normalized_source_graph(corpus_root=corpus, output_path=output)
    assert first["output_sha256"] == second["output_sha256"]
    output.write_text("{}", encoding="utf-8")
    with pytest.raises(FileExistsError, match="different_content"):
        build_normalized_source_graph(corpus_root=corpus, output_path=output)
    with pytest.raises(AuditContractError, match="outside_corpus"):
        build_normalized_source_graph(corpus_root=corpus, output_path=corpus / "graph.json")


def test_python_syntax_error_is_unresolved_not_dropped(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "bad.py").write_text("def broken(:\n", encoding="utf-8")
    graph = build_normalized_source_graph(corpus_root=corpus)
    assert graph["file_count"] == 1
    assert graph["unresolved_relations"][0]["reason"] == "python_syntax_error"


@pytest.mark.parametrize(
    ("content", "expected_line_count"),
    [
        ("", 0),
        ("one", 1),
        ("one\n", 1),
        ("one\ntwo", 2),
        ("one\r\ntwo\r\n", 2),
        ("one\n\ntwo\n", 3),
    ],
)
def test_source_graph_uses_physical_lf_line_counts(
    tmp_path: Path, content: str, expected_line_count: int
) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "source.txt").write_bytes(content.encode("utf-8"))

    graph = build_normalized_source_graph(corpus_root=corpus)

    assert graph["files"][0]["line_count"] == expected_line_count


def test_source_graph_cli_build_and_validate(tmp_path: Path, capsys) -> None:
    corpus = tmp_path / "corpus"
    _fixture(corpus)
    output = tmp_path / "graph.json"
    assert main(
        [
            "audit-replicate",
            "source-graph-build",
            "--corpus",
            str(corpus),
            "--out",
            str(output),
        ]
    ) == 0
    assert "\"accepted\": true" in capsys.readouterr().out
    assert main(
        [
            "audit-replicate",
            "source-graph-validate",
            "--graph",
            str(output),
            "--corpus",
            str(corpus),
        ]
    ) == 0
    assert "\"accepted\": true" in capsys.readouterr().out
