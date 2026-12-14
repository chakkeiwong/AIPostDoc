from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from aipostdoc.audit.cases.aguiar_gopinath import (
    MOMENT_NAMES,
    WitnessValidationError,
    load_witness,
    replay_witness,
    validate_witness,
)


ROOT = Path(__file__).resolve().parents[1]
SCOPE_CERTIFICATE = (
    ROOT
    / "docs/AIpostdoc/audit_replicate_controller/"
    "aguiar_gopinath_milestone14_clean_checkout_scope.json"
)


def test_compact_witness_validates_without_raw_mat() -> None:
    witness = load_witness()
    validated = validate_witness(witness)
    assert validated["spectral_radius"] == pytest.approx(0.982826319371965)
    assert validated["lyapunov_residual"] < 1e-12
    assert witness["reproducibility_scope"] == {
        "extracted_matrix_replay_reproducible_from_bundle": True,
        "raw_mat_extraction_reproducible_from_bundle": False,
        "raw_mat_reason": "large ignored MAT and stored simulation paths are not bundled",
        "spectral_point_moment_replay_reproducible_from_bundle": True,
        "upstream_recurrence_and_cross_seed_checks": (
            "preserved accepted evidence, not rerun from bundle"
        ),
    }


def test_compact_witness_replays_full_grid_and_ten_moments() -> None:
    result = replay_witness()
    assert result["accepted"] is True
    assert result["evidence_class"] == "reviewed_existing_evidence"
    assert [row["grid_size"] for row in result["grid_ledger"]] == [512, 1024, 2048, 4096]
    assert set(result["moments"]) == set(MOMENT_NAMES)
    assert result["moments"]["sigma_y"] == pytest.approx(2.39886847516745, abs=1e-12)
    assert result["upstream_recurrence_replayed"] is False
    assert result["upstream_cross_seed_identity_replayed"] is False
    assert result["raw_mat_extraction_reproducible_from_bundle"] is False


def test_compact_witness_matrix_tamper_fails_closed() -> None:
    witness = copy.deepcopy(load_witness())
    witness["decision_rule"]["ghx"][15][0] += 0.01
    with pytest.raises(WitnessValidationError, match="augmented_transition"):
        replay_witness(witness)


def test_compact_witness_cannot_promote_raw_extraction_scope() -> None:
    witness = copy.deepcopy(load_witness())
    witness["reproducibility_scope"]["raw_mat_extraction_reproducible_from_bundle"] = True
    with pytest.raises(WitnessValidationError, match="raw_mat_scope"):
        replay_witness(witness)


def test_milestone14_clean_checkout_scope_matches_runtime_replay() -> None:
    certificate = json.loads(SCOPE_CERTIFICATE.read_text(encoding="utf-8"))
    result = replay_witness()
    assert certificate["schema_version"] == (
        "audit_replicate_aguiar_gopinath_clean_checkout_scope.v1"
    )
    assert certificate["status"] == "tracked_derived_replay_only"
    assert certificate["replayable_from_tracked_git"] == [
        "decision_rule_matrix_identity_internal_to_compact_witness",
        "stability_and_lyapunov_checks_from_compact_witness",
        "spectral_grid_512_1024_2048_4096",
        "ten_table5_point_moments_from_compact_witness",
    ]
    assert certificate["not_replayable_from_tracked_git"] == [
        "raw_mat_extraction",
        "99999_transition_recurrence",
        "ten_seed_decision_rule_identity",
    ]
    assert result["raw_mat_extraction_reproducible_from_bundle"] is False
    assert result["upstream_recurrence_replayed"] is False
    assert result["upstream_cross_seed_identity_replayed"] is False
