"""Target-neutral Audit-Replicate controller core.

The legacy :mod:`aipostdoc.audit_replicate` module remains the compatibility
surface while commands migrate to this package.
"""

from aipostdoc.audit.contracts import EvidenceContract, StageRequest, StageResult
from aipostdoc.audit.domain import (
    ArtifactRecord,
    EvidenceClass,
    ScientificOutcome,
    WorkflowStage,
)
from aipostdoc.audit.store import AuditRunStore
from aipostdoc.audit.reporting import build_run_report, write_run_report
from aipostdoc.audit.workflow import AuditWorkflow

__all__ = [
    "ArtifactRecord",
    "AuditRunStore",
    "AuditWorkflow",
    "EvidenceClass",
    "EvidenceContract",
    "ScientificOutcome",
    "StageRequest",
    "StageResult",
    "WorkflowStage",
    "build_run_report",
    "write_run_report",
]
