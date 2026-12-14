from __future__ import annotations

import json
from pathlib import Path

from aipostdoc.audit import (
    AuditRunStore,
    AuditWorkflow,
    EvidenceContract,
    ScientificOutcome,
    WorkflowStage,
    build_run_report,
    write_run_report,
)
from aipostdoc.audit.adapters import ReviewedEvidenceAdapter
from aipostdoc.audit.domain import EvidenceClass


def test_frozen_reviewed_evidence_reaches_state_derived_limited_close(
    tmp_path: Path,
) -> None:
    source = tmp_path / "reviewed_package.json"
    source.write_text(
        json.dumps(
            {
                "schema_version": "reviewed_package.v1",
                "accepted": True,
                "nonclaims": ["not_fresh_replication"],
            },
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    contract = EvidenceContract(
        question="Can reviewed evidence reach a truthful limited close?",
        baseline="Frozen reviewed package",
        primary_criterion="All generic stages accept source-hashed evidence",
        veto_diagnostics=("source_hash_mismatch",),
        explanatory_diagnostics=("stage_count",),
        nonclaims=("not_fresh_replication", "not_product_ready"),
        artifact_roles=("reviewed_stage_receipt",),
        completion_outcome=ScientificOutcome.BEST_AVAILABLE_RECONSTRUCTION,
    )
    store = AuditRunStore.create(
        tmp_path / "run",
        run_id="generic-close-001",
        paper_id="paper-001",
        paper_title="A Reviewed Paper",
        case_plugin="reviewed-package-test",
        nonclaims=("not_fresh_replication", "not_product_ready"),
        evidence_contract=contract,
    )
    workflow = AuditWorkflow(store, contract)
    for stage in WorkflowStage:
        adapter = ReviewedEvidenceAdapter(
            adapter_id=f"reviewed-{stage.value}-v1",
            stage=stage,
            sources={"reviewed_package": source},
            diagnostics={"source_validation": "accepted"},
            nonclaims=("not_fresh_replication", "not_product_ready"),
            evidence_class=EvidenceClass.REVIEWED_EXISTING_EVIDENCE,
        )
        workflow.execute_next(adapter)

    assert workflow.next_stage() is None
    assert store.state()["status"] == "closed"
    assert store.state()["outcome"] == "best_available_reconstruction"
    assert store.validate() == []
    report = build_run_report(store)
    assert report["stage_count"] == 9
    assert report["artifact_count"] == 9
    assert report["evidence_classes"] == ["reviewed_existing_evidence"]
    assert report["decision_table"]["veto_diagnostic_status"] == "passed"
    paths = write_run_report(store)
    assert set(paths) == {"report", "close_record", "integrity"}
    assert json.loads(paths["report"].read_text(encoding="utf-8")) == report
    assert "not_fresh_replication" in paths["close_record"].read_text(encoding="utf-8")
