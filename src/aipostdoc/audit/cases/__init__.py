from __future__ import annotations

from typing import Protocol

from aipostdoc.audit.adapters import StageAdapter
from aipostdoc.audit.contracts import EvidenceContract
from aipostdoc.audit.domain import WorkflowStage


class CasePlugin(Protocol):
    plugin_id: str
    paper_id: str
    paper_title: str
    evidence_contract: EvidenceContract

    def adapter_for(self, stage: WorkflowStage) -> StageAdapter: ...


class CaseRegistry:
    def __init__(self) -> None:
        self._plugins: dict[str, CasePlugin] = {}

    def register(self, plugin: CasePlugin) -> None:
        if plugin.plugin_id in self._plugins:
            raise ValueError(f"duplicate_case_plugin:{plugin.plugin_id}")
        self._plugins[plugin.plugin_id] = plugin

    def resolve(self, plugin_id: str) -> CasePlugin:
        try:
            return self._plugins[plugin_id]
        except KeyError as exc:
            raise ValueError(f"unknown_case_plugin:{plugin_id}") from exc

    def plugin_ids(self) -> tuple[str, ...]:
        return tuple(sorted(self._plugins))


def default_case_registry() -> CaseRegistry:
    from aipostdoc.audit.cases.aguiar_gopinath import AguiarGopinathPlugin
    from aipostdoc.audit.cases.bgs_legacy import BGSLegacyPlugin
    from aipostdoc.audit.cases.born_pfeifer import BornPfeiferPlugin

    registry = CaseRegistry()
    registry.register(BGSLegacyPlugin())
    registry.register(BornPfeiferPlugin())
    registry.register(AguiarGopinathPlugin())
    return registry

__all__ = ["CasePlugin", "CaseRegistry", "default_case_registry"]
