from __future__ import annotations

from typing import Protocol, runtime_checkable

from aipostdoc.audit.contracts import StageRequest, StageResult


@runtime_checkable
class StageAdapter(Protocol):
    adapter_id: str
    replay_safe: bool

    def execute(self, request: StageRequest) -> StageResult: ...


class CorpusAdapter(StageAdapter, Protocol):
    """Consumes a declared local corpus without granting claim authority."""


class ResearchAdapter(StageAdapter, Protocol):
    """Produces bounded scientific evidence under a frozen stage request."""


class RuntimeAdapter(StageAdapter, Protocol):
    """Runs one declared computation and reports process/numerical diagnostics."""


class PackageAdapter(StageAdapter, Protocol):
    """Reads and validates an already produced evidence package."""
