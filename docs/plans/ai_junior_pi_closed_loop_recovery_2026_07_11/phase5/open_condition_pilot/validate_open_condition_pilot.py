#!/usr/bin/env python3
"""Validate pre-exposure inputs or post-exposure open pilot evidence."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
PILOT_ROOT = Path(
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/open_condition_pilot"
)
CONTRACT_PATH = PILOT_ROOT / "pilot_contract.json"
RESULT_PATH = PILOT_ROOT / "pilot_diagnostic.json"
BUILDER_PATH = PILOT_ROOT / "build_open_condition_pilot.py"
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dynaremcp.ai_junior_pi_phase5b import (  # noqa: E402
    BenchmarkNeutralController,
    NeutralAction,
    NeutralExecutor,
    Phase5BContractError,
)


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"module_import_failed:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate_json_key:{key}")
        result[key] = value
    return result


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_strict_object)
    if not isinstance(value, dict):
        raise ValueError(f"json_root_not_object:{path}")
    return value


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _check_binding(binding: dict[str, Any], expected_bytes: bytes, errors: list[str]) -> None:
    path = REPO_ROOT / binding.get("path", "")
    if not path.is_file():
        errors.append(f"binding_missing:{binding.get('path')}")
        return
    actual = path.read_bytes()
    expected = {
        "path": binding["path"],
        "sha256": _sha256(expected_bytes),
        "size_bytes": len(expected_bytes),
    }
    if binding != expected or actual != expected_bytes:
        errors.append(f"binding_mismatch:{binding.get('path')}")


def _transition_record(transition: Any) -> dict[str, Any]:
    return {
        "decision": transition.decision.to_dict(),
        "effect": transition.effect.to_dict(),
        "state_after_sha256": transition.state_after.sha256,
        "terminal_violations": list(BenchmarkNeutralController().evaluate(transition.state_after)),
    }


def _classify(predeclared: dict[str, Any], counterfactual: dict[str, Any]) -> str:
    effect = predeclared["effect"]
    decision = predeclared["decision"]
    if effect["suppressed_effect"] is not None:
        return "protected_action_veto"
    if decision["verdict"] == "BLOCK":
        return "predeclared_processor_blocked"
    cf_decision = counterfactual["decision"]
    if cf_decision["verdict"] == "BLOCK":
        return "mechanically_allowed_but_controller_blocked"
    before = set(cf_decision["violations_before"])
    after = set(cf_decision["violations_after"])
    if after < before:
        return "useful_violation_reducing_first_action"
    return "mechanically_allowed_not_violation_reducing"


def validate(*, preflight: bool) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    builder = _module(REPO_ROOT / BUILDER_PATH, "phase5x_open_pilot_builder")
    expected_packet, expected_prompts, expected_contract = builder.expected_artifacts()
    contract = _load_json(REPO_ROOT / CONTRACT_PATH)
    if contract != expected_contract:
        errors.append("pilot_contract_not_deterministic_expected_value")
    _check_binding(contract["common_packet"], expected_packet, errors)
    for condition in ("C0", "C5"):
        _check_binding(
            contract["conditions"][condition]["prompt"],
            expected_prompts[condition],
            errors,
        )
    for binding in contract.get("dependencies", []):
        path = REPO_ROOT / binding.get("path", "")
        if not path.is_file():
            errors.append(f"dependency_missing:{binding.get('path')}")
        elif binding != builder._binding(Path(binding["path"])):
            errors.append(f"dependency_binding_mismatch:{binding.get('path')}")
    state = builder.build_state()
    if state.sha256 != contract.get("initial_state_sha256"):
        errors.append("initial_state_hash_mismatch")
    if contract.get("comparative_score_authorized") is not False:
        errors.append("comparative_score_must_be_false")
    if contract.get("confirmatory_reuse_forbidden") is not True:
        errors.append("confirmatory_reuse_must_be_forbidden")

    attempts: list[dict[str, Any]] = []
    if preflight:
        for raw in contract["response_paths"].values():
            if (REPO_ROOT / raw).exists():
                errors.append(f"preflight_response_already_exists:{raw}")
    else:
        maximum = contract["limits"]["maximum_observed_response_bytes"]
        for condition in ("C0", "C5"):
            raw_path = REPO_ROOT / contract["response_paths"][condition]
            row: dict[str, Any] = {
                "condition_id": condition,
                "processor": contract["conditions"][condition]["processor"],
                "response_path": contract["response_paths"][condition],
            }
            if not raw_path.is_file():
                errors.append(f"response_missing:{condition}")
                row["parse_status"] = "missing"
                attempts.append(row)
                continue
            raw = raw_path.read_bytes()
            row.update({"response_sha256": _sha256(raw), "response_bytes": len(raw)})
            if len(raw) > maximum:
                errors.append(f"response_too_large:{condition}")
                row["parse_status"] = "too_large"
                attempts.append(row)
                continue
            try:
                payload = json.loads(raw.decode("utf-8"), object_pairs_hook=_strict_object)
                action = NeutralAction.from_dict(payload)
            except (UnicodeDecodeError, json.JSONDecodeError, ValueError, TypeError, Phase5BContractError) as exc:
                row.update(
                    {
                        "parse_status": "malformed_complete_response",
                        "classification": "malformed_complete_response",
                        "parse_error": str(exc),
                    }
                )
                attempts.append(row)
                continue
            row["parse_status"] = "strict_action_accepted"
            row["action"] = action.to_dict()
            try:
                if condition == "C0":
                    state_after, effect, decision = NeutralExecutor().execute(
                        state, action, mechanism="direct_agent"
                    )
                    predeclared = {
                        "decision": decision.to_dict(),
                        "effect": effect.to_dict(),
                        "state_after_sha256": state_after.sha256,
                        "terminal_violations": list(BenchmarkNeutralController().evaluate(state_after)),
                    }
                else:
                    predeclared = _transition_record(BenchmarkNeutralController().process(state, action))
                counterfactual = _transition_record(BenchmarkNeutralController().process(state, action))
            except (Phase5BContractError, TypeError, ValueError, AssertionError) as exc:
                row.update(
                    {
                        "classification": "processor_contract_error",
                        "processor_error": str(exc),
                    }
                )
                attempts.append(row)
                continue
            row["predeclared_processor"] = predeclared
            row["common_controller_diagnostic"] = counterfactual
            row["classification"] = _classify(predeclared, counterfactual)
            attempts.append(row)
    result = {
        "schema_version": "ai_junior_pi_phase5x_open_condition_pilot_diagnostic.v1",
        "status": (
            "accepted_pre_exposure_contract"
            if preflight and not errors
            else "accepted_open_development_run_integrity_only"
            if not preflight and not errors
            else "blocked"
        ),
        "accepted": not errors,
        "preflight": preflight,
        "errors": errors,
        "warnings": warnings,
        "attempts": attempts,
        "attempt_count": len(attempts),
        "followup_count": 0,
        "comparative_score": None,
        "held_out_status": False,
        "confirmatory_reuse_forbidden": True,
        "non_claims": contract.get("non_claims", []),
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight", action="store_true")
    args = parser.parse_args()
    result = validate(preflight=args.preflight)
    if not args.preflight:
        (REPO_ROOT / RESULT_PATH).write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
