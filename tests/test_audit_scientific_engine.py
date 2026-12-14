from __future__ import annotations

import json
from pathlib import Path

import pytest

from aipostdoc.audit.scientific_engine import (
    ENGINE_STAGES,
    prepare_scientific_engine_run,
    validate_scientific_engine_run,
)
from aipostdoc.cli import main


def _fixture(root: Path) -> None:
    root.mkdir()
    (root / "paper.md").write_text(
        "Algorithm 1 first updates observation 1.\nThe experiment uses 100 particles and Table 1 reports a mean and standard deviation versus the baseline.\nProposition 2 assumes compact state and proves consistency of the objective.\n",
        encoding="utf-8",
    )
    (root / "run.py").write_text(
        "from pathlib import Path\nPARTICLES=50\ndef objective(x): return x.mean()\ndef update(x): return x+1\ndef main(): Path('table.csv').write_text('x')\n",
        encoding="utf-8",
    )
    (root / "test_run.py").write_text("def test_update(): assert True\n", encoding="utf-8")


def test_engine_preparation_is_resumable_and_stops_at_external_boundary(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    run = tmp_path / "run"
    _fixture(corpus)
    paused = prepare_scientific_engine_run(
        corpus_root=corpus, root=run, stop_after="paper_graph"
    )
    assert paused["status"] == "in_progress"
    assert paused["completed_stages"] == ["source_graph", "paper_graph"]
    resumed = prepare_scientific_engine_run(corpus_root=corpus, root=run)
    assert resumed["status"] == "awaiting_specialist_results"
    assert resumed["completed_stages"] == list(ENGINE_STAGES)
    assert resumed["external_boundary"]["controller_worker_launch_count"] == 0
    assert validate_scientific_engine_run(run, corpus_root=corpus)["accepted"] is True


def test_engine_validation_detects_tamper(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    run = tmp_path / "run"
    _fixture(corpus)
    prepare_scientific_engine_run(corpus_root=corpus, root=run)
    artifact = run / "artifacts/04_evidence_obligations.json"
    artifact.write_text("{}\n", encoding="utf-8")
    result = validate_scientific_engine_run(run, corpus_root=corpus)
    assert result["accepted"] is False
    assert "scientific_engine_artifact_hash_mismatch:evidence_obligations" in result["errors"]


def test_engine_manifest_records_no_worker_or_author_runtime(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    run = tmp_path / "run"
    _fixture(corpus)
    prepare_scientific_engine_run(corpus_root=corpus, root=run)
    manifest = json.loads((run / "manifest.json").read_text())
    assert manifest["author_code_execution"] is False
    assert manifest["external_worker_launch_count"] == 0
    assert manifest["environment"]["cpu_only"] is True


def test_no_sidecar_runs_preserve_stage_bytes_and_legacy_shape(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus"
    first = tmp_path / "run-first"
    second = tmp_path / "run-second"
    _fixture(corpus)
    prepare_scientific_engine_run(corpus_root=corpus, root=first)
    prepare_scientific_engine_run(corpus_root=corpus, root=second)

    first_manifest = json.loads((first / "manifest.json").read_text(encoding="utf-8"))
    second_manifest = json.loads((second / "manifest.json").read_text(encoding="utf-8"))
    assert "mathdev_sidecar_config" not in first_manifest
    assert "mathdev_sidecar" not in first_manifest["artifacts"]
    assert "--mathdev-root" not in first_manifest["command"]
    assert not (first / "artifacts/03b_mathdev_sidecar.json").exists()

    for stage in ENGINE_STAGES:
        relative_path = first_manifest["artifacts"][stage]["path"]
        assert first_manifest["artifacts"][stage]["sha256"] == second_manifest[
            "artifacts"
        ][stage]["sha256"]
        assert (first / relative_path).read_bytes() == (second / relative_path).read_bytes()


def test_scientific_engine_cli_prepare_and_validate(tmp_path: Path, capsys) -> None:
    corpus = tmp_path / "corpus"
    run = tmp_path / "run"
    _fixture(corpus)
    assert main(
        [
            "audit-replicate",
            "scientific-engine-prepare",
            "--corpus",
            str(corpus),
            "--out",
            str(run),
        ]
    ) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["status"] == "awaiting_specialist_results"
    assert main(
        [
            "audit-replicate",
            "scientific-engine-validate",
            "--run",
            str(run),
            "--corpus",
            str(corpus),
        ]
    ) == 0
    assert "\"accepted\": true" in capsys.readouterr().out


def test_optional_mathdev_sidecar_is_bound_and_resumable(tmp_path: Path, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    run = tmp_path / "run"
    _fixture(corpus)
    prepared = prepare_scientific_engine_run(
        corpus_root=corpus,
        root=run,
        mathdev_root=mathdev_root,
    )
    assert prepared["completed_stages"] == list(ENGINE_STAGES)
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    obligations = json.loads(
        (run / "artifacts/04_evidence_obligations.json").read_text(encoding="utf-8")
    )
    assert manifest["artifacts"]["mathdev_sidecar"]["sha256"]
    assert manifest["command"].endswith(f"--mathdev-root {mathdev_root}")
    assert obligations["mathdev_sidecar"]["sha256"] == manifest["artifacts"]["mathdev_sidecar"]["sha256"]
    resumed = prepare_scientific_engine_run(
        corpus_root=corpus,
        root=run,
        mathdev_root=mathdev_root,
    )
    assert resumed["status"] == "awaiting_specialist_results"
    with pytest.raises(RuntimeError, match="mathdev_mode_mismatch"):
        prepare_scientific_engine_run(corpus_root=corpus, root=run)

    manifest["command"] = manifest["command"].replace(
        f" --mathdev-root {mathdev_root}", ""
    )
    (run / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    invalid = validate_scientific_engine_run(run, corpus_root=corpus)
    assert invalid["accepted"] is False
    assert "scientific_engine_manifest_command_missing:--mathdev-root" in invalid["errors"]


def test_sidecar_scientific_artifacts_are_run_path_independent(tmp_path: Path, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    first = tmp_path / "run-first"
    second = tmp_path / "run-second"
    _fixture(corpus)
    prepare_scientific_engine_run(
        corpus_root=corpus, root=first, mathdev_root=mathdev_root
    )
    prepare_scientific_engine_run(
        corpus_root=corpus, root=second, mathdev_root=mathdev_root
    )

    for relative in (
        "artifacts/01_source_graph.json",
        "artifacts/02_paper_graph.json",
        "artifacts/03_code_graph.json",
        "artifacts/03b_mathdev_sidecar.json",
        "artifacts/04_evidence_obligations.json",
        "artifacts/05_specialist_packets.json",
    ):
        assert (first / relative).read_bytes() == (second / relative).read_bytes()


def test_scientific_engine_cli_accepts_optional_mathdev_root(tmp_path: Path, capsys, mathdev_root: Path) -> None:
    corpus = tmp_path / "corpus"
    run = tmp_path / "run"
    _fixture(corpus)
    assert main(
        [
            "audit-replicate",
            "scientific-engine-prepare",
            "--corpus",
            str(corpus),
            "--out",
            str(run),
            "--mathdev-root",
            str(mathdev_root),
        ]
    ) == 0
    assert json.loads(capsys.readouterr().out)["accepted"] is True
