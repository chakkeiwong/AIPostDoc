from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from .codex_runner import run_codex
from .h7 import (
    H7RunStore,
    execute_h7_action,
    h7_status,
    prepare_h7_run,
    recover_h7_interrupted_action,
    score_h7_run,
    validate_h7_contract,
)
from .models import DocumentContract, ValidationResult
from .packet_builder import build_work_packet, write_packet
from .regression import RegressionScheduler
from .state_builder import initialize_run
from .store import HarnessStore, StoreError
from .tex_structure import index_tex_document
from .transitions import HarnessController


def _json_file(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _pages(raw: str) -> list[int]:
    pages: list[int] = []
    for fragment in raw.split(","):
        if "-" in fragment:
            start, end = fragment.split("-", 1)
            pages.extend(range(int(start), int(end) + 1))
        else:
            pages.append(int(fragment))
    if pages != sorted(set(pages)) or any(page < 1 for page in pages):
        raise argparse.ArgumentTypeError("pages must be positive, unique, and ordered")
    return pages


def _emit(payload: Any) -> None:
    if isinstance(payload, ValidationResult):
        payload = payload.to_dict()
    print(json.dumps(payload, indent=2, sort_keys=True))


def _contract(path: Path) -> DocumentContract:
    return DocumentContract(**_json_file(path))


def _store(path: Path) -> HarnessStore:
    return HarnessStore(path)


def _command_init(args: argparse.Namespace) -> ValidationResult:
    index = index_tex_document(args.tex, page_map_path=args.page_map)
    spine = _json_file(args.spine)
    with _store(args.store) as store:
        return initialize_run(
            store,
            index,
            _contract(args.contract),
            part_obligations=spine["part_obligations"],
            promises={key: tuple(value) for key, value in spine["promises"].items()},
        )


def _command_inspect(args: argparse.Namespace) -> dict[str, Any]:
    with _store(args.store) as store:
        return store.snapshot()


def _command_next(args: argparse.Namespace) -> dict[str, Any]:
    with _store(args.store) as store:
        unit = store.next_unaccepted_unit()
        if unit is None:
            raise StoreError("no unit is available; a Part or cumulative regression may be due")
        node_id = str(unit["node_id"])
        if store.active_work() is None:
            store.begin_work(node_id, allowed_anchors=[node_id])
        controller = HarnessController(store)
        if args.tex_hash and args.pdf_hash and args.pages:
            controller.record_baseline_render(
                node_id,
                source_hash=args.tex_hash,
                pdf_hash=args.pdf_hash,
                pages=args.pages,
            )
        packet, result = build_work_packet(
            store,
            node_id=node_id,
            packet_kind="diagnosis",
            small_unit_reason=args.small_unit_reason,
        )
        if not result.accepted:
            return {"unit": unit, "packet_validation": result.to_dict()}
        write_packet(args.packet, packet)
        return {"unit": unit, "packet_path": str(args.packet.resolve()), "packet_validation": result.to_dict()}


def _command_record_diagnosis(args: argparse.Namespace) -> ValidationResult:
    with _store(args.store) as store:
        return HarnessController(store).record_diagnosis(
            args.node_id,
            _json_file(args.payload),
            current_source_hash=args.current_source_hash,
        )


def _command_validate_proposal(args: argparse.Namespace) -> ValidationResult:
    with _store(args.store) as store:
        controller = HarnessController(store)
        if args.mark_ready:
            controller.mark_proposal_ready(args.node_id)
        return controller.validate_proposal(args.node_id, proposed_anchors=args.anchors)


def _command_record_edit(args: argparse.Namespace) -> ValidationResult:
    with _store(args.store) as store:
        return HarnessController(store).record_edit(
            args.node_id,
            changed_anchors=args.anchors,
            candidate_source_hash=args.source_hash,
            no_change_justification=args.no_change_justification,
        )


def _command_validate_edit(args: argparse.Namespace) -> dict[str, Any]:
    with _store(args.store) as store:
        controller = HarnessController(store)
        controller.require_fresh_render(args.node_id)
        source_hash = args.source_hash or _hash(args.tex)
        pdf_hash = args.pdf_hash or _hash(args.pdf)
        controller.record_candidate_render(
            args.node_id,
            source_hash=source_hash,
            pdf_hash=pdf_hash,
            pages=args.pages,
        )
        return {"accepted": True, "source_hash": source_hash, "pdf_hash": pdf_hash, "pages": args.pages}


def _command_readback(args: argparse.Namespace) -> ValidationResult:
    with _store(args.store) as store:
        controller = HarnessController(store)
        if args.kind == "author":
            if args.payload is None:
                raise StoreError("author readback requires --payload")
            return controller.record_readback(args.node_id, _json_file(args.payload))
        if args.kind == "verifier":
            if args.payload is None:
                raise StoreError("semantic verifier readback requires --payload")
            return controller.record_semantic_verification(
                args.node_id,
                _json_file(args.payload),
                verifier_condition=args.verifier_condition,
            )
        controller.verify_parent_contribution(args.node_id, evidence_anchor=args.evidence_anchor)
        return ValidationResult(True, details={"node_id": args.node_id, "unit_state": store.state(args.node_id)})


def _command_regress(args: argparse.Namespace) -> ValidationResult:
    payload = _json_file(args.payload) if args.payload else {}
    with _store(args.store) as store:
        if args.scope == "local":
            return HarnessController(store).record_local_regression(args.scope_id, payload)
        scheduler = RegressionScheduler(store)
        if args.scope == "part-children":
            return scheduler.verify_part_children(args.scope_id)
        if args.scope == "part-read":
            return scheduler.record_part_read(args.scope_id, payload)
        if args.scope == "part-contribution":
            return scheduler.verify_part_document_contribution(args.scope_id, evidence_anchor=args.evidence_anchor)
        if args.scope == "cumulative":
            return scheduler.record_cumulative_read(args.scope_id, payload)
        if args.scope == "all-parts":
            return scheduler.mark_all_parts_current()
        if args.scope == "document-read":
            return scheduler.record_complete_document_read(payload)
        if args.scope == "global-comparison":
            return scheduler.record_global_comparison(payload)
        if args.scope == "independent-reader":
            return scheduler.record_independent_reader(payload)
        raise StoreError(f"unsupported regression scope {args.scope}")


def _command_status(args: argparse.Namespace) -> dict[str, Any]:
    with _store(args.store) as store:
        scheduler = RegressionScheduler(store)
        return {
            "snapshot": store.snapshot(),
            "next_unit": store.next_unaccepted_unit(),
            "completion": scheduler.completion_status().to_dict()
            if store.get_metadata("candidate_source_hash") and store.get_metadata("candidate_pdf_hash")
            else {"accepted": False, "status": "no_candidate_render"},
        }


def _command_run_codex(args: argparse.Namespace) -> ValidationResult:
    _, result = run_codex(
        packet_path=args.packet,
        mode=args.mode,
        workdir=args.workdir,
        run_dir=args.run_dir,
        allowed_write_paths=args.allow_write,
        timeout_seconds=args.timeout,
    )
    return result


def _command_record_payoff(args: argparse.Namespace) -> ValidationResult:
    with _store(args.store) as store:
        RegressionScheduler(store).record_promise_payoff(
            args.promise_id,
            payoff_node_id=args.payoff_node_id,
            evidence_anchor=args.evidence_anchor,
        )
        return ValidationResult(True, details={"promise_id": args.promise_id, "payoff_node_id": args.payoff_node_id})


def _command_pi_verdict(args: argparse.Namespace) -> ValidationResult:
    with _store(args.store) as store:
        return RegressionScheduler(store).record_pi_verdict(verdict=args.verdict, rationale=args.rationale)


def _command_h7_preflight(args: argparse.Namespace) -> ValidationResult:
    return validate_h7_contract(args.fixture_root)


def _command_h7_prepare(args: argparse.Namespace) -> ValidationResult:
    return prepare_h7_run(args.fixture_root, args.run_dir)


def _command_h7_status(args: argparse.Namespace) -> dict[str, Any]:
    return h7_status(args.run_dir)


def _command_h7_run_next(args: argparse.Namespace) -> ValidationResult:
    status = h7_status(args.run_dir)
    maximum = int(status["maximum_call_count"])
    if args.authorize_up_to != maximum:
        return ValidationResult(False, (f"H7 live execution requires exact --authorize-up-to {maximum}",))
    next_action = status.get("next_action")
    if next_action is None:
        return ValidationResult(False, ("H7 run has no pending action",))
    return execute_h7_action(args.run_dir, str(next_action["action_id"]))


def _command_h7_score(args: argparse.Namespace) -> ValidationResult:
    return score_h7_run(args.run_dir, args.output)


def _command_h7_recover(args: argparse.Namespace) -> ValidationResult:
    return recover_h7_interrupted_action(args.run_dir)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m aipostdoc.scholarly_harness.cli")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init = subparsers.add_parser("init")
    init.add_argument("--store", type=Path, required=True)
    init.add_argument("--tex", type=Path, required=True)
    init.add_argument("--contract", type=Path, required=True)
    init.add_argument("--spine", type=Path, required=True)
    init.add_argument("--page-map", type=Path)
    init.set_defaults(handler=_command_init)

    for name in ("inspect", "status"):
        command = subparsers.add_parser(name)
        command.add_argument("--store", type=Path, required=True)
        command.set_defaults(handler=_command_inspect if name == "inspect" else _command_status)

    next_command = subparsers.add_parser("next")
    next_command.add_argument("--store", type=Path, required=True)
    next_command.add_argument("--packet", type=Path, required=True)
    next_command.add_argument("--tex-hash")
    next_command.add_argument("--pdf-hash")
    next_command.add_argument("--pages", type=_pages)
    next_command.add_argument("--small-unit-reason")
    next_command.set_defaults(handler=_command_next)

    diagnosis = subparsers.add_parser("record-diagnosis")
    diagnosis.add_argument("--store", type=Path, required=True)
    diagnosis.add_argument("--node-id", required=True)
    diagnosis.add_argument("--payload", type=Path, required=True)
    diagnosis.add_argument("--current-source-hash", required=True)
    diagnosis.set_defaults(handler=_command_record_diagnosis)

    proposal = subparsers.add_parser("validate-proposal")
    proposal.add_argument("--store", type=Path, required=True)
    proposal.add_argument("--node-id", required=True)
    proposal.add_argument("--anchors", nargs="+", required=True)
    proposal.add_argument("--mark-ready", action="store_true")
    proposal.set_defaults(handler=_command_validate_proposal)

    edit = subparsers.add_parser("record-edit")
    edit.add_argument("--store", type=Path, required=True)
    edit.add_argument("--node-id", required=True)
    edit.add_argument("--anchors", nargs="*", default=[])
    edit.add_argument("--source-hash", required=True)
    edit.add_argument("--no-change-justification")
    edit.set_defaults(handler=_command_record_edit)

    validate_edit = subparsers.add_parser("validate-edit")
    validate_edit.add_argument("--store", type=Path, required=True)
    validate_edit.add_argument("--node-id", required=True)
    validate_edit.add_argument("--tex", type=Path)
    validate_edit.add_argument("--pdf", type=Path)
    validate_edit.add_argument("--source-hash")
    validate_edit.add_argument("--pdf-hash")
    validate_edit.add_argument("--pages", type=_pages, required=True)
    validate_edit.set_defaults(handler=_command_validate_edit)

    readback = subparsers.add_parser("readback")
    readback.add_argument("--store", type=Path, required=True)
    readback.add_argument("--node-id", required=True)
    readback.add_argument("--kind", choices=("author", "verifier", "parent"), default="author")
    readback.add_argument("--payload", type=Path)
    readback.add_argument("--verifier-condition", default="fresh_read_only")
    readback.add_argument("--evidence-anchor", default="")
    readback.set_defaults(handler=_command_readback)

    regress = subparsers.add_parser("regress")
    regress.add_argument("--store", type=Path, required=True)
    regress.add_argument(
        "--scope",
        choices=("local", "part-children", "part-read", "part-contribution", "cumulative", "all-parts", "document-read", "global-comparison", "independent-reader"),
        required=True,
    )
    regress.add_argument("--scope-id", default="document")
    regress.add_argument("--payload", type=Path)
    regress.add_argument("--evidence-anchor", default="")
    regress.set_defaults(handler=_command_regress)

    run = subparsers.add_parser("run-codex")
    run.add_argument("--packet", type=Path, required=True)
    run.add_argument("--mode", choices=("diagnosis", "edit", "readback", "verifier"), required=True)
    run.add_argument("--workdir", type=Path, required=True)
    run.add_argument("--run-dir", type=Path, required=True)
    run.add_argument("--allow-write", type=Path, action="append", default=[])
    run.add_argument("--timeout", type=int, default=900)
    run.set_defaults(handler=_command_run_codex)

    payoff = subparsers.add_parser("record-payoff")
    payoff.add_argument("--store", type=Path, required=True)
    payoff.add_argument("--promise-id", required=True)
    payoff.add_argument("--payoff-node-id", required=True)
    payoff.add_argument("--evidence-anchor", required=True)
    payoff.set_defaults(handler=_command_record_payoff)

    pi_verdict = subparsers.add_parser("pi-verdict")
    pi_verdict.add_argument("--store", type=Path, required=True)
    pi_verdict.add_argument("--verdict", choices=("retain", "revise", "retire"), required=True)
    pi_verdict.add_argument("--rationale", required=True)
    pi_verdict.set_defaults(handler=_command_pi_verdict)

    h7_preflight = subparsers.add_parser("h7-preflight")
    h7_preflight.add_argument("--fixture-root", type=Path, required=True)
    h7_preflight.set_defaults(handler=_command_h7_preflight)

    h7_prepare = subparsers.add_parser("h7-prepare")
    h7_prepare.add_argument("--fixture-root", type=Path, required=True)
    h7_prepare.add_argument("--run-dir", type=Path, required=True)
    h7_prepare.set_defaults(handler=_command_h7_prepare)

    h7_status_command = subparsers.add_parser("h7-status")
    h7_status_command.add_argument("--run-dir", type=Path, required=True)
    h7_status_command.set_defaults(handler=_command_h7_status)

    h7_run_next = subparsers.add_parser("h7-run-next")
    h7_run_next.add_argument("--run-dir", type=Path, required=True)
    h7_run_next.add_argument("--authorize-up-to", type=int, required=True)
    h7_run_next.set_defaults(handler=_command_h7_run_next)

    h7_score = subparsers.add_parser("h7-score")
    h7_score.add_argument("--run-dir", type=Path, required=True)
    h7_score.add_argument("--output", type=Path, required=True)
    h7_score.set_defaults(handler=_command_h7_score)

    h7_recover = subparsers.add_parser("h7-recover")
    h7_recover.add_argument("--run-dir", type=Path, required=True)
    h7_recover.set_defaults(handler=_command_h7_recover)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        result = args.handler(args)
    except (StoreError, ValueError, KeyError, OSError, json.JSONDecodeError) as error:
        _emit({"accepted": False, "status": "blocked", "errors": [str(error)]})
        return 2
    _emit(result)
    if isinstance(result, ValidationResult) and not result.accepted:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
