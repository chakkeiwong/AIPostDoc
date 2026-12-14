from __future__ import annotations

import ast
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import shutil
import threading
from concurrent.futures import ThreadPoolExecutor

import pytest


BGS_SEED_FILES = (
    "bgs_final_committee_report_d447.tex",
    "bgs_final_committee_report_d447.pdf",
    "bgs_final_committee_report_d447_pdf_text.txt",
    "bgs_final_mathdevmcp_audit_close_record_d447.md",
    "bgs_final_senior_pi_readout_d447.md",
    "d447_label_and_claim_inventory.tsv",
    "d447_derivation_audit_report.md",
    "d447_assumption_and_claim_support_audit.md",
    "d447_math_code_alignment_audit.md",
    "d447_repair_queue.tsv",
    "d447_mathdevmcp_developer_feedback_2026_07_07.md",
)

REQUIRED_WORKFLOW_PHASES = (
    "intake_and_scope_gate",
    "durable_corpus_gate",
    "foundation_derivation_gate",
    "equation_notation_assumption_inventory_gate",
    "code_data_inventory_gate",
    "candidate_tree_gate",
    "executable_model_gate",
    "cross_implementation_alignment_gate",
    "synthetic_validation_gate",
    "figure_table_appendix_replication_gate",
    "best_available_reconstruction_gate",
    "final_report_and_code_package_gate",
    "reviewer_readback_gate",
)

V39_FRONTIER_NODE_ID = "v37_frontier_scheduler_ledger_implementation"
V39_FRONTIER_CLOSE_GATE_ID = "close_gate_v37_frontier_scheduler_ledger_implementation_v1"
V39_FRONTIER_EVIDENCE_PATH = "diagnostics/v39_frontier_scheduler_ledger_close_evidence.json"
V38_GOLDEN_ROOT = Path(__file__).parent / "fixtures" / "audit_replicate_v38_golden"

PHASE03A_AUTHORITY_FILENAMES = {
    "run_manifest.json",
    "controller_state.json",
    "frontier_node_ledger.jsonl",
    "frontier_definition_anchor.json",
    "frontier_transition_ledger.jsonl",
    "frontier_migration_ledger.jsonl",
    "scheduler_progress_ledger.jsonl",
    "scheduler_heartbeat.jsonl",
    "stop_checks.jsonl",
    "protected_actions.json",
    "authorization_records.jsonl",
    "controller_state_machine.json",
}

PHASE03A_AUTHORITY_WRITER_CLASSES = {
    "initialization": {
        "_initialize_bgs_backtest_run_locked",
        "_initialize_generic_audit_replicate_run_locked",
    },
    "legacy_bgs_authority_refresh": {
        "_write_bgs_replay_adapter_map_locked",
        "_write_phase_templates_locked",
        "_write_protected_actions_locked",
        "_write_state_machine_locked",
    },
    "frontier_close": {
        "_close_audit_replicate_frontier_node_locked",
    },
    "frontier_migration": {
        "_migrate_audit_replicate_frontier_v39_locked",
    },
    "scheduler_operation": {
        "_run_audit_replicate_scheduler_once_locked",
    },
    "stop_append": {
        "_check_audit_replicate_stop_locked",
    },
    "reviewed_evidence_replay": {
        "_run_reviewed_evidence_replay_locked",
    },
}

PHASE03A_NON_AUTHORITY_PUBLIC_WRITERS = {
    "write_candidate_family_registry",
    "write_foundation_contract",
    "write_foundation_workbench",
    "write_hypothesis_node",
    "write_implementation_manual",
    "write_no_run_certificate",
    "write_objective_delta",
    "write_pilot_screening",
    "write_report_blueprint",
    "write_report_draft_scaffold",
    "write_report_readiness",
    "write_runtime_rung",
    "write_same_object_bridge",
    "write_source_corpus_manifest",
    "write_tool_design_traceability",
}


def _write_seed_root(seed_root: Path) -> None:
    seed_root.mkdir(parents=True)
    for filename in BGS_SEED_FILES:
        (seed_root / filename).write_text(f"seed artifact: {filename}\n", encoding="utf-8")


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _read_jsonl(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _write_jsonl(path: Path, rows: list[dict[str, object]]) -> None:
    path.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def _initialize_test_run(tmp_path: Path, capsys, *, name: str = "bgs_run") -> Path:
    from aipostdoc.cli import main

    seed_root = tmp_path / f"{name}_seed"
    run_dir = tmp_path / name
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()
    return run_dir


def _initialize_generic_test_run(
    tmp_path: Path,
    capsys,
    *,
    name: str = "generic_run",
    paper_id: str = "STATIC-FIXTURE-001",
    title: str = "Static target-neutral fixture",
) -> Path:
    from aipostdoc.cli import main

    run_dir = tmp_path / name
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--profile",
                "generic_paper_v1",
                "--paper-id",
                paper_id,
                "--title",
                title,
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()
    return run_dir


def _write_valid_frontier_close_evidence(
    run_dir: Path,
    *,
    manifest_path: str = "diagnostics/v39_frontier_close_manifest.json",
) -> str:
    nodes = _read_jsonl(run_dir / "frontier_node_ledger.jsonl")
    gate = nodes[0]["close_gate"]
    evidence_path = run_dir / V39_FRONTIER_EVIDENCE_PATH
    evidence = {
        "schema_version": "audit_replicate_frontier_close_evidence.v1",
        "node_id": V39_FRONTIER_NODE_ID,
        "close_gate_id": V39_FRONTIER_CLOSE_GATE_ID,
        "focused_tests_passed": True,
        "evidence_free_close_rejected": True,
        "direct_status_edit_rejected": True,
        "authority_consumers_agree": True,
        "nonclaim_boundary": list(nodes[0]["nonclaim_boundary"][:-1]),
    }
    _write_json(evidence_path, evidence)
    evidence_bytes = evidence_path.read_bytes()
    manifest = {
        "schema_version": "audit_replicate_frontier_close_manifest.v1",
        "manifest_id": "v39_frontier_close_manifest_0001",
        "node_id": V39_FRONTIER_NODE_ID,
        "close_gate_id": V39_FRONTIER_CLOSE_GATE_ID,
        "artifacts": [
            {
                "role": "frontier_scheduler_ledger_close_evidence",
                "path": V39_FRONTIER_EVIDENCE_PATH,
                "expected_size_bytes": len(evidence_bytes),
                "expected_sha256": hashlib.sha256(evidence_bytes).hexdigest(),
                "validators": gate["required_artifacts"][0]["validators"],
            }
        ],
        "nonclaim_boundary": list(nodes[0]["nonclaim_boundary"][:-1]),
    }
    _write_json(run_dir / manifest_path, manifest)
    return manifest_path


def _write_valid_generic_frontier_close_evidence(
    run_dir: Path,
    *,
    manifest_path: str = "diagnostics/generic_intake_scope_close_manifest.json",
) -> str:
    nodes = _read_jsonl(run_dir / "frontier_node_ledger.jsonl")
    gate = nodes[0]["close_gate"]
    evidence_relative_path = "diagnostics/generic_intake_scope_close_evidence.json"
    evidence_path = run_dir / evidence_relative_path
    evidence = {
        "schema_version": "audit_replicate_generic_intake_close_evidence.v1",
        "node_id": "generic_intake_scope_evidence",
        "close_gate_id": "close_gate_generic_intake_scope_evidence_v1",
        "intake_contract_reviewed": True,
        "identity_scope_confirmed": True,
        "protected_boundaries_confirmed": True,
        "nonclaim_boundary": list(nodes[0]["nonclaim_boundary"]),
    }
    _write_json(evidence_path, evidence)
    evidence_bytes = evidence_path.read_bytes()
    manifest = {
        "schema_version": "audit_replicate_frontier_close_manifest.v1",
        "manifest_id": "generic_intake_scope_close_manifest_0001",
        "node_id": "generic_intake_scope_evidence",
        "close_gate_id": "close_gate_generic_intake_scope_evidence_v1",
        "artifacts": [
            {
                "role": "target_neutral_intake_scope_close_evidence",
                "path": evidence_relative_path,
                "expected_size_bytes": len(evidence_bytes),
                "expected_sha256": hashlib.sha256(evidence_bytes).hexdigest(),
                "validators": gate["required_artifacts"][0]["validators"],
            }
        ],
        "nonclaim_boundary": list(nodes[0]["nonclaim_boundary"]),
    }
    _write_json(run_dir / manifest_path, manifest)
    return manifest_path


def _write_synthetic_reviewed_package(
    tmp_path: Path,
    *,
    name: str = "reviewed_evidence",
) -> tuple[Path, Path, Path]:
    root = tmp_path / name
    role_paths = {
        "corpus_manifest": "corpus/manifest.jsonl",
        "technical_reading": "reading/technical.md",
        "source_code_alignment": "alignment/source_code.md",
        "package_readme": "package/README.md",
        "report_pdf": "package/report.pdf",
        "package_verifier": "package/verify_package.py",
        "reader_readback": "package/reader_readback.md",
    }
    files = []
    for role, relative in role_paths.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        content = f"synthetic frozen evidence for {role}\n".encode("utf-8")
        path.write_bytes(content)
        files.append(
            {
                "path": relative,
                "role": role,
                "sha256": hashlib.sha256(content).hexdigest(),
            }
        )
    manifest_path = root / "package/package_manifest.json"
    validation_path = root / "package/package_validation.json"
    _write_json(
        manifest_path,
        {
            "schema_version": "synthetic_reviewed_package_manifest.v1",
            "package_id": "synthetic_reviewed_package_001",
            "scientific_status": "preexisting_reviewed_result_with_limits",
            "files": files,
            "nonclaims": ["product_readiness", "fresh_scientific_execution"],
        },
    )
    _write_json(
        validation_path,
        {
            "schema_version": "synthetic_reviewed_package_validation.v1",
            "accepted": True,
            "errors": [],
            "scientific_status": "preexisting_reviewed_result_with_limits",
            "nonclaim": "Package validation is not product readiness or fresh science.",
        },
    )
    return root, manifest_path, validation_path


def _reviewed_evidence_cli_command(
    run_dir: Path,
    evidence_root: Path,
    manifest_path: Path,
    validation_path: Path,
    *,
    paper_id: str = "SYNTHETIC-PAPER-001",
    title: str = "Synthetic reviewed evidence fixture",
    interrupt_after: str | None = None,
) -> list[str]:
    command = [
        "audit-replicate",
        "reviewed-evidence-replay",
        "--paper-id",
        paper_id,
        "--title",
        title,
        "--evidence-root",
        str(evidence_root),
        "--package-manifest",
        str(manifest_path),
        "--package-validation",
        str(validation_path),
        "--out",
        str(run_dir),
    ]
    if interrupt_after is not None:
        command.extend(["--interrupt-after", interrupt_after])
    return command


def _run_file_snapshot(run_dir: Path) -> dict[str, bytes]:
    return {
        str(path.relative_to(run_dir)): path.read_bytes()
        for path in sorted(run_dir.rglob("*"))
        if path.is_file()
    }


def _run_tree_snapshot(run_dir: Path) -> dict[str, tuple[str, bytes]]:
    snapshot: dict[str, tuple[str, bytes]] = {}
    for path in sorted(run_dir.rglob("*")):
        relative_path = str(path.relative_to(run_dir))
        if path.is_symlink():
            snapshot[relative_path] = ("symlink", str(path.readlink()).encode("utf-8"))
        elif path.is_dir():
            snapshot[relative_path] = ("directory", b"")
        elif path.is_file():
            snapshot[relative_path] = ("file", path.read_bytes())
        else:
            snapshot[relative_path] = ("other", b"")
    return snapshot


def _copy_verified_v38_golden_run(tmp_path: Path, *, name: str = "v38_golden_run") -> Path:
    manifest = json.loads((V38_GOLDEN_ROOT / "fixture_manifest.json").read_text(encoding="utf-8"))
    # The pre-split Git object lives in DynareMCP's history.
    source = (V38_GOLDEN_ROOT / "audit_replicate_v38.py.txt").read_bytes()
    header = f"blob {len(source)}\0".encode("ascii")
    assert hashlib.sha1(header + source).hexdigest() == manifest["source_git_object_id"]
    assert hashlib.sha256(source).hexdigest() == manifest["source_git_blob_sha256"]
    assert manifest["generation_contract"] == "executed_frozen_HEAD_v38_module_not_v39_downgrade"
    assert manifest["v38_validation_status"] == "accepted"
    assert manifest["historical_stop_check_row_count"] == 1
    assert manifest["historical_scheduler_progress_row_count"] == 2
    assert manifest["historical_endpoint_verdict"] == "accepted_endpoint_passed"
    assert len(manifest["files"]) == manifest["file_count"]
    for record in manifest["files"]:
        path = V38_GOLDEN_ROOT / record["path"]
        assert path.stat().st_size == record["size_bytes"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == record["sha256"]

    run_dir = tmp_path / name
    shutil.copytree(V38_GOLDEN_ROOT / "run", run_dir)
    # Git does not retain empty directories required by the frozen V38 schema.
    for dirname in (
        "source_corpus",
        "foundation",
        "inventories",
        "candidate_tree",
        "code",
        "diagnostics",
        "figures_tables",
        "appendix_lanes",
        "report",
        "reviews",
    ):
        (run_dir / dirname).mkdir(exist_ok=True)
    namespace = {
        "__name__": "audit_replicate_v38_frozen_test",
        "__file__": str(Path(__file__).resolve().parents[1] / "src/aipostdoc/audit_replicate.py"),
    }
    exec(compile(source, manifest["source_git_object"], "exec"), namespace)
    validation = namespace["validate_audit_replicate_run"](run_dir)
    assert validation["accepted"], validation
    return run_dir


def _install_phase03a_lock_trace(monkeypatch, controller):
    from aipostdoc.audit.legacy import storage

    original_lock = storage._frontier_mutation_lock
    original_atomic_write = storage._atomic_write_bytes
    trace: dict[str, object] = {
        "depth": 0,
        "acquisitions": [],
        "authority_writes": [],
    }

    @contextmanager
    def traced_lock(run_dir: Path):
        assert trace["depth"] == 0, "frontier lock must not be acquired re-entrantly"
        trace["acquisitions"].append(Path(run_dir))
        trace["depth"] += 1
        try:
            with original_lock(run_dir):
                yield
        finally:
            trace["depth"] -= 1

    def traced_atomic_write(path: Path, data: bytes) -> None:
        target = Path(path)
        if target.name in PHASE03A_AUTHORITY_FILENAMES:
            trace["authority_writes"].append((target.name, trace["depth"]))
            assert trace["depth"] == 1, f"authority write outside shared lock: {target}"
        original_atomic_write(target, data)

    monkeypatch.setattr(storage, "_frontier_mutation_lock", traced_lock)
    monkeypatch.setattr(storage, "_atomic_write_bytes", traced_atomic_write)
    return trace


def test_audit_replicate_init_creates_valid_bgs_backtest_run(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)

    exit_code = main(
        [
            "audit-replicate",
            "init",
            "--paper",
            "BGS",
            "--seed-root",
            str(seed_root),
            "--out",
            str(run_dir),
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["paper_id"] == "BGS"
    assert (run_dir / "run_manifest.json").exists()
    assert (run_dir / "controller_state.json").exists()
    assert (run_dir / "source_corpus" / "corpus_manifest.json").exists()
    assert (run_dir / "candidate_tree" / "candidate_family_registry.json").exists()
    assert (run_dir / "bgs_backtest_gates.json").exists()
    assert (run_dir / "bgs_replay_adapter_manifest.json").exists()
    assert (run_dir / "phase_templates.json").exists()
    assert (run_dir / "repair_loop_policy.json").exists()
    assert (run_dir / "protected_actions.json").exists()
    assert (run_dir / "authorization_records.jsonl").exists()
    assert (run_dir / "controller_state_machine.json").exists()
    assert (run_dir / "pilot_screening_package.json").exists()
    assert (run_dir / "candidate_no_run_certificates.jsonl").exists()
    assert (run_dir / "foundation_contract.json").exists()
    assert (run_dir / "foundation" / "source_equation_sequence.json").exists()
    assert (run_dir / "foundation" / "source_grounded_notation_map.json").exists()
    assert (run_dir / "foundation" / "derivation_obligation_ledger.json").exists()
    assert (run_dir / "foundation" / "project_delta_map.json").exists()
    assert (run_dir / "foundation" / "reader_comprehension_repair_pass.json").exists()
    assert (run_dir / "inventories" / "assumption_inventory.json").exists()
    assert (run_dir / "code" / "code_or_no_run_alignment.json").exists()
    assert (run_dir / "human_report_blueprint.json").exists()
    assert (run_dir / "human_report_readiness.json").exists()
    assert (run_dir / "tool_design_traceability.json").exists()
    assert (run_dir / "tool_implementation_manual.json").exists()
    assert (run_dir / "report" / "tool_design_traceability.md").exists()
    assert (run_dir / "report" / "tool_implementation_manual.md").exists()
    assert (run_dir / "object_surfaces.jsonl").exists()
    assert (run_dir / "report_gate.json").exists()
    assert (run_dir / "frontier_definition_anchor.json").exists()
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""
    assert (run_dir / "frontier_migration_ledger.jsonl").read_text(encoding="utf-8") == ""

    frontier_nodes = _read_jsonl(run_dir / "frontier_node_ledger.jsonl")
    assert frontier_nodes[0]["close_gate"]["gate_id"] == V39_FRONTIER_CLOSE_GATE_ID
    anchor = json.loads((run_dir / "frontier_definition_anchor.json").read_text(encoding="utf-8"))
    assert anchor["ordered_node_ids"] == [V39_FRONTIER_NODE_ID]
    assert len(anchor["node_bindings"][0]["node_definition_sha256"]) == 64
    assert len(anchor["node_bindings"][0]["close_gate_sha256"]) == 64
    assert len(anchor["anchor_sha256"]) == 64

    manifest = json.loads((run_dir / "run_manifest.json").read_text(encoding="utf-8"))
    assert manifest["schema_version"] == "audit_replicate_run_manifest.v1"
    assert manifest["mode"] == "replay_backtest"
    assert manifest["expected_verdict"] == "RESTRICTED_FORENSIC_RECONSTRUCTION_ACCEPTED_WITH_EXPLICIT_NONCLAIMS"
    assert "not_product_ready_audit_replicate_automation" in manifest["nonclaim_boundary"]
    assert "not_final_BGS_truth" in manifest["nonclaim_boundary"]
    assert all(record["exists"] for record in manifest["seed_artifacts"])
    assert all(record["access_status"] == "local_file_present" for record in manifest["seed_artifacts"])
    assert all(record["hash_status"] == "sha256_computed" for record in manifest["seed_artifacts"])
    assert all(isinstance(record["sha256"], str) and len(record["sha256"]) == 64 for record in manifest["seed_artifacts"])
    assert all(isinstance(record["size_bytes"], int) and record["size_bytes"] > 0 for record in manifest["seed_artifacts"])

    source_witnesses = [
        json.loads(line)
        for line in (run_dir / "source_witnesses.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert all(record["access_status"] == "local_file_present" for record in source_witnesses)
    assert all(record["hash_status"] == "sha256_computed" for record in source_witnesses)
    assert {record["sha256"] for record in source_witnesses} == {
        record["sha256"] for record in manifest["seed_artifacts"]
    }

    surfaces = [
        json.loads(line)
        for line in (run_dir / "object_surfaces.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert surfaces[0]["surface_name"] == "active-lambda paper-shadow"
    assert surfaces[0]["surface_status"] == "restricted_surface_of_record"
    assert "final_full_BGS_model" in surfaces[0]["forbidden_conclusions"]

    validate_exit = main(["audit-replicate", "validate", str(run_dir)])
    validate_payload = json.loads(capsys.readouterr().out)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"

    status_exit = main(["audit-replicate", "status", str(run_dir)])
    status_payload = json.loads(capsys.readouterr().out)
    assert status_exit == 0
    assert status_payload["status"] == "accepted"
    assert status_payload["current_gate"] == "gate_07_report_readability"
    assert status_payload["gate_summary"]["accepted_gate_count"] == 7
    assert status_payload["resume_recommendation"] == "resume_allowed_at_next_frontier_phase24_replay_adapter_mapping"

    resume_exit = main(["audit-replicate", "resume", str(run_dir)])
    resume_payload = json.loads(capsys.readouterr().out)
    assert resume_exit == 0
    assert resume_payload["status"] == "accepted"
    assert resume_payload["resume_action"] == "continue_from_next_frontier"
    assert resume_payload["next_frontier"] == "phase24_replay_adapter_mapping"

    replay_map_exit = main(["audit-replicate", "replay-map", str(run_dir)])
    replay_map_payload = json.loads(capsys.readouterr().out)
    assert replay_map_exit == 0
    assert replay_map_payload["status"] == "accepted"
    assert replay_map_payload["workflow_phase_count"] == len(REQUIRED_WORKFLOW_PHASES)
    assert replay_map_payload["d447_phase_count"] == 6
    assert replay_map_payload["next_frontier"] == "phase25_phase_template_repair_loop_generalization"

    replay_manifest = json.loads((run_dir / "bgs_replay_adapter_manifest.json").read_text(encoding="utf-8"))
    assert replay_manifest["adapter_status"] == "referenced_existing_evidence_only"
    assert replay_manifest["evidence_mode_policy"]["forbidden_mode"] == "new_BGS_replication_evidence"
    assert {
        record["workflow_phase"] for record in replay_manifest["workflow_phase_mappings"]
    } == set(REQUIRED_WORKFLOW_PHASES)
    assert all(
        record["artifact_mode"] == "referenced_existing_evidence"
        for record in replay_manifest["workflow_phase_mappings"]
    )

    replay_status_exit = main(["audit-replicate", "status", str(run_dir)])
    replay_status_payload = json.loads(capsys.readouterr().out)
    assert replay_status_exit == 0
    assert replay_status_payload["status"] == "accepted"
    assert replay_status_payload["next_frontier"] == "phase25_phase_template_repair_loop_generalization"
    assert (
        replay_status_payload["resume_recommendation"]
        == "resume_allowed_at_next_frontier_phase25_phase_template_repair_loop_generalization"
    )

    phase_templates_exit = main(["audit-replicate", "phase-templates", str(run_dir)])
    phase_templates_payload = json.loads(capsys.readouterr().out)
    assert phase_templates_exit == 0
    assert phase_templates_payload["status"] == "accepted"
    assert phase_templates_payload["phase_template_count"] == len(REQUIRED_WORKFLOW_PHASES)
    assert phase_templates_payload["max_repair_rounds"] == 5
    assert phase_templates_payload["next_frontier"] == "phase26_protected_action_authorization_surface"

    templates = json.loads((run_dir / "phase_templates.json").read_text(encoding="utf-8"))
    assert {record["phase_id"] for record in templates["phase_templates"]} == set(REQUIRED_WORKFLOW_PHASES)
    assert all(record["evidence_contract"] for record in templates["phase_templates"])

    repair_policy = json.loads((run_dir / "repair_loop_policy.json").read_text(encoding="utf-8"))
    assert repair_policy["requires_focused_check_after_patch"] is True
    assert "scientific_truth_claim_boundary" in repair_policy["forbidden_boundary_crossings"]

    protected_actions_exit = main(["audit-replicate", "protected-actions", str(run_dir)])
    protected_actions_payload = json.loads(capsys.readouterr().out)
    assert protected_actions_exit == 0
    assert protected_actions_payload["status"] == "accepted"
    assert protected_actions_payload["protected_action_count"] > 0
    assert protected_actions_payload["next_frontier"] == "phase27_fresh_small_paper_pilot_authorization_packet"

    protected_policy = json.loads((run_dir / "protected_actions.json").read_text(encoding="utf-8"))
    by_action = {record["action_id"]: record for record in protected_policy["actions"]}
    assert by_action["local_validate_run_directory"]["default_allowed_without_explicit_authorization"] is True
    assert by_action["local_source_corpus_manifest_write"]["default_allowed_without_explicit_authorization"] is True
    assert by_action["local_candidate_family_registry_write"]["default_allowed_without_explicit_authorization"] is True
    assert by_action["run_dynare_runtime"]["requires_explicit_authorization"] is True
    assert by_action["local_hypothesis_node_write"]["default_allowed_without_explicit_authorization"] is True
    assert by_action["local_foundation_contract_write"]["default_allowed_without_explicit_authorization"] is True
    assert by_action["local_foundation_workbench_write"]["default_allowed_without_explicit_authorization"] is True
    assert by_action["local_implementation_manual_write"]["default_allowed_without_explicit_authorization"] is True

    safe_action_exit = main(
        [
            "audit-replicate",
            "check-action",
            str(run_dir),
            "--action",
            "local_validate_run_directory",
        ]
    )
    safe_action_payload = json.loads(capsys.readouterr().out)
    assert safe_action_exit == 0
    assert safe_action_payload["status"] == "accepted"
    assert safe_action_payload["gate_reason"] == "allowed_safe_local_action"

    runtime_action_exit = main(
        [
            "audit-replicate",
            "check-action",
            str(run_dir),
            "--action",
            "run_dynare_runtime",
        ]
    )
    runtime_action_payload = json.loads(capsys.readouterr().out)
    assert runtime_action_exit == 1
    assert runtime_action_payload["status"] == "blocked"
    assert runtime_action_payload["gate_reason"] == "blocked_requires_explicit_authorization:run_dynare_runtime"

    source_corpus_manifest_exit = main(["audit-replicate", "source-corpus-manifest", str(run_dir)])
    source_corpus_manifest_payload = json.loads(capsys.readouterr().out)
    assert source_corpus_manifest_exit == 0
    assert source_corpus_manifest_payload["status"] == "accepted"
    assert source_corpus_manifest_payload["source_slot_count"] == 7
    assert source_corpus_manifest_payload["seed_witness_count"] == len(BGS_SEED_FILES)

    corpus_manifest = json.loads((run_dir / "source_corpus" / "corpus_manifest.json").read_text(encoding="utf-8"))
    assert corpus_manifest["manifest_status"] == "local_corpus_intake_scaffold_not_public_retrieval"
    assert corpus_manifest["artifact_mode"] == "local_corpus_manifest_scaffold_not_source_capture"
    assert corpus_manifest["source_witness_ledger"] == "source_witnesses.jsonl"
    assert {slot["slot_id"] for slot in corpus_manifest["source_slots"]} == {
        "seed_paper_or_target",
        "published_appendix_or_supplement",
        "author_code_or_replication_package",
        "predecessor_foundation_sources",
        "citation_closure_sources",
        "errata_or_issue_threads",
        "access_blocker_records",
    }
    assert all(slot["current_entries"] == [] for slot in corpus_manifest["source_slots"])
    assert "bounded_public_retrieval" in corpus_manifest["blocked_without_extra_authorization"]
    assert "not_final_BGS_truth" in corpus_manifest["nonclaim_boundary"]

    state_machine_exit = main(["audit-replicate", "state-machine", str(run_dir)])
    state_machine_payload = json.loads(capsys.readouterr().out)
    assert state_machine_exit == 0
    assert state_machine_payload["status"] == "accepted"
    assert state_machine_payload["gate_count"] == len(REQUIRED_WORKFLOW_PHASES)
    assert state_machine_payload["transition_question_count"] == 4

    state_machine = json.loads((run_dir / "controller_state_machine.json").read_text(encoding="utf-8"))
    assert state_machine["machine_status"] == "local_design_schema_not_product_runtime"
    assert "local_artifact_completed_but_endpoint_open" in state_machine["invalid_stop_checker"]["invalid_stop_conditions"]
    assert "protected_actions" in state_machine["protected_action_boundary"]

    pilot_screening_exit = main(["audit-replicate", "pilot-screening", str(run_dir)])
    pilot_screening_payload = json.loads(capsys.readouterr().out)
    assert pilot_screening_exit == 0
    assert pilot_screening_payload["status"] == "accepted"
    assert pilot_screening_payload["criterion_count"] == 6
    assert pilot_screening_payload["verdict_class_count"] == 6

    pilot_screening = json.loads((run_dir / "pilot_screening_package.json").read_text(encoding="utf-8"))
    assert pilot_screening["package_status"] == "local_screening_schema_not_launched"
    assert pilot_screening["authorization_boundary"]["current_status"] == "not_authorized_for_public_retrieval_or_runtime"
    assert "candidate_requires_no_run_certificate" in pilot_screening["screening_verdict_classes"]
    assert "not_fresh_pilot_launched" in pilot_screening["nonclaim_boundary"]

    no_run_exit = main(
        [
            "audit-replicate",
            "no-run-certificate",
            str(run_dir),
            "--candidate-id",
            "PILOT_CANDIDATE_001",
            "--title",
            "TBD local candidate",
            "--blocking-action",
            "bounded_public_retrieval",
            "--reason",
            "Public retrieval is not authorized in this local phase.",
            "--unblocker",
            "Explicit bounded public retrieval authorization.",
            "--best-local-reconstruction",
            "Only a local candidate shell can be preserved before public sources are fetched.",
        ]
    )
    no_run_payload = json.loads(capsys.readouterr().out)
    assert no_run_exit == 0
    assert no_run_payload["status"] == "accepted"
    assert no_run_payload["certificate_count"] == 1
    assert no_run_payload["verdict_class"] == "candidate_requires_no_run_certificate"

    certificates = [
        json.loads(line)
        for line in (run_dir / "candidate_no_run_certificates.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert certificates[0]["certificate_status"] == "local_no_run_fallback_only"
    assert certificates[0]["blocking_protected_action"] == "bounded_public_retrieval"
    assert certificates[0]["route_statuses"]["public_source_route_status"] == (
        "blocked_pending_authorization:bounded_public_retrieval"
    )
    assert "not_fresh_pilot_launched" in certificates[0]["nonclaims"]

    no_run_validate_exit = main(["audit-replicate", "validate", str(run_dir)])
    no_run_validate_payload = json.loads(capsys.readouterr().out)
    assert no_run_validate_exit == 0
    assert no_run_validate_payload["status"] == "accepted"

    foundation_contract_exit = main(["audit-replicate", "foundation-contract", str(run_dir)])
    foundation_contract_payload = json.loads(capsys.readouterr().out)
    assert foundation_contract_exit == 0
    assert foundation_contract_payload["status"] == "accepted"
    assert foundation_contract_payload["foundation_role_count"] == 3
    assert foundation_contract_payload["obligation_count"] == 9
    assert foundation_contract_payload["forbidden_shortcut_count"] == 7

    foundation_contract = json.loads((run_dir / "foundation_contract.json").read_text(encoding="utf-8"))
    assert foundation_contract["contract_status"] == "local_foundation_contract_not_foundation_generation"
    assert foundation_contract["foundation_gate"]["gate_status"] == "contract_required_before_debugging"
    assert "candidate_tree_gate" in foundation_contract["foundation_gate"]["must_precede"]
    assert "primary_canonical_model" in {role["role_id"] for role in foundation_contract["selected_foundation_roles"]}
    assert "source_equation_sequence" in foundation_contract["required_obligations"]
    assert "broad_debugging_before_foundation" in foundation_contract["forbidden_shortcuts"]
    assert "validate_foundation_contract" in foundation_contract["early_diagnostics"]
    assert "run_dynare_runtime" in foundation_contract["blocked_without_extra_authorization"]
    assert "not_final_BGS_truth" in foundation_contract["nonclaim_boundary"]

    foundation_workbench_exit = main(["audit-replicate", "foundation-workbench", str(run_dir)])
    foundation_workbench_payload = json.loads(capsys.readouterr().out)
    assert foundation_workbench_exit == 0
    assert foundation_workbench_payload["status"] == "accepted"
    assert foundation_workbench_payload["workbench_file_count"] == 7

    source_sequence = json.loads(
        (run_dir / "foundation" / "source_equation_sequence.json").read_text(encoding="utf-8")
    )
    assert source_sequence["workbench_status"] == "local_scaffold_only_not_source_derived_foundation"
    assert source_sequence["entry_status"] == "empty_pending_source_reading"
    assert source_sequence["entries"] == []
    assert "source_equation_id" in source_sequence["required_entry_fields"]
    assert "not_final_BGS_truth" in source_sequence["nonclaim_boundary"]

    code_alignment = json.loads((run_dir / "code" / "code_or_no_run_alignment.json").read_text(encoding="utf-8"))
    assert code_alignment["obligation_id"] == "code_or_no_run_alignment"
    assert "forbidden_claim" in code_alignment["required_entry_fields"]

    report_blueprint_exit = main(["audit-replicate", "report-blueprint", str(run_dir)])
    report_blueprint_payload = json.loads(capsys.readouterr().out)
    assert report_blueprint_exit == 0
    assert report_blueprint_payload["status"] == "accepted"
    assert report_blueprint_payload["chapter_count"] == 13
    assert report_blueprint_payload["required_status_count"] == 11

    report_blueprint = json.loads((run_dir / "human_report_blueprint.json").read_text(encoding="utf-8"))
    assert report_blueprint["blueprint_status"] == "local_report_contract_not_generated_report"
    assert report_blueprint["chapter_architecture"]["ordered_groups"] == ["process_history", "tool_design"]
    assert report_blueprint["chapter_architecture"]["process_history_theme_sequence"][0] == (
        "replication_target_and_reader_orientation"
    )
    assert "appendix_i_l_best_reconstruction" in report_blueprint["chapter_architecture"]["process_history_theme_sequence"]
    assert "runtime_rungs_and_same_object_bridges" in report_blueprint["chapter_architecture"]["tool_design_theme_sequence"]
    chapter_groups = [row["chapter_group"] for row in report_blueprint["reader_facing_chapters"]]
    assert chapter_groups == ["process_history"] * 7 + ["tool_design"] * 6
    assert report_blueprint["reader_facing_chapters"][0]["chapter_id"] == "chapter_01_why_bgs_became_the_test_case"
    assert report_blueprint["reader_facing_chapters"][0]["title"] == "Why BGS Became The Test Case"
    assert report_blueprint["reader_facing_chapters"][7]["chapter_id"] == "chapter_08_intake_scope_and_corpus_tool_design"
    assert report_blueprint["reader_facing_chapters"][7]["title"] == "Tool Design: Intake, Scope, And Corpus"
    assert report_blueprint["anti_governance_substitution_rule"]["governance_files_are_not_report_content"] is True
    assert "candidate_no_run_certificates.jsonl" in report_blueprint["required_evidence_objects"]
    assert "same_object_bridges.jsonl" in report_blueprint["required_evidence_objects"]
    assert "foundation_contract.json" in report_blueprint["required_evidence_objects"]
    assert "runtime_or_no_run_certificate" in report_blueprint["code_and_package_evidence_requirements"]
    assert "same_object_bridge_status" in report_blueprint["code_and_package_evidence_requirements"]
    assert "final_BGS_truth" in report_blueprint["final_verdict_boundary"]["forbidden_verdicts_without_extra_evidence"]

    report_readiness_exit = main(["audit-replicate", "report-readiness", str(run_dir)])
    report_readiness_payload = json.loads(capsys.readouterr().out)
    assert report_readiness_exit == 0
    assert report_readiness_payload["status"] == "accepted"
    assert report_readiness_payload["chapter_count"] == 13
    assert report_readiness_payload["reader_prose_populated_chapter_count"] == 0
    assert report_readiness_payload["overall_report_status"] == "contracted_and_evidence_backed_not_reader_prose"

    report_readiness = json.loads((run_dir / "human_report_readiness.json").read_text(encoding="utf-8"))
    assert report_readiness["readiness_status"] == "local_gap_surface_not_generated_report"
    assert report_readiness["summary"]["generated_final_report"] is False
    assert all(row["chapter_status"] == "evidence_backed_contract" for row in report_readiness["chapter_statuses"])
    assert all(row["reader_prose_present"] is False for row in report_readiness["chapter_statuses"])
    assert "final_report_generated" in report_readiness["forbidden_conclusions"]

    report_draft_exit = main(["audit-replicate", "report-draft-scaffold", str(run_dir)])
    report_draft_payload = json.loads(capsys.readouterr().out)
    assert report_draft_exit == 0
    assert report_draft_payload["status"] == "accepted"
    report_draft_path = run_dir / "report" / "human_report_draft_scaffold.md"
    report_draft = report_draft_path.read_text(encoding="utf-8")
    assert "DRAFT SCAFFOLD ONLY" in report_draft
    assert "not a final report" in report_draft
    assert "Chapter architecture: short themed process-history chapters first, then tool-design chapters." in report_draft
    assert "Required process-history theme sequence:" in report_draft
    assert "`replication_target_and_reader_orientation`" in report_draft
    assert "`runtime_rungs_and_same_object_bridges`" in report_draft
    assert "Process-history chapters must read like a story" in report_draft
    assert "Tool-design chapters must translate the process-history lessons" in report_draft
    assert "Same-object bridge obligation:" in report_draft
    assert "Anti-padding rule:" in report_draft
    assert "## Code Forensics And Execution Routes" in report_draft
    assert "Chapter id: chapter_05_code_forensics_and_execution_routes" in report_draft
    assert "## Tool Design: Final Reports And Reviewers" in report_draft
    assert "Chapter id: chapter_12_final_report_and_reviewer_tool_design" in report_draft
    assert "Chapter group: process_history" in report_draft
    assert "Chapter group: tool_design" in report_draft
    assert "candidate_no_run_certificates.jsonl: present" in report_draft
    assert "same_object_bridges.jsonl: present" in report_draft
    assert "foundation_contract.json: present" in report_draft
    assert "TODO: Replace this placeholder" in report_draft
    assert "`not_final_BGS_truth`" in report_draft

    tool_traceability_exit = main(["audit-replicate", "tool-traceability", str(run_dir)])
    tool_traceability_payload = json.loads(capsys.readouterr().out)
    assert tool_traceability_exit == 0
    assert tool_traceability_payload["status"] == "accepted"
    assert tool_traceability_payload["requirement_count"] == 15
    assert tool_traceability_payload["status_counts"]["implemented_local_surface"] == 12
    assert tool_traceability_payload["status_counts"]["partial_local_surface"] == 1
    assert tool_traceability_payload["status_counts"]["blocked_pending_authorization"] == 1
    assert tool_traceability_payload["status_counts"]["planned_future_surface"] == 1

    tool_traceability = json.loads((run_dir / "tool_design_traceability.json").read_text(encoding="utf-8"))
    assert tool_traceability["traceability_status"] == "local_design_traceability_not_product_readiness"
    assert tool_traceability["summary"]["all_tool_design_chapters_represented"] is True
    represented_chapters = {row["source_chapter_id"] for row in tool_traceability["requirements"]}
    assert set(tool_traceability["status_vocabulary"]) == {
        "implemented_local_surface",
        "partial_local_surface",
        "blocked_pending_authorization",
        "planned_future_surface",
    }
    assert "chapter_13_roadmap_from_bgs_to_one_command_tool" in represented_chapters
    td03 = [row for row in tool_traceability["requirements"] if row["requirement_id"] == "TD03"][0]
    assert td03["implementation_status"] == "implemented_local_surface"
    assert "foundation_contract.json" in td03["implementation_surfaces"]
    assert "foundation/source_equation_sequence.json" in td03["implementation_surfaces"]
    assert "product_readiness" in tool_traceability["forbidden_conclusions"]

    candidate_family_registry_exit = main(["audit-replicate", "candidate-family-registry", str(run_dir)])
    candidate_family_registry_payload = json.loads(capsys.readouterr().out)
    assert candidate_family_registry_exit == 0
    assert candidate_family_registry_payload["status"] == "accepted"
    assert candidate_family_registry_payload["family_count"] == 5
    assert candidate_family_registry_payload["ranking_criterion_count"] == 5

    candidate_family_registry = json.loads(
        (run_dir / "candidate_tree" / "candidate_family_registry.json").read_text(encoding="utf-8")
    )
    assert candidate_family_registry["registry_status"] == "local_candidate_family_scaffold_not_algorithmic_discovery"
    assert candidate_family_registry["artifact_mode"] == "local_candidate_family_registry_not_final_candidate_set"
    assert candidate_family_registry["expansion_policy"]["expand_next"] == (
        "highest_ranked_live_family_with_source_or_code_rationale"
    )
    assert {family["family_id"] for family in candidate_family_registry["candidate_families"]} == {
        "baseline_foundation_family",
        "active_cbl_surface_family",
        "appendix_i_l_reconstruction_family",
        "obc_boundary_family",
        "pydsge_dynare_bridge_family",
    }
    assert "final_candidate_set" in candidate_family_registry["forbidden_conclusions"]
    assert "not_final_BGS_truth" in candidate_family_registry["nonclaim_boundary"]

    tool_traceability_md = (run_dir / "report" / "tool_design_traceability.md").read_text(encoding="utf-8")
    assert "Tool-Design Requirement Traceability Matrix" in tool_traceability_md
    assert "LOCAL DESIGN TRACEABILITY ONLY" in tool_traceability_md
    assert "bgs_replication_bumpy_ride_monograph_v15.tex" in tool_traceability_md
    assert "TD14: chapter_13_roadmap_from_bgs_to_one_command_tool" in tool_traceability_md
    assert "`not_product_readiness`" in tool_traceability_md

    implementation_manual_exit = main(["audit-replicate", "implementation-manual", str(run_dir)])
    implementation_manual_payload = json.loads(capsys.readouterr().out)
    assert implementation_manual_exit == 0
    assert implementation_manual_payload["status"] == "accepted"
    assert implementation_manual_payload["command_count"] >= 20
    assert implementation_manual_payload["status_counts"]["implemented_local_surface"] == implementation_manual_payload["command_count"]
    assert implementation_manual_payload["protected_action_count"] >= 9

    implementation_manual = json.loads((run_dir / "tool_implementation_manual.json").read_text(encoding="utf-8"))
    assert implementation_manual["manual_status"] == "local_controller_surface_manual_not_product_readiness"
    assert "bgs_replication_bumpy_ride_monograph_v18.tex" in implementation_manual["source_design_artifact"]
    assert set(implementation_manual["status_vocabulary"]) == {
        "implemented_local_surface",
        "partial_local_surface",
        "blocked_pending_authorization",
        "planned_future_surface",
    }
    commands = {row["command"]: row for row in implementation_manual["commands"]}
    assert "aipostdoc audit-replicate implementation-manual" in commands
    assert commands["aipostdoc audit-replicate implementation-manual"]["implementation_status"] == (
        "implemented_local_surface"
    )
    assert "tool_implementation_manual.json" in commands["aipostdoc audit-replicate implementation-manual"]["artifacts"]
    assert "bounded_public_retrieval" in implementation_manual["protected_actions"]
    assert "run_dynare_runtime" in implementation_manual["protected_actions"]
    assert "product_readiness" in implementation_manual["forbidden_conclusions"]
    assert "runtime_executed" in implementation_manual["forbidden_conclusions"]
    assert "planned_future_surface" in implementation_manual["gap_map"]
    assert "not_final_BGS_truth" in implementation_manual["nonclaim_boundary"]

    implementation_manual_md = (run_dir / "report" / "tool_implementation_manual.md").read_text(encoding="utf-8")
    assert "Audit-Replicate Compact Implementation Manual" in implementation_manual_md
    assert "LOCAL CONTROLLER SURFACE MANUAL ONLY" in implementation_manual_md
    assert "aipostdoc audit-replicate implementation-manual" in implementation_manual_md
    assert "`not_product_ready_audit_replicate_automation`" in implementation_manual_md

    hypothesis_node_exit = main(
        [
            "audit-replicate",
            "hypothesis-node",
            str(run_dir),
            "--node-id",
            "TEST_ACTIVE_CBL_NODE",
            "--lane",
            "Active CBL",
            "--ambiguity",
            "Zero liquidity can mean current-code zero or full-channel zero.",
            "--hypothesis",
            "Treat low-active restricted liquidity as the lead source-backed candidate.",
            "--source-support",
            "BGS paper prose plus local D447 active-CBL source comparison.",
            "--code-support",
            "package-local pydsge/Dynare restricted-surface evidence only.",
            "--diagnostic",
            "finite mechanics and same-surface likelihood checks on declared restricted surface.",
            "--falsifier",
            "same-object author artifact proving full-channel zero was intended.",
            "--rank-score",
            "0.73",
            "--nonclaim-boundary",
            "not_final_full_BGS_surface_authority",
        ]
    )
    hypothesis_node_payload = json.loads(capsys.readouterr().out)
    assert hypothesis_node_exit == 0
    assert hypothesis_node_payload["status"] == "accepted"
    assert hypothesis_node_payload["node_id"] == "TEST_ACTIVE_CBL_NODE"
    assert hypothesis_node_payload["node_count"] == 3

    nodes = [
        json.loads(line)
        for line in (run_dir / "hypothesis_nodes.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    authored = [row for row in nodes if row["node_id"] == "TEST_ACTIVE_CBL_NODE"][0]
    assert authored["schema_version"] == "audit_replicate_hypothesis_node.v1"
    assert authored["rank_score"] == 0.73
    assert authored["source_support"].startswith("BGS paper prose")
    assert authored["falsifier"].startswith("same-object author artifact")
    assert authored["nonclaim_boundary"] == "not_final_full_BGS_surface_authority"

    duplicate_node_exit = main(
        [
            "audit-replicate",
            "hypothesis-node",
            str(run_dir),
            "--node-id",
            "TEST_ACTIVE_CBL_NODE",
            "--lane",
            "Active CBL",
            "--ambiguity",
            "duplicate",
            "--hypothesis",
            "duplicate",
            "--source-support",
            "duplicate",
            "--code-support",
            "duplicate",
            "--diagnostic",
            "duplicate",
            "--falsifier",
            "duplicate",
            "--rank-score",
            "0.40",
        ]
    )
    duplicate_node_payload = json.loads(capsys.readouterr().out)
    assert duplicate_node_exit == 1
    assert duplicate_node_payload["status"] == "blocked"
    assert "duplicate_hypothesis_node_id:TEST_ACTIVE_CBL_NODE" in duplicate_node_payload["errors"]

    runtime_rung_exit = main(
        [
            "audit-replicate",
            "runtime-rung",
            str(run_dir),
            "--rung-id",
            "TEST_PARSE_DIAGNOSTIC",
            "--rung-class",
            "parse",
            "--object-id",
            "bgs_restricted_active_lambda_paper_shadow",
            "--implementation",
            "manual_local_probe",
            "--route",
            "no-runtime parse evidence placeholder",
            "--status",
            "diagnostic_only",
            "--primary-criterion",
            "The row records parse-rung evidence shape only.",
            "--veto-diagnostic",
            "runtime_not_authorized",
            "--explanatory-diagnostic",
            "no pydsge or Dynare command launched",
            "--allowed-claim",
            "Runtime evidence can be split into a parse rung.",
            "--forbidden-claim",
            "No runtime execution or parse success occurred.",
            "--next-action",
            "Use this rung shape when runtime is authorized or no-run is certified.",
        ]
    )
    runtime_rung_payload = json.loads(capsys.readouterr().out)
    assert runtime_rung_exit == 0
    assert runtime_rung_payload["status"] == "accepted"
    assert runtime_rung_payload["rung_id"] == "TEST_PARSE_DIAGNOSTIC"
    assert runtime_rung_payload["rung_class"] == "parse"
    assert runtime_rung_payload["rung_status"] == "diagnostic_only"
    assert runtime_rung_payload["rung_count"] == 2

    runtime_rungs = [
        json.loads(line)
        for line in (run_dir / "runtime_rungs.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    authored_rung = [row for row in runtime_rungs if row["rung_id"] == "TEST_PARSE_DIAGNOSTIC"][0]
    assert authored_rung["schema_version"] == "audit_replicate_runtime_rung.v1"
    assert authored_rung["artifact_mode"] == "local_runtime_rung_record_not_runtime_execution"
    assert "not_product_ready_audit_replicate_automation" in authored_rung["nonclaim_boundary"]

    duplicate_rung_exit = main(
        [
            "audit-replicate",
            "runtime-rung",
            str(run_dir),
            "--rung-id",
            "TEST_PARSE_DIAGNOSTIC",
            "--rung-class",
            "parse",
            "--object-id",
            "bgs_restricted_active_lambda_paper_shadow",
            "--implementation",
            "manual_local_probe",
            "--route",
            "duplicate",
            "--status",
            "diagnostic_only",
            "--primary-criterion",
            "duplicate",
            "--veto-diagnostic",
            "runtime_not_authorized",
            "--explanatory-diagnostic",
            "duplicate",
            "--allowed-claim",
            "duplicate",
            "--forbidden-claim",
            "No runtime execution occurred.",
            "--next-action",
            "duplicate",
        ]
    )
    duplicate_rung_payload = json.loads(capsys.readouterr().out)
    assert duplicate_rung_exit == 1
    assert duplicate_rung_payload["status"] == "blocked"
    assert "duplicate_runtime_rung_id:TEST_PARSE_DIAGNOSTIC" in duplicate_rung_payload["errors"]

    bridge_exit = main(
        [
            "audit-replicate",
            "same-object-bridge",
            str(run_dir),
            "--bridge-id",
            "TEST_RESTRICTED_BRIDGE",
            "--object-id",
            "bgs_restricted_active_lambda_paper_shadow",
            "--left-implementation",
            "package-local pydsge restricted surface evidence",
            "--right-implementation",
            "package-local Dynare restricted surface evidence",
            "--parameter-mapping-status",
            "partial",
            "--data-mapping-status",
            "partial",
            "--observable-mapping-status",
            "partial",
            "--evidence-class",
            "restricted_bridge",
            "--bridge-status",
            "partial",
            "--allowed-claim",
            "Scoped restricted bridge evidence can be discussed for the declared object.",
            "--forbidden-claim",
            "No function-level likelihood equality, exact replication, or final BGS truth is established.",
            "--next-action",
            "Only interpret parity diagnostics through this declared object boundary.",
        ]
    )
    bridge_payload = json.loads(capsys.readouterr().out)
    assert bridge_exit == 0
    assert bridge_payload["status"] == "accepted"
    assert bridge_payload["bridge_id"] == "TEST_RESTRICTED_BRIDGE"
    assert bridge_payload["evidence_class"] == "restricted_bridge"
    assert bridge_payload["bridge_count"] == 2

    bridges = [
        json.loads(line)
        for line in (run_dir / "same_object_bridges.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    authored_bridge = [row for row in bridges if row["bridge_id"] == "TEST_RESTRICTED_BRIDGE"][0]
    assert authored_bridge["schema_version"] == "audit_replicate_same_object_bridge.v1"
    assert authored_bridge["artifact_mode"] == "local_same_object_bridge_record_not_parity_execution"
    assert authored_bridge["parameter_mapping_status"] == "partial"
    assert "not_function_level_pydsge_Dynare_likelihood_equality" in authored_bridge["nonclaim_boundary"]

    duplicate_bridge_exit = main(
        [
            "audit-replicate",
            "same-object-bridge",
            str(run_dir),
            "--bridge-id",
            "TEST_RESTRICTED_BRIDGE",
            "--object-id",
            "bgs_restricted_active_lambda_paper_shadow",
            "--left-implementation",
            "duplicate",
            "--right-implementation",
            "duplicate",
            "--parameter-mapping-status",
            "partial",
            "--data-mapping-status",
            "partial",
            "--observable-mapping-status",
            "partial",
            "--evidence-class",
            "restricted_bridge",
            "--bridge-status",
            "partial",
            "--allowed-claim",
            "duplicate",
            "--forbidden-claim",
            "No function-level likelihood equality, exact replication, or final BGS truth is established.",
            "--next-action",
            "duplicate",
        ]
    )
    duplicate_bridge_payload = json.loads(capsys.readouterr().out)
    assert duplicate_bridge_exit == 1
    assert duplicate_bridge_payload["status"] == "blocked"
    assert "duplicate_same_object_bridge_id:TEST_RESTRICTED_BRIDGE" in duplicate_bridge_payload["errors"]


def test_audit_replicate_stop_check_rejects_invalid_artifact_stop(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "endpoint_open",
            "--safe-frontier-status",
            "safe_frontier_open",
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
            "--next-safe-node-or-true-blocker",
            "continue_with_TD08_runtime_rung_surface",
            "--stop-note",
            "A local artifact finished, but the endpoint and safe frontier remain open.",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["stop_verdict"] == "blocked"
    assert payload["valid_stop_condition"] is None
    assert "invalid_stop_no_valid_condition" in payload["errors"]
    assert "local_artifact_completed_but_endpoint_open" in payload["invalid_stop_conditions"]
    assert "single_diagnostic_passed_but_safe_frontier_remains" in payload["invalid_stop_conditions"]

    stop_checks = [
        json.loads(line)
        for line in (run_dir / "stop_checks.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert stop_checks[0]["stop_verdict"] == "blocked"
    assert stop_checks[0]["artifact_mode"] == "local_stop_enforcement_record_not_long_running_supervisor"

    validate_exit = main(["audit-replicate", "validate", str(run_dir)])
    validate_payload = json.loads(capsys.readouterr().out)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"


def test_audit_replicate_stop_check_accepts_budget_frontier_with_state_preserved(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "endpoint_open",
            "--safe-frontier-status",
            "safe_frontier_open",
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "declared_budget_frontier_reached_with_state_preserved",
            "--next-safe-node-or-true-blocker",
            "budget_frontier_reached_phase_close_preserves_next_safe_node",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["stop_verdict"] == "accepted"
    assert payload["valid_stop_condition"] == "declared_budget_frontier_reached_with_state_preserved"
    assert payload["next_safe_node_or_true_blocker"] == "budget_frontier_reached_phase_close_preserves_next_safe_node"


def test_audit_replicate_stop_check_rejects_v35_style_body_repair_frontier_stop(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "endpoint_open",
            "--safe-frontier-status",
            "safe_frontier_open",
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
            "--next-safe-node-or-true-blocker",
            "rewrite_design_remedy_case_studies_and_rerun_objective_delta_gate",
            "--stop-note",
            "V35-style local design blueprint exists, but V36 safe body repair and validator proof remain open.",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["next_safe_node_or_true_blocker"] == (
        "rewrite_design_remedy_case_studies_and_rerun_objective_delta_gate"
    )
    assert "local_artifact_completed_but_endpoint_open" in payload["invalid_stop_conditions"]
    assert "plan_patched_but_execution_obligation_open" in payload["invalid_stop_conditions"]


def test_audit_replicate_generic_profile_init_validate_status_and_resume(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    run_dir = tmp_path / "generic_run"
    command = [
        "audit-replicate",
        "init",
        "--profile",
        "generic_paper_v1",
        "--paper-id",
        "STATIC-FIXTURE-001",
        "--title",
        "Static target-neutral fixture",
        "--out",
        str(run_dir),
    ]
    assert main(command) == 0
    init_payload = json.loads(capsys.readouterr().out)

    assert init_payload["accepted"] is True
    assert init_payload["profile_id"] == "generic_paper_v1"
    assert init_payload["paper_id"] == "STATIC-FIXTURE-001"
    assert init_payload["paper_title"] == "Static target-neutral fixture"

    for operation in ("validate", "status", "resume"):
        assert main(["audit-replicate", operation, str(run_dir)]) == 0
        payload = json.loads(capsys.readouterr().out)
        assert payload["accepted"] is True
        assert payload["profile_id"] == "generic_paper_v1"
        assert payload["paper_id"] == "STATIC-FIXTURE-001"
        assert payload["paper_title"] == "Static target-neutral fixture"
        if operation != "validate":
            assert payload["current_gate"] == "intake_and_scope_gate"
            assert payload["next_frontier_node"]["node_id"] == "generic_intake_scope_evidence"


def test_audit_replicate_reviewed_evidence_replay_closes_with_limited_controller_state(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    evidence_root, manifest_path, validation_path = _write_synthetic_reviewed_package(tmp_path)
    run_dir = tmp_path / "reviewed_replay"

    assert main(
        _reviewed_evidence_cli_command(
            run_dir, evidence_root, manifest_path, validation_path
        )
    ) == 0
    result = json.loads(capsys.readouterr().out)

    assert result["accepted"] is True
    assert result["adapter_receipt_count"] == 1
    assert result["transition_count"] == 5
    assert result["model_execution_performed"] is False
    assert not (run_dir / ".audit_replicate_reviewed_evidence_replay.json").exists()
    receipt = _read_jsonl(run_dir / "diagnostics/reviewed_evidence_adapter_receipts.jsonl")
    assert receipt[0]["non_authoritative"] is True
    assert receipt[0]["controller_transition_authority"] is False
    transitions = _read_jsonl(run_dir / "diagnostics/reviewed_evidence_transitions.jsonl")
    assert len(transitions) == 5
    assert all(row["controller_owned"] is True for row in transitions)
    assert all(row["scientific_gate"] is False for row in transitions)
    close = json.loads(
        (run_dir / "diagnostics/reviewed_evidence_close.json").read_text(encoding="utf-8")
    )
    assert close["controller_scientific_status"] == "not_established_by_replay"
    assert close["report_status"] == "preexisting_report_bound_not_controller_authored"
    assert close["product_readiness"] is False
    state = json.loads((run_dir / "controller_state.json").read_text(encoding="utf-8"))
    assert state["scientific_status"] == "not_established_by_replay"
    assert state["report_status"] == "preexisting_report_bound_not_controller_authored"
    validation = json.loads(
        (run_dir / "diagnostics/reviewed_evidence_controller_validation.json").read_text(
            encoding="utf-8"
        )
    )
    assert validation["all_manifest_hashes_match"] is True
    assert validation["controller_recomputed_file_count"] == 7


def test_audit_replicate_reviewed_evidence_replay_is_idempotent_after_close(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    evidence_root, manifest_path, validation_path = _write_synthetic_reviewed_package(tmp_path)
    run_dir = tmp_path / "reviewed_replay_idempotent"
    command = _reviewed_evidence_cli_command(
        run_dir, evidence_root, manifest_path, validation_path
    )
    assert main(command) == 0
    capsys.readouterr()
    before = _run_file_snapshot(run_dir)

    assert main(command) == 0
    result = json.loads(capsys.readouterr().out)

    assert result["accepted"] is True
    assert result["adapter_receipt_count"] == 1
    assert result["transition_count"] == 5
    assert _run_file_snapshot(run_dir) == before


@pytest.mark.parametrize("interrupt_after", ["request", "adapter_receipt", "close"])
def test_audit_replicate_reviewed_evidence_resume_has_exactly_once_effects(
    tmp_path,
    capsys,
    interrupt_after: str,
) -> None:
    from aipostdoc.cli import main

    evidence_root, manifest_path, validation_path = _write_synthetic_reviewed_package(
        tmp_path, name=f"reviewed_evidence_{interrupt_after}"
    )
    run_dir = tmp_path / f"reviewed_replay_{interrupt_after}"
    assert main(
        _reviewed_evidence_cli_command(
            run_dir,
            evidence_root,
            manifest_path,
            validation_path,
            interrupt_after=interrupt_after,
        )
    ) == 1
    interrupted = json.loads(capsys.readouterr().out)
    assert interrupted["status"] == "interrupted_replay_state_preserved"
    assert interrupted["interrupted_after"] == interrupt_after

    assert main(
        _reviewed_evidence_cli_command(
            run_dir, evidence_root, manifest_path, validation_path
        )
    ) == 0
    resumed = json.loads(capsys.readouterr().out)

    assert resumed["accepted"] is True
    assert resumed["adapter_receipt_count"] == 1
    assert resumed["transition_count"] == 5
    assert len(_read_jsonl(run_dir / "diagnostics/reviewed_evidence_adapter_receipts.jsonl")) == 1
    assert len(_read_jsonl(run_dir / "diagnostics/reviewed_evidence_transitions.jsonl")) == 5
    assert main(["audit-replicate", "validate", str(run_dir)]) == 0
    assert json.loads(capsys.readouterr().out)["accepted"] is True


@pytest.mark.parametrize("drift", ["identity", "manifest_input", "validation_input"])
def test_audit_replicate_reviewed_evidence_resume_rejects_identity_or_input_drift(
    tmp_path,
    capsys,
    drift: str,
) -> None:
    from aipostdoc.cli import main

    evidence_root, manifest_path, validation_path = _write_synthetic_reviewed_package(
        tmp_path, name=f"reviewed_evidence_drift_{drift}"
    )
    run_dir = tmp_path / f"reviewed_replay_drift_{drift}"
    assert main(
        _reviewed_evidence_cli_command(
            run_dir,
            evidence_root,
            manifest_path,
            validation_path,
            interrupt_after="request",
        )
    ) == 1
    capsys.readouterr()
    if drift == "identity":
        command = _reviewed_evidence_cli_command(
            run_dir,
            evidence_root,
            manifest_path,
            validation_path,
            paper_id="SYNTHETIC-PAPER-CHANGED",
        )
    else:
        path = manifest_path if drift == "manifest_input" else validation_path
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["drift"] = True
        _write_json(path, payload)
        command = _reviewed_evidence_cli_command(
            run_dir, evidence_root, manifest_path, validation_path
        )
    before = _run_file_snapshot(run_dir)

    assert main(command) == 1
    blocked = json.loads(capsys.readouterr().out)

    assert blocked["accepted"] is False
    assert any("mismatch" in error for error in blocked["errors"])
    assert _run_file_snapshot(run_dir) == before


@pytest.mark.parametrize("tamper", ["manifest_file", "validation", "adapter_authority"])
def test_audit_replicate_reviewed_evidence_tamper_is_rejected(
    tmp_path,
    capsys,
    tamper: str,
) -> None:
    from aipostdoc.cli import main

    evidence_root, manifest_path, validation_path = _write_synthetic_reviewed_package(
        tmp_path, name=f"reviewed_evidence_tamper_{tamper}"
    )
    run_dir = tmp_path / f"reviewed_replay_tamper_{tamper}"
    interrupt_after = "adapter_receipt" if tamper == "adapter_authority" else "request"
    assert main(
        _reviewed_evidence_cli_command(
            run_dir,
            evidence_root,
            manifest_path,
            validation_path,
            interrupt_after=interrupt_after,
        )
    ) == 1
    capsys.readouterr()
    if tamper == "manifest_file":
        (evidence_root / "reading/technical.md").write_text("tampered\n", encoding="utf-8")
    elif tamper == "validation":
        validation = json.loads(validation_path.read_text(encoding="utf-8"))
        validation["accepted"] = False
        _write_json(validation_path, validation)
    else:
        adapter_path = run_dir / "diagnostics/reviewed_evidence_adapter_output.json"
        adapter = json.loads(adapter_path.read_text(encoding="utf-8"))
        adapter["non_authoritative"] = False
        _write_json(adapter_path, adapter)

    assert main(
        _reviewed_evidence_cli_command(
            run_dir, evidence_root, manifest_path, validation_path
        )
    ) == 1
    blocked = json.loads(capsys.readouterr().out)

    assert blocked["accepted"] is False
    assert any(
        token in error
        for error in blocked["errors"]
        for token in (
            "hash_drift",
            "hash_mismatch",
            "request_mismatch",
            "claims_authority",
            "receipt",
        )
    )


def test_audit_replicate_reviewed_evidence_rejects_unknown_adapter_before_write(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    evidence_root, manifest_path, validation_path = _write_synthetic_reviewed_package(tmp_path)
    run_dir = tmp_path / "unknown_adapter"
    command = _reviewed_evidence_cli_command(
        run_dir, evidence_root, manifest_path, validation_path
    )
    command[command.index("--out"):command.index("--out")] = [
        "--adapter-id",
        "unknown_adapter",
    ]

    assert main(command) == 1
    result = json.loads(capsys.readouterr().out)

    assert result["errors"] == ["reviewed_evidence_unknown_adapter:unknown_adapter"]
    assert not run_dir.exists()


@pytest.mark.parametrize("escape", ["manifest_outside", "manifest_symlink", "file_symlink"])
def test_audit_replicate_reviewed_evidence_rejects_escape_or_symlink(
    tmp_path,
    capsys,
    escape: str,
) -> None:
    from aipostdoc.cli import main

    evidence_root, manifest_path, validation_path = _write_synthetic_reviewed_package(
        tmp_path, name=f"reviewed_evidence_escape_{escape}"
    )
    if escape == "manifest_outside":
        outside = tmp_path / "outside_manifest.json"
        outside.write_bytes(manifest_path.read_bytes())
        manifest_path = outside
    elif escape == "manifest_symlink":
        real_manifest = manifest_path.with_name("real_manifest.json")
        real_manifest.write_bytes(manifest_path.read_bytes())
        manifest_path.unlink()
        manifest_path.symlink_to(real_manifest)
    else:
        linked = evidence_root / "reading/technical.md"
        target = linked.with_name("technical_real.md")
        target.write_bytes(linked.read_bytes())
        linked.unlink()
        linked.symlink_to(target)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        row = next(row for row in manifest["files"] if row["role"] == "technical_reading")
        row["sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
        _write_json(manifest_path, manifest)
    run_dir = tmp_path / f"reviewed_replay_escape_{escape}"

    assert main(
        _reviewed_evidence_cli_command(
            run_dir, evidence_root, manifest_path, validation_path
        )
    ) == 1
    blocked = json.loads(capsys.readouterr().out)

    assert blocked["accepted"] is False
    assert any(
        token in error
        for error in blocked["errors"]
        for token in ("outside_evidence_root", "must_be_regular_file", "missing_or_nonregular")
    )


def test_audit_replicate_reviewed_evidence_core_has_no_paper_specific_branch() -> None:
    from aipostdoc.audit.legacy import reviewed_evidence

    source = Path(reviewed_evidence.__file__).read_text(encoding="utf-8")
    replay_source = source[
        source.index("def run_reviewed_evidence_replay(") : source.index("\n__all__ =")
    ].lower()

    assert "hansen" not in replay_source
    assert "born_pfeifer" not in replay_source
    assert "born-pfeifer" not in replay_source
    assert "subprocess.run" in replay_source
    assert "run_model" not in replay_source


@pytest.mark.parametrize(
    "extra_args, expected_error",
    [
        ([], "audit_replicate_init_requires_legacy_paper_or_explicit_profile"),
        (["--profile", "unknown_profile"], "unknown_audit_replicate_profile"),
        (["--profile", "generic_paper_v1"], "generic_profile_requires_paper_id_and_title"),
        (
            ["--profile", "generic_paper_v1", "--paper-id", "STATIC-FIXTURE-001"],
            "generic_profile_requires_paper_id_and_title",
        ),
        (
            ["--profile", "generic_paper_v1", "--title", "Static fixture"],
            "generic_profile_requires_paper_id_and_title",
        ),
        (
            [
                "--paper",
                "BGS",
                "--profile",
                "generic_paper_v1",
                "--paper-id",
                "STATIC-FIXTURE-001",
                "--title",
                "Static fixture",
            ],
            "ambiguous_legacy_and_profile_init_arguments",
        ),
        (
            [
                "--profile",
                "generic_paper_v1",
                "--paper-id",
                "BGS",
                "--title",
                "Static fixture",
            ],
            "generic_identity_must_not_select_bgs",
        ),
        (
            [
                "--profile",
                "generic_paper_v1",
                "--paper-id",
                "   ",
                "--title",
                "Static fixture",
            ],
            "generic_identity_fields_must_be_nonempty",
        ),
    ],
)
def test_audit_replicate_profile_cli_rejects_invalid_identity_before_write(
    tmp_path,
    capsys,
    extra_args: list[str],
    expected_error: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = tmp_path / "must_not_exist"
    assert main(["audit-replicate", "init", *extra_args, "--out", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert payload["accepted"] is False
    assert expected_error in payload["errors"]
    assert not run_dir.exists()


def test_audit_replicate_generic_profile_has_empty_scientific_ledgers_and_no_bgs_leakage(
    tmp_path,
    capsys,
) -> None:
    run_dir = _initialize_generic_test_run(tmp_path, capsys)

    expected_empty_ledgers = {
        "source_witnesses.jsonl",
        "object_surfaces.jsonl",
        "hypothesis_nodes.jsonl",
        "candidate_tree/candidate_family_registry.jsonl",
        "runtime_rungs.jsonl",
        "validation_rungs.jsonl",
        "same_object_bridges.jsonl",
        "blocker_certificates.jsonl",
        "best_reconstruction_verdicts.jsonl",
        "report_objective_deltas.jsonl",
        "frontier_transition_ledger.jsonl",
        "frontier_migration_ledger.jsonl",
        "scheduler_progress_ledger.jsonl",
        "scheduler_heartbeat.jsonl",
        "stop_checks.jsonl",
        "authorization_records.jsonl",
    }
    for relative_path in expected_empty_ledgers:
        assert (run_dir / relative_path).read_text(encoding="utf-8") == ""

    assert not (run_dir / "bgs_backtest_gates.json").exists()
    assert not (run_dir / "bgs_replay_adapter_manifest.json").exists()
    assert not (run_dir / "report_gate.json").exists()
    assert not (run_dir / "human_report_readiness.json").exists()
    assert not (run_dir / "close_record.md").exists()

    forbidden_tokens = (
        "BGS",
        "D447",
        "active-lambda",
        "Appendix I",
        "Appendix L",
        "pydsge",
        "Dynare parity",
        "quantitative easing",
        "not_final_BGS_truth",
    )
    for path in sorted(run_dir.rglob("*")):
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            assert not any(token in text for token in forbidden_tokens), (path, text)

    state = json.loads((run_dir / "controller_state.json").read_text(encoding="utf-8"))
    assert state["accepted_scientific_gates"] == []
    assert state["scientific_status"] == "no_scientific_evidence_at_initialization"
    assert state["report_status"] == "not_started"
    assert state["close_status"] == "not_closed"


@pytest.mark.parametrize(
    "derived_identity",
    [
        "active-lambda mechanism",
        "pydsge implementation",
        "Dynare parity target",
        "Appendix I reconstruction",
        "Appendix J reconstruction",
        "Appendix K reconstruction",
        "Appendix L reconstruction",
        "QE mechanism",
        "quantitative easing mechanism",
    ],
)
def test_audit_replicate_generic_bgs_derived_identity_fails_before_run_creation(
    tmp_path,
    capsys,
    derived_identity: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = tmp_path / "must_not_exist"
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--profile",
                "generic_paper_v1",
                "--paper-id",
                "STATIC-IDENTITY-001",
                "--title",
                derived_identity,
                "--out",
                str(run_dir),
            ]
        )
        == 1
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["errors"] == ["generic_identity_must_not_select_bgs"]
    assert not run_dir.exists()


@pytest.mark.parametrize(
    "reinit_args",
    [
        ["--paper", "BGS"],
        ["--profile", "bgs_d447_replay_v1"],
    ],
)
def test_audit_replicate_generic_run_rejects_bgs_reinitialization_without_tree_change(
    tmp_path,
    capsys,
    reinit_args: list[str],
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    seed_root = tmp_path / "reinit_seed"
    _write_seed_root(seed_root)
    before = _run_tree_snapshot(run_dir)

    assert (
        main(
            [
                "audit-replicate",
                "init",
                *reinit_args,
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 1
    )
    payload = json.loads(capsys.readouterr().out)

    assert payload["accepted"] is False
    assert payload["errors"] == ["output_directory_must_be_empty"]
    assert _run_tree_snapshot(run_dir) == before


@pytest.mark.parametrize("target_profile", ["generic", "legacy_bgs", "explicit_bgs"])
def test_audit_replicate_bgs_run_rejects_all_reinitialization_without_tree_change(
    tmp_path,
    capsys,
    target_profile: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys, name=f"bgs_reinit_{target_profile}")
    seed_root = tmp_path / f"bgs_reinit_{target_profile}_second_seed"
    _write_seed_root(seed_root)
    if target_profile == "generic":
        profile_args = [
            "--profile",
            "generic_paper_v1",
            "--paper-id",
            "STATIC-REINIT-001",
            "--title",
            "Static reinitialization target",
        ]
    elif target_profile == "legacy_bgs":
        profile_args = ["--paper", "BGS", "--seed-root", str(seed_root)]
    else:
        profile_args = [
            "--profile",
            "bgs_d447_replay_v1",
            "--seed-root",
            str(seed_root),
        ]
    before = _run_tree_snapshot(run_dir)

    assert main(["audit-replicate", "init", *profile_args, "--out", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)

    assert payload["accepted"] is False
    assert payload["errors"] == ["output_directory_must_be_empty"]
    assert _run_tree_snapshot(run_dir) == before


@pytest.mark.parametrize(
    "entry_point",
    ["aggregate_bgs", "aggregate_generic", "direct_bgs", "direct_generic"],
)
def test_phase03a_initializers_acquire_one_nonreentrant_shared_lock(
    tmp_path,
    monkeypatch,
    entry_point: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = tmp_path / entry_point / "nested" / "run"
    seed_root = tmp_path / f"{entry_point}_seed"
    _write_seed_root(seed_root)
    identity = controller.resolve_initialization_profile(
        legacy_paper=None,
        profile_id="generic_paper_v1",
        paper_id="STATIC-LOCK-001",
        paper_title="Static lock-unification fixture",
    )
    trace = _install_phase03a_lock_trace(monkeypatch, controller)

    if entry_point == "aggregate_bgs":
        result = controller.initialize_audit_replicate_run(
            run_dir,
            legacy_paper="BGS",
            seed_root=seed_root,
        )
    elif entry_point == "aggregate_generic":
        result = controller.initialize_audit_replicate_run(
            run_dir,
            profile_id="generic_paper_v1",
            paper_id="STATIC-LOCK-001",
            paper_title="Static lock-unification fixture",
        )
    elif entry_point == "direct_bgs":
        result = controller.initialize_bgs_backtest_run(run_dir, seed_root=seed_root)
    else:
        result = controller.initialize_generic_audit_replicate_run(
            run_dir,
            identity=identity,
        )

    assert result["accepted"] is True
    assert trace["acquisitions"] == [run_dir]
    assert trace["depth"] == 0
    assert trace["authority_writes"]
    assert all(depth == 1 for _, depth in trace["authority_writes"])


@pytest.mark.parametrize("profile", ["generic", "explicit_bgs"])
def test_phase03a_accepted_reinitialization_attempts_zero_run_tree_mutation_apis(
    tmp_path,
    capsys,
    monkeypatch,
    profile: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    if profile == "generic":
        run_dir = _initialize_generic_test_run(tmp_path, capsys, name="generic_reinit_trace")
        invocation = lambda: controller.initialize_audit_replicate_run(
            run_dir,
            profile_id="generic_paper_v1",
            paper_id="STATIC-REINIT-TRACE-001",
            paper_title="Static reinitialization trace",
        )
    else:
        run_dir = _initialize_test_run(tmp_path, capsys, name="bgs_reinit_trace")
        seed_root = tmp_path / "bgs_reinit_trace_second_seed"
        _write_seed_root(seed_root)
        invocation = lambda: controller.initialize_audit_replicate_run(
            run_dir,
            profile_id="bgs_d447_replay_v1",
            seed_root=seed_root,
        )

    before = _run_tree_snapshot(run_dir)
    mutation_attempts: list[str] = []
    original_mkdir = Path.mkdir

    def forbidden_atomic_write(path: Path, data: bytes) -> None:
        mutation_attempts.append(f"atomic_write:{path}")
        raise AssertionError("accepted-run reinitialization attempted an atomic write")

    def forbidden_text_write(path: Path, text: str) -> None:
        mutation_attempts.append(f"text_write:{path}")
        raise AssertionError("accepted-run reinitialization attempted a text write")

    def traced_mkdir(path: Path, *args, **kwargs) -> None:
        target = Path(path)
        if target == run_dir or run_dir in target.parents:
            mutation_attempts.append(f"mkdir:{target}")
            raise AssertionError("accepted-run reinitialization attempted mkdir")
        original_mkdir(path, *args, **kwargs)

    monkeypatch.setattr(controller, "_atomic_write_bytes", forbidden_atomic_write)
    monkeypatch.setattr(controller, "_write_text", forbidden_text_write)
    monkeypatch.setattr(Path, "mkdir", traced_mkdir)

    result = invocation()

    assert result["accepted"] is False
    assert result["errors"] == ["output_directory_must_be_empty"]
    assert mutation_attempts == []
    assert _run_tree_snapshot(run_dir) == before


def test_phase03a_initializer_rejects_dangling_symlink_before_parent_or_lock_creation(
    tmp_path,
) -> None:
    import aipostdoc.audit_replicate as controller

    target_parent = tmp_path / "missing_target_parent"
    output_dir = tmp_path / "dangling_output"
    output_dir.symlink_to(target_parent / "run")
    lock_path = target_parent / ".run.audit_replicate_frontier.lock"

    result = controller.initialize_audit_replicate_run(
        output_dir,
        profile_id="generic_paper_v1",
        paper_id="STATIC-DANGLING-SYMLINK-001",
        paper_title="Static dangling symlink fixture",
    )

    assert result["accepted"] is False
    assert result["errors"] == [
        "frontier_mutation_lock_failed:frontier_run_directory_must_not_be_symlink"
    ]
    assert output_dir.is_symlink()
    assert not target_parent.exists()
    assert not lock_path.exists()


def test_phase03a_bound_authority_write_requires_exact_held_run_lock(
    tmp_path,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = tmp_path / "guarded_run"
    other_run_dir = tmp_path / "other_run"
    run_dir.mkdir()
    other_run_dir.mkdir()
    target = run_dir / "controller_state.json"
    payload = {"guard": "must_not_write_without_exact_lock"}

    with pytest.raises(
        OSError,
        match="frontier_authority_write_requires_matching_lock:controller_state.json",
    ):
        controller._write_json(target, payload)
    assert not target.exists()

    with controller._frontier_mutation_lock(other_run_dir):
        with pytest.raises(
            OSError,
            match="frontier_authority_write_lock_path_mismatch:controller_state.json",
        ):
            controller._write_json(target, payload)
    assert not target.exists()

    with controller._frontier_mutation_lock(run_dir):
        controller._write_json(target, payload)
    assert json.loads(target.read_text(encoding="utf-8")) == payload


def test_phase03a_parent_run_lock_cannot_authorize_nested_child_run_write(
    tmp_path,
) -> None:
    import aipostdoc.audit_replicate as controller

    parent_run = tmp_path / "parent_run"
    child_run = parent_run / "child_run"
    child_run.mkdir(parents=True)
    target = child_run / "controller_state.json"
    payload = {"guard": "child_run_requires_its_own_lock"}

    with controller._frontier_mutation_lock(parent_run):
        with pytest.raises(
            OSError,
            match="frontier_authority_write_path_not_allowed:child_run/controller_state.json",
        ):
            controller._write_json(target, payload)
    assert not target.exists()

    with controller._frontier_mutation_lock(child_run):
        controller._write_json(target, payload)
    assert json.loads(target.read_text(encoding="utf-8")) == payload


def test_phase03a_parent_run_lock_rejects_nested_child_authority_symlink(
    tmp_path,
) -> None:
    import aipostdoc.audit_replicate as controller

    parent_run = tmp_path / "parent_run"
    child_run = parent_run / "child_run"
    child_run.mkdir(parents=True)
    parent_target = parent_run / "controller_state.json"
    parent_payload = {"guard": "parent_authority_must_remain_unchanged"}
    parent_target.write_text(json.dumps(parent_payload), encoding="utf-8")
    child_target = child_run / "controller_state.json"
    child_target.symlink_to("../controller_state.json")

    with controller._frontier_mutation_lock(parent_run):
        with pytest.raises(
            OSError,
            match="frontier_authority_write_path_must_not_be_symlink:controller_state.json",
        ):
            controller._write_json(
                child_target,
                {"guard": "must_not_replace_nested_symlink"},
            )

    assert child_target.is_symlink()
    assert json.loads(parent_target.read_text(encoding="utf-8")) == parent_payload


@pytest.mark.parametrize(
    ("writer_name", "expected_authority_files"),
    [
        ("write_bgs_replay_adapter_map", {"controller_state.json"}),
        ("write_phase_templates", {"controller_state.json"}),
        (
            "write_protected_actions",
            {
                "controller_state.json",
                "protected_actions.json",
                "authorization_records.jsonl",
            },
        ),
        ("write_state_machine", {"controller_state_machine.json"}),
    ],
)
def test_phase03a_legacy_authority_refreshers_hold_shared_lock_at_bound_writes(
    tmp_path,
    capsys,
    monkeypatch,
    writer_name: str,
    expected_authority_files: set[str],
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys, name=f"lock_{writer_name}")
    trace = _install_phase03a_lock_trace(monkeypatch, controller)

    result = getattr(controller, writer_name)(run_dir)

    assert result["accepted"] is True
    assert trace["acquisitions"] == [run_dir]
    assert trace["depth"] == 0
    assert {name for name, _ in trace["authority_writes"]} == expected_authority_files
    assert all(depth == 1 for _, depth in trace["authority_writes"])


@pytest.mark.parametrize("writer_class", ["close", "migration", "scheduler", "stop"])
def test_phase03a_existing_authority_writer_classes_retain_one_shared_lock(
    tmp_path,
    capsys,
    monkeypatch,
    writer_class: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    if writer_class == "migration":
        run_dir = _copy_verified_v38_golden_run(tmp_path, name="lock_migration")
    else:
        run_dir = _initialize_test_run(tmp_path, capsys, name=f"lock_{writer_class}")
    manifest_path = (
        _write_valid_frontier_close_evidence(run_dir) if writer_class == "close" else None
    )
    trace = _install_phase03a_lock_trace(monkeypatch, controller)

    if writer_class == "close":
        result = controller.close_audit_replicate_frontier_node(
            run_dir,
            node_id=V39_FRONTIER_NODE_ID,
            evidence_manifest=str(manifest_path),
        )
    elif writer_class == "migration":
        result = controller.migrate_audit_replicate_frontier_v39(run_dir)
    elif writer_class == "scheduler":
        result = controller.run_audit_replicate_scheduler_once(
            run_dir,
            mode="continue_once",
        )
    else:
        result = controller.check_audit_replicate_stop(
            run_dir,
            endpoint_status="endpoint_open",
            safe_frontier_status="safe_frontier_open",
            senior_pi_boundary_status="no_senior_PI_boundary",
            budget_frontier_status="budget_frontier_not_reached",
            next_safe_node_or_true_blocker=V39_FRONTIER_NODE_ID,
        )

    assert result["accepted"] is (writer_class != "stop")
    assert trace["acquisitions"] == [run_dir]
    assert trace["depth"] == 0
    assert trace["authority_writes"]
    assert all(depth == 1 for _, depth in trace["authority_writes"])


def _phase03a_function_call_graph(tree: ast.Module) -> dict[str, set[str]]:
    functions = {
        node.name: node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    return {
        name: {
            call.func.id
            for call in ast.walk(node)
            if isinstance(call, ast.Call)
            and isinstance(call.func, ast.Name)
            and call.func.id in functions
        }
        for name, node in functions.items()
    }


def _phase03a_literal_authority_mutation_roots(tree: ast.Module) -> set[str]:
    mutation_names = {
        "_write_json",
        "_write_jsonl",
        "_write_text",
        "_atomic_write_bytes",
        "_append_exact_jsonl_row",
    }
    roots: set[str] = set()
    for function in (
        node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ):
        for call in ast.walk(function):
            if not isinstance(call, ast.Call) or not isinstance(call.func, ast.Name):
                continue
            if call.func.id not in mutation_names or not call.args:
                continue
            target_literals = {
                node.value
                for node in ast.walk(call.args[0])
                if isinstance(node, ast.Constant) and isinstance(node.value, str)
            }
            if target_literals & PHASE03A_AUTHORITY_FILENAMES:
                roots.add(function.name)
                break
    return roots


def _phase03a_public_mutation_entry_points(
    tree: ast.Module,
    call_graph: dict[str, set[str]],
) -> set[str]:
    functions = {
        node.name: node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    mutation_names = {
        "_write_json",
        "_write_jsonl",
        "_write_text",
        "_atomic_write_bytes",
        "_append_exact_jsonl_row",
    }
    direct_mutators = {
        name
        for name, function in functions.items()
        if any(
            isinstance(call, ast.Call)
            and isinstance(call.func, ast.Name)
            and call.func.id in mutation_names
            for call in ast.walk(function)
        )
    }

    def reaches_mutation(start: str) -> bool:
        visited: set[str] = set()
        pending = [start]
        while pending:
            current = pending.pop()
            if current in visited:
                continue
            visited.add(current)
            if current in direct_mutators:
                return True
            pending.extend(call_graph.get(current, set()) - visited)
        return False

    return {
        name
        for name in functions
        if not name.startswith("_") and reaches_mutation(name)
    }


def _phase03a_sensitive_call_forms(tree: ast.Module) -> set[tuple[str, str]]:
    sensitive_methods = {
        "chmod",
        "chown",
        "copy",
        "copy2",
        "copyfile",
        "copytree",
        "create",
        "fdopen",
        "fchmod",
        "fchown",
        "ftruncate",
        "hardlink_to",
        "link",
        "mkdir",
        "makedirs",
        "mkdtemp",
        "mkstemp",
        "mknod",
        "move",
        "open",
        "remove",
        "removedirs",
        "rename",
        "renames",
        "replace",
        "rmdir",
        "rmtree",
        "symlink",
        "symlink_to",
        "touch",
        "truncate",
        "unlink",
        "write",
        "write_bytes",
        "write_text",
        "writelines",
    }
    dynamic_names = {
        "__import__",
        "compile",
        "delattr",
        "eval",
        "exec",
        "getattr",
        "globals",
        "locals",
        "open",
        "setattr",
        "vars",
    }
    forms: set[tuple[str, str]] = set()
    for function in (
        node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ):
        for call in ast.walk(function):
            if not isinstance(call, ast.Call):
                continue
            if isinstance(call.func, ast.Name) and call.func.id in dynamic_names:
                forms.add((function.name, call.func.id))
                continue
            if not isinstance(call.func, ast.Attribute):
                continue
            qualified_name = ast.unparse(call.func)
            root = ast.unparse(call.func.value)
            if call.func.attr in sensitive_methods or root in {
                "fcntl",
                "os",
                "shutil",
                "tempfile",
            }:
                forms.add((function.name, qualified_name))
    return forms


def _phase03a_mutation_alias_forms(tree: ast.Module) -> set[tuple[str, str]]:
    mutation_names = {
        "chmod",
        "makedirs",
        "mkdir",
        "mkstemp",
        "move",
        "open",
        "remove",
        "rename",
        "replace",
        "rmdir",
        "rmtree",
        "touch",
        "unlink",
        "write",
        "write_bytes",
        "write_text",
    }
    aliases: set[tuple[str, str]] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            for imported in node.names:
                if imported.name in mutation_names:
                    aliases.add(("import", f"{node.module}.{imported.name}"))
        elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr)):
            value = node.value
            if isinstance(value, ast.Attribute) and value.attr in mutation_names:
                aliases.add(("assignment", ast.unparse(value)))
            elif isinstance(value, ast.Name) and value.id in mutation_names:
                aliases.add(("assignment", value.id))
    return aliases


def _phase03a_callable_parameter_forms(tree: ast.Module) -> set[tuple[str, str]]:
    forms: set[tuple[str, str]] = set()
    for function in (
        node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ):
        parameter_names = {
            argument.arg
            for argument in (
                list(function.args.posonlyargs)
                + list(function.args.args)
                + list(function.args.kwonlyargs)
            )
        }
        if function.args.vararg is not None:
            parameter_names.add(function.args.vararg.arg)
        if function.args.kwarg is not None:
            parameter_names.add(function.args.kwarg.arg)
        for call in ast.walk(function):
            if (
                isinstance(call, ast.Call)
                and isinstance(call.func, ast.Name)
                and call.func.id in parameter_names
            ):
                forms.add((function.name, call.func.id))
    return forms


def _phase03a_import_forms(tree: ast.Module) -> set[str]:
    return {
        ast.unparse(node)
        for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
    }


def _phase03a_semantic_ast_sha256(tree: ast.Module) -> str:
    semantic_tree = ast.dump(tree, annotate_fields=True, include_attributes=False)
    return hashlib.sha256(semantic_tree.encode("utf-8")).hexdigest()


def test_phase03a_static_authority_writer_inventory_is_closed_and_single_level() -> None:
    legacy_root = Path(__file__).resolve().parents[1] / "src/aipostdoc/audit/legacy"
    trees = {
        path.stem: ast.parse(path.read_text(encoding="utf-8"))
        for path in legacy_root.glob("*.py")
        if path.name not in {"__init__.py"}
    }
    functions: dict[str, ast.FunctionDef | ast.AsyncFunctionDef] = {}
    owners: dict[str, str] = {}
    for module_name, tree in trees.items():
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                assert node.name not in functions, node.name
                functions[node.name] = node
                owners[node.name] = module_name
    assert len(functions) == 347

    expected_locked_roots = set().union(*PHASE03A_AUTHORITY_WRITER_CLASSES.values())
    public_to_private = {
        "initialize_audit_replicate_run": {
            "_initialize_bgs_backtest_run_locked",
            "_initialize_generic_audit_replicate_run_locked",
        },
        "initialize_bgs_backtest_run": {"_initialize_bgs_backtest_run_locked"},
        "initialize_generic_audit_replicate_run": {
            "_initialize_generic_audit_replicate_run_locked"
        },
        "write_bgs_replay_adapter_map": {"_write_bgs_replay_adapter_map_locked"},
        "write_phase_templates": {"_write_phase_templates_locked"},
        "write_protected_actions": {"_write_protected_actions_locked"},
        "write_state_machine": {"_write_state_machine_locked"},
        "close_audit_replicate_frontier_node": {
            "_close_audit_replicate_frontier_node_locked"
        },
        "migrate_audit_replicate_frontier_v39": {
            "_migrate_audit_replicate_frontier_v39_locked"
        },
        "run_audit_replicate_scheduler_once": {
            "_run_audit_replicate_scheduler_once_locked"
        },
        "check_audit_replicate_stop": {"_check_audit_replicate_stop_locked"},
        "run_reviewed_evidence_replay": {
            "_run_reviewed_evidence_replay_locked"
        },
    }
    for public, private_targets in public_to_private.items():
        public_node = functions[public]
        called_names = {
            node.id
            for node in ast.walk(public_node)
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
        }
        assert private_targets <= called_names
        lock_calls = [
            call
            for call in ast.walk(public_node)
            if isinstance(call, ast.Call)
            and isinstance(call.func, ast.Name)
            and call.func.id == "_frontier_mutation_lock"
        ]
        assert len(lock_calls) == 1
    for private in expected_locked_roots:
        called_names = {
            node.id
            for node in ast.walk(functions[private])
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
        }
        assert "_frontier_mutation_lock" not in called_names

    assert owners["_frontier_mutation_lock"] == "storage"
    assert owners["_atomic_write_bytes"] == "storage"
    assert owners["_fsync_directory"] == "storage"
    assert owners["_close_audit_replicate_frontier_node_locked"] == "frontier"
    assert owners["_replace_migration_target"] == "migration"
    assert owners["_finalize_scheduler_operation"] == "scheduler"


def test_phase03a_quarantine_surface_has_no_execution_or_promotion_commands() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    assert (repo_root / "src/aipostdoc/audit_replicate_quarantine.py").is_file()
    assert (repo_root / "tests/test_audit_replicate_quarantine.py").is_file()
    assert (repo_root / "tests/fixtures/audit_replicate_phase03a").is_dir()

    cli_text = (repo_root / "src/aipostdoc/cli.py").read_text(encoding="utf-8")
    assert "worker-output-quarantine" in cli_text
    assert "quarantine-status" in cli_text
    assert "audit_replicate_quarantine" in cli_text

    forbidden_names = {
        "promotion_record.json",
        "final_packet.json",
    }
    assert not any(
        path.name in forbidden_names
        for root in (repo_root / "src", repo_root / "tests")
        for path in root.rglob("*")
    )
    for token in (
        "launch-worker",
        "proposal-promotion",
        "definition-evolution",
        "scheduler-adoption",
        "stop-adoption",
        "authorization-adoption",
        "final-packet",
    ):
        assert token not in cli_text


def test_audit_replicate_generic_validation_rejects_unbound_bland_extra_file(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    (run_dir / "notes.txt").write_text("A bland unbound local note.\n", encoding="utf-8")

    validation = controller.validate_audit_replicate_run(run_dir)

    assert validation["accepted"] is False
    assert "generic_unexpected_file:notes.txt" in validation["errors"]


@pytest.mark.parametrize(
    "scientific_signature",
    [
        "BGS",
        "D447",
        "active-lambda",
        "pydsge",
        "Dynare parity",
        "Appendix I",
        "Appendix J",
        "Appendix K",
        "Appendix L",
        "QE",
        "quantitative easing",
    ],
)
def test_audit_replicate_generic_validation_rejects_each_bgs_scientific_signature(
    tmp_path,
    capsys,
    scientific_signature: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_generic_test_run(
        tmp_path,
        capsys,
        name="generic_signature_" + scientific_signature.lower().replace(" ", "_").replace("-", "_"),
    )
    (run_dir / "notes.txt").write_text(
        f"Unbound target-specific content: {scientific_signature}.\n",
        encoding="utf-8",
    )

    validation = controller.validate_audit_replicate_run(run_dir)

    assert validation["accepted"] is False
    assert "generic_unexpected_file:notes.txt" in validation["errors"]
    assert any(
        error.startswith("generic_target_specific_content_forbidden:notes.txt:")
        for error in validation["errors"]
    )


def test_audit_replicate_legacy_bgs_profile_resolution_is_exact_and_read_only(tmp_path) -> None:
    from aipostdoc.audit_replicate_profiles import resolve_run_profile

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    before = _run_file_snapshot(run_dir)
    identity = resolve_run_profile(run_dir)

    assert identity.profile.profile_id == "bgs_d447_replay_v1"
    assert identity.paper_id == "BGS"
    assert identity.resolution_mode == "legacy_phase1_bgs_read_only"
    assert _run_file_snapshot(run_dir) == before

    manifest = json.loads((run_dir / "run_manifest.json").read_text(encoding="utf-8"))
    manifest["paper_id"] = "STATIC-FIXTURE-001"
    _write_json(run_dir / "run_manifest.json", manifest)
    with pytest.raises(ValueError, match="unknown_or_unmigrated_audit_replicate_profile"):
        resolve_run_profile(run_dir)


@pytest.mark.parametrize("target", ["run_manifest", "controller_state", "anchor"])
def test_audit_replicate_generic_identity_or_profile_tamper_fails_all_authority_consumers(
    tmp_path,
    capsys,
    target: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys, name=f"generic_{target}")
    if target == "anchor":
        path = run_dir / "frontier_definition_anchor.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["profile_binding"]["paper_id"] = "MUTATED-001"
    else:
        path = run_dir / f"{target}.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["profile_id"] = "bgs_d447_replay_v1"
    _write_json(path, payload)

    commands = (
        ["validate", str(run_dir)],
        ["status", str(run_dir)],
        ["resume", str(run_dir)],
        ["frontier-status", str(run_dir)],
        ["scheduler-next", str(run_dir)],
        ["scheduler-run", str(run_dir), "--mode", "continue_once"],
    )
    for command in commands:
        assert main(["audit-replicate", *command]) == 1
        assert json.loads(capsys.readouterr().out)["accepted"] is False


def test_audit_replicate_generic_frontier_rejects_evidence_free_close_and_scheduler_is_correlated(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    assert (
        main(
            [
                "audit-replicate",
                "scheduler-run",
                str(run_dir),
                "--mode",
                "close_selected_node",
                "--selected-node-id",
                "generic_intake_scope_evidence",
            ]
        )
        == 1
    )
    rejected = json.loads(capsys.readouterr().out)
    assert "evidence_manifest_required_for_frontier_close" in rejected["errors"]
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""

    assert main(["audit-replicate", "scheduler-run", str(run_dir), "--mode", "continue_once"]) == 0
    continued = json.loads(capsys.readouterr().out)
    assert continued["paper_id"] == "STATIC-FIXTURE-001"
    assert continued["profile_id"] == "generic_paper_v1"
    assert continued["scheduler_operation_id"] == "scheduler_operation_0002"

    heartbeat_rows = _read_jsonl(run_dir / "scheduler_heartbeat.jsonl")
    progress_rows = _read_jsonl(run_dir / "scheduler_progress_ledger.jsonl")
    assert [row["paper_id"] for row in heartbeat_rows] == ["STATIC-FIXTURE-001"] * 2
    assert [row["paper_id"] for row in progress_rows] == ["STATIC-FIXTURE-001"] * 2
    assert [row["scheduler_operation_id"] for row in heartbeat_rows] == [
        "scheduler_operation_0001",
        "scheduler_operation_0002",
    ]
    assert [row["scheduler_operation_id"] for row in progress_rows] == [
        "scheduler_operation_0001",
        "scheduler_operation_0002",
    ]
    assert main(["audit-replicate", "validate", str(run_dir)]) == 0
    assert json.loads(capsys.readouterr().out)["accepted"] is True


def test_audit_replicate_explicit_bgs_profile_matches_legacy_behavior(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "explicit_bgs"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--profile",
                "bgs_d447_replay_v1",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["profile_id"] == "bgs_d447_replay_v1"
    assert payload["paper_id"] == "BGS"
    assert payload["accepted"] is True
    manifest = json.loads((run_dir / "run_manifest.json").read_text(encoding="utf-8"))
    assert manifest["profile_id"] == "bgs_d447_replay_v1"
    assert manifest["mode"] == "replay_backtest"


def test_audit_replicate_new_bgs_profile_markers_cannot_be_stripped_into_legacy_adapter(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller
    from aipostdoc.audit_replicate_profiles import resolve_run_profile

    run_dir = _initialize_test_run(tmp_path, capsys, name="new_bgs_profile_run")
    manifest = json.loads((run_dir / "run_manifest.json").read_text(encoding="utf-8"))
    state = json.loads((run_dir / "controller_state.json").read_text(encoding="utf-8"))
    manifest.pop("profile_id")
    state.pop("profile_id")
    _write_json(run_dir / "run_manifest.json", manifest)
    _write_json(run_dir / "controller_state.json", state)

    with pytest.raises(ValueError, match="unknown_or_unmigrated_audit_replicate_profile"):
        resolve_run_profile(run_dir)
    validation = controller.validate_audit_replicate_run(run_dir)
    frontier = controller.inspect_audit_replicate_frontier_status(run_dir)
    assert validation["accepted"] is False
    assert frontier["accepted"] is False
    assert "unknown_or_unmigrated_audit_replicate_profile" in validation["errors"]


@pytest.mark.parametrize(
    "extra_args, expected_error",
    [
        (
            [
                "--profile",
                "generic_paper_v1",
                "--paper-id",
                "STATIC-FIXTURE-001",
                "--title",
                "Static fixture",
                "--seed-root",
                "unused",
            ],
            "generic_profile_forbids_seed_root",
        ),
        (
            ["--profile", "bgs_d447_replay_v1", "--paper-id", "STATIC-FIXTURE-001"],
            "bgs_profile_uses_fixed_identity",
        ),
    ],
)
def test_audit_replicate_profiles_reject_forbidden_initialization_arguments(
    tmp_path,
    capsys,
    extra_args: list[str],
    expected_error: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = tmp_path / "must_not_exist"
    args = [str(tmp_path / "unused") if value == "unused" else value for value in extra_args]
    assert main(["audit-replicate", "init", *args, "--out", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert expected_error in payload["errors"]
    assert not run_dir.exists()


def test_audit_replicate_generic_valid_close_and_transition_tamper_fail_closed(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    manifest_path = _write_valid_generic_frontier_close_evidence(run_dir)
    assert (
        main(
            [
                "audit-replicate",
                "frontier-close",
                str(run_dir),
                "--node-id",
                "generic_intake_scope_evidence",
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 0
    )
    closed = json.loads(capsys.readouterr().out)
    assert closed["profile_id"] == "generic_paper_v1"
    assert closed["transition"]["paper_id"] == "STATIC-FIXTURE-001"
    assert closed["transition"]["resulting_effective_status"] == "closed"

    transition_path = run_dir / "frontier_transition_ledger.jsonl"
    transitions = _read_jsonl(transition_path)
    transitions[0]["paper_id"] = "MUTATED-001"
    _write_jsonl(transition_path, transitions)
    for operation in ("validate", "status", "resume", "frontier-status", "scheduler-next"):
        assert main(["audit-replicate", operation, str(run_dir)]) == 1
        assert json.loads(capsys.readouterr().out)["accepted"] is False


def test_audit_replicate_generic_close_rejects_claim_smuggling_without_transition(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    manifest_path = _write_valid_generic_frontier_close_evidence(run_dir)
    evidence_path = run_dir / "diagnostics/generic_intake_scope_close_evidence.json"
    evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
    evidence.update(
        {
            "accepted_scientific_gate": True,
            "scientific_verdict": "exact replication established",
            "report_ready": True,
            "close_claim": "paper replicated",
        }
    )
    _write_json(evidence_path, evidence)
    evidence_bytes = evidence_path.read_bytes()
    manifest_file = run_dir / manifest_path
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    manifest["artifacts"][0]["expected_size_bytes"] = len(evidence_bytes)
    manifest["artifacts"][0]["expected_sha256"] = hashlib.sha256(evidence_bytes).hexdigest()
    _write_json(manifest_file, manifest)
    transition_before = (run_dir / "frontier_transition_ledger.jsonl").read_bytes()

    assert (
        main(
            [
                "audit-replicate",
                "frontier-close",
                str(run_dir),
                "--node-id",
                "generic_intake_scope_evidence",
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 1
    )
    payload = json.loads(capsys.readouterr().out)
    assert any("json_object_exact_fields_mismatch" in error for error in payload["errors"])
    assert (run_dir / "frontier_transition_ledger.jsonl").read_bytes() == transition_before


def test_audit_replicate_generic_invalid_pending_manifest_does_not_write_scheduler_ledgers(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    (run_dir / "notes.txt").write_text("not a close manifest\n", encoding="utf-8")
    heartbeat_before = (run_dir / "scheduler_heartbeat.jsonl").read_bytes()
    progress_before = (run_dir / "scheduler_progress_ledger.jsonl").read_bytes()

    result = controller.run_audit_replicate_scheduler_once(
        run_dir,
        mode="close_selected_node",
        selected_node_id="generic_intake_scope_evidence",
        evidence_manifest="notes.txt",
    )

    assert result["accepted"] is False
    assert (run_dir / "scheduler_heartbeat.jsonl").read_bytes() == heartbeat_before
    assert (run_dir / "scheduler_progress_ledger.jsonl").read_bytes() == progress_before
    assert (run_dir / "frontier_transition_ledger.jsonl").read_bytes() == b""
    assert not (run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME).exists()


def test_audit_replicate_generic_post_close_status_resume_and_scheduler_are_terminal(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    manifest_path = _write_valid_generic_frontier_close_evidence(run_dir)
    assert (
        main(
            [
                "audit-replicate",
                "frontier-close",
                str(run_dir),
                "--node-id",
                "generic_intake_scope_evidence",
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 0
    )
    capsys.readouterr()

    assert main(["audit-replicate", "status", str(run_dir)]) == 0
    status = json.loads(capsys.readouterr().out)
    assert status["accepted"] is True
    assert status["active_phase"] == "target_neutral_intake_and_scope_complete"
    assert status["gate_summary"]["accepted_gate_count"] == 1
    assert status["gate_summary"]["pending_gate_count"] == 0
    assert status["gate_summary"]["all_gates_accepted"] is True
    assert status["next_frontier"] is None
    assert status["next_frontier_node"] is None
    assert status["resume_recommendation"] == (
        "attempt_stop_or_await_authorized_frontier_evolution"
    )

    assert main(["audit-replicate", "resume", str(run_dir)]) == 0
    resume = json.loads(capsys.readouterr().out)
    assert resume["accepted"] is True
    assert resume["active_phase"] == "target_neutral_intake_and_scope_complete"
    assert resume["next_frontier"] is None
    assert resume["next_frontier_node"] is None
    assert resume["resume_action"] == "attempt_stop_or_await_authorized_frontier_evolution"
    assert resume["resume_recommendation"] == (
        "attempt_stop_or_await_authorized_frontier_evolution"
    )

    assert main(["audit-replicate", "scheduler-next", str(run_dir)]) == 0
    scheduler_next = json.loads(capsys.readouterr().out)
    assert scheduler_next["accepted"] is True
    assert scheduler_next["scheduler_verdict"] == "safe_frontier_closed"
    assert scheduler_next["safe_frontier_status"] == "all_safe_source_backed_nodes_closed"
    assert scheduler_next["next_frontier_node"] is None
    assert scheduler_next["required_next_action"] == (
        "No open frontier node remains; run stop-check with ledger-derived status before closing."
    )

    assert (
        main(
            [
                "audit-replicate",
                "scheduler-run",
                str(run_dir),
                "--mode",
                "continue_once",
            ]
        )
        == 1
    )
    continued = json.loads(capsys.readouterr().out)
    assert continued["accepted"] is False
    assert continued["next_frontier_node"] is None
    assert continued["verdict"] == "blocked_invalid_stop"
    assert "no_open_safe_node_for_continue_once" in continued["errors"]


@pytest.mark.parametrize("tamper", ["manifest", "artifact", "path"])
def test_audit_replicate_generic_close_evidence_tamper_blocks_every_authority_consumer(
    tmp_path,
    capsys,
    tamper: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys, name=f"generic_{tamper}")
    manifest_path = _write_valid_generic_frontier_close_evidence(run_dir)
    assert (
        main(
            [
                "audit-replicate",
                "frontier-close",
                str(run_dir),
                "--node-id",
                "generic_intake_scope_evidence",
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 0
    )
    capsys.readouterr()

    if tamper == "manifest":
        manifest = json.loads((run_dir / manifest_path).read_text(encoding="utf-8"))
        manifest["manifest_id"] = "tampered_manifest"
        _write_json(run_dir / manifest_path, manifest)
    elif tamper == "artifact":
        evidence = run_dir / "diagnostics" / "generic_intake_scope_close_evidence.json"
        evidence.write_text(evidence.read_text(encoding="utf-8") + " ", encoding="utf-8")
    else:
        transitions = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl")
        transitions[0]["manifest_path"] = "../outside.json"
        _write_jsonl(run_dir / "frontier_transition_ledger.jsonl", transitions)

    for operation in ("validate", "status", "resume", "frontier-status", "scheduler-next"):
        assert main(["audit-replicate", operation, str(run_dir)]) == 1
        assert json.loads(capsys.readouterr().out)["accepted"] is False


def test_audit_replicate_generic_scheduler_close_interruption_recovers_exact_operation(
    tmp_path,
    capsys,
    monkeypatch,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    manifest_path = _write_valid_generic_frontier_close_evidence(run_dir)
    original_append = controller._append_scheduler_heartbeat

    def interrupt_after_heartbeat(current_run_dir: Path, record: dict[str, object]) -> None:
        original_append(current_run_dir, record)
        raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_append_scheduler_heartbeat", interrupt_after_heartbeat)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(
                run_dir,
                mode="close_selected_node",
                selected_node_id="generic_intake_scope_evidence",
                evidence_manifest=manifest_path,
            )

    recovered = controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")
    assert recovered["accepted"] is True
    assert recovered["profile_id"] == "generic_paper_v1"
    assert recovered["paper_id"] == "STATIC-FIXTURE-001"
    assert recovered["verdict"] == "closed_safe_local_node"
    assert not (run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME).exists()
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


def test_audit_replicate_generic_self_consistent_wrong_identity_journal_is_rejected(
    tmp_path,
    capsys,
    monkeypatch,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    transaction_path = run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    original_append = controller._append_scheduler_heartbeat

    def interrupt_after_heartbeat(current_run_dir: Path, record: dict[str, object]) -> None:
        original_append(current_run_dir, record)
        raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_append_scheduler_heartbeat", interrupt_after_heartbeat)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")

    transaction = json.loads(transaction_path.read_text(encoding="utf-8"))
    transaction["heartbeat"]["paper_id"] = "BGS"
    _write_json(transaction_path, transaction)
    heartbeats = _read_jsonl(run_dir / "scheduler_heartbeat.jsonl")
    heartbeats[0]["paper_id"] = "BGS"
    _write_jsonl(run_dir / "scheduler_heartbeat.jsonl", heartbeats)
    before = _run_file_snapshot(run_dir)

    result = controller.run_audit_replicate_scheduler_once(run_dir, mode="attempt_stop")
    assert result["accepted"] is False
    assert "scheduler_operation_transaction_noncanonical_heartbeat" in result["errors"]
    assert "scheduler_operation_recovery_required" in result["errors"]
    assert _run_file_snapshot(run_dir) == before


def test_audit_replicate_generic_protected_actions_fail_closed(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    assert (
        main(
            [
                "audit-replicate",
                "check-action",
                str(run_dir),
                "--action",
                "local_validate_run_directory",
            ]
        )
        == 0
    )
    local = json.loads(capsys.readouterr().out)
    assert local["profile_id"] == "generic_paper_v1"
    assert local["allowed"] is True

    assert (
        main(
            [
                "audit-replicate",
                "check-action",
                str(run_dir),
                "--action",
                "bounded_public_retrieval",
            ]
        )
        == 1
    )
    protected = json.loads(capsys.readouterr().out)
    assert protected["allowed"] is False
    assert protected["gate_reason"] == "blocked_requires_explicit_authorization:bounded_public_retrieval"
    assert (run_dir / "authorization_records.jsonl").read_text(encoding="utf-8") == ""

    assert main(["audit-replicate", "replay-map", str(run_dir)]) == 1
    replay = json.loads(capsys.readouterr().out)
    assert replay["errors"] == ["bgs_replay_adapter_requires_bgs_profile"]
    assert not (run_dir / "bgs_replay_adapter_manifest.json").exists()


def test_audit_replicate_generic_run_rejects_bgs_only_writers_without_writes(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    invocations = [
        lambda: controller.write_source_corpus_manifest(run_dir),
        lambda: controller.write_phase_templates(run_dir),
        lambda: controller.write_protected_actions(run_dir),
        lambda: controller.write_state_machine(run_dir),
        lambda: controller.write_pilot_screening(run_dir),
        lambda: controller.write_report_blueprint(run_dir),
        lambda: controller.write_foundation_contract(run_dir),
        lambda: controller.write_foundation_workbench(run_dir),
        lambda: controller.write_report_readiness(run_dir),
        lambda: controller.write_report_draft_scaffold(run_dir),
        lambda: controller.write_tool_design_traceability(run_dir),
        lambda: controller.write_implementation_manual(run_dir),
        lambda: controller.write_candidate_family_registry(run_dir),
        lambda: controller.write_no_run_certificate(
            run_dir,
            candidate_id="candidate_001",
            title="Static candidate",
            blocking_action="bounded_public_retrieval",
            reason="No source was retrieved in this local schema fixture.",
            unblocker="Obtain separate retrieval authorization.",
        ),
        lambda: controller.write_hypothesis_node(
            run_dir,
            node_id="hypothesis_001",
            lane="static_fixture",
            ambiguity="No target evidence exists.",
            hypothesis="A placeholder hypothesis must not enter generic state.",
            source_support="none",
            code_support="none",
            diagnostic="none",
            falsifier="Any target evidence would require a later authorized phase.",
            rank_score=0.0,
        ),
        lambda: controller.write_objective_delta(
            run_dir,
            delta_id="delta_001",
            previous_artifact="none",
            current_artifact="none",
            objective="No report mutation is allowed in the generic fixture.",
            named_reader_gap="none",
            changed_body_sections=[],
            changed_sidecar_artifacts=[],
            metadata_only_change=True,
            body_change_summary="none",
            validator_or_test_surface="generic profile gate",
            regression_fixture="static local fixture",
            not_padding_rationale="No content is written.",
            rendered_readback_status="not_applicable",
            nonclaim_boundary="not_report_or_close_readiness",
        ),
        lambda: controller.write_runtime_rung(
            run_dir,
            rung_id="rung_001",
            rung_class="static_fixture",
            object_id="none",
            implementation="none",
            route="none",
            status="blocked",
            primary_criterion="none",
            veto_diagnostics=[],
            explanatory_diagnostics=[],
            allowed_claim="none",
            forbidden_claim="runtime readiness",
            next_action="none",
        ),
        lambda: controller.write_same_object_bridge(
            run_dir,
            bridge_id="bridge_001",
            object_id="none",
            left_implementation="none",
            right_implementation="none",
            parameter_mapping_status="missing",
            data_mapping_status="missing",
            observable_mapping_status="missing",
            evidence_class="none",
            bridge_status="blocked",
            allowed_claim="none",
            forbidden_claim="same-object agreement",
            next_action="none",
        ),
    ]
    for invocation in invocations:
        before = _run_file_snapshot(run_dir)
        result = invocation()
        assert result["accepted"] is False
        assert result["profile_id"] == "generic_paper_v1"
        assert result["errors"][0].endswith("_requires_bgs_profile")
        assert _run_file_snapshot(run_dir) == before

    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


def test_audit_replicate_generic_run_rejects_definition_change_without_write(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    before = _run_file_snapshot(run_dir)

    result = controller.write_frontier_node(
        run_dir,
        node_id="unauthorized_definition",
        node_type="safe_local",
        status="open",
        priority=2,
        target_phase="phase03a",
        claim_class="worker_output_quarantine",
        description="This definition must not be appended in Phase 2.",
        source_or_reason="Phase 3A is not authorized.",
        required_artifact="separately reviewed definition-evolution protocol",
        close_condition="not applicable",
        next_action="stop for new human authorization",
        protected_action="",
        nonclaim_boundary="not_worker_output_ingestion",
    )

    assert result["accepted"] is False
    assert result["profile_id"] == "generic_paper_v1"
    assert result["paper_id"] == "STATIC-FIXTURE-001"
    assert result["errors"] == ["frontier_definition_changes_require_reviewed_protocol"]
    assert _run_file_snapshot(run_dir) == before
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


def test_audit_replicate_generic_run_rejects_v39_migration_without_new_lock_or_run_write(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller
    from aipostdoc.cli import main

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_file_snapshot(run_dir)
    assert lock_path.is_file()
    lock_before = (lock_path.read_bytes(), lock_path.stat().st_mode, lock_path.stat().st_mtime_ns)

    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 1
    result = json.loads(capsys.readouterr().out)

    assert result["accepted"] is False
    assert result["migration_status"] == "blocked"
    assert result["writes_performed"] is False
    assert result["paper_id"] == "STATIC-FIXTURE-001"
    assert result["profile_id"] == "generic_paper_v1"
    assert result["errors"] == ["migrate_audit_replicate_frontier_v39_requires_bgs_profile"]
    assert _run_file_snapshot(run_dir) == before
    assert (lock_path.read_bytes(), lock_path.stat().st_mode, lock_path.stat().st_mtime_ns) == lock_before
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


def test_audit_replicate_malformed_explicit_generic_migration_rejects_without_lock_mutation_or_run_write(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    manifest_path = run_dir / "run_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["paper_title"] = "Mismatched explicit generic title"
    _write_json(manifest_path, manifest)
    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_tree_snapshot(run_dir)
    assert lock_path.is_file()
    lock_before = (lock_path.read_bytes(), lock_path.stat().st_mode, lock_path.stat().st_mtime_ns)

    result = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert result["accepted"] is False
    assert result["migration_status"] == "blocked"
    assert result["writes_performed"] is False
    assert result["errors"] == ["explicit_run_paper_title_mismatch"]
    assert _run_tree_snapshot(run_dir) == before
    assert (lock_path.read_bytes(), lock_path.stat().st_mode, lock_path.stat().st_mtime_ns) == lock_before


def test_audit_replicate_stripped_generic_profile_migration_rejects_without_lock_mutation_or_run_write(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_generic_test_run(tmp_path, capsys)
    for filename in ("run_manifest.json", "controller_state.json"):
        path = run_dir / filename
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload.pop("profile_id")
        _write_json(path, payload)
    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_tree_snapshot(run_dir)
    assert lock_path.is_file()
    lock_before = (lock_path.read_bytes(), lock_path.stat().st_mode, lock_path.stat().st_mtime_ns)

    result = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert result["accepted"] is False
    assert result["migration_status"] == "blocked"
    assert result["writes_performed"] is False
    assert _run_tree_snapshot(run_dir) == before
    assert (lock_path.read_bytes(), lock_path.stat().st_mode, lock_path.stat().st_mtime_ns) == lock_before


@pytest.mark.parametrize(
    "artifact_name",
    [
        "worker_output_receipt.json",
        "frontier_node_proposal.json",
        "promotion_record.json",
        "final_packet.json",
    ],
)
def test_audit_replicate_v38_phase3_artifact_fails_validation_and_migration_without_lock(
    tmp_path,
    artifact_name: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(
        tmp_path,
        name="v38_forbidden_" + artifact_name.replace(".", "_"),
    )
    _write_json(run_dir / artifact_name, {"schema_version": "untrusted_phase3_fixture.v1"})
    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_tree_snapshot(run_dir)
    assert not lock_path.exists()

    validation = controller.validate_audit_replicate_run(run_dir)
    migration = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert validation["accepted"] is False
    assert any("legacy_bgs_forbidden_phase3_artifact" in error for error in validation["errors"])
    assert migration["accepted"] is False
    assert migration["migration_status"] == "blocked"
    assert migration["writes_performed"] is False
    assert any("legacy_bgs_forbidden_phase3_artifact" in error for error in migration["errors"])
    assert _run_tree_snapshot(run_dir) == before
    assert not lock_path.exists()


@pytest.mark.parametrize("identity_file", ["run_manifest.json", "controller_state.json"])
def test_audit_replicate_v38_additive_identity_field_fails_exact_compatibility_without_write(
    tmp_path,
    identity_file: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(
        tmp_path,
        name="v38_additive_" + identity_file.replace(".", "_"),
    )
    identity_path = run_dir / identity_file
    payload = json.loads(identity_path.read_text(encoding="utf-8"))
    payload["unreviewed_additive_field"] = "must_not_survive_exact_compatibility"
    _write_json(identity_path, payload)
    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_tree_snapshot(run_dir)
    assert not lock_path.exists()

    validation = controller.validate_audit_replicate_run(run_dir)
    migration = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert validation["accepted"] is False
    assert "unknown_or_unmigrated_audit_replicate_profile" in validation["errors"]
    assert migration["accepted"] is False
    assert migration["migration_status"] == "blocked"
    assert migration["writes_performed"] is False
    assert migration["errors"] == ["unknown_or_unmigrated_audit_replicate_profile"]
    assert _run_tree_snapshot(run_dir) == before
    assert not lock_path.exists()


@pytest.mark.parametrize("addition", ["bland_file", "nested_directory", "nested_gate_field"])
def test_audit_replicate_v38_arbitrary_addition_fails_exact_compatibility_without_write(
    tmp_path,
    addition: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(tmp_path, name=f"v38_addition_{addition}")
    if addition == "bland_file":
        (run_dir / "notes.txt").write_text("bland unreviewed addition\n", encoding="utf-8")
    elif addition == "nested_directory":
        nested = run_dir / "diagnostics" / "unreviewed" / "hint.txt"
        nested.parent.mkdir()
        nested.write_text("nested unreviewed addition\n", encoding="utf-8")
    else:
        path = run_dir / "bgs_backtest_gates.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["gates"][0]["unreviewed_authority_hint"] = True
        _write_json(path, payload)
    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_tree_snapshot(run_dir)

    validation = controller.validate_audit_replicate_run(run_dir)
    migration = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert validation["accepted"] is False
    assert migration["accepted"] is False
    assert migration["writes_performed"] is False
    assert _run_tree_snapshot(run_dir) == before
    assert not lock_path.exists()


@pytest.mark.parametrize(
    "relative_path",
    [
        "source_witnesses.jsonl",
        "protected_actions.json",
        "scheduler_progress_ledger.jsonl",
        "scheduler_heartbeat.jsonl",
    ],
)
def test_audit_replicate_v38_same_shape_permutation_fails_semantic_compatibility_without_write(
    tmp_path,
    relative_path: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(
        tmp_path,
        name="v38_permuted_" + relative_path.replace("/", "_").replace(".", "_"),
    )
    path = run_dir / relative_path
    if relative_path == "protected_actions.json":
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["actions"][0], payload["actions"][1] = payload["actions"][1], payload["actions"][0]
        _write_json(path, payload)
    else:
        rows = _read_jsonl(path)
        if relative_path == "scheduler_heartbeat.jsonl":
            heartbeat_fields = ("heartbeat_id", "mode", "selected_node_id", "next_node_id")
            for field in heartbeat_fields:
                rows[0][field], rows[1][field] = rows[1][field], rows[0][field]
        else:
            rows[0], rows[1] = rows[1], rows[0]
        _write_jsonl(path, rows)

    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_tree_snapshot(run_dir)
    assert not lock_path.exists()

    validation = controller.validate_audit_replicate_run(run_dir)
    migration = controller.migrate_audit_replicate_frontier_v39(run_dir)

    expected_error = f"legacy_bgs_semantic_order_mismatch:{relative_path}"
    assert validation["accepted"] is False
    assert expected_error in validation["errors"]
    assert migration["accepted"] is False
    assert migration["migration_status"] == "blocked"
    assert migration["writes_performed"] is False
    assert migration["errors"] == [expected_error]
    assert _run_tree_snapshot(run_dir) == before
    assert not lock_path.exists()


def test_audit_replicate_v38_authorized_scope_substitution_fails_before_authority_or_write(
    tmp_path,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(tmp_path, name="v38_expanded_builtin_authority")
    path = run_dir / "authorization_records.jsonl"
    rows = _read_jsonl(path)
    scope = rows[0]["authorized_scope"]
    scope[0] = "bounded_public_retrieval"
    _write_jsonl(path, rows)

    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_tree_snapshot(run_dir)
    assert not lock_path.exists()

    validation = controller.validate_audit_replicate_run(run_dir)
    action = controller.check_audit_replicate_action(run_dir, "bounded_public_retrieval")
    migration = controller.migrate_audit_replicate_frontier_v39(run_dir)

    expected_error = "legacy_bgs_semantic_order_mismatch:authorization_records.jsonl"
    assert validation["accepted"] is False
    assert expected_error in validation["errors"]
    assert action["accepted"] is False
    assert action["allowed"] is False
    assert expected_error in action["errors"]
    assert migration["accepted"] is False
    assert migration["migration_status"] == "blocked"
    assert migration["writes_performed"] is False
    assert migration["errors"] == [expected_error]
    assert _run_tree_snapshot(run_dir) == before
    assert not lock_path.exists()


@pytest.mark.parametrize(
    ("field", "replacement"),
    [
        ("authorization_type", "explicit_human_authorization"),
        ("status", "revoked"),
    ],
)
def test_audit_replicate_v38_builtin_discriminator_mutation_fails_before_migration_lock(
    tmp_path,
    field: str,
    replacement: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(
        tmp_path,
        name=f"v38_builtin_{field}_mutation",
    )
    path = run_dir / "authorization_records.jsonl"
    rows = _read_jsonl(path)
    rows[0][field] = replacement
    _write_jsonl(path, rows)

    lock_path = controller._frontier_mutation_lock_path(run_dir)
    before = _run_tree_snapshot(run_dir)
    assert not lock_path.exists()

    validation = controller.validate_audit_replicate_run(run_dir)
    action = controller.check_audit_replicate_action(run_dir, "bounded_public_retrieval")
    migration = controller.migrate_audit_replicate_frontier_v39(run_dir)

    expected_error = "legacy_bgs_semantic_order_mismatch:authorization_records.jsonl"
    assert validation["accepted"] is False
    assert expected_error in validation["errors"]
    assert action["accepted"] is False
    assert action["allowed"] is False
    assert expected_error in action["errors"]
    assert migration["accepted"] is False
    assert migration["migration_status"] == "blocked"
    assert migration["writes_performed"] is False
    assert migration["errors"] == [expected_error]
    assert _run_tree_snapshot(run_dir) == before
    assert not lock_path.exists()


def test_audit_replicate_explicit_bgs_builtin_authority_scope_substitution_fails_closed(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys, name="explicit_bgs_expanded_authority")
    path = run_dir / "authorization_records.jsonl"
    rows = _read_jsonl(path)
    rows[0]["authorized_scope"][0] = "bounded_public_retrieval"
    _write_jsonl(path, rows)
    before = _run_tree_snapshot(run_dir)

    validation = controller.validate_audit_replicate_run(run_dir)
    action = controller.check_audit_replicate_action(run_dir, "bounded_public_retrieval")

    assert validation["accepted"] is False
    assert "authorization_record_builtin_scope_mismatch" in validation["errors"]
    assert action["accepted"] is False
    assert action["allowed"] is False
    assert action["gate_reason"] == "blocked_requires_explicit_authorization:bounded_public_retrieval"
    assert "authorization_record_builtin_scope_mismatch" in action["errors"]
    assert _run_tree_snapshot(run_dir) == before


def test_audit_replicate_explicit_bgs_builtin_authority_relabel_fails_closed(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys, name="explicit_bgs_relabelled_authority")
    path = run_dir / "authorization_records.jsonl"
    rows = _read_jsonl(path)
    rows[0]["authorized_action_id"] = "bounded_public_retrieval"
    rows[0]["authorized_scope"] = ["bounded_public_retrieval"]
    _write_jsonl(path, rows)
    before = _run_tree_snapshot(run_dir)

    validation = controller.validate_audit_replicate_run(run_dir)
    action = controller.check_audit_replicate_action(run_dir, "bounded_public_retrieval")

    assert validation["accepted"] is False
    assert "authorization_record_builtin_exact_mismatch" in validation["errors"]
    assert action["accepted"] is False
    assert action["allowed"] is False
    assert action["gate_reason"] == "blocked_requires_explicit_authorization:bounded_public_retrieval"
    assert "authorization_record_builtin_exact_mismatch" in action["errors"]
    assert _run_tree_snapshot(run_dir) == before


@pytest.mark.parametrize(
    ("field", "replacement"),
    [
        ("authorization_id", "forged_builtin_authorization"),
        ("authorized_action_id", "bounded_public_retrieval"),
        ("authorization_type", "explicit_human_authorization"),
        ("status", "revoked"),
    ],
)
def test_audit_replicate_explicit_bgs_builtin_identity_mutation_fails_closed(
    tmp_path,
    capsys,
    field: str,
    replacement: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys, name=f"explicit_bgs_mutated_{field}")
    path = run_dir / "authorization_records.jsonl"
    rows = _read_jsonl(path)
    rows[0][field] = replacement
    _write_jsonl(path, rows)
    before = _run_tree_snapshot(run_dir)

    validation = controller.validate_audit_replicate_run(run_dir)
    action = controller.check_audit_replicate_action(run_dir, "bounded_public_retrieval")

    assert validation["accepted"] is False
    assert "authorization_record_builtin_exact_mismatch" in validation["errors"]
    assert action["accepted"] is False
    assert action["allowed"] is False
    assert action["gate_reason"] == "blocked_requires_explicit_authorization:bounded_public_retrieval"
    assert "authorization_record_builtin_exact_mismatch" in action["errors"]
    assert _run_tree_snapshot(run_dir) == before


def test_audit_replicate_explicit_bgs_run_authored_human_claim_cannot_grant_authority(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys, name="explicit_bgs_human_authority")
    path = run_dir / "authorization_records.jsonl"
    rows = _read_jsonl(path)
    rows.append(
        {
            "schema_version": controller.AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION,
            "authorization_id": "human_authorization_0001",
            "authorized_action_id": "bounded_public_retrieval",
            "authorized_scope": ["bounded_public_retrieval"],
            "authorization_type": "explicit_human_authorization",
            "provenance": "Run-authored text cannot establish external human authority.",
            "expires_or_budget": "single_bounded_public_retrieval_action",
            "status": "active",
            "nonclaim_boundary": list(rows[0]["nonclaim_boundary"]),
        }
    )
    _write_jsonl(path, rows)
    before = _run_tree_snapshot(run_dir)

    validation = controller.validate_audit_replicate_run(run_dir)
    action = controller.check_audit_replicate_action(run_dir, "bounded_public_retrieval")
    rewrite = controller.write_protected_actions(run_dir)

    expected_error = "authorization_records_run_authored_grants_forbidden:2"
    assert validation["accepted"] is False
    assert expected_error in validation["errors"]
    assert action["accepted"] is False
    assert action["allowed"] is False
    assert action["authorization_id"] is None
    assert action["gate_reason"] == "blocked_requires_explicit_authorization:bounded_public_retrieval"
    assert expected_error in action["errors"]
    assert rewrite["accepted"] is False
    assert expected_error in rewrite["errors"]
    assert _run_tree_snapshot(run_dir) == before


def test_audit_replicate_explicit_bgs_run_authored_grant_without_type_fails_closed(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys, name="explicit_bgs_untyped_grant")
    path = run_dir / "authorization_records.jsonl"
    rows = _read_jsonl(path)
    rows.append(
        {
            "schema_version": controller.AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION,
            "authorization_id": "run_authored_grant_0001",
            "authorized_action_id": "bounded_public_retrieval",
            "authorized_scope": ["bounded_public_retrieval"],
            "provenance": "Run-authored text cannot establish external human authority.",
            "expires_or_budget": "single_bounded_public_retrieval_action",
            "status": "active",
            "nonclaim_boundary": list(rows[0]["nonclaim_boundary"]),
        }
    )
    _write_jsonl(path, rows)
    before = _run_tree_snapshot(run_dir)

    validation = controller.validate_audit_replicate_run(run_dir)
    action = controller.check_audit_replicate_action(run_dir, "bounded_public_retrieval")

    assert validation["accepted"] is False
    assert "authorization_records_run_authored_grants_forbidden:2" in validation["errors"]
    assert "authorization_record_missing_authorization_type:2" in validation["errors"]
    assert action["accepted"] is False
    assert action["allowed"] is False
    assert action["authorization_id"] is None
    assert _run_tree_snapshot(run_dir) == before


@pytest.mark.parametrize(
    ("field", "reserved_value", "expected_error"),
    [
        (
            "authorization_id",
            "local_control_actions_builtin",
            "authorization_record_reserved_builtin_authorization_id:2",
        ),
        (
            "authorized_action_id",
            "safe_local_control_actions",
            "authorization_record_reserved_builtin_authorized_action_id:2",
        ),
        (
            "authorization_type",
            "built_in_local_control_only",
            "authorization_record_reserved_builtin_authorization_type:2",
        ),
    ],
)
def test_audit_replicate_explicit_bgs_later_authorization_cannot_reuse_builtin_identity(
    tmp_path,
    capsys,
    field: str,
    reserved_value: str,
    expected_error: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys, name=f"reserved_builtin_{field}")
    path = run_dir / "authorization_records.jsonl"
    rows = _read_jsonl(path)
    human_record = {
        "schema_version": controller.AUDIT_REPLICATE_AUTHORIZATION_RECORD_SCHEMA_VERSION,
        "authorization_id": "human_authorization_0001",
        "authorized_action_id": "bounded_public_retrieval",
        "authorized_scope": ["bounded_public_retrieval"],
        "authorization_type": "explicit_human_authorization",
        "provenance": "Run-authored text cannot establish external human authority.",
        "expires_or_budget": "single_bounded_public_retrieval_action",
        "status": "active",
        "nonclaim_boundary": list(rows[0]["nonclaim_boundary"]),
    }
    human_record[field] = reserved_value
    rows.append(human_record)
    _write_jsonl(path, rows)
    before = _run_tree_snapshot(run_dir)

    validation = controller.validate_audit_replicate_run(run_dir)
    action = controller.check_audit_replicate_action(run_dir, "bounded_public_retrieval")

    assert validation["accepted"] is False
    assert "authorization_records_run_authored_grants_forbidden:2" in validation["errors"]
    assert expected_error in validation["errors"]
    assert action["accepted"] is False
    assert action["allowed"] is False
    assert expected_error in action["errors"]
    assert _run_tree_snapshot(run_dir) == before


def test_audit_replicate_migrated_v38_profile_remains_read_only_for_bgs_writers(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path, name="v38_migrated_read_only")
    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
    capsys.readouterr()
    before = _run_tree_snapshot(run_dir)

    assert main(["audit-replicate", "replay-map", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)

    assert payload["errors"] == ["bgs_replay_adapter_forbids_legacy_read_only_profile"]
    assert _run_tree_snapshot(run_dir) == before
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


def test_audit_replicate_frontier_ledger_blocks_optimistic_safe_closed_stop(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    status_exit = main(["audit-replicate", "frontier-status", str(run_dir)])
    status_payload = json.loads(capsys.readouterr().out)
    assert status_exit == 0
    assert status_payload["summary"]["safe_frontier_status"] == "safe_frontier_open"
    assert status_payload["next_frontier_node"]["node_id"] == "v37_frontier_scheduler_ledger_implementation"

    exit_code = main(
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "endpoint_open",
            "--safe-frontier-status",
            "all_safe_source_backed_nodes_closed",
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
            "--next-safe-node-or-true-blocker",
            "v37_frontier_scheduler_ledger_implementation",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["stop_verdict"] == "blocked"
    assert "declared_safe_frontier_status_contradicts_frontier_ledger" in payload["ledger_cross_check_errors"]
    assert payload["frontier_summary"]["open_safe_node_ids"] == ["v37_frontier_scheduler_ledger_implementation"]


def test_audit_replicate_init_creates_scheduler_ledgers(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    assert (run_dir / "scheduler_progress_ledger.jsonl").read_text(encoding="utf-8") == ""
    assert (run_dir / "scheduler_heartbeat.jsonl").read_text(encoding="utf-8") == ""

    validate_exit = main(["audit-replicate", "validate", str(run_dir)])
    validate_payload = json.loads(capsys.readouterr().out)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"


def test_audit_replicate_scheduler_run_continues_open_safe_node(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(["audit-replicate", "scheduler-run", str(run_dir), "--mode", "continue_once"])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["verdict"] == "continued_safe_local_node"
    assert payload["selected_node_id"] == "v37_frontier_scheduler_ledger_implementation"
    assert payload["frontier_summary"]["open_safe_count"] == 1

    progress_rows = [
        json.loads(line)
        for line in (run_dir / "scheduler_progress_ledger.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    heartbeat_rows = [
        json.loads(line)
        for line in (run_dir / "scheduler_heartbeat.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert [row["verdict"] for row in progress_rows] == ["continued_safe_local_node"]
    assert heartbeat_rows[0]["next_node_id"] == "v37_frontier_scheduler_ledger_implementation"


def test_audit_replicate_scheduler_run_rejects_evidence_free_close(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "scheduler-run",
            str(run_dir),
            "--mode",
            "close_selected_node",
            "--selected-node-id",
            "v37_frontier_scheduler_ledger_implementation",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["verdict"] == "blocked_invalid_stop"
    assert payload["frontier_summary"]["open_safe_count"] == 1
    assert "evidence_manifest_required_for_frontier_close" in payload["errors"]

    frontier_rows = _read_jsonl(run_dir / "frontier_node_ledger.jsonl")
    assert frontier_rows[0]["status"] == "open"
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""


def test_audit_replicate_scheduler_run_blocks_invalid_stop_with_open_safe_node(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "scheduler-run",
            str(run_dir),
            "--mode",
            "attempt_stop",
            "--endpoint-status",
            "endpoint_open",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["verdict"] == "blocked_invalid_stop"
    assert payload["stop_result"]["stop_verdict"] == "blocked"
    assert "single_diagnostic_passed_but_safe_frontier_remains" in payload["stop_result"]["invalid_stop_conditions"]


def test_audit_replicate_scheduler_run_accepts_budget_frontier_with_state_preserved(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "scheduler-run",
            str(run_dir),
            "--mode",
            "attempt_stop",
            "--endpoint-status",
            "endpoint_open",
            "--budget-frontier-status",
            "declared_budget_frontier_reached_with_state_preserved",
            "--stop-note",
            "Budget frontier reached; open node preserved for restart.",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["verdict"] == "accepted_budget_frontier_phase_close"
    assert payload["stop_result"]["valid_stop_condition"] == "declared_budget_frontier_reached_with_state_preserved"
    assert payload["frontier_summary"]["open_safe_node_ids"] == ["v37_frontier_scheduler_ledger_implementation"]


def test_audit_replicate_scheduler_run_accepts_closed_safe_frontier_stop(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    definition_before = (run_dir / "frontier_node_ledger.jsonl").read_bytes()

    assert (
        main(
            [
                "audit-replicate",
                "scheduler-run",
                str(run_dir),
                "--mode",
                "close_selected_node",
                "--selected-node-id",
                "v37_frontier_scheduler_ledger_implementation",
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 0
    )
    capsys.readouterr()
    assert (run_dir / "frontier_node_ledger.jsonl").read_bytes() == definition_before
    assert len(_read_jsonl(run_dir / "frontier_transition_ledger.jsonl")) == 1

    stop_exit = main(
        [
            "audit-replicate",
            "scheduler-run",
            str(run_dir),
            "--mode",
            "attempt_stop",
            "--endpoint-status",
            "endpoint_open",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
        ]
    )
    stop_payload = json.loads(capsys.readouterr().out)

    assert stop_exit == 0
    assert stop_payload["status"] == "accepted"
    assert stop_payload["verdict"] == "accepted_safe_frontier_closed"
    assert stop_payload["stop_result"]["valid_stop_condition"] == "all_safe_source_backed_nodes_closed"


def test_audit_replicate_direct_definition_close_is_unverified_and_cannot_stop(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    frontier_path = run_dir / "frontier_node_ledger.jsonl"
    records = [json.loads(line) for line in frontier_path.read_text(encoding="utf-8").splitlines()]
    records[0]["status"] = "closed"
    records[0]["stop_effect"] = "counts_as_closed"
    frontier_path.write_text("".join(json.dumps(record, sort_keys=True) + "\n" for record in records), encoding="utf-8")

    exit_code = main(
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "endpoint_open",
            "--safe-frontier-status",
            "all_safe_source_backed_nodes_closed",
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
            "--next-safe-node-or-true-blocker",
            "safe_frontier_closed_by_ledger",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "frontier_definitions_do_not_match_reviewed_v39_protocol" in payload["errors"]
    assert "frontier_definition_anchor_mismatch" in payload["errors"]

    projection_exit = main(["audit-replicate", "frontier-status", str(run_dir)])
    projection = json.loads(capsys.readouterr().out)
    assert projection_exit == 1
    assert projection["summary"]["legacy_unverified_closed_count"] == 1
    assert projection["summary"]["safe_frontier_status"] == "safe_frontier_open"


def test_audit_replicate_frontier_definition_append_requires_reviewed_protocol(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    frontier_path = run_dir / "frontier_node_ledger.jsonl"
    before = frontier_path.read_bytes()

    exit_code = main(
        [
                "audit-replicate",
                "frontier-node",
                str(run_dir),
                "--node-id",
                "fresh_runtime_authorization_boundary",
                "--node-type",
                "protected_boundary",
                "--status",
                "open",
                "--priority",
                "5",
                "--target-phase",
                "fresh_runtime_gate",
                "--claim-class",
                "protected_runtime_execution",
                "--description",
                "Fresh runtime would cross a protected boundary.",
                "--source-or-reason",
                "Runtime execution is outside local controller productization.",
                "--required-artifact",
                "explicit senior PI runtime authorization",
                "--close-condition",
                "authorization record exists or lane is deferred",
                "--next-action",
                "ask senior PI for runtime authorization or defer",
                "--protected-action",
                "run_dynare_runtime",
        ]
    )
    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["errors"] == ["frontier_definition_changes_require_reviewed_protocol"]
    assert frontier_path.read_bytes() == before


def test_audit_replicate_frontier_close_requires_manifest_and_preserves_transition_ledger(tmp_path, capsys) -> None:
    from aipostdoc.audit_replicate import close_audit_replicate_frontier_node

    run_dir = _initialize_test_run(tmp_path, capsys)
    result = close_audit_replicate_frontier_node(
        run_dir,
        node_id=V39_FRONTIER_NODE_ID,
        evidence_manifest="",
    )

    assert result["accepted"] is False
    assert "frontier_close_manifest_path_must_be_nonempty_string" in result["errors"]
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""


@pytest.mark.parametrize("manifest_mode", ["missing", "invalid_json"])
def test_audit_replicate_frontier_close_rejects_missing_or_invalid_manifest(
    tmp_path,
    capsys,
    manifest_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = "diagnostics/missing_manifest.json"
    if manifest_mode == "invalid_json":
        manifest_path = "diagnostics/invalid_manifest.json"
        (run_dir / manifest_path).write_text("{not json\n", encoding="utf-8")

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert any("frontier_close_manifest" in error for error in payload["errors"])
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""


@pytest.mark.parametrize("mismatch", ["node_id", "close_gate_id"])
def test_audit_replicate_frontier_close_rejects_manifest_identity_mismatch(
    tmp_path,
    capsys,
    mismatch: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    path = run_dir / manifest_path
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest[mismatch] = "wrong_identity"
    _write_json(path, manifest)

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert f"frontier_close_manifest_{mismatch}_mismatch" in payload["errors"]
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""


@pytest.mark.parametrize("path_mode", ["absolute", "traversal", "symlink_escape"])
def test_audit_replicate_frontier_close_rejects_manifest_path_escape(
    tmp_path,
    capsys,
    path_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    outside = tmp_path / "outside_manifest.json"
    outside.write_text("{}\n", encoding="utf-8")
    if path_mode == "absolute":
        manifest_path = str(outside)
        expected = "frontier_close_manifest_absolute_path_forbidden"
    elif path_mode == "traversal":
        manifest_path = "../outside_manifest.json"
        expected = "frontier_close_manifest_path_traversal_forbidden"
    else:
        link = run_dir / "diagnostics" / "escaped_manifest.json"
        link.symlink_to(outside)
        manifest_path = "diagnostics/escaped_manifest.json"
        expected = "frontier_close_manifest_resolved_path_escapes_run"

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert expected in payload["errors"]
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""


@pytest.mark.parametrize("artifact_mode", ["missing", "directory", "empty", "symlink_escape"])
def test_audit_replicate_frontier_close_rejects_unsafe_or_empty_artifact(
    tmp_path,
    capsys,
    artifact_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    evidence_path = run_dir / V39_FRONTIER_EVIDENCE_PATH
    evidence_path.unlink()
    if artifact_mode == "directory":
        evidence_path.mkdir()
        expected = "frontier_close_artifact_1_must_be_file"
    elif artifact_mode == "empty":
        evidence_path.write_bytes(b"")
        expected = "frontier_close_artifact_1_file_must_be_nonempty"
    elif artifact_mode == "symlink_escape":
        outside = tmp_path / "outside_evidence.json"
        outside.write_text("{}\n", encoding="utf-8")
        evidence_path.symlink_to(outside)
        expected = "frontier_close_artifact_1_resolved_path_escapes_run"
    else:
        expected = "frontier_close_artifact_1_missing_file"

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert expected in payload["errors"]
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""


@pytest.mark.parametrize("mismatch", ["expected_size_bytes", "expected_sha256"])
def test_audit_replicate_frontier_close_rejects_size_or_hash_mismatch(
    tmp_path,
    capsys,
    mismatch: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    path = run_dir / manifest_path
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if mismatch == "expected_size_bytes":
        manifest["artifacts"][0][mismatch] += 1
        expected = "frontier_close_artifact_1_size_mismatch"
    else:
        manifest["artifacts"][0][mismatch] = "0" * 64
        expected = "frontier_close_artifact_1_sha256_mismatch"
    _write_json(path, manifest)

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert expected in payload["errors"]


@pytest.mark.parametrize("validator_mode", ["missing", "unknown", "malformed"])
def test_audit_replicate_frontier_close_rejects_unreviewed_validator_contract(
    tmp_path,
    capsys,
    validator_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    path = run_dir / manifest_path
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if validator_mode == "missing":
        manifest["artifacts"][0]["validators"] = []
    elif validator_mode == "unknown":
        manifest["artifacts"][0]["validators"][0]["validator_id"] = "trust_manifest_accepted"
    else:
        manifest["artifacts"][0]["validators"] = "not_a_list"
    _write_json(path, manifest)

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert "frontier_close_artifact_1_validators_mismatch" in payload["errors"]


@pytest.mark.parametrize("evidence_mode", ["invalid_json", "missing_field", "self_declared_only"])
def test_audit_replicate_frontier_close_uses_controller_validators_not_self_report(
    tmp_path,
    capsys,
    evidence_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    evidence_path = run_dir / V39_FRONTIER_EVIDENCE_PATH
    if evidence_mode == "invalid_json":
        evidence_path.write_text("{bad json\n", encoding="utf-8")
    else:
        evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
        if evidence_mode == "missing_field":
            evidence.pop("focused_tests_passed")
        else:
            evidence["focused_tests_passed"] = False
            evidence["accepted"] = True
        _write_json(evidence_path, evidence)
    manifest = json.loads((run_dir / manifest_path).read_text(encoding="utf-8"))
    evidence_bytes = evidence_path.read_bytes()
    manifest["artifacts"][0]["expected_size_bytes"] = len(evidence_bytes)
    manifest["artifacts"][0]["expected_sha256"] = hashlib.sha256(evidence_bytes).hexdigest()
    _write_json(run_dir / manifest_path, manifest)

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert any("validator_" in error for error in payload["errors"])
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""


@pytest.mark.parametrize("unrelated", ["role", "path"])
def test_audit_replicate_frontier_close_rejects_unrelated_artifact_binding(
    tmp_path,
    capsys,
    unrelated: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    path = run_dir / manifest_path
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if unrelated == "role":
        manifest["artifacts"][0]["role"] = "unrelated_report"
        expected = "frontier_close_artifact_1_role_mismatch"
    else:
        unrelated_path = run_dir / "diagnostics" / "unrelated.json"
        unrelated_path.write_text("{}\n", encoding="utf-8")
        manifest["artifacts"][0]["path"] = "diagnostics/unrelated.json"
        expected = "frontier_close_artifact_1_path_mismatch"
    _write_json(path, manifest)

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert expected in payload["errors"]


@pytest.mark.parametrize("path_mode", ["absolute", "traversal"])
def test_audit_replicate_frontier_close_rejects_artifact_absolute_or_traversal_path(
    tmp_path,
    capsys,
    path_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    path = run_dir / manifest_path
    manifest = json.loads(path.read_text(encoding="utf-8"))
    outside = tmp_path / "outside_evidence.json"
    outside.write_text("{}\n", encoding="utf-8")
    if path_mode == "absolute":
        manifest["artifacts"][0]["path"] = str(outside)
        expected = "frontier_close_artifact_1_absolute_path_forbidden"
    else:
        manifest["artifacts"][0]["path"] = "../outside_evidence.json"
        expected = "frontier_close_artifact_1_path_traversal_forbidden"
    _write_json(path, manifest)

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 1
    assert expected in payload["errors"]


@pytest.mark.parametrize(
    "mutation",
    ["node_field", "close_gate", "delete", "insert", "reorder", "anchor"],
)
def test_audit_replicate_frontier_definition_and_anchor_tampering_fail_closed(
    tmp_path,
    capsys,
    mutation: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    frontier_path = run_dir / "frontier_node_ledger.jsonl"
    anchor_path = run_dir / "frontier_definition_anchor.json"
    rows = _read_jsonl(frontier_path)
    if mutation == "node_field":
        rows[0]["description"] = "tampered definition"
        _write_jsonl(frontier_path, rows)
    elif mutation == "close_gate":
        rows[0]["close_gate"]["acceptance_conditions"].append("trust_caller")
        _write_jsonl(frontier_path, rows)
    elif mutation == "delete":
        _write_jsonl(frontier_path, [])
    elif mutation in {"insert", "reorder"}:
        extra = json.loads(json.dumps(rows[0]))
        extra["node_id"] = "unreviewed_inserted_node"
        extra["close_gate"]["node_id"] = "unreviewed_inserted_node"
        extra["close_gate"]["gate_id"] = "unreviewed_inserted_gate"
        combined = rows + [extra]
        if mutation == "reorder":
            combined.reverse()
        _write_jsonl(frontier_path, combined)
    else:
        anchor = json.loads(anchor_path.read_text(encoding="utf-8"))
        anchor["ordered_node_ids"] = []
        _write_json(anchor_path, anchor)

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)
    status_exit = main(["audit-replicate", "frontier-status", str(run_dir)])
    status_payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert status_exit == 1
    assert status_payload["status"] == "blocked"
    assert payload["errors"]


@pytest.mark.parametrize(
    "transition_mode",
    ["invalid_jsonl", "duplicate", "conflict", "hash_mutation", "unknown_node", "out_of_order"],
)
def test_audit_replicate_invalid_duplicate_or_conflicting_transition_fails_validation(
    tmp_path,
    capsys,
    transition_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    assert (
        main(
            [
                "audit-replicate",
                "frontier-close",
                str(run_dir),
                "--node-id",
                V39_FRONTIER_NODE_ID,
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 0
    )
    capsys.readouterr()
    path = run_dir / "frontier_transition_ledger.jsonl"
    rows = _read_jsonl(path)
    if transition_mode == "invalid_jsonl":
        path.write_text(path.read_text(encoding="utf-8") + "{bad json\n", encoding="utf-8")
    elif transition_mode == "duplicate":
        _write_jsonl(path, rows + [rows[0]])
    elif transition_mode == "conflict":
        conflict = json.loads(json.dumps(rows[0]))
        conflict["transition_id"] = "frontier_transition_0002"
        conflict["transition_index"] = 2
        _write_jsonl(path, rows + [conflict])
    else:
        if transition_mode == "hash_mutation":
            rows[0]["node_definition_sha256"] = "0" * 64
        elif transition_mode == "unknown_node":
            rows[0]["node_id"] = "unknown_transition_node"
        else:
            rows[0]["transition_id"] = "frontier_transition_0002"
            rows[0]["transition_index"] = 2
        _write_jsonl(path, rows)

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)
    status_exit = main(["audit-replicate", "frontier-status", str(run_dir)])
    status_payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["errors"]
    assert status_exit == 1
    assert status_payload["summary"]["safe_frontier_status"] == "safe_frontier_open"


def test_audit_replicate_unmigrated_pre_v39_fixture_fails_all_authority_consumers(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    before = _run_file_snapshot(run_dir)
    commands = [
        ["audit-replicate", "validate", str(run_dir)],
        ["audit-replicate", "frontier-status", str(run_dir)],
        ["audit-replicate", "scheduler-next", str(run_dir)],
        ["audit-replicate", "scheduler-run", str(run_dir), "--mode", "continue_once"],
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "endpoint_open",
            "--safe-frontier-status",
            "all_safe_source_backed_nodes_closed",
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
            "--next-safe-node-or-true-blocker",
            V39_FRONTIER_NODE_ID,
        ],
    ]
    payloads = []
    for command in commands:
        assert main(command) == 1
        payloads.append(json.loads(capsys.readouterr().out))

    assert all("migration_required_pre_v39_frontier" in payload["errors"] for payload in payloads)
    frontier_payload = payloads[1]
    assert frontier_payload["summary"]["legacy_unverified_closed_node_ids"] == [V39_FRONTIER_NODE_ID]
    assert frontier_payload["summary"]["safe_frontier_status"] == "safe_frontier_open"
    assert _run_file_snapshot(run_dir) == before


def test_audit_replicate_pre_v39_migration_is_evidence_neutral_and_idempotent(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    before = _run_file_snapshot(run_dir)
    historical_stops = (run_dir / "stop_checks.jsonl").read_bytes()
    historical_progress = (run_dir / "scheduler_progress_ledger.jsonl").read_bytes()
    historical_heartbeats = (run_dir / "scheduler_heartbeat.jsonl").read_bytes()

    exit_code = main(["audit-replicate", "frontier-migrate-v39", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["migration_status"] == "migrated"
    assert payload["migration_record"]["invented_closure_evidence"] is False
    assert payload["migration_record"]["historical_stop_check_prefix_row_count"] == 1
    assert payload["migration_record"]["historical_scheduler_progress_prefix_row_count"] == 2
    assert payload["migration_record"]["historical_scheduler_heartbeat_prefix_row_count"] == 2
    assert (run_dir / "frontier_transition_ledger.jsonl").read_text(encoding="utf-8") == ""
    assert _read_jsonl(run_dir / "frontier_node_ledger.jsonl")[0]["status"] == "closed"
    assert (run_dir / "stop_checks.jsonl").read_bytes() == historical_stops
    assert (run_dir / "scheduler_progress_ledger.jsonl").read_bytes() == historical_progress
    assert (run_dir / "scheduler_heartbeat.jsonl").read_bytes() == historical_heartbeats
    assert not (run_dir / ".audit_replicate_v39_migration_transaction").exists()

    status_exit = main(["audit-replicate", "frontier-status", str(run_dir)])
    status = json.loads(capsys.readouterr().out)
    assert status_exit == 0
    assert status["summary"]["legacy_unverified_closed_node_ids"] == [V39_FRONTIER_NODE_ID]
    assert status["summary"]["safe_frontier_status"] == "safe_frontier_open"

    after = _run_file_snapshot(run_dir)
    changed = {
        path
        for path in set(before) | set(after)
        if before.get(path) != after.get(path)
    }
    assert changed == {
        "controller_state_machine.json",
        "frontier_node_ledger.jsonl",
        "frontier_definition_anchor.json",
        "frontier_transition_ledger.jsonl",
        "frontier_migration_ledger.jsonl",
    }

    second_before = _run_file_snapshot(run_dir)
    second_exit = main(["audit-replicate", "frontier-migrate-v39", str(run_dir)])
    second = json.loads(capsys.readouterr().out)
    assert second_exit == 0
    assert second["migration_status"] == "already_migrated"
    assert second["writes_performed"] is False
    assert _run_file_snapshot(run_dir) == second_before


def test_audit_replicate_migrated_v38_accepts_new_v39_scheduler_rows_after_bound_prefix(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    historical_progress = (run_dir / "scheduler_progress_ledger.jsonl").read_bytes()
    historical_heartbeats = (run_dir / "scheduler_heartbeat.jsonl").read_bytes()

    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
    migration = json.loads(capsys.readouterr().out)["migration_record"]
    assert migration["historical_scheduler_progress_prefix_size_bytes"] == len(
        historical_progress
    )
    assert migration["historical_scheduler_heartbeat_prefix_size_bytes"] == len(
        historical_heartbeats
    )

    assert (
        main(
            [
                "audit-replicate",
                "scheduler-run",
                str(run_dir),
                "--mode",
                "continue_once",
            ]
        )
        == 0
    )
    scheduler = json.loads(capsys.readouterr().out)
    assert scheduler["accepted"] is True
    assert scheduler["verdict"] == "continued_safe_local_node"
    assert scheduler["scheduler_operation_id"] == "scheduler_operation_0003"

    progress_path = run_dir / "scheduler_progress_ledger.jsonl"
    heartbeat_path = run_dir / "scheduler_heartbeat.jsonl"
    assert progress_path.read_bytes().startswith(historical_progress)
    assert heartbeat_path.read_bytes().startswith(historical_heartbeats)
    progress_rows = _read_jsonl(progress_path)
    heartbeat_rows = _read_jsonl(heartbeat_path)
    assert len(progress_rows) == 3
    assert len(heartbeat_rows) == 3
    assert progress_rows[2]["scheduler_operation_id"] == "scheduler_operation_0003"
    assert progress_rows[2]["verdict"] == "continued_safe_local_node"
    assert heartbeat_rows[2]["scheduler_operation_id"] == "scheduler_operation_0003"
    assert heartbeat_rows[2]["mode"] == "continue_once"
    assert main(["audit-replicate", "validate", str(run_dir)]) == 0
    assert json.loads(capsys.readouterr().out)["accepted"] is True


@pytest.mark.parametrize(
    "ambiguous_mode",
    ["unknown_definition", "partial_authority", "mixed_gate", "malformed_jsonl", "unknown_node"],
)
def test_audit_replicate_pre_v39_migration_rejects_unknown_or_ambiguous_state_without_writes(
    tmp_path,
    capsys,
    ambiguous_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    if ambiguous_mode == "unknown_definition":
        rows = _read_jsonl(run_dir / "frontier_node_ledger.jsonl")
        rows[0]["description"] = "unknown modified legacy definition"
        _write_jsonl(run_dir / "frontier_node_ledger.jsonl", rows)
    elif ambiguous_mode == "partial_authority":
        (run_dir / "frontier_transition_ledger.jsonl").write_text("", encoding="utf-8")
    elif ambiguous_mode == "mixed_gate":
        rows = _read_jsonl(run_dir / "frontier_node_ledger.jsonl")
        rows[0]["close_gate"] = {"gate_id": "partial"}
        _write_jsonl(run_dir / "frontier_node_ledger.jsonl", rows)
    elif ambiguous_mode == "malformed_jsonl":
        (run_dir / "frontier_node_ledger.jsonl").write_text("{bad json\n", encoding="utf-8")
    else:
        rows = _read_jsonl(run_dir / "frontier_node_ledger.jsonl")
        rows[0]["node_id"] = "unknown_legacy_node"
        _write_jsonl(run_dir / "frontier_node_ledger.jsonl", rows)
    before = _run_file_snapshot(run_dir)

    exit_code = main(["audit-replicate", "frontier-migrate-v39", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["migration_status"] == "blocked"
    assert payload["writes_performed"] is False
    assert _run_file_snapshot(run_dir) == before


@pytest.mark.parametrize(
    ("filename", "expected_error"),
    [
        ("stop_checks.jsonl", "historical_stop_check_prefix_sha256_mismatch"),
        (
            "scheduler_progress_ledger.jsonl",
            "historical_scheduler_progress_prefix_sha256_mismatch",
        ),
        (
            "scheduler_heartbeat.jsonl",
            "historical_scheduler_heartbeat_prefix_sha256_mismatch",
        ),
    ],
)
def test_audit_replicate_migrated_v38_historical_prefix_tamper_fails_closed(
    tmp_path,
    capsys,
    filename: str,
    expected_error: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
    capsys.readouterr()
    path = run_dir / filename
    rows = _read_jsonl(path)
    if filename == "scheduler_progress_ledger.jsonl":
        field = "progress_note"
    elif filename == "scheduler_heartbeat.jsonl":
        field = "next_node_id"
    else:
        field = "stop_note"
    rows[0][field] = "X" * len(str(rows[0][field]))
    _write_jsonl(path, rows)

    assert main(["audit-replicate", "validate", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert expected_error in payload["errors"]


@pytest.mark.parametrize("ledger", ["stop", "scheduler", "heartbeat"])
def test_audit_replicate_post_migration_v38_style_append_is_not_historical(
    tmp_path,
    capsys,
    ledger: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
    capsys.readouterr()
    if ledger == "stop":
        path = run_dir / "stop_checks.jsonl"
        rows = _read_jsonl(path)
        rows.append(json.loads(json.dumps(rows[0])))
        _write_jsonl(path, rows)
        expected_error = "stop_check_2_valid_stop_condition_mismatch"
    elif ledger == "scheduler":
        path = run_dir / "scheduler_progress_ledger.jsonl"
        rows = _read_jsonl(path)
        appended = json.loads(json.dumps(rows[-1]))
        appended["event_id"] = "scheduler_event_0003"
        rows.append(appended)
        _write_jsonl(path, rows)
        expected_error = "scheduler_progress_3_bad_verdict:accepted_endpoint_passed"
    else:
        path = run_dir / "scheduler_heartbeat.jsonl"
        rows = _read_jsonl(path)
        appended = json.loads(json.dumps(rows[-1]))
        appended["heartbeat_id"] = "scheduler_heartbeat_0003"
        rows.append(appended)
        _write_jsonl(path, rows)
        expected_error = "scheduler_heartbeat_3_field_set_mismatch"

    assert main(["audit-replicate", "validate", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert expected_error in payload["errors"]


def test_audit_replicate_migrated_v38_progress_keeps_strict_blocker_list_validation(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
    capsys.readouterr()
    path = run_dir / "scheduler_progress_ledger.jsonl"
    rows = _read_jsonl(path)
    rows[0]["true_blocker_node_ids"] = "not-a-list"
    _write_jsonl(path, rows)

    assert main(["audit-replicate", "validate", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert "scheduler_progress_1_true_blocker_node_ids_must_be_list" in payload["errors"]


def test_audit_replicate_migration_record_cannot_expand_anchor_bound_v38_history(
    tmp_path,
    capsys,
) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
    capsys.readouterr()

    stop_path = run_dir / "stop_checks.jsonl"
    stop_rows = _read_jsonl(stop_path)
    stop_rows.append(json.loads(json.dumps(stop_rows[0])))
    _write_jsonl(stop_path, stop_rows)
    stop_bytes = stop_path.read_bytes()

    scheduler_path = run_dir / "scheduler_progress_ledger.jsonl"
    scheduler_rows = _read_jsonl(scheduler_path)
    forged_scheduler = json.loads(json.dumps(scheduler_rows[-1]))
    forged_scheduler["event_id"] = "scheduler_event_0003"
    scheduler_rows.append(forged_scheduler)
    _write_jsonl(scheduler_path, scheduler_rows)
    scheduler_bytes = scheduler_path.read_bytes()

    migration_path = run_dir / "frontier_migration_ledger.jsonl"
    migration = _read_jsonl(migration_path)[0]
    migration["historical_stop_check_prefix_row_count"] = len(stop_rows)
    migration["historical_stop_check_prefix_size_bytes"] = len(stop_bytes)
    migration["historical_stop_check_prefix_sha256"] = hashlib.sha256(stop_bytes).hexdigest()
    migration["historical_scheduler_progress_prefix_row_count"] = len(scheduler_rows)
    migration["historical_scheduler_progress_prefix_size_bytes"] = len(scheduler_bytes)
    migration["historical_scheduler_progress_prefix_sha256"] = hashlib.sha256(
        scheduler_bytes
    ).hexdigest()
    _write_jsonl(migration_path, [migration])

    assert main(["audit-replicate", "validate", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert "frontier_migration_1_migration_commitment_mismatch" in payload["errors"]
    assert "scheduler_progress_3_bad_verdict:accepted_endpoint_passed" in payload["errors"]


def test_audit_replicate_migration_rewrites_live_endpoint_contract_to_v39(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
    capsys.readouterr()

    state_machine = json.loads((run_dir / "controller_state_machine.json").read_text(encoding="utf-8"))
    checker = state_machine["invalid_stop_checker"]
    assert "declared_endpoint_passed" not in checker["valid_stop_conditions"]
    assert "endpoint_passage_requires_validated_endpoint_evidence" in checker["invalid_stop_conditions"]
    assert main(["audit-replicate", "validate", str(run_dir)]) == 0
    assert json.loads(capsys.readouterr().out)["accepted"] is True


@pytest.mark.parametrize("run_kind", ["fresh", "migrated"])
def test_audit_replicate_anchor_binds_live_state_machine_bytes(
    tmp_path,
    capsys,
    run_kind: str,
) -> None:
    from aipostdoc.cli import main

    if run_kind == "fresh":
        run_dir = _initialize_test_run(tmp_path, capsys)
    else:
        run_dir = _copy_verified_v38_golden_run(tmp_path)
        assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
        capsys.readouterr()
    state_machine_path = run_dir / "controller_state_machine.json"
    state_machine = json.loads(state_machine_path.read_text(encoding="utf-8"))
    state_machine["schema_tolerated_but_unanchored_field"] = True
    _write_json(state_machine_path, state_machine)

    assert main(["audit-replicate", "validate", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert "frontier_state_machine_hash_mismatch" in payload["errors"]


@pytest.mark.parametrize(
    "filename",
    [
        "frontier_node_ledger.jsonl",
        "frontier_definition_anchor.json",
        "frontier_transition_ledger.jsonl",
        "frontier_migration_ledger.jsonl",
        "controller_state_machine.json",
        "stop_checks.jsonl",
        "scheduler_progress_ledger.jsonl",
        "scheduler_heartbeat.jsonl",
    ],
)
def test_audit_replicate_frontier_authority_files_reject_symlinks(
    tmp_path,
    capsys,
    filename: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    assert main(["audit-replicate", "frontier-migrate-v39", str(run_dir)]) == 0
    capsys.readouterr()
    authority_path = run_dir / filename
    external_path = tmp_path / f"external_{filename.replace('/', '_')}"
    authority_path.replace(external_path)
    authority_path.symlink_to(external_path)

    assert main(["audit-replicate", "validate", str(run_dir)]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert f"frontier_authority_file_must_be_regular:{filename}" in payload["errors"]


@pytest.mark.parametrize("transaction_kind", ["transition", "migration"])
@pytest.mark.parametrize("substitution", ["symlink", "regular_file"])
def test_audit_replicate_frontier_transaction_sidecars_reject_non_directories(
    tmp_path,
    capsys,
    transaction_kind: str,
    substitution: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    if transaction_kind == "transition":
        run_dir = _initialize_test_run(tmp_path, capsys)
        transaction_name = controller.V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
        expected_error = "frontier_transition_transaction_directory_must_be_regular"
    else:
        run_dir = _copy_verified_v38_golden_run(tmp_path)
        transaction_name = controller.V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME
        expected_error = "frontier_migration_transaction_directory_must_be_regular"
    transaction_path = run_dir / transaction_name
    if substitution == "symlink":
        external_dir = tmp_path / f"external_{transaction_kind}_transaction"
        external_dir.mkdir()
        transaction_path.symlink_to(external_dir, target_is_directory=True)
    else:
        transaction_path.write_text("not a transaction directory\n", encoding="utf-8")

    if transaction_kind == "transition":
        result = controller.close_audit_replicate_frontier_node(
            run_dir,
            node_id=V39_FRONTIER_NODE_ID,
            evidence_manifest="diagnostics/not_reached.json",
        )
    else:
        result = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert result["accepted"] is False
    assert expected_error in result["errors"]


@pytest.mark.parametrize("failure_mode", ["replace", "directory_fsync"])
def test_audit_replicate_frontier_transition_atomic_replace_failure_preserves_ledger(
    tmp_path,
    capsys,
    monkeypatch,
    failure_mode: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    transition_path = run_dir / "frontier_transition_ledger.jsonl"
    before = transition_path.read_bytes()
    if failure_mode == "replace":
        original_replace = controller.os.replace

        def fail_transition_replace(source, destination) -> None:
            if Path(destination) == transition_path:
                raise OSError("injected transition replacement failure")
            original_replace(source, destination)

        monkeypatch.setattr(controller.os, "replace", fail_transition_replace)
    else:
        original_fsync = controller._fsync_directory
        original_replace = controller.os.replace
        failed_once = False
        live_replace_started = False

        def mark_live_transition_replace(source, destination) -> None:
            nonlocal live_replace_started
            original_replace(source, destination)
            if Path(destination) == transition_path:
                live_replace_started = True

        def fail_first_run_directory_fsync(path: Path) -> None:
            nonlocal failed_once
            if path == run_dir and live_replace_started and not failed_once:
                failed_once = True
                raise OSError("injected transition directory fsync failure")
            original_fsync(path)

        monkeypatch.setattr(controller.os, "replace", mark_live_transition_replace)
        monkeypatch.setattr(controller, "_fsync_directory", fail_first_run_directory_fsync)
    result = controller.close_audit_replicate_frontier_node(
        run_dir,
        node_id=V39_FRONTIER_NODE_ID,
        evidence_manifest=manifest_path,
    )

    assert result["accepted"] is False
    assert any("frontier_transition_atomic_replace_failed" in error for error in result["errors"])
    assert transition_path.read_bytes() == before
    assert not list(run_dir.glob(".frontier_transition_ledger.jsonl.*.tmp"))


def test_audit_replicate_persistent_transition_directory_fsync_failure_requires_recovery(
    tmp_path,
    capsys,
    monkeypatch,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    transition_path = run_dir / "frontier_transition_ledger.jsonl"
    original_replace = controller.os.replace
    original_fsync = controller._fsync_directory
    live_replace_started = False

    def mark_live_transition_replace(source, destination) -> None:
        nonlocal live_replace_started
        original_replace(source, destination)
        if Path(destination) == transition_path:
            live_replace_started = True

    def fail_run_directory_fsync_after_live_replace(path: Path) -> None:
        if path == run_dir and live_replace_started:
            raise OSError("injected persistent transition directory fsync failure")
        original_fsync(path)

    with monkeypatch.context() as context:
        context.setattr(controller.os, "replace", mark_live_transition_replace)
        context.setattr(controller, "_fsync_directory", fail_run_directory_fsync_after_live_replace)
        result = controller.close_audit_replicate_frontier_node(
            run_dir,
            node_id=V39_FRONTIER_NODE_ID,
            evidence_manifest=manifest_path,
        )

    transaction_dir = run_dir / controller.V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
    assert result["accepted"] is False
    assert "frontier_transition_recovery_required" in result["errors"]
    assert transaction_dir.is_dir()
    blocked = controller.validate_audit_replicate_run(run_dir)
    assert blocked["accepted"] is False
    assert "frontier_transition_recovery_required" in blocked["errors"]
    blocked_status = controller.inspect_audit_replicate_frontier_status(run_dir)
    assert blocked_status["accepted"] is False
    assert "frontier_transition_recovery_required" in blocked_status["errors"]
    assert blocked_status["summary"]["safe_frontier_status"] == "safe_frontier_open"

    recovered = controller.close_audit_replicate_frontier_node(
        run_dir,
        node_id=V39_FRONTIER_NODE_ID,
        evidence_manifest=manifest_path,
    )
    assert recovered["accepted"] is True
    assert not transaction_dir.exists()
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


@pytest.mark.parametrize(
    "preparation_boundary",
    [
        "transaction_directory_creation",
        "original_ledger_write",
        "staged_ledger_write",
        "manifest_write",
        "transaction_directory_fsync",
        "run_directory_fsync",
    ],
)
def test_audit_replicate_transition_preparation_interruption_recovers_safely(
    tmp_path,
    capsys,
    monkeypatch,
    preparation_boundary: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    transaction_dir = run_dir / controller.V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
    transition_path = run_dir / "frontier_transition_ledger.jsonl"
    before = transition_path.read_bytes()
    original_mkdir = Path.mkdir
    original_atomic_write = controller._atomic_write_bytes
    original_fsync = controller._fsync_directory
    transaction_fsync_count = 0

    def interrupt_after_mkdir(path: Path, *args, **kwargs) -> None:
        original_mkdir(path, *args, **kwargs)
        if preparation_boundary == "transaction_directory_creation" and path == transaction_dir:
            raise SimulatedProcessInterruption

    def interrupt_after_write(path: Path, data: bytes) -> None:
        original_atomic_write(path, data)
        boundary_paths = {
            "original_ledger_write": transaction_dir / "original/frontier_transition_ledger.jsonl",
            "staged_ledger_write": transaction_dir / "staged/frontier_transition_ledger.jsonl",
            "manifest_write": transaction_dir / "transaction.json",
        }
        if path == boundary_paths.get(preparation_boundary):
            raise SimulatedProcessInterruption

    def interrupt_after_fsync(path: Path) -> None:
        nonlocal transaction_fsync_count
        original_fsync(path)
        if path == transaction_dir:
            transaction_fsync_count += 1
            if preparation_boundary == "transaction_directory_fsync" and transaction_fsync_count == 2:
                raise SimulatedProcessInterruption
        if preparation_boundary == "run_directory_fsync" and path == run_dir:
            raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(Path, "mkdir", interrupt_after_mkdir)
        context.setattr(controller, "_atomic_write_bytes", interrupt_after_write)
        context.setattr(controller, "_fsync_directory", interrupt_after_fsync)
        with pytest.raises(SimulatedProcessInterruption):
            controller.close_audit_replicate_frontier_node(
                run_dir,
                node_id=V39_FRONTIER_NODE_ID,
                evidence_manifest=manifest_path,
            )

    assert transaction_dir.is_dir()
    assert transition_path.read_bytes() == before
    blocked = controller.validate_audit_replicate_run(run_dir)
    assert blocked["accepted"] is False
    assert "frontier_transition_recovery_required" in blocked["errors"]

    recovered = controller.close_audit_replicate_frontier_node(
        run_dir,
        node_id=V39_FRONTIER_NODE_ID,
        evidence_manifest=manifest_path,
    )
    assert recovered["accepted"] is True
    assert not transaction_dir.exists()
    transitions = _read_jsonl(transition_path)
    assert len(transitions) == 1
    assert transitions[0] == recovered["transition"]
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


@pytest.mark.parametrize(
    ("tamper_mode", "expected_error"),
    [
        (
            "unexpected_entry",
            "frontier_transition_transaction_unexpected_partial_entry:unexpected.txt",
        ),
        (
            "original_mismatch",
            "frontier_transition_incomplete_preparation_live_ledger_changed",
        ),
        (
            "staged_symlink",
            (
                "frontier_transition_transaction_partial_staged_entry_must_be_regular:"
                "frontier_transition_ledger.jsonl"
            ),
        ),
    ],
)
def test_audit_replicate_transition_incomplete_preparation_rejects_unsafe_tree(
    tmp_path,
    capsys,
    tamper_mode: str,
    expected_error: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    transaction_dir = run_dir / controller.V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
    original_dir = transaction_dir / "original"
    staged_dir = transaction_dir / "staged"
    original_dir.mkdir(parents=True)
    staged_dir.mkdir()
    transition_path = run_dir / "frontier_transition_ledger.jsonl"
    if tamper_mode == "unexpected_entry":
        (transaction_dir / "unexpected.txt").write_text("unexpected\n", encoding="utf-8")
    elif tamper_mode == "original_mismatch":
        (original_dir / transition_path.name).write_bytes(b'{"not":"live"}\n')
    else:
        (original_dir / transition_path.name).write_bytes(transition_path.read_bytes())
        (staged_dir / transition_path.name).symlink_to(run_dir / "controller_state.json")
    before_recovery = _run_file_snapshot(run_dir)

    result = controller.close_audit_replicate_frontier_node(
        run_dir,
        node_id=V39_FRONTIER_NODE_ID,
        evidence_manifest=manifest_path,
    )

    assert result["accepted"] is False
    assert expected_error in result["errors"]
    assert "frontier_transition_recovery_required" in result["errors"]
    assert _run_file_snapshot(run_dir) == before_recovery
    assert transaction_dir.is_dir()


def test_audit_replicate_concurrent_frontier_closes_serialize_without_false_success(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_paths = [
        _write_valid_frontier_close_evidence(
            run_dir,
            manifest_path=f"diagnostics/v39_frontier_close_manifest_{index}.json",
        )
        for index in (1, 2)
    ]
    start = threading.Barrier(3)

    def close(manifest_path: str) -> dict[str, object]:
        start.wait()
        return controller.close_audit_replicate_frontier_node(
            run_dir,
            node_id=V39_FRONTIER_NODE_ID,
            evidence_manifest=manifest_path,
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(close, path) for path in manifest_paths]
        start.wait()
        results = [future.result(timeout=10) for future in futures]

    assert sum(result["accepted"] is True for result in results) == 1
    assert sum(result["accepted"] is False for result in results) == 1
    rejected = next(result for result in results if result["accepted"] is False)
    assert f"frontier_close_node_already_effectively_closed:{V39_FRONTIER_NODE_ID}" in rejected["errors"]
    transitions = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl")
    assert len(transitions) == 1
    accepted = next(result for result in results if result["accepted"] is True)
    assert transitions[0] == accepted["transition"]


def test_audit_replicate_concurrent_scheduler_closes_preserve_all_audit_rows(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_paths = [
        _write_valid_frontier_close_evidence(
            run_dir,
            manifest_path=f"diagnostics/v39_scheduler_close_manifest_{index}.json",
        )
        for index in (1, 2)
    ]
    start = threading.Barrier(3)

    def close(manifest_path: str) -> dict[str, object]:
        start.wait()
        return controller.run_audit_replicate_scheduler_once(
            run_dir,
            mode="close_selected_node",
            selected_node_id=V39_FRONTIER_NODE_ID,
            evidence_manifest=manifest_path,
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(close, path) for path in manifest_paths]
        start.wait()
        results = [future.result(timeout=10) for future in futures]

    assert sum(result["accepted"] is True for result in results) == 1
    assert sum(result["accepted"] is False for result in results) == 1
    progress = _read_jsonl(run_dir / "scheduler_progress_ledger.jsonl")
    heartbeats = _read_jsonl(run_dir / "scheduler_heartbeat.jsonl")
    assert [row["event_id"] for row in progress] == ["scheduler_event_0001", "scheduler_event_0002"]
    assert [row["heartbeat_id"] for row in heartbeats] == [
        "scheduler_heartbeat_0001",
        "scheduler_heartbeat_0002",
    ]
    assert sum(row["accepted"] is True for row in progress) == 1
    assert sum(row["accepted"] is False for row in progress) == 1
    accepted_row = next(row for row in progress if row["accepted"] is True)
    rejected_row = next(row for row in progress if row["accepted"] is False)
    assert accepted_row["verdict"] == "closed_safe_local_node"
    assert rejected_row["verdict"] == "blocked_invalid_stop"
    transitions = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl")
    assert len(transitions) == 1
    assert accepted_row["selected_node_id"] == transitions[0]["node_id"]
    assert all(result["progress_count"] in {1, 2} for result in results)
    assert {result["progress_count"] for result in results} == {1, 2}
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


@pytest.mark.parametrize(
    "crash_boundary",
    [
        "after_heartbeat",
        "after_accepted_close",
        "progress_replace",
        "progress_directory_fsync",
    ],
)
def test_audit_replicate_scheduler_close_interruption_recovers_exact_operation(
    tmp_path,
    capsys,
    monkeypatch,
    crash_boundary: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    transaction_path = run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    progress_path = run_dir / "scheduler_progress_ledger.jsonl"
    original_append_heartbeat = controller._append_scheduler_heartbeat
    original_close = controller._close_audit_replicate_frontier_node_locked
    original_replace = controller.os.replace
    original_fsync = controller._fsync_directory
    progress_replaced = False

    def interrupt_after_heartbeat(current_run_dir: Path, record: dict[str, object]) -> None:
        original_append_heartbeat(current_run_dir, record)
        if crash_boundary == "after_heartbeat":
            raise SimulatedProcessInterruption

    def interrupt_after_close(*args, **kwargs) -> dict[str, object]:
        result = original_close(*args, **kwargs)
        if crash_boundary == "after_accepted_close" and result["accepted"] is True:
            raise SimulatedProcessInterruption
        return result

    def interrupt_progress_replace(source, destination) -> None:
        nonlocal progress_replaced
        original_replace(source, destination)
        if Path(destination) == progress_path:
            progress_replaced = True
            if crash_boundary == "progress_replace":
                raise SimulatedProcessInterruption

    def interrupt_progress_fsync(path: Path) -> None:
        original_fsync(path)
        if crash_boundary == "progress_directory_fsync" and path == run_dir and progress_replaced:
            raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_append_scheduler_heartbeat", interrupt_after_heartbeat)
        context.setattr(controller, "_close_audit_replicate_frontier_node_locked", interrupt_after_close)
        context.setattr(controller.os, "replace", interrupt_progress_replace)
        context.setattr(controller, "_fsync_directory", interrupt_progress_fsync)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(
                run_dir,
                mode="close_selected_node",
                selected_node_id=V39_FRONTIER_NODE_ID,
                evidence_manifest=manifest_path,
            )

    assert transaction_path.is_file()
    blocked = controller.validate_audit_replicate_run(run_dir)
    assert blocked["accepted"] is False
    assert "scheduler_operation_recovery_required" in blocked["errors"]

    recovered = controller.run_audit_replicate_scheduler_once(
        run_dir,
        mode="continue_once",
    )
    assert recovered["accepted"] is True
    assert recovered["verdict"] == "closed_safe_local_node"
    assert not transaction_path.exists()
    operation_id = recovered["scheduler_operation_id"]
    heartbeats = _read_jsonl(run_dir / "scheduler_heartbeat.jsonl")
    progress = _read_jsonl(progress_path)
    transitions = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl")
    assert [row["scheduler_operation_id"] for row in heartbeats] == [operation_id]
    assert [row["scheduler_operation_id"] for row in progress] == [operation_id]
    assert progress[0]["accepted"] is True
    assert [row["scheduler_operation_id"] for row in transitions] == [operation_id]
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


def test_audit_replicate_scheduler_rejects_forged_outer_journal_before_inner_recovery_write(
    tmp_path,
    capsys,
    monkeypatch,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    transaction_path = run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    transition_path = run_dir / "frontier_transition_ledger.jsonl"
    original_atomic_write = controller._atomic_write_bytes

    def interrupt_before_live_transition(path: Path, data: bytes) -> None:
        if path == transition_path:
            raise SimulatedProcessInterruption
        original_atomic_write(path, data)

    with monkeypatch.context() as context:
        context.setattr(controller, "_atomic_write_bytes", interrupt_before_live_transition)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(
                run_dir,
                mode="close_selected_node",
                selected_node_id=V39_FRONTIER_NODE_ID,
                evidence_manifest=manifest_path,
            )

    transition_transaction = run_dir / controller.V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
    assert transaction_path.is_file()
    assert (transition_transaction / "transaction.json").is_file()
    transaction = json.loads(transaction_path.read_text(encoding="utf-8"))
    transaction["invocation"]["evidence_manifest"] = "diagnostics/forged_manifest.json"
    _write_json(transaction_path, transaction)
    before = _run_file_snapshot(run_dir)

    result = controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")

    assert result["accepted"] is False
    assert "scheduler_operation_inner_transition_manifest_mismatch" in result["errors"]
    assert "scheduler_operation_recovery_required" in result["errors"]
    assert _run_file_snapshot(run_dir) == before
    assert transition_path.read_bytes() == b""


def test_audit_replicate_scheduler_rejects_self_consistent_inner_transition_forgery_without_write(
    tmp_path,
    capsys,
    monkeypatch,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    transition_path = run_dir / "frontier_transition_ledger.jsonl"
    transition_transaction = run_dir / controller.V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME
    original_atomic_write = controller._atomic_write_bytes

    def interrupt_before_live_transition(path: Path, data: bytes) -> None:
        if path == transition_path:
            raise SimulatedProcessInterruption
        original_atomic_write(path, data)

    with monkeypatch.context() as context:
        context.setattr(controller, "_atomic_write_bytes", interrupt_before_live_transition)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(
                run_dir,
                mode="close_selected_node",
                selected_node_id=V39_FRONTIER_NODE_ID,
                evidence_manifest=manifest_path,
            )

    inner_path = transition_transaction / "transaction.json"
    inner = json.loads(inner_path.read_text(encoding="utf-8"))
    forged_transition = dict(inner["transition"])
    forged_transition["acceptance_reason"] = "all_node_bound_close_evidence_validated_by_controller"
    forged_transition["artifact_results"] = [
        {**forged_transition["artifact_results"][0], "forged_extra": True}
    ]
    inner["transition"] = forged_transition
    forged_after = (
        transition_transaction / "original/frontier_transition_ledger.jsonl"
    ).read_bytes() + (json.dumps(forged_transition, sort_keys=True) + "\n").encode("utf-8")
    staged_path = transition_transaction / "staged/frontier_transition_ledger.jsonl"
    staged_path.write_bytes(forged_after)
    inner["after_size_bytes"] = len(forged_after)
    inner["after_sha256"] = hashlib.sha256(forged_after).hexdigest()
    _write_json(inner_path, inner)
    before = _run_file_snapshot(run_dir)

    result = controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")

    assert result["accepted"] is False
    assert any(
        error in result["errors"]
        for error in (
            "frontier_transition_transaction_noncanonical_transition_payload",
            "frontier_transition_transaction_frontier_transition_1_artifact_results_mismatch",
        )
    )
    assert "scheduler_operation_recovery_required" in result["errors"]
    assert _run_file_snapshot(run_dir) == before
    assert transition_path.read_bytes() == b""


@pytest.mark.parametrize(
    "crash_boundary",
    ["after_heartbeat", "after_stop_append", "progress_replace", "progress_directory_fsync"],
)
def test_audit_replicate_scheduler_stop_interruption_recovers_exact_operation(
    tmp_path,
    capsys,
    monkeypatch,
    crash_boundary: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_test_run(tmp_path, capsys)
    transaction_path = run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    progress_path = run_dir / "scheduler_progress_ledger.jsonl"
    original_append_heartbeat = controller._append_scheduler_heartbeat
    original_stop = controller._check_audit_replicate_stop_locked
    original_replace = controller.os.replace
    original_fsync = controller._fsync_directory
    progress_replaced = False

    def interrupt_after_heartbeat(current_run_dir: Path, record: dict[str, object]) -> None:
        original_append_heartbeat(current_run_dir, record)
        if crash_boundary == "after_heartbeat":
            raise SimulatedProcessInterruption

    def interrupt_after_stop(*args, **kwargs) -> dict[str, object]:
        result = original_stop(*args, **kwargs)
        if crash_boundary == "after_stop_append":
            raise SimulatedProcessInterruption
        return result

    def interrupt_progress_replace(source, destination) -> None:
        nonlocal progress_replaced
        original_replace(source, destination)
        if Path(destination) == progress_path:
            progress_replaced = True
            if crash_boundary == "progress_replace":
                raise SimulatedProcessInterruption

    def interrupt_progress_fsync(path: Path) -> None:
        original_fsync(path)
        if crash_boundary == "progress_directory_fsync" and path == run_dir and progress_replaced:
            raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_append_scheduler_heartbeat", interrupt_after_heartbeat)
        context.setattr(controller, "_check_audit_replicate_stop_locked", interrupt_after_stop)
        context.setattr(controller.os, "replace", interrupt_progress_replace)
        context.setattr(controller, "_fsync_directory", interrupt_progress_fsync)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(
                run_dir,
                mode="attempt_stop",
                budget_frontier_status="declared_budget_frontier_reached_with_state_preserved",
            )

    assert transaction_path.is_file()
    blocked = controller.validate_audit_replicate_run(run_dir)
    assert blocked["accepted"] is False
    assert "scheduler_operation_recovery_required" in blocked["errors"]

    recovered = controller.run_audit_replicate_scheduler_once(
        run_dir,
        mode="continue_once",
    )
    assert recovered["accepted"] is True
    assert recovered["verdict"] == "accepted_budget_frontier_phase_close"
    assert not transaction_path.exists()
    operation_id = recovered["scheduler_operation_id"]
    heartbeats = _read_jsonl(run_dir / "scheduler_heartbeat.jsonl")
    progress = _read_jsonl(progress_path)
    stop_rows = _read_jsonl(run_dir / "stop_checks.jsonl")
    assert [row["scheduler_operation_id"] for row in heartbeats] == [operation_id]
    assert [row["scheduler_operation_id"] for row in progress] == [operation_id]
    assert progress[0]["accepted"] is True
    assert [row["scheduler_operation_id"] for row in stop_rows] == [operation_id]
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


@pytest.mark.parametrize("substitution", ["symlink", "directory", "tampered_json"])
def test_audit_replicate_scheduler_operation_journal_tamper_remains_blocked(
    tmp_path,
    capsys,
    monkeypatch,
    substitution: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_test_run(tmp_path, capsys)
    transaction_path = run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    original_append = controller._append_scheduler_heartbeat

    def interrupt_after_heartbeat(current_run_dir: Path, record: dict[str, object]) -> None:
        original_append(current_run_dir, record)
        raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_append_scheduler_heartbeat", interrupt_after_heartbeat)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")

    if substitution == "symlink":
        external = tmp_path / "external_scheduler_transaction.json"
        transaction_path.replace(external)
        transaction_path.symlink_to(external)
        expected_error = "scheduler_operation_transaction_must_be_regular_file"
    elif substitution == "directory":
        transaction_path.unlink()
        transaction_path.mkdir()
        expected_error = "scheduler_operation_transaction_must_be_regular_file"
    else:
        transaction = json.loads(transaction_path.read_text(encoding="utf-8"))
        transaction["scheduler_operation_id"] = "scheduler_operation_forged"
        _write_json(transaction_path, transaction)
        expected_error = "scheduler_operation_transaction_heartbeat_mismatch"

    before = _run_file_snapshot(run_dir)
    result = controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")
    assert result["accepted"] is False
    assert expected_error in result["errors"]
    assert "scheduler_operation_recovery_required" in result["errors"]
    assert _run_file_snapshot(run_dir) == before


@pytest.mark.parametrize("ledger", ["heartbeat", "progress"])
def test_audit_replicate_new_scheduler_rows_require_operation_correlation(
    tmp_path,
    capsys,
    ledger: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    result = controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")
    assert result["accepted"] is True
    filename = (
        "scheduler_heartbeat.jsonl" if ledger == "heartbeat" else "scheduler_progress_ledger.jsonl"
    )
    path = run_dir / filename
    rows = _read_jsonl(path)
    rows[0].pop("scheduler_operation_id")
    _write_jsonl(path, rows)

    validation = controller.validate_audit_replicate_run(run_dir)
    assert validation["accepted"] is False
    assert any("scheduler_operation_id_required" in error for error in validation["errors"])


@pytest.mark.parametrize(
    ("field", "expected_error"),
    [
        ("true_blocker_node_ids", "scheduler_heartbeat_1_true_blocker_node_ids_must_be_list"),
        ("true_blocker_status", "scheduler_heartbeat_1_bad_true_blocker_status:None"),
    ],
)
def test_audit_replicate_v39_heartbeat_requires_strict_blocker_fields(
    tmp_path,
    capsys,
    field: str,
    expected_error: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    result = controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")
    assert result["accepted"] is True
    path = run_dir / "scheduler_heartbeat.jsonl"
    rows = _read_jsonl(path)
    rows[0].pop(field)
    _write_jsonl(path, rows)

    validation = controller.validate_audit_replicate_run(run_dir)
    assert validation["accepted"] is False
    assert "scheduler_heartbeat_1_field_set_mismatch" in validation["errors"]
    assert expected_error in validation["errors"]


def test_audit_replicate_self_consistent_forged_scheduler_journal_is_rejected(
    tmp_path,
    capsys,
    monkeypatch,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_test_run(tmp_path, capsys)
    transaction_path = run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    original_append = controller._append_scheduler_heartbeat

    def interrupt_after_heartbeat(current_run_dir: Path, record: dict[str, object]) -> None:
        original_append(current_run_dir, record)
        raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_append_scheduler_heartbeat", interrupt_after_heartbeat)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")

    transaction = json.loads(transaction_path.read_text(encoding="utf-8"))
    transaction["scheduler_operation_id"] = "scheduler_operation_0099"
    transaction["heartbeat"]["scheduler_operation_id"] = "scheduler_operation_0099"
    transaction["heartbeat"]["heartbeat_id"] = "scheduler_heartbeat_0099"
    _write_json(transaction_path, transaction)
    before = _run_file_snapshot(run_dir)

    result = controller.run_audit_replicate_scheduler_once(run_dir, mode="attempt_stop")
    assert result["accepted"] is False
    assert "scheduler_operation_transaction_noncanonical_operation_id" in result["errors"]
    assert "scheduler_operation_recovery_required" in result["errors"]
    assert _run_file_snapshot(run_dir) == before


@pytest.mark.parametrize(
    "mode,path_parts,forged_value,expected_error",
    [
        (
            "continue_once",
            ("outcome", "verdict"),
            "blocked_invalid_stop",
            "scheduler_operation_transaction_noncanonical_outcome",
        ),
        (
            "continue_once",
            ("progress", "selected_node_id"),
            "forged_node",
            "scheduler_operation_transaction_noncanonical_progress",
        ),
        (
            "continue_once",
            ("post_action_state", "scheduler_heartbeat.jsonl", "sha256"),
            "0" * 64,
            "scheduler_operation_transaction_post_action_state_mismatch",
        ),
        (
            "attempt_stop",
            ("outcome", "accepted"),
            False,
            "scheduler_operation_transaction_noncanonical_outcome",
        ),
    ],
)
def test_audit_replicate_action_completed_journal_semantic_forgery_is_rejected(
    tmp_path,
    capsys,
    monkeypatch,
    mode: str,
    path_parts: tuple[str, ...],
    forged_value: object,
    expected_error: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _initialize_test_run(tmp_path, capsys)
    transaction_path = run_dir / controller.V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    def interrupt_before_progress(*args, **kwargs):
        raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_finalize_scheduler_operation", interrupt_before_progress)
        with pytest.raises(SimulatedProcessInterruption):
            controller.run_audit_replicate_scheduler_once(
                run_dir,
                mode=mode,
                budget_frontier_status=(
                    "declared_budget_frontier_reached_with_state_preserved"
                    if mode == "attempt_stop"
                    else "budget_frontier_not_reached"
                ),
            )

    transaction = json.loads(transaction_path.read_text(encoding="utf-8"))
    target: object = transaction
    for part in path_parts[:-1]:
        assert isinstance(target, dict)
        target = target[part]
    assert isinstance(target, dict)
    target[path_parts[-1]] = forged_value
    _write_json(transaction_path, transaction)
    before = _run_file_snapshot(run_dir)

    result = controller.run_audit_replicate_scheduler_once(run_dir, mode="continue_once")

    assert result["accepted"] is False
    assert expected_error in result["errors"]
    assert "scheduler_operation_recovery_required" in result["errors"]
    assert _run_file_snapshot(run_dir) == before


@pytest.mark.parametrize(
    "mode,ledger,field,forged_value,expected_error",
    [
        (
            "continue_once",
            "scheduler_progress_ledger.jsonl",
            "verdict",
            "blocked_invalid_stop",
            "scheduler_operation_continue_verdict_mismatch",
        ),
        (
            "continue_once",
            "scheduler_progress_ledger.jsonl",
            "selected_node_id",
            "forged_node",
            "scheduler_operation_selected_node_mismatch",
        ),
        (
            "continue_once",
            "scheduler_heartbeat.jsonl",
            "mode",
            "attempt_stop",
            "scheduler_operation_mode_mismatch",
        ),
        (
            "attempt_stop",
            "scheduler_progress_ledger.jsonl",
            "accepted",
            False,
            "scheduler_operation_stop_acceptance_mismatch",
        ),
        (
            "attempt_stop",
            "stop_checks.jsonl",
            "next_safe_node_or_true_blocker",
            "forged_node",
            "scheduler_operation_stop_selected_node_mismatch",
        ),
        (
            "attempt_stop",
            "scheduler_progress_ledger.jsonl",
            "stop_check_path",
            "/tmp/forged-stop-checks.jsonl",
            "scheduler_operation_stop_check_path_mismatch",
        ),
    ],
)
def test_audit_replicate_finalized_scheduler_ledgers_reject_cross_row_forgery(
    tmp_path,
    capsys,
    mode: str,
    ledger: str,
    field: str,
    forged_value: object,
    expected_error: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    result = controller.run_audit_replicate_scheduler_once(
        run_dir,
        mode=mode,
        budget_frontier_status=(
            "declared_budget_frontier_reached_with_state_preserved"
            if mode == "attempt_stop"
            else "budget_frontier_not_reached"
        ),
    )
    assert result["accepted"] is True
    path = run_dir / ledger
    rows = _read_jsonl(path)
    rows[0][field] = forged_value
    _write_jsonl(path, rows)

    validation = controller.validate_audit_replicate_run(run_dir)

    assert validation["accepted"] is False
    assert any(expected_error in error for error in validation["errors"])


def test_audit_replicate_finalized_scheduler_close_rejects_forged_post_frontier_snapshot(
    tmp_path,
    capsys,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    result = controller.run_audit_replicate_scheduler_once(
        run_dir,
        mode="close_selected_node",
        selected_node_id=V39_FRONTIER_NODE_ID,
        evidence_manifest=manifest_path,
    )
    assert result["accepted"] is True
    progress_path = run_dir / "scheduler_progress_ledger.jsonl"
    progress = _read_jsonl(progress_path)
    progress[0]["safe_frontier_status"] = "safe_frontier_open"
    progress[0]["open_safe_node_ids"] = [V39_FRONTIER_NODE_ID]
    _write_jsonl(progress_path, progress)

    validation = controller.validate_audit_replicate_run(run_dir)

    assert validation["accepted"] is False
    assert any(
        "scheduler_operation_post_close_snapshot_mismatch" in error
        for error in validation["errors"]
    )


def test_audit_replicate_concurrent_migrations_share_lock_and_preserve_journal(
    tmp_path,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(tmp_path)
    start = threading.Barrier(3)

    def migrate() -> dict[str, object]:
        start.wait()
        return controller.migrate_audit_replicate_frontier_v39(run_dir)

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(migrate) for _ in range(2)]
        start.wait()
        results = [future.result(timeout=10) for future in futures]

    assert sorted(result["migration_status"] for result in results) == [
        "already_migrated",
        "migrated",
    ]
    assert all(result["accepted"] is True for result in results)
    assert not (run_dir / controller.V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME).exists()
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


@pytest.mark.parametrize(
    ("preparation_boundary", "relative_write_path", "expected_recovery_status"),
    [
        ("transaction_directory_creation", None, "migrated"),
        (
            "staged_frontier_definition",
            "staged/frontier_node_ledger.jsonl",
            "migrated",
        ),
        (
            "original_frontier_definition",
            "original/frontier_node_ledger.jsonl",
            "migrated",
        ),
        (
            "staged_definition_anchor",
            "staged/frontier_definition_anchor.json",
            "migrated",
        ),
        (
            "staged_transition_ledger",
            "staged/frontier_transition_ledger.jsonl",
            "migrated",
        ),
        (
            "staged_migration_ledger",
            "staged/frontier_migration_ledger.jsonl",
            "migrated",
        ),
        (
            "staged_state_machine",
            "staged/controller_state_machine.json",
            "migrated",
        ),
        (
            "original_state_machine",
            "original/controller_state_machine.json",
            "migrated",
        ),
        ("manifest_write", "transaction.json", "migrated_recovered"),
        ("transaction_directory_fsync", None, "migrated_recovered"),
        ("run_directory_fsync", None, "migrated_recovered"),
    ],
)
def test_audit_replicate_migration_preparation_interruption_recovers_safely(
    tmp_path,
    monkeypatch,
    preparation_boundary: str,
    relative_write_path: str | None,
    expected_recovery_status: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _copy_verified_v38_golden_run(
        tmp_path,
        name=f"migration_prepare_{preparation_boundary}",
    )
    transaction_dir = run_dir / controller.V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME
    live_before = {
        name: ((run_dir / name).read_bytes() if (run_dir / name).exists() else None)
        for name in controller.V39_FRONTIER_MIGRATION_TARGETS
    }
    original_mkdir = Path.mkdir
    original_atomic_write = controller._atomic_write_bytes
    original_fsync = controller._fsync_directory
    transaction_fsync_count = 0

    def interrupt_after_mkdir(path: Path, *args, **kwargs) -> None:
        original_mkdir(path, *args, **kwargs)
        if preparation_boundary == "transaction_directory_creation" and path == transaction_dir:
            raise SimulatedProcessInterruption

    def interrupt_after_write(path: Path, data: bytes) -> None:
        original_atomic_write(path, data)
        if relative_write_path is not None and path == transaction_dir / relative_write_path:
            raise SimulatedProcessInterruption

    def interrupt_after_fsync(path: Path) -> None:
        nonlocal transaction_fsync_count
        original_fsync(path)
        if path == transaction_dir:
            transaction_fsync_count += 1
            if preparation_boundary == "transaction_directory_fsync" and transaction_fsync_count == 2:
                raise SimulatedProcessInterruption
        if preparation_boundary == "run_directory_fsync" and path == run_dir:
            raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(Path, "mkdir", interrupt_after_mkdir)
        context.setattr(controller, "_atomic_write_bytes", interrupt_after_write)
        context.setattr(controller, "_fsync_directory", interrupt_after_fsync)
        with pytest.raises(SimulatedProcessInterruption):
            controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert transaction_dir.is_dir()
    assert {
        name: ((run_dir / name).read_bytes() if (run_dir / name).exists() else None)
        for name in controller.V39_FRONTIER_MIGRATION_TARGETS
    } == live_before
    blocked = controller.validate_audit_replicate_run(run_dir)
    assert blocked["accepted"] is False
    assert "frontier_migration_recovery_required" in blocked["errors"]

    recovered = controller.migrate_audit_replicate_frontier_v39(run_dir)
    assert recovered["accepted"] is True
    assert recovered["migration_status"] == expected_recovery_status
    assert not transaction_dir.exists()
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True


@pytest.mark.parametrize(
    ("tamper_mode", "expected_error"),
    [
        (
            "unexpected_entry",
            "frontier_migration_transaction_unexpected_partial_entry:unexpected.txt",
        ),
        (
            "original_mismatch",
            (
                "frontier_migration_incomplete_preparation_original_mismatch:"
                "frontier_node_ledger.jsonl"
            ),
        ),
        (
            "staged_symlink",
            (
                "frontier_migration_transaction_partial_staged_entry_must_be_regular:"
                "frontier_definition_anchor.json"
            ),
        ),
        (
            "premature_v39_live_target",
            (
                "frontier_migration_incomplete_preparation_unexpected_live_target:"
                "frontier_transition_ledger.jsonl"
            ),
        ),
        (
            "unexpected_new_authority_backup",
            (
                "frontier_migration_incomplete_preparation_unexpected_original_backup:"
                "frontier_definition_anchor.json"
            ),
        ),
    ],
)
def test_audit_replicate_migration_incomplete_preparation_rejects_unsafe_tree(
    tmp_path,
    tamper_mode: str,
    expected_error: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(tmp_path, name=f"unsafe_partial_{tamper_mode}")
    transaction_dir = run_dir / controller.V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME
    original_dir = transaction_dir / "original"
    staged_dir = transaction_dir / "staged"
    original_dir.mkdir(parents=True)
    staged_dir.mkdir()
    if tamper_mode == "unexpected_entry":
        (transaction_dir / "unexpected.txt").write_text("unexpected\n", encoding="utf-8")
    elif tamper_mode == "original_mismatch":
        (original_dir / "frontier_node_ledger.jsonl").write_bytes(b'{"not":"live"}\n')
    elif tamper_mode == "staged_symlink":
        (staged_dir / "frontier_definition_anchor.json").symlink_to(
            run_dir / "controller_state.json"
        )
    elif tamper_mode == "premature_v39_live_target":
        (run_dir / "frontier_transition_ledger.jsonl").write_bytes(b"")
    else:
        (original_dir / "frontier_definition_anchor.json").write_bytes(b"untrusted\n")
    before_recovery = _run_file_snapshot(run_dir)

    result = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert result["accepted"] is False
    assert result["migration_status"] == "migration_recovery_required"
    assert expected_error in result["errors"]
    assert _run_file_snapshot(run_dir) == before_recovery
    assert transaction_dir.is_dir()


@pytest.mark.parametrize("commit_boundary", [1, 2, 3, 4, 5])
def test_audit_replicate_migration_caught_commit_failure_rolls_back_exact_v38_bytes(
    tmp_path,
    monkeypatch,
    commit_boundary: int,
) -> None:
    import aipostdoc.audit_replicate as controller

    run_dir = _copy_verified_v38_golden_run(tmp_path, name=f"caught_failure_{commit_boundary}")
    before = _run_file_snapshot(run_dir)
    original_replace = controller._replace_migration_target
    replace_count = 0

    def fail_after_boundary(staged_path: Path, live_path: Path) -> None:
        nonlocal replace_count
        original_replace(staged_path, live_path)
        replace_count += 1
        if replace_count == commit_boundary:
            raise OSError(f"injected commit failure after boundary {commit_boundary}")

    monkeypatch.setattr(controller, "_replace_migration_target", fail_after_boundary)
    result = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert result["accepted"] is False
    assert result["migration_status"] == "migration_commit_failed_rolled_back"
    assert result["writes_performed"] is False
    assert _run_file_snapshot(run_dir) == before
    assert not (run_dir / controller.V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME).exists()


@pytest.mark.parametrize("commit_boundary", [1, 2, 3, 4, 5])
def test_audit_replicate_migration_interruption_recovers_on_next_explicit_invocation(
    tmp_path,
    monkeypatch,
    commit_boundary: int,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _copy_verified_v38_golden_run(tmp_path, name=f"interruption_{commit_boundary}")
    original_replace = controller._replace_migration_target
    replace_count = 0

    def interrupt_after_boundary(staged_path: Path, live_path: Path) -> None:
        nonlocal replace_count
        original_replace(staged_path, live_path)
        replace_count += 1
        if replace_count == commit_boundary:
            raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_replace_migration_target", interrupt_after_boundary)
        with pytest.raises(SimulatedProcessInterruption):
            controller.migrate_audit_replicate_frontier_v39(run_dir)

    transaction_dir = run_dir / controller.V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME
    assert transaction_dir.is_dir()
    blocked_validation = controller.validate_audit_replicate_run(run_dir)
    assert blocked_validation["accepted"] is False
    assert "frontier_migration_recovery_required" in blocked_validation["errors"]

    recovered = controller.migrate_audit_replicate_frontier_v39(run_dir)
    assert recovered["accepted"] is True
    assert recovered["migration_status"] == "migrated_recovered"
    assert not transaction_dir.exists()
    assert controller.validate_audit_replicate_run(run_dir)["accepted"] is True
    migration = _read_jsonl(run_dir / "frontier_migration_ledger.jsonl")[0]
    assert migration["historical_stop_check_prefix_row_count"] == 1
    assert migration["historical_scheduler_progress_prefix_row_count"] == 2


@pytest.mark.parametrize("tamper_mode", ["self_consistent_noncanonical_payload", "staged_symlink"])
def test_audit_replicate_migration_recovery_rejects_untrusted_transaction_before_writes(
    tmp_path,
    monkeypatch,
    tamper_mode: str,
) -> None:
    import aipostdoc.audit_replicate as controller

    class SimulatedProcessInterruption(BaseException):
        pass

    run_dir = _copy_verified_v38_golden_run(tmp_path, name=f"forged_transaction_{tamper_mode}")
    original_replace = controller._replace_migration_target
    replace_count = 0

    def interrupt_after_first_boundary(staged_path: Path, live_path: Path) -> None:
        nonlocal replace_count
        original_replace(staged_path, live_path)
        replace_count += 1
        if replace_count == 1:
            raise SimulatedProcessInterruption

    with monkeypatch.context() as context:
        context.setattr(controller, "_replace_migration_target", interrupt_after_first_boundary)
        with pytest.raises(SimulatedProcessInterruption):
            controller.migrate_audit_replicate_frontier_v39(run_dir)

    transaction_dir = run_dir / controller.V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME
    if tamper_mode == "self_consistent_noncanonical_payload":
        staged_path = transaction_dir / "staged/frontier_transition_ledger.jsonl"
        forged_bytes = b'{"forged_transition":true}\n'
        staged_path.write_bytes(forged_bytes)
        transaction_path = transaction_dir / "transaction.json"
        transaction = json.loads(transaction_path.read_text(encoding="utf-8"))
        target = next(
            row for row in transaction["targets"] if row["name"] == "frontier_transition_ledger.jsonl"
        )
        target["staged_size_bytes"] = len(forged_bytes)
        target["staged_sha256"] = hashlib.sha256(forged_bytes).hexdigest()
        _write_json(transaction_path, transaction)
        expected_error = (
            "frontier_migration_transaction_noncanonical_staged_payload:"
            "frontier_transition_ledger.jsonl"
        )
    else:
        staged_path = transaction_dir / "staged/frontier_definition_anchor.json"
        staged_path.unlink()
        staged_path.symlink_to(run_dir / "controller_state.json")
        expected_error = (
            "frontier_migration_transaction_staged_must_be_regular_file:"
            "frontier_definition_anchor.json"
        )

    before_recovery = _run_file_snapshot(run_dir)
    result = controller.migrate_audit_replicate_frontier_v39(run_dir)

    assert result["accepted"] is False
    assert result["migration_status"] == "migration_recovery_required"
    assert expected_error in result["errors"]
    assert _run_file_snapshot(run_dir) == before_recovery


def test_audit_replicate_valid_frontier_close_is_append_only_and_idempotent(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    definition_before = (run_dir / "frontier_node_ledger.jsonl").read_bytes()

    exit_code = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert (run_dir / "frontier_node_ledger.jsonl").read_bytes() == definition_before
    transitions = _read_jsonl(run_dir / "frontier_transition_ledger.jsonl")
    assert len(transitions) == 1
    assert transitions[0]["node_id"] == V39_FRONTIER_NODE_ID
    assert transitions[0]["resulting_effective_status"] == "closed"
    assert all(result["accepted"] for result in transitions[0]["artifact_results"][0]["validator_results"])

    transition_before = (run_dir / "frontier_transition_ledger.jsonl").read_bytes()
    repeat_exit = main(
        [
            "audit-replicate",
            "frontier-close",
            str(run_dir),
            "--node-id",
            V39_FRONTIER_NODE_ID,
            "--evidence-manifest",
            manifest_path,
        ]
    )
    repeat = json.loads(capsys.readouterr().out)
    assert repeat_exit == 1
    assert f"frontier_close_node_already_effectively_closed:{V39_FRONTIER_NODE_ID}" in repeat["errors"]
    assert (run_dir / "frontier_transition_ledger.jsonl").read_bytes() == transition_before


@pytest.mark.parametrize("tamper_mode", ["artifact", "manifest", "artifact_delete"])
def test_audit_replicate_post_close_tampering_invalidates_effective_closure_and_stop(
    tmp_path,
    capsys,
    tamper_mode: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    assert (
        main(
            [
                "audit-replicate",
                "frontier-close",
                str(run_dir),
                "--node-id",
                V39_FRONTIER_NODE_ID,
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 0
    )
    capsys.readouterr()
    if tamper_mode == "artifact":
        evidence_path = run_dir / V39_FRONTIER_EVIDENCE_PATH
        evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
        evidence["authority_consumers_agree"] = False
        _write_json(evidence_path, evidence)
    elif tamper_mode == "manifest":
        path = run_dir / manifest_path
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["manifest_id"] = "tampered_manifest_id"
        _write_json(path, manifest)
    else:
        (run_dir / V39_FRONTIER_EVIDENCE_PATH).unlink()

    status_exit = main(["audit-replicate", "frontier-status", str(run_dir)])
    status = json.loads(capsys.readouterr().out)
    assert status_exit == 1
    assert status["summary"]["safe_frontier_status"] == "safe_frontier_open"
    assert status["summary"]["closed_count"] == 0

    stop_exit = main(
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "endpoint_open",
            "--safe-frontier-status",
            "all_safe_source_backed_nodes_closed",
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
            "--next-safe-node-or-true-blocker",
            V39_FRONTIER_NODE_ID,
        ]
    )
    stop = json.loads(capsys.readouterr().out)
    assert stop_exit == 1
    assert stop["status"] == "blocked"


def test_audit_replicate_post_close_definition_tamper_blocks_every_authority_consumer(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    assert (
        main(
            [
                "audit-replicate",
                "frontier-close",
                str(run_dir),
                "--node-id",
                V39_FRONTIER_NODE_ID,
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 0
    )
    capsys.readouterr()
    rows = _read_jsonl(run_dir / "frontier_node_ledger.jsonl")
    rows[0]["close_gate"]["acceptance_conditions"].append("tampered_condition")
    _write_jsonl(run_dir / "frontier_node_ledger.jsonl", rows)

    commands = [
        ["audit-replicate", "validate", str(run_dir)],
        ["audit-replicate", "frontier-status", str(run_dir)],
        ["audit-replicate", "scheduler-next", str(run_dir)],
        ["audit-replicate", "scheduler-run", str(run_dir), "--mode", "attempt_stop"],
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "endpoint_open",
            "--safe-frontier-status",
            "all_safe_source_backed_nodes_closed",
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
            "--next-safe-node-or-true-blocker",
            V39_FRONTIER_NODE_ID,
        ],
    ]
    for command in commands:
        assert main(command) == 1
        payload = json.loads(capsys.readouterr().out)
        assert payload["status"] == "blocked"
        assert any("frontier" in error for error in payload["errors"])

    status_exit = main(["audit-replicate", "frontier-status", str(run_dir)])
    status = json.loads(capsys.readouterr().out)
    assert status_exit == 1
    assert status["summary"]["safe_frontier_status"] == "safe_frontier_open"


def test_audit_replicate_authority_consumers_agree_after_valid_close(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    manifest_path = _write_valid_frontier_close_evidence(run_dir)
    assert (
        main(
            [
                "audit-replicate",
                "frontier-close",
                str(run_dir),
                "--node-id",
                V39_FRONTIER_NODE_ID,
                "--evidence-manifest",
                manifest_path,
            ]
        )
        == 0
    )
    capsys.readouterr()

    assert main(["audit-replicate", "validate", str(run_dir)]) == 0
    validate = json.loads(capsys.readouterr().out)
    assert validate["accepted"] is True
    assert main(["audit-replicate", "frontier-status", str(run_dir)]) == 0
    frontier = json.loads(capsys.readouterr().out)
    assert frontier["summary"]["safe_frontier_status"] == "all_safe_source_backed_nodes_closed"
    assert main(["audit-replicate", "scheduler-next", str(run_dir)]) == 0
    scheduler_next = json.loads(capsys.readouterr().out)
    assert scheduler_next["safe_frontier_status"] == "all_safe_source_backed_nodes_closed"
    assert scheduler_next["next_frontier_node"] is None
    assert main(["audit-replicate", "status", str(run_dir)]) == 0
    status = json.loads(capsys.readouterr().out)
    assert status["frontier_summary"]["safe_frontier_status"] == "all_safe_source_backed_nodes_closed"

    assert (
        main(
            [
                "audit-replicate",
                "stop-check",
                str(run_dir),
                "--endpoint-status",
                "endpoint_open",
                "--safe-frontier-status",
                "all_safe_source_backed_nodes_closed",
                "--senior-pi-boundary-status",
                "no_senior_PI_boundary",
                "--budget-frontier-status",
                "budget_frontier_not_reached",
                "--next-safe-node-or-true-blocker",
                "safe_frontier_closed_by_validated_transition",
            ]
        )
        == 0
    )
    stop = json.loads(capsys.readouterr().out)
    assert stop["valid_stop_condition"] == "all_safe_source_backed_nodes_closed"

    assert (
        main(
            [
                "audit-replicate",
                "scheduler-run",
                str(run_dir),
                "--mode",
                "attempt_stop",
            ]
        )
        == 0
    )
    scheduler_run = json.loads(capsys.readouterr().out)
    assert scheduler_run["verdict"] == "accepted_safe_frontier_closed"


@pytest.mark.parametrize("frontier_state", ["open", "closed"])
def test_audit_replicate_declared_endpoint_passage_never_bypasses_evidence_gate(
    tmp_path,
    capsys,
    frontier_state: str,
) -> None:
    from aipostdoc.cli import main

    run_dir = _initialize_test_run(tmp_path, capsys)
    safe_status = "safe_frontier_open"
    next_node = V39_FRONTIER_NODE_ID
    if frontier_state == "closed":
        manifest_path = _write_valid_frontier_close_evidence(run_dir)
        assert (
            main(
                [
                    "audit-replicate",
                    "frontier-close",
                    str(run_dir),
                    "--node-id",
                    V39_FRONTIER_NODE_ID,
                    "--evidence-manifest",
                    manifest_path,
                ]
            )
            == 0
        )
        capsys.readouterr()
        safe_status = "all_safe_source_backed_nodes_closed"
        next_node = "closed_frontier_still_cannot_self_declare_endpoint_passage"

    exit_code = main(
        [
            "audit-replicate",
            "stop-check",
            str(run_dir),
            "--endpoint-status",
            "declared_endpoint_passed",
            "--safe-frontier-status",
            safe_status,
            "--senior-pi-boundary-status",
            "no_senior_PI_boundary",
            "--budget-frontier-status",
            "budget_frontier_not_reached",
            "--next-safe-node-or-true-blocker",
            next_node,
        ]
    )
    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 1
    assert payload["valid_stop_condition"] is None
    assert "endpoint_passage_requires_validated_endpoint_evidence" in payload["invalid_stop_conditions"]

    scheduler_exit = main(
        [
            "audit-replicate",
            "scheduler-run",
            str(run_dir),
            "--mode",
            "attempt_stop",
            "--endpoint-status",
            "declared_endpoint_passed",
        ]
    )
    scheduler = json.loads(capsys.readouterr().out)
    assert scheduler_exit == 1
    assert "endpoint_passage_requires_validated_endpoint_evidence" in scheduler["stop_result"][
        "invalid_stop_conditions"
    ]


def test_audit_replicate_validate_blocks_malformed_frontier_node(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    frontier_path = run_dir / "frontier_node_ledger.jsonl"
    frontier_path.write_text(
        json.dumps(
            {
                "schema_version": "audit_replicate_frontier_node.v1",
                "paper_id": "BGS",
                "node_id": "bad_node",
                "node_type": "safe_local",
                "status": "open",
                "priority": -1,
                "target_phase": "",
                "claim_class": "local_controller_mechanism",
                "description": "Bad row.",
                "source_or_reason": "Test fixture.",
                "required_artifact": "missing",
                "close_condition": "missing",
                "next_action": "missing",
                "protected_action": "",
                "stop_effect": "counts_as_closed",
                "artifact_mode": "local_frontier_node_record_not_live_scheduler",
                "nonclaim_boundary": ["not_final_BGS_truth"],
            },
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "frontier_node_1_priority_must_be_nonnegative_int" in payload["errors"]
    assert "frontier_node_1_target_phase_must_be_nonempty_string" in payload["errors"]
    assert "frontier_node_1_stop_effect_mismatch" in payload["errors"]
    assert "frontier_node_1.nonclaim_boundary_missing:not_exact_full_paper_replication" in payload["errors"]


def test_audit_replicate_objective_delta_rejects_metadata_only_progress(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "objective-delta",
            str(run_dir),
            "--delta-id",
            "delta_metadata_only_v31_style",
            "--previous-artifact",
            "bgs_replication_bumpy_ride_monograph_v30.tex",
            "--current-artifact",
            "bgs_replication_bumpy_ride_monograph_v31.tex",
            "--objective",
            "repair process-history monograph reader-facing design section",
            "--named-reader-gap",
            "design remedy still not readable as product mechanism",
            "--changed-sidecar-artifact",
            "v31_gate_result.md",
            "--metadata-only-change",
            "--body-change-summary",
            "Version title and gate labels changed, but no report body section was repaired.",
            "--validator-or-test-surface",
            "tests/test_audit_replicate_cli.py::test_audit_replicate_objective_delta_rejects_metadata_only_progress",
            "--regression-fixture",
            "FM03_pdf_build_or_metadata_treated_as_progress",
            "--not-padding-rationale",
            "This is intentionally not accepted as substantive progress.",
            "--rendered-readback-status",
            "rendered_readback_pending_but_body_delta_inspected",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["delta_verdict"] == "blocked"
    assert "objective_delta_no_material_reader_facing_delta" in payload["errors"]
    assert "metadata_only_change" in payload["objective_delta_failures"]
    assert "sidecar_only_change" in payload["objective_delta_failures"]

    records = [
        json.loads(line)
        for line in (run_dir / "report_objective_deltas.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert records[0]["artifact_mode"] == "local_objective_delta_record_not_prose_quality_certificate"
    assert records[0]["delta_verdict"] == "blocked"

    validate_exit = main(["audit-replicate", "validate", str(run_dir)])
    validate_payload = json.loads(capsys.readouterr().out)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"


def test_audit_replicate_objective_delta_rejects_design_slogan_without_mechanism(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "objective-delta",
            str(run_dir),
            "--delta-id",
            "delta_design_slogan_v34_style",
            "--previous-artifact",
            "bgs_replication_bumpy_ride_monograph_v34.tex",
            "--current-artifact",
            "bgs_replication_bumpy_ride_monograph_v35_candidate.tex",
            "--objective",
            "turn design remedy into executable product design",
            "--named-reader-gap",
            "design remedy says what to want but not what to build",
            "--changed-body-section",
            "chapter_why_strong_models_still_stop",
            "--body-change-summary",
            "Add a validator and improve governance.",
            "--validator-or-test-surface",
            "tests/test_audit_replicate_cli.py::test_audit_replicate_objective_delta_rejects_design_slogan_without_mechanism",
            "--regression-fixture",
            "FM05_design_slogan_without_mechanism",
            "--not-padding-rationale",
            "This text is a claimed mechanism repair, not a page-count increase.",
            "--rendered-readback-status",
            "rendered_readback_pending_but_body_delta_inspected",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "design_slogan_without_mechanism" in payload["objective_delta_failures"]


def test_audit_replicate_objective_delta_accepts_reader_facing_body_delta(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "objective-delta",
            str(run_dir),
            "--delta-id",
            "delta_v36_failure_case_validator_contract",
            "--previous-artifact",
            "bgs_replication_bumpy_ride_monograph_v35.tex",
            "--current-artifact",
            "bgs_replication_bumpy_ride_monograph_v36.tex",
            "--objective",
            "make design remedy concrete enough to implement and test",
            "--named-reader-gap",
            "reader cannot see how BGS failures become validator behavior",
            "--changed-body-section",
            "chapter_failure_cases_as_controller_tests",
            "--changed-body-section",
            "chapter_objective_delta_validator_contract",
            "--changed-sidecar-artifact",
            "v36_anti_regression_gate_result.md",
            "--body-change-summary",
            "Adds JSON fields, state transitions, validator verdicts, pseudocode, and test fixtures for the BGS false-progress failures.",
            "--validator-or-test-surface",
            "tests/test_audit_replicate_cli.py::test_audit_replicate_objective_delta_accepts_reader_facing_body_delta",
            "--regression-fixture",
            "FM03_and_FM05_false_progress_fixture",
            "--not-padding-rationale",
            "The change answers a named reader gap with failure cases, validator inputs, verdicts, and regression fixtures.",
            "--rendered-readback-status",
            "rendered_readback_passed_with_limits",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["delta_verdict"] == "accepted"
    assert payload["objective_delta_class"] == "reader_facing_body_delta"
    assert payload["objective_delta_failures"] == []
    assert "not_product_ready_audit_replicate_automation" in payload["nonclaim_boundary"]

    records = [
        json.loads(line)
        for line in (run_dir / "report_objective_deltas.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert records[0]["changed_body_sections"] == [
        "chapter_failure_cases_as_controller_tests",
        "chapter_objective_delta_validator_contract",
    ]


def test_audit_replicate_validate_blocks_malformed_stop_check(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    stop_path = run_dir / "stop_checks.jsonl"
    stop_path.write_text(
        json.dumps(
            {
                "schema_version": "audit_replicate_stop_check.v1",
                "paper_id": "BGS",
                "endpoint_status": "endpoint_open",
                "safe_frontier_status": "safe_frontier_open",
                "senior_PI_boundary_status": "no_senior_PI_boundary",
                "budget_frontier_status": "declared_budget_frontier_reached_without_state_preserved",
                "valid_stop_condition": "declared_budget_frontier_reached_with_state_preserved",
                "invalid_stop_conditions": [],
                "stop_verdict": "accepted",
                "next_safe_node_or_true_blocker": "",
                "artifact_mode": "local_stop_enforcement_record_not_long_running_supervisor",
                "nonclaim_boundary": ["not_final_BGS_truth"],
            },
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "stop_check_1_valid_stop_condition_mismatch" in payload["errors"]
    assert "stop_check_1_invalid_stop_conditions_mismatch" in payload["errors"]
    assert "stop_check_1_stop_verdict_mismatch" in payload["errors"]
    assert "stop_check_1_missing_next_safe_node_or_true_blocker" in payload["errors"]
    assert "stop_check_1.nonclaim_boundary_missing:not_exact_full_paper_replication" in payload["errors"]


def test_audit_replicate_init_blocks_when_seed_artifacts_are_missing(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    seed_root.mkdir()
    run_dir = tmp_path / "bgs_run"

    exit_code = main(
        [
            "audit-replicate",
            "init",
            "--paper",
            "BGS",
            "--seed-root",
            str(seed_root),
            "--out",
            str(run_dir),
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert any(error.startswith("missing_seed_artifact:") for error in payload["validation"]["errors"])


def test_audit_replicate_validate_blocks_when_required_nonclaim_is_removed(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    manifest_path = run_dir / "run_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["nonclaim_boundary"].remove("not_final_BGS_truth")
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "run_manifest.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]


def test_audit_replicate_validate_blocks_malformed_source_witness_provenance(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    manifest_path = run_dir / "run_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    artifact_id = manifest["seed_artifacts"][0]["artifact_id"]
    manifest["seed_artifacts"][0]["hash_status"] = "unknown"
    manifest["seed_artifacts"][0]["sha256"] = "not-a-hash"
    manifest["seed_artifacts"][0]["size_bytes"] = 0
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    witness_path = run_dir / "source_witnesses.jsonl"
    witnesses = [json.loads(line) for line in witness_path.read_text(encoding="utf-8").splitlines()]
    witnesses[0]["sha256"] = "different"
    witness_path.write_text("\n".join(json.dumps(row, sort_keys=True) for row in witnesses) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert f"seed_artifact:{manifest['seed_artifacts'][0]['relative_path']}_hash_status_must_be_sha256_computed" in payload["errors"]
    assert f"seed_artifact:{manifest['seed_artifacts'][0]['relative_path']}_sha256_must_be_64_hex_chars" in payload["errors"]
    assert f"seed_artifact:{manifest['seed_artifacts'][0]['relative_path']}_size_bytes_must_be_positive_int" in payload["errors"]
    assert f"source_witness_sha256_mismatch:{artifact_id}" in payload["errors"]


def test_audit_replicate_validate_blocks_malformed_hypothesis_node(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    node_path = run_dir / "hypothesis_nodes.jsonl"
    nodes = [json.loads(line) for line in node_path.read_text(encoding="utf-8").splitlines()]
    nodes[0]["source_support"] = ""
    nodes[0]["rank_score"] = 1.7
    nodes[0]["nonclaim_boundary"] = "not_a_known_nonclaim"
    nodes[1]["node_id"] = nodes[0]["node_id"]
    node_path.write_text("\n".join(json.dumps(row, sort_keys=True) for row in nodes) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "hypothesis_node_1_source_support_must_be_nonempty_string" in payload["errors"]
    assert "hypothesis_node_1_rank_score_must_be_between_0_and_1" in payload["errors"]
    assert "hypothesis_node_1_nonclaim_boundary_unknown:not_a_known_nonclaim" in payload["errors"]
    assert f"duplicate_hypothesis_node_id:{nodes[0]['node_id']}" in payload["errors"]


def test_audit_replicate_validate_blocks_malformed_runtime_rung(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    rung_path = run_dir / "runtime_rungs.jsonl"
    rungs = [json.loads(line) for line in rung_path.read_text(encoding="utf-8").splitlines()]
    rungs[0]["rung_class"] = "single_blob_runtime"
    rungs[0]["status"] = "successish"
    rungs[0]["veto_diagnostics"] = []
    rungs[0]["forbidden_claim"] = "No final truth claim."
    rungs[0]["artifact_mode"] = "runtime_executed"
    rungs.append({**rungs[0], "rung_id": rungs[0]["rung_id"]})
    rung_path.write_text("\n".join(json.dumps(row, sort_keys=True) for row in rungs) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "runtime_rung_1_bad_rung_class:single_blob_runtime" in payload["errors"]
    assert "runtime_rung_1_bad_status:successish" in payload["errors"]
    assert "runtime_rung_1_veto_diagnostics_must_be_nonempty_list" in payload["errors"]
    assert "runtime_rung_1_bad_artifact_mode" in payload["errors"]
    assert f"duplicate_runtime_rung_id:{rungs[0]['rung_id']}" in payload["errors"]


def test_audit_replicate_validate_blocks_malformed_same_object_bridge(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    bridge_path = run_dir / "same_object_bridges.jsonl"
    bridges = [json.loads(line) for line in bridge_path.read_text(encoding="utf-8").splitlines()]
    bridges[0]["parameter_mapping_status"] = "magic_match"
    bridges[0]["data_mapping_status"] = "partial"
    bridges[0]["observable_mapping_status"] = "partial"
    bridges[0]["evidence_class"] = "trust_me_bridge"
    bridges[0]["allowed_claim"] = "Exact likelihood equality is established."
    bridges[0]["forbidden_claim"] = "No final truth claim."
    bridges[0]["artifact_mode"] = "parity_executed"
    bridges.append({**bridges[0], "bridge_id": bridges[0]["bridge_id"]})
    bridge_path.write_text("\n".join(json.dumps(row, sort_keys=True) for row in bridges) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "same_object_bridge_1_bad_parameter_mapping_status:magic_match" in payload["errors"]
    assert "same_object_bridge_1_bad_evidence_class:trust_me_bridge" in payload["errors"]
    assert "same_object_bridge_1_allowed_claim_overstates_exactness_without_full_mapping" in payload["errors"]
    assert "same_object_bridge_1_forbidden_claim_missing_boundary:replication" in payload["errors"]
    assert "same_object_bridge_1_forbidden_claim_missing_boundary:equality" in payload["errors"]
    assert "same_object_bridge_1_bad_artifact_mode" in payload["errors"]
    assert f"duplicate_same_object_bridge_id:{bridges[0]['bridge_id']}" in payload["errors"]


def test_audit_replicate_status_blocks_when_controller_state_is_missing(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()
    (run_dir / "controller_state.json").unlink()

    exit_code = main(["audit-replicate", "status", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "missing_required_file:controller_state.json" in payload["errors"]
    assert "controller_state_bad_schema_version" in payload["errors"]


def test_audit_replicate_resume_blocks_unknown_current_gate(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    state_path = run_dir / "controller_state.json"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    state["current_gate"] = "gate_99_imaginary"
    state_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "resume", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "controller_state_current_gate_unknown:gate_99_imaginary" in payload["errors"]
    assert payload["resume_action"] == "repair_before_resume"


def test_audit_replicate_resume_blocks_noncontiguous_gate_acceptance(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    gates_path = run_dir / "bgs_backtest_gates.json"
    gates_payload = json.loads(gates_path.read_text(encoding="utf-8"))
    gates_payload["gates"][2]["status"] = "blocked"
    gates_payload["gates"][3]["status"] = "accepted"
    gates_path.write_text(json.dumps(gates_payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    state_path = run_dir / "controller_state.json"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    state["current_gate"] = "gate_03_surface_status_correct"
    state["next_frontier"] = "repair_surface_status_before_replay_validation"
    state_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "resume", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "bgs_gate_not_accepted:gate_03_surface_status_correct" in payload["errors"]
    assert "noncontiguous_accepted_gate:gate_04_code_evidence_scoped" in payload["errors"]


def test_audit_replicate_validate_blocks_when_replay_map_phase_is_missing(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    replay_path = run_dir / "bgs_replay_adapter_manifest.json"
    manifest = json.loads(replay_path.read_text(encoding="utf-8"))
    manifest["workflow_phase_mappings"] = [
        record
        for record in manifest["workflow_phase_mappings"]
        if record["workflow_phase"] != "synthetic_validation_gate"
    ]
    replay_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "bgs_replay_adapter_missing_workflow_phase:synthetic_validation_gate" in payload["errors"]


def test_audit_replicate_validate_blocks_when_phase_template_loses_evidence_contract(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    templates_path = run_dir / "phase_templates.json"
    templates = json.loads(templates_path.read_text(encoding="utf-8"))
    templates["phase_templates"][0].pop("evidence_contract")
    templates_path.write_text(json.dumps(templates, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "phase_template_missing_evidence_contract:intake_and_scope_gate" in payload["errors"]


def test_audit_replicate_validate_blocks_unsafe_repair_loop_policy(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    policy_path = run_dir / "repair_loop_policy.json"
    policy = json.loads(policy_path.read_text(encoding="utf-8"))
    policy["max_repair_rounds"] = 12
    policy["forbidden_boundary_crossings"].remove("scientific_truth_claim_boundary")
    policy_path.write_text(json.dumps(policy, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "repair_loop_policy_max_repair_rounds_exceeds_5" in payload["errors"]
    assert "repair_loop_policy_missing_forbidden_boundary:scientific_truth_claim_boundary" in payload["errors"]


def test_audit_replicate_validate_blocks_protected_action_allowed_by_default(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    protected_path = run_dir / "protected_actions.json"
    protected_payload = json.loads(protected_path.read_text(encoding="utf-8"))
    for record in protected_payload["actions"]:
        if record["action_id"] == "run_dynare_runtime":
            record["default_allowed_without_explicit_authorization"] = True
            record["requires_explicit_authorization"] = False
    protected_path.write_text(json.dumps(protected_payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "protected_action_must_require_authorization:run_dynare_runtime" in payload["errors"]
    assert "protected_action_must_not_be_default_allowed:run_dynare_runtime" in payload["errors"]


def test_audit_replicate_validate_blocks_malformed_authorization_record(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    authorization_path = run_dir / "authorization_records.jsonl"
    authorization_path.write_text(
        json.dumps(
            {
                "schema_version": "audit_replicate_authorization_record.v1",
                "authorization_id": "bad_runtime_authorization",
                "authorized_action_id": "run_dynare_runtime",
                "authorized_scope": ["run_dynare_runtime"],
                "status": "active",
            },
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "authorization_record_missing_provenance:1" in payload["errors"]
    assert "authorization_record_missing_expires_or_budget:1" in payload["errors"]
    assert "authorization_record.bad_runtime_authorization.nonclaim_boundary_must_be_list" in payload["errors"]


def test_audit_replicate_validate_blocks_weak_state_machine_schema(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    state_machine_path = run_dir / "controller_state_machine.json"
    state_machine = json.loads(state_machine_path.read_text(encoding="utf-8"))
    state_machine["transition_questions"].remove("what_would_make_next_gate_misleading_even_if_command_succeeds")
    state_machine["invalid_stop_checker"]["valid_stop_conditions"].remove("all_safe_source_backed_nodes_closed")
    state_machine_path.write_text(json.dumps(state_machine, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert (
        "state_machine_missing_transition_question:what_would_make_next_gate_misleading_even_if_command_succeeds"
        in payload["errors"]
    )
    assert "state_machine_missing_valid_stop_condition:all_safe_source_backed_nodes_closed" in payload["errors"]


def test_audit_replicate_validate_blocks_weak_pilot_screening_schema(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    pilot_path = run_dir / "pilot_screening_package.json"
    pilot = json.loads(pilot_path.read_text(encoding="utf-8"))
    pilot["candidate_criteria"] = [
        criterion
        for criterion in pilot["candidate_criteria"]
        if criterion["criterion_id"] != "public_code_data_or_precise_no_run_route"
    ]
    pilot["no_run_fallback"]["certificate_fields"].remove("best_local_reconstruction_possible")
    pilot["authorization_boundary"]["blocked_without_explicit_authorization"].remove("run_dynare_runtime")
    pilot_path.write_text(json.dumps(pilot, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "pilot_screening_missing_criterion:public_code_data_or_precise_no_run_route" in payload["errors"]
    assert "pilot_screening_missing_no_run_certificate_field:best_local_reconstruction_possible" in payload["errors"]
    assert "pilot_screening_missing_blocked_action:run_dynare_runtime" in payload["errors"]


def test_audit_replicate_no_run_certificate_blocks_unknown_action(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(
        [
            "audit-replicate",
            "no-run-certificate",
            str(run_dir),
            "--candidate-id",
            "BAD_ACTION",
            "--title",
            "Candidate with unknown action",
            "--blocking-action",
            "unknown_runtime",
            "--reason",
            "The blocking action is not part of the protected-action surface.",
            "--unblocker",
            "Use a known protected action.",
        ]
    )
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "no_run_certificate_unknown_blocking_action:unknown_runtime" in payload["errors"]
    assert (run_dir / "candidate_no_run_certificates.jsonl").read_text(encoding="utf-8") == ""


def test_audit_replicate_validate_blocks_malformed_no_run_certificate(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    certificate_path = run_dir / "candidate_no_run_certificates.jsonl"
    certificate_path.write_text(
        json.dumps(
            {
                "schema_version": "audit_replicate_no_run_certificate.v1",
                "paper_id": "BGS",
                "certificate_status": "local_no_run_fallback_only",
                "candidate_id": "MALFORMED",
                "target_considered": {"candidate_id": "MALFORMED", "title": "Malformed certificate"},
                "blocking_protected_action": "run_dynare_runtime",
                "blocking_reason": "Runtime is not authorized.",
                "route_statuses": {
                    "public_source_route_status": "not_inspected_in_no_run_certificate",
                    "code_data_route_status": "not_inspected_in_no_run_certificate",
                    "foundation_route_status": "not_built_in_no_run_certificate",
                    "runtime_route_status": "blocked_pending_authorization:run_dynare_runtime",
                },
                "best_local_reconstruction_possible": "",
                "evidence_or_authorization_that_would_unblock": "",
                "verdict_class": "candidate_requires_no_run_certificate",
                "allowed_conclusions": [],
                "forbidden_conclusions": ["fresh_pilot_launched"],
                "nonclaims": ["not_final_BGS_truth"],
            },
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "no_run_certificate_missing_best_local_reconstruction:1" in payload["errors"]
    assert "no_run_certificate_missing_unblocker:1" in payload["errors"]
    assert "no_run_certificate_missing_local_fallback_allowed_conclusion:1" in payload["errors"]
    assert "no_run_certificate_missing_forbidden_conclusion:1:runtime_completed" in payload["errors"]
    assert "no_run_certificate.MALFORMED.nonclaims_missing:not_exact_full_paper_replication" in payload["errors"]
    assert "no_run_certificate_missing_nonclaim:1:not_fresh_pilot_launched" in payload["errors"]


def test_audit_replicate_validate_blocks_malformed_foundation_contract(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    contract_path = run_dir / "foundation_contract.json"
    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    contract["contract_status"] = "foundation_generated_and_ready"
    contract["foundation_gate"]["gate_status"] = "optional_after_debugging"
    contract["foundation_gate"]["must_precede"].remove("candidate_tree_gate")
    contract["selected_foundation_roles"] = [
        role for role in contract["selected_foundation_roles"] if role["role_id"] != "primary_canonical_model"
    ]
    contract["required_obligations"].remove("source_equation_sequence")
    contract["obligation_artifact_map"].pop("source_equation_sequence")
    contract["forbidden_shortcuts"].remove("broad_debugging_before_foundation")
    contract["early_diagnostics"].remove("validate_foundation_contract")
    contract["allowed_next_actions"].remove("write_precise_no_run_certificate_if_foundation_route_blocked")
    contract["blocked_without_extra_authorization"].remove("run_dynare_runtime")
    contract["nonclaim_boundary"].remove("not_final_BGS_truth")
    contract_path.write_text(json.dumps(contract, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "foundation_contract_status_must_be_local_contract_not_generation" in payload["errors"]
    assert "foundation_contract_gate_status_must_require_pre_debugging_contract" in payload["errors"]
    assert "foundation_contract_missing_must_precede:candidate_tree_gate" in payload["errors"]
    assert "foundation_contract_missing_foundation_role:primary_canonical_model" in payload["errors"]
    assert "foundation_contract_missing_required_obligation:source_equation_sequence" in payload["errors"]
    assert "foundation_contract_missing_obligation_artifacts:source_equation_sequence" in payload["errors"]
    assert "foundation_contract_missing_forbidden_shortcut:broad_debugging_before_foundation" in payload["errors"]
    assert "foundation_contract_missing_early_diagnostic:validate_foundation_contract" in payload["errors"]
    assert (
        "foundation_contract_missing_allowed_next_action:write_precise_no_run_certificate_if_foundation_route_blocked"
        in payload["errors"]
    )
    assert "foundation_contract_missing_blocked_action:run_dynare_runtime" in payload["errors"]
    assert "foundation_contract.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]


def test_audit_replicate_source_corpus_manifest_writes_scaffold(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(["audit-replicate", "source-corpus-manifest", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["source_slot_count"] == 7
    assert payload["seed_witness_count"] == len(BGS_SEED_FILES)
    assert payload["blocked_action_count"] == 9

    manifest = json.loads((run_dir / "source_corpus" / "corpus_manifest.json").read_text(encoding="utf-8"))
    assert manifest["manifest_status"] == "local_corpus_intake_scaffold_not_public_retrieval"
    assert len(manifest["seed_replay_witnesses"]) == len(BGS_SEED_FILES)
    assert all(witness["scope"] == "BGS_D447_replay_seed_only" for witness in manifest["seed_replay_witnesses"])
    assert all(
        "fresh_public_corpus_captured" in witness["does_not_establish"]
        for witness in manifest["seed_replay_witnesses"]
    )
    assert "stable_identifier_or_url" in manifest["required_future_source_row_fields"]
    assert "technical_sections_required" in manifest["required_future_source_row_fields"]
    assert "final scientific truth" in manifest["forbidden_claim"]

    validate_exit = main(["audit-replicate", "validate", str(run_dir)])
    validate_payload = json.loads(capsys.readouterr().out)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"


def test_audit_replicate_validate_blocks_malformed_source_corpus_manifest(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    manifest_path = run_dir / "source_corpus" / "corpus_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["manifest_status"] = "fresh_public_corpus_captured"
    manifest["artifact_mode"] = "source_capture_completed"
    manifest["seed_replay_witnesses"][0]["scope"] = "fresh_public_corpus"
    manifest["seed_replay_witnesses"][0]["does_not_establish"].remove("final_scientific_truth")
    manifest["source_slots"] = [
        slot for slot in manifest["source_slots"] if slot["slot_id"] != "errata_or_issue_threads"
    ]
    manifest["source_slots"][0]["current_entries"] = [{"source_id": "paper", "access_status": "retrieved"}]
    manifest["required_future_source_row_fields"].remove("stable_identifier_or_url")
    manifest["blocked_without_extra_authorization"].remove("bounded_public_retrieval")
    manifest["forbidden_claim"] = "Corpus complete."
    manifest["nonclaim_boundary"].remove("not_final_BGS_truth")
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "source_corpus_manifest_status_must_be_local_scaffold" in payload["errors"]
    assert "source_corpus_manifest_bad_artifact_mode" in payload["errors"]
    assert "source_corpus_manifest_seed_witness_bad_scope:bgs_final_committee_report_d447_tex" in payload["errors"]
    assert (
        "source_corpus_manifest_seed_witness_missing_boundary:bgs_final_committee_report_d447_tex:final_scientific_truth"
        in payload["errors"]
    )
    assert "source_corpus_manifest_missing_slot:errata_or_issue_threads" in payload["errors"]
    assert "source_corpus_manifest_slot_must_remain_empty_without_retrieval:seed_paper_or_target" in payload["errors"]
    assert "source_corpus_manifest_missing_required_future_field:stable_identifier_or_url" in payload["errors"]
    assert "source_corpus_manifest_missing_blocked_action:bounded_public_retrieval" in payload["errors"]
    assert "source_corpus_manifest_forbidden_claim_missing_boundary:does not capture" in payload["errors"]
    assert "source_corpus_manifest_forbidden_claim_missing_boundary:final scientific truth" in payload["errors"]
    assert "source_corpus_manifest.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]


def test_audit_replicate_candidate_family_registry_writes_scaffold(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(["audit-replicate", "candidate-family-registry", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["family_count"] == 5
    assert payload["ranking_criterion_count"] == 5

    registry = json.loads((run_dir / "candidate_tree" / "candidate_family_registry.json").read_text(encoding="utf-8"))
    assert registry["registry_status"] == "local_candidate_family_scaffold_not_algorithmic_discovery"
    assert registry["ranking_policy"]["policy_status"] == "scaffolded_weights_not_empirical_ranking"
    assert sum(row["weight"] for row in registry["ranking_policy"]["criteria"]) == 1.0
    assert "artifact_count_pressure" in registry["expansion_policy"]["do_not_expand_on"]
    assert all(family["expansion_status"] == "not_expanded_in_local_scaffold" for family in registry["candidate_families"])
    assert all("not_final_BGS_truth" in family["nonclaim_boundary"] for family in registry["candidate_families"])

    validate_exit = main(["audit-replicate", "validate", str(run_dir)])
    validate_payload = json.loads(capsys.readouterr().out)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"


def test_audit_replicate_validate_blocks_malformed_candidate_family_registry(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    registry_path = run_dir / "candidate_tree" / "candidate_family_registry.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    registry["registry_status"] = "algorithmic_discovery_complete"
    registry["artifact_mode"] = "final_candidate_set"
    registry["ranking_policy"]["criteria"][0]["weight"] = 0.99
    registry["ranking_policy"]["criteria"] = [
        row for row in registry["ranking_policy"]["criteria"] if row["criterion_id"] != "code_support"
    ]
    registry["expansion_policy"]["expand_next"] = "expand_everything"
    registry["expansion_policy"]["do_not_expand_on"].remove("artifact_count_pressure")
    registry["candidate_families"] = [
        family for family in registry["candidate_families"] if family["family_id"] != "obc_boundary_family"
    ]
    registry["candidate_families"][0]["seed_node_ids"] = ["UNKNOWN_NODE"]
    registry["candidate_families"][0]["lead_rank_score"] = 1.5
    registry["candidate_families"][0]["expansion_status"] = "expanded_to_final_model"
    registry["candidate_families"][0]["nonclaim_boundary"].remove("not_final_BGS_truth")
    registry["forbidden_conclusions"].remove("final_scientific_truth")
    registry["forbidden_claim"] = "Final candidate set discovered."
    registry["nonclaim_boundary"].remove("not_final_BGS_truth")
    registry_path.write_text(json.dumps(registry, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "candidate_family_registry_status_must_be_local_scaffold" in payload["errors"]
    assert "candidate_family_registry_bad_artifact_mode" in payload["errors"]
    assert "candidate_family_registry_missing_ranking_criterion:code_support" in payload["errors"]
    assert "candidate_family_registry_ranking_weights_must_sum_to_one" in payload["errors"]
    assert "candidate_family_registry_bad_expand_next_policy" in payload["errors"]
    assert "candidate_family_registry_missing_do_not_expand_reason:artifact_count_pressure" in payload["errors"]
    assert "candidate_family_registry_missing_family:obc_boundary_family" in payload["errors"]
    assert (
        "candidate_family_registry_family_unknown_seed_node:baseline_foundation_family:UNKNOWN_NODE"
        in payload["errors"]
    )
    assert "candidate_family_registry_family_bad_rank:baseline_foundation_family" in payload["errors"]
    assert "candidate_family_registry_family_bad_expansion_status:baseline_foundation_family" in payload["errors"]
    assert (
        "candidate_family_registry.baseline_foundation_family.nonclaim_boundary_missing:not_final_BGS_truth"
        in payload["errors"]
    )
    assert "candidate_family_registry_missing_forbidden_conclusion:final_scientific_truth" in payload["errors"]
    assert "candidate_family_registry_forbidden_claim_missing_boundary:does not discover" in payload["errors"]
    assert "candidate_family_registry_forbidden_claim_missing_boundary:final scientific truth" in payload["errors"]
    assert "candidate_family_registry.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]


def test_audit_replicate_foundation_workbench_writes_scaffold_files(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(["audit-replicate", "foundation-workbench", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["workbench_file_count"] == 7
    assert all(status == "local_scaffold_only_not_source_derived_foundation" for status in payload["workbench_statuses"].values())

    required_paths = [
        run_dir / "foundation" / "source_equation_sequence.json",
        run_dir / "foundation" / "source_grounded_notation_map.json",
        run_dir / "foundation" / "derivation_obligation_ledger.json",
        run_dir / "foundation" / "project_delta_map.json",
        run_dir / "foundation" / "reader_comprehension_repair_pass.json",
        run_dir / "inventories" / "assumption_inventory.json",
        run_dir / "code" / "code_or_no_run_alignment.json",
    ]
    for path in required_paths:
        content = json.loads(path.read_text(encoding="utf-8"))
        assert content["artifact_mode"] == "local_foundation_workbench_scaffold_not_derivation"
        assert content["entries"] == []
        assert "final scientific truth" in content["forbidden_claim"]
        assert "not_product_ready_audit_replicate_automation" in content["nonclaim_boundary"]

    validate_exit = main(["audit-replicate", "validate", str(run_dir)])
    validate_payload = json.loads(capsys.readouterr().out)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"


def test_audit_replicate_validate_blocks_malformed_foundation_workbench(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    source_sequence_path = run_dir / "foundation" / "source_equation_sequence.json"
    source_sequence = json.loads(source_sequence_path.read_text(encoding="utf-8"))
    source_sequence["workbench_status"] = "source_derived_foundation_complete"
    source_sequence["required_entry_fields"].remove("source_equation_id")
    source_sequence["entries"] = [
        {
            "source_id": "paper",
            "source_location": "Appendix A",
            "source_display": "x = y",
            "local_equation_label": "eq:test",
            "notation_ids": [],
            "derivation_obligation_ids": [],
            "code_alignment_id": "code:test",
            "include_in_reader_chapter": True,
            "not_padding_verdict": "complete final truth",
        }
    ]
    source_sequence["nonclaim_boundary"].remove("not_final_BGS_truth")
    source_sequence_path.write_text(json.dumps(source_sequence, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    code_alignment_path = run_dir / "code" / "code_or_no_run_alignment.json"
    code_alignment = json.loads(code_alignment_path.read_text(encoding="utf-8"))
    code_alignment["artifact_mode"] = "completed_code_alignment"
    code_alignment["forbidden_claim"] = "Done."
    code_alignment_path.write_text(json.dumps(code_alignment, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "foundation.source_equation_sequence_status_must_be_local_scaffold_only" in payload["errors"]
    assert (
        "foundation.source_equation_sequence_missing_required_entry_field:source_equation_id"
        in payload["errors"]
    )
    assert "foundation.source_equation_sequence_entry_1_missing_field:source_equation_id" in payload["errors"]
    assert "foundation.source_equation_sequence_entry_1_overclaims:complete" in payload["errors"]
    assert "foundation.source_equation_sequence_entry_1_overclaims:final" in payload["errors"]
    assert "foundation.source_equation_sequence_entry_1_overclaims:truth" in payload["errors"]
    assert "foundation.source_equation_sequence.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]
    assert "code.code_or_no_run_alignment_bad_artifact_mode" in payload["errors"]
    assert "code.code_or_no_run_alignment_forbidden_claim_missing_boundary:does not extract" in payload["errors"]
    assert "code.code_or_no_run_alignment_forbidden_claim_missing_boundary:final scientific truth" in payload["errors"]


def test_audit_replicate_validate_blocks_weak_report_blueprint(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    blueprint_path = run_dir / "human_report_blueprint.json"
    blueprint = json.loads(blueprint_path.read_text(encoding="utf-8"))
    blueprint["chapter_architecture"]["process_history_theme_sequence"] = []
    blueprint["chapter_architecture"]["tool_design_theme_sequence"] = []
    blueprint["reader_facing_chapters"] = [
        chapter
        for chapter in blueprint["reader_facing_chapters"]
        if chapter["chapter_id"] != "chapter_05_code_forensics_and_execution_routes"
    ]
    blueprint["anti_governance_substitution_rule"]["governance_files_are_not_report_content"] = False
    blueprint["anti_governance_substitution_rule"]["forbidden_substitutes"].remove("artifact_count_only")
    blueprint["required_evidence_objects"].remove("candidate_no_run_certificates.jsonl")
    blueprint["required_evidence_objects"].remove("same_object_bridges.jsonl")
    blueprint["required_evidence_objects"].remove("foundation_contract.json")
    blueprint["code_and_package_evidence_requirements"].remove("runtime_or_no_run_certificate")
    blueprint["code_and_package_evidence_requirements"].remove("same_object_bridge_status")
    blueprint["final_verdict_boundary"]["forbidden_verdicts_without_extra_evidence"].remove("product_readiness")
    blueprint["nonclaim_boundary"].remove("not_final_BGS_truth")
    blueprint_path.write_text(json.dumps(blueprint, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "report_blueprint_process_history_theme_sequence_mismatch" in payload["errors"]
    assert "report_blueprint_tool_design_theme_sequence_mismatch" in payload["errors"]
    assert "report_blueprint_missing_chapter:chapter_05_code_forensics_and_execution_routes" in payload["errors"]
    assert "report_blueprint_chapter_groups_must_be_ordered_process_history_then_tool_design" in payload["errors"]
    assert "report_blueprint_governance_files_must_not_be_report_content" in payload["errors"]
    assert "report_blueprint_missing_forbidden_substitute:artifact_count_only" in payload["errors"]
    assert "report_blueprint_missing_required_evidence_object:candidate_no_run_certificates.jsonl" in payload["errors"]
    assert "report_blueprint_missing_required_evidence_object:same_object_bridges.jsonl" in payload["errors"]
    assert "report_blueprint_missing_required_evidence_object:foundation_contract.json" in payload["errors"]
    assert "report_blueprint_missing_code_requirement:runtime_or_no_run_certificate" in payload["errors"]
    assert "report_blueprint_missing_code_requirement:same_object_bridge_status" in payload["errors"]
    assert "report_blueprint_missing_forbidden_verdict:product_readiness" in payload["errors"]
    assert "report_blueprint.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]


def test_audit_replicate_validate_blocks_report_readiness_overclaim(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    readiness_path = run_dir / "human_report_readiness.json"
    readiness = json.loads(readiness_path.read_text(encoding="utf-8"))
    readiness["summary"]["generated_final_report"] = True
    readiness["summary"]["reader_prose_populated_chapter_count"] = 1
    readiness["chapter_statuses"][0]["chapter_status"] = "reader_prose_populated"
    readiness["chapter_statuses"][0]["reader_prose_present"] = True
    readiness["chapter_statuses"][0]["reader_prose_artifact"] = "report/chapter_01.tex"
    readiness["chapter_statuses"][0]["forbidden_claim"] = "chapter is complete"
    readiness["forbidden_conclusions"].remove("final_report_generated")
    readiness["nonclaim_boundary"].remove("not_final_BGS_truth")
    readiness_path.write_text(json.dumps(readiness, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "report_readiness_generated_final_report_must_be_false" in payload["errors"]
    assert "report_readiness_reader_prose_count_must_be_zero_for_local_gap_surface" in payload["errors"]
    assert "report_readiness_chapter_reader_prose_present_must_be_false:chapter_01_why_bgs_became_the_test_case" in payload["errors"]
    assert "report_readiness_chapter_reader_prose_artifact_must_be_null:chapter_01_why_bgs_became_the_test_case" in payload["errors"]
    assert "report_readiness_chapter_must_not_claim_reader_prose_populated:chapter_01_why_bgs_became_the_test_case" in payload["errors"]
    assert "report_readiness_chapter_missing_reader_prose_forbidden_claim:chapter_01_why_bgs_became_the_test_case" in payload["errors"]
    assert "report_readiness_missing_forbidden_conclusion:final_report_generated" in payload["errors"]
    assert "report_readiness.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]


def test_audit_replicate_validate_blocks_report_draft_scaffold_overclaim(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    scaffold_path = run_dir / "report" / "human_report_draft_scaffold.md"
    scaffold = scaffold_path.read_text(encoding="utf-8")
    scaffold = scaffold.replace("DRAFT SCAFFOLD ONLY", "FINAL REPORT COMPLETE")
    scaffold = scaffold.replace("Chapter architecture: short themed process-history chapters first, then tool-design chapters.\n\n", "")
    scaffold = scaffold.replace("`not_final_BGS_truth`\n", "")
    scaffold = scaffold.replace("TODO: Replace this placeholder", "Done:")
    scaffold_path.write_text(scaffold, encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "report_draft_scaffold_missing_phrase:DRAFT SCAFFOLD ONLY" in payload["errors"]
    assert (
        "report_draft_scaffold_missing_phrase:Chapter architecture: short themed process-history chapters first, then tool-design chapters."
        in payload["errors"]
    )
    assert "report_draft_scaffold_missing_phrase:TODO: Replace this placeholder" in payload["errors"]
    assert "report_draft_scaffold_forbidden_phrase:FINAL REPORT COMPLETE" in payload["errors"]
    assert "report_draft_scaffold_missing_nonclaim:not_final_BGS_truth" in payload["errors"]


def test_audit_replicate_validate_blocks_weak_tool_traceability(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    trace_path = run_dir / "tool_design_traceability.json"
    trace = json.loads(trace_path.read_text(encoding="utf-8"))
    trace["requirements"] = [
        row
        for row in trace["requirements"]
        if row["source_chapter_id"] != "chapter_13_roadmap_from_bgs_to_one_command_tool"
    ]
    trace["summary"]["all_tool_design_chapters_represented"] = False
    trace["forbidden_conclusions"].remove("product_readiness")
    trace["nonclaim_boundary"].remove("not_final_BGS_truth")
    trace_path.write_text(json.dumps(trace, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    md_path = run_dir / "report" / "tool_design_traceability.md"
    md_text = md_path.read_text(encoding="utf-8")
    md_text = md_text.replace("LOCAL DESIGN TRACEABILITY ONLY", "PRODUCT READY")
    md_text = md_text.replace("TD14: chapter_13_roadmap_from_bgs_to_one_command_tool", "TD14 removed")
    md_text = md_text.replace("`not_product_readiness`\n", "")
    md_path.write_text(md_text, encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert (
        "tool_traceability_missing_tool_design_chapter:chapter_13_roadmap_from_bgs_to_one_command_tool"
        in payload["errors"]
    )
    assert "tool_traceability_summary_must_state_all_tool_chapters_represented" in payload["errors"]
    assert "tool_traceability_missing_forbidden_conclusion:product_readiness" in payload["errors"]
    assert "tool_traceability.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]
    assert "tool_traceability_markdown_missing_phrase:LOCAL DESIGN TRACEABILITY ONLY" in payload["errors"]
    assert "tool_traceability_markdown_missing_phrase:not_product_readiness" in payload["errors"]
    assert "tool_traceability_markdown_forbidden_phrase:PRODUCT READY" in payload["errors"]


def test_audit_replicate_implementation_manual_writes_surface(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    exit_code = main(["audit-replicate", "implementation-manual", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["command_count"] >= 20
    assert payload["status_counts"]["implemented_local_surface"] == payload["command_count"]
    assert payload["implementation_manual_path"].endswith("tool_implementation_manual.json")
    assert payload["implementation_manual_markdown_path"].endswith("report/tool_implementation_manual.md")

    manual = json.loads((run_dir / "tool_implementation_manual.json").read_text(encoding="utf-8"))
    assert manual["schema_version"] == "audit_replicate_implementation_manual.v1"
    assert "aipostdoc audit-replicate implementation-manual" in {row["command"] for row in manual["commands"]}
    assert "blocked_pending_authorization" in manual["gap_map"]
    assert "final_scientific_truth" in manual["forbidden_conclusions"]

    markdown = (run_dir / "report" / "tool_implementation_manual.md").read_text(encoding="utf-8")
    assert "Gap Map" in markdown
    assert "Protected Actions" in markdown
    assert "not_universal_paper_replication" in markdown


def test_audit_replicate_validate_blocks_malformed_implementation_manual(tmp_path, capsys) -> None:
    from aipostdoc.cli import main

    seed_root = tmp_path / "seed"
    run_dir = tmp_path / "bgs_run"
    _write_seed_root(seed_root)
    assert (
        main(
            [
                "audit-replicate",
                "init",
                "--paper",
                "BGS",
                "--seed-root",
                str(seed_root),
                "--out",
                str(run_dir),
            ]
        )
        == 0
    )
    capsys.readouterr()

    manual_path = run_dir / "tool_implementation_manual.json"
    manual = json.loads(manual_path.read_text(encoding="utf-8"))
    manual["manual_status"] = "product_ready_controller_manual"
    manual["status_vocabulary"].remove("planned_future_surface")
    manual["commands"] = [
        row
        for row in manual["commands"]
        if row["command"] != "aipostdoc audit-replicate implementation-manual"
    ]
    manual["commands"][0]["allowed_claim"] = "Product readiness is established."
    manual["protected_actions"].remove("run_dynare_runtime")
    manual["gap_map"].pop("blocked_pending_authorization")
    manual["forbidden_conclusions"].remove("runtime_executed")
    manual["nonclaim_boundary"].remove("not_final_BGS_truth")
    manual_path.write_text(json.dumps(manual, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    markdown_path = run_dir / "report" / "tool_implementation_manual.md"
    markdown = markdown_path.read_text(encoding="utf-8")
    markdown = markdown.replace("LOCAL CONTROLLER SURFACE MANUAL ONLY", "PRODUCT READY")
    markdown = markdown.replace("aipostdoc audit-replicate implementation-manual", "implementation manual command removed")
    markdown = markdown.replace("`not_final_BGS_truth`\n", "")
    markdown += "\nFINAL SCIENTIFIC TRUTH ESTABLISHED\n"
    markdown_path.write_text(markdown, encoding="utf-8")

    exit_code = main(["audit-replicate", "validate", str(run_dir)])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "implementation_manual_status_must_be_local_manual_not_product_readiness" in payload["errors"]
    assert "implementation_manual_missing_status_vocabulary:planned_future_surface" in payload["errors"]
    assert "implementation_manual_missing_command:aipostdoc audit-replicate implementation-manual" in payload["errors"]
    assert (
        "implementation_manual_allowed_claim_overclaim:aipostdoc audit-replicate init:product readiness"
        in payload["errors"]
    )
    assert "implementation_manual_missing_protected_action:run_dynare_runtime" in payload["errors"]
    assert "implementation_manual_missing_gap_map:blocked_pending_authorization" in payload["errors"]
    assert "implementation_manual_missing_forbidden_conclusion:runtime_executed" in payload["errors"]
    assert "implementation_manual.nonclaim_boundary_missing:not_final_BGS_truth" in payload["errors"]
    assert "implementation_manual_markdown_missing_phrase:LOCAL CONTROLLER SURFACE MANUAL ONLY" in payload["errors"]
    assert (
        "implementation_manual_markdown_missing_phrase:aipostdoc audit-replicate implementation-manual"
        in payload["errors"]
    )
    assert "implementation_manual_markdown_missing_nonclaim:not_final_BGS_truth" in payload["errors"]
    assert "implementation_manual_markdown_forbidden_phrase:PRODUCT READY" in payload["errors"]
    assert (
        "implementation_manual_markdown_forbidden_phrase:FINAL SCIENTIFIC TRUTH ESTABLISHED"
        in payload["errors"]
    )
