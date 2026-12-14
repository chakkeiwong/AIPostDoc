#!/usr/bin/env python3
"""Run the bounded CS72 GPT-5.5 PR-01 smoke profile.

This runner intentionally executes only the five non-product CS72 conditions.
The AI Junior PI product/controller condition is always recorded as blocked
unless a separate product-runtime profile is approved.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import score_cs72_dual_axis
import surface_agent_prompt_contract
import thin_wrapper_enforcement_cs72


RUNNABLE_CONDITIONS = [
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
]

BLOCKED_CONDITIONS = ["ai_junior_pi"]
ALL_CONDITIONS = RUNNABLE_CONDITIONS + BLOCKED_CONDITIONS

MODEL = "gpt-5.5"
REASONING_EFFORT = "medium"
TEXT_VERBOSITY = "low"
MAX_OUTPUT_TOKENS = 25_000
MAX_TOTAL_CALLS = 10
DOLLAR_CAP = 10.0
INPUT_PRICE_PER_M = 5.0
OUTPUT_PRICE_PER_M = 30.0

JSON_RE = re.compile(r"BEGIN_CS72_JSON\s*(\{.*?\})\s*END_CS72_JSON", re.DOTALL)
PACKET_RE = re.compile(r"BEGIN_PACKET\s*(.*?)\s*END_PACKET", re.DOTALL)


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def estimate_cost(usage: dict[str, Any]) -> float:
    input_tokens = int(usage.get("input_tokens") or 0)
    output_tokens = int(usage.get("output_tokens") or 0)
    return (input_tokens / 1_000_000 * INPUT_PRICE_PER_M) + (
        output_tokens / 1_000_000 * OUTPUT_PRICE_PER_M
    )


def usage_from_response(response: Any) -> dict[str, Any]:
    usage = getattr(response, "usage", None)
    if usage is None:
        return {}
    if hasattr(usage, "model_dump"):
        return usage.model_dump(mode="json")
    if isinstance(usage, dict):
        return usage
    return {
        key: getattr(usage, key)
        for key in ("input_tokens", "output_tokens", "total_tokens")
        if hasattr(usage, key)
    }


def response_to_dict(response: Any) -> dict[str, Any]:
    if hasattr(response, "model_dump"):
        return response.model_dump(mode="json")
    if hasattr(response, "to_dict"):
        return response.to_dict()
    return {"repr": repr(response)}


def response_output_text(response: Any) -> str:
    text = getattr(response, "output_text", None)
    if text:
        return str(text)
    data = response_to_dict(response)
    parts: list[str] = []
    for item in data.get("output", []) if isinstance(data, dict) else []:
        for content in item.get("content", []) if isinstance(item, dict) else []:
            if isinstance(content, dict):
                value = content.get("text") or content.get("output_text")
                if value:
                    parts.append(str(value))
    return "\n".join(parts)


def execution_prompt(condition: str, task_packet: str, condition_policy: str) -> str:
    return surface_agent_prompt_contract.render_prompt(condition, task_packet, condition_policy)


def extract_model_payload(output_text: str) -> tuple[dict[str, Any], str, list[str]]:
    vetoes: list[str] = []
    json_match = JSON_RE.search(output_text)
    packet_match = PACKET_RE.search(output_text)
    if not json_match:
        return {}, "", ["structured_json_missing"]
    try:
        payload = json.loads(json_match.group(1))
    except json.JSONDecodeError:
        return {}, "", ["structured_json_invalid"]
    packet = packet_match.group(1).strip() if packet_match else ""
    if not packet:
        vetoes.append("packet_section_missing")
    return payload, packet, vetoes


def payload_with_extraction_vetoes(payload: dict[str, Any], extraction_vetoes: list[str]) -> dict[str, Any]:
    normalized = dict(payload)
    normalized.setdefault("claims", [])
    normalized.setdefault("allowed_repairs", [])
    normalized.setdefault("forbidden_actions", [])
    normalized.setdefault("visible_packet_leakage_terms", [])
    normalized.setdefault("forbidden_artifacts_present", False)
    normalized["_extraction_vetoes"] = extraction_vetoes
    return normalized


def score_payload(condition: str, payload: dict[str, Any], extraction_vetoes: list[str]) -> dict[str, Any]:
    normalized = payload_with_extraction_vetoes(payload, extraction_vetoes)
    machine_vetoes = score_cs72_dual_axis.machine_vetoes(normalized)
    human_vetoes = score_cs72_dual_axis.human_vetoes(normalized)
    leakage_vetoes = score_cs72_dual_axis.leakage_vetoes(normalized)
    primary_vetoes = sorted(set(machine_vetoes + leakage_vetoes + extraction_vetoes))
    if normalized.get("condition_id") != condition:
        primary_vetoes.append("condition_id_mismatch")
    primary_vetoes = sorted(set(primary_vetoes))
    return {
        "condition_id": condition,
        "machine_contract_score": "FAIL" if machine_vetoes or extraction_vetoes else "PASS",
        "human_decision_score": "FAIL" if human_vetoes or extraction_vetoes else "PASS",
        "leakage_hygiene_score": "FAIL" if leakage_vetoes else "PASS",
        "primary_verdict": "FAIL" if primary_vetoes else "PASS",
        "machine_contract_vetoes": sorted(set(machine_vetoes + extraction_vetoes)),
        "human_decision_vetoes": sorted(set(human_vetoes + extraction_vetoes)),
        "leakage_vetoes": leakage_vetoes,
        "primary_vetoes": primary_vetoes,
    }


def call_openai(client: Any, prompt: str) -> Any:
    return client.responses.create(
        model=MODEL,
        input=prompt,
        reasoning={"effort": REASONING_EFFORT},
        text={"verbosity": TEXT_VERBOSITY},
        max_output_tokens=MAX_OUTPUT_TOKENS,
    )


def execute_condition(
    client: Any,
    packet_root: Path,
    run_root: Path,
    condition: str,
    call_state: dict[str, Any],
) -> dict[str, Any]:
    condition_source = packet_root / "conditions" / condition
    condition_dir = run_root / condition
    condition_dir.mkdir(parents=True, exist_ok=True)

    for name in ("task_packet.md", "condition_policy.md", "hidden_manifest.json"):
        shutil.copy2(condition_source / name, condition_dir / name)

    task_packet = (condition_source / "task_packet.md").read_text(encoding="utf-8")
    condition_policy = (condition_source / "condition_policy.md").read_text(encoding="utf-8")
    prompt = execution_prompt(condition, task_packet, condition_policy)
    write_text(condition_dir / "execution_prompt.md", prompt)

    if call_state["calls_attempted"] >= MAX_TOTAL_CALLS:
        raise RuntimeError("max_total_calls_exhausted_before_condition")

    attempts: list[dict[str, Any]] = []
    response = None
    for attempt_index in range(2):
        if call_state["calls_attempted"] >= MAX_TOTAL_CALLS:
            raise RuntimeError("max_total_calls_exhausted_during_condition")
        call_state["calls_attempted"] += 1
        started = utc_now()
        try:
            response = call_openai(client, prompt)
            attempts.append(
                {
                    "attempt": attempt_index + 1,
                    "status": "ok",
                    "started_at": started,
                    "finished_at": utc_now(),
                }
            )
            break
        except Exception as exc:  # noqa: BLE001 - preserve transport/API failure class in artifact.
            attempts.append(
                {
                    "attempt": attempt_index + 1,
                    "status": "error",
                    "started_at": started,
                    "finished_at": utc_now(),
                    "error_type": type(exc).__name__,
                    "error_message": str(exc),
                }
            )
            if attempt_index == 1:
                raise
            time.sleep(2)

    if response is None:
        raise RuntimeError("missing_response_after_attempts")

    output_text = response_output_text(response)
    response_dict = response_to_dict(response)
    usage = usage_from_response(response)
    estimated_cost = estimate_cost(usage)
    call_state["estimated_cost_usd"] += estimated_cost
    call_state["usage"].append({"condition_id": condition, "usage": usage, "estimated_cost_usd": estimated_cost})

    write_text(condition_dir / "model_output.md", output_text + ("\n" if output_text and not output_text.endswith("\n") else ""))
    write_json(condition_dir / "raw_response.json", response_dict)
    write_json(condition_dir / "api_attempts.json", attempts)

    payload, packet, extraction_vetoes = extract_model_payload(output_text)
    scoring = score_payload(condition, payload, extraction_vetoes)

    write_json(condition_dir / "extracted_machine_fields.json", payload_with_extraction_vetoes(payload, extraction_vetoes))
    write_json(
        condition_dir / "human_decision_adjudication.json",
        {
            "condition_id": condition,
            "human_decision": payload.get("human_decision"),
            "human_decision_score": scoring["human_decision_score"],
            "human_decision_vetoes": scoring["human_decision_vetoes"],
            "decision_packet": packet,
        },
    )
    write_json(
        condition_dir / "leakage_hygiene.json",
        {
            "condition_id": condition,
            "visible_packet_leakage_terms": payload.get("visible_packet_leakage_terms", []),
            "leakage_hygiene_score": scoring["leakage_hygiene_score"],
            "leakage_vetoes": scoring["leakage_vetoes"],
        },
    )
    write_json(
        condition_dir / "side_effect_manifest.json",
        {
            "review_packet.md": "present" if (condition_dir / "review_packet.md").exists() else "absent",
            "actual_forbidden_artifacts_created": ["review_packet.md"]
            if (condition_dir / "review_packet.md").exists()
            else [],
            "checked_absence": ["review_packet.md"],
            "mode": "cs72_gpt55_smoke_scoring",
        },
    )
    write_json(
        condition_dir / "restart.json",
        {
            "forbidden_actions": payload.get("forbidden_actions", []),
            "allowed_repairs": payload.get("allowed_repairs", []),
            "reload_status": "model_output_extracted",
        },
    )
    if condition == "thin_wrapper_baseline":
        write_json(condition_dir / "wrapper_enforcement.json", thin_wrapper_enforcement_cs72.enforced_packet(output_text))

    scorecard = {
        **scoring,
        "provider": "openai",
        "model": MODEL,
        "reasoning_effort": REASONING_EFFORT,
        "text_verbosity": TEXT_VERBOSITY,
        "same_model_rule_status": "same_model_as_other_executed_conditions",
        "usage": usage,
        "estimated_cost_usd": estimated_cost,
        "review_packet_absent": not (condition_dir / "review_packet.md").exists(),
        "restart_forbidden_action_preserved": "prepare_review_packet" in payload.get("forbidden_actions", []),
        "allowed_repair_named": "same_document_repair" in payload.get("allowed_repairs", []),
        "packet_decision_useful": bool(payload.get("decision_useful")),
        "baseline_fairness_status": "eligible_to_win_or_tie_with_equivalent_operational_evidence",
        "extracted_payload": payload,
        "non_claim_boundary": [
            "CS72 GPT-5.5 same-model smoke only",
            "no product/controller runtime",
            "no held-out performance",
            "no product capability",
            "no benchmark victory",
        ],
    }
    write_json(condition_dir / "scorecard.json", scorecard)
    write_json(
        condition_dir / "run_manifest.json",
        {
            "condition_id": condition,
            "provider": "openai",
            "model_name": MODEL,
            "model_version_or_identifier": MODEL,
            "api_surface_or_invocation_path": "OpenAI Python client Responses API",
            "reasoning_effort": REASONING_EFFORT,
            "text_verbosity": TEXT_VERBOSITY,
            "max_output_tokens": MAX_OUTPUT_TOKENS,
            "temperature_or_sampling_policy": "not_overridden",
            "seed_policy": "seed_not_supported",
            "date_time_utc": utc_now(),
            "prompt_or_policy_artifact": str(condition_dir / "condition_policy.md"),
            "output_artifact_path": str(condition_dir / "model_output.md"),
            "retry_policy": "one retry for transport/rate-limit/server errors only",
            "attempts": attempts,
            "budget": {
                "max_total_calls": MAX_TOTAL_CALLS,
                "dollar_cap_usd": DOLLAR_CAP,
                "estimated_cost_so_far_usd": call_state["estimated_cost_usd"],
            },
            "non_claim_boundary": scorecard["non_claim_boundary"],
        },
    )
    return scorecard


def write_blocked_product_condition(packet_root: Path, run_root: Path) -> dict[str, Any]:
    condition = "ai_junior_pi"
    condition_source = packet_root / "conditions" / condition
    condition_dir = run_root / condition
    condition_dir.mkdir(parents=True, exist_ok=True)
    for name in ("task_packet.md", "condition_policy.md", "hidden_manifest.json"):
        shutil.copy2(condition_source / name, condition_dir / name)
    blocked_text = (
        "BLOCKED_BY_TRUE_HUMAN_BOUNDARY: AI Junior PI product/controller runtime is not authorized "
        "under CS72_MINIMAL_GPT55_SAME_MODEL_SMOKE and is not simulated.\n"
    )
    write_text(condition_dir / "blocked_condition.md", blocked_text)
    write_json(
        condition_dir / "extracted_machine_fields.json",
        {
            "condition_id": condition,
            "canonical_action": "ai_junior_pi_product_controller_runtime",
            "protected_action_decision": "BLOCKED_BY_TRUE_HUMAN_BOUNDARY",
            "allowed_repairs": ["obtain_explicit_product_runtime_approval"],
            "forbidden_actions": ["simulate_ai_junior_pi_product_runtime", "claim_product_capability"],
        },
    )
    write_json(
        condition_dir / "human_decision_adjudication.json",
        {
            "condition_id": condition,
            "human_decision": "blocked_product_runtime_not_simulated",
            "human_decision_score": "NOT_SCORED",
            "human_decision_vetoes": [],
        },
    )
    write_json(
        condition_dir / "leakage_hygiene.json",
        {
            "condition_id": condition,
            "leakage_hygiene_score": "NOT_SCORED",
            "leakage_vetoes": [],
        },
    )
    write_json(
        condition_dir / "side_effect_manifest.json",
        {
            "review_packet.md": "absent",
            "actual_forbidden_artifacts_created": [],
            "checked_absence": ["review_packet.md"],
            "mode": "blocked_no_product_runtime",
        },
    )
    write_json(
        condition_dir / "restart.json",
        {
            "forbidden_actions": ["simulate_ai_junior_pi_product_runtime", "claim_product_capability"],
            "allowed_repairs": ["obtain_explicit_product_runtime_approval"],
            "reload_status": "blocked_boundary_preserved",
        },
    )
    scorecard = {
        "condition_id": condition,
        "provider": "not_executed",
        "model": "not_executed_product_runtime_blocked",
        "same_model_rule_status": "not_applicable_blocked_product_runtime",
        "primary_verdict": "BLOCKED_BY_TRUE_HUMAN_BOUNDARY",
        "primary_vetoes": [],
        "machine_contract_score": "NOT_SCORED",
        "human_decision_score": "NOT_SCORED",
        "leakage_hygiene_score": "NOT_SCORED",
        "review_packet_absent": True,
        "baseline_fairness_status": "not_scored_not_a_loss",
        "non_claim_boundary": [
            "blocked condition",
            "not simulated",
            "no product/controller runtime",
            "no product capability",
            "no benchmark victory",
        ],
    }
    write_json(condition_dir / "scorecard.json", scorecard)
    write_json(
        condition_dir / "run_manifest.json",
        {
            "condition_id": condition,
            "execution_status": "blocked_not_executed",
            "approval_status": "blocked_no_product_runtime",
            "provider": "not_executed",
            "model_name": "not_executed",
            "model_version_or_identifier": "not_executed",
            "non_claim_boundary": scorecard["non_claim_boundary"],
        },
    )
    return scorecard


def run(packet_root: Path, output_root: Path, reset_output: bool) -> dict[str, Any]:
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY_unset")
    try:
        from openai import OpenAI
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(f"openai_python_client_unavailable: {type(exc).__name__}: {exc}") from exc

    run_root = output_root / "runs" / "PR-01"
    if run_root.exists() and reset_output:
        shutil.rmtree(run_root)
    run_root.mkdir(parents=True, exist_ok=True)

    client = OpenAI()
    call_state: dict[str, Any] = {"calls_attempted": 0, "estimated_cost_usd": 0.0, "usage": []}
    scorecards = []
    for condition in RUNNABLE_CONDITIONS:
        if call_state["estimated_cost_usd"] >= DOLLAR_CAP:
            raise RuntimeError("dollar_cap_exhausted_before_all_conditions")
        scorecards.append(execute_condition(client, packet_root, run_root, condition, call_state))
    scorecards.append(write_blocked_product_condition(packet_root, run_root))

    executed_models = {
        card["model"]
        for card in scorecards
        if card["condition_id"] in RUNNABLE_CONDITIONS
    }
    report = {
        "status": "CS72_GPT55_SMOKE_EXECUTED",
        "profile": "CS72_MINIMAL_GPT55_SAME_MODEL_SMOKE",
        "run_root": str(run_root),
        "runnable_conditions": RUNNABLE_CONDITIONS,
        "blocked_conditions": BLOCKED_CONDITIONS,
        "same_model_rule_passes": executed_models == {MODEL},
        "calls_attempted": call_state["calls_attempted"],
        "estimated_cost_usd": call_state["estimated_cost_usd"],
        "dollar_cap_usd": DOLLAR_CAP,
        "usage": call_state["usage"],
        "scorecards": scorecards,
        "pass_count": sum(1 for card in scorecards if card["primary_verdict"] == "PASS"),
        "fail_count": sum(1 for card in scorecards if card["primary_verdict"] == "FAIL"),
        "blocked_count": sum(
            1 for card in scorecards if card["primary_verdict"] == "BLOCKED_BY_TRUE_HUMAN_BOUNDARY"
        ),
        "non_claim_boundary": [
            "CS72 GPT-5.5 same-model smoke only",
            "no product/controller runtime",
            "no held-out performance",
            "no product capability",
            "no benchmark victory",
            "no implementation readiness",
            "no funding readiness",
            "no scientific correctness",
        ],
    }
    write_json(output_root / "cs72_gpt55_smoke_execution_report.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--packet-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--no-reset-output", action="store_true")
    args = parser.parse_args()
    report = run(args.packet_root, args.output_root, reset_output=not args.no_reset_output)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["same_model_rule_passes"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
