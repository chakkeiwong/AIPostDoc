from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.mathdev_sidecar import (
    build_mathdev_sidecar,
    project_mathdev_sidecar_candidate,
    validate_mathdev_sidecar,
)
from aipostdoc.audit.store import canonical_json_bytes
from aipostdoc.cli import main


def _corpus(root: Path) -> None:
    root.mkdir()
    (root / "paper.txt").write_text(
        "The objective is objective = solve(covariance, innovation).\n"
        "The algorithm updates the first observation.\n",
        encoding="utf-8",
    )
    (root / "kernel.py").write_text(
        "import tensorflow as tf\n"
        "@tf.custom_gradient\n"
        "def transport(x):\n"
        "    def grad(d_transport):\n"
        "        d_transport = tf.clip_by_value(d_transport, -1., 1.)\n"
        "        return d_transport\n"
        "    return x, grad\n\n"
        "def stop_condition(continue_):\n"
        "    return tf.reduce_all(continue_)\n\n"
        "def write_table(frame):\n"
        "    frame.to_latex('./tables/result.tex')\n\n"
        "def objective(covariance):\n"
        "    return covariance\n",
        encoding="utf-8",
    )
    (root / "state.py").write_text(
        "def apply(state, matrix):\n"
        "    outputs = {}\n"
        "    for state_name in state.ADDITIONAL_STATE_VARIABLES:\n"
        "        state_value = getattr(state, state_name)\n"
        "        transported = matmul(matrix, state.particles)\n"
        "        outputs[state_name] = transported\n"
        "    return outputs\n",
        encoding="utf-8",
    )


def _precision_corpus(root: Path) -> None:
    root.mkdir()
    (root / "kernel.py").write_text(
        "import tensorflow as tf\n"
        "def in_memory(array, index, value):\n"
        "    return array.write(index, value)\n\n"
        "def render_only(frame):\n"
        "    return frame.to_latex()\n\n"
        "@tf.custom_gradient\n"
        "def transform(x):\n"
        "    clipped_forward = tf.clip_by_value(x, -1., 1.)\n"
        "    def grad(upstream):\n"
        "        return tf.clip_by_value(upstream, -1., 1.)\n"
        "    return clipped_forward, grad\n\n"
        "def persist(frame, path):\n"
        "    frame.to_csv(path)\n",
        encoding="utf-8",
    )


def test_sidecar_is_deterministic_source_bound_and_unadjudicated(tmp_path: Path, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    _corpus(corpus)
    first = build_mathdev_sidecar(corpus_root=corpus, mathdev_root=mathdev_root)
    second = build_mathdev_sidecar(corpus_root=corpus, mathdev_root=mathdev_root)
    assert canonical_json_bytes(first) == canonical_json_bytes(second)
    assert validate_mathdev_sidecar(first, corpus_root=corpus, mathdev_root=mathdev_root)["accepted"] is True
    kinds = {row["kind"] for row in first["nominations"]}
    assert {
        "batch_reduction_termination_question",
        "custom_gradient_clipping_question",
        "loop_variable_state_source_question",
        "output_directory_precondition_question",
    } <= kinds
    assert first["diagnostics"]["equation_code"]
    assert all(
        row["candidate_status"]
        == "raw_diagnostic_unreviewed_no_authenticated_binding"
        for row in first["diagnostics"]["equation_code"]
    )
    assert first["author_code_execution"] is False
    assert first["temporal_binding_invented"] is False
    assert all(row["authority"] == "unadjudicated_question" for row in first["nominations"])
    assert all("severity" not in row and "verdict" not in row for row in first["nominations"])
    assert all(row["source_anchors"] for row in first["nominations"])
    assert first["dependency"]["git_commit"]
    assert all(
        Path(row["origin"]).parent == mathdev_root / "src/mathdevmcp"
        for row in first["dependency"]["modules"]
    )


def test_sidecar_syntax_error_abstains(tmp_path: Path, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "broken.py").write_text("def broken(:\n", encoding="utf-8")
    result = build_mathdev_sidecar(corpus_root=corpus, mathdev_root=mathdev_root)
    assert result["abstentions"][0]["reason"] == "mathdev_ast_inconclusive"
    assert result["nominations"] == []


def test_sidecar_validation_rejects_tamper_and_promotion(tmp_path: Path, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    _corpus(corpus)
    result = build_mathdev_sidecar(corpus_root=corpus, mathdev_root=mathdev_root)
    broken = copy.deepcopy(result)
    broken["nominations"][0]["severity"] = "critical"
    broken["nominations"][0]["authority"] = "source_proven_finding"
    validation = validate_mathdev_sidecar(broken, corpus_root=corpus, mathdev_root=mathdev_root)
    assert validation["accepted"] is False
    assert any("authority_overclaim" in item for item in validation["errors"])
    assert any("premature_finding_fields" in item for item in validation["errors"])

    broken_origin = copy.deepcopy(result)
    broken_origin["dependency"]["modules"][0]["origin"] = "/tmp/installed/mathdevmcp.py"
    origin_validation = validate_mathdev_sidecar(broken_origin, corpus_root=corpus)
    assert origin_validation["accepted"] is False
    assert "mathdev_sidecar_dependency_module_origins_invalid" in origin_validation["errors"]

    broken_identity = copy.deepcopy(result)
    broken_identity["nominations"][0]["question"] += " Changed after generation."
    validation = validate_mathdev_sidecar(
        broken_identity, corpus_root=corpus, mathdev_root=mathdev_root
    )
    assert validation["accepted"] is False
    assert any("nomination_id_mismatch" in item for item in validation["errors"])

    broken_dependency = copy.deepcopy(result)
    broken_dependency["dependency"]["git_commit"] = "0" * 40
    validation = validate_mathdev_sidecar(
        broken_dependency, corpus_root=corpus, mathdev_root=mathdev_root
    )
    assert validation["accepted"] is False
    assert "mathdev_sidecar_dependency_commit_not_pinned" in validation["errors"]


def test_sidecar_excludes_in_memory_writes_and_forward_clips(tmp_path: Path, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    _precision_corpus(corpus)
    result = build_mathdev_sidecar(corpus_root=corpus, mathdev_root=mathdev_root)
    output_rows = [
        row
        for row in result["nominations"]
        if row["kind"] == "output_directory_precondition_question"
    ]
    gradient_rows = [
        row
        for row in result["nominations"]
        if row["kind"] == "custom_gradient_clipping_question"
    ]
    assert len(output_rows) == 1
    assert "to_csv" in output_rows[0]["source_excerpt"]
    assert len(gradient_rows) == 1
    assert "upstream" in gradient_rows[0]["source_excerpt"]


def test_candidate_projection_preserves_diagnostic_authority(tmp_path: Path, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    _corpus(corpus)
    result = build_mathdev_sidecar(corpus_root=corpus, mathdev_root=mathdev_root)
    candidate = project_mathdev_sidecar_candidate(result)
    assert candidate["findings"]
    assert all(row["severity"] == "not_adjudicated" for row in candidate["findings"])
    assert all(row["verdict"] == "unadjudicated_question" for row in candidate["findings"])


def test_sidecar_rejects_missing_dependency(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    _corpus(corpus)
    checkout = tmp_path / "mathdev"
    checkout.mkdir()
    with pytest.raises(AuditContractError, match="module_missing"):
        build_mathdev_sidecar(corpus_root=corpus, mathdev_root=checkout)


def test_sidecar_form_feed_uses_physical_line_count(tmp_path: Path, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper.txt").write_text(
        "First algorithm step.\n\fSecond experiment uses 10 particles.\n",
        encoding="utf-8",
    )
    (corpus / "run.py").write_text("def run():\n    return 1\n", encoding="utf-8")
    result = build_mathdev_sidecar(corpus_root=corpus, mathdev_root=mathdev_root)
    rows = {row["path"]: row for row in result["source_inventory"]}
    assert rows["paper.txt"]["line_count"] == 2


def test_sidecar_cli_build_and_validate(tmp_path: Path, capsys, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    output = tmp_path / "sidecar.json"
    _corpus(corpus)
    assert main(
        [
            "audit-replicate",
            "mathdev-sidecar-build",
            "--corpus",
            str(corpus),
            "--mathdev-root",
            str(mathdev_root),
            "--out",
            str(output),
        ]
    ) == 0
    assert json.loads(capsys.readouterr().out)["accepted"] is True
    assert main(
        [
            "audit-replicate",
            "mathdev-sidecar-validate",
            "--artifact",
            str(output),
            "--corpus",
            str(corpus),
            "--mathdev-root",
            str(mathdev_root),
        ]
    ) == 0
    assert json.loads(capsys.readouterr().out)["accepted"] is True
