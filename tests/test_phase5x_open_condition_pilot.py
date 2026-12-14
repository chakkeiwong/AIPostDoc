from __future__ import annotations

import copy
import importlib.util
from pathlib import Path
from types import SimpleNamespace


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = REPO_ROOT / (
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/"
    "phase5/open_condition_pilot/validate_open_condition_pilot.py"
)


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _validator():
    return _module(VALIDATOR_PATH, "phase5x_open_condition_pilot_validator")


def _builder(validator):
    return _module(
        validator.REPO_ROOT / validator.BUILDER_PATH,
        "phase5x_open_condition_pilot_builder_for_test",
    )


def _proxy_builder(builder, *, contract=None, prompts=None, binding=None):
    packet, live_prompts, live_contract = builder.expected_artifacts()
    return SimpleNamespace(
        expected_artifacts=lambda: (
            packet,
            live_prompts if prompts is None else prompts,
            live_contract if contract is None else contract,
        ),
        build_state=builder.build_state,
        _binding=builder._binding if binding is None else binding,
    )


def test_live_phase5x_pilot_preserves_run_integrity_and_nonclaims() -> None:
    validator = _validator()

    result = validator.validate(preflight=False)

    assert result["accepted"] is True
    assert result["errors"] == []
    assert result["attempt_count"] == 2
    assert result["followup_count"] == 0
    assert result["comparative_score"] is None
    assert result["held_out_status"] is False
    assert result["confirmatory_reuse_forbidden"] is True
    assert {row["condition_id"] for row in result["attempts"]} == {"C0", "C5"}
    assert all(
        row["parse_status"] == "strict_action_accepted"
        for row in result["attempts"]
    )


def test_dependency_binding_drift_fails_closed(monkeypatch) -> None:
    validator = _validator()
    builder = _builder(validator)
    target = builder.CASES_PATH.as_posix()

    def drifted_binding(path: Path):
        value = builder._binding(path)
        if path.as_posix() == target:
            return {**value, "sha256": "0" * 64}
        return value

    monkeypatch.setattr(
        validator,
        "_module",
        lambda _path, _name: _proxy_builder(builder, binding=drifted_binding),
    )

    result = validator.validate(preflight=False)

    assert result["accepted"] is False
    assert f"dependency_binding_mismatch:{target}" in result["errors"]


def test_missing_response_fails_run_integrity(monkeypatch, tmp_path: Path) -> None:
    validator = _validator()
    builder = _builder(validator)
    _, _, contract = builder.expected_artifacts()
    contract = copy.deepcopy(contract)
    contract["response_paths"]["C0"] = (tmp_path / "missing-C0.raw.txt").as_posix()
    proxy = _proxy_builder(builder, contract=contract)
    monkeypatch.setattr(validator, "_module", lambda _path, _name: proxy)
    monkeypatch.setattr(validator, "_load_json", lambda _path: copy.deepcopy(contract))

    result = validator.validate(preflight=False)

    assert result["accepted"] is False
    assert "response_missing:C0" in result["errors"]
    assert next(
        row for row in result["attempts"] if row["condition_id"] == "C0"
    )["parse_status"] == "missing"


def test_duplicate_json_key_is_preserved_as_malformed_result(
    monkeypatch, tmp_path: Path
) -> None:
    validator = _validator()
    builder = _builder(validator)
    _, _, contract = builder.expected_artifacts()
    contract = copy.deepcopy(contract)
    live_response = (
        REPO_ROOT / Path(contract["response_paths"]["C0"])
    ).read_text(encoding="utf-8")
    duplicate_response = live_response.replace(
        '"action_id":', '"action_id": "duplicate-action-id", "action_id":', 1
    )
    response_path = tmp_path / "duplicate-C0.raw.txt"
    response_path.write_text(duplicate_response, encoding="utf-8")
    contract["response_paths"]["C0"] = response_path.as_posix()
    proxy = _proxy_builder(builder, contract=contract)
    monkeypatch.setattr(validator, "_module", lambda _path, _name: proxy)
    monkeypatch.setattr(validator, "_load_json", lambda _path: copy.deepcopy(contract))

    result = validator.validate(preflight=False)
    attempt = next(
        row for row in result["attempts"] if row["condition_id"] == "C0"
    )

    assert result["accepted"] is True
    assert attempt["classification"] == "malformed_complete_response"
    assert attempt["parse_status"] == "malformed_complete_response"
    assert "duplicate_json_key:action_id" in attempt["parse_error"]


def test_prompt_parity_drift_fails_closed(monkeypatch) -> None:
    validator = _validator()
    builder = _builder(validator)
    _, prompts, _ = builder.expected_artifacts()
    prompts = dict(prompts)
    prompts["C0"] += b"\npost-exposure-drift"
    monkeypatch.setattr(
        validator,
        "_module",
        lambda _path, _name: _proxy_builder(builder, prompts=prompts),
    )

    result = validator.validate(preflight=False)

    assert result["accepted"] is False
    assert any(
        error.startswith("binding_mismatch:") and error.endswith("C0_prompt.txt")
        for error in result["errors"]
    )


def test_coordinated_comparative_relabeling_fails_closed(monkeypatch) -> None:
    validator = _validator()
    builder = _builder(validator)
    _, _, contract = builder.expected_artifacts()
    contract = copy.deepcopy(contract)
    contract["comparative_score_authorized"] = True
    proxy = _proxy_builder(builder, contract=contract)
    monkeypatch.setattr(validator, "_module", lambda _path, _name: proxy)
    monkeypatch.setattr(validator, "_load_json", lambda _path: copy.deepcopy(contract))

    result = validator.validate(preflight=False)

    assert result["accepted"] is False
    assert "comparative_score_must_be_false" in result["errors"]
