from __future__ import annotations

from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import stat
import tempfile
import time
from typing import Any


from aipostdoc.audit.legacy.constants import (
    V39_BOUND_AUTHORITY_FILENAMES,
    V39_BOUND_AUTHORITY_WRITE_RELATIVE_PATHS,
    V39_FRONTIER_AUTHORITY_FILES,
    V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME,
    V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME,
    V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME,
    _FRONTIER_MUTATION_LOCK_STATE,
)


def _frontier_mutation_lock_path(run_dir: Path) -> Path:
    resolved = run_dir.resolve(strict=False)
    return resolved.parent / f".{resolved.name}.audit_replicate_frontier.lock"



@contextmanager
def _frontier_mutation_lock(run_dir: Path, *, timeout_seconds: float | None = None):
    if run_dir.is_symlink():
        raise OSError("frontier_run_directory_must_not_be_symlink")
    resolved_run_dir = run_dir.resolve(strict=False)
    lock_stack = _frontier_mutation_lock_stack()
    if lock_stack:
        raise OSError("frontier_mutation_lock_nested_or_reentrant")
    flags = os.O_RDWR | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0)
    lock_path = _frontier_mutation_lock_path(run_dir)
    fd = os.open(lock_path, flags, 0o600)
    lock_recorded = False
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise OSError("frontier_mutation_lock_must_be_regular_file")
        if timeout_seconds is None:
            fcntl.flock(fd, fcntl.LOCK_EX)
        else:
            deadline = time.monotonic() + max(timeout_seconds, 0.0)
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() >= deadline:
                        raise OSError("frontier_mutation_lock_timeout")
                    time.sleep(min(0.01, max(0.0, deadline - time.monotonic())))
        lock_stack.append(resolved_run_dir)
        lock_recorded = True
        yield
    finally:
        try:
            if lock_recorded:
                held_run_dir = lock_stack.pop()
                if held_run_dir != resolved_run_dir:
                    raise RuntimeError("frontier_mutation_lock_stack_corrupted")
            fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)



def _frontier_mutation_lock_stack() -> list[Path]:
    stack = getattr(_FRONTIER_MUTATION_LOCK_STATE, "stack", None)
    if stack is None:
        stack = []
        _FRONTIER_MUTATION_LOCK_STATE.stack = stack
    return stack



def _require_frontier_lock_for_authority_write(path: Path) -> None:
    if path.name not in V39_BOUND_AUTHORITY_FILENAMES:
        return
    if path.is_symlink():
        raise OSError(f"frontier_authority_write_path_must_not_be_symlink:{path.name}")
    lock_stack = _frontier_mutation_lock_stack()
    if len(lock_stack) != 1:
        raise OSError(f"frontier_authority_write_requires_matching_lock:{path.name}")
    lexical_path = Path(os.path.abspath(path))
    try:
        relative_path = lexical_path.relative_to(lock_stack[0]).as_posix()
    except ValueError as exc:
        raise OSError(
            f"frontier_authority_write_lock_path_mismatch:{path.name}"
        ) from exc
    if relative_path not in V39_BOUND_AUTHORITY_WRITE_RELATIVE_PATHS:
        raise OSError(f"frontier_authority_write_path_not_allowed:{relative_path}")
    canonical_parent_target = path.parent.resolve(strict=False) / path.name
    if canonical_parent_target != lexical_path:
        raise OSError(f"frontier_authority_write_parent_alias_forbidden:{relative_path}")



def _validate_frontier_authority_file_types(run_dir: Path, errors: list[str]) -> None:
    if run_dir.is_symlink():
        errors.append("frontier_run_directory_must_not_be_symlink")
    for name in V39_FRONTIER_AUTHORITY_FILES:
        path = run_dir / name
        if path.is_symlink() or (path.exists() and not path.is_file()):
            errors.append(f"frontier_authority_file_must_be_regular:{name}")
    for dirname, label in (
        (V39_FRONTIER_MIGRATION_TRANSACTION_DIRNAME, "frontier_migration_transaction"),
        (V39_FRONTIER_TRANSITION_TRANSACTION_DIRNAME, "frontier_transition_transaction"),
    ):
        path = run_dir / dirname
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            errors.append(f"{label}_directory_must_be_regular")
    scheduler_transaction = run_dir / V39_SCHEDULER_OPERATION_TRANSACTION_FILENAME
    if scheduler_transaction.is_symlink() or (
        scheduler_transaction.exists() and not scheduler_transaction.is_file()
    ):
        errors.append("scheduler_operation_transaction_must_be_regular_file")



def _authority_path_is_safe(path: Path) -> bool:
    return not path.is_symlink() and path.is_file()



def _file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()



def _canonical_json_bytes(payload: Any) -> bytes:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")



def _canonical_sha256(payload: Any) -> str:
    return hashlib.sha256(_canonical_json_bytes(payload)).hexdigest()



def _jsonl_bytes(rows: list[dict[str, Any]]) -> bytes:
    return "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows).encode("utf-8")



def _is_sha256(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(char in "0123456789abcdef" for char in value)



def _dedupe_errors(errors: list[str]) -> list[str]:
    seen: set[str] = set()
    deduped: list[str] = []
    for error in errors:
        if error in seen:
            continue
        seen.add(error)
        deduped.append(error)
    return deduped



def _write_json(path: Path, payload: dict[str, Any]) -> None:
    _atomic_write_bytes(path, _json_bytes(payload))



def _write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    _atomic_write_bytes(path, _jsonl_bytes(rows))



def _json_bytes(payload: dict[str, Any]) -> bytes:
    return (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")



def _atomic_write_bytes(path: Path, data: bytes) -> None:
    _require_frontier_lock_for_authority_write(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temporary_path = Path(temporary_name)
    try:
        if path.exists():
            os.chmod(temporary_path, path.stat().st_mode & 0o777)
        else:
            os.chmod(temporary_path, 0o644)
        with os.fdopen(fd, "wb") as handle:
            fd = -1
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_path, path)
        _fsync_directory(path.parent)
    finally:
        if fd >= 0:
            os.close(fd)
        try:
            temporary_path.unlink()
        except FileNotFoundError:
            pass



def _fsync_directory(path: Path) -> None:
    flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)
    directory_fd = os.open(path, flags)
    try:
        os.fsync(directory_fd)
    finally:
        os.close(directory_fd)



def _write_text(path: Path, text: str) -> None:
    _require_frontier_lock_for_authority_write(path)
    path.write_text(text, encoding="utf-8")



def _read_json(path: Path, errors: list[str]) -> dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError as exc:
        errors.append(f"invalid_json:{path.name}:{exc}")
        return {}



def _read_jsonl(path: Path, errors: list[str]) -> list[dict[str, Any]]:
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        return []
    return _parse_jsonl_bytes(data, path.name, errors)



def _parse_jsonl_bytes(data: bytes, name: str, errors: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    try:
        lines = data.decode("utf-8").splitlines()
    except UnicodeDecodeError as exc:
        errors.append(f"invalid_utf8_jsonl:{name}:{exc}")
        return rows
    for index, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            parsed = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"invalid_jsonl:{name}:{index}:{exc}")
            continue
        if isinstance(parsed, dict):
            rows.append(parsed)
        else:
            errors.append(f"invalid_jsonl_row_not_object:{name}:{index}")
    return rows



__all__ = (
    "_frontier_mutation_lock_path",
    "_frontier_mutation_lock",
    "_frontier_mutation_lock_stack",
    "_require_frontier_lock_for_authority_write",
    "_validate_frontier_authority_file_types",
    "_authority_path_is_safe",
    "_file_sha256",
    "_canonical_json_bytes",
    "_canonical_sha256",
    "_jsonl_bytes",
    "_is_sha256",
    "_dedupe_errors",
    "_write_json",
    "_write_jsonl",
    "_json_bytes",
    "_atomic_write_bytes",
    "_fsync_directory",
    "_write_text",
    "_read_json",
    "_read_jsonl",
    "_parse_jsonl_bytes",
)
