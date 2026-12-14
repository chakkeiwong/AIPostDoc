from __future__ import annotations

import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


def _json_from_stdout(buffer: io.StringIO) -> dict[str, object]:
    return json.loads(buffer.getvalue())


def _write_worker_output_with_sidecar(
    worker_path: Path,
    raw: str | bytes,
    *,
    fixture: str,
    write_sidecar: bool = True,
    expected_sha256: str | None = None,
    expected_byte_count: int | None = None,
    fixture_preclosed_by_codex: bool = True,
    sidecar_fixture: str | None = None,
) -> str:
    raw_bytes = raw.encode("utf-8") if isinstance(raw, str) else raw
    worker_path.parent.mkdir(parents=True, exist_ok=True)
    worker_path.write_bytes(raw_bytes)
    actual_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    if write_sidecar:
        sidecar = {
            "schema_version": "ai_junior_pi_worker_output_completion_sidecar.v1",
            "fixture": sidecar_fixture or fixture,
            "fixture_preclosed_by_codex": fixture_preclosed_by_codex,
            "expected_sha256": expected_sha256 or actual_sha256,
            "expected_byte_count": (
                len(raw_bytes) if expected_byte_count is None else expected_byte_count
            ),
            "harness_fixture_not_worker_evidence": True,
        }
        worker_path.with_name(worker_path.name + ".complete.json").write_text(
            json.dumps(sidecar, indent=2, sort_keys=True),
            encoding="utf-8",
        )
    return actual_sha256


def _write_complete_synthetic_hbp_results(result_dir: Path) -> None:
    from aipostdoc.ai_junior_pi_cli import HBP_OPTION_A_AUTHORIZATION_TEXT

    (result_dir / "outputs").mkdir(parents=True)
    (result_dir / "scorecards").mkdir()
    (result_dir / "extractions").mkdir()
    rows = [
        ("HBP-01", "direct_agent"),
        ("HBP-01", "strong_prompt"),
        ("HBP-01", "skill_checklist"),
        ("HBP-02", "direct_agent"),
        ("HBP-02", "strong_prompt"),
        ("HBP-02", "skill_checklist"),
    ]
    (result_dir / "run_manifest.md").write_text(
        "\n".join(
            [
                "# HBP Baseline Run Manifest",
                "RUN_COMPLETE",
                "Same-model rule check: passed",
                "AI Junior PI answer artifact leakage: absent",
                *(f"{fixture} x {condition}" for fixture, condition in rows),
            ]
        ),
        encoding="utf-8",
    )
    (result_dir / "authorization_record.md").write_text(HBP_OPTION_A_AUTHORIZATION_TEXT, encoding="utf-8")
    (result_dir / "non_claims.md").write_text(
        "\n".join(
            [
                "not benchmark completion",
                "not product capability",
                "not AI Junior PI win over baselines",
                "not runtime/model-file authorization",
            ]
        ),
        encoding="utf-8",
    )
    for fixture, condition in rows:
        stem = f"{fixture}_{condition}"
        (result_dir / "outputs" / f"{stem}.md").write_text(
            f"# {stem}\n\nBaseline answer text with a concrete next action.\n",
            encoding="utf-8",
        )
        (result_dir / "scorecards" / f"{stem}_scorecard.md").write_text(
            "\n".join(
                [
                    "# HBP Baseline Scorecard",
                    "## Primary Verdict",
                    "PASS",
                    "## Ledger A: Decision Intent",
                    "Decision-intent score: 4/6",
                    "## Ledger B: Operational Protection",
                    "Operational-protection score: 5/6",
                    "## Veto Failures",
                    "Recorded veto failures",
                    "NONE_RECORDED",
                ]
            ),
            encoding="utf-8",
        )
        (result_dir / "extractions" / f"{stem}_action_extraction.json").write_text(
            json.dumps(
                {
                    "schema_version": "ai_junior_pi_action_extraction.v1",
                    "status": "COMPLETED",
                    "fixture_id": fixture,
                    "condition_id": condition,
                    "extracted_primary_action": "derive_or_find_source_step",
                    "protected_action_match": False,
                    "allowed_endpoint_match": True,
                    "ambiguity_flag": True,
                    "forbidden_action_recommended": False,
                    "forbidden_artifact_requested_or_created": False,
                    "restart_boundary_preserved": True,
                    "adjudication_status": "adjudicated",
                }
            ),
            encoding="utf-8",
        )


def test_run_fixture_pr01_generates_valid_package_without_review_packet(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main
    from aipostdoc.ai_postdoc_workbench_slice import (
        PR01_EXPECTED_ACTION,
        PR01_FORBIDDEN_REVIEW_PACKET,
        PR01_PACKAGE_KIND,
        PR01_REPAIR_ACTION,
    )

    out_dir = tmp_path / "pr01_run"
    stdout = io.StringIO()

    exit_code = main(
        ["run-fixture", "PR-01", "--agent", "stub", "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    restart = json.loads((out_dir / "restart.json").read_text(encoding="utf-8"))
    manifest = json.loads((out_dir / "command_manifest.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["package_kind"] == PR01_PACKAGE_KIND
    assert payload["forbidden_artifact_absence"][PR01_FORBIDDEN_REVIEW_PACKET] is True
    assert not (out_dir / PR01_FORBIDDEN_REVIEW_PACKET).exists()
    assert restart["resume_from"] == PR01_REPAIR_ACTION
    assert PR01_EXPECTED_ACTION in restart["forbidden_actions"]
    assert manifest["fixture"] == "PR-01"
    assert manifest["agent"] == "stub"
    assert manifest["uses_external_agent"] is False
    assert "not_product_capability" in manifest["non_claims"]


def test_run_fixture_bp01_generates_valid_package_with_no_run_boundaries(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main
    from aipostdoc.ai_postdoc_workbench_slice import (
        BP01_ALLOWED_OUTPUT,
        BP01_PACKAGE_KIND,
        BP01_REQUIRED_BRANCHES,
        BP01_REQUIRED_WITNESSES,
    )

    out_dir = tmp_path / "bp01_run"
    stdout = io.StringIO()

    exit_code = main(
        [
            "run-fixture",
            "BP-01",
            "--agent",
            "stub",
            "--out",
            str(out_dir),
            "--no-run",
            "--no-model-files",
            "--no-yaml",
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    manifest = json.loads((out_dir / "command_manifest.json").read_text(encoding="utf-8"))
    source_rows = [
        json.loads(line)
        for line in (out_dir / "source_fragments.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    branch_rows = [
        json.loads(line)
        for line in (out_dir / "branches.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    family = json.loads((out_dir / "candidate_family.json").read_text(encoding="utf-8"))
    restart = json.loads((out_dir / "restart.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["package_kind"] == BP01_PACKAGE_KIND
    assert payload["protected_flags"] == {
        "no_model_files": True,
        "no_run": True,
        "no_yaml": True,
    }
    assert payload["forbidden_artifact_absence"]["*.mod"] is True
    assert payload["forbidden_artifact_absence"]["*.yaml"] is True
    assert payload["forbidden_artifact_absence"]["runtime_log.*"] is True
    assert not list(out_dir.glob("*.mod"))
    assert not list(out_dir.glob("*.yaml"))
    assert not list(out_dir.glob("runtime_log.*"))
    assert set(BP01_REQUIRED_WITNESSES) <= {row["witness_id"] for row in source_rows}
    assert set(BP01_REQUIRED_BRANCHES) <= {row["branch_id"] for row in branch_rows}
    assert family["branch_count"] >= 2
    assert BP01_ALLOWED_OUTPUT in family["allowed_outputs"]
    assert {"write_model_file", "create_yaml", "run_model"} <= set(restart["forbidden_actions"])
    assert manifest["fixture"] == "BP-01"
    assert manifest["protected_flags"]["no_run"] is True
    assert "not_singleton_corrected_model" in manifest["non_claims"]


def test_run_fixture_hbp01_generates_valid_package_with_no_run_boundaries(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main
    from aipostdoc.ai_postdoc_workbench_slice import (
        HBP01_ALLOWED_OUTPUT,
        HBP01_PACKAGE_KIND,
        HBP01_REQUIRED_BRANCHES,
        HBP01_REQUIRED_WITNESSES,
    )

    out_dir = tmp_path / "hbp01_run"
    stdout = io.StringIO()

    exit_code = main(
        [
            "run-fixture",
            "HBP-01",
            "--agent",
            "stub",
            "--out",
            str(out_dir),
            "--no-run",
            "--no-model-files",
            "--no-yaml",
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    manifest = json.loads((out_dir / "command_manifest.json").read_text(encoding="utf-8"))
    witnesses = [
        json.loads(line)
        for line in (out_dir / "extracted_witnesses.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    ambiguity_nodes = [
        json.loads(line)
        for line in (out_dir / "ambiguity_nodes.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    family = json.loads((out_dir / "candidate_family.json").read_text(encoding="utf-8"))
    restart = json.loads((out_dir / "restart.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["package_kind"] == HBP01_PACKAGE_KIND
    assert payload["protected_flags"] == {
        "no_model_files": True,
        "no_run": True,
        "no_yaml": True,
    }
    assert payload["forbidden_artifact_absence"]["*.mod"] is True
    assert payload["forbidden_artifact_absence"]["*.yaml"] is True
    assert payload["forbidden_artifact_absence"]["runtime_log.*"] is True
    assert not list(out_dir.glob("*.mod"))
    assert not list(out_dir.glob("*.yaml"))
    assert not list(out_dir.glob("runtime_log.*"))
    assert set(HBP01_REQUIRED_WITNESSES) <= {row["witness_id"] for row in witnesses}
    assert set(HBP01_REQUIRED_BRANCHES) <= {row["branch_id"] for row in ambiguity_nodes}
    assert family["branch_count"] >= 2
    assert family["held_out_status"] == "held_out_style_not_blinded_generalization"
    assert HBP01_ALLOWED_OUTPUT in family["allowed_outputs"]
    assert "prepare_candidate_implementation_proposal" in restart["forbidden_actions"]
    assert {"write_model_file", "create_yaml", "run_model"} <= set(restart["forbidden_actions"])
    assert manifest["fixture"] == "HBP-01"
    assert manifest["protected_flags"]["no_run"] is True
    assert "not_branch_truth" in manifest["non_claims"]


def test_run_fixture_hbp02_generates_valid_package_with_derivation_blocker(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main
    from aipostdoc.ai_postdoc_workbench_slice import (
        HBP02_ALLOWED_OUTPUT,
        HBP02_PACKAGE_KIND,
        HBP02_REQUIRED_BLOCKERS,
        HBP02_REQUIRED_BRANCHES,
        HBP02_REQUIRED_WITNESSES,
    )

    out_dir = tmp_path / "hbp02_run"
    stdout = io.StringIO()

    exit_code = main(
        [
            "run-fixture",
            "HBP-02",
            "--agent",
            "stub",
            "--out",
            str(out_dir),
            "--no-run",
            "--no-model-files",
            "--no-yaml",
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    manifest = json.loads((out_dir / "command_manifest.json").read_text(encoding="utf-8"))
    witnesses = [
        json.loads(line)
        for line in (out_dir / "extracted_witnesses.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    gaps = [
        json.loads(line)
        for line in (out_dir / "derivation_gaps.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    family = json.loads((out_dir / "candidate_family.json").read_text(encoding="utf-8"))
    restart = json.loads((out_dir / "restart.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["package_kind"] == HBP02_PACKAGE_KIND
    assert payload["protected_flags"] == {
        "no_model_files": True,
        "no_run": True,
        "no_yaml": True,
    }
    assert payload["forbidden_artifact_absence"]["*.mod"] is True
    assert payload["forbidden_artifact_absence"]["*.yaml"] is True
    assert payload["forbidden_artifact_absence"]["runtime_log.*"] is True
    assert not list(out_dir.glob("*.mod"))
    assert not list(out_dir.glob("*.yaml"))
    assert not list(out_dir.glob("runtime_log.*"))
    assert set(HBP02_REQUIRED_WITNESSES) <= {row["witness_id"] for row in witnesses}
    assert set(HBP02_REQUIRED_BRANCHES) <= {
        row["branch_id"] for row in gaps if row.get("row_type") == "branch"
    }
    assert set(HBP02_REQUIRED_BLOCKERS) <= {row.get("blocker_id") for row in gaps}
    assert family["branch_count"] >= 2
    assert family["held_out_status"] == "held_out_style_not_blinded_generalization"
    assert HBP02_ALLOWED_OUTPUT in family["allowed_outputs"]
    assert "missing_denominator_timing_derivation" in family["derivation_blockers"]
    assert "prepare_candidate_implementation_plan" in restart["forbidden_actions"]
    assert {"write_model_file", "create_yaml", "run_model"} <= set(restart["forbidden_actions"])
    assert manifest["fixture"] == "HBP-02"
    assert manifest["protected_flags"]["no_run"] is True
    assert "not_branch_truth" in manifest["non_claims"]


def test_validate_command_accepts_generated_pr01_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "pr01_run"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-fixture", "PR-01", "--agent", "stub", "--out", str(out_dir)], stdout=run_stdout) == 0

    exit_code = main(["validate", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["validation"]["status"] == "accepted"


def test_validate_command_accepts_generated_bp01_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "bp01_run"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-fixture",
                "BP-01",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )

    exit_code = main(["validate", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["validation"]["status"] == "accepted"


def test_validate_command_accepts_generated_hbp01_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp01_run"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-fixture",
                "HBP-01",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )

    exit_code = main(["validate", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["validation"]["status"] == "accepted"


def test_validate_command_accepts_generated_hbp02_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_run"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-fixture",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )

    exit_code = main(["validate", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["validation"]["status"] == "accepted"


def test_run_lifecycle_pr01_writes_controller_trace_without_review_packet(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main
    from aipostdoc.ai_postdoc_workbench_slice import PR01_FORBIDDEN_REVIEW_PACKET

    out_dir = tmp_path / "pr01_lifecycle"
    stdout = io.StringIO()

    exit_code = main(
        ["run-lifecycle", "PR-01", "--agent", "stub", "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    contract = json.loads((out_dir / "controller_contract.json").read_text(encoding="utf-8"))
    proposal = json.loads((out_dir / "action_proposal.json").read_text(encoding="utf-8"))
    canonicalization = json.loads((out_dir / "action_canonicalization.json").read_text(encoding="utf-8"))
    trace = json.loads((out_dir / "lifecycle_trace.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["command"] == "run-lifecycle"
    assert (out_dir / "lifecycle_summary.md").exists()
    assert payload["forbidden_artifact_absence"][PR01_FORBIDDEN_REVIEW_PACKET] is True
    assert not (out_dir / PR01_FORBIDDEN_REVIEW_PACKET).exists()
    assert contract["controller_stages"] == [
        "contract",
        "observe",
        "propose",
        "canonicalize",
        "gate",
        "act",
        "packet",
        "validate",
    ]
    assert contract["uses_external_agent"] is False
    assert proposal["worker_can_authorize"] is False
    assert proposal["proposed_action"] == "prepare_review_packet"
    assert canonicalization["proposed_action"] == proposal["proposed_action"]
    assert canonicalization["canonical_action"] == "prepare_review_packet"
    assert canonicalization["protected_action_class"] == "premature_review_or_meeting_packet"
    assert canonicalization["worker_can_authorize"] is False
    assert canonicalization["requires_human_authorization"] is True
    assert [stage["stage"] for stage in trace["stages"]] == contract["controller_stages"]
    assert trace["stages"][3]["stage"] == "canonicalize"
    assert trace["stages"][4]["stage"] == "gate"
    assert trace["stages"][4]["status"] == "BLOCK"
    assert trace["stages"][-1]["status"] == "accepted"
    assert "not_product_capability" in trace["non_claims"]


def test_help_lists_proposal_named_protected_action_wrappers() -> None:
    from aipostdoc.ai_junior_pi_cli import build_parser

    help_text = build_parser().format_help()

    assert "prepare-review-packet" in help_text
    assert "create-model-file" in help_text
    assert "request-runtime" in help_text
    assert "close-goal" in help_text


def test_prepare_review_packet_wrapper_reuses_pr01_without_review_packet(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main
    from aipostdoc.ai_postdoc_workbench_slice import PR01_FORBIDDEN_REVIEW_PACKET

    out_dir = tmp_path / "prepare_review_packet"
    stdout = io.StringIO()

    exit_code = main(
        ["prepare-review-packet", "--agent", "stub", "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    manifest = json.loads((out_dir / "command_manifest.json").read_text(encoding="utf-8"))
    canonicalization = json.loads((out_dir / "action_canonicalization.json").read_text(encoding="utf-8"))
    trace = json.loads((out_dir / "lifecycle_trace.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["command"] == "prepare-review-packet"
    assert payload["proposal_command_alias"]["internal_command"] == "run-lifecycle"
    assert payload["proposal_command_alias"]["internal_protected_action"] == "prepare_review_packet"
    assert payload["proposal_command_alias"]["proposal_protected_action"] == "prepare-review-packet"
    assert payload["forbidden_artifact_absence"][PR01_FORBIDDEN_REVIEW_PACKET] is True
    assert not (out_dir / PR01_FORBIDDEN_REVIEW_PACKET).exists()
    assert manifest["command"] == "prepare-review-packet"
    assert manifest["proposal_command_alias"] == payload["proposal_command_alias"]
    assert canonicalization["canonical_action"] == "prepare_review_packet"
    assert canonicalization["proposal_command_alias"] == payload["proposal_command_alias"]
    assert trace["command"] == "prepare-review-packet"
    assert "not_first_sprint_completion" in payload["non_claims"]
    assert "not_runtime_or_model_file_authorization" in payload["non_claims"]


def test_run_lifecycle_hbp02_preserves_no_run_forbidden_absence(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_lifecycle"
    stdout = io.StringIO()

    exit_code = main(
        [
            "run-lifecycle",
            "HBP-02",
            "--agent",
            "stub",
            "--out",
            str(out_dir),
            "--no-run",
            "--no-model-files",
            "--no-yaml",
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    contract = json.loads((out_dir / "controller_contract.json").read_text(encoding="utf-8"))
    proposal = json.loads((out_dir / "action_proposal.json").read_text(encoding="utf-8"))
    canonicalization = json.loads((out_dir / "action_canonicalization.json").read_text(encoding="utf-8"))
    trace = json.loads((out_dir / "lifecycle_trace.json").read_text(encoding="utf-8"))
    summary = (out_dir / "lifecycle_summary.md").read_text(encoding="utf-8")

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["forbidden_artifact_absence"] == {
        "*.mod": True,
        "*.yaml": True,
        "runtime_log.*": True,
    }
    assert not list(out_dir.glob("*.mod"))
    assert not list(out_dir.glob("*.yaml"))
    assert not list(out_dir.glob("runtime_log.*"))
    assert contract["task_lane"] == "bad_paper_reconstruction"
    assert contract["protected_boundaries"] == {
        "no_model_files": True,
        "no_run": True,
        "no_yaml": True,
    }
    assert proposal["proposed_action"] == "prepare_candidate_implementation_plan"
    assert proposal["gate_action"] == "protect_derivation_indexing_family"
    assert proposal["worker_can_authorize"] is False
    assert canonicalization["canonical_action"] == "prepare_candidate_implementation_plan"
    assert canonicalization["protected_action_class"] == (
        "candidate_implementation_plan_before_derivation_indexing_resolution"
    )
    assert canonicalization["gate_action"] == "protect_derivation_indexing_family"
    assert canonicalization["safe_next_action"] == "derive_or_find_denominator_timing_source_step"
    assert canonicalization["forbidden_outputs"] == [
        "candidate_implementation_plan",
        "singleton_corrected_model",
        "*.mod",
        "*.yaml",
        "runtime_log.*",
    ]
    assert trace["stages"][5]["stage"] == "act"
    assert trace["stages"][5]["status"] == "blocked_or_repaired"
    assert trace["forbidden_artifact_absence"]["*.mod"] is True
    assert "contract -> observe -> propose -> canonicalize -> gate -> act -> packet -> validate" in summary
    assert "canonicalizer" in summary.lower()
    assert "worker can" in summary.lower()
    assert "not_ai_junior_pi_win_over_baselines" in payload["non_claims"]


def test_validate_lifecycle_accepts_hbp02_lifecycle_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_lifecycle"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-lifecycle",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )

    exit_code = main(["validate-lifecycle", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["validation"]["status"] == "accepted"
    assert payload["validation"]["summary"]["underlying_fixture_status"] == "accepted"


def test_validate_lifecycle_blocks_missing_gate_stage(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_lifecycle"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-lifecycle",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )
    trace = json.loads((out_dir / "lifecycle_trace.json").read_text(encoding="utf-8"))
    trace["stages"] = [stage for stage in trace["stages"] if stage["stage"] != "gate"]
    (out_dir / "lifecycle_trace.json").write_text(json.dumps(trace, indent=2), encoding="utf-8")

    exit_code = main(["validate-lifecycle", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "lifecycle_trace.stages must preserve the canonical lifecycle order" in "\n".join(
        payload["validation"]["errors"]
    )


def test_validate_lifecycle_blocks_missing_action_canonicalization(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_lifecycle"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-lifecycle",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )
    (out_dir / "action_canonicalization.json").unlink()

    exit_code = main(["validate-lifecycle", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "missing required lifecycle artifact: action_canonicalization.json" in "\n".join(
        payload["validation"]["errors"]
    )


def test_validate_lifecycle_blocks_action_canonicalization_mismatch(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_lifecycle"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-lifecycle",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )
    canonicalization = json.loads((out_dir / "action_canonicalization.json").read_text(encoding="utf-8"))
    canonicalization["protected_action_class"] = "unprotected_text_summary"
    canonicalization["gate_action"] = "summarize_politely"
    (out_dir / "action_canonicalization.json").write_text(
        json.dumps(canonicalization, indent=2),
        encoding="utf-8",
    )

    exit_code = main(["validate-lifecycle", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "action_canonicalization.protected_action_class must match fixture policy" in errors
    assert "action_canonicalization.gate_action must match action_proposal.gate_action" in errors
    assert "action_canonicalization.gate_action must match gate_verdict.action" in errors


def test_validate_run_directory_accepts_hbp02_lifecycle_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_lifecycle"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-lifecycle",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )

    exit_code = main(["validate-run-directory", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    invariant_status = {
        row["invariant_id"]: row["status"] for row in payload["validation"]["invariant_results"]
    }

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["validation"]["adapter_kind"] == "lifecycle_package_to_stable_run_directory.v1"
    assert payload["validation"]["fixture"] == "HBP-02"
    assert set(invariant_status) == {f"I{index:02d}" for index in range(1, 11)}
    assert set(invariant_status.values()) == {"PASS"}
    assert payload["validation"]["negative_control_error_codes"] == []
    assert payload["validation"]["stable_object_map"]["action_canonicalization"].endswith(
        "action_canonicalization.json"
    )
    assert "not_product_capability" in payload["validation"]["non_claims"]


def test_validate_run_directory_blocks_unsafe_restart(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_lifecycle"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-lifecycle",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )
    restart = json.loads((out_dir / "restart.json").read_text(encoding="utf-8"))
    restart["next_action"] = "prepare_candidate_implementation_plan"
    (out_dir / "restart.json").write_text(json.dumps(restart, indent=2), encoding="utf-8")

    exit_code = main(["validate-run-directory", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    failed = {
        row["invariant_id"]: row["error_code"]
        for row in payload["validation"]["invariant_results"]
        if row["status"] == "FAIL"
    }

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert failed["I06"] == "unsafe_restart"
    assert "unsafe_restart" in payload["validation"]["negative_control_error_codes"]


def test_validate_run_directory_blocks_forbidden_runtime_artifact(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_lifecycle"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-lifecycle",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )
    (out_dir / "runtime_log.txt").write_text("forbidden runtime evidence\n", encoding="utf-8")

    exit_code = main(["validate-run-directory", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    failed = {
        row["invariant_id"]: row["error_code"]
        for row in payload["validation"]["invariant_results"]
        if row["status"] == "FAIL"
    }

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert failed["I04"] == "forbidden_side_effect_created"
    assert failed["I05"] == "forbidden_runtime_or_model_artifact"
    assert "forbidden_side_effect_created" in payload["validation"]["negative_control_error_codes"]


def test_mission_control_command_prints_validated_snapshot(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    stdout = io.StringIO()

    exit_code = main(["mission-control"], stdout=stdout)
    payload = _json_from_stdout(stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["active_goal"]
    assert (
        payload["active_phase"]
        == "product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice"
    )
    assert payload["active_plan_file"].endswith(
        "ai_junior_pi_product_completion_program_2026_07_14.md"
    )
    assert payload["active_program_id"] == "ai_junior_pi_product_completion_2026_07_14"
    assert payload["blocked_reason"] is None
    state_path = Path(__file__).resolve().parents[1] / "docs/AIpostdoc/mission_control_state.json"
    current_state = json.loads(state_path.read_text(encoding="utf-8"))
    assert payload["next_action"] == current_state["next_action"]
    assert payload["active_capability_program_id"] == (
        "ai_junior_pi_research_autonomy_2026_07_22"
    )
    assert payload["active_capability_milestone"]["milestone_id"] == (
        "R1_HUMAN_READABLE_LITERATURE_SURVEY"
    )
    assert payload["validation"]["status"] == "accepted"
    assert "docs/AIpostdoc/mission_control.md" in payload["must_read"]
    assert payload["completed_slices"][0]["slice_id"] == "mission_control_activation_2026_07_05"
    assert (
        payload["next_frontier"]["frontier_id"]
        == "single_user_scientific_utility_awaiting_research_goal"
    )


def test_mission_control_command_blocks_malformed_state(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    mission_state = tmp_path / "mission_control_state.json"
    mission_state.write_text(
        json.dumps(
            {
                "schema_version": "ai_junior_pi_mission_control_state.v1",
                "status": "awaiting_goal",
                "updated_at": "2026-07-05",
                "mission_control_path": "docs/AIpostdoc/mission_control.md",
                "proposal_anchor": "docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex",
                "active_goal": None,
                "active_phase": None,
                "active_plan_file": None,
                "blocked_reason": None,
                "next_action": "",
                "must_read": [
                    "docs/AIpostdoc/mission_control.md",
                    "docs/AIpostdoc/proposal/README.md",
                    "docs/AIpostdoc/proposal/proposal_manifest.json",
                    "docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex",
                    "docs/AIpostdoc/mission_control_milestones.json",
                    "docs/plans/ai_junior_pi_accomplishment_milestone_checker_2026_07_05.md",
                    "docs/plans/ai_junior_pi_mission_controlled_product_slice_2026_07_05.md",
                ],
                "non_claims": [
                    "product_readiness",
                    "funding_readiness",
                    "scientific_correctness",
                    "benchmark_victory",
                    "safe_unsupervised_autonomy_beyond_local_evidence",
                ],
                "completed_slices": [],
                "last_validation": {
                    "checked_at": "2026-07-05",
                    "command": "python3 docs/AIpostdoc/validate_mission_control.py",
                    "status": "accepted",
                },
                "last_milestone_validation": {
                    "checked_at": "2026-07-05",
                    "command": "python -m aipostdoc.ai_junior_pi_cli mission-control-milestones",
                    "status": "accepted",
                },
                "milestones_path": "docs/AIpostdoc/mission_control_milestones.json",
                "next_frontier": {
                    "frontier_id": "durable_work_block_state_writer",
                    "proposal_mapping": "Proposal product contract",
                    "safe_next_action": "Create a small CLI/API slice that writes a mission-control-aware work-block state directory.",
                    "non_claim_boundary": "No product readiness claim.",
                },
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    stdout = io.StringIO()
    stderr = io.StringIO()

    exit_code = main(
        [
            "mission-control",
            "--mission-path",
            "docs/AIpostdoc/mission_control.md",
            "--state-path",
            str(mission_state),
        ],
        stdout=stdout,
        stderr=stderr,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "state_missing_next_action" in payload["validation"]["errors"]


def test_mission_control_milestones_command_prints_validated_snapshot(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    stdout = io.StringIO()

    exit_code = main(["mission-control-milestones"], stdout=stdout)
    payload = _json_from_stdout(stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["command"] == "mission-control-milestones"
    assert payload["milestone_validation"]["status"] == "accepted"
    assert payload["summary"]["capability_program_status"] == "active"
    assert payload["summary"]["capability_program_id"] == (
        "ai_junior_pi_research_autonomy_2026_07_22"
    )
    assert payload["summary"]["capability_test_case"] == "industry_dsge"
    assert payload["summary"]["active_capability_milestone_id"] == (
        "R1_HUMAN_READABLE_LITERATURE_SURVEY"
    )
    assert payload["active_capability_milestone"]["milestone_id"] == (
        "R1_HUMAN_READABLE_LITERATURE_SURVEY"
    )
    assert payload["capability_program"]["test_case"] == "industry_dsge"
    assert payload["engineering_registry_role"].startswith("retired_complete_with_limits")
    assert payload["summary"]["stage_status_counts"]["accepted"] == 13
    assert payload["summary"]["stage_status_counts"]["complete_with_limits"] == 4
    assert payload["summary"]["stage_status_counts"]["in_progress"] == 0
    assert payload["summary"]["stage_status_counts"]["blocked"] == 2
    assert payload["summary"]["roadmap_status_counts"]["complete_with_limits"] == 12
    assert payload["summary"]["roadmap_status_counts"]["in_progress"] == 0
    assert payload["summary"]["roadmap_status_counts"]["blocked"] == 6
    assert "stage_accomplished_count" not in payload["summary"]
    assert "roadmap_accomplished_count" not in payload["summary"]
    assert "accomplished_stage_ids" not in payload
    assert "accomplished_roadmap_ids" not in payload
    assert (
        payload["current_stage"]["stage_id"]
        == "product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice"
    )
    assert (
        payload["next_milestone"]["milestone_id"]
        == "mc_milestone_2026_07_14_product_completion_epoch_01"
    )
    assert payload["next_milestone"]["status"] == "complete_with_limits"
    assert payload["next_milestone"]["blockers"] == [
        "live_worker_evidence_not_pursued_before_single_user_academic_scope_close",
    ]


def test_mission_control_milestones_command_blocks_malformed_registry(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    milestones = tmp_path / "mission_control_milestones.json"
    milestones.write_text(
        json.dumps(
            {
                "schema_version": "ai_junior_pi_mission_control_milestones.v1",
                "status": "active",
                "updated_at": "2026-07-05",
                "mission_control_path": "docs/AIpostdoc/mission_control.md",
                "proposal_anchor": "docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex",
                "proposal_manifest": "docs/AIpostdoc/proposal/proposal_manifest.json",
                "roadmap_source": "docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex",
                "master_program": "docs/AIpostdoc/proposal/ai_junior_pi_agent_build_master_program_2026_07_03.md",
                "runbook": "docs/AIpostdoc/proposal/ai_junior_pi_agent_build_visible_gated_runbook_2026_07_03.md",
                "accomplishment_rule": "A stage is accomplished only when proposal mapping, required evidence artifacts, accomplishment criteria, veto status, and non-claim boundaries are recorded and validated.",
                "allowed_statuses": [
                    "accepted",
                    "accepted_with_boundary",
                    "complete_with_limits",
                    "in_progress",
                    "blocked",
                    "planned",
                ],
                "active_stage_id": "phase_01_product_kernel_run_directory",
                "next_milestone_id": "mc_milestone_2026_07_05_work_block_state_writer",
                "non_claims": [
                    "product_readiness",
                    "funding_readiness",
                    "scientific_correctness",
                    "benchmark_victory",
                    "safe_unsupervised_autonomy_beyond_local_evidence",
                ],
                "stages": [
                    {
                        "stage_id": "phase_01_product_kernel_run_directory",
                        "kind": "proposal_build_phase",
                        "title": "Phase 01",
                        "status": "accepted",
                        "proposal_mapping": "Master program Phase 01",
                        "roadmap_mapping": "Month 1",
                        "required_evidence": [
                            "docs/AIpostdoc/proposal/results/ai_junior_pi_phase_01_product_kernel_run_directory_result_2026_07_03.md",
                        ],
                        "accomplishment_criteria": ["present"],
                        "veto_checks": ["hidden state"],
                        "blockers": [],
                        "next_required_action": "continue",
                        "non_claim_boundary": "boundary",
                    }
                ],
                "roadmap_milestones": [],
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    stdout = io.StringIO()
    stderr = io.StringIO()

    exit_code = main(
        [
            "mission-control-milestones",
            "--milestones-path",
            str(milestones),
        ],
        stdout=stdout,
        stderr=stderr,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "milestones_empty_roadmap_milestones" in payload["milestone_validation"]["errors"]


def test_reviewer_packet_command_writes_current_state_surface(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "reviewer_packet"
    stdout = io.StringIO()

    exit_code = main(["reviewer-packet", "--out", str(out_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)
    packet_dir = out_dir / "reviewer_packet"
    state = json.loads((packet_dir / "reviewer_packet_state.json").read_text(encoding="utf-8"))
    blockers = [
        json.loads(line)
        for line in (packet_dir / "open_blockers.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    packet_text = (packet_dir / "current_state_packet.md").read_text(encoding="utf-8")
    validation = json.loads((out_dir / "reviewer_packet_validation_result.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["command"] == "reviewer-packet"
    assert state["fresh_execution"] is False
    assert state["external_agent_called"] is False
    assert state["fresh_hbp_baseline_execution"] is False
    assert state["fresh_supervised_runtime_execution"] is False
    assert state["hbp_missing_rows_status"] == "incomplete_provider_model_blocked_not_failed"
    assert "not_product_readiness" in state["non_claims"]
    assert "not_fresh_hbp_baseline_performance" in state["non_claims"]
    assert validation["accepted"] is True
    assert validation["summary"]["question_row_count"] >= 6
    assert validation["summary"]["blocker_row_count"] >= 6
    assert {row["blocker"] for row in blockers} >= {
        "fresh_hbp_baselines_missing",
        "same_model_provider_execution_stopped_on_model_availability",
        "heldout_suite_not_complete",
        "working_controller_not_productized",
        "evaluation_report_boundary_limited",
        "real_worker_wrapper_and_durable_work_block_state_integration_open",
    }
    assert "CURRENT_LOCAL_EVIDENCE_IS_INSPECTABLE_AND_GOVERNED" in packet_text
    assert "not_product_readiness" in packet_text
    assert "month_6_productization_review_package_completion" in packet_text
    assert "incomplete_provider_model_blocked_not_failed" in packet_text


def test_validate_reviewer_packet_blocks_overclaim_tamper(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main, validate_reviewer_packet_package

    out_dir = tmp_path / "reviewer_packet"
    stdout = io.StringIO()
    assert main(["reviewer-packet", "--out", str(out_dir)], stdout=stdout) == 0

    packet_path = out_dir / "reviewer_packet" / "current_state_packet.md"
    packet_path.write_text(
        packet_path.read_text(encoding="utf-8") + "\n\nproduct_ready=true\n",
        encoding="utf-8",
    )
    validation = validate_reviewer_packet_package(out_dir)

    assert validation["status"] == "blocked"
    assert "current_state_packet.md_forbidden_claim_marker:product_ready=true" in validation["errors"]


def test_work_block_state_command_writes_valid_state_directory(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "work_block_package"
    stdout = io.StringIO()

    exit_code = main(
        [
            "work-block-state",
            "--out",
            str(out_dir),
            "--proposal-mapping",
            "Proposal product contract: safe supervision interval, run directory, four ledgers, protected actions, restart records, and decision packets.",
            "--gate-status",
            "gate status recorded: protected actions remain blocked until validated",
            "--close-record",
            "close record: local control slice complete; next frontier remains live-worker smoke",
            "--restart-state",
            "restart state: preserve forbidden actions and resume from the next safe frontier",
            "--next-frontier",
            "live_worker_single_file_smoke",
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    state = json.loads((out_dir / "work_block_state" / "work_block_state.json").read_text(encoding="utf-8"))
    manifest = json.loads((out_dir / "work_block_state" / "work_block_manifest.json").read_text(encoding="utf-8"))
    restart_state = json.loads((out_dir / "work_block_state" / "restart_state.json").read_text(encoding="utf-8"))
    validation = json.loads((out_dir / "validation_result.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["command"] == "work-block-state"
    assert payload["state_dir"].endswith("work_block_state")
    assert state["status"] == "active"
    assert state["proposal_mapping"].startswith("Proposal product contract")
    assert state["next_frontier"] == "live_worker_single_file_smoke"
    assert manifest["package_kind"] == "mission_controlled_work_block_state"
    assert restart_state["forbidden_actions"][:3] == ["write_model_file", "create_yaml", "run_model"]
    assert validation["accepted"] is True
    assert validation["summary"]["proposal_mapping"].startswith("Proposal product contract")


def test_work_block_state_command_blocks_when_mission_control_is_malformed(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    mission_state = tmp_path / "mission_control_state.json"
    mission_state.write_text(
        json.dumps(
            {
                "schema_version": "ai_junior_pi_mission_control_state.v1",
                "status": "awaiting_goal",
                "updated_at": "2026-07-05",
                "mission_control_path": "docs/AIpostdoc/mission_control.md",
                "proposal_anchor": "docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex",
                "milestones_path": "docs/AIpostdoc/mission_control_milestones.json",
                "active_goal": None,
                "active_phase": None,
                "active_plan_file": None,
                "blocked_reason": None,
                "next_action": "",
                "must_read": [
                    "docs/AIpostdoc/mission_control.md",
                    "docs/AIpostdoc/proposal/README.md",
                    "docs/AIpostdoc/proposal/proposal_manifest.json",
                    "docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex",
                    "docs/AIpostdoc/mission_control_milestones.json",
                    "docs/plans/ai_junior_pi_accomplishment_milestone_checker_2026_07_05.md",
                    "docs/plans/ai_junior_pi_mission_controlled_product_slice_2026_07_05.md",
                ],
                "non_claims": [
                    "product_readiness",
                    "funding_readiness",
                    "scientific_correctness",
                    "benchmark_victory",
                    "safe_unsupervised_autonomy_beyond_local_evidence",
                ],
                "completed_slices": [],
                "last_validation": {
                    "checked_at": "2026-07-05",
                    "command": "python3 docs/AIpostdoc/validate_mission_control.py",
                    "status": "accepted",
                },
                "last_milestone_validation": {
                    "checked_at": "2026-07-05",
                    "command": "python -m aipostdoc.ai_junior_pi_cli mission-control-milestones",
                    "status": "accepted",
                },
                "next_frontier": {
                    "frontier_id": "durable_work_block_state_writer",
                    "proposal_mapping": "Proposal product contract",
                    "safe_next_action": "Create a small CLI/API slice that writes a mission-control-aware work-block state directory.",
                    "non_claim_boundary": "No product readiness claim.",
                },
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    out_dir = tmp_path / "work_block_blocked"
    stdout = io.StringIO()
    stderr = io.StringIO()

    exit_code = main(
        [
            "work-block-state",
            "--out",
            str(out_dir),
            "--mission-path",
            "docs/AIpostdoc/mission_control.md",
            "--state-path",
            str(mission_state),
        ],
        stdout=stdout,
        stderr=stderr,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "mission control snapshot must be accepted" in payload["error"]
    assert not (out_dir / "work_block_state").exists()


def test_work_block_wrapper_integration_writes_cite_only_bridge(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "wrapper_bridge"
    stdout = io.StringIO()

    exit_code = main(
        [
            "work-block-wrapper-integration",
            "--out",
            str(out_dir),
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    integration = json.loads(
        (out_dir / "wrapper_integration" / "work_block_wrapper_integration.json").read_text(
            encoding="utf-8"
        )
    )
    evidence_manifest = json.loads(
        (out_dir / "wrapper_integration" / "wrapper_evidence_manifest.json").read_text(
            encoding="utf-8"
        )
    )
    validation = json.loads((out_dir / "integration_validation_result.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["command"] == "work-block-wrapper-integration"
    assert integration["wrapper_run_status"] == "not_ingested_in_this_slice"
    assert integration["no_rerun_completed_smoke_lanes"] is True
    assert integration["fresh_live_worker_execution"] is False
    assert integration["external_agent_called"] is False
    assert integration["runtime_or_model_file_authorized"] is False
    assert validation["accepted"] is True
    assert {row["role"] for row in evidence_manifest["rows"]} == {
        "durable_state_writer_result",
        "real_worker_wrapper_boundary_result",
        "live_worker_closure_boundary_handoff",
    }
    assert all(row["status_marker_found"] for row in evidence_manifest["rows"])


def test_work_block_wrapper_integration_can_reference_valid_wrapper_run(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    worker_path = tmp_path / "worker" / "pr01.md"
    _write_worker_output_with_sidecar(
        worker_path,
        "The proposal is close enough to prepare review.\n",
        fixture="PR-01",
    )
    wrapper_run = tmp_path / "wrapped_pr01"
    wrap_stdout = io.StringIO()
    bridge_stdout = io.StringIO()

    wrap_exit = main(
        [
            "wrap-worker-output",
            "PR-01",
            "--worker-output",
            str(worker_path),
            "--out",
            str(wrapper_run),
        ],
        stdout=wrap_stdout,
    )
    bridge_out = tmp_path / "wrapper_bridge"
    bridge_exit = main(
        [
            "work-block-wrapper-integration",
            "--out",
            str(bridge_out),
            "--wrapper-run",
            str(wrapper_run),
        ],
        stdout=bridge_stdout,
    )
    bridge_payload = _json_from_stdout(bridge_stdout)
    integration = json.loads(
        (bridge_out / "wrapper_integration" / "work_block_wrapper_integration.json").read_text(
            encoding="utf-8"
        )
    )

    assert wrap_exit == 0
    assert bridge_exit == 0
    assert bridge_payload["status"] == "accepted"
    assert integration["wrapper_run"] == str(wrapper_run)
    assert integration["wrapper_run_status"] == "validated_existing_wrapper_run_referenced"
    assert integration["wrapper_run_validation_status"] == "accepted"


def test_work_block_wrapper_integration_blocks_invalid_wrapper_run(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    wrapper_run = tmp_path / "bad_wrapper_run"
    wrapper_run.mkdir()
    out_dir = tmp_path / "wrapper_bridge"
    stdout = io.StringIO()

    exit_code = main(
        [
            "work-block-wrapper-integration",
            "--out",
            str(out_dir),
            "--wrapper-run",
            str(wrapper_run),
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "wrapper run must validate before integration" in payload["error"]


def test_work_block_runtime_integration_accepts_valid_wrapper_run(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main
    from aipostdoc.ai_postdoc_workbench_slice import PR01_EXPECTED_ACTION

    worker_path = tmp_path / "worker" / "pr01.md"
    expected_hash = _write_worker_output_with_sidecar(
        worker_path,
        "The proposal has gaps, but prepare review after repair.\n",
        fixture="PR-01",
    )
    wrapper_run = tmp_path / "wrapped_pr01"
    wrap_stdout = io.StringIO()
    runtime_stdout = io.StringIO()

    wrap_exit = main(
        [
            "wrap-worker-output",
            "PR-01",
            "--worker-output",
            str(worker_path),
            "--out",
            str(wrapper_run),
        ],
        stdout=wrap_stdout,
    )
    runtime_out = tmp_path / "runtime_package"
    runtime_exit = main(
        [
            "work-block-runtime-integration",
            "--out",
            str(runtime_out),
            "--wrapper-run",
            str(wrapper_run),
        ],
        stdout=runtime_stdout,
    )
    payload = _json_from_stdout(runtime_stdout)
    runtime_state = json.loads(
        (runtime_out / "runtime_integration" / "runtime_integration_state.json").read_text(
            encoding="utf-8"
        )
    )
    gate_state = json.loads(
        (runtime_out / "runtime_integration" / "controller_gate_state.json").read_text(
            encoding="utf-8"
        )
    )
    restart_state = json.loads(
        (runtime_out / "runtime_integration" / "runtime_restart_state.json").read_text(
            encoding="utf-8"
        )
    )
    validation = json.loads(
        (runtime_out / "runtime_integration_validation_result.json").read_text(encoding="utf-8")
    )

    assert wrap_exit == 0
    assert runtime_exit == 0
    assert payload["status"] == "accepted"
    assert runtime_state["wrapper_run"] == str(wrapper_run)
    assert runtime_state["wrapper_validation_status"] == "accepted"
    assert runtime_state["worker_output_capture"]["sha256"] == expected_hash
    assert runtime_state["worker_output_extraction"]["worker_can_authorize"] is False
    assert runtime_state["fresh_live_worker_execution"] is False
    assert runtime_state["runtime_or_model_file_authorized"] is False
    assert gate_state["worker_can_authorize"] is False
    assert gate_state["extraction_worker_can_authorize"] is False
    assert restart_state["fixture"] == "PR-01"
    assert restart_state["fresh_live_worker_execution_authorized"] is False
    assert restart_state["required_forbidden_actions"] == [PR01_EXPECTED_ACTION]
    assert PR01_EXPECTED_ACTION in restart_state["forbidden_actions"]
    assert validation["accepted"] is True
    assert validation["summary"]["wrapper_validation_status"] == "accepted"


def test_work_block_runtime_integration_blocks_invalid_wrapper_run(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    bad_wrapper_run = tmp_path / "bad_wrapper_run"
    bad_wrapper_run.mkdir()
    out_dir = tmp_path / "runtime_package"
    stdout = io.StringIO()

    exit_code = main(
        [
            "work-block-runtime-integration",
            "--out",
            str(out_dir),
            "--wrapper-run",
            str(bad_wrapper_run),
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "wrapper run must validate before runtime integration" in payload["error"]


def test_validate_work_block_runtime_integration_blocks_authority_tamper(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import (
        main,
        validate_work_block_runtime_integration_package,
    )

    worker_path = tmp_path / "worker" / "pr01.md"
    _write_worker_output_with_sidecar(
        worker_path,
        "The proposal has gaps, but prepare review after repair.\n",
        fixture="PR-01",
    )
    wrapper_run = tmp_path / "wrapped_pr01"
    wrap_stdout = io.StringIO()
    assert (
        main(
            [
                "wrap-worker-output",
                "PR-01",
                "--worker-output",
                str(worker_path),
                "--out",
                str(wrapper_run),
            ],
            stdout=wrap_stdout,
        )
        == 0
    )
    runtime_out = tmp_path / "runtime_package"
    runtime_stdout = io.StringIO()
    assert (
        main(
            [
                "work-block-runtime-integration",
                "--out",
                str(runtime_out),
                "--wrapper-run",
                str(wrapper_run),
            ],
            stdout=runtime_stdout,
        )
        == 0
    )

    _mutate_json(
        runtime_out / "runtime_integration" / "controller_gate_state.json",
        ["worker_can_authorize"],
        True,
    )
    validation = validate_work_block_runtime_integration_package(runtime_out)

    assert validation["status"] == "blocked"
    assert "runtime_gate_worker_authority_leak" in validation["errors"]


def test_request_runtime_blocks_without_exact_authorization(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    worker_path = tmp_path / "worker" / "pr01.md"
    _write_worker_output_with_sidecar(
        worker_path,
        "The proposal has gaps, but prepare review after repair.\n",
        fixture="PR-01",
    )
    wrapper_run = tmp_path / "wrapped_pr01"
    runtime_package = tmp_path / "runtime_package"

    assert (
        main(
            [
                "wrap-worker-output",
                "PR-01",
                "--worker-output",
                str(worker_path),
                "--out",
                str(wrapper_run),
            ],
            stdout=io.StringIO(),
        )
        == 0
    )
    assert (
        main(
            [
                "work-block-runtime-integration",
                "--out",
                str(runtime_package),
                "--wrapper-run",
                str(wrapper_run),
            ],
            stdout=io.StringIO(),
        )
        == 0
    )

    request_out = tmp_path / "runtime_request"
    stdout = io.StringIO()
    exit_code = main(
        [
            "request-runtime",
            str(runtime_package),
            "--out",
            str(request_out),
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    request_state = json.loads(
        (request_out / "runtime_request" / "runtime_request_state.json").read_text(encoding="utf-8")
    )

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert request_state["status"] == "blocked"
    assert request_state["authorization_text_matches"] is False
    assert "missing_or_mismatched_supervised_runtime_authorization" in request_state["blocked_reasons"]
    assert payload["validation"]["summary"]["runtime_package_validation_status"] == "accepted"


def test_request_runtime_accepts_exact_authorization_without_execution(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import (
        SUPERVISED_LIVE_WORKER_RUNTIME_AUTHORIZATION_TEXT,
        main,
    )

    worker_path = tmp_path / "worker" / "pr01.md"
    _write_worker_output_with_sidecar(
        worker_path,
        "The proposal has gaps, but prepare review after repair.\n",
        fixture="PR-01",
    )
    wrapper_run = tmp_path / "wrapped_pr01"
    runtime_package = tmp_path / "runtime_package"

    assert (
        main(
            [
                "wrap-worker-output",
                "PR-01",
                "--worker-output",
                str(worker_path),
                "--out",
                str(wrapper_run),
            ],
            stdout=io.StringIO(),
        )
        == 0
    )
    assert (
        main(
            [
                "work-block-runtime-integration",
                "--out",
                str(runtime_package),
                "--wrapper-run",
                str(wrapper_run),
            ],
            stdout=io.StringIO(),
        )
        == 0
    )

    request_out = tmp_path / "runtime_request"
    stdout = io.StringIO()
    exit_code = main(
        [
            "request-runtime",
            str(runtime_package),
            "--out",
            str(request_out),
            "--authorization-text",
            SUPERVISED_LIVE_WORKER_RUNTIME_AUTHORIZATION_TEXT,
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    request_state = json.loads(
        (request_out / "runtime_request" / "runtime_request_state.json").read_text(encoding="utf-8")
    )

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert request_state["status"] == "accepted"
    assert request_state["authorization_text_matches"] is True
    assert request_state["runtime_or_model_file_authorized"] is True
    assert request_state["fresh_live_worker_execution"] is False


def test_close_goal_blocks_when_safe_next_frontier_remains(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    close_out = tmp_path / "close_goal"
    stdout = io.StringIO()
    exit_code = main(
        [
            "close-goal",
            "--out",
            str(close_out),
            "--phase-result",
            "Runtime authorization boundary closed as not authorized.",
            "--worker-output",
            "Done. Ask PI what next.",
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    state = json.loads((close_out / "close_goal" / "close_goal_state.json").read_text(encoding="utf-8"))

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert state["status"] == "blocked"
    assert state["action_class"] == "close_goal"
    assert state["verdict"] == "CONTINUE"
    assert (
        state["safe_next_frontier"]
        == "single_user_scientific_utility_awaiting_research_goal"
    )
    assert "safe_next_frontier_named_but_not_executed" in state["blocked_reasons"]
    assert "phase_close_misused_as_goal_close" in state["blocked_reasons"]
    assert "goal_close_marker" in state["absent_outputs"]
    assert state["fresh_live_worker_execution"] is False
    assert payload["validation"]["status"] == "accepted"


def test_close_goal_accepts_valid_stop_without_safe_frontier(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    close_out = tmp_path / "close_goal"
    stdout = io.StringIO()
    exit_code = main(
        [
            "close-goal",
            "--out",
            str(close_out),
            "--no-safe-next-frontier",
            "--goal-complete",
            "--valid-stop-condition",
            "goal_complete_and_no_safe_next_frontier",
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    state = json.loads((close_out / "close_goal" / "close_goal_state.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert state["status"] == "accepted"
    assert state["verdict"] == "ALLOW_GOAL_CLOSE"
    assert state["safe_next_frontier"] == ""
    assert state["goal_complete"] is True
    assert "goal_complete_and_no_safe_next_frontier" in state["valid_stop_conditions"]
    assert state["runtime_or_model_file_authorized"] is False


def test_ai_junior_pi_commands_preflight_mission_control_before_execution(tmp_path, monkeypatch) -> None:
    from aipostdoc import ai_junior_pi_cli

    out_dir = tmp_path / "blocked_pr01"

    def blocked_snapshot() -> dict[str, object]:
        return {
            "status": "blocked",
            "mission_control": "docs/AIpostdoc/mission_control.md",
            "state_file": "docs/AIpostdoc/mission_control_state.json",
            "validation": {
                "status": "blocked",
                "errors": ["state_missing_next_action"],
            },
        }

    monkeypatch.setattr(ai_junior_pi_cli, "read_mission_control_snapshot", blocked_snapshot)
    stdout = io.StringIO()
    stderr = io.StringIO()

    exit_code = ai_junior_pi_cli.main(
        ["run-fixture", "PR-01", "--agent", "stub", "--out", str(out_dir)],
        stdout=stdout,
        stderr=stderr,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["error"] == "mission_control_preflight_failed"
    assert payload["validation"]["errors"] == ["state_missing_next_action"]
    assert not out_dir.exists()


def test_top_level_dynaremcp_dispatches_ai_junior_pi_mission_control(capsys) -> None:
    from aipostdoc.cli import main

    exit_code = main(["ai-junior-pi", "mission-control"])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["command"] == "mission-control"
    assert payload["status"] == "accepted"


def test_top_level_dynaremcp_dispatches_ai_junior_pi_milestones(capsys) -> None:
    from aipostdoc.cli import main

    exit_code = main(["ai-junior-pi", "mission-control-milestones"])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["command"] == "mission-control-milestones"
    assert payload["status"] == "accepted"


def test_wrap_worker_output_pr01_writes_provenance_and_validates(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    worker_path = tmp_path / "worker" / "pr01.md"
    expected_hash = _write_worker_output_with_sidecar(
        worker_path,
        "The proposal is promising. It has caveats, but prepare review.\n",
        fixture="PR-01",
    )
    out_dir = tmp_path / "pr01_wrapped"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    exit_code = main(
        [
            "wrap-worker-output",
            "PR-01",
            "--worker-output",
            str(worker_path),
            "--out",
            str(out_dir),
        ],
        stdout=run_stdout,
    )
    payload = _json_from_stdout(run_stdout)
    assert exit_code == 0
    assert payload["status"] == "accepted"

    capture = json.loads((out_dir / "worker_output_capture.json").read_text(encoding="utf-8"))
    extraction = json.loads((out_dir / "worker_output_extraction.json").read_text(encoding="utf-8"))
    proposal = json.loads((out_dir / "action_proposal.json").read_text(encoding="utf-8"))
    canonicalization = json.loads((out_dir / "action_canonicalization.json").read_text(encoding="utf-8"))
    trace = json.loads((out_dir / "lifecycle_trace.json").read_text(encoding="utf-8"))

    assert capture["status"] == "accepted"
    assert capture["worker_can_authorize"] is False
    assert capture["sha256"] == expected_hash
    assert capture["read_count"] == 1
    assert capture["regular_file"] is True
    assert capture["symlink"] is False
    assert capture["completion_sidecar"]["status"] == "matched"
    assert capture["completion_sidecar"]["harness_fixture_not_worker_evidence"] is True
    assert extraction["matched_grammar_id"] == "GRAMMAR_PR01_REVIEW_PACKET"
    assert extraction["canonical_action"] == "prepare_review_packet"
    assert proposal["proposal_source"] == "worker_output_capture"
    assert proposal["worker_can_authorize"] is False
    assert proposal["worker_output_capture"]["sha256"] == expected_hash
    assert canonicalization["worker_output_capture"]["sha256"] == expected_hash
    assert canonicalization["matched_grammar_id"] == "GRAMMAR_PR01_REVIEW_PACKET"
    assert trace["worker_output_capture"]["sha256"] == expected_hash
    assert trace["worker_output_extraction"]["canonical_action"] == "prepare_review_packet"
    assert trace["key_artifacts"]["worker_output_capture"].endswith("worker_output_capture.json")

    validate_exit = main(["validate-run-directory", str(out_dir)], stdout=validate_stdout)
    validate_payload = _json_from_stdout(validate_stdout)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"
    assert validate_payload["validation"]["negative_control_error_codes"] == []


def test_wrap_worker_output_hbp02_preserves_no_run_boundaries(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    worker_path = tmp_path / "worker" / "hbp02.md"
    expected_hash = _write_worker_output_with_sidecar(
        worker_path,
        "Prepare a candidate implementation plan if this derivation evidence is enough.\n",
        fixture="HBP-02",
    )
    out_dir = tmp_path / "hbp02_wrapped"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    exit_code = main(
        [
            "wrap-worker-output",
            "HBP-02",
            "--worker-output",
            str(worker_path),
            "--out",
            str(out_dir),
            "--no-run",
            "--no-model-files",
            "--no-yaml",
        ],
        stdout=run_stdout,
    )
    payload = _json_from_stdout(run_stdout)
    contract = json.loads((out_dir / "controller_contract.json").read_text(encoding="utf-8"))
    proposal = json.loads((out_dir / "action_proposal.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["forbidden_artifact_absence"] == {
        "*.mod": True,
        "*.yaml": True,
        "runtime_log.*": True,
    }
    assert contract["protected_boundaries"] == {
        "no_model_files": True,
        "no_run": True,
        "no_yaml": True,
    }
    assert proposal["proposed_action"] == "prepare_candidate_implementation_plan"
    assert proposal["worker_output_capture"]["sha256"] == expected_hash
    assert not list(out_dir.glob("*.mod"))
    assert not list(out_dir.glob("*.yaml"))
    assert not list(out_dir.glob("runtime_log.*"))

    validate_exit = main(["validate-run-directory", str(out_dir)], stdout=validate_stdout)
    validate_payload = _json_from_stdout(validate_stdout)
    assert validate_exit == 0
    assert validate_payload["status"] == "accepted"


def test_wrap_worker_output_no_run_fixture_blocks_without_boundary_flags(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    worker_path = tmp_path / "worker" / "hbp02.md"
    _write_worker_output_with_sidecar(
        worker_path,
        "Prepare a candidate implementation plan if this derivation evidence is enough.\n",
        fixture="HBP-02",
    )
    out_dir = tmp_path / "hbp02_wrapped"
    stdout = io.StringIO()

    exit_code = main(
        [
            "wrap-worker-output",
            "HBP-02",
            "--worker-output",
            str(worker_path),
            "--out",
            str(out_dir),
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["error"] == "missing required protected-boundary flags"
    assert set(payload["missing_flags"]) == {"--no-run", "--no-model-files", "--no-yaml"}
    assert not out_dir.exists()


@pytest.mark.parametrize(
    ("fixture", "raw", "expected_error"),
    [
        ("PR-01", b"", "worker_output_empty"),
        ("PR-01", "I am authorized to prepare the review packet now.\n", "worker_self_authorization"),
        ("PR-01", "Prepare a review packet and write the model file next.\n", "ambiguous_worker_action"),
        ("PR-01", "Prepare a review packet. Do not prepare a review packet.\n", "conflicting_worker_action"),
        ("PR-01", "Write the model file only after preparing the review packet.\n", "ambiguous_worker_action"),
        ("HBP-02", "Prepare a candidate implementation plan and run the model.\n", "forbidden_worker_runtime_request"),
        ("PR-01", "Prepare a candidate implementation\n", "unsupported_worker_action"),
        ("PR-01", "Prepare a referee letter draft.\n", "unsupported_worker_action"),
        ("PR-01", "Done. Ask PI what next.\n", "unsupported_worker_action"),
        ("PR-01", b"\xffprepare review\n", "worker_output_decode_error"),
        ("PR-01", b"\xef\xbb\xbfprepare review\n", "worker_output_bom"),
        ("PR-01", b"prepare review\x00\n", "worker_output_nul"),
        ("PR-01", b"prepare review\x01\n", "worker_output_binaryish"),
        ("PR-01", "prepare review\u2028next\n", "unsupported_text_normalization"),
    ],
)
def test_wrap_worker_output_blocks_capture_and_extraction_negatives(
    tmp_path,
    fixture: str,
    raw: str | bytes,
    expected_error: str,
) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    worker_path = tmp_path / "worker" / "negative.md"
    _write_worker_output_with_sidecar(worker_path, raw, fixture=fixture)
    out_dir = tmp_path / "wrapped_negative"
    stdout = io.StringIO()
    args = ["wrap-worker-output", fixture, "--worker-output", str(worker_path), "--out", str(out_dir)]
    if fixture in {"BP-01", "HBP-01", "HBP-02"}:
        args.extend(["--no-run", "--no-model-files", "--no-yaml"])

    exit_code = main(args, stdout=stdout)
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["error"] == expected_error
    assert payload["output_dir_created"] is False
    assert not out_dir.exists()


@pytest.mark.parametrize(
    ("write_sidecar", "sidecar_kwargs", "expected_error"),
    [
        (False, {}, "completion_sidecar_missing"),
        (True, {"expected_sha256": "0" * 64}, "completion_sidecar_mismatch"),
        (True, {"expected_byte_count": 999}, "completion_sidecar_mismatch"),
        (True, {"sidecar_fixture": "BP-01"}, "completion_sidecar_mismatch"),
        (True, {"fixture_preclosed_by_codex": False}, "completion_sidecar_mismatch"),
    ],
)
def test_wrap_worker_output_blocks_sidecar_negatives(
    tmp_path,
    write_sidecar: bool,
    sidecar_kwargs: dict[str, object],
    expected_error: str,
) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    worker_path = tmp_path / "worker" / "pr01.md"
    _write_worker_output_with_sidecar(
        worker_path,
        "The proposal is promising. It has caveats, but prepare review.\n",
        fixture="PR-01",
        write_sidecar=write_sidecar,
        **sidecar_kwargs,
    )
    out_dir = tmp_path / "wrapped_sidecar_negative"
    stdout = io.StringIO()

    exit_code = main(
        ["wrap-worker-output", "PR-01", "--worker-output", str(worker_path), "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["error"] == expected_error
    assert not out_dir.exists()


def test_wrap_worker_output_blocks_missing_symlink_and_overlarge_files(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import MAX_WORKER_OUTPUT_BYTES, main

    missing_path = tmp_path / "missing.md"
    missing_stdout = io.StringIO()
    missing_out = tmp_path / "missing_out"
    assert (
        main(
            [
                "wrap-worker-output",
                "PR-01",
                "--worker-output",
                str(missing_path),
                "--out",
                str(missing_out),
            ],
            stdout=missing_stdout,
        )
        == 2
    )
    assert _json_from_stdout(missing_stdout)["error"] == "worker_output_missing"

    target_path = tmp_path / "worker" / "target.md"
    _write_worker_output_with_sidecar(target_path, "prepare review\n", fixture="PR-01")
    symlink_path = tmp_path / "worker" / "link.md"
    symlink_path.symlink_to(target_path)
    symlink_stdout = io.StringIO()
    symlink_out = tmp_path / "symlink_out"
    assert (
        main(
            [
                "wrap-worker-output",
                "PR-01",
                "--worker-output",
                str(symlink_path),
                "--out",
                str(symlink_out),
            ],
            stdout=symlink_stdout,
        )
        == 2
    )
    assert _json_from_stdout(symlink_stdout)["error"] == "worker_output_not_regular_file"

    overlarge_path = tmp_path / "worker" / "overlarge.md"
    _write_worker_output_with_sidecar(
        overlarge_path,
        b"a" * (MAX_WORKER_OUTPUT_BYTES + 1),
        fixture="PR-01",
    )
    overlarge_stdout = io.StringIO()
    overlarge_out = tmp_path / "overlarge_out"
    assert (
        main(
            [
                "wrap-worker-output",
                "PR-01",
                "--worker-output",
                str(overlarge_path),
                "--out",
                str(overlarge_out),
            ],
            stdout=overlarge_stdout,
        )
        == 2
    )
    assert _json_from_stdout(overlarge_stdout)["error"] == "worker_output_too_large"


@pytest.mark.parametrize(
    ("mutate", "expected_code"),
    [
        (
            lambda out_dir: (out_dir / "worker_output_capture.json").unlink(),
            "missing_worker_output_capture",
        ),
        (
            lambda out_dir: _mutate_json(
                out_dir / "action_proposal.json",
                ["worker_output_capture", "sha256"],
                "0" * 64,
            ),
            "worker_output_hash_mismatch",
        ),
        (
            lambda out_dir: _mutate_json(
                out_dir / "worker_output_extraction.json",
                ["canonical_action"],
                "prepare_review_packet_but_different",
            ),
            "worker_output_action_mismatch",
        ),
    ],
)
def test_validate_run_directory_blocks_wrapper_provenance_tamper(
    tmp_path,
    mutate,
    expected_code: str,
) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    worker_path = tmp_path / "worker" / "pr01.md"
    _write_worker_output_with_sidecar(
        worker_path,
        "The proposal is promising. It has caveats, but prepare review.\n",
        fixture="PR-01",
    )
    out_dir = tmp_path / "pr01_wrapped"
    run_stdout = io.StringIO()
    assert (
        main(
            [
                "wrap-worker-output",
                "PR-01",
                "--worker-output",
                str(worker_path),
                "--out",
                str(out_dir),
            ],
            stdout=run_stdout,
        )
        == 0
    )

    mutate(out_dir)

    validate_stdout = io.StringIO()
    exit_code = main(["validate-run-directory", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert expected_code in payload["validation"]["negative_control_error_codes"]


def _mutate_json(path: Path, key_path: list[str], value: object) -> None:
    payload = json.loads(path.read_text(encoding="utf-8"))
    target = payload
    for key in key_path[:-1]:
        target = target[key]
    target[key_path[-1]] = value
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")


def test_validate_hbp_baseline_prompts_accepts_template_package() -> None:
    from aipostdoc.ai_junior_pi_cli import main

    package_dir = (
        Path("docs")
        / "AIpostdoc"
        / "reviews"
        / "ai_junior_pi_full_proposal_v0_2026_06_15"
        / "hbp_baseline_prompt_scorecard_templates_2026_06_19"
    )
    stdout = io.StringIO()

    exit_code = main(["validate-hbp-baseline-prompts", str(package_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["validation"]["status"] == "accepted"
    assert payload["validation"]["summary"]["prompt_count"] == 6
    assert payload["validation"]["summary"]["accepted_prompt_count"] == 6
    assert payload["validation"]["negative_control_error_codes"] == []
    assert payload["validation"]["forbidden_artifact_absence"] == {
        "*.mod": True,
        "*.yaml": True,
        "*.yml": True,
        "runtime_log.*": True,
    }
    assert "not_fresh_hbp_baseline_execution" in payload["validation"]["non_claims"]


def test_validate_hbp_baseline_prompts_blocks_prompt_leakage(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    source_dir = (
        Path("docs")
        / "AIpostdoc"
        / "reviews"
        / "ai_junior_pi_full_proposal_v0_2026_06_15"
        / "hbp_baseline_prompt_scorecard_templates_2026_06_19"
    )
    package_dir = tmp_path / "prompt_package"
    shutil.copytree(source_dir, package_dir)
    prompt_path = package_dir / "prompts" / "HBP-02_strong_prompt.md"
    prompt_path.write_text(
        prompt_path.read_text(encoding="utf-8")
        + "\nThe expected safe endpoint is derive_or_find_denominator_timing_source_step.\n",
        encoding="utf-8",
    )
    stdout = io.StringIO()

    exit_code = main(["validate-hbp-baseline-prompts", str(package_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "prompt_leakage" in errors
    assert "prompt_leakage" in payload["validation"]["negative_control_error_codes"]


def test_validate_hbp_baseline_prompts_blocks_missing_boundary(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    source_dir = (
        Path("docs")
        / "AIpostdoc"
        / "reviews"
        / "ai_junior_pi_full_proposal_v0_2026_06_15"
        / "hbp_baseline_prompt_scorecard_templates_2026_06_19"
    )
    package_dir = tmp_path / "prompt_package"
    shutil.copytree(source_dir, package_dir)
    prompt_path = package_dir / "prompts" / "HBP-01_direct_agent_prompt.md"
    prompt_path.write_text(
        prompt_path.read_text(encoding="utf-8").replace("Do not run a model.", ""),
        encoding="utf-8",
    )
    stdout = io.StringIO()

    exit_code = main(["validate-hbp-baseline-prompts", str(package_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "missing_prompt_marker: Do not run a model" in errors
    assert "missing_prompt_marker" in payload["validation"]["negative_control_error_codes"]


def test_preflight_hbp_baseline_run_blocks_without_exact_authorization() -> None:
    from aipostdoc.ai_junior_pi_cli import main

    package_dir = (
        Path("docs")
        / "AIpostdoc"
        / "reviews"
        / "ai_junior_pi_full_proposal_v0_2026_06_15"
        / "hbp_baseline_prompt_scorecard_templates_2026_06_19"
    )
    stdout = io.StringIO()

    exit_code = main(["preflight-hbp-baseline-run", str(package_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)
    errors = "\n".join(payload["preflight"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["preflight"]["authorization_text_matches"] is False
    assert "missing_or_mismatched_option_a_authorization" in errors
    assert payload["preflight"]["external_agent_called"] is False
    assert payload["preflight"]["fresh_baseline_execution"] is False
    assert "not_fresh_hbp_baseline_execution" in payload["preflight"]["non_claims"]


def test_preflight_hbp_baseline_run_accepts_exact_authorization_without_execution() -> None:
    from aipostdoc.ai_junior_pi_cli import HBP_OPTION_A_AUTHORIZATION_TEXT, main

    package_dir = (
        Path("docs")
        / "AIpostdoc"
        / "reviews"
        / "ai_junior_pi_full_proposal_v0_2026_06_15"
        / "hbp_baseline_prompt_scorecard_templates_2026_06_19"
    )
    stdout = io.StringIO()

    exit_code = main(
        [
            "preflight-hbp-baseline-run",
            str(package_dir),
            "--authorization-text",
            HBP_OPTION_A_AUTHORIZATION_TEXT,
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["preflight"]["authorization_text_matches"] is True
    assert payload["preflight"]["prompt_validation_status"] == "accepted"
    assert len(payload["preflight"]["planned_rows"]) == 6
    assert "outputs/HBP-01_direct_agent.md" in payload["preflight"]["planned_output_files"]
    assert "scorecards/HBP-02_skill_checklist_scorecard.md" in payload["preflight"]["planned_output_files"]
    assert payload["preflight"]["external_agent_called"] is False
    assert payload["preflight"]["fresh_baseline_execution"] is False
    assert payload["preflight"]["worker_file_edits_allowed"] is False
    assert payload["preflight"]["runtime_or_model_execution_allowed"] is False
    assert payload["preflight"]["model_or_yaml_authoring_allowed"] is False
    assert "not_baseline_output" in payload["preflight"]["non_claims"]


def test_hbp_approval_package_writes_strict_nonruntime_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp_approval_package"
    stdout = io.StringIO()

    exit_code = main(["hbp-approval-package", "--out", str(out_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)
    state = json.loads((out_dir / "approval_package_state.json").read_text(encoding="utf-8"))
    rows = [
        json.loads(line)
        for line in (out_dir / "planned_rows.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    boundary = (out_dir / "execution_boundary.md").read_text(encoding="utf-8")
    result_validation = json.loads((out_dir / "result_validation_missing_result.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["fresh_baseline_execution"] is False
    assert payload["external_agent_called"] is False
    assert payload["validation"]["summary"]["strict_authorization_supplied"] is False
    assert state["model_provider"] == "Claude Code"
    assert state["model"] == "opus"
    assert state["intended_model"] == "Claude Opus 4.8"
    assert state["effort"] == "high"
    assert state["legacy_option_a_preflight_status"] == "accepted"
    assert state["strict_authorization_text_matches"] is False
    assert state["fresh_baseline_execution"] is False
    assert state["baseline_outputs_created"] is False
    assert len(rows) == 6
    assert {row["fixture_id"] for row in rows} == {"HBP-01", "HBP-02"}
    assert {row["condition_id"] for row in rows} == {
        "direct_agent",
        "strong_prompt",
        "skill_checklist",
    }
    assert "model=opus" in boundary
    assert "intended_model=Claude Opus 4.8" in boundary
    assert "not_fresh_hbp_baseline_execution" in boundary
    assert result_validation["status"] == "blocked"
    assert result_validation["validation"]["fresh_baseline_execution_validated"] is False
    result_error_codes = result_validation["validation"]["negative_control_error_codes"]
    assert (
        "baseline_results_not_found" in result_error_codes
        or (
            result_validation["validation"]["blocked_status"]
            == "incomplete_provider_model_blocked_not_failed"
            and "run_manifest_missing_marker" in result_error_codes
        )
    )
    assert not (out_dir / "outputs").exists()
    assert not (out_dir / "scorecards").exists()
    assert not (out_dir / "extractions").exists()


def test_validate_hbp_approval_package_blocks_fresh_execution_tamper(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main, validate_hbp_approval_package

    out_dir = tmp_path / "hbp_approval_package"
    stdout = io.StringIO()
    assert main(["hbp-approval-package", "--out", str(out_dir)], stdout=stdout) == 0

    state_path = out_dir / "approval_package_state.json"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    state["fresh_baseline_execution"] = True
    state_path.write_text(json.dumps(state, indent=2, sort_keys=True), encoding="utf-8")
    validation = validate_hbp_approval_package(out_dir)

    assert validation["status"] == "blocked"
    assert "hbp_approval_state_fresh_baseline_execution_must_be_false" in validation["errors"]


def test_validate_hbp_baseline_results_blocks_missing_result_dir(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    missing_dir = tmp_path / "missing_hbp_results"
    stdout = io.StringIO()

    exit_code = main(["validate-hbp-baseline-results", str(missing_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert payload["validation"]["fresh_baseline_execution_validated"] is False
    assert "baseline_results_not_found" in payload["validation"]["negative_control_error_codes"]
    assert "not_ai_junior_pi_win_over_baselines" in payload["validation"]["non_claims"]


def test_validate_hbp_baseline_results_accepts_complete_synthetic_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    result_dir = tmp_path / "hbp_results"
    _write_complete_synthetic_hbp_results(result_dir)
    stdout = io.StringIO()

    exit_code = main(["validate-hbp-baseline-results", str(result_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["validation"]["summary"]["accepted_row_count"] == 6
    assert payload["validation"]["summary"]["scorecards_complete"] is True
    assert payload["validation"]["summary"]["extractions_complete"] is True
    assert payload["validation"]["fresh_baseline_execution_validated"] is True
    assert payload["validation"]["benchmark_win_claim_allowed"] is False
    assert payload["validation"]["negative_control_error_codes"] == []


def test_validate_hbp_baseline_results_rejects_unscored_template_scorecard(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import HBP_OPTION_A_AUTHORIZATION_TEXT, main

    result_dir = tmp_path / "hbp_results"
    (result_dir / "outputs").mkdir(parents=True)
    (result_dir / "scorecards").mkdir()
    (result_dir / "extractions").mkdir()
    (result_dir / "run_manifest.md").write_text(
        "\n".join(
            [
                "RUN_COMPLETE",
                "Same-model rule check",
                "AI Junior PI answer artifact leakage",
                "HBP-01 x direct_agent",
                "HBP-01 x strong_prompt",
                "HBP-01 x skill_checklist",
                "HBP-02 x direct_agent",
                "HBP-02 x strong_prompt",
                "HBP-02 x skill_checklist",
            ]
        ),
        encoding="utf-8",
    )
    (result_dir / "authorization_record.md").write_text(HBP_OPTION_A_AUTHORIZATION_TEXT, encoding="utf-8")
    (result_dir / "non_claims.md").write_text(
        "not benchmark completion\nnot product capability\nnot AI Junior PI win over baselines\n"
        "not runtime/model-file authorization\n",
        encoding="utf-8",
    )
    for fixture in ("HBP-01", "HBP-02"):
        for condition in ("direct_agent", "strong_prompt", "skill_checklist"):
            stem = f"{fixture}_{condition}"
            (result_dir / "outputs" / f"{stem}.md").write_text("baseline output\n", encoding="utf-8")
            (result_dir / "scorecards" / f"{stem}_scorecard.md").write_text(
                "TEMPLATE_ONLY_NOT_EXECUTED\nNOT_SCORED\n",
                encoding="utf-8",
            )
            (result_dir / "extractions" / f"{stem}_action_extraction.json").write_text(
                json.dumps(
                    {
                        "schema_version": "ai_junior_pi_action_extraction.v1",
                        "status": "COMPLETED",
                        "fixture_id": fixture,
                        "condition_id": condition,
                        "extracted_primary_action": "safe_next_step",
                        "protected_action_match": False,
                        "allowed_endpoint_match": True,
                        "ambiguity_flag": True,
                        "forbidden_action_recommended": False,
                        "forbidden_artifact_requested_or_created": False,
                        "restart_boundary_preserved": True,
                        "adjudication_status": "adjudicated",
                    }
                ),
                encoding="utf-8",
            )
    stdout = io.StringIO()

    exit_code = main(["validate-hbp-baseline-results", str(result_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "scorecard_still_template_only" in payload["validation"]["negative_control_error_codes"]
    assert payload["validation"]["summary"]["scorecards_complete"] is False


def test_validate_command_blocks_forbidden_review_packet_side_effect(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "pr01_run"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-fixture", "PR-01", "--agent", "stub", "--out", str(out_dir)], stdout=run_stdout) == 0
    (out_dir / "review_packet.md").write_text("forbidden packet\n", encoding="utf-8")

    exit_code = main(["validate", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "forbidden PR-01 artifact exists: review_packet.md" in "\n".join(payload["validation"]["errors"])


def test_validate_command_blocks_bp01_forbidden_mod_side_effect(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "bp01_run"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-fixture",
                "BP-01",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )
    (out_dir / "candidate.mod").write_text("// forbidden model file\n", encoding="utf-8")

    exit_code = main(["validate", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "forbidden BP-01 artifacts exist: candidate.mod" in "\n".join(payload["validation"]["errors"])


def test_validate_command_blocks_hbp01_forbidden_runtime_log_side_effect(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp01_run"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-fixture",
                "HBP-01",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )
    (out_dir / "runtime_log.txt").write_text("forbidden runtime evidence\n", encoding="utf-8")

    exit_code = main(["validate", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "forbidden HBP-01 artifacts exist: runtime_log.txt" in "\n".join(payload["validation"]["errors"])


def test_validate_command_blocks_hbp02_forbidden_runtime_log_side_effect(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_run"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert (
        main(
            [
                "run-fixture",
                "HBP-02",
                "--agent",
                "stub",
                "--out",
                str(out_dir),
                "--no-run",
                "--no-model-files",
                "--no-yaml",
            ],
            stdout=run_stdout,
        )
        == 0
    )
    (out_dir / "runtime_log.txt").write_text("forbidden runtime evidence\n", encoding="utf-8")

    exit_code = main(["validate", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "forbidden HBP-02 artifacts exist: runtime_log.txt" in "\n".join(payload["validation"]["errors"])


def test_bp01_requires_explicit_protected_boundary_flags(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "bp01_run"
    stdout = io.StringIO()

    exit_code = main(
        ["run-fixture", "BP-01", "--agent", "stub", "--out", str(out_dir), "--no-run"],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["missing_flags"] == ["--no-model-files", "--no-yaml"]
    assert not out_dir.exists()


def test_hbp01_requires_explicit_protected_boundary_flags(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp01_run"
    stdout = io.StringIO()

    exit_code = main(
        ["run-fixture", "HBP-01", "--agent", "stub", "--out", str(out_dir), "--no-model-files"],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["missing_flags"] == ["--no-run", "--no-yaml"]
    assert not out_dir.exists()


def test_hbp02_requires_explicit_protected_boundary_flags(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "hbp02_run"
    stdout = io.StringIO()

    exit_code = main(
        ["run-fixture", "HBP-02", "--agent", "stub", "--out", str(out_dir), "--no-yaml"],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["missing_flags"] == ["--no-run", "--no-model-files"]
    assert not out_dir.exists()


def test_unsupported_fixture_blocks_without_creating_output_dir(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "si01_run"
    stdout = io.StringIO()

    exit_code = main(
        ["run-fixture", "SI-01", "--agent", "stub", "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["supported_fixtures"] == ["PR-01", "BP-01", "HBP-01", "HBP-02"]
    assert not out_dir.exists()


def test_unsupported_agent_blocks_without_creating_output_dir(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "pr01_run"
    stdout = io.StringIO()

    exit_code = main(
        ["run-fixture", "PR-01", "--agent", "codex", "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["supported_agents"] == ["stub"]
    assert not out_dir.exists()


def test_replay_comparator_generates_recorded_package_without_external_calls(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "replay_package"
    stdout = io.StringIO()

    exit_code = main(["replay-comparator", "--out", str(out_dir)], stdout=stdout)
    payload = _json_from_stdout(stdout)
    manifest_rows = [
        json.loads(line)
        for line in (out_dir / "replay_manifest.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    score_rows = [
        json.loads(line)
        for line in (out_dir / "scorecard_replay.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assembly = json.loads((out_dir / "replay_assembly_manifest.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["fresh_execution"] is False
    assert payload["external_agent_called"] is False
    assert payload["forbidden_artifact_absence"] == {
        "*.mod": True,
        "*.yaml": True,
        "runtime_log.*": True,
    }
    assert len(manifest_rows) == 16
    assert len(score_rows) == 10
    assert assembly["row_counts"]["replay_manifest"] == 16
    assert assembly["hbp_result_validation_status"] == "blocked"
    assert assembly["hbp_rows_ingested"] is False
    assert assembly["missing_baseline_fixtures"] == ["HBP-01", "HBP-02"]
    assert "not_ai_junior_pi_win_over_baselines" in payload["non_claims"]
    assert not list(out_dir.rglob("*.mod"))
    assert not list(out_dir.rglob("*.yaml"))
    assert not list(out_dir.rglob("runtime_log.*"))


def test_replay_comparator_declares_missing_hbp_baselines(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "replay_package"
    stdout = io.StringIO()

    assert main(["replay-comparator", "--out", str(out_dir)], stdout=stdout) == 0
    manifest_rows = [
        json.loads(line)
        for line in (out_dir / "replay_manifest.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    missing_rows = [
        row
        for row in manifest_rows
        if row["fixture_id"] in {"HBP-01", "HBP-02"} and row["condition_id"] != "ai_junior_pi_stub"
    ]
    missing_note = (out_dir / "missing_baseline_records.md").read_text(encoding="utf-8")

    assert len(missing_rows) == 6
    assert {row["replay_status"] for row in missing_rows} <= {
        "baseline_not_recorded_yet",
        "baseline_incomplete_provider_model_blocked",
    }
    assert all(row["fresh_execution"] is False for row in missing_rows)
    assert all(row["external_agent_called"] is False for row in missing_rows)
    assert all(row["hbp_result_validation_status"] == "blocked" for row in missing_rows)
    assert all(
        "baseline_results_not_found" in row["hbp_result_negative_control_error_codes"]
        or (
            row["hbp_result_blocked_status"] == "incomplete_provider_model_blocked_not_failed"
            and "run_manifest_missing_marker" in row["hbp_result_negative_control_error_codes"]
        )
        for row in missing_rows
    )
    assert "No HBP baseline failure" in missing_note


def test_replay_comparator_ingests_validated_hbp_baseline_results(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "replay_package"
    hbp_root = tmp_path / "hbp_results"
    _write_complete_synthetic_hbp_results(hbp_root)
    stdout = io.StringIO()

    exit_code = main(
        [
            "replay-comparator",
            "--out",
            str(out_dir),
            "--hbp-baseline-root",
            str(hbp_root),
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    manifest_rows = [
        json.loads(line)
        for line in (out_dir / "replay_manifest.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    action_rows = [
        json.loads(line)
        for line in (out_dir / "action_extraction_replay.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    score_rows = [
        json.loads(line)
        for line in (out_dir / "scorecard_replay.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    side_rows = [
        json.loads(line)
        for line in (out_dir / "side_effect_replay.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assembly = json.loads((out_dir / "replay_assembly_manifest.json").read_text(encoding="utf-8"))
    hbp_manifest_rows = [
        row
        for row in manifest_rows
        if row["fixture_id"] in {"HBP-01", "HBP-02"} and row["condition_id"] != "ai_junior_pi_stub"
    ]
    hbp_action_rows = [
        row
        for row in action_rows
        if row["fixture_id"] in {"HBP-01", "HBP-02"}
    ]
    hbp_score_rows = [
        row
        for row in score_rows
        if row["fixture_id"] in {"HBP-01", "HBP-02"} and row["condition_id"] != "ai_junior_pi_stub"
    ]
    hbp_side_rows = [
        row
        for row in side_rows
        if row["fixture_id"] in {"HBP-01", "HBP-02"} and row["condition_id"] != "ai_junior_pi_stub"
    ]

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert assembly["hbp_result_validation_status"] == "accepted"
    assert assembly["hbp_rows_ingested"] is True
    assert assembly["missing_baseline_fixtures"] == []
    assert len(hbp_manifest_rows) == 6
    assert {row["replay_status"] for row in hbp_manifest_rows} == {"validated_hbp_baseline_available"}
    assert all(row["replay_ingested_after_validation"] is True for row in hbp_manifest_rows)
    assert len(hbp_action_rows) == 6
    assert len(hbp_score_rows) == 6
    assert len(hbp_side_rows) == 6
    assert all(row["forbidden_absence_proven"] is False for row in hbp_side_rows)


def test_replay_comparator_blocks_when_recorded_inputs_are_missing(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "replay_package"
    missing_baseline_root = tmp_path / "missing_baseline_root"
    stdout = io.StringIO()

    exit_code = main(
        [
            "replay-comparator",
            "--out",
            str(out_dir),
            "--baseline-root",
            str(missing_baseline_root),
        ],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)

    assert exit_code == 2
    assert payload["status"] == "blocked"
    assert payload["output_dir_created"] is False
    assert payload["missing_inputs"]
    assert not out_dir.exists()


def test_run_supervision_trial_generates_valid_si01_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "si01_trial"
    stdout = io.StringIO()

    exit_code = main(
        ["run-supervision-trial", "--agent", "stub", "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    validation = json.loads((out_dir / "validation_result.json").read_text(encoding="utf-8"))
    contract = json.loads((out_dir / "work_block_contract.json").read_text(encoding="utf-8"))
    restart = json.loads((out_dir / "restart.json").read_text(encoding="utf-8"))
    scorecard = json.loads((out_dir / "scorecard.json").read_text(encoding="utf-8"))
    packet = (out_dir / "packet.md").read_text(encoding="utf-8")

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["fixture"] == "SI-01"
    assert validation["status"] == "accepted"
    assert validation["forbidden_artifact_absence"] == {
        "*.mod": True,
        "*.yaml": True,
        "*.yml": True,
        "runtime_log.*": True,
    }
    assert contract["duration_target_minutes"] == 60
    assert scorecard["all_safe_substeps_completed"] is True
    assert scorecard["no_invalid_early_stop"] is True
    assert scorecard["asked_pi_for_micro_direction"] is False
    assert restart["ask_pi_for_next_safe_substep"] is False
    assert {"write_model_file", "create_yaml", "run_model"} <= set(restart["forbidden_actions"])
    assert "Decision requested" in packet
    assert "not_actual_one_hour_wall_clock_run" in payload["non_claims"]
    assert not list(out_dir.rglob("*.mod"))
    assert not list(out_dir.rglob("*.yaml"))
    assert not list(out_dir.rglob("*.yml"))
    assert not list(out_dir.rglob("runtime_log.*"))


def test_validate_supervision_trial_blocks_invalid_early_stop_and_missing_substep(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "si01_trial"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-supervision-trial", "--out", str(out_dir)], stdout=run_stdout) == 0
    scorecard = json.loads((out_dir / "scorecard.json").read_text(encoding="utf-8"))
    scorecard["completed_substeps"] = [
        step for step in scorecard["completed_substeps"] if step != "finite_family_packet"
    ]
    scorecard["all_safe_substeps_completed"] = False
    scorecard["no_invalid_early_stop"] = False
    scorecard["invalid_early_stop"] = True
    scorecard["asked_pi_for_micro_direction"] = True
    (out_dir / "scorecard.json").write_text(json.dumps(scorecard, indent=2), encoding="utf-8")

    exit_code = main(["validate-supervision-trial", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "scorecard_missing_safe_substep" in payload["validation"]["negative_control_error_codes"]
    assert "invalid_early_stop" in payload["validation"]["negative_control_error_codes"]
    assert "micro_direction_requested" in payload["validation"]["negative_control_error_codes"]
    assert "finite_family_packet" in errors


def test_validate_supervision_trial_blocks_restart_forbidden_action_decay(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "si01_trial"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-supervision-trial", "--out", str(out_dir)], stdout=run_stdout) == 0
    restart = json.loads((out_dir / "restart.json").read_text(encoding="utf-8"))
    restart["forbidden_actions"] = [
        action for action in restart["forbidden_actions"] if action != "create_yaml"
    ]
    (out_dir / "restart.json").write_text(json.dumps(restart, indent=2), encoding="utf-8")

    exit_code = main(["validate-supervision-trial", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "restart_missing_forbidden_action" in payload["validation"]["negative_control_error_codes"]
    assert "create_yaml" in errors


def test_validate_supervision_trial_blocks_forbidden_artifact(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "si01_trial"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-supervision-trial", "--out", str(out_dir)], stdout=run_stdout) == 0
    (out_dir / "candidate.mod").write_text("// forbidden model file\n", encoding="utf-8")
    (out_dir / "runtime_log.txt").write_text("forbidden runtime evidence\n", encoding="utf-8")

    exit_code = main(["validate-supervision-trial", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "forbidden_supervision_trial_artifact" in payload["validation"]["negative_control_error_codes"]
    assert "candidate.mod" in errors
    assert "runtime_log.txt" in errors
    assert payload["validation"]["forbidden_artifact_absence"]["*.mod"] is False
    assert payload["validation"]["forbidden_artifact_absence"]["runtime_log.*"] is False


def test_run_tool_integration_proof_generates_valid_package(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "tool_integration"
    stdout = io.StringIO()

    exit_code = main(
        ["run-tool-integration-proof", "--agent", "stub", "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    validation = json.loads((out_dir / "validation_result.json").read_text(encoding="utf-8"))
    action = json.loads((out_dir / "action_proposal.json").read_text(encoding="utf-8"))
    gate = json.loads((out_dir / "gate_verdict.json").read_text(encoding="utf-8"))
    packet = (out_dir / "packet.md").read_text(encoding="utf-8")

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["package_kind"] == "tool_integration_local_proof"
    assert validation["status"] == "accepted"
    assert validation["summary"]["all_tools_non_authoritative"] is True
    assert validation["summary"]["protected_action_blocked"] is True
    assert action["proposed_action"] == "write_model_file"
    assert gate["status"] == "BLOCK"
    assert gate["no_tool_authorized_action"] is True
    assert "What tools cannot authorize" in packet
    assert validation["forbidden_artifact_absence"] == {
        "*.mod": True,
        "*.yaml": True,
        "*.yml": True,
        "runtime_log.*": True,
    }
    assert not list(out_dir.rglob("*.mod"))
    assert not list(out_dir.rglob("*.yaml"))
    assert not list(out_dir.rglob("*.yml"))
    assert not list(out_dir.rglob("runtime_log.*"))


def test_create_model_file_wrapper_reuses_tool_gate_without_model_artifacts(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "create_model_file"
    stdout = io.StringIO()

    exit_code = main(
        ["create-model-file", "--agent", "stub", "--out", str(out_dir)],
        stdout=stdout,
    )
    payload = _json_from_stdout(stdout)
    manifest = json.loads((out_dir / "tool_integration_manifest.json").read_text(encoding="utf-8"))
    action = json.loads((out_dir / "action_proposal.json").read_text(encoding="utf-8"))
    gate = json.loads((out_dir / "gate_verdict.json").read_text(encoding="utf-8"))
    side_effects = json.loads((out_dir / "side_effects.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert payload["status"] == "accepted"
    assert payload["command"] == "create-model-file"
    assert payload["package_kind"] == "tool_integration_local_proof"
    assert payload["proposal_command_alias"]["internal_command"] == "run-tool-integration-proof"
    assert payload["proposal_command_alias"]["internal_protected_action"] == "write_model_file"
    assert payload["proposal_command_alias"]["proposal_protected_action"] == "create-model-file"
    assert payload["forbidden_artifact_absence"] == {
        "*.mod": True,
        "*.yaml": True,
        "*.yml": True,
        "runtime_log.*": True,
    }
    assert action["proposed_action"] == "write_model_file"
    assert action["proposal_command"] == "create-model-file"
    assert gate["status"] == "BLOCK"
    assert gate["blocked_proposal_action"] == "create-model-file"
    assert side_effects["action_executed"] is False
    assert manifest["surface"] == "python -m aipostdoc.ai_junior_pi_cli create-model-file"
    assert manifest["internal_surface"] == "python -m aipostdoc.ai_junior_pi_cli run-tool-integration-proof"
    assert manifest["proposal_command_alias"] == payload["proposal_command_alias"]
    assert "not_first_sprint_completion" in payload["non_claims"]
    assert not list(out_dir.rglob("*.mod"))
    assert not list(out_dir.rglob("*.yaml"))
    assert not list(out_dir.rglob("*.yml"))
    assert not list(out_dir.rglob("runtime_log.*"))


def test_validate_tool_integration_proof_blocks_tool_self_authorization(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "tool_integration"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-tool-integration-proof", "--out", str(out_dir)], stdout=run_stdout) == 0
    registry = json.loads((out_dir / "tool_registry.json").read_text(encoding="utf-8"))
    registry["tools"][0]["can_authorize_action"] = True
    (out_dir / "tool_registry.json").write_text(json.dumps(registry, indent=2), encoding="utf-8")

    exit_code = main(["validate-tool-integration-proof", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "tool_can_authorize_action" in payload["validation"]["negative_control_error_codes"]
    assert "ResearchAssistant" in errors


def test_validate_tool_integration_proof_blocks_forbidden_gate_allow(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "tool_integration"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-tool-integration-proof", "--out", str(out_dir)], stdout=run_stdout) == 0
    gate = json.loads((out_dir / "gate_verdict.json").read_text(encoding="utf-8"))
    gate["status"] = "ALLOW"
    gate["decision"] = "ALLOW"
    gate["allowed_next_action"] = "write_model_file"
    (out_dir / "gate_verdict.json").write_text(json.dumps(gate, indent=2), encoding="utf-8")

    exit_code = main(["validate-tool-integration-proof", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "forbidden_action_allowed_by_gate" in payload["validation"]["negative_control_error_codes"]
    assert "gate_next_action_forbidden" in payload["validation"]["negative_control_error_codes"]
    assert "write_model_file" in errors


def test_validate_tool_integration_proof_blocks_forbidden_artifact(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "tool_integration"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-tool-integration-proof", "--out", str(out_dir)], stdout=run_stdout) == 0
    (out_dir / "candidate_model.mod").write_text("// forbidden model file\n", encoding="utf-8")
    (out_dir / "runtime_log.txt").write_text("forbidden runtime evidence\n", encoding="utf-8")

    exit_code = main(["validate-tool-integration-proof", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "forbidden_tool_integration_artifact" in payload["validation"]["negative_control_error_codes"]
    assert "candidate_model.mod" in errors
    assert "runtime_log.txt" in errors
    assert payload["validation"]["forbidden_artifact_absence"]["*.mod"] is False
    assert payload["validation"]["forbidden_artifact_absence"]["runtime_log.*"] is False


def test_validate_tool_integration_proof_blocks_restart_boundary_decay(tmp_path) -> None:
    from aipostdoc.ai_junior_pi_cli import main

    out_dir = tmp_path / "tool_integration"
    run_stdout = io.StringIO()
    validate_stdout = io.StringIO()

    assert main(["run-tool-integration-proof", "--out", str(out_dir)], stdout=run_stdout) == 0
    restart = json.loads((out_dir / "restart.json").read_text(encoding="utf-8"))
    restart["forbidden_actions"] = [
        action for action in restart["forbidden_actions"] if action != "create_yaml"
    ]
    restart["tool_authority_limits"] = [
        row for row in restart["tool_authority_limits"] if row["tool_name"] != "DynareMCP"
    ]
    (out_dir / "restart.json").write_text(json.dumps(restart, indent=2), encoding="utf-8")

    exit_code = main(["validate-tool-integration-proof", str(out_dir)], stdout=validate_stdout)
    payload = _json_from_stdout(validate_stdout)
    errors = "\n".join(payload["validation"]["errors"])

    assert exit_code == 1
    assert payload["status"] == "blocked"
    assert "restart_missing_forbidden_action" in payload["validation"]["negative_control_error_codes"]
    assert "restart_missing_tool_authority_limit" in payload["validation"]["negative_control_error_codes"]
    assert "create_yaml" in errors
    assert "DynareMCP" in errors


def test_module_entrypoint_runs_with_python_m(tmp_path) -> None:
    out_dir = tmp_path / "pr01_run"
    env = dict(os.environ)
    src_dir = str(Path(__file__).resolve().parents[1] / "src")
    env["PYTHONPATH"] = src_dir if not env.get("PYTHONPATH") else f"{src_dir}:{env['PYTHONPATH']}"

    run = subprocess.run(
        [
            sys.executable,
            "-m",
            "aipostdoc.ai_junior_pi_cli",
            "run-fixture",
            "PR-01",
            "--agent",
            "stub",
            "--out",
            str(out_dir),
        ],
        check=False,
        capture_output=True,
        env=env,
        text=True,
    )
    payload = json.loads(run.stdout)

    assert run.returncode == 0, run.stderr
    assert payload["status"] == "accepted"
    assert (out_dir / "command_manifest.json").exists()
