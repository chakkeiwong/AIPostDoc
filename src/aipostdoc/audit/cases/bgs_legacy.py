from __future__ import annotations

import importlib
from typing import Any, Callable

from aipostdoc import REPO_ROOT
from aipostdoc.audit.adapters import ReviewedEvidenceAdapter
from aipostdoc.audit.compatibility import LEGACY_PUBLIC_FUNCTIONS
from aipostdoc.audit.contracts import EvidenceContract
from aipostdoc.audit.domain import EvidenceClass, ScientificOutcome, WorkflowStage


class LegacyBGSFacade:
    """Bounded resolver for the unchanged historical public controller API."""

    public_function_names = LEGACY_PUBLIC_FUNCTIONS

    @staticmethod
    def resolve(name: str) -> Callable[..., Any]:
        if name not in LEGACY_PUBLIC_FUNCTIONS:
            raise ValueError(f"unknown_legacy_public_function:{name}")
        module = importlib.import_module("aipostdoc.audit_replicate")
        function = getattr(module, name)
        if not callable(function):
            raise TypeError(f"legacy_public_function_not_callable:{name}")
        return function


class BGSLegacyPlugin:
    plugin_id = "bgs-legacy-reviewed-v1"
    paper_id = "BGS"
    paper_title = "A Structural Investigation of Quantitative Easing"
    nonclaims = (
        "not_fresh_bgs_replication",
        "not_exact_author_runtime_identity",
        "not_product_ready",
    )
    evidence_contract = EvidenceContract(
        question="Can the accepted BGS forensic reconstruction traverse the generic core?",
        baseline="Unchanged validated legacy BGS controller and D447 close evidence",
        primary_criterion="Generic stages preserve the accepted limited evidence class",
        veto_diagnostics=("legacy_source_hash_mismatch",),
        explanatory_diagnostics=("legacy_compatibility_test_count",),
        nonclaims=nonclaims,
        artifact_roles=("legacy_reviewed_receipt",),
        completion_outcome=ScientificOutcome.BEST_AVAILABLE_RECONSTRUCTION,
    )
    sources = {
        "legacy_close_record": REPO_ROOT
        / "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_mathdevmcp_audit_close_record_d447.md",
        "legacy_committee_report": REPO_ROOT
        / "docs/AIpostdoc/finalBGS/archive/2026_08_12/bgs_final_committee_report_d447.pdf",
    }

    def adapter_for(self, stage: WorkflowStage) -> ReviewedEvidenceAdapter:
        return ReviewedEvidenceAdapter(
            adapter_id=f"{self.plugin_id}-{stage.value}",
            stage=stage,
            sources=self.sources,
            diagnostics={
                "migration_class": "legacy_reviewed_evidence_compatibility",
                "legacy_public_function_count": len(LEGACY_PUBLIC_FUNCTIONS),
            },
            nonclaims=self.nonclaims,
            evidence_class=EvidenceClass.REVIEWED_EXISTING_EVIDENCE,
        )
