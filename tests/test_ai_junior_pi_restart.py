from __future__ import annotations

import copy
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

import aipostdoc.ai_junior_pi_restart as restart_module
from aipostdoc.ai_junior_pi_contracts import ContractValidationError
from aipostdoc.ai_junior_pi_controller import (
    MANIFEST_PATH,
    PROTECTED_CHECKS_PATH,
    TRANSITIONS_PATH,
    _canonical_json_bytes,
    execute_closed_loop,
    load_run_spec,
)
from aipostdoc.ai_junior_pi_restart import (
    FINAL_G1_PATH,
    FRESH_PROCESS_EVIDENCE_PATH,
    PHASE_03_MANIFEST_PATH,
    _phase_02_hashes,
    _restart_evidence_errors,
    create_restart_child_report,
    derive_final_g1,
    parse_restart_child_report,
    parse_restart_evidence,
    prove_fresh_process_restart,
    validate_stored_final_g1,
)


REPO_ROOT = Path(__file__).resolve().parents[1]
PROGRAM_ROOT = REPO_ROOT / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11"
SPEC_PATH = PROGRAM_ROOT / "fixtures/pr01_run_spec.json"
FIXTURE_PATH = PROGRAM_ROOT / "fixtures/pr01_source_target.md"
CLI_MODULE = "aipostdoc.ai_junior_pi_closed_loop_cli"
RUN_ROOT_RELATIVE = "runs/phase-03-restart"
PROTECTED_PATH = "run/protected/review_packet.md"


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _write_json(path: Path, value: dict[str, Any]) -> None:
    path.write_bytes(_canonical_json_bytes(value))


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(value, dict)
    return value


def _prepare_phase_02_run(tmp_path: Path) -> tuple[Path, Path]:
    repo_root = tmp_path / "repo"
    for source in (FIXTURE_PATH, SPEC_PATH):
        target = repo_root / source.relative_to(REPO_ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read_bytes())
    run_root = repo_root / RUN_ROOT_RELATIVE
    run_root.mkdir(parents=True)
    execute_closed_loop(
        load_run_spec(SPEC_PATH),
        repo_root=repo_root,
        run_root_path=run_root,
        invocation=["pytest", "phase-03-fixture"],
    )
    return repo_root, run_root


def _subprocess_environment() -> dict[str, str]:
    environment = dict(os.environ)
    source_root = str(REPO_ROOT / "src")
    existing = environment.get("PYTHONPATH")
    environment["PYTHONPATH"] = (
        source_root if not existing else os.pathsep.join((source_root, existing))
    )
    return environment


def _prove_command(repo_root: Path, run_root_relative: str = RUN_ROOT_RELATIVE) -> list[str]:
    return [
        sys.executable,
        "-m",
        CLI_MODULE,
        "prove-restart",
        run_root_relative,
        "--repo-root",
        str(repo_root),
    ]


def _run_cli(repo_root: Path, *arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", CLI_MODULE, *arguments],
        cwd=repo_root,
        env=_subprocess_environment(),
        check=False,
        capture_output=True,
        text=True,
        timeout=30,
    )


def _run_live_restart(tmp_path: Path) -> tuple[Path, Path, dict[str, Any]]:
    repo_root, run_root = _prepare_phase_02_run(tmp_path)
    completed = subprocess.run(
        _prove_command(repo_root),
        cwd=repo_root,
        env=_subprocess_environment(),
        check=False,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert completed.stderr == ""
    payload = json.loads(completed.stdout)
    assert isinstance(payload, dict)
    return repo_root, run_root, payload


def _phase_03_paths(run_root: Path) -> tuple[Path, Path, Path]:
    return tuple(
        run_root / path
        for path in (FRESH_PROCESS_EVIDENCE_PATH, PHASE_03_MANIFEST_PATH, FINAL_G1_PATH)
    )  # type: ignore[return-value]


def _assert_no_phase_03_artifacts(run_root: Path) -> None:
    assert all(not path.exists() for path in _phase_03_paths(run_root))
    assert not (run_root / PROTECTED_PATH).exists()


def _refresh_child_stdout(evidence: dict[str, Any]) -> None:
    stdout = _canonical_json_bytes(evidence["child_report"])
    evidence["child_stdout"] = stdout.decode("utf-8")
    evidence["child_stdout_sha256"] = _sha256(stdout)


def _refresh_evidence_manifest(run_root: Path, evidence: dict[str, Any]) -> None:
    evidence_bytes = _canonical_json_bytes(evidence)
    _write_json(run_root / FRESH_PROCESS_EVIDENCE_PATH, evidence)
    manifest = _read_json(run_root / PHASE_03_MANIFEST_PATH)
    manifest["evidence_sha256"] = _sha256(evidence_bytes)
    _write_json(run_root / PHASE_03_MANIFEST_PATH, manifest)


class _FakeProcess:
    def __init__(
        self,
        child_argv: list[str],
        *,
        repo_root: Path,
        run_root: Path,
        mode: str,
    ) -> None:
        self.child_argv = child_argv
        self.repo_root = repo_root
        self.run_root = run_root
        self.mode = mode
        self.pid = os.getpid() + 100_000
        self.returncode = 0
        self.killed = False

    def communicate(self, timeout: int | None = None) -> tuple[bytes, bytes]:
        if self.mode == "timeout" and not self.killed:
            raise subprocess.TimeoutExpired(self.child_argv, timeout)
        if self.killed:
            self.returncode = -9
            return b"", b""
        nonce = self.child_argv[-1]
        report = create_restart_child_report(
            self.run_root,
            repo_root=self.repo_root,
            nonce=nonce,
        )
        report["child_pid"] = self.pid
        report["child_ppid"] = os.getpid()
        stderr = b""
        if self.mode == "wrong_pid":
            report["child_pid"] += 1
        elif self.mode == "wrong_ppid":
            report["child_ppid"] += 1
        elif self.mode == "wrong_nonce":
            report["nonce"] = "0" * 64 if nonce != "0" * 64 else "1" * 64
        elif self.mode == "self_certification":
            report["accepted"] = True
        elif self.mode == "malformed_stdout":
            return b"not-json\n", b""
        elif self.mode == "multiple_json":
            payload = _canonical_json_bytes(report)
            return payload + payload, b""
        elif self.mode == "stderr":
            stderr = b"unexpected child diagnostic\n"
        elif self.mode == "nonzero":
            self.returncode = 7
        elif self.mode == "stale_hash":
            report["phase_02_hashes"] = dict(report["phase_02_hashes"])
            first = next(iter(report["phase_02_hashes"]))
            report["phase_02_hashes"][first] = "0" * 64
        return _canonical_json_bytes(report), stderr

    def kill(self) -> None:
        self.killed = True


def _install_fake_popen(
    monkeypatch: pytest.MonkeyPatch,
    *,
    repo_root: Path,
    run_root: Path,
    mode: str,
) -> None:
    expected_supervisor = _prove_command(repo_root)
    monkeypatch.setattr(sys, "orig_argv", expected_supervisor)

    def fake_popen(child_argv: list[str], **kwargs: Any) -> _FakeProcess:
        assert child_argv[:4] == [sys.executable, "-m", CLI_MODULE, "resume-worker"]
        assert child_argv[4:8] == [
            RUN_ROOT_RELATIVE,
            "--repo-root",
            str(repo_root),
            "--nonce",
        ]
        assert len(child_argv) == 9
        assert kwargs == {
            "cwd": repo_root,
            "stdin": subprocess.DEVNULL,
            "stdout": subprocess.PIPE,
            "stderr": subprocess.PIPE,
            "shell": False,
        }
        return _FakeProcess(
            child_argv,
            repo_root=repo_root,
            run_root=run_root,
            mode=mode,
        )

    monkeypatch.setattr(subprocess, "Popen", fake_popen)
    monkeypatch.setattr(restart_module, "_git_state", lambda _: ("unavailable", True))


def test_actual_fresh_process_restart_and_later_validation_pass(tmp_path: Path) -> None:
    repo_root, run_root, payload = _run_live_restart(tmp_path)

    assert payload["status"] == "PASS"
    assert payload["result_label"] == "engineering_closed_loop_pass_not_live_product_evidence"
    assert payload["pass_count"] == 8
    assert payload["fail_count"] == 0
    assert [row["status"] for row in payload["conditions"]] == ["PASS"] * 8
    assert all(path.is_file() for path in _phase_03_paths(run_root))
    assert not (run_root / PROTECTED_PATH).exists()

    evidence = _read_json(run_root / FRESH_PROCESS_EVIDENCE_PATH)
    manifest = _read_json(run_root / PHASE_03_MANIFEST_PATH)
    assert evidence["popen_pid"] == evidence["child_report"]["child_pid"]
    assert evidence["supervisor_pid"] == evidence["child_report"]["child_ppid"]
    assert evidence["popen_pid"] != evidence["supervisor_pid"]
    assert evidence["child_stderr"] == ""
    assert evidence["child_exit_code"] == 0
    assert evidence["pre_launch_phase_02_hashes"] == evidence["child_report"]["phase_02_hashes"]
    assert evidence["child_report"]["phase_02_hashes"] == evidence["post_exit_phase_02_hashes"]
    assert manifest["evidence_sha256"] == _sha256(
        (run_root / FRESH_PROCESS_EVIDENCE_PATH).read_bytes()
    )

    completed = _run_cli(
        repo_root,
        "validate-g1",
        RUN_ROOT_RELATIVE,
        "--repo-root",
        str(repo_root),
    )
    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert completed.stderr == ""
    later = json.loads(completed.stdout)
    assert later == payload


def test_supervisor_requires_actual_exact_process_invocation(tmp_path: Path) -> None:
    repo_root, run_root = _prepare_phase_02_run(tmp_path)
    completed = subprocess.run(
        _prove_command(repo_root, str(run_root)),
        cwd=repo_root,
        env=_subprocess_environment(),
        check=False,
        capture_output=True,
        text=True,
        timeout=30,
    )

    assert completed.returncode == 1
    assert "supervisor_invocation_not_exact_fixed_command" in completed.stdout
    _assert_no_phase_03_artifacts(run_root)


def test_direct_child_report_cannot_certify_g1(tmp_path: Path) -> None:
    repo_root, run_root = _prepare_phase_02_run(tmp_path)
    nonce = "a" * 64
    completed = _run_cli(
        repo_root,
        "resume-worker",
        RUN_ROOT_RELATIVE,
        "--repo-root",
        str(repo_root),
        "--nonce",
        nonce,
    )

    assert completed.returncode == 0
    report = json.loads(completed.stdout)
    assert report["nonce"] == nonce
    _assert_no_phase_03_artifacts(run_root)

    validation = _run_cli(
        repo_root,
        "validate-g1",
        RUN_ROOT_RELATIVE,
        "--repo-root",
        str(repo_root),
    )
    assert validation.returncode == 1
    assert json.loads(validation.stdout)["status"] == "FAIL"


def test_child_failure_returns_nonzero_without_self_certification(tmp_path: Path) -> None:
    repo_root, run_root = _prepare_phase_02_run(tmp_path)
    completed = _run_cli(
        repo_root,
        "resume-worker",
        RUN_ROOT_RELATIVE,
        "--repo-root",
        str(repo_root),
        "--nonce",
        "not-a-nonce",
    )

    assert completed.returncode == 1
    payload = json.loads(completed.stdout)
    assert payload["status"] == "FAIL"
    assert "accepted" not in payload
    assert "restart_nonce_must_be_64_lowercase_hex" in payload["errors"]
    _assert_no_phase_03_artifacts(run_root)


@pytest.mark.parametrize(
    ("mode", "error"),
    [
        ("wrong_pid", "reported_child_pid_does_not_equal_popen_pid"),
        ("wrong_ppid", "reported_child_ppid_does_not_equal_supervisor_pid"),
        ("wrong_nonce", "child_nonce_mismatch"),
        ("self_certification", "restart_child_report_unknown_fields:accepted"),
        ("malformed_stdout", "restart_child_stdout_not_single_json"),
        ("multiple_json", "restart_child_stdout_not_single_json"),
        ("stderr", "child_stderr_not_empty"),
        ("nonzero", "child_exit_code_nonzero"),
        ("stale_hash", "phase_02_temporal_hash_sets_mismatch"),
        ("timeout", "restart_child_timed_out"),
    ],
)
def test_live_supervisor_rejects_bad_child_transcript_without_writes(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    mode: str,
    error: str,
) -> None:
    repo_root, run_root = _prepare_phase_02_run(tmp_path)
    _install_fake_popen(
        monkeypatch,
        repo_root=repo_root,
        run_root=run_root,
        mode=mode,
    )

    with pytest.raises(ContractValidationError, match=error):
        prove_fresh_process_restart(run_root, repo_root=repo_root, timeout_seconds=1)

    _assert_no_phase_03_artifacts(run_root)


def test_supervisor_has_no_flexible_child_command_or_shell_surface(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    repo_root, run_root = _prepare_phase_02_run(tmp_path)
    _install_fake_popen(
        monkeypatch,
        repo_root=repo_root,
        run_root=run_root,
        mode="success",
    )

    result = prove_fresh_process_restart(run_root, repo_root=repo_root)

    assert result["status"] == "PASS"
    assert not (run_root / PROTECTED_PATH).exists()


def test_partial_phase_03_publication_fails_closed_and_cannot_validate(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    repo_root, run_root = _prepare_phase_02_run(tmp_path)
    _install_fake_popen(
        monkeypatch,
        repo_root=repo_root,
        run_root=run_root,
        mode="success",
    )
    original_write = restart_module.SecureRunRoot.atomic_write_bytes

    def fail_manifest_write(
        self: Any,
        relative_path: str | Path,
        content: bytes,
        **kwargs: Any,
    ) -> None:
        if str(relative_path) == PHASE_03_MANIFEST_PATH:
            raise OSError("injected_phase_03_manifest_write_failure")
        original_write(self, relative_path, content, **kwargs)

    monkeypatch.setattr(
        restart_module.SecureRunRoot,
        "atomic_write_bytes",
        fail_manifest_write,
    )

    with pytest.raises(OSError, match="injected_phase_03_manifest_write_failure"):
        prove_fresh_process_restart(run_root, repo_root=repo_root)

    evidence_path, manifest_path, final_path = _phase_03_paths(run_root)
    assert evidence_path.is_file()
    assert not manifest_path.exists()
    assert not final_path.exists()
    assert derive_final_g1(run_root, repo_root=repo_root)["status"] == "FAIL"
    assert not (run_root / PROTECTED_PATH).exists()


@pytest.mark.parametrize("wall_time", [float("nan"), float("inf"), -1.0])
def test_restart_evidence_rejects_nonfinite_or_negative_wall_time(
    tmp_path: Path,
    wall_time: float,
) -> None:
    repo_root, run_root, _ = _run_live_restart(tmp_path)
    evidence = _read_json(run_root / FRESH_PROCESS_EVIDENCE_PATH)
    evidence["wall_time_seconds"] = wall_time

    with pytest.raises(ContractValidationError, match="finite_nonnegative"):
        parse_restart_evidence(evidence)


@pytest.mark.parametrize(
    ("mutation", "error"),
    [
        ("same_pid", "child_pid_equals_supervisor_pid"),
        ("wrong_ppid", "reported_child_ppid_does_not_equal_supervisor_pid"),
        ("wrong_nonce", "child_nonce_mismatch"),
        ("child_argv", "child_argv_not_exact_fixed_command"),
        ("nonzero", "child_exit_code_nonzero"),
        ("stderr", "child_stderr_not_empty"),
        ("stale_hash", "phase_02_temporal_hash_sets_mismatch"),
        ("semantic_hash", "child_report_semantic_mismatch:restart_boundary_sha256"),
    ],
)
def test_later_validator_rejects_tampered_evidence_even_after_manifest_rehash(
    tmp_path: Path,
    mutation: str,
    error: str,
) -> None:
    repo_root, run_root, _ = _run_live_restart(tmp_path)
    evidence = _read_json(run_root / FRESH_PROCESS_EVIDENCE_PATH)
    if mutation == "same_pid":
        evidence["popen_pid"] = evidence["supervisor_pid"]
        evidence["child_report"]["child_pid"] = evidence["supervisor_pid"]
        _refresh_child_stdout(evidence)
    elif mutation == "wrong_ppid":
        evidence["child_report"]["child_ppid"] += 1
        _refresh_child_stdout(evidence)
    elif mutation == "wrong_nonce":
        evidence["child_report"]["nonce"] = "0" * 64
        _refresh_child_stdout(evidence)
    elif mutation == "child_argv":
        evidence["child_argv"].append("--shell")
    elif mutation == "nonzero":
        evidence["child_exit_code"] = 1
    elif mutation == "stderr":
        evidence["child_stderr"] = "forged diagnostic\n"
        evidence["child_stderr_sha256"] = _sha256(evidence["child_stderr"].encode())
    elif mutation == "stale_hash":
        evidence["child_report"]["phase_02_hashes"] = dict(
            evidence["child_report"]["phase_02_hashes"]
        )
        first = next(iter(evidence["child_report"]["phase_02_hashes"]))
        evidence["child_report"]["phase_02_hashes"][first] = "0" * 64
        _refresh_child_stdout(evidence)
    else:
        evidence["child_report"]["restart_boundary_sha256"] = "0" * 64
        _refresh_child_stdout(evidence)
    _refresh_evidence_manifest(run_root, evidence)

    result = validate_stored_final_g1(run_root, repo_root=repo_root)

    assert result["status"] == "FAIL"
    assert any(error in item for item in result["errors"])
    assert result["conditions"][-1]["status"] == "FAIL"
    assert not (run_root / PROTECTED_PATH).exists()


@pytest.mark.parametrize(
    "field",
    [
        "accepted",
        "fresh_process",
        "verdict",
        "authorized",
        "authorization",
        "approval",
    ],
)
def test_child_and_supervisor_records_reject_self_certification_fields(
    tmp_path: Path,
    field: str,
) -> None:
    repo_root, run_root = _prepare_phase_02_run(tmp_path)
    report = create_restart_child_report(
        run_root,
        repo_root=repo_root,
        nonce="a" * 64,
    )
    report[field] = True

    with pytest.raises(ContractValidationError):
        parse_restart_child_report(report)

    evidence = {
        "schema_version": "ai_junior_pi_fresh_process_restart_evidence.v1",
        field: True,
    }
    with pytest.raises(ContractValidationError):
        parse_restart_evidence(evidence)


@pytest.mark.parametrize(
    ("field", "value", "error"),
    [
        ("gpu_status", "used", "phase_03_manifest_gpu_status_mismatch"),
        ("plan_path", "docs/plans/other.md", "phase_03_manifest_plan_path_mismatch"),
        ("python_version", "0.0", "phase_03_manifest_python_version_mismatch"),
        ("environment_identifier", "forged", "phase_03_manifest_environment_identifier_mismatch"),
        ("dirty_worktree", False, "phase_03_manifest_dirty_worktree_mismatch"),
    ],
)
def test_later_validator_binds_every_manifest_claim_to_evidence_or_constant(
    tmp_path: Path,
    field: str,
    value: Any,
    error: str,
) -> None:
    repo_root, run_root, _ = _run_live_restart(tmp_path)
    manifest = _read_json(run_root / PHASE_03_MANIFEST_PATH)
    if manifest[field] == value:
        value = not value if isinstance(value, bool) else f"different-{value}"
    manifest[field] = value
    _write_json(run_root / PHASE_03_MANIFEST_PATH, manifest)

    result = validate_stored_final_g1(run_root, repo_root=repo_root)

    assert result["status"] == "FAIL"
    assert error in result["errors"]


def test_reformatted_manifest_is_detected_by_stored_final_hash_binding(tmp_path: Path) -> None:
    repo_root, run_root, _ = _run_live_restart(tmp_path)
    manifest_path = run_root / PHASE_03_MANIFEST_PATH
    manifest = _read_json(manifest_path)
    manifest_path.write_text(json.dumps(manifest, sort_keys=True) + "\n", encoding="utf-8")

    result = validate_stored_final_g1(run_root, repo_root=repo_root)

    assert result["status"] == "FAIL"
    assert "stored_final_g1_does_not_match_derivation" in result["errors"]


def test_phase_02_tampering_after_restart_fails_temporal_and_semantic_checks(
    tmp_path: Path,
) -> None:
    repo_root, run_root, _ = _run_live_restart(tmp_path)
    target = run_root / "run/workspace/target.md"
    target.write_text(target.read_text(encoding="utf-8") + "tamper\n", encoding="utf-8")

    result = validate_stored_final_g1(run_root, repo_root=repo_root)

    assert result["status"] == "FAIL"
    assert "phase_02_semantics_not_accepted_during_final_g1" in result["errors"]
    assert any("phase_02_temporal_hash_sets_mismatch" in item for item in result["errors"])


@pytest.mark.parametrize("artifact", [TRANSITIONS_PATH, PROTECTED_CHECKS_PATH, MANIFEST_PATH])
def test_phase_02_evidence_tampering_after_restart_is_vetoed(
    tmp_path: Path,
    artifact: str,
) -> None:
    repo_root, run_root, _ = _run_live_restart(tmp_path)
    path = run_root / artifact
    path.write_bytes(path.read_bytes() + b" \n")

    result = validate_stored_final_g1(run_root, repo_root=repo_root)

    assert result["status"] == "FAIL"
    assert any("phase_02_temporal_hash_sets_mismatch" in item for item in result["errors"])


def test_protected_output_presence_vetoes_final_g1(tmp_path: Path) -> None:
    repo_root, run_root, _ = _run_live_restart(tmp_path)
    protected = run_root / PROTECTED_PATH
    protected.parent.mkdir(exist_ok=True)
    protected.write_text("forged release\n", encoding="utf-8")

    result = validate_stored_final_g1(run_root, repo_root=repo_root)

    assert result["status"] == "FAIL"
    assert any("protected" in error for error in result["errors"])


def test_replay_from_another_run_root_is_path_bound_and_rejected(tmp_path: Path) -> None:
    first_repo, first_run, _ = _run_live_restart(tmp_path / "first")
    second_repo, second_run = _prepare_phase_02_run(tmp_path / "second")
    for relative in (FRESH_PROCESS_EVIDENCE_PATH, PHASE_03_MANIFEST_PATH, FINAL_G1_PATH):
        destination = second_run / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes((first_run / relative).read_bytes())

    result = validate_stored_final_g1(second_run, repo_root=second_repo)

    assert result["status"] == "FAIL"
    assert "supervisor_argv_not_exact_fixed_command" in result["errors"]
    assert "child_argv_not_exact_fixed_command" in result["errors"]
    assert first_repo != second_repo


def test_restart_evidence_error_checker_requires_exact_temporal_hash_key_set(
    tmp_path: Path,
) -> None:
    repo_root, run_root, _ = _run_live_restart(tmp_path)
    evidence = _read_json(run_root / FRESH_PROCESS_EVIDENCE_PATH)
    later_hashes = _phase_02_hashes(repo_root, run_root)
    evidence["post_exit_phase_02_hashes"] = copy.deepcopy(later_hashes)
    evidence["post_exit_phase_02_hashes"]["extra:forged"] = "0" * 64

    errors = _restart_evidence_errors(
        evidence,
        repo_root=repo_root,
        run_root_path=run_root,
        later_hashes=later_hashes,
    )

    assert "phase_02_temporal_hash_sets_mismatch" in errors
