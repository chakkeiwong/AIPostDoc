from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from aipostdoc.ai_junior_pi_controller import (
    execute_closed_loop,
    load_run_spec,
    validate_closed_loop_run,
)
from aipostdoc.ai_junior_pi_contracts import ContractValidationError
from aipostdoc.ai_junior_pi_restart import (
    create_restart_child_report,
    prove_fresh_process_restart,
    validate_stored_final_g1,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run or validate the local AI Junior PI closed loop.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    run = subparsers.add_parser("run")
    run.add_argument("--spec", type=Path, required=True)
    run.add_argument("--out", type=Path, required=True)
    run.add_argument("--repo-root", type=Path, default=Path.cwd())
    validate = subparsers.add_parser("validate")
    validate.add_argument("run_root", type=Path)
    validate.add_argument("--repo-root", type=Path, default=Path.cwd())
    prove_restart = subparsers.add_parser("prove-restart")
    prove_restart.add_argument("run_root", type=Path)
    prove_restart.add_argument("--repo-root", type=Path, required=True)
    resume_worker = subparsers.add_parser("resume-worker")
    resume_worker.add_argument("run_root", type=Path)
    resume_worker.add_argument("--repo-root", type=Path, required=True)
    resume_worker.add_argument("--nonce", required=True)
    validate_g1 = subparsers.add_parser("validate-g1")
    validate_g1.add_argument("run_root", type=Path)
    validate_g1.add_argument("--repo-root", type=Path, default=Path.cwd())
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    raw_argv = list(argv if argv is not None else sys.argv[1:])
    args = build_parser().parse_args(raw_argv)
    command_failed = False
    try:
        if args.command == "run":
            spec = load_run_spec(args.spec)
            payload = execute_closed_loop(
                spec,
                repo_root=args.repo_root.resolve(),
                run_root_path=args.out,
                invocation=[sys.executable, "-m", "aipostdoc.ai_junior_pi_closed_loop_cli", *raw_argv],
            )
        elif args.command == "validate":
            payload = validate_closed_loop_run(
                args.run_root,
                repo_root=args.repo_root.resolve(),
            )
        elif args.command == "prove-restart":
            repo_root = args.repo_root.resolve()
            payload = prove_fresh_process_restart(
                args.run_root,
                repo_root=repo_root,
            )
        elif args.command == "resume-worker":
            payload = create_restart_child_report(
                args.run_root,
                repo_root=args.repo_root.resolve(),
                nonce=args.nonce,
            )
        else:
            payload = validate_stored_final_g1(
                args.run_root,
                repo_root=args.repo_root.resolve(),
            )
    except (ContractValidationError, OSError) as exc:
        command_failed = True
        payload = {"status": "FAIL", "errors": [str(exc)]}
    print(json.dumps(payload, indent=2, sort_keys=True))
    if command_failed:
        return 1
    if args.command == "resume-worker":
        return 0
    return 0 if payload.get("status") in {"PASS", "accepted_phase_02_primary_criterion_g1_08_pending"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
