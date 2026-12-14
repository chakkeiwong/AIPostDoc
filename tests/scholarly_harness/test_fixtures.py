from pathlib import Path

from aipostdoc.scholarly_harness.fixtures import validate_h0_fixture_freeze


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness"


def test_h0_fixture_freeze_passes() -> None:
    result = validate_h0_fixture_freeze(FIXTURES)
    assert result.accepted, result.errors
    assert result.details["case_count"] == 12
    assert result.details["heldout_count"] == 4
    assert result.details["clean_control_count"] == 2

