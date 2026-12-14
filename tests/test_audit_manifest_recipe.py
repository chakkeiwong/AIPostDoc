from __future__ import annotations

import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from aipostdoc.audit import AuditRunStore, AuditWorkflow
from aipostdoc.audit.cases.manifest import ManifestRecipePlugin
from aipostdoc.audit.domain import AuditContractError, EvidenceClass
from aipostdoc.audit.recipe import (
    PAPER_METADATA_SCHEMA,
    RESEARCH_RECIPE_SCHEMA,
    PaperMetadata,
    ResearchRecipe,
)
from aipostdoc.audit.reporting import build_run_report, write_run_report
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


def _write(path: Path, value: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding="utf-8")
    return path


def _json(path: Path, value: dict) -> Path:
    return _write(path, json.dumps(value, indent=2, sort_keys=True) + "\n")


def _declared(path: Path, root: Path, *, object_id: str, role: str, source_ids=None) -> dict:
    row = {
        "artifact_id": object_id,
        "path": path.relative_to(root).as_posix(),
        "sha256": sha256_file(path),
        "role": role,
        "evidence_class": "input_source",
    }
    if source_ids is not None:
        row["source_ids"] = source_ids
    return row


def build_manifest_fixture(
    tmp_path: Path,
    *,
    failing_veto: bool = False,
    include_findings: bool = False,
    include_semantic_packets: bool = False,
) -> tuple[Path, Path, dict]:
    corpus = tmp_path / "corpus"
    source = _write(corpus / "sources" / "paper.txt", "primary source equation alpha = 2\n")
    reading = _write(corpus / "foundation" / "reading.md", "# Reading\n\nSource alpha is two.\n")
    derivation = _write(corpus / "foundation" / "derivation.md", "# Derivation\n\ny = alpha x.\n")
    equation_inventory = _json(corpus / "foundation" / "equations.json", {"equations": [{"id": "eq-1", "source": "source-main"}]})
    notation_inventory = _json(corpus / "foundation" / "notation.json", {"symbols": [{"symbol": "alpha", "source": "source-main"}]})
    assumption_inventory = _json(corpus / "foundation" / "assumptions.json", {"assumptions": [{"id": "linear-map", "source": "source-main"}]})
    code_data_inventory = _json(corpus / "foundation" / "code_data.json", {"routes": [{"id": "local-python", "status": "available"}]})
    alignment = _json(corpus / "foundation" / "alignment.json", {"alignments": [{"equation": "eq-1", "code": "run_fixture.py"}]})
    targets = _json(corpus / "foundation" / "targets.json", {"surfaces": [{"id": "synthetic-result", "status": "reconstructed"}]})
    readback = _json(
        corpus / "foundation" / "readback.json",
        {
            "status": "accepted_with_limits",
            "review_class": "independent_scientific_review",
            "reviewed_object_ids": ["declared-linear-target"],
            "findings": ["The source target and deterministic object identity are accepted for this fixture only."],
        },
    )
    findings = _json(
        corpus / "foundation" / "scientific_findings.json",
        {
            "schema_version": "audit_scientific_findings.v1",
            "findings": [
                {
                    "finding_id": "F-SYNTH-001",
                    "severity": "high",
                    "source_anchor": "source-main:alpha-equation",
                    "claimed_target": "the implementation computes alpha",
                    "computed_quantity": "the recovered coefficient",
                    "verdict": "correct",
                    "consequence": "The declared fixture target is represented.",
                    "discriminating_check": "Compare recovered_alpha with 2.0.",
                    "nonclaim_boundary": "This fixture does not establish a paper claim.",
                }
            ],
        },
    )
    semantic_packets = _json(
        corpus / "foundation" / "semantic_audit_packets.json",
        {
            "schema_version": "audit_semantic_audit_packets.v1",
            "packets": [
                {
                    "packet_id": "P-SYNTH-TEMPORAL-001",
                    "kind": "temporal",
                    "status": "not_checked",
                    "evidence_class": "diagnostic_only",
                    "source_anchor": "source-main:algorithm-1",
                    "code_anchor": "code/run_fixture.py:1-10",
                    "claimed_target": "the current observation is consumed once",
                    "computed_quantity": "the declared loop/index binding",
                    "diagnostic": "Run a temporal binding audit over initialization and update.",
                    "nonclaim_boundary": "Packet presence does not establish temporal correctness.",
                    "required_terms": [],
                    "observed_terms": [],
                    "witness_checks": [
                        {
                            "witness_id": "source-algorithm",
                            "path": "sources/paper.txt",
                            "start_line": 1,
                            "end_line": 1,
                            "required_literals": ["alpha = 2"],
                            "forbidden_literals": [],
                        }
                    ],
                }
            ],
        },
    )
    same_object = _json(
        corpus / "foundation" / "same_object.json",
        {
            "objects": [
                {
                    "object_id": "declared-linear-target",
                    "source_location": "source-main:alpha-equation",
                    "identity_basis": "The runtime evaluates the same declared equation and fixture.",
                    "target_source_sha256": sha256_file(source),
                    "data_identity": "deterministic fixture x=[0,1,2]",
                    "transformation_identity": "recover alpha from y=alpha*x",
                    "observed_pointer": "/recovered_alpha",
                    "target_value": 2.0,
                    "target_value_sha256": __import__("hashlib").sha256(
                        canonical_json_bytes({"target_value": 2.0})
                    ).hexdigest(),
                    "tolerance": 0.0,
                    "tolerance_justification": "The fixture and coefficient are exact integers.",
                    "review_evidence_id": "readback",
                    "review_status": "accepted_with_limits",
                }
            ]
        },
    )
    candidate_a = _write(corpus / "candidates" / "candidate_a.md", "candidate a: y = 2x\n")
    candidate_b = _write(corpus / "candidates" / "candidate_b.md", "candidate b: y = x\n")
    script = _write(
        corpus / "code" / "run_fixture.py",
        """from __future__ import annotations
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--out', type=Path, required=True)
args = parser.parse_args()
payload = {
    'accepted': True,
    'max_error': 0.0,
    'same_object_match': True,
    'recovered_alpha': 2.0,
    'candidates': {
        'candidate-a': {'score': 0.0},
        'candidate-b': {'score': 1.0},
    },
}
args.out.mkdir(parents=True, exist_ok=True)
(args.out / 'result.json').write_text(json.dumps(payload, sort_keys=True) + '\\n')
""",
    )
    paper = {
        "schema_version": PAPER_METADATA_SCHEMA,
        "paper_id": "synthetic-paper",
        "title": "Synthetic Manifest Paper",
        "authors": ["A. Researcher"],
        "year": 2026,
        "stable_identifiers": ["local:synthetic-paper"],
        "primary_source_ids": ["source-main"],
    }
    paper_path = _json(tmp_path / "paper.json", paper)
    recipe = {
        "schema_version": RESEARCH_RECIPE_SCHEMA,
        "paper_id": "synthetic-paper",
        "evidence_contract": {
            "schema_version": "audit_evidence_contract.v1",
            "question": "Can the declared linear result be reconstructed?",
            "baseline": "candidate-b y=x",
            "primary_criterion": "candidate-a has zero declared error",
            "veto_diagnostics": ["runtime-accepted", "max-error", "runtime_failed", "runtime_timeout"],
            "explanatory_diagnostics": ["same-object-match"],
            "nonclaims": ["not_universal_replication", "not_product_ready"],
            "artifact_roles": [
                "paper_metadata_snapshot", "research_recipe_snapshot", "corpus_inventory",
                "foundation_receipt", "candidate_registry", "runtime_receipt",
                "validation_result", "reconstruction_decision", "mission_gate_coverage",
                "reader_report_markdown", "reader_report_pdf", "code_package_manifest",
                "code_package_validation", "reviewer_readback_result",
                "manifest_close_receipt"
            ],
        },
        "sources": [
            {
                "source_id": "source-main",
                "path": source.relative_to(corpus).as_posix(),
                "sha256": sha256_file(source),
                "role": "primary_method_source",
            }
        ],
        "foundation_artifacts": [
            _declared(reading, corpus, object_id="reading-note", role="technical_reading", source_ids=["source-main"]),
            _declared(derivation, corpus, object_id="derivation", role="source_derivation", source_ids=["source-main"]),
            _declared(equation_inventory, corpus, object_id="equations", role="equation_inventory", source_ids=["source-main"]),
            _declared(notation_inventory, corpus, object_id="notation", role="notation_inventory", source_ids=["source-main"]),
            _declared(assumption_inventory, corpus, object_id="assumptions", role="assumption_inventory", source_ids=["source-main"]),
            _declared(code_data_inventory, corpus, object_id="code-data", role="code_data_inventory", source_ids=["source-main"]),
            _declared(alignment, corpus, object_id="alignment", role="implementation_alignment", source_ids=["source-main"]),
            _declared(targets, corpus, object_id="targets", role="target_surface_inventory", source_ids=["source-main"]),
            _declared(readback, corpus, object_id="readback", role="reviewer_readback", source_ids=["source-main"]),
            *(
                [_declared(findings, corpus, object_id="findings", role="scientific_findings", source_ids=["source-main"])]
                if include_findings
                else []
            ),
            *(
                [_declared(semantic_packets, corpus, object_id="semantic-packets", role="semantic_audit_packets", source_ids=["source-main"])]
                if include_semantic_packets
                else []
            ),
            _declared(same_object, corpus, object_id="same-object", role="same_object_evidence", source_ids=["source-main"]),
        ],
        "candidates": [
            {
                "candidate_id": "candidate-a",
                "label": "Source equation",
                "description": "Source-grounded alpha two candidate",
                "source_ids": ["source-main"],
                "artifacts": [
                    _declared(candidate_a, corpus, object_id="candidate-a-note", role="candidate_definition", source_ids=["source-main"])
                ],
            },
            {
                "candidate_id": "candidate-b",
                "label": "Naive baseline",
                "description": "Unit-slope comparison candidate",
                "source_ids": ["source-main"],
                "artifacts": [
                    _declared(candidate_b, corpus, object_id="candidate-b-note", role="candidate_definition", source_ids=["source-main"])
                ],
            },
        ],
        "runtime": {
            "mode": "command",
            "trust_class": "locally_authored",
            "script": script.relative_to(corpus).as_posix(),
            "script_sha256": sha256_file(script),
            "arguments": ["--out", "{runtime_dir}"],
            "timeout_seconds": 30,
            "cpu_only": True,
            "environment": {"PYTHONDONTWRITEBYTECODE": "1"},
            "outputs": [
                {
                    "role": "synthetic_result",
                    "path": "result.json",
                    "evidence_class": "fresh_computation",
                }
            ],
        },
        "validation": {
            "document": "result.json",
            "primary_check_ids": ["runtime-accepted", "max-error"],
            "same_object_check_ids": ["same-object-match"],
            "same_object_evidence_ids": ["same-object"],
            "checks": [
                {
                    "check_id": "runtime-accepted",
                    "pointer": "/accepted",
                    "operator": "eq",
                    "expected": not failing_veto,
                    "veto": True,
                },
                {
                    "check_id": "max-error",
                    "pointer": "/max_error",
                    "operator": "le",
                    "expected": -1.0 if failing_veto else 1e-12,
                    "veto": True,
                },
                {
                    "check_id": "same-object-match",
                    "pointer": "/same_object_match",
                    "operator": "eq",
                    "expected": True,
                    "veto": False,
                },
            ],
        },
        "ranking": {
            "document": "result.json",
            "score_pointer_template": "/candidates/{candidate_id}/score",
            "direction": "minimize",
        },
        "report": {
            "title": "Synthetic Manifest Reconstruction",
            "summary": "The source candidate is compared with the naive baseline.",
            "limitations": ["synthetic fixture only", "no external scientific claim"],
            "code_paths": [script.relative_to(corpus).as_posix()],
            "environment_contract": {
                "python_version": "3.11 or newer",
                "dependencies": ["Python standard library only"],
                "cpu_only": True,
            },
            "blocker_overturning_evidence": [
                "A corrected runtime result that passes runtime-accepted and max-error."
            ],
            "replay": {
                "mode": "command",
                "entry_point": script.relative_to(corpus).as_posix(),
                "arguments": ["--out", "{package_output}"],
                "outputs": ["result.json"],
                "timeout_seconds": 30
            },
        },
        "gate_coverage": [
            {"gate_id": "intake_and_scope_gate", "status": "applicable", "evidence_ids": ["source-main"], "rationale": "Paper and source identity are explicit."},
            {"gate_id": "durable_corpus_gate", "status": "applicable", "evidence_ids": ["source-main"], "rationale": "The source is hash-bound."},
            {"gate_id": "foundation_derivation_gate", "status": "applicable", "evidence_ids": ["reading-note", "derivation"], "rationale": "Reading and derivation are present."},
            {"gate_id": "equation_notation_assumption_inventory_gate", "status": "applicable", "evidence_ids": ["equations", "notation", "assumptions"], "rationale": "Structured inventories are present."},
            {"gate_id": "code_data_inventory_gate", "status": "applicable", "evidence_ids": ["code-data"], "rationale": "The local code route is inventoried."},
            {"gate_id": "candidate_tree_gate", "status": "applicable", "evidence_ids": ["candidate-a", "candidate-b"], "rationale": "Two candidates are compared."},
            {"gate_id": "executable_model_gate", "status": "applicable", "evidence_ids": ["run_fixture.py"], "rationale": "The local Python runtime is executable."},
            {"gate_id": "cross_implementation_alignment_gate", "status": "applicable", "evidence_ids": ["alignment"], "rationale": "Equation-to-code alignment is explicit."},
            {"gate_id": "synthetic_validation_gate", "status": "applicable", "evidence_ids": ["runtime-accepted", "max-error"], "rationale": "Frozen synthetic checks are declared."},
            {"gate_id": "figure_table_appendix_replication_gate", "status": "applicable", "evidence_ids": ["targets"], "rationale": "The target surface is explicit."},
            {"gate_id": "best_available_reconstruction_gate", "status": "applicable", "evidence_ids": ["candidate-a", "candidate-b"], "rationale": "Candidate ranking defines the fallback reconstruction."},
            {"gate_id": "final_report_and_code_package_gate", "status": "applicable", "evidence_ids": ["run_fixture.py"], "rationale": "Report and replay code are declared."},
            {"gate_id": "reviewer_readback_gate", "status": "applicable", "evidence_ids": ["readback"], "rationale": "A bounded readback is present."}
        ],
        "run_manifest": {
            "data_version": "synthetic-fixture-v1",
            "random_seeds": "N/A: deterministic fixture",
            "plan_file": "docs/plans/synthetic-fixture.md",
            "result_file": "docs/results/synthetic-fixture.md",
        },
    }
    _json(corpus / "audit_recipe.json", recipe)
    return paper_path, corpus, recipe


def _create_store(tmp_path: Path, paper_path: Path, corpus: Path) -> tuple[AuditRunStore, ManifestRecipePlugin]:
    paper = PaperMetadata.from_path(paper_path)
    recipe = ResearchRecipe.from_corpus(corpus)
    plugin = ManifestRecipePlugin(paper, recipe)
    run_root = tmp_path / "run"
    store = AuditRunStore.create(
        run_root,
        run_id="manifest-synthetic-001",
        paper_id=paper.paper_id,
        paper_title=paper.title,
        case_plugin=plugin.plugin_id,
        nonclaims=recipe.evidence_contract.nonclaims,
        evidence_contract=recipe.evidence_contract,
        run_context={"scientific_execution": True},
    )
    inputs = run_root / "inputs"
    inputs.mkdir()
    _write(inputs / "paper.json", paper_path.read_text(encoding="utf-8"))
    _write(inputs / "audit_recipe.json", (corpus / "audit_recipe.json").read_text(encoding="utf-8"))
    return store, plugin


def test_manifest_recipe_production_adapters_traverse_all_stages(tmp_path: Path) -> None:
    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    store, plugin = _create_store(tmp_path, paper_path, corpus)
    workflow = AuditWorkflow(store, plugin.evidence_contract)
    while (stage := workflow.next_stage()) is not None:
        workflow.execute_next(plugin.adapter_for(stage))
    assert store.state()["status"] == "closed"
    assert store.state()["outcome"] == "exact_replication"
    report_paths = write_run_report(store)
    report = build_run_report(store)
    assert report["stage_count"] == 9
    assert "fresh_computation" in report["evidence_classes"]
    assert "reader_report" in report["evidence_classes"]
    assert report["decision_table"]["veto_diagnostic_status"] == "passed"
    assert report["decision_table"]["main_uncertainty"] == [
        "ranking_is_conditional_on_declared_candidates_and_metric"
    ]
    assert report["decision_table"]["next_justified_action"] == (
        "inspect_reader_report_and_scope_followup"
    )
    assert report["ledgers"]["numerical"] == (
        "fresh_computation_passed_declared_vetoes"
    )
    assert report_paths["report"].is_file()
    roles = {row.role for row in store.artifacts()}
    assert {
        "paper_metadata_snapshot",
        "corpus_inventory",
        "foundation_receipt",
        "candidate_registry",
        "runtime_receipt",
        "validation_result",
        "reconstruction_decision",
        "reader_report_pdf",
        "code_package_manifest",
        "manifest_close_receipt",
    } <= roles
    pdf = next(row for row in store.artifacts() if row.role == "reader_report_pdf")
    pdf_bytes = (store.root / pdf.path).read_bytes()
    assert pdf_bytes.startswith(b"%PDF-1.4")
    assert b"Can the declared linear result be reconstructed?" in pdf_bytes
    assert b"**" not in pdf_bytes
    assert pdf.validator_ids == ("wrapped_text_pdf_v1",)


def test_manifest_recipe_renders_scientific_findings_and_binds_readback(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import run_manifest

    paper, corpus, _ = build_manifest_fixture(tmp_path, include_findings=True)
    result = run_manifest(paper_path=paper, corpus_root=corpus, root=tmp_path / "run")
    assert result["scientific_outcome"] == "exact_replication"
    report = (tmp_path / "run/report/reader_report.md").read_text(encoding="utf-8")
    assert "## Scientific Findings" in report
    assert "F-SYNTH-001" in report
    findings = json.loads(
        (tmp_path / "run/report/scientific_findings.json").read_text(encoding="utf-8")
    )
    assert findings["findings"][0]["finding_id"] == "F-SYNTH-001"
    readback = json.loads(
        (tmp_path / "run/report/reviewer_readback_result.json").read_text(
            encoding="utf-8"
        )
    )
    assert readback["accepted"] is True
    assert readback["scientific_findings"]["ids"] == ["F-SYNTH-001"]
    assert readback["checks"]["scientific_finding_details_visible"] is True
    report = (tmp_path / "run/report/reader_report.md").read_text(encoding="utf-8")
    assert "Claimed target: the implementation computes alpha" in report
    assert "Computed quantity: the recovered coefficient" in report
    assert "Discriminating check: Compare recovered_alpha with 2.0." in report
    assert "Nonclaim boundary: This fixture does not establish a paper claim." in report
    assert any(
        row.role == "scientific_findings_report"
        for row in AuditRunStore(tmp_path / "run").artifacts()
    )


def test_manifest_recipe_rejects_malformed_scientific_findings(tmp_path: Path) -> None:
    _, corpus, _ = build_manifest_fixture(tmp_path, include_findings=True)
    findings_path = corpus / "foundation/scientific_findings.json"
    value = json.loads(findings_path.read_text(encoding="utf-8"))
    del value["findings"][0]["discriminating_check"]
    _json(findings_path, value)
    recipe_path = corpus / "audit_recipe.json"
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    for row in recipe["foundation_artifacts"]:
        if row["role"] == "scientific_findings":
            row["sha256"] = sha256_file(findings_path)
    _json(recipe_path, recipe)
    with pytest.raises(
        AuditContractError, match="foundation_scientific_finding_field_missing"
    ):
        ResearchRecipe.from_corpus(corpus)


def test_manifest_recipe_accepts_typed_semantic_audit_packets(tmp_path: Path) -> None:
    _, corpus, _ = build_manifest_fixture(tmp_path, include_semantic_packets=True)
    recipe = ResearchRecipe.from_corpus(corpus)
    packet = next(
        row for row in recipe.foundation_artifacts if row.role == "semantic_audit_packets"
    )
    assert packet.object_id == "semantic-packets"


def test_manifest_recipe_reports_unchecked_specialist_semantic_packet(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import run_manifest

    paper, corpus, _ = build_manifest_fixture(tmp_path, include_semantic_packets=True)
    run_manifest(paper_path=paper, corpus_root=corpus, root=tmp_path / "run")
    result = json.loads(
        (tmp_path / "run/report/semantic_audit_packets_result.json").read_text(
            encoding="utf-8"
        )
    )
    packet = result["packets"][0]
    assert packet["kind"] == "temporal"
    assert packet["status"] == "not_checked"
    assert packet["checked"] is False
    assert packet["witnesses"][0]["passed"] is True
    report = (tmp_path / "run/report/reader_report.md").read_text(encoding="utf-8")
    assert "## Semantic Audit Packets" in report
    assert "P-SYNTH-TEMPORAL-001" in report


def test_report_allows_descriptive_reference_to_another_outcome(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import run_manifest

    paper, corpus, _ = build_manifest_fixture(tmp_path)
    recipe_path = corpus / "audit_recipe.json"
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    recipe["report"]["summary"] = (
        "The exact result is compared with a best_available_reconstruction fallback."
    )
    _json(recipe_path, recipe)
    result = run_manifest(paper_path=paper, corpus_root=corpus, root=tmp_path / "run")
    assert result["accepted"] is True
    readback = json.loads(
        (tmp_path / "run/report/reviewer_readback_result.json").read_text(
            encoding="utf-8"
        )
    )
    assert readback["conflicting_outcomes"] == []


def test_report_rejects_explicit_conflicting_summary_outcome(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import run_manifest

    paper, corpus, _ = build_manifest_fixture(tmp_path)
    recipe_path = corpus / "audit_recipe.json"
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    recipe["report"]["summary"] = (
        "Scientific outcome: best_available_reconstruction."
    )
    _json(recipe_path, recipe)
    with pytest.raises(AuditContractError, match="reader_report_readback_failed"):
        run_manifest(paper_path=paper, corpus_root=corpus, root=tmp_path / "run")


def test_semantic_packet_evaluator_detects_missing_required_term() -> None:
    from aipostdoc.audit.semantic_packets import evaluate_semantic_packets

    result = evaluate_semantic_packets(
        {
            "schema_version": "audit_semantic_audit_packets.v1",
            "packets": [
                {
                    "packet_id": "P-PARAMETER-001",
                    "kind": "parameter",
                    "status": "mismatch",
                    "required_terms": ["0.5 * I2"],
                    "observed_terms": ["I2"],
                }
            ],
        }
    )
    assert result["accepted"] is True
    assert result["coverage"] == {
        "packet_count": 1,
        "checked_count": 1,
        "mismatch_count": 1,
        "witness_count": 0,
        "witness_failure_count": 0,
    }
    assert result["packets"][0]["missing_terms"] == ["0.5 * I2"]


def test_semantic_packet_evaluator_rejects_drifted_bound_witness(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.semantic_packets import evaluate_semantic_packets

    _write(tmp_path / "paper.txt", "transition covariance is I2\n")
    result = evaluate_semantic_packets(
        {
            "schema_version": "audit_semantic_audit_packets.v1",
            "packets": [
                {
                    "packet_id": "P-PARAMETER-002",
                    "kind": "parameter",
                    "status": "mismatch",
                    "required_terms": ["0.5 I2"],
                    "observed_terms": ["I2"],
                    "witness_checks": [
                        {
                            "witness_id": "paper-covariance",
                            "path": "paper.txt",
                            "start_line": 1,
                            "end_line": 1,
                            "required_literals": ["0.5 I2"],
                            "forbidden_literals": [],
                        }
                    ],
                }
            ],
        },
        corpus_root=tmp_path,
    )
    assert result["accepted"] is False
    assert result["coverage"]["witness_failure_count"] == 1
    assert "semantic_packet_witness_failed:P-PARAMETER-002:paper-covariance" in result[
        "errors"
    ]


def test_source_package_diagnostics_report_undeclared_import_and_writer_route(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.source_diagnostics import analyze_source_package

    root = tmp_path / "package"
    _write(root / "requirements.txt", "numpy==1.0\n")
    _write(
        root / "run.py",
        "import numpy\nimport pykalman\n\nPath('tables/result.tex').write_text('x')\n",
    )
    result = analyze_source_package(root)
    assert result["accepted"] is True
    assert "pykalman" in result["undeclared_imports"]
    writer = next(
        item for item in result["diagnostics"] if item["kind"] == "artifact_emission_route"
    )
    assert writer["status"] == "observed"
    assert writer["next_check"] == "run_bounded_entry_point_smoke_test"
    assert {row["path"] for row in writer["operations"]} == {"run.py"}


def test_source_package_diagnostics_do_not_flag_local_package_import(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.source_diagnostics import analyze_source_package

    root = tmp_path / "package"
    _write(root / "localpkg/__init__.py", "")
    _write(root / "localpkg/helpers.py", "VALUE = 1\n")
    _write(root / "run.py", "from localpkg import helpers\n")
    result = analyze_source_package(root, entry_paths=["run.py"])
    assert "localpkg" not in result["undeclared_imports"]


def test_manifest_recipe_rejects_semantic_packet_without_nonclaim(tmp_path: Path) -> None:
    _, corpus, _ = build_manifest_fixture(tmp_path, include_semantic_packets=True)
    packet_path = corpus / "foundation/semantic_audit_packets.json"
    value = json.loads(packet_path.read_text(encoding="utf-8"))
    del value["packets"][0]["nonclaim_boundary"]
    _json(packet_path, value)
    recipe_path = corpus / "audit_recipe.json"
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    for row in recipe["foundation_artifacts"]:
        if row["role"] == "semantic_audit_packets":
            row["sha256"] = sha256_file(packet_path)
    _json(recipe_path, recipe)
    with pytest.raises(AuditContractError, match="semantic_packet_field_missing"):
        ResearchRecipe.from_corpus(corpus)


def test_manifest_recipe_veto_closes_as_numerical_failure_without_blocker(
    tmp_path: Path,
) -> None:
    paper_path, corpus, _ = build_manifest_fixture(tmp_path, failing_veto=True)
    store, plugin = _create_store(tmp_path, paper_path, corpus)
    workflow = AuditWorkflow(store, plugin.evidence_contract)
    while (stage := workflow.next_stage()) is not None:
        workflow.execute_next(plugin.adapter_for(stage))
    assert store.state()["status"] == "closed"
    assert store.state()["outcome"] == "no_defensible_reconstruction"
    roles = {row.role for row in store.artifacts()}
    assert "reconstruction_decision" in roles
    assert "blocker_certificate" not in roles
    decision = next(
        row for row in store.artifacts() if row.role == "reconstruction_decision"
    )
    payload = json.loads((store.root / decision.path).read_text())
    assert payload["failure_class"] == "numerical_veto"
    assert payload["winner"] is None


def test_manifest_recipe_rejects_source_hash_drift(tmp_path: Path) -> None:
    _, corpus, _ = build_manifest_fixture(tmp_path)
    (corpus / "sources" / "paper.txt").write_text("tampered\n", encoding="utf-8")
    with pytest.raises(AuditContractError, match="source_sha256_mismatch"):
        ResearchRecipe.from_corpus(corpus)


def test_manifest_recipe_rejects_third_party_command(tmp_path: Path) -> None:
    _, corpus, recipe = build_manifest_fixture(tmp_path)
    changed = copy.deepcopy(recipe)
    changed["runtime"]["trust_class"] = "retrieved_third_party"
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="not_locally_authored"):
        ResearchRecipe.from_corpus(corpus)


def test_manifest_recipe_rejects_runtime_path_escape(tmp_path: Path) -> None:
    _, corpus, recipe = build_manifest_fixture(tmp_path)
    changed = copy.deepcopy(recipe)
    changed["runtime"]["script"] = "../outside.py"
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="runtime_script_path_not_relative"):
        ResearchRecipe.from_corpus(corpus)


def test_manifest_adapter_artifact_classes_are_scientifically_distinct(tmp_path: Path) -> None:
    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    store, plugin = _create_store(tmp_path, paper_path, corpus)
    workflow = AuditWorkflow(store, plugin.evidence_contract)
    while (stage := workflow.next_stage()) is not None:
        workflow.execute_next(plugin.adapter_for(stage))
    by_role = {row.role: row for row in store.artifacts()}
    assert by_role["paper_metadata_snapshot"].evidence_class == EvidenceClass.INPUT_SOURCE
    assert by_role["validation_result"].evidence_class == EvidenceClass.FRESH_COMPUTATION
    assert by_role["reader_report_pdf"].evidence_class == EvidenceClass.READER_REPORT
    assert "scientific_validity_before_veto_checks" in next(
        row.claims_forbidden for row in store.artifacts() if row.role == "runtime:synthetic_result"
    )


def test_manifest_service_bootstraps_and_rehydrates_from_run_snapshots(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import (
        inspect_core_status,
        report_core_run,
        resume_core_run,
        run_manifest,
        validate_core_run,
    )

    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    run_root = tmp_path / "service-run"
    result = run_manifest(
        paper_path=paper_path,
        corpus_root=corpus,
        root=run_root,
        run_id="manifest-service-001",
    )
    assert result["accepted"] is True
    assert result["status"] == "closed"
    assert result["case_plugin"] == "manifest-recipe-v1"
    assert (run_root / "inputs" / "paper.json").is_file()
    assert (run_root / "inputs" / "audit_recipe.json").is_file()
    assert (run_root / "inputs" / "corpus" / "code" / "run_fixture.py").is_file()
    assert inspect_core_status(run_root)["status"] == "closed"
    assert validate_core_run(run_root)["accepted"] is True
    assert resume_core_run(run_root)["accepted"] is True
    assert report_core_run(run_root)["report"]["scientific_outcome"] == "exact_replication"


def test_manifest_service_rejects_snapshotted_recipe_drift(tmp_path: Path) -> None:
    from aipostdoc.audit.service import run_manifest, validate_core_run

    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    run_root = tmp_path / "drift-run"
    run_manifest(paper_path=paper_path, corpus_root=corpus, root=run_root)
    recipe = run_root / "inputs" / "audit_recipe.json"
    recipe.write_text(recipe.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    validation = validate_core_run(run_root)
    assert validation["accepted"] is False
    assert "manifest_recipe_snapshot_copy_mismatch" in validation["errors"]


def test_manifest_service_bootstrap_failure_leaves_no_run(tmp_path: Path) -> None:
    from aipostdoc.audit.service import run_manifest

    paper_path, corpus, recipe = build_manifest_fixture(tmp_path)
    changed = copy.deepcopy(recipe)
    changed["sources"][0]["sha256"] = "0" * 64
    _json(corpus / "audit_recipe.json", changed)
    run_root = tmp_path / "failed-run"
    with pytest.raises(AuditContractError, match="source_sha256_mismatch"):
        run_manifest(paper_path=paper_path, corpus_root=corpus, root=run_root)
    assert not run_root.exists()
    assert not list(tmp_path.glob(".failed-run-bootstrap-*"))


def test_manifest_service_rejects_output_nested_under_corpus(tmp_path: Path) -> None:
    from aipostdoc.audit.service import run_manifest

    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    run_root = corpus / "controller-output"
    with pytest.raises(AuditContractError, match="output_must_be_outside_corpus"):
        run_manifest(paper_path=paper_path, corpus_root=corpus, root=run_root)
    assert not run_root.exists()
    assert not list(corpus.glob(".controller-output-bootstrap-*"))


def test_manifest_cli_run_status_validate_resume_and_report(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from aipostdoc.cli import main

    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    run_root = tmp_path / "cli-run"
    assert main(
        [
            "audit-replicate",
            "run",
            "--paper",
            str(paper_path),
            "--corpus",
            str(corpus),
            "--out",
            str(run_root),
        ]
    ) == 0
    run = json.loads(capsys.readouterr().out)
    assert run["accepted"] is True
    assert run["case_plugin"] == "manifest-recipe-v1"
    for command in ("status", "validate", "resume", "report"):
        assert main(["audit-replicate", command, str(run_root)]) == 0
        payload = json.loads(capsys.readouterr().out)
        assert payload["accepted"] is True


def test_manifest_cli_requires_corpus_with_paper(
    tmp_path: Path,
) -> None:
    from aipostdoc.cli import main

    paper_path, _, _ = build_manifest_fixture(tmp_path)
    with pytest.raises(SystemExit) as exc:
        main(
            [
                "audit-replicate",
                "run",
                "--paper",
                str(paper_path),
                "--out",
                str(tmp_path / "missing-corpus"),
            ]
        )
    assert exc.value.code == 2


def test_manifest_cli_stop_after_runtime_resumes_without_reinvocation(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from aipostdoc.cli import main

    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    run_root = tmp_path / "interrupted-cli-run"
    assert main(
        [
            "audit-replicate",
            "run",
            "--paper",
            str(paper_path),
            "--corpus",
            str(corpus),
            "--out",
            str(run_root),
            "--stop-after",
            "execution_ready",
        ]
    ) == 0
    paused = json.loads(capsys.readouterr().out)
    assert paused["accepted"] is True
    assert paused["paused"] is True
    assert paused["stopped_after"] == "execution_ready"
    assert paused["next_stage"] == "validated"
    store = AuditRunStore(run_root)
    runtime_invocations = [
        row
        for row in store.events()
        if row["event_type"] == "adapter_invocation_started"
        and row["payload"]["stage"] == "execution_ready"
    ]
    assert len(runtime_invocations) == 1

    assert main(["audit-replicate", "resume", str(run_root)]) == 0
    resumed = json.loads(capsys.readouterr().out)
    assert resumed["accepted"] is True
    assert resumed["status"] == "closed"
    assert len(
        [
            row
            for row in store.events()
            if row["event_type"] == "adapter_invocation_started"
            and row["payload"]["stage"] == "execution_ready"
        ]
    ) == 1


def test_manifest_replay_safe_stage_resumes_from_received_result_without_reinvocation(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    store, plugin = _create_store(tmp_path, paper_path, corpus)
    workflow = AuditWorkflow(store, plugin.evidence_contract)
    adapter = plugin.adapter_for(workflow.next_stage())
    calls = 0
    real_execute = adapter.execute
    real_promote = store.promote_artifact

    def counted_execute(request):
        nonlocal calls
        calls += 1
        return real_execute(request)

    def fail_promotion(*args, **kwargs):
        raise OSError("injected_manifest_promotion_failure")

    monkeypatch.setattr(adapter, "execute", counted_execute)
    monkeypatch.setattr(store, "promote_artifact", fail_promotion)
    with pytest.raises(OSError, match="injected_manifest"):
        workflow.execute_next(adapter)
    assert calls == 1
    assert store.events()[-1]["event_type"] == "adapter_result_received"
    monkeypatch.setattr(store, "promote_artifact", real_promote)
    workflow.execute_next(adapter)
    assert calls == 1
    assert store.state()["completed_stages"] == ["intake"]
    assert store.validate() == []


def test_manifest_non_idempotent_runtime_uncertain_restart_does_not_rerun(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    paper_path, corpus, _ = build_manifest_fixture(tmp_path)
    store, plugin = _create_store(tmp_path, paper_path, corpus)
    workflow = AuditWorkflow(store, plugin.evidence_contract)
    while workflow.next_stage().value != "execution_ready":
        stage = workflow.next_stage()
        workflow.execute_next(plugin.adapter_for(stage))
    runtime = plugin.adapter_for(workflow.next_stage())
    request = workflow.request_for(workflow.next_stage())
    before = store.state()
    store.commit_event(
        expected_revision=before["revision"],
        event_type="stage_intent_committed",
        request_id=request.request_id,
        payload={
            "stage": request.stage.value,
            "adapter_id": runtime.adapter_id,
            "request": request.to_dict(),
        },
        state_updates={
            "status": "running",
            "current_stage": request.stage.value,
            "last_request_id": request.request_id,
            "next_action": "await_adapter_result",
        },
    )
    intent = store.state()
    store.commit_event(
        expected_revision=intent["revision"],
        event_type="adapter_invocation_started",
        request_id=request.request_id,
        payload={"stage": request.stage.value, "adapter_id": runtime.adapter_id},
        state_updates={"next_action": "await_adapter_result"},
    )
    calls = 0

    def must_not_execute(_request):
        nonlocal calls
        calls += 1
        raise AssertionError("runtime was blindly retried")

    monkeypatch.setattr(runtime, "execute", must_not_execute)
    with pytest.raises(AuditContractError, match="non_idempotent_stage_invocation_indeterminate"):
        workflow.execute_next(runtime)
    assert calls == 0
    assert store.state()["status"] == "indeterminate"
    assert store.state()["completed_stages"][-1] == "candidates_ready"


def test_manifest_recipe_rejects_input_outcome_authority(tmp_path: Path) -> None:
    _, corpus, recipe = build_manifest_fixture(tmp_path)
    changed = copy.deepcopy(recipe)
    changed["evidence_contract"]["completion_outcome"] = "exact_replication"
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="outcome_must_be_controller_derived"):
        ResearchRecipe.from_corpus(corpus)


def test_manifest_recipe_rejects_relabelled_same_object_evidence(tmp_path: Path) -> None:
    _, corpus, recipe = build_manifest_fixture(tmp_path)
    changed = copy.deepcopy(recipe)
    changed["validation"]["same_object_check_ids"] = ["runtime-accepted"]
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="same_object_checks_must_be_distinct"):
        ResearchRecipe.from_corpus(corpus)

    _json(corpus / "audit_recipe.json", recipe)
    changed = copy.deepcopy(recipe)
    same_object = next(
        row for row in changed["foundation_artifacts"] if row["role"] == "same_object_evidence"
    )
    path = corpus / same_object["path"]
    _json(path, {"objects": [{"object_id": "nominal-only"}]})
    same_object["sha256"] = sha256_file(path)
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="same_object_evidence_invalid"):
        ResearchRecipe.from_corpus(corpus)


def test_runtime_authored_same_object_boolean_cannot_promote_exact(tmp_path: Path) -> None:
    from aipostdoc.audit.service import run_manifest

    paper, corpus, recipe = build_manifest_fixture(tmp_path)
    changed = copy.deepcopy(recipe)
    same_object = next(
        row for row in changed["foundation_artifacts"] if row["role"] == "same_object_evidence"
    )
    path = corpus / same_object["path"]
    _json(
        path,
        {
            "objects": [
                {
                    "object_id": "declared-linear-target",
                    "source_location": "source-main:alpha-equation",
                    "identity_basis": "Runtime reports same_object_match true.",
                }
            ]
        },
    )
    same_object["sha256"] = sha256_file(path)
    _json(corpus / "audit_recipe.json", changed)
    result = run_manifest(paper_path=paper, corpus_root=corpus, root=tmp_path / "self-certified")
    assert result["scientific_outcome"] == "partial_replication"
    validation = json.loads(
        (
            tmp_path
            / "self-certified/workspace/validated/validation_result.json"
        ).read_text()
    )
    assert validation["same_object_evidence_passed"] is False
    assert validation["same_object_comparisons"][0]["status"] == (
        "insufficient_identity_contract"
    )


def test_manifest_recipe_rejects_contract_and_gate_coverage_drift(tmp_path: Path) -> None:
    _, corpus, recipe = build_manifest_fixture(tmp_path)
    changed = copy.deepcopy(recipe)
    changed["evidence_contract"]["veto_diagnostics"] = ["invented-veto"]
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="veto_binding_mismatch"):
        ResearchRecipe.from_corpus(corpus)

    _json(corpus / "audit_recipe.json", recipe)
    changed = copy.deepcopy(recipe)
    changed["gate_coverage"] = changed["gate_coverage"][:-1]
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="gate_coverage_order_or_inventory"):
        ResearchRecipe.from_corpus(corpus)

    _json(corpus / "audit_recipe.json", recipe)
    changed = copy.deepcopy(recipe)
    del changed["report"]["environment_contract"]
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="report_environment_contract_missing"):
        ResearchRecipe.from_corpus(corpus)

    _json(corpus / "audit_recipe.json", recipe)
    changed = copy.deepcopy(recipe)
    changed["foundation_artifacts"] = [
        row for row in changed["foundation_artifacts"] if row["role"] != "reviewer_readback"
    ]
    for row in changed["gate_coverage"]:
        if row["gate_id"] == "reviewer_readback_gate":
            row["evidence_ids"] = ["source-main"]
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="reviewer_readback_gate:reviewer_readback"):
        ResearchRecipe.from_corpus(corpus)

    _json(corpus / "audit_recipe.json", recipe)
    changed = copy.deepcopy(recipe)
    for row in changed["gate_coverage"]:
        if row["gate_id"] == "figure_table_appendix_replication_gate":
            row.update(status="not_applicable", evidence_ids=["source-main"])
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="not_applicable_certificate_missing"):
        ResearchRecipe.from_corpus(corpus)

    _json(corpus / "audit_recipe.json", recipe)
    changed = copy.deepcopy(recipe)
    changed["report"]["replay"]["outputs"] = ["other.json"]
    _json(corpus / "audit_recipe.json", changed)
    with pytest.raises(AuditContractError, match="replay_runtime_output_binding_mismatch"):
        ResearchRecipe.from_corpus(corpus)


def test_manifest_no_run_with_prose_only_certificate_is_evidence_insufficient(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import run_manifest, validate_core_run

    paper, corpus, recipe = build_manifest_fixture(tmp_path)
    certificate = _write(corpus / "no_run.md", "No executable same-object route is available.\n")
    changed = copy.deepcopy(recipe)
    changed["runtime"] = {
        "mode": "no_run",
        "cpu_only": True,
        "timeout_seconds": 30,
        "environment": {},
        "outputs": [],
        "certificate_path": certificate.relative_to(corpus).as_posix(),
        "arguments": [],
        "script": None,
        "script_sha256": None,
    }
    changed["validation"] = {
        "document": "runtime_receipt.json",
        "checks": [],
        "primary_check_ids": [],
        "same_object_check_ids": [],
        "same_object_evidence_ids": [],
    }
    changed["ranking"] = {"mode": "declared_order", "direction": "minimize"}
    changed["report"]["replay"] = {"mode": "no_run", "timeout_seconds": 30}
    changed["evidence_contract"]["veto_diagnostics"] = ["runtime_not_executed"]
    changed["evidence_contract"]["explanatory_diagnostics"] = []
    for row in changed["gate_coverage"]:
        if row["gate_id"] == "executable_model_gate":
            row.update(
                status="not_applicable",
                evidence_ids=["no_run_certificate"],
                rationale="The no-run certificate records the unavailable executable route.",
            )
        if row["gate_id"] == "synthetic_validation_gate":
            row.update(
                status="not_applicable",
                evidence_ids=["no_run_certificate"],
                rationale="No runtime output exists to validate; blocker evidence controls.",
            )
    _json(corpus / "audit_recipe.json", changed)
    out = tmp_path / "no-run"
    result = run_manifest(paper_path=paper, corpus_root=corpus, root=out)
    assert result["accepted"] is True
    assert result["status"] == "closed"
    assert result["scientific_outcome"] == "no_defensible_reconstruction"
    decision = json.loads(
        (out / "workspace/reconstruction_decided/reconstruction_decision.json").read_text()
    )
    assert decision["failure_class"] == "evidence_insufficient"
    assert decision["winner"] is None
    assert validate_core_run(out)["accepted"] is True


def test_manifest_reviewed_no_run_evidence_closes_with_true_blocker(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import run_manifest

    paper, corpus, recipe = build_manifest_fixture(tmp_path)
    certificate = _json(
        corpus / "no_run.json",
        {
            "schema_version": "audit_true_scientific_blocker_evidence.v1",
            "blocker": "The required historical executable object is absent from the retained source set.",
            "review_status": "accepted_with_limits",
            "best_available_candidate": "candidate-a",
            "overturning_evidence": ["A hash-bound historical executable and output."],
        },
    )
    changed = copy.deepcopy(recipe)
    changed["runtime"] = {
        "mode": "no_run",
        "cpu_only": True,
        "timeout_seconds": 30,
        "environment": {},
        "outputs": [],
        "certificate_path": certificate.relative_to(corpus).as_posix(),
        "arguments": [],
        "script": None,
        "script_sha256": None,
    }
    changed["validation"] = {
        "document": "runtime_receipt.json",
        "checks": [],
        "primary_check_ids": [],
        "same_object_check_ids": [],
        "same_object_evidence_ids": [],
    }
    changed["ranking"] = {"mode": "declared_order", "direction": "minimize"}
    changed["report"]["replay"] = {"mode": "no_run", "timeout_seconds": 30}
    changed["evidence_contract"]["veto_diagnostics"] = ["runtime_not_executed"]
    changed["evidence_contract"]["explanatory_diagnostics"] = []
    for row in changed["gate_coverage"]:
        if row["gate_id"] in {"executable_model_gate", "synthetic_validation_gate"}:
            row.update(
                status="not_applicable",
                evidence_ids=["no_run_certificate"],
                rationale="Reviewed blocker evidence controls this unavailable route.",
            )
    _json(corpus / "audit_recipe.json", changed)
    result = run_manifest(paper_path=paper, corpus_root=corpus, root=tmp_path / "blocked")
    assert result["scientific_outcome"] == "true_blocked_with_reconstruction"
    receipt = json.loads(
        (tmp_path / "blocked/workspace/runtime/runtime_receipt.json").read_text(
            encoding="utf-8"
        )
    )
    assert receipt["process_count"] == 0
    report = (tmp_path / "blocked/report/reader_report.md").read_text(
        encoding="utf-8"
    )
    assert receipt["blocker"] in report
    assert "Runtime process count: `0`" in report
    assert all(item in report for item in receipt["overturning_evidence"])


@pytest.mark.parametrize("failure_mode", ["nonzero", "timeout"])
def test_manifest_runtime_failure_closes_with_blocker(
    tmp_path: Path, failure_mode: str
) -> None:
    from aipostdoc.audit.service import run_manifest, validate_core_run

    paper, corpus, recipe = build_manifest_fixture(tmp_path)
    script = corpus / recipe["runtime"]["script"]
    if failure_mode == "nonzero":
        script.write_text("raise SystemExit(7)\n", encoding="utf-8")
    else:
        script.write_text("import time\ntime.sleep(2)\n", encoding="utf-8")
        recipe["runtime"]["timeout_seconds"] = 1
    recipe["runtime"]["script_sha256"] = sha256_file(script)
    _json(corpus / "audit_recipe.json", recipe)
    out = tmp_path / failure_mode
    result = run_manifest(paper_path=paper, corpus_root=corpus, root=out)
    assert result["accepted"] is True
    assert result["scientific_outcome"] == "no_defensible_reconstruction"
    decision = json.loads(
        (out / "workspace/reconstruction_decided/reconstruction_decision.json").read_text()
    )
    assert decision["failure_class"] == "engineering_failure"
    assert decision["winner"] is None
    assert validate_core_run(out)["accepted"] is True


def test_manifest_repair_creates_linked_fresh_attempt(tmp_path: Path) -> None:
    from aipostdoc.audit.service import repair_manifest_run, run_manifest, validate_core_run

    failed_root = tmp_path / "failed-input"
    paper, corpus, _ = build_manifest_fixture(failed_root, failing_veto=True)
    parent = tmp_path / "parent"
    parent_result = run_manifest(paper_path=paper, corpus_root=corpus, root=parent)
    assert parent_result["scientific_outcome"] == "no_defensible_reconstruction"
    parent_state_before = (parent / "state.json").read_bytes()
    parent_events_before = (parent / "events.jsonl").read_bytes()

    repaired_root = tmp_path / "repaired-input"
    repaired_paper, repaired_corpus, _ = build_manifest_fixture(repaired_root)
    child = tmp_path / "child"
    repaired = repair_manifest_run(
        parent_root=parent,
        paper_path=repaired_paper,
        corpus_root=repaired_corpus,
        root=child,
        reason="Corrected the deliberately inverted veto thresholds.",
    )
    assert repaired["scientific_outcome"] == "exact_replication"
    assert repaired["repair_parent"]["run_dir"] == str(parent.resolve())
    child_roles = {row.role for row in AuditRunStore(child).artifacts()}
    assert {
        "repair_parent_manifest_snapshot",
        "repair_parent_state_snapshot",
        "repair_parent_events_snapshot",
        "repair_parent_artifacts_snapshot",
    } <= child_roles
    assert (parent / "state.json").read_bytes() == parent_state_before
    assert (parent / "events.jsonl").read_bytes() == parent_events_before
    shutil.rmtree(parent)
    assert validate_core_run(child)["accepted"] is True


def test_manifest_final_outputs_and_manifest_tamper_fail_validation(tmp_path: Path) -> None:
    from aipostdoc.audit.service import run_manifest, validate_core_run

    paper, corpus, _ = build_manifest_fixture(tmp_path)
    out = tmp_path / "run"
    run_manifest(paper_path=paper, corpus_root=corpus, root=out)
    (out / "report" / "run_report.json").write_text('{"tampered":true}\n')
    result = validate_core_run(out)
    assert result["accepted"] is False
    assert "final_output_content_mismatch:run_report.json" in result["errors"]

    integrity = json.loads((out / "report" / "final_integrity.json").read_text())
    integrity["files"]["run_report.json"] = sha256_file(out / "report" / "run_report.json")
    _json(out / "report" / "final_integrity.json", integrity)
    result = validate_core_run(out)
    assert result["accepted"] is False
    assert "final_integrity_state_binding_mismatch" in result["errors"]

    paper_close, corpus_close, _ = build_manifest_fixture(tmp_path / "close")
    out_close = tmp_path / "close-run"
    run_manifest(paper_path=paper_close, corpus_root=corpus_close, root=out_close)
    (out_close / "report" / "close_record.md").write_text("tampered\n")
    result = validate_core_run(out_close)
    assert result["accepted"] is False
    assert "final_output_content_mismatch:close_record.md" in result["errors"]

    paper2, corpus2, _ = build_manifest_fixture(tmp_path / "second")
    out2 = tmp_path / "run2"
    run_manifest(paper_path=paper2, corpus_root=corpus2, root=out2)
    manifest = json.loads((out2 / "manifest.json").read_text(encoding="utf-8"))
    manifest["paper_title"] = "Tampered"
    _json(out2 / "manifest.json", manifest)
    result = validate_core_run(out2)
    assert result["accepted"] is False
    assert "audit_manifest_identity_hash_mismatch" in result["errors"]

    manifest["manifest_identity_sha256"] = ""
    manifest["manifest_identity_sha256"] = __import__("hashlib").sha256(
        (json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n").encode()
    ).hexdigest()
    _json(out2 / "manifest.json", manifest)
    result = validate_core_run(out2)
    assert result["accepted"] is False
    assert "materialized_state_event_replay_mismatch" in result["errors"]


def test_manifest_code_package_is_copied_and_replayable(tmp_path: Path) -> None:
    from aipostdoc.audit.service import run_manifest

    paper, corpus, _ = build_manifest_fixture(tmp_path)
    out = tmp_path / "run"
    run_manifest(paper_path=paper, corpus_root=corpus, root=out)
    package = out / "report" / "code_package"
    script = package / "code" / "run_fixture.py"
    shutil.rmtree(corpus)
    replay_out = tmp_path / "standalone-replay"
    completed = subprocess.run(
        [sys.executable, str(script), "--out", str(replay_out)],
        cwd=package,
        capture_output=True,
        text=True,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    assert (replay_out / "result.json").is_file()
    manifest = json.loads((out / "report" / "code_package_manifest.json").read_text())
    assert manifest["environment_contract"] == {
        "python_version": "3.11 or newer",
        "dependencies": ["Python standard library only"],
        "cpu_only": True,
    }
    readback = json.loads((out / "report" / "reviewer_readback_result.json").read_text())
    assert readback["review_class"] == "automated_structural_readback"
    assert readback["independent_scientific_review"] is False
    replay_validation = json.loads(
        (out / "report" / "code_package_validation.json").read_text()
    )
    assert replay_validation["outputs"] == replay_validation["expected_outputs"]
    assert any(
        row.role == "code_package_file:code/run_fixture.py"
        for row in AuditRunStore(out).artifacts()
    )


def test_hp_gate_evaluation_and_report_preserve_partial_scientific_scope(
    tmp_path: Path,
) -> None:
    from aipostdoc.audit.service import run_manifest

    corpus = (
        Path(__file__).resolve().parents[1]
        / "docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/"
        "hodrick_prescott_1981"
    )
    result = run_manifest(
        paper_path=corpus / "paper.json",
        corpus_root=corpus,
        root=tmp_path / "hp",
    )
    assert result["scientific_outcome"] == "partial_replication"
    gates = json.loads((tmp_path / "hp/report/mission_gate_coverage.json").read_text())
    by_id = {row["gate_id"]: row for row in gates["gates"]}
    assert by_id["figure_table_appendix_replication_gate"]["status"] == "partial"
    assert by_id["reviewer_readback_gate"]["status"] == "partial"
    assert by_id["final_report_and_code_package_gate"]["status"] == "accepted"
    assert gates["accepted"] is False
    report = (tmp_path / "hp/report/reader_report.md").read_text()
    assert "## Mission Gate Results" in report
    assert "## Validation Diagnostics" in report
    assert "paper-table-1" in report or "not_table_1_replication" in report
    assert "paper-figure-1" in report or "not_figure_1_replication" in report
