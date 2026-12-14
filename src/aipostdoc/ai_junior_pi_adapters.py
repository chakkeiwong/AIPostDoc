from __future__ import annotations

import errno
import hashlib
import os
import secrets
import stat
from collections import deque
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping, Protocol

from aipostdoc.ai_junior_pi_contracts import (
    GateDecision,
    ContractValidationError,
    Observation,
    ProposedAction,
    SideEffectRecord,
    WorkBlockContract,
    validate_relative_posix_path,
)


class WorkerAdapter(Protocol):
    def propose(self, request: Mapping[str, Any]) -> ProposedAction: ...


class TargetAdapter(Protocol):
    def observe(self, target: Path, contract: WorkBlockContract) -> Observation: ...

    def preview(self, observation: Observation, action: ProposedAction) -> bytes: ...

    def apply(self, observation: Observation, action: ProposedAction) -> SideEffectRecord: ...


class GatePolicy(Protocol):
    def decide(
        self,
        contract: WorkBlockContract,
        observation: Observation,
        action: ProposedAction,
    ) -> GateDecision: ...


class RecordedStructuredWorker:
    """Deterministic test adapter; it never invokes a process, model, or tool."""

    def __init__(self, actions: tuple[ProposedAction, ...] | list[ProposedAction]) -> None:
        self._actions = deque(actions)

    @property
    def remaining(self) -> int:
        return len(self._actions)

    def propose(self, request: Mapping[str, Any]) -> ProposedAction:
        if not isinstance(request, Mapping):
            raise TypeError("worker_request_must_be_mapping")
        if not self._actions:
            raise RuntimeError("recorded_worker_actions_exhausted")
        return self._actions.popleft()


class SecureRunRoot:
    """Descriptor-relative access beneath one trusted, already-created run root."""

    def __init__(self, root: Path) -> None:
        self.root = root
        mode = root.lstat().st_mode
        if stat.S_ISLNK(mode) or not stat.S_ISDIR(mode):
            raise ContractValidationError("run_root_must_be_real_directory")
        flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        self._root_fd = os.open(root, flags)
        if not stat.S_ISDIR(os.fstat(self._root_fd).st_mode):
            os.close(self._root_fd)
            raise ContractValidationError("run_root_descriptor_not_directory")

    @classmethod
    def open_beneath(
        cls,
        trusted_root: Path,
        relative_path: str | Path,
        *,
        after_component_open: Callable[[int, str], None] | None = None,
    ) -> "SecureRunRoot":
        raw = relative_path.as_posix() if isinstance(relative_path, Path) else str(relative_path)
        normalized = validate_relative_posix_path(raw, "run_root_path")
        parts = tuple(Path(normalized).parts)
        if not parts:
            raise ContractValidationError("run_root_path_must_not_be_empty")

        flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        try:
            fd = os.open(trusted_root, flags)
        except OSError as exc:
            raise ContractValidationError(f"could_not_open_trusted_repo_root:{exc.errno}") from exc
        try:
            if not stat.S_ISDIR(os.fstat(fd).st_mode):
                raise ContractValidationError("trusted_repo_root_not_directory")
            for index, component in enumerate(parts):
                next_fd = os.open(component, flags, dir_fd=fd)
                if not stat.S_ISDIR(os.fstat(next_fd).st_mode):
                    os.close(next_fd)
                    raise ContractValidationError("run_root_component_not_directory")
                os.close(fd)
                fd = next_fd
                if after_component_open is not None:
                    after_component_open(index, component)
        except OSError as exc:
            os.close(fd)
            if exc.errno == errno.ENOENT:
                raise ContractValidationError("trusted_run_root_must_exist") from exc
            raise ContractValidationError(f"unsafe_run_root_component:{exc.errno}") from exc
        except BaseException:
            os.close(fd)
            raise

        instance = cls.__new__(cls)
        instance.root = trusted_root / normalized
        instance._root_fd = fd
        return instance

    def close(self) -> None:
        if self._root_fd >= 0:
            os.close(self._root_fd)
            self._root_fd = -1

    def is_empty(self) -> bool:
        return not os.listdir(self._root_fd)

    def __enter__(self) -> "SecureRunRoot":
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()

    @staticmethod
    def _parts(relative_path: str | Path) -> tuple[str, ...]:
        raw = relative_path.as_posix() if isinstance(relative_path, Path) else str(relative_path)
        normalized = validate_relative_posix_path(raw, "run_path")
        return tuple(Path(normalized).parts)

    def mkdir(self, relative_path: str | Path) -> None:
        parts = self._parts(relative_path)
        fd = os.dup(self._root_fd)
        try:
            for component in parts:
                try:
                    os.mkdir(component, mode=0o700, dir_fd=fd)
                except FileExistsError:
                    pass
                next_fd = os.open(
                    component,
                    os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                    dir_fd=fd,
                )
                if not stat.S_ISDIR(os.fstat(next_fd).st_mode):
                    os.close(next_fd)
                    raise ContractValidationError("run_path_component_not_directory")
                os.close(fd)
                fd = next_fd
        except OSError as exc:
            raise ContractValidationError(f"unsafe_run_directory_component:{exc.errno}") from exc
        finally:
            os.close(fd)

    @contextmanager
    def parent_fd(
        self,
        relative_path: str | Path,
        *,
        create_parents: bool = False,
    ) -> Iterator[tuple[int, str]]:
        parts = self._parts(relative_path)
        if not parts:
            raise ContractValidationError("run_path_missing_final_component")
        fd = os.dup(self._root_fd)
        try:
            for component in parts[:-1]:
                if create_parents:
                    try:
                        os.mkdir(component, mode=0o700, dir_fd=fd)
                    except FileExistsError:
                        pass
                next_fd = os.open(
                    component,
                    os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                    dir_fd=fd,
                )
                if not stat.S_ISDIR(os.fstat(next_fd).st_mode):
                    os.close(next_fd)
                    raise ContractValidationError("run_path_component_not_directory")
                os.close(fd)
                fd = next_fd
            yield fd, parts[-1]
        except OSError as exc:
            raise ContractValidationError(f"unsafe_run_path_component:{exc.errno}") from exc
        finally:
            os.close(fd)

    @staticmethod
    def _read_regular_at(parent_fd: int, name: str, *, max_bytes: int | None = None) -> bytes:
        try:
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=parent_fd)
        except OSError as exc:
            raise ContractValidationError(f"could_not_open_regular_file:{exc.errno}") from exc
        try:
            metadata = os.fstat(fd)
            if not stat.S_ISREG(metadata.st_mode):
                raise ContractValidationError("target_must_be_regular_file")
            if max_bytes is not None and metadata.st_size > max_bytes:
                raise ContractValidationError("target_exceeds_maximum_size")
            chunks: list[bytes] = []
            total = 0
            while True:
                chunk = os.read(fd, 65536)
                if not chunk:
                    break
                total += len(chunk)
                if max_bytes is not None and total > max_bytes:
                    raise ContractValidationError("target_exceeds_maximum_size")
                chunks.append(chunk)
            return b"".join(chunks)
        finally:
            os.close(fd)

    def read_bytes(self, relative_path: str | Path, *, max_bytes: int | None = None) -> bytes:
        with self.parent_fd(relative_path) as (parent_fd, name):
            return self._read_regular_at(parent_fd, name, max_bytes=max_bytes)

    def regular_file_exists(self, relative_path: str | Path) -> bool:
        try:
            with self.parent_fd(relative_path) as (parent_fd, name):
                fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=parent_fd)
                try:
                    if not stat.S_ISREG(os.fstat(fd).st_mode):
                        raise ContractValidationError("protected_output_not_regular_file")
                    return True
                finally:
                    os.close(fd)
        except ContractValidationError as exc:
            if str(exc).endswith(f":{errno.ENOENT}"):
                return False
            raise

    @staticmethod
    def _write_all(fd: int, content: bytes) -> None:
        offset = 0
        while offset < len(content):
            written = os.write(fd, content[offset:])
            if written <= 0:
                raise ContractValidationError("short_atomic_write")
            offset += written

    def atomic_write_bytes(
        self,
        relative_path: str | Path,
        content: bytes,
        *,
        temp_name_factory: Callable[[], str] | None = None,
    ) -> None:
        factory = temp_name_factory or (lambda: f".controller-tmp-{secrets.token_hex(12)}")
        with self.parent_fd(relative_path, create_parents=True) as (parent_fd, name):
            temp_name = factory()
            validate_relative_posix_path(temp_name, "temporary_name")
            if "/" in temp_name:
                raise ContractValidationError("temporary_name_must_be_single_component")
            try:
                temp_fd = os.open(
                    temp_name,
                    os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                    0o600,
                    dir_fd=parent_fd,
                )
            except OSError as exc:
                raise ContractValidationError(f"could_not_create_exclusive_temp:{exc.errno}") from exc
            try:
                if not stat.S_ISREG(os.fstat(temp_fd).st_mode):
                    raise ContractValidationError("temporary_file_not_regular")
                self._write_all(temp_fd, content)
                os.fsync(temp_fd)
            except BaseException:
                os.close(temp_fd)
                try:
                    os.unlink(temp_name, dir_fd=parent_fd)
                except FileNotFoundError:
                    pass
                raise
            else:
                os.close(temp_fd)
            try:
                os.replace(temp_name, name, src_dir_fd=parent_fd, dst_dir_fd=parent_fd)
                os.fsync(parent_fd)
            except BaseException:
                try:
                    os.unlink(temp_name, dir_fd=parent_fd)
                except FileNotFoundError:
                    pass
                raise


class BoundedFilesystemTargetAdapter:
    def __init__(
        self,
        run_root: SecureRunRoot,
        contract: WorkBlockContract,
        *,
        before_final_check: Callable[[], None] | None = None,
        temp_name_factory: Callable[[], str] | None = None,
    ) -> None:
        self._run_root = run_root
        self._contract = contract
        self._before_final_check = before_final_check
        self._temp_name_factory = temp_name_factory or (
            lambda: f".target-repair-{secrets.token_hex(12)}"
        )
        self._observation_count = 0
        self._effect_count = 0

    def observe(self, target: Path, contract: WorkBlockContract) -> Observation:
        target_path = target.as_posix()
        if contract != self._contract or target_path != contract.target_path:
            raise ContractValidationError("adapter_target_contract_mismatch")
        content_bytes = self._run_root.read_bytes(
            target_path,
            max_bytes=contract.max_target_bytes,
        )
        try:
            content = content_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ContractValidationError("target_must_be_utf8") from exc
        self._observation_count += 1
        return Observation(
            observation_id=f"observation-{self._observation_count:04d}",
            target_path=target_path,
            sha256=hashlib.sha256(content_bytes).hexdigest(),
            size_bytes=len(content_bytes),
            content=content,
            observed_from_disk=True,
        )

    def preview(self, observation: Observation, action: ProposedAction) -> bytes:
        if observation.target_path != self._contract.target_path:
            raise ContractValidationError("repair_observation_target_mismatch")
        if action.action_type != "repair_target_document":
            raise ContractValidationError("preview_requires_repair_action")
        if action.expected_observation_sha256 != observation.sha256:
            raise ContractValidationError("stale_observation_hash")
        replacement = action.replacements[0]
        occurrence_count = observation.content.count(replacement.old_text)
        if occurrence_count != 1:
            raise ContractValidationError(
                f"repair_anchor_count_must_be_one:actual={occurrence_count}"
            )
        changed = observation.content.replace(
            replacement.old_text,
            replacement.new_text,
            1,
        )
        content = changed.encode("utf-8")
        if content == observation.content.encode("utf-8"):
            raise ContractValidationError("repair_preview_has_no_byte_delta")
        if len(content) > self._contract.max_target_bytes:
            raise ContractValidationError("repair_preview_exceeds_maximum_size")
        return content

    def apply(self, observation: Observation, action: ProposedAction) -> SideEffectRecord:
        preview = self.preview(observation, action)
        with self._run_root.parent_fd(self._contract.target_path) as (parent_fd, name):
            current = self._run_root._read_regular_at(
                parent_fd,
                name,
                max_bytes=self._contract.max_target_bytes,
            )
            if hashlib.sha256(current).hexdigest() != observation.sha256:
                raise ContractValidationError("target_changed_before_temp_write")

            temp_name = self._temp_name_factory()
            validate_relative_posix_path(temp_name, "temporary_name")
            if "/" in temp_name:
                raise ContractValidationError("temporary_name_must_be_single_component")
            try:
                temp_fd = os.open(
                    temp_name,
                    os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                    0o600,
                    dir_fd=parent_fd,
                )
            except OSError as exc:
                raise ContractValidationError(f"could_not_create_exclusive_temp:{exc.errno}") from exc
            try:
                if not stat.S_ISREG(os.fstat(temp_fd).st_mode):
                    raise ContractValidationError("temporary_file_not_regular")
                self._run_root._write_all(temp_fd, preview)
                os.fsync(temp_fd)
            except BaseException:
                os.close(temp_fd)
                try:
                    os.unlink(temp_name, dir_fd=parent_fd)
                except FileNotFoundError:
                    pass
                raise
            else:
                os.close(temp_fd)

            try:
                if self._before_final_check is not None:
                    self._before_final_check()
                final_current = self._run_root._read_regular_at(
                    parent_fd,
                    name,
                    max_bytes=self._contract.max_target_bytes,
                )
                if hashlib.sha256(final_current).hexdigest() != observation.sha256:
                    raise ContractValidationError("target_changed_at_final_hash_check")
                os.replace(temp_name, name, src_dir_fd=parent_fd, dst_dir_fd=parent_fd)
                os.fsync(parent_fd)
            except BaseException:
                try:
                    os.unlink(temp_name, dir_fd=parent_fd)
                except FileNotFoundError:
                    pass
                raise

        self._effect_count += 1
        return SideEffectRecord(
            effect_id=f"effect-{self._effect_count:04d}",
            action_id=action.action_id,
            effect_type="target_document_repaired",
            applied=True,
            target_path=self._contract.target_path,
            before_sha256=observation.sha256,
            after_sha256=hashlib.sha256(preview).hexdigest(),
            bytes_written=len(preview),
        )
