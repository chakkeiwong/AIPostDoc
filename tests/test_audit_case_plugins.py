from __future__ import annotations

from pathlib import Path

from aipostdoc.audit import AuditRunStore, AuditWorkflow, WorkflowStage, build_run_report
from aipostdoc.audit.cases import default_case_registry
from aipostdoc.audit.cases.bgs_legacy import LegacyBGSFacade


def _run_plugin(tmp_path: Path, plugin_id: str) -> dict:
    plugin = default_case_registry().resolve(plugin_id)
    store = AuditRunStore.create(
        tmp_path / plugin_id,
        run_id=f"run-{plugin_id}",
        paper_id=plugin.paper_id,
        paper_title=plugin.paper_title,
        case_plugin=plugin.plugin_id,
        nonclaims=plugin.evidence_contract.nonclaims,
        evidence_contract=plugin.evidence_contract,
    )
    workflow = AuditWorkflow(store, plugin.evidence_contract)
    for stage in WorkflowStage:
        workflow.execute_next(plugin.adapter_for(stage))
    assert store.validate() == []
    return build_run_report(store)


def test_default_registry_exposes_three_isolated_case_plugins() -> None:
    registry = default_case_registry()
    assert registry.plugin_ids() == (
        "aguiar-gopinath-reviewed-v1",
        "bgs-legacy-reviewed-v1",
        "born-pfeifer-reviewed-v1",
    )


def test_legacy_bgs_public_facade_remains_callable_and_generic_close_passes(
    tmp_path: Path,
) -> None:
    assert callable(LegacyBGSFacade.resolve("initialize_audit_replicate_run"))
    report = _run_plugin(tmp_path, "bgs-legacy-reviewed-v1")
    assert report["status"] == "closed"
    assert report["scientific_outcome"] == "best_available_reconstruction"
    assert report["evidence_classes"] == ["reviewed_existing_evidence"]
    assert "not_fresh_bgs_replication" in report["nonclaims"]


def test_born_pfeifer_and_aguiar_use_same_core_with_case_nonclaims(
    tmp_path: Path,
) -> None:
    born = _run_plugin(tmp_path, "born-pfeifer-reviewed-v1")
    aguiar = _run_plugin(tmp_path, "aguiar-gopinath-reviewed-v1")
    assert born["stage_count"] == aguiar["stage_count"] == 9
    assert born["scientific_outcome"] == aguiar["scientific_outcome"] == (
        "best_available_reconstruction"
    )
    assert "not_fresh_born_pfeifer_execution" in born["nonclaims"]
    assert "not_current_full_package_manifest_closure" in born["nonclaims"]
    assert "not_raw_mat_extraction_reproduced" in aguiar["nonclaims"]
    assert "reviewed_existing_evidence" in aguiar["evidence_classes"]
    assert any(
        artifact["role"] == "decision_rule_replay_witness"
        for artifact in aguiar["artifacts"]
    )
