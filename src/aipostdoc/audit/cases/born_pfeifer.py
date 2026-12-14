from __future__ import annotations

from pathlib import Path

from aipostdoc.audit.cases.reviewed_package import ReviewedPackagePlugin
from aipostdoc.audit.contracts import EvidenceContract
from aipostdoc.audit.domain import ScientificOutcome


WITNESS = Path(__file__).with_name("data") / "born_pfeifer_reviewed_package_witness.json"
WITNESS_SHA256 = "a9e80157d1478b35ba8ed982d6ace40a4650171c4fc2e0b2fcdcbc6875ef3129"
NONCLAIMS = (
    "not_fresh_born_pfeifer_execution",
    "not_exact_author_runtime_replication",
    "not_final_scientific_truth",
    "not_product_ready",
    "not_current_full_package_manifest_closure",
)


class BornPfeiferPlugin(ReviewedPackagePlugin):
    def __init__(self) -> None:
        super().__init__(
            plugin_id="born-pfeifer-reviewed-v1",
            paper_id="born-pfeifer-2018",
            paper_title="The New Keynesian Wage Phillips Curve: Calvo vs. Rotemberg",
            witness_path=WITNESS,
            witness_sha256=WITNESS_SHA256,
            nonclaims=NONCLAIMS,
            evidence_contract=EvidenceContract(
                question="Can the reviewed Born-Pfeifer reconstruction traverse one generic workflow?",
                baseline="Accepted reviewed Table 2 and Table 4 package",
                primary_criterion=(
                    "Scientific, numerical, and reader package files retain reviewed hashes; "
                    "later administrative runbook drift is disclosed"
                ),
                veto_diagnostics=(
                    "scientific_package_file_hash_mismatch",
                    "reader_package_file_hash_mismatch",
                ),
                explanatory_diagnostics=(
                    "package_artifact_count",
                    "administrative_runbook_drift",
                ),
                nonclaims=NONCLAIMS,
                artifact_roles=("reviewed_package_stage_receipt",),
                completion_outcome=ScientificOutcome.BEST_AVAILABLE_RECONSTRUCTION,
            ),
        )
