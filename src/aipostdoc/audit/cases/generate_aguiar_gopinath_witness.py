from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

from aipostdoc.audit.cases.aguiar_gopinath import (
    MOMENT_NAMES,
    WITNESS_PATH,
    canonical_json_bytes,
)


ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / (
    "docs/AIpostdoc/literature/"
    "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
    "08_foundation_model/runs/table5_theoretical_point_moments_2026_07_15/"
    "decision_rule_v1"
)
SOURCE_FILES = (
    "decision_rule_manifest.json",
    "extraction_validation.json",
    "grid_convergence_ledger.json",
    "table5_point_moments.json",
)


def _read(name: str) -> dict:
    return json.loads((SOURCE / name).read_text(encoding="utf-8"))


def build_witness() -> dict:
    decision = _read("decision_rule_manifest.json")
    validation = _read("extraction_validation.json")
    grid = _read("grid_convergence_ledger.json")
    point = _read("table5_point_moments.json")
    return {
        "schema_version": "audit_aguiar_gopinath_witness.v1",
        "moment_names": list(MOMENT_NAMES),
        "provenance": {
            "source_directory": str(SOURCE.relative_to(ROOT)),
            "source_evidence_class": "accepted_preserved_dynare5_decision_rule_no_model_execution",
            "generation_operation": "compact_read_only_promotion_no_model_execution",
        },
        "source_artifact_sha256": {
            name: hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()
            for name in SOURCE_FILES
        },
        "reproducibility_scope": {
            "raw_mat_extraction_reproducible_from_bundle": False,
            "raw_mat_reason": "large ignored MAT and stored simulation paths are not bundled",
            "extracted_matrix_replay_reproducible_from_bundle": True,
            "spectral_point_moment_replay_reproducible_from_bundle": True,
            "upstream_recurrence_and_cross_seed_checks": "preserved accepted evidence, not rerun from bundle",
        },
        "source": decision["source"],
        "metadata": decision["metadata"],
        "mu_g_status": decision["mu_g_status"],
        "decision_rule": decision["decision_rule"],
        "augmented_state": decision["augmented_state"],
        "upstream_validation": {
            "accepted": validation["accepted"],
            "recurrence": validation["recurrence"],
            "cross_seed_identity": validation["cross_seed_identity"],
            "augmented_covariance": validation["augmented_covariance"],
            "static_surface": validation["static_surface"],
            "grid_convergence_accepted": validation["grid_convergence_accepted"],
            "final_grid_size": validation["final_grid_size"],
        },
        "grid_ledger": grid,
        "moments": point["moments"],
        "comparisons": point["comparisons"],
        "nonclaims": point["nonclaims"],
    }


def main() -> int:
    payload = build_witness()
    WITNESS_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary = WITNESS_PATH.with_suffix(".tmp")
    temporary.write_bytes(canonical_json_bytes(payload))
    os.replace(temporary, WITNESS_PATH)
    print(hashlib.sha256(WITNESS_PATH.read_bytes()).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
