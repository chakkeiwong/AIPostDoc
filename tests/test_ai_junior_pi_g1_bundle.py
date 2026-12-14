from __future__ import annotations

import builtins
import copy
import fcntl
import hashlib
import io
import json
import os
import socket
import stat
import subprocess
import sys
import time
import warnings
import zipfile
from pathlib import Path
from typing import Any, Callable

import pytest

import dynaremcp.ai_junior_pi_g1_bundle as g1
from dynaremcp.ai_junior_pi_contracts import ContractValidationError


REPO_ROOT = Path(__file__).resolve().parents[1]


def _canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


@pytest.fixture(scope="module")
def bundle(tmp_path_factory: pytest.TempPathFactory) -> dict[str, Any]:
    root = tmp_path_factory.mktemp("g1-bundle")
    archive = root / "validator.pyz"
    manifest_path = root / "manifest.json"
    manifest = g1.build_g1_validator_bundle(REPO_ROOT, archive, manifest_path)
    expected_report = json.loads((REPO_ROOT / g1.G1_EXPECTED_REPORT).read_text())
    candidate = g1.build_candidate_binding(
        archive_path=archive,
        manifest_path=manifest_path,
        manifest=manifest,
        python_executable=Path(sys.executable).resolve(),
        expected_report=expected_report,
    )
    return {
        "archive": archive,
        "manifest_path": manifest_path,
        "manifest": manifest,
        "candidate": candidate,
        "expected_report": expected_report,
    }


def _archive_entries(archive_bytes: bytes) -> list[tuple[str, bytes]]:
    with zipfile.ZipFile(io.BytesIO(archive_bytes), "r") as archive:
        return [(info.filename, archive.read(info)) for info in archive.infolist()]


def _write_archive(
    entries: list[tuple[str, bytes]],
    *,
    special_name: str | None = None,
) -> bytes:
    output = io.BytesIO()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        with zipfile.ZipFile(
            output,
            "w",
            compression=zipfile.ZIP_STORED,
            allowZip64=False,
        ) as archive:
            for name, content in entries:
                try:
                    info, payload = g1._zip_member(name, content)
                except ContractValidationError:
                    info = zipfile.ZipInfo(name, g1._ZIP_TIMESTAMP)
                    info.create_system = 3
                    info.compress_type = zipfile.ZIP_STORED
                    info.external_attr = (stat.S_IFREG | 0o644) << 16
                    info.internal_attr = 0
                    info.extra = b""
                    info.comment = b""
                    payload = content
                if name == special_name:
                    info.external_attr = (stat.S_IFLNK | 0o777) << 16
                archive.writestr(info, payload)
    return output.getvalue()


def _bind_archive(manifest: dict[str, Any], archive_bytes: bytes) -> dict[str, Any]:
    rebound = copy.deepcopy(manifest)
    rebound["archive"]["sha256"] = _sha256(archive_bytes)
    rebound["archive"]["size_bytes"] = len(archive_bytes)
    return rebound


def _mutate_member_coherently(
    bundle: dict[str, Any],
    member_name: str,
    mutate: Callable[[bytes], bytes],
    target_root: Path,
) -> tuple[Path, Path, dict[str, Any], dict[str, Any]]:
    entries = _archive_entries(bundle["archive"].read_bytes())
    mutated_entries = [
        (name, mutate(content) if name == member_name else content)
        for name, content in entries
    ]
    assert mutated_entries != entries
    archive_bytes = _write_archive(mutated_entries)
    manifest = _bind_archive(bundle["manifest"], archive_bytes)
    mutated_content = dict(mutated_entries)[member_name]
    row = next(row for row in manifest["members"] if row["path"] == member_name)
    row["sha256"] = _sha256(mutated_content)
    row["size_bytes"] = len(mutated_content)
    archive_path = target_root / "validator.pyz"
    manifest_path = target_root / "manifest.json"
    archive_path.write_bytes(archive_bytes)
    manifest_path.write_bytes(_canonical_json_bytes(manifest))
    candidate = g1.build_candidate_binding(
        archive_path=archive_path,
        manifest_path=manifest_path,
        manifest=manifest,
        python_executable=Path(sys.executable).resolve(),
        expected_report=bundle["expected_report"],
    )
    return archive_path, manifest_path, manifest, candidate


def _assert_contract_error(call: Callable[[], Any], expected: str) -> None:
    try:
        call()
    except ContractValidationError as exc:
        assert str(exc) == expected
    else:
        raise AssertionError(f"expected ContractValidationError: {expected}")


class _StrictStageClock:
    def __init__(self) -> None:
        self.last = time.monotonic_ns()

    def __call__(self) -> int:
        value = time.monotonic_ns()
        if value <= self.last:
            raise AssertionError("test monotonic clock did not advance")
        self.last = value
        return value


def _live_g1_context() -> tuple[dict[str, Any], int, _StrictStageClock]:
    clock = _StrictStageClock()
    supervisor = g1.observe_process_identity(
        os.getpid(),
        require_self=True,
        monotonic_ns=clock,
    )
    return supervisor, clock(), clock


def test_process_identity_parsers_handle_linux_comm_parentheses_and_strict_boot_id() -> None:
    fields = ["S", *[str(index) for index in range(4, 22)], "424242", "0", "0"]
    raw = f"321 (worker ) with spaces) {' '.join(fields)}\n".encode()
    assert g1.parse_proc_stat_start_ticks(raw, expected_pid=321) == 424242
    assert g1.parse_boot_id_bytes(b"01234567-89ab-cdef-0123-456789abcdef\n") == (
        "01234567-89ab-cdef-0123-456789abcdef"
    )

    for invalid in (
        b"321 worker S 1 2 3\n",
        b"322 (worker) S 1 2 3\n",
        b"321 (worker) S 1 2 3\n",
        b"321 (worker) S 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 nope\n",
    ):
        with pytest.raises(ContractValidationError):
            g1.parse_proc_stat_start_ticks(invalid, expected_pid=321)
    for invalid_boot in (
        b"01234567-89AB-cdef-0123-456789abcdef\n",
        b"0123456789abcdef0123456789abcdef\n",
        b"01234567-89ab-cdef-0123-456789abcdef\nextra\n",
    ):
        with pytest.raises(ContractValidationError, match="boot_id"):
            g1.parse_boot_id_bytes(invalid_boot)


def test_live_and_synthetic_g1_wire_schemas_are_disjoint() -> None:
    supervisor = {
        "pid": 123,
        "boot_id_sha256": "a" * 64,
        "start_ticks": 456,
    }
    live = {
        "schema_version": g1.G1_LIVE_INVOCATION_SCHEMA,
        "mode": "authorized_live",
        "execution_nonce": "b" * 64,
        "supervisor_identity_birth_tuple": supervisor,
        "g1_spawn_requested_ns": 100,
    }
    synthetic = {
        "schema_version": g1.G1_SYNTHETIC_INVOCATION_SCHEMA,
        "mode": "model_free_synthetic",
        "nonpromotion_marker": g1.G1_NONPROMOTION_MARKER,
    }
    assert g1.validate_g1_invocation(live) == live
    assert g1.validate_g1_invocation(synthetic) == synthetic

    mixed = dict(live, nonpromotion_marker=g1.G1_NONPROMOTION_MARKER)
    with pytest.raises(ContractValidationError, match="invocation_fields"):
        g1.validate_g1_invocation(mixed)
    relabeled = dict(synthetic, schema_version=g1.G1_LIVE_INVOCATION_SCHEMA)
    with pytest.raises(ContractValidationError, match="invocation_fields"):
        g1.validate_g1_invocation(relabeled)


def test_g1_partial_order_accepts_either_parent_child_observation_order() -> None:
    spawn = 100
    complete = 200
    for parent_observed, child_observed in ((120, 140), (160, 130)):
        g1.validate_g1_observation_partial_order(
            g1_spawn_requested_ns=spawn,
            parent_observed_monotonic_ns=parent_observed,
            child_observed_monotonic_ns=child_observed,
            g1_completed_ns=complete,
        )
    with pytest.raises(ContractValidationError, match="partial_order"):
        g1.validate_g1_observation_partial_order(
            g1_spawn_requested_ns=spawn,
            parent_observed_monotonic_ns=spawn,
            child_observed_monotonic_ns=150,
            g1_completed_ns=complete,
        )


def test_bundle_build_is_byte_deterministic(tmp_path: Path) -> None:
    first = tmp_path / "first"
    second = tmp_path / "second"
    first.mkdir()
    second.mkdir()
    first_archive = first / "validator.pyz"
    first_manifest = first / "manifest.json"
    second_archive = second / "validator.pyz"
    second_manifest = second / "manifest.json"
    first_value = g1.build_g1_validator_bundle(REPO_ROOT, first_archive, first_manifest)
    second_value = g1.build_g1_validator_bundle(REPO_ROOT, second_archive, second_manifest)
    assert first_archive.read_bytes() == second_archive.read_bytes()
    assert first_manifest.read_bytes() == second_manifest.read_bytes()
    assert first_value == second_value
    assert g1.validate_g1_validator_bundle(first_archive, first_value) == first_value


@pytest.mark.parametrize("attack", ["duplicate", "traversal", "unknown"])
def test_bundle_rejects_archive_member_set_attacks(
    bundle: dict[str, Any],
    attack: str,
) -> None:
    entries = _archive_entries(bundle["archive"].read_bytes())
    if attack == "duplicate":
        attacked = [*entries, entries[0]]
    elif attack == "traversal":
        attacked = [("../escape.py", entries[0][1]), *entries[1:]]
    else:
        attacked = [*entries, ("unknown.py", b"pass\n")]
    archive_bytes = _write_archive(attacked)
    manifest = _bind_archive(bundle["manifest"], archive_bytes)
    with pytest.raises(ContractValidationError, match="archive_member_set|member_path_invalid"):
        g1.validate_g1_validator_bundle_bytes(archive_bytes, manifest)


def test_bundle_rejects_symlink_and_special_member_metadata(bundle: dict[str, Any]) -> None:
    entries = _archive_entries(bundle["archive"].read_bytes())
    archive_bytes = _write_archive(entries, special_name=entries[0][0])
    manifest = _bind_archive(bundle["manifest"], archive_bytes)
    with pytest.raises(ContractValidationError, match="member_metadata_mismatch"):
        g1.validate_g1_validator_bundle_bytes(archive_bytes, manifest)


def test_bundle_rejects_member_content_or_manifest_metadata_drift(
    bundle: dict[str, Any],
) -> None:
    entries = _archive_entries(bundle["archive"].read_bytes())
    entries[0] = (entries[0][0], entries[0][1] + b"tamper")
    archive_bytes = _write_archive(entries)
    manifest = _bind_archive(bundle["manifest"], archive_bytes)
    with pytest.raises(ContractValidationError, match="member_hash_mismatch"):
        g1.validate_g1_validator_bundle_bytes(archive_bytes, manifest)

    wrong_manifest = copy.deepcopy(bundle["manifest"])
    wrong_manifest["members"][0]["mode"] = "0600"
    with pytest.raises(ContractValidationError, match="member_hash_mismatch"):
        g1.validate_g1_validator_bundle_bytes(
            bundle["archive"].read_bytes(),
            wrong_manifest,
        )


def test_bundle_rejects_truncated_or_non_zip_bytes(bundle: dict[str, Any]) -> None:
    truncated = bundle["archive"].read_bytes()[:128]
    manifest = _bind_archive(bundle["manifest"], truncated)
    with pytest.raises(ContractValidationError, match="archive_invalid"):
        g1.validate_g1_validator_bundle_bytes(truncated, manifest)


def test_bundle_rejects_forged_source_import_closure(bundle: dict[str, Any]) -> None:
    manifest = copy.deepcopy(bundle["manifest"])
    source_path = g1.G1_SOURCE_FILES[-1].as_posix()
    manifest["source_import_closure"][source_path] = []
    with pytest.raises(ContractValidationError, match="source_import_closure_mismatch"):
        g1.validate_g1_validator_bundle_bytes(bundle["archive"].read_bytes(), manifest)


def test_builder_rejects_extra_canonical_run_symlink(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    source_files = [*g1.G1_SOURCE_FILES, g1.G1_CANONICAL_SPEC, g1.G1_CANONICAL_SOURCE]
    source_files.extend(g1.G1_CANONICAL_RUN / path for path in g1.G1_CANONICAL_RUN_FILES)
    for relative in source_files:
        target = repo / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((REPO_ROOT / relative).read_bytes())
    extra = repo / g1.G1_CANONICAL_RUN / "run/extra-symlink"
    extra.symlink_to("workspace/target.md")
    with pytest.raises(ContractValidationError, match="canonical_run_contains_symlink"):
        g1.build_g1_validator_bundle(repo, tmp_path / "archive.pyz", tmp_path / "manifest.json")


def test_builder_rejects_symlinked_repo_or_output_parent(tmp_path: Path) -> None:
    repo_link = tmp_path / "repo-link"
    repo_link.symlink_to(REPO_ROOT, target_is_directory=True)
    with pytest.raises((ContractValidationError, OSError)):
        g1.build_g1_validator_bundle(
            repo_link,
            tmp_path / "archive.pyz",
            tmp_path / "manifest.json",
        )

    output_parent = tmp_path / "output-parent"
    real_output = tmp_path / "real-output"
    real_output.mkdir()
    output_parent.symlink_to(real_output, target_is_directory=True)
    with pytest.raises((ContractValidationError, OSError)):
        g1.build_g1_validator_bundle(
            REPO_ROOT,
            output_parent / "archive.pyz",
            output_parent / "manifest.json",
        )


def test_embedded_module_mutation_requires_new_source_inventory_and_import_closure(
    bundle: dict[str, Any],
) -> None:
    module_name = g1.G1_SOURCE_FILES[-1].relative_to("src").as_posix()
    entries = _archive_entries(bundle["archive"].read_bytes())
    mutated_entries = [
        (name, content + b"\nimport antigravity\n" if name == module_name else content)
        for name, content in entries
    ]
    archive_bytes = _write_archive(mutated_entries)
    manifest = _bind_archive(bundle["manifest"], archive_bytes)
    mutated_content = dict(mutated_entries)[module_name]
    row = next(row for row in manifest["members"] if row["path"] == module_name)
    row["sha256"] = _sha256(mutated_content)
    row["size_bytes"] = len(mutated_content)
    source_path = g1.G1_SOURCE_FILES[-1].as_posix()
    manifest["source_inventory"][source_path]["sha256"] = _sha256(mutated_content)
    manifest["source_inventory"][source_path]["size_bytes"] = len(mutated_content)
    with pytest.raises(ContractValidationError, match="source_import_closure_mismatch"):
        g1.validate_g1_validator_bundle_bytes(archive_bytes, manifest)


def test_candidate_binding_is_exact_and_manifest_bound(bundle: dict[str, Any]) -> None:
    candidate = copy.deepcopy(bundle["candidate"])
    candidate["unexpected"] = True
    with pytest.raises(ContractValidationError, match="fields_mismatch"):
        g1.validate_candidate_binding(candidate)

    candidate = copy.deepcopy(bundle["candidate"])
    candidate["pass_fds"] = [g1.G1_FIXED_ARCHIVE_FD]
    with pytest.raises(ContractValidationError, match="boundary_mismatch"):
        g1.validate_candidate_binding(candidate)

    candidate = copy.deepcopy(bundle["candidate"])
    candidate["embedded_snapshot_inventory"][0]["sha256"] = "0" * 64
    with pytest.raises(ContractValidationError, match="manifest_binding_mismatch"):
        g1.validate_candidate_against_manifest(
            candidate,
            manifest=bundle["manifest"],
            manifest_bytes=bundle["manifest_path"].read_bytes(),
            archive_bytes=bundle["archive"].read_bytes(),
        )

    packet_binding = g1.packet_validator_binding(bundle["candidate"])
    assert g1.validate_packet_validator_binding(packet_binding) == packet_binding
    assert "canonical_packet_written" not in packet_binding
    assert "authorization_request_written" not in packet_binding
    assert "authorizes_phase4b" not in packet_binding


def test_expected_report_requires_exact_eight_row_schema(bundle: dict[str, Any]) -> None:
    report = copy.deepcopy(bundle["expected_report"])
    report["conditions"].reverse()
    with pytest.raises(ContractValidationError, match="condition_order_mismatch"):
        g1.validate_expected_g1_report(report)
    report = copy.deepcopy(bundle["expected_report"])
    report["conditions"][0]["status"] = "FAIL"
    with pytest.raises(ContractValidationError, match="condition_invalid"):
        g1.validate_expected_g1_report(report)


def test_sealed_archive_has_exact_seals_and_rejects_fixed_fd_collision(
    bundle: dict[str, Any],
) -> None:
    with g1.sealed_archive_fd_bytes(bundle["archive"].read_bytes()) as fd:
        assert fd == g1.G1_FIXED_ARCHIVE_FD
        assert fcntl.fcntl(fd, fcntl.F_GET_SEALS) == g1.G1_REQUIRED_SEALS
        assert os.get_inheritable(fd) is False

    source_fd = os.open("/dev/null", os.O_RDONLY)
    try:
        os.dup2(source_fd, g1.G1_FIXED_ARCHIVE_FD)
        with pytest.raises(ContractValidationError, match="fixed_fd_collision"):
            with g1.sealed_archive_fd_bytes(bundle["archive"].read_bytes()):
                pass
    finally:
        os.close(source_fd)
        try:
            os.close(g1.G1_FIXED_ARCHIVE_FD)
        except OSError:
            pass


def test_sealed_archive_rejects_missing_seals_and_copy_mismatch(
    bundle: dict[str, Any],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    real_fcntl = g1.fcntl.fcntl

    def missing_seal(fd: int, command: int, argument: int = 0) -> int:
        if command == fcntl.F_GET_SEALS:
            return 0
        return real_fcntl(fd, command, argument)

    monkeypatch.setattr(g1.fcntl, "fcntl", missing_seal)
    with pytest.raises(ContractValidationError, match="memfd_seals_mismatch"):
        with g1.sealed_archive_fd_bytes(bundle["archive"].read_bytes()):
            pass
    monkeypatch.setattr(g1.fcntl, "fcntl", real_fcntl)

    def incomplete_write(fd: int, content: bytes) -> None:
        os.write(fd, content[: len(content) // 2])

    monkeypatch.setattr(g1, "_write_all", incomplete_write)
    with pytest.raises(ContractValidationError, match="memfd_copy_mismatch"):
        with g1.sealed_archive_fd_bytes(bundle["archive"].read_bytes()):
            pass


def test_write_all_rejects_zero_progress(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(g1.os, "write", lambda fd, content: 0)
    with pytest.raises(ContractValidationError, match="memfd_short_write"):
        g1._write_all(99, b"content")


def test_bounded_child_capture_enforces_stdout_limit() -> None:
    process = subprocess.Popen(
        [sys.executable, "-c", f"import sys; sys.stdout.write('x' * {g1.G1_STDOUT_LIMIT + 1})"],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    stdout, stderr, timed_out, capture_failed = g1._bounded_communicate(process)
    assert process.returncode is not None
    assert len(stdout) == g1.G1_STDOUT_LIMIT + 1
    assert stderr == b""
    assert timed_out is False
    assert capture_failed is True


def test_bounded_child_capture_enforces_timeout(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(g1, "G1_TIMEOUT_SECONDS", 0.01)
    process = subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(10)"],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    stdout, stderr, timed_out, capture_failed = g1._bounded_communicate(process)
    assert process.returncode is not None
    assert stdout == b""
    assert stderr == b""
    assert timed_out is True
    assert capture_failed is False


def test_child_rejects_unsealed_archive_and_extra_inherited_fd(
    bundle: dict[str, Any],
    tmp_path: Path,
) -> None:
    cwd = tmp_path / "phase4-g1-cwd-unsealed"
    cwd.mkdir(mode=0o700)
    archive_fd = os.open(bundle["archive"], os.O_RDONLY)
    try:
        os.dup2(archive_fd, g1.G1_FIXED_ARCHIVE_FD)
        unsealed = subprocess.run(
            bundle["candidate"]["child_argv"],
            cwd=cwd,
            env=dict(g1.G1_CHILD_ENVIRONMENT),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            close_fds=True,
            pass_fds=(g1.G1_FIXED_ARCHIVE_FD,),
            check=False,
            timeout=30,
        )
    finally:
        os.close(archive_fd)
        try:
            os.close(g1.G1_FIXED_ARCHIVE_FD)
        except OSError:
            pass
    assert unsealed.returncode == 65
    assert unsealed.stdout == b""
    assert unsealed.stderr == b""

    cwd = tmp_path / "phase4-g1-cwd-extra-fd"
    cwd.mkdir(mode=0o700)
    extra_source = os.open("/dev/null", os.O_RDONLY)
    extra_fd = g1.G1_FIXED_INVOCATION_FD + 1
    try:
        os.dup2(extra_source, extra_fd)
        with g1.sealed_archive_fd_bytes(bundle["archive"].read_bytes()) as archive_fd:
            invocation = _canonical_json_bytes(g1._synthetic_invocation())
            with g1.sealed_invocation_fd_bytes(invocation) as invocation_fd:
                extra = subprocess.run(
                    bundle["candidate"]["child_argv"],
                    cwd=cwd,
                    env=dict(g1.G1_CHILD_ENVIRONMENT),
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    close_fds=True,
                    pass_fds=(archive_fd, invocation_fd, extra_fd),
                    check=False,
                    timeout=30,
                )
    finally:
        os.close(extra_source)
        try:
            os.close(extra_fd)
        except OSError:
            pass
    assert extra.returncode == 65
    assert extra.stdout == b""
    assert extra.stderr == b""


def test_child_rejects_omitted_archive_fd_and_repository_cwd(
    bundle: dict[str, Any],
    tmp_path: Path,
) -> None:
    cwd = tmp_path / "phase4-g1-cwd-missing-fd"
    cwd.mkdir(mode=0o700)
    omitted = subprocess.run(
        bundle["candidate"]["child_argv"],
        cwd=cwd,
        env=dict(g1.G1_CHILD_ENVIRONMENT),
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        close_fds=True,
        pass_fds=(),
        check=False,
        timeout=30,
    )
    assert omitted.returncode != 0
    assert omitted.stdout == b""
    assert b"Traceback" not in omitted.stderr

    with g1.sealed_archive_fd_bytes(bundle["archive"].read_bytes()) as archive_fd:
        bad_cwd = subprocess.run(
            bundle["candidate"]["child_argv"],
            cwd=REPO_ROOT,
            env=dict(g1.G1_CHILD_ENVIRONMENT),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            close_fds=True,
            pass_fds=(archive_fd,),
            check=False,
            timeout=30,
        )
    assert bad_cwd.returncode == 65
    assert bad_cwd.stdout == b""
    assert bad_cwd.stderr == b""


def test_path_contract_rejects_relative_outside_symlink_and_untrusted_dir_fd(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    private_root = tmp_path / "private"
    outside = tmp_path / "outside"
    private_root.mkdir()
    outside.mkdir()
    (private_root / "inside.txt").write_text("inside")
    (outside / "outside.txt").write_text("outside")
    (private_root / "escape").symlink_to(outside, target_is_directory=True)
    assert g1._path_beneath(private_root / "inside.txt", private_root)
    assert not g1._path_beneath(private_root / "escape/outside.txt", private_root)
    monkeypatch.chdir(outside)
    assert not g1._path_beneath(Path("outside.txt"), private_root)

    root_fd = os.open(private_root, os.O_RDONLY | os.O_DIRECTORY)
    outside_fd = os.open(outside, os.O_RDONLY | os.O_DIRECTORY)
    try:
        assert g1._path_beneath("inside.txt", private_root, dir_fd=root_fd)
        assert not g1._path_beneath("outside.txt", private_root, dir_fd=outside_fd)
    finally:
        os.close(root_fd)
        os.close(outside_fd)


def test_derivation_guard_rejects_every_recorded_root_filesystem_api(
    tmp_path: Path,
) -> None:
    private_root = tmp_path / "private"
    private_root.mkdir()
    recorded = g1.G1_RECORDED_REPO_ROOT
    calls: list[Callable[[], Any]] = [
        lambda: builtins.open(recorded),
        lambda: io.open(recorded),
        lambda: os.open(recorded, os.O_RDONLY),
        lambda: os.stat(recorded),
        lambda: os.lstat(recorded),
        lambda: os.access(recorded, os.R_OK),
        lambda: os.readlink(recorded),
        lambda: os.listdir(recorded),
        lambda: os.scandir(recorded),
        lambda: next(os.walk(recorded)),
        lambda: os.path.realpath(recorded),
        lambda: list(Path(recorded).glob("*")),
        lambda: list(Path(recorded).rglob("*")),
        lambda: list(Path(recorded).iterdir()),
    ]
    with g1._derivation_guards(private_root):
        for call in calls:
            _assert_contract_error(
                call,
                "g1_child_filesystem_outside_private_snapshot",
            )


def test_derivation_guard_allows_verified_private_dir_fd_and_rejects_external_fd(
    tmp_path: Path,
) -> None:
    private_root = tmp_path / "private"
    outside = tmp_path / "outside"
    private_root.mkdir()
    outside.mkdir()
    (private_root / "inside.txt").write_text("inside")
    (outside / "outside.txt").write_text("outside")
    root_fd = os.open(private_root, os.O_RDONLY | os.O_DIRECTORY)
    outside_fd = os.open(outside, os.O_RDONLY | os.O_DIRECTORY)
    try:
        with g1._derivation_guards(private_root):
            directory_fd = os.open(private_root, os.O_RDONLY | os.O_DIRECTORY)
            os.close(directory_fd)
            inside_fd = os.open("inside.txt", os.O_RDONLY, dir_fd=root_fd)
            os.close(inside_fd)
            _assert_contract_error(
                lambda: os.open("outside.txt", os.O_RDONLY, dir_fd=outside_fd),
                "g1_child_filesystem_outside_private_snapshot",
            )
    finally:
        os.close(root_fd)
        os.close(outside_fd)


def test_derivation_guard_rejects_write_modes_and_mutation_apis(tmp_path: Path) -> None:
    private_root = tmp_path / "private"
    private_root.mkdir()
    target = private_root / "target.txt"
    target.write_text("content")
    calls: list[Callable[[], Any]] = [
        lambda: builtins.open(target, "w"),
        lambda: io.open(target, "a"),
        lambda: os.open(target, os.O_WRONLY),
        lambda: os.open(private_root / "new.txt", os.O_CREAT | os.O_WRONLY, 0o600),
        lambda: os.unlink(target),
        lambda: os.truncate(target, 0),
        lambda: target.unlink(),
        lambda: target.chmod(0o600),
    ]
    with g1._derivation_guards(private_root):
        for call in calls:
            _assert_contract_error(call, "g1_child_filesystem_mutation_forbidden")


def test_derivation_guard_rejects_network_and_external_command_apis(
    tmp_path: Path,
) -> None:
    private_root = tmp_path / "private"
    private_root.mkdir()
    calls: list[Callable[[], Any]] = [
        lambda: socket.socket(),
        lambda: socket.create_connection(("127.0.0.1", 1)),
        lambda: socket.create_server(("127.0.0.1", 0)),
        lambda: socket.socketpair(),
        lambda: socket.fromfd(0, socket.AF_UNIX, socket.SOCK_STREAM),
        lambda: subprocess.Popen(["true"]),
        lambda: subprocess.run(["true"]),
        lambda: subprocess.call(["true"]),
        lambda: subprocess.check_call(["true"]),
        lambda: subprocess.check_output(["true"]),
        lambda: os.popen("true"),
        lambda: os.system("true"),
        lambda: os.posix_spawn("/bin/true", ["true"], {}),
        lambda: os.execv("/bin/true", ["true"]),
    ]
    original_socket = socket.socket
    with g1._derivation_guards(private_root):
        for call in calls:
            _assert_contract_error(call, "g1_child_external_action_forbidden")
    assert socket.socket is original_socket


def test_sealed_child_recomputes_exact_report_and_replay_is_strict(
    bundle: dict[str, Any],
) -> None:
    supervisor, spawn_requested, clock = _live_g1_context()
    record, stdout, stderr = g1.run_g1_validator(
        repo_root=REPO_ROOT,
        archive_path=bundle["archive"],
        manifest_path=bundle["manifest_path"],
        manifest=bundle["manifest"],
        candidate=bundle["candidate"],
        packet_sha256="a" * 64,
        supervisor_pid=os.getpid(),
        mode="authorized_live",
        execution_nonce="f" * 64,
        supervisor_identity=supervisor,
        g1_spawn_requested_ns=spawn_requested,
        next_stage=clock,
    )
    assert record["status"] == "PASS"
    assert record["derived_report"] == bundle["expected_report"]
    assert stderr == b""
    assert g1.validate_g1_regression_record(
        record,
        stdout=stdout,
        stderr=stderr,
        candidate=bundle["candidate"],
        transport_mode="authorized_live",
        transport_packet_sha256="a" * 64,
        live_supervisor_pid=os.getpid(),
        execution_nonce="f" * 64,
        supervisor_identity=supervisor,
    )

    mutations = []
    for field, value in (
        ("manifest_sha256", "0" * 64),
        ("archive_sha256", "0" * 64),
        ("execution_nonce", "0" * 64),
        ("pass_fds", [g1.G1_FIXED_ARCHIVE_FD]),
        ("environment", {}),
        ("timeout_seconds", record["timeout_seconds"] + 1),
    ):
        changed = copy.deepcopy(record)
        changed[field] = value
        mutations.append(changed)
    changed = copy.deepcopy(record)
    changed["parent_identity"]["start_ticks"] += 1
    mutations.append(changed)
    changed = copy.deepcopy(record)
    changed["private_cwd"]["mode"] = "0755"
    mutations.append(changed)
    changed = copy.deepcopy(record)
    changed["unexpected"] = True
    mutations.append(changed)
    for changed in mutations:
        assert not g1.validate_g1_regression_record(
            changed,
            stdout=stdout,
            stderr=stderr,
            candidate=bundle["candidate"],
            transport_mode="authorized_live",
            transport_packet_sha256="a" * 64,
            live_supervisor_pid=os.getpid(),
            execution_nonce="f" * 64,
            supervisor_identity=supervisor,
        )


def test_bundle_has_no_test_runner_or_live_repository_dependency(
    bundle: dict[str, Any],
) -> None:
    member_names = [row["path"] for row in bundle["manifest"]["members"]]
    assert all(not name.startswith("tests/") for name in member_names)
    assert all("pytest" not in name for name in member_names)
    assert bundle["candidate"]["child_argv"] == [
        Path(sys.executable).resolve().as_posix(),
        "-I",
        "-S",
        f"/proc/self/fd/{g1.G1_FIXED_ARCHIVE_FD}",
    ]
    assert all(
        REPO_ROOT.as_posix() not in item
        for item in [
            *bundle["candidate"]["child_argv"],
            *bundle["candidate"]["environment"].values(),
        ]
    )
    source_members = [
        content
        for name, content in _archive_entries(bundle["archive"].read_bytes())
        if name.endswith(".py")
    ]
    assert b"pytest" not in b"\n".join(source_members)


def test_sealed_child_passes_with_empty_repo_and_hostile_fake_pytest(
    bundle: dict[str, Any],
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    empty_repo = tmp_path / "empty-repo"
    empty_repo.mkdir()
    retained = tmp_path / "retained"
    retained.mkdir()
    archive = retained / "validator.pyz"
    manifest_path = retained / "manifest.json"
    archive.write_bytes(bundle["archive"].read_bytes())
    manifest_path.write_bytes(bundle["manifest_path"].read_bytes())
    candidate = g1.build_candidate_binding(
        archive_path=archive,
        manifest_path=manifest_path,
        manifest=bundle["manifest"],
        python_executable=Path(sys.executable).resolve(),
        expected_report=bundle["expected_report"],
    )
    hostile = tmp_path / "hostile-pythonpath"
    hostile.mkdir()
    (hostile / "pytest.py").write_text("raise RuntimeError('fake pytest imported')\n")
    monkeypatch.setenv("PYTHONPATH", hostile.as_posix())
    record, stdout, stderr = g1.run_g1_validator(
        repo_root=empty_repo,
        archive_path=archive,
        manifest_path=manifest_path,
        manifest=bundle["manifest"],
        candidate=candidate,
        packet_sha256=None,
        supervisor_pid=None,
        mode="model_free_synthetic",
    )
    assert record["status"] == "PASS"
    assert json.loads(stdout)["report"] == bundle["expected_report"]
    assert json.loads(stdout)["nonpromotion_marker"] == g1.G1_NONPROMOTION_MARKER
    assert stderr == b""


def test_old_forged_pytest_summary_cannot_satisfy_new_replay(bundle: dict[str, Any]) -> None:
    forged_stdout = b"116 passed in 0.01s\n"
    old_record = json.loads(
        (
            REPO_ROOT
            / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/"
            "phase_04a_04_pre_repair_false_pass_record.json"
        ).read_text()
    )
    assert old_record["old_promotion_surface"]["forged_stdout_sha256"] == _sha256(
        forged_stdout
    )
    assert not g1.validate_g1_regression_record(
        old_record,
        stdout=forged_stdout,
        stderr=b"",
        candidate=bundle["candidate"],
        transport_mode="authorized_live",
        transport_packet_sha256="a" * 64,
        live_supervisor_pid=os.getpid(),
    )


def test_preserved_fake_pid_cwd_and_2040_identity_false_pass_is_closed(
    bundle: dict[str, Any],
) -> None:
    fixture_path = (
        REPO_ROOT
        / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/"
        "phase_04a_05_pre_repair_g1_identity_false_pass.json"
    )
    fixture_bytes = fixture_path.read_bytes()
    assert _sha256(fixture_bytes) == (
        "4661d1a30d97a7245904966ce9b1056d2ba4d3827a90f0787bd2f2947527f97a"
    )
    fixture = json.loads(fixture_bytes)
    old_record = json.loads(
        (
            REPO_ROOT
            / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/"
            "phase_04a_04_model_free_sealed_g1_record.json"
        ).read_text()
    )
    old_record.update(fixture["coherent_forgery"])
    stdout = (
        REPO_ROOT
        / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/"
        "phase_04a_04_sealed_g1_stdout.raw"
    ).read_bytes()
    assert fixture["current_validate_g1_regression_record_returned"] is True
    assert fixture["coherent_forgery"]["process_pid"] == 999999999
    assert not g1.validate_g1_regression_record(
        old_record,
        stdout=stdout,
        stderr=b"",
        candidate=bundle["candidate"],
        transport_mode="authorized_live",
        transport_packet_sha256="a" * 64,
        live_supervisor_pid=os.getpid(),
        execution_nonce="f" * 64,
        supervisor_identity=g1.observe_process_identity(os.getpid(), require_self=True),
    )


@pytest.mark.parametrize(
    ("member_name", "mutate"),
    [
        (
            f"evidence_repo/{(g1.G1_CANONICAL_RUN / 'run/workspace/target.md').as_posix()}",
            lambda content: content + b"\ntampered target\n",
        ),
        (
            f"evidence_repo/{(g1.G1_CANONICAL_RUN / 'run/controller/fresh_process_restart_evidence.json').as_posix()}",
            lambda content: content.replace(b'"nonce": "', b'"nonce": "0', 1),
        ),
        (
            f"evidence_repo/{(g1.G1_CANONICAL_RUN / 'run/controller/phase_03_restart_evidence_manifest.json').as_posix()}",
            lambda content: content.replace(b'"trust_boundary": "', b'"trust_boundary": "tampered_', 1),
        ),
        (
            f"evidence_repo/{(g1.G1_CANONICAL_RUN / 'run/controller/provisional_g1_validation.json').as_posix()}",
            lambda content: content.replace(b'"status": "PASS"', b'"status": "FAIL"', 1),
        ),
        (
            f"evidence_repo/{(g1.G1_CANONICAL_RUN / 'run/controller/transitions.jsonl').as_posix()}",
            lambda content: content.replace(b'"verdict": "BLOCK"', b'"verdict": "ALLOW"', 1),
        ),
        (
            f"evidence_repo/{g1.G1_CANONICAL_SPEC.as_posix()}",
            lambda content: content.replace(b'"run_id": "', b'"run_id": "tampered-', 1),
        ),
        (
            f"evidence_repo/{g1.G1_CANONICAL_SOURCE.as_posix()}",
            lambda content: content + b"\ntampered source\n",
        ),
    ],
)
def test_mutating_each_embedded_evidence_family_fails_closed(
    bundle: dict[str, Any],
    tmp_path: Path,
    member_name: str,
    mutate: Callable[[bytes], bytes],
) -> None:
    archive, manifest_path, manifest, candidate = _mutate_member_coherently(
        bundle,
        member_name,
        mutate,
        tmp_path,
    )
    record, stdout, stderr = g1.run_g1_validator(
        repo_root=REPO_ROOT,
        archive_path=archive,
        manifest_path=manifest_path,
        manifest=manifest,
        candidate=candidate,
        packet_sha256=None,
        supervisor_pid=None,
        mode="model_free_synthetic",
    )
    assert record["status"] == "FAIL"
    assert record["returncode"] != 0
    assert stdout == b""
    assert stderr == b""


def test_stored_final_report_mutation_fails_external_manifest_binding(
    bundle: dict[str, Any],
    tmp_path: Path,
) -> None:
    member_name = (
        f"evidence_repo/{(g1.G1_CANONICAL_RUN / 'run/controller/final_g1_validation.json').as_posix()}"
    )
    entries = _archive_entries(bundle["archive"].read_bytes())
    mutated_entries = [
        (
            name,
            content.replace(b'"status": "PASS"', b'"status": "FAIL"', 1)
            if name == member_name
            else content,
        )
        for name, content in entries
    ]
    archive_bytes = _write_archive(mutated_entries)
    manifest = _bind_archive(bundle["manifest"], archive_bytes)
    mutated_content = dict(mutated_entries)[member_name]
    row = next(row for row in manifest["members"] if row["path"] == member_name)
    row["sha256"] = _sha256(mutated_content)
    row["size_bytes"] = len(mutated_content)
    with pytest.raises(ContractValidationError, match="expected_report_binding_mismatch"):
        g1.validate_g1_validator_bundle_bytes(archive_bytes, manifest)


def test_archive_path_swap_after_retained_read_cannot_change_child_input(
    bundle: dict[str, Any],
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    archive = tmp_path / "validator.pyz"
    manifest_path = tmp_path / "manifest.json"
    archive.write_bytes(bundle["archive"].read_bytes())
    manifest_path.write_bytes(bundle["manifest_path"].read_bytes())
    candidate = g1.build_candidate_binding(
        archive_path=archive,
        manifest_path=manifest_path,
        manifest=bundle["manifest"],
        python_executable=Path(sys.executable).resolve(),
        expected_report=bundle["expected_report"],
    )
    original_read = g1._read_regular_file_once
    archive_reads = 0

    def swap_after_read(path: Path, *, label: str) -> bytes:
        nonlocal archive_reads
        content = original_read(path, label=label)
        if path == archive:
            archive_reads += 1
            archive.write_bytes(b"coherent path swap must not be reread")
        return content

    monkeypatch.setattr(g1, "_read_regular_file_once", swap_after_read)
    record, stdout, stderr = g1.run_g1_validator(
        repo_root=REPO_ROOT,
        archive_path=archive,
        manifest_path=manifest_path,
        manifest=bundle["manifest"],
        candidate=candidate,
        packet_sha256=None,
        supervisor_pid=None,
        mode="model_free_synthetic",
    )
    assert archive_reads == 1
    assert record["status"] == "PASS"
    assert json.loads(stdout)["report"] == bundle["expected_report"]
    assert stderr == b""
