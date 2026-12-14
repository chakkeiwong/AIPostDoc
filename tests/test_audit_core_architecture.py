from __future__ import annotations

import ast
from pathlib import Path

import pytest

from aipostdoc.audit import AuditRunStore, EvidenceContract, WorkflowStage
from aipostdoc.audit.compatibility import LEGACY_PUBLIC_FUNCTIONS


ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "src/aipostdoc/audit"


def test_target_neutral_core_has_no_case_names_or_reverse_legacy_import() -> None:
    forbidden = ("bgs", "aguiar", "gopinath", "born", "pfeifer")
    for path in CORE.rglob("*.py"):
        if "cases" in path.parts or "legacy" in path.parts:
            continue
        source = path.read_text(encoding="utf-8")
        lowered = source.lower()
        assert all(token not in lowered for token in forbidden), path
        tree = ast.parse(source)
        imports = [
            node.module
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.module
        ]
        assert "aipostdoc.audit_replicate" not in imports, path


def test_legacy_controller_is_a_thin_facade_with_no_reverse_imports() -> None:
    facade = ROOT / "src/aipostdoc/audit_replicate.py"
    facade_tree = ast.parse(facade.read_text(encoding="utf-8"))
    assert len(facade.read_text(encoding="utf-8").splitlines()) <= 75
    assert not any(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        for node in facade_tree.body
    )
    assert sum(isinstance(node, ast.ClassDef) for node in facade_tree.body) <= 1

    legacy_root = CORE / "legacy"
    implementation_functions = 0
    for path in legacy_root.glob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        implementation_functions += sum(
            isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            for node in tree.body
        )
        imports = {
            node.module
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.module
        }
        assert "aipostdoc.audit_replicate" not in imports, path
    assert implementation_functions >= 300


def test_legacy_public_compatibility_inventory_is_still_importable() -> None:
    import aipostdoc.audit_replicate as legacy

    assert all(callable(getattr(legacy, name, None)) for name in LEGACY_PUBLIC_FUNCTIONS)


def test_store_creates_compact_target_neutral_run(tmp_path: Path) -> None:
    contract = EvidenceContract(
        question="Question",
        baseline="Baseline",
        primary_criterion="Criterion",
        veto_diagnostics=("veto",),
        explanatory_diagnostics=(),
        nonclaims=("not_scientific_correctness",),
        artifact_roles=(),
    )
    store = AuditRunStore.create(
        tmp_path / "run",
        run_id="run-001",
        paper_id="paper-001",
        paper_title="A Test Paper",
        case_plugin="test-case",
        nonclaims=("not_scientific_correctness",),
        evidence_contract=contract,
    )
    assert store.state()["current_stage"] == WorkflowStage.INTAKE.value
    assert store.validate() == []
    assert store.manifest()["evidence_contract"] == contract.to_dict()
    assert {path.name for path in store.root.iterdir()} == {
        ".audit.lock",
        "artifacts.jsonl",
        "events.jsonl",
        "evidence",
        "manifest.json",
        "report",
        "state.json",
        "workspace",
    }


def test_evidence_contract_requires_vetoes_and_nonclaims() -> None:
    with pytest.raises(ValueError, match="veto_diagnostics"):
        EvidenceContract(
            question="Question",
            baseline="Baseline",
            primary_criterion="Criterion",
            veto_diagnostics=(),
            explanatory_diagnostics=(),
            nonclaims=("not_truth",),
            artifact_roles=(),
        )
