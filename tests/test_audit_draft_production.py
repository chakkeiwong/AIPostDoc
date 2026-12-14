from __future__ import annotations

import json
from pathlib import Path

import pytest


def _json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _fixture(tmp_path: Path) -> tuple[Path, Path]:
    corpus = tmp_path / "corpus"
    corpus.mkdir(parents=True)
    paper = tmp_path / "paper.json"
    _json(
        paper,
        {
            "schema_version": "audit_paper_metadata.v1",
            "paper_id": "held-out-paper",
            "title": "A Held-Out Model",
            "authors": ["A. Researcher"],
            "year": 2024,
            "stable_identifiers": ["doi:10.0000/example"],
            "primary_source_ids": ["paper-source"],
        },
    )
    (corpus / "paper_notes.md").write_text(
        "# Model\n"
        "We assume beta is fixed at 0.99 in the baseline model.\n"
        "The equilibrium condition is $y_t = c_t + i_t$.\n"
        "Table 2 reports the target moment and Figure 1 reports responses.\n"
        "An alternative specification changes the persistence parameter.\n",
        encoding="utf-8",
    )
    (corpus / "model.mod").write_text("model; y = c + i; end;\n", encoding="utf-8")
    (corpus / "paper.pdf").write_bytes(b"%PDF-1.4\nfixture\n")
    return paper, corpus


def test_l2_draft_is_source_located_complete_and_non_promoting(tmp_path: Path) -> None:
    from aipostdoc.audit.draft import produce_scientific_draft, validate_scientific_draft

    paper, corpus = _fixture(tmp_path)
    out = tmp_path / "draft"
    result = produce_scientific_draft(paper_path=paper, corpus_root=corpus, root=out)
    assert result["accepted"] is True
    assert result["status"] == "complete"
    assert result["capability_level"] == "L2_draft_production"
    assert result["review_status"] == "draft_unreviewed"
    assert result["execution_performed"] is False
    assert result["exact_replication_eligible"] is False
    assert result["independent_scientific_review"] is False
    assert not (out / "audit_recipe.json").exists()

    science = json.loads((out / "drafts/03_scientific_inventory.json").read_text())
    assert science["equations"]
    assert science["assumptions"]
    assert all(":" in row["source_location"] for row in science["equations"])
    assert all(row["status"] == "draft_unreviewed" for row in science["equations"])
    targets = json.loads((out / "drafts/05_target_surfaces.json").read_text())
    assert targets["surfaces"]
    assert targets["same_object_targets"] == []
    runtime = json.loads((out / "drafts/07_runtime_contract.json").read_text())
    assert runtime["commands"] == []
    assert runtime["execution_authorized"] is False
    report = (out / "drafts/08_report.md").read_text()
    assert "draft_unreviewed" in report
    assert "No code was executed" in report
    assert validate_scientific_draft(out)["accepted"] is True


def test_l2_draft_resumes_at_producer_boundaries_without_rewriting(tmp_path: Path) -> None:
    from aipostdoc.audit.draft import produce_scientific_draft

    paper, corpus = _fixture(tmp_path)
    out = tmp_path / "draft"
    first = produce_scientific_draft(
        paper_path=paper,
        corpus_root=corpus,
        root=out,
        stop_after="scientific_inventory",
    )
    assert first["status"] == "active"
    assert first["next_producer"] == "code_alignment"
    source_bytes = (out / "drafts/01_source_inventory.json").read_bytes()

    resumed = produce_scientific_draft(paper_path=paper, corpus_root=corpus, root=out)
    assert resumed["status"] == "complete"
    assert (out / "drafts/01_source_inventory.json").read_bytes() == source_bytes
    assert len(resumed["completed_producers"]) == 8


def test_l2_draft_rejects_source_drift_and_artifact_tamper(tmp_path: Path) -> None:
    from aipostdoc.audit.domain import AuditContractError
    from aipostdoc.audit.draft import produce_scientific_draft

    paper, corpus = _fixture(tmp_path)
    drift_out = tmp_path / "drift"
    produce_scientific_draft(
        paper_path=paper,
        corpus_root=corpus,
        root=drift_out,
        stop_after="source_inventory",
    )
    (corpus / "paper_notes.md").write_text("changed\n", encoding="utf-8")
    with pytest.raises(AuditContractError, match="draft_resume_input_drift"):
        produce_scientific_draft(paper_path=paper, corpus_root=corpus, root=drift_out)

    paper2, corpus2 = _fixture(tmp_path / "second")
    tamper_out = tmp_path / "tamper"
    produce_scientific_draft(
        paper_path=paper2,
        corpus_root=corpus2,
        root=tamper_out,
        stop_after="source_inventory",
    )
    (tamper_out / "drafts/01_source_inventory.json").write_text("{}\n")
    with pytest.raises(AuditContractError, match="draft_artifact_hash_mismatch"):
        produce_scientific_draft(paper_path=paper2, corpus_root=corpus2, root=tamper_out)


def test_l2_draft_cli_can_pause_and_resume(tmp_path: Path, capsys) -> None:
    from aipostdoc.cli import main

    paper, corpus = _fixture(tmp_path)
    out = tmp_path / "draft"
    assert main(
        [
            "audit-replicate",
            "draft",
            "--paper",
            str(paper),
            "--corpus",
            str(corpus),
            "--out",
            str(out),
            "--stop-after",
            "technical_reading",
        ]
    ) == 0
    paused = json.loads(capsys.readouterr().out)
    assert paused["next_producer"] == "scientific_inventory"
    assert main(
        [
            "audit-replicate",
            "draft",
            "--paper",
            str(paper),
            "--corpus",
            str(corpus),
            "--out",
            str(out),
        ]
    ) == 0
    assert json.loads(capsys.readouterr().out)["status"] == "complete"


def test_l2_draft_bundle_cannot_enter_executable_manifest_path(tmp_path: Path) -> None:
    from aipostdoc.audit.domain import AuditContractError
    from aipostdoc.audit.draft import produce_scientific_draft
    from aipostdoc.audit.service import run_manifest

    paper, corpus = _fixture(tmp_path)
    draft = tmp_path / "draft"
    produce_scientific_draft(paper_path=paper, corpus_root=corpus, root=draft)
    with pytest.raises(AuditContractError, match="research_recipe_missing"):
        run_manifest(
            paper_path=paper,
            corpus_root=draft,
            root=tmp_path / "run",
        )


def test_l2_draft_recovers_after_artifact_write_before_state_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import aipostdoc.audit.draft as draft_module

    paper, corpus = _fixture(tmp_path)
    out = tmp_path / "draft"
    real_write_json = draft_module._write_json
    state_write_attempts = 0

    def interrupt_first_producer_state(path: Path, payload: dict) -> None:
        nonlocal state_write_attempts
        if path.name == "state.json" and payload.get("completed_producers"):
            state_write_attempts += 1
            if state_write_attempts == 1:
                raise OSError("injected_state_commit_interruption")
        real_write_json(path, payload)

    monkeypatch.setattr(draft_module, "_write_json", interrupt_first_producer_state)
    with pytest.raises(OSError, match="injected_state_commit"):
        draft_module.produce_scientific_draft(
            paper_path=paper,
            corpus_root=corpus,
            root=out,
        )
    monkeypatch.setattr(draft_module, "_write_json", real_write_json)
    result = draft_module.produce_scientific_draft(
        paper_path=paper,
        corpus_root=corpus,
        root=out,
    )
    assert result["accepted"] is True
    assert result["status"] == "complete"
