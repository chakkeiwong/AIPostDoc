from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14"
TARGET = CORPUS / "06_equation_inventory/table5_complete_printed_target.json"
PACKAGE = CORPUS / "03_code_and_replication_sources/aguiar_gopinath_author_package_2006"
DIAGNOSTIC = CORPUS / "08_foundation_model/theoretical_moments/aguiar_gopinath_historical_operator_diagnostic.py"
GIT_ATTRIBUTES = ROOT / ".gitattributes"


def _load_diagnostic():
    spec = importlib.util.spec_from_file_location("aguiar_historical_operator_test", DIAGNOSTIC)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_complete_table5_target_has_all_160_printed_cells() -> None:
    target = json.loads(TARGET.read_text(encoding="utf-8"))
    assert target["columns"] == ["data", "specification_1", "specification_2", "specification_3"]
    assert [panel["panel_id"] for panel in target["panels"]] == ["A", "B"]
    rows = [row for panel in target["panels"] for row in panel["rows"]]
    assert len(rows) == 20
    assert sum(len(row["points"]) for row in rows) == 80
    assert sum(len(row["standard_errors"]) for row in rows) == 80
    assert target["printed_cell_count"] == 160


def test_recovered_author_package_hashes_and_nonexecution_boundary() -> None:
    manifest = json.loads((PACKAGE / "package_manifest.json").read_text(encoding="utf-8"))
    for artifact in manifest["artifacts"]:
        path = PACKAGE / artifact["path"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == artifact["sha256"]
    assert manifest["execution_status"] == "not_executed"
    assert "byte_identical_historical_runtime" in manifest["nonclaims"]


def test_retrieved_matlab_sources_are_marked_as_exact_byte_git_evidence() -> None:
    attributes = GIT_ATTRIBUTES.read_text(encoding="utf-8")
    pattern = (
        "docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
        "03_code_and_replication_sources/aguiar_gopinath_author_package_2006/*.m"
    )
    assert f"{pattern} -text -whitespace" in attributes


def test_historical_operator_is_bound_read_only_and_numerically_valid() -> None:
    module = _load_diagnostic()
    result = module.build_diagnostic()
    assert result["status"] == "explanatory_read_only_no_model_execution"
    assert result["source_contract"]["N"] == 500
    assert result["source_contract"]["M_n"] == 100
    assert len(result["comparisons"]) == 10
    assert result["numerical_diagnostics"]["max_imaginary_residual"] < 1e-10
    assert 0 <= result["archived_operator_printed_matches"] <= 10
    assert "author_program_executed" in result["nonclaims"]


def test_specification1_growth_default_is_author_source_grounded() -> None:
    environment = (PACKAGE / "environment.m").read_text(encoding="ascii")
    key_moments = (PACKAGE / "key_moments.m").read_text(encoding="ascii")
    assert "Gbar0 = 1.006" in environment
    assert "if length(xparam)<=4" in key_moments
    assert "Gbar=Gbar0" in key_moments
