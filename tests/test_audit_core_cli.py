from __future__ import annotations

import json
from pathlib import Path

import pytest


def _payload(capsys) -> dict:
    return json.loads(capsys.readouterr().out)


def test_compact_cli_run_status_validate_resume_and_report(
    tmp_path: Path, capsys
) -> None:
    from aipostdoc.cli import main

    run_dir = tmp_path / "bgs_core_run"
    assert main(
        [
            "audit-replicate",
            "run",
            "--case",
            "bgs-legacy-reviewed-v1",
            "--run-id",
            "cli-bgs-001",
            "--out",
            str(run_dir),
        ]
    ) == 0
    run = _payload(capsys)
    assert run["accepted"] is True
    assert run["status"] == "closed"
    assert run["case_plugin"] == "bgs-legacy-reviewed-v1"

    assert main(["audit-replicate", "status", str(run_dir)]) == 0
    status = _payload(capsys)
    assert status["schema_version"] == "audit_core_status.v1"
    assert status["completed_stages"][-1] == "closed"
    assert status["next_stage"] is None

    assert main(["audit-replicate", "validate", str(run_dir)]) == 0
    validation = _payload(capsys)
    assert validation["schema_version"] == "audit_core_validation.v1"
    assert validation["completed_stage_count"] == 9

    assert main(["audit-replicate", "resume", str(run_dir)]) == 0
    resume = _payload(capsys)
    assert resume["resumed"] is True
    assert resume["status"] == "closed"

    assert main(["audit-replicate", "report", str(run_dir)]) == 0
    report = _payload(capsys)
    assert report["report"]["stage_count"] == 9
    assert report["report"]["evidence_classes"] == ["reviewed_existing_evidence"]
    run_manifest = report["report"]["run_manifest"]
    assert run_manifest["git_commit"]
    assert run_manifest["git_provenance"]["commit"] == run_manifest["git_commit"]
    assert run_manifest["git_provenance"]["status"] in {
        "git_worktree_clean",
        "git_worktree_dirty",
    }
    assert run_manifest["environment"]["cpu_only"] is True
    assert run_manifest["wall_time_seconds"] >= 0.0
    assert run_manifest["plan_file"].startswith("docs/plans/")
    assert run_manifest["result_file"].endswith("T9_result.md")
    assert len(run_manifest["output_artifact_paths"]) == 9
    assert Path(report["report_paths"]["report"]).is_file()


def test_core_resume_repairs_event_state_lag_before_validation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from aipostdoc.audit import AuditRunStore, AuditWorkflow
    from aipostdoc.audit.cases import default_case_registry
    from aipostdoc.audit.service import resume_core_run

    plugin = default_case_registry().resolve("bgs-legacy-reviewed-v1")
    store = AuditRunStore.create(
        tmp_path / "lagged",
        run_id="lagged-bgs-001",
        paper_id=plugin.paper_id,
        paper_title=plugin.paper_title,
        case_plugin=plugin.plugin_id,
        nonclaims=plugin.evidence_contract.nonclaims,
        evidence_contract=plugin.evidence_contract,
    )
    workflow = AuditWorkflow(store, plugin.evidence_contract)
    real_write = store._write_state

    def fail_state_write(_state: dict) -> None:
        raise OSError("injected_materialized_state_lag")

    monkeypatch.setattr(store, "_write_state", fail_state_write)
    with pytest.raises(OSError, match="injected_materialized"):
        workflow.execute_next(plugin.adapter_for(workflow.next_stage()))
    monkeypatch.setattr(store, "_write_state", real_write)
    result = resume_core_run(store.root)
    assert result["accepted"] is True
    assert result["resumed"] is True
    assert result["status"] == "closed"
