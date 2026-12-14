from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping, TextIO

from aipostdoc.ai_junior_pi_contracts import ContractValidationError
from aipostdoc.ai_junior_pi_runtime import (
    CanonicalRuntime,
    InjectedCrash,
    LocalJsonWorkerAdapter,
)
from aipostdoc.mission_control import read_mission_control_snapshot


def _add_worker_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--worker-command-json",
        help="JSON array for one bounded local JSON subprocess; omitted means no dispatch.",
    )
    parser.add_argument(
        "--worker-adapter-id",
        default="local-json-subprocess.v1",
        help="Stable adapter identity recorded in dispatch receipts.",
    )
    parser.add_argument(
        "--worker-model-runtime",
        default="user_supplied_local_json_process",
        help="Exact model/runtime identity recorded before dispatch.",
    )
    parser.add_argument(
        "--worker-disclosure-boundary",
        default="local_subprocess_no_external_disclosure_declared",
        help="Disclosure boundary recorded before dispatch.",
    )
    parser.add_argument(
        "--worker-cost-boundary",
        default="no_paid_api_declared",
        help="Cost boundary recorded before dispatch.",
    )
    parser.add_argument(
        "--worker-evidence-class",
        choices=("development", "live-candidate"),
        default="development",
        help="Development adapters can never count as live-worker evidence.",
    )
    parser.add_argument(
        "--worker-timeout-seconds",
        type=int,
        default=120,
        help="Bounded local subprocess timeout, 1-900 seconds.",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aipostdoc ai-junior-pi",
        description="Canonical AI Junior PI lifecycle over one B_PHYSICAL runtime.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    start = subparsers.add_parser(
        "start", help="Compile an ordinary PI instruction into a canonical work block."
    )
    start.add_argument("--run-root", required=True, help="New work-block run directory.")
    start.add_argument("--source", required=True, help="Existing UTF-8 target source file.")
    start.add_argument("--instruction", required=True, help="Ordinary PI instruction.")
    start.add_argument(
        "--lane",
        default="proposal_development",
        choices=("proposal_development",),
        help="Epoch 1 supports only the proposal-development vertical slice.",
    )
    start.add_argument(
        "--capability",
        action="append",
        default=[],
        help="Independent initial capability; repeat as needed.",
    )
    start.add_argument(
        "--attempt-budget", type=int, default=2, help="Maximum worker attempts for this block."
    )
    start.add_argument(
        "--inject-crash-after-effect",
        action="store_true",
        help=argparse.SUPPRESS,
    )
    _add_worker_args(start)

    status = subparsers.add_parser("status", help="Project readable status from canonical state.")
    status.add_argument("run_root", help="Existing work-block run directory.")

    resume = subparsers.add_parser(
        "resume", help="Classify persisted receipts and continue one safe bounded action."
    )
    resume.add_argument("run_root", help="Existing work-block run directory.")
    _add_worker_args(resume)

    for verb in ("approve", "deny"):
        decision = subparsers.add_parser(
            verb, help=f"{verb.title()} one exact pending scoped human decision."
        )
        decision.add_argument("run_root", help="Existing work-block run directory.")
        decision.add_argument("--decision-id", required=True, help="Exact pending decision ID.")
        decision.add_argument("--reason", required=True, help="Human decision reason.")

    validate = subparsers.add_parser(
        "validate", help="Recompute runtime evidence from canonical state and disk."
    )
    validate.add_argument("run_root", help="Existing work-block run directory.")

    packet = subparsers.add_parser(
        "packet", help="Render the five-item senior-PI packet from canonical state."
    )
    packet.add_argument("run_root", help="Existing work-block run directory.")
    return parser


def _worker_from_args(args: argparse.Namespace) -> LocalJsonWorkerAdapter | None:
    raw = getattr(args, "worker_command_json", None)
    if raw is None:
        return None
    try:
        argv = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ContractValidationError("worker_command_json_invalid") from exc
    if not isinstance(argv, list) or not argv or any(
        not isinstance(item, str) or not item for item in argv
    ):
        raise ContractValidationError("worker_command_json_must_be_non_empty_string_array")
    return LocalJsonWorkerAdapter(
        argv=tuple(argv),
        adapter_id=args.worker_adapter_id,
        model_runtime=args.worker_model_runtime,
        live_worker=args.worker_evidence_class == "live-candidate",
        disclosure_boundary=args.worker_disclosure_boundary,
        cost_boundary=args.worker_cost_boundary,
        timeout_seconds=args.worker_timeout_seconds,
    )


def _mission_preflight(command: str) -> None:
    snapshot = read_mission_control_snapshot()
    if not snapshot["accepted"]:
        raise ContractValidationError("mission_control_preflight_failed")
    if snapshot["active_phase"] != (
        "product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice"
    ):
        raise ContractValidationError("mission_control_epoch_01_not_active")
    state = snapshot.get("state", {})
    if command in {"start", "resume"} and state.get("status") != "active":
        reason = state.get("blocked_reason") or state.get("status") or "unknown"
        raise ContractValidationError(f"mission_control_runtime_blocked:{reason}")


def _dump(payload: dict[str, Any], stream: TextIO) -> None:
    stream.write(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def _runtime_command_succeeded(command: str, payload: Mapping[str, Any]) -> bool:
    if command not in {"start", "resume"}:
        return True
    return payload.get("status") not in {
        "attempt_budget_exhausted",
        "dispatch_outcome_indeterminate",
        "effect_outcome_indeterminate",
        "malformed_worker_response",
        "worker_dispatch_capability_missing",
        "worker_no_response",
        "worker_required",
    }


def main(
    argv: list[str] | None = None,
    *,
    stdout: TextIO | None = None,
    stderr: TextIO | None = None,
) -> int:
    stdout = stdout or sys.stdout
    stderr = stderr or sys.stderr
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        _mission_preflight(args.command)
        if args.command == "start":
            worker = _worker_from_args(args)
            capabilities = set(args.capability) or {
                "local_read",
                "local_target_repair",
                "worker_dispatch",
            }
            if worker is not None:
                capabilities.add("worker_dispatch")
            payload = CanonicalRuntime.start(
                run_root=Path(args.run_root),
                source_path=Path(args.source),
                instruction=args.instruction,
                lane=args.lane,
                worker=worker,
                capabilities=capabilities,
                attempt_budget=args.attempt_budget,
                crash_point=(
                    "after_effect_applied_before_outcome_commit"
                    if args.inject_crash_after_effect
                    else None
                ),
            )
        else:
            runtime = CanonicalRuntime.open(Path(args.run_root))
            if args.command == "status":
                payload = runtime.status()
            elif args.command == "resume":
                payload = runtime.resume(worker=_worker_from_args(args))
            elif args.command == "approve":
                payload = runtime.approve(decision_id=args.decision_id, reason=args.reason)
            elif args.command == "deny":
                payload = runtime.deny(decision_id=args.decision_id, reason=args.reason)
            elif args.command == "validate":
                payload = runtime.validate()
            elif args.command == "packet":
                payload = runtime.packet()
            else:  # pragma: no cover - argparse owns the command inventory.
                raise ContractValidationError("unknown_product_command")
    except (ContractValidationError, InjectedCrash, OSError, subprocess.SubprocessError) as exc:
        _dump(
            {
                "status": "blocked",
                "accepted": False,
                "command": args.command,
                "error": str(exc),
                "non_claims": [
                    "not_live_worker_evidence",
                    "not_g2",
                    "not_product_readiness",
                ],
            },
            stdout,
        )
        print(f"ai-junior-pi {args.command} blocked: {exc}", file=stderr)
        return 1
    _dump(payload, stdout)
    if args.command == "validate":
        return 0 if payload.get("accepted") is True else 1
    return 0 if _runtime_command_succeeded(args.command, payload) else 1
if __name__ == "__main__":
    raise SystemExit(main())
