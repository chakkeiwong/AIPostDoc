from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from aipostdoc.audit_replicate import (
    check_audit_replicate_action,
    initialize_audit_replicate_run,
    inspect_audit_replicate_status,
    run_reviewed_evidence_replay,
    resume_audit_replicate_run,
    validate_audit_replicate_run,
    write_bgs_replay_adapter_map,
    write_source_corpus_manifest,
    write_candidate_family_registry,
    write_foundation_contract,
    write_foundation_workbench,
    write_phase_templates,
    write_protected_actions,
    write_no_run_certificate,
    write_pilot_screening,
    write_report_blueprint,
    write_report_draft_scaffold,
    write_report_readiness,
    write_hypothesis_node,
    write_frontier_node,
    close_audit_replicate_frontier_node,
    migrate_audit_replicate_frontier_v39,
    inspect_audit_replicate_frontier_status,
    inspect_audit_replicate_scheduler_next,
    run_audit_replicate_scheduler_once,
    check_audit_replicate_stop,
    write_objective_delta,
    write_runtime_rung,
    write_same_object_bridge,
    write_state_machine,
    write_implementation_manual,
    write_tool_design_traceability,
)
from aipostdoc.audit_replicate_quarantine import (
    ingest_audit_replicate_worker_output,
    project_audit_replicate_quarantine,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aipostdoc", description="AI Junior PI and paper replication workflows")
    subparsers = parser.add_subparsers(dest="command", required=True)

    audit_replicate_parser = subparsers.add_parser(
        "audit-replicate",
        help="Initialize or validate governed audit-replicate run directories.",
    )
    audit_replicate_subparsers = audit_replicate_parser.add_subparsers(
        dest="audit_replicate_command",
        required=True,
    )
    audit_replicate_draft = audit_replicate_subparsers.add_parser(
        "draft",
        help="Create or resume a non-executable L2 scientific draft from a local corpus.",
    )
    audit_replicate_draft.add_argument("--paper", required=True, help="Paper metadata JSON.")
    audit_replicate_draft.add_argument("--corpus", required=True, help="Local corpus directory.")
    audit_replicate_draft.add_argument("--out", required=True, help="Fresh or resumable draft directory.")
    audit_replicate_draft.add_argument(
        "--stop-after",
        choices=(
            "source_inventory",
            "technical_reading",
            "scientific_inventory",
            "code_alignment",
            "target_surfaces",
            "candidate_registry",
            "runtime_contract",
            "report",
        ),
        default=None,
        help="Stop after one deterministic producer boundary; rerun the same command to resume.",
    )
    audit_replicate_review_validate = audit_replicate_subparsers.add_parser(
        "review-validate",
        help="Validate an independently authored scientific review of a complete L2 draft.",
    )
    audit_replicate_review_validate.add_argument("--draft", required=True)
    audit_replicate_review_validate.add_argument("--review", required=True)
    audit_replicate_review_validate.add_argument("--corpus", required=True)
    audit_replicate_compile_reviewed = audit_replicate_subparsers.add_parser(
        "compile-reviewed",
        help="Compile an accepted L2 scientific review into a non-executed recipe candidate.",
    )
    audit_replicate_compile_reviewed.add_argument("--draft", required=True)
    audit_replicate_compile_reviewed.add_argument("--review", required=True)
    audit_replicate_compile_reviewed.add_argument("--corpus", required=True)
    audit_replicate_compile_reviewed.add_argument("--out", required=True)
    audit_replicate_run_reviewed = audit_replicate_subparsers.add_parser(
        "run-reviewed",
        help="Run a compiled reviewed recipe through the existing manifest workflow.",
    )
    audit_replicate_run_reviewed.add_argument("--paper", required=True)
    audit_replicate_run_reviewed.add_argument("--corpus", required=True)
    audit_replicate_run_reviewed.add_argument("--candidate", required=True)
    audit_replicate_run_reviewed.add_argument("--out", required=True)
    audit_replicate_run_reviewed.add_argument("--run-id", default=None)
    audit_replicate_run_reviewed.add_argument(
        "--allow-command-runtime",
        action="store_true",
        help="Explicitly opt in to this reviewed candidate's declared CPU command runtime.",
    )
    audit_replicate_run_reviewed.add_argument(
        "--stop-after",
        choices=[
            "intake",
            "corpus_ready",
            "foundation_ready",
            "candidates_ready",
            "execution_ready",
            "validated",
            "reconstruction_decided",
            "report_ready",
            "closed",
        ],
        default=None,
    )
    audit_replicate_run_reviewed_source = audit_replicate_subparsers.add_parser(
        "run-reviewed-from-source",
        help="Create the L2 draft, compile a supplied scientific review, and run the reviewed workflow.",
    )
    audit_replicate_run_reviewed_source.add_argument("--paper", required=True)
    audit_replicate_run_reviewed_source.add_argument("--corpus", required=True)
    audit_replicate_run_reviewed_source.add_argument("--review", required=True)
    audit_replicate_run_reviewed_source.add_argument("--work", required=True)
    audit_replicate_run_reviewed_source.add_argument("--out", required=True)
    audit_replicate_run_reviewed_source.add_argument("--run-id", default=None)
    audit_replicate_run_reviewed_source.add_argument(
        "--allow-command-runtime",
        action="store_true",
        help="Explicitly opt in to the supplied review's declared CPU command runtime.",
    )
    audit_replicate_blind_prepare = audit_replicate_subparsers.add_parser(
        "blind-review-prepare",
        help="Freeze a raw corpus and create fresh discovery and red-team request packets.",
    )
    audit_replicate_blind_prepare.add_argument("--corpus", required=True)
    audit_replicate_blind_prepare.add_argument("--out", required=True)
    audit_replicate_blind_prepare.add_argument("--review-id", default=None)
    audit_replicate_blind_ingest = audit_replicate_subparsers.add_parser(
        "blind-review-ingest",
        help="Validate and merge two fresh manifest-scoped scientific review results.",
    )
    audit_replicate_blind_ingest.add_argument("--run", required=True)
    audit_replicate_blind_ingest.add_argument("--discovery", required=True)
    audit_replicate_blind_ingest.add_argument("--red-team", required=True)
    audit_replicate_blind_bind = audit_replicate_subparsers.add_parser(
        "blind-review-bind-red-team",
        help="Validate discovery and create a self-contained fresh red-team request.",
    )
    audit_replicate_blind_bind.add_argument("--run", required=True)
    audit_replicate_blind_bind.add_argument("--discovery", required=True)
    audit_replicate_blind_validate = audit_replicate_subparsers.add_parser(
        "blind-review-validate",
        help="Revalidate a completed two-pass blind review and its rendered report.",
    )
    audit_replicate_blind_validate.add_argument("--run", required=True)
    audit_replicate_reference_validate = audit_replicate_subparsers.add_parser(
        "scientific-reference-validate",
        help="Validate a frozen structured scientific finding reference.",
    )
    audit_replicate_reference_validate.add_argument("--reference", required=True)
    audit_replicate_scientific_score = audit_replicate_subparsers.add_parser(
        "scientific-score",
        help="Deterministically map candidate findings to a frozen reference.",
    )
    audit_replicate_scientific_score.add_argument("--reference", required=True)
    audit_replicate_scientific_score.add_argument("--candidate", required=True)
    audit_replicate_scientific_score.add_argument("--out", default=None)
    audit_replicate_source_graph_build = audit_replicate_subparsers.add_parser(
        "source-graph-build",
        help="Build a deterministic source-bound graph for a mixed local corpus.",
    )
    audit_replicate_source_graph_build.add_argument("--corpus", required=True)
    audit_replicate_source_graph_build.add_argument("--out", required=True)
    audit_replicate_source_graph_validate = audit_replicate_subparsers.add_parser(
        "source-graph-validate",
        help="Validate a normalized source graph and current corpus bytes.",
    )
    audit_replicate_source_graph_validate.add_argument("--graph", required=True)
    audit_replicate_source_graph_validate.add_argument("--corpus", required=True)
    audit_replicate_paper_graph_build = audit_replicate_subparsers.add_parser(
        "paper-graph-build",
        help="Build source-anchored paper claim and experiment candidates.",
    )
    audit_replicate_paper_graph_build.add_argument("--source-graph", required=True)
    audit_replicate_paper_graph_build.add_argument("--corpus", required=True)
    audit_replicate_paper_graph_build.add_argument("--out", required=True)
    audit_replicate_code_graph_build = audit_replicate_subparsers.add_parser(
        "code-graph-build",
        help="Build source-anchored code, data, and artifact candidates.",
    )
    audit_replicate_code_graph_build.add_argument("--source-graph", required=True)
    audit_replicate_code_graph_build.add_argument("--corpus", required=True)
    audit_replicate_code_graph_build.add_argument("--out", required=True)
    audit_replicate_scientific_graph_validate = audit_replicate_subparsers.add_parser(
        "scientific-graph-validate",
        help="Validate a paper or code scientific candidate graph.",
    )
    audit_replicate_scientific_graph_validate.add_argument("--graph", required=True)
    audit_replicate_obligations_build = audit_replicate_subparsers.add_parser(
        "obligations-build",
        help="Generate typed scientific questions from paper and code graphs.",
    )
    audit_replicate_obligations_build.add_argument("--paper-graph", required=True)
    audit_replicate_obligations_build.add_argument("--code-graph", required=True)
    audit_replicate_obligations_build.add_argument("--mathdev-sidecar")
    audit_replicate_obligations_build.add_argument("--out", required=True)
    audit_replicate_obligations_validate = audit_replicate_subparsers.add_parser(
        "obligations-validate",
        help="Validate evidence-obligation authority and graph bindings.",
    )
    audit_replicate_obligations_validate.add_argument("--ledger", required=True)
    audit_replicate_specialist_packets = audit_replicate_subparsers.add_parser(
        "specialist-packets-build",
        help="Build orthogonal bounded specialist packets from an obligation ledger.",
    )
    audit_replicate_specialist_packets.add_argument("--obligations", required=True)
    audit_replicate_specialist_packets.add_argument("--out", required=True)
    audit_replicate_specialist_validate = audit_replicate_subparsers.add_parser(
        "specialist-packets-validate",
        help="Validate role orthogonality, ownership, and packet hashes.",
    )
    audit_replicate_specialist_validate.add_argument("--packets", required=True)
    audit_replicate_specialist_adapt = audit_replicate_subparsers.add_parser(
        "specialist-result-adapt",
        help="Apply only lossless bounded envelope repairs to a worker result.",
    )
    audit_replicate_specialist_adapt.add_argument("--packet", required=True)
    audit_replicate_specialist_adapt.add_argument("--result", required=True)
    audit_replicate_specialist_adapt.add_argument("--out", required=True)
    audit_replicate_adjudicate = audit_replicate_subparsers.add_parser(
        "specialist-adjudicate",
        help="Merge validated specialist receipts without resolving conflicts by vote.",
    )
    audit_replicate_adjudicate.add_argument("--packets", required=True)
    audit_replicate_adjudicate.add_argument("--receipt", action="append", required=True)
    audit_replicate_adjudicate.add_argument("--out", required=True)
    audit_replicate_adjudication_candidate = audit_replicate_subparsers.add_parser(
        "adjudication-candidate-project",
        help="Project only source-supported adjudication rows into the scientific scorer schema.",
    )
    audit_replicate_adjudication_candidate.add_argument("--adjudication", required=True)
    audit_replicate_adjudication_candidate.add_argument("--out", required=True)
    audit_replicate_bridge_build = audit_replicate_subparsers.add_parser(
        "review-bridge-build",
        help="Create a non-authoritative review candidate from adjudicated evidence.",
    )
    audit_replicate_bridge_build.add_argument("--adjudication", required=True)
    audit_replicate_bridge_build.add_argument("--draft", required=True)
    audit_replicate_bridge_build.add_argument("--out", required=True)
    audit_replicate_bridge_finalize = audit_replicate_subparsers.add_parser(
        "review-bridge-finalize",
        help="Finalize a bridge candidate only through an independent complete review decision.",
    )
    audit_replicate_bridge_finalize.add_argument("--candidate", required=True)
    audit_replicate_bridge_finalize.add_argument("--decision", required=True)
    audit_replicate_bridge_finalize.add_argument("--corpus", required=True)
    audit_replicate_bridge_finalize.add_argument("--draft", required=True)
    audit_replicate_bridge_finalize.add_argument("--out", required=True)
    audit_replicate_engine_prepare = audit_replicate_subparsers.add_parser(
        "scientific-engine-prepare",
        help="Run or resume local source graphs, obligations, and specialist packet preparation.",
    )
    audit_replicate_engine_prepare.add_argument("--corpus", required=True)
    audit_replicate_engine_prepare.add_argument("--out", required=True)
    audit_replicate_engine_prepare.add_argument("--mathdev-root")
    audit_replicate_engine_prepare.add_argument(
        "--stop-after",
        choices=(
            "source_graph",
            "paper_graph",
            "code_graph",
            "evidence_obligations",
            "specialist_packets",
        ),
        default=None,
    )
    audit_replicate_engine_validate = audit_replicate_subparsers.add_parser(
        "scientific-engine-validate",
        help="Validate a resumable scientific-engine preparation directory.",
    )
    audit_replicate_engine_validate.add_argument("--run", required=True)
    audit_replicate_engine_validate.add_argument("--corpus", required=True)
    audit_replicate_mathdev_sidecar_build = audit_replicate_subparsers.add_parser(
        "mathdev-sidecar-build",
        help="Build source-bound MathDevMCP static diagnostic questions.",
    )
    audit_replicate_mathdev_sidecar_build.add_argument("--corpus", required=True)
    audit_replicate_mathdev_sidecar_build.add_argument("--mathdev-root", required=True)
    audit_replicate_mathdev_sidecar_build.add_argument("--out", required=True)
    audit_replicate_mathdev_sidecar_validate = audit_replicate_subparsers.add_parser(
        "mathdev-sidecar-validate",
        help="Validate a MathDevMCP sidecar artifact and its current source bytes.",
    )
    audit_replicate_mathdev_sidecar_validate.add_argument("--artifact", required=True)
    audit_replicate_mathdev_sidecar_validate.add_argument("--corpus", required=True)
    audit_replicate_mathdev_sidecar_validate.add_argument("--mathdev-root", required=True)
    audit_replicate_run = audit_replicate_subparsers.add_parser(
        "run",
        help="Run a paper/corpus recipe or a registered reviewed-evidence compatibility case.",
    )
    audit_replicate_run_mode = audit_replicate_run.add_mutually_exclusive_group(required=True)
    audit_replicate_run_mode.add_argument("--case", help="Registered compatibility case plugin id.")
    audit_replicate_run_mode.add_argument("--paper", help="Paper metadata JSON for a manifest recipe run.")
    audit_replicate_run.add_argument(
        "--corpus",
        help="Corpus root containing audit_recipe.json; required with --paper.",
    )
    audit_replicate_run.add_argument("--out", required=True, help="Fresh output run directory.")
    audit_replicate_run.add_argument("--run-id", default=None, help="Optional stable run id.")
    audit_replicate_run.add_argument(
        "--stop-after",
        choices=[
            "intake",
            "corpus_ready",
            "foundation_ready",
            "candidates_ready",
            "execution_ready",
            "validated",
            "reconstruction_decided",
            "report_ready",
            "closed",
        ],
        default=None,
        help="Diagnostic: pause after committing this stage; resume continues the same run.",
    )
    audit_replicate_repair = audit_replicate_subparsers.add_parser(
        "repair",
        help="Create a linked fresh attempt from a closed manifest blocker run.",
    )
    audit_replicate_repair.add_argument("parent_run", help="Closed blocker parent run.")
    audit_replicate_repair.add_argument("--paper", required=True)
    audit_replicate_repair.add_argument("--corpus", required=True)
    audit_replicate_repair.add_argument("--out", required=True)
    audit_replicate_repair.add_argument("--reason", required=True)
    audit_replicate_repair.add_argument("--run-id", default=None)
    audit_replicate_repair.add_argument("--candidate", default=None)
    audit_replicate_repair.add_argument(
        "--allow-command-runtime",
        action="store_true",
        help="Explicitly opt in to the repaired reviewed candidate's CPU command runtime.",
    )
    audit_replicate_init = audit_replicate_subparsers.add_parser(
        "init",
        help="Initialize a local replay/backtest run directory.",
    )
    audit_replicate_init.add_argument(
        "--paper",
        default=None,
        help="Legacy compatibility paper id. Only BGS is supported by this flag.",
    )
    audit_replicate_init.add_argument(
        "--profile",
        default=None,
        help="Static profile id: bgs_d447_replay_v1 or generic_paper_v1.",
    )
    audit_replicate_init.add_argument(
        "--paper-id",
        default=None,
        help="Explicit target identity for generic_paper_v1.",
    )
    audit_replicate_init.add_argument(
        "--title",
        default=None,
        help="Explicit target title for generic_paper_v1.",
    )
    audit_replicate_init.add_argument("--out", required=True, help="Output run directory.")
    audit_replicate_init.add_argument(
        "--seed-root",
        default=None,
        help="Optional BGS D447 seed artifact directory. Defaults to docs/AIpostdoc/finalBGS.",
    )
    audit_replicate_reviewed_replay = audit_replicate_subparsers.add_parser(
        "reviewed-evidence-replay",
        help="Replay one frozen reviewed package through controller-owned generic transitions.",
    )
    audit_replicate_reviewed_replay.add_argument("--paper-id", required=True)
    audit_replicate_reviewed_replay.add_argument("--title", required=True)
    audit_replicate_reviewed_replay.add_argument("--evidence-root", required=True)
    audit_replicate_reviewed_replay.add_argument("--package-manifest", required=True)
    audit_replicate_reviewed_replay.add_argument("--package-validation", required=True)
    audit_replicate_reviewed_replay.add_argument(
        "--adapter-id", default="reviewed_package_reader_v1"
    )
    audit_replicate_reviewed_replay.add_argument("--out", required=True)
    audit_replicate_reviewed_replay.add_argument(
        "--interrupt-after",
        choices=["request", "adapter_receipt", "close"],
        default=None,
        help=argparse.SUPPRESS,
    )
    audit_replicate_validate = audit_replicate_subparsers.add_parser(
        "validate",
        help="Validate a local audit-replicate replay/backtest run directory.",
    )
    audit_replicate_validate.add_argument("run_dir", help="Run directory to validate.")
    audit_replicate_status = audit_replicate_subparsers.add_parser(
        "status",
        help="Inspect current audit-replicate state and gate-transition health.",
    )
    audit_replicate_status.add_argument("run_dir", help="Run directory to inspect.")
    audit_replicate_resume = audit_replicate_subparsers.add_parser(
        "resume",
        help="Validate that a local audit-replicate run can resume safely.",
    )
    audit_replicate_resume.add_argument("run_dir", help="Run directory to resume.")
    audit_replicate_report = audit_replicate_subparsers.add_parser(
        "report",
        help="Write a state-derived report for a closed compact generic run.",
    )
    audit_replicate_report.add_argument("run_dir", help="Compact generic run directory.")
    audit_replicate_replay_map = audit_replicate_subparsers.add_parser(
        "replay-map",
        help="Write or refresh the BGS D447 replay-adapter manifest.",
    )
    audit_replicate_replay_map.add_argument("run_dir", help="Run directory to map.")
    audit_replicate_source_corpus_manifest = audit_replicate_subparsers.add_parser(
        "source-corpus-manifest",
        help="Write or refresh the local source-corpus intake manifest scaffold.",
    )
    audit_replicate_source_corpus_manifest.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_phase_templates = audit_replicate_subparsers.add_parser(
        "phase-templates",
        help="Write or refresh audit-replicate phase templates and repair-loop policy.",
    )
    audit_replicate_phase_templates.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_protected_actions = audit_replicate_subparsers.add_parser(
        "protected-actions",
        help="Write or refresh the protected-action policy and built-in local-control record.",
    )
    audit_replicate_protected_actions.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_state_machine = audit_replicate_subparsers.add_parser(
        "state-machine",
        help="Write or refresh the local audit-replicate controller state-machine schema.",
    )
    audit_replicate_state_machine.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_pilot_screening = audit_replicate_subparsers.add_parser(
        "pilot-screening",
        help="Write or refresh the local fresh-pilot screening package schema.",
    )
    audit_replicate_pilot_screening.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_no_run = audit_replicate_subparsers.add_parser(
        "no-run-certificate",
        help="Append a local no-run certificate for a blocked fresh-pilot candidate.",
    )
    audit_replicate_no_run.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_no_run.add_argument("--candidate-id", required=True, help="Candidate identifier.")
    audit_replicate_no_run.add_argument("--title", required=True, help="Candidate paper or target title.")
    audit_replicate_no_run.add_argument("--blocking-action", required=True, help="Protected action that blocks launch.")
    audit_replicate_no_run.add_argument("--reason", required=True, help="Why the protected action blocks this candidate.")
    audit_replicate_no_run.add_argument("--unblocker", required=True, help="Evidence or authorization that would unblock.")
    audit_replicate_no_run.add_argument(
        "--best-local-reconstruction",
        default=None,
        help="Best local-only reconstruction statement to preserve in the certificate.",
    )
    audit_replicate_foundation_contract = audit_replicate_subparsers.add_parser(
        "foundation-contract",
        help="Write or refresh the local foundation-first derivation contract.",
    )
    audit_replicate_foundation_contract.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_foundation_workbench = audit_replicate_subparsers.add_parser(
        "foundation-workbench",
        help="Write or refresh local foundation-workbench scaffold files.",
    )
    audit_replicate_foundation_workbench.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_report_blueprint = audit_replicate_subparsers.add_parser(
        "report-blueprint",
        help="Write or refresh the human-readable audit-replicate report blueprint.",
    )
    audit_replicate_report_blueprint.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_report_readiness = audit_replicate_subparsers.add_parser(
        "report-readiness",
        help="Write or refresh the human-readable report readiness manifest.",
    )
    audit_replicate_report_readiness.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_report_draft = audit_replicate_subparsers.add_parser(
        "report-draft-scaffold",
        help="Write or refresh a draft-only human report scaffold.",
    )
    audit_replicate_report_draft.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_tool_traceability = audit_replicate_subparsers.add_parser(
        "tool-traceability",
        help="Write or refresh tool-design requirement traceability from V12 lessons to controller surfaces.",
    )
    audit_replicate_tool_traceability.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_implementation_manual = audit_replicate_subparsers.add_parser(
        "implementation-manual",
        help="Write or refresh the local audit-replicate implementation manual.",
    )
    audit_replicate_implementation_manual.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_hypothesis_node = audit_replicate_subparsers.add_parser(
        "hypothesis-node",
        help="Append a local source-backed hypothesis node card to the candidate tree ledger.",
    )
    audit_replicate_hypothesis_node.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_hypothesis_node.add_argument("--node-id", required=True, help="Stable hypothesis node id.")
    audit_replicate_hypothesis_node.add_argument("--lane", required=True, help="Scientific lane or appendix/model block.")
    audit_replicate_hypothesis_node.add_argument("--ambiguity", required=True, help="Ambiguity or unresolved branch reason.")
    audit_replicate_hypothesis_node.add_argument("--hypothesis", required=True, help="Candidate hypothesis represented by the node.")
    audit_replicate_hypothesis_node.add_argument("--source-support", required=True, help="Source evidence supporting the node.")
    audit_replicate_hypothesis_node.add_argument("--code-support", required=True, help="Code or no-code evidence supporting the node.")
    audit_replicate_hypothesis_node.add_argument("--diagnostic", required=True, help="Diagnostic that can discriminate or check the node.")
    audit_replicate_hypothesis_node.add_argument("--falsifier", required=True, help="Evidence that would kill, demote, or overturn the node.")
    audit_replicate_hypothesis_node.add_argument("--rank-score", required=True, type=float, help="Source-backed rank score in [0, 1].")
    audit_replicate_hypothesis_node.add_argument(
        "--nonclaim-boundary",
        default="not_final_BGS_truth",
        help="Required BGS nonclaim boundary attached to this node.",
    )
    audit_replicate_candidate_family_registry = audit_replicate_subparsers.add_parser(
        "candidate-family-registry",
        help="Write or refresh the local candidate-family registry scaffold.",
    )
    audit_replicate_candidate_family_registry.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_frontier_node = audit_replicate_subparsers.add_parser(
        "frontier-node",
        help="Legacy definition-change surface; fails closed pending a reviewed append-only protocol.",
    )
    audit_replicate_frontier_node.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_frontier_node.add_argument("--node-id", required=True, help="Stable frontier node id.")
    audit_replicate_frontier_node.add_argument(
        "--node-type",
        required=True,
        choices=["safe_local", "protected_boundary", "true_blocker"],
        help="How this node affects scheduler and stop behavior.",
    )
    audit_replicate_frontier_node.add_argument(
        "--status",
        required=True,
        choices=["open", "closed", "blocked"],
        help="Current node status.",
    )
    audit_replicate_frontier_node.add_argument("--priority", required=True, type=int, help="Lower priority numbers run first.")
    audit_replicate_frontier_node.add_argument("--target-phase", required=True, help="Phase or lane this node belongs to.")
    audit_replicate_frontier_node.add_argument("--claim-class", required=True, help="Claim class guarded by this node.")
    audit_replicate_frontier_node.add_argument("--description", required=True, help="Human-readable node description.")
    audit_replicate_frontier_node.add_argument("--source-or-reason", required=True, help="Evidence or reason the node exists.")
    audit_replicate_frontier_node.add_argument("--required-artifact", required=True, help="Artifact required to close this node.")
    audit_replicate_frontier_node.add_argument("--close-condition", required=True, help="Concrete condition that closes this node.")
    audit_replicate_frontier_node.add_argument("--next-action", required=True, help="Next justified action if this node remains live.")
    audit_replicate_frontier_node.add_argument(
        "--protected-action",
        default="",
        help="Protected action id if node-type is protected_boundary.",
    )
    audit_replicate_frontier_node.add_argument(
        "--nonclaim-boundary",
        default="not_product_ready_audit_replicate_automation",
        help="Additional nonclaim boundary attached to this node.",
    )
    audit_replicate_frontier_status = audit_replicate_subparsers.add_parser(
        "frontier-status",
        help="Inspect ledger-derived safe-frontier and protected-boundary status.",
    )
    audit_replicate_frontier_status.add_argument("run_dir", help="Run directory to inspect.")
    audit_replicate_frontier_close = audit_replicate_subparsers.add_parser(
        "frontier-close",
        help="Close one safe frontier node through its evidence-bound transition gate.",
    )
    audit_replicate_frontier_close.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_frontier_close.add_argument("--node-id", required=True, help="Stable frontier node id.")
    audit_replicate_frontier_close.add_argument(
        "--evidence-manifest",
        required=True,
        help="Run-relative close-evidence manifest path.",
    )
    audit_replicate_frontier_migrate = audit_replicate_subparsers.add_parser(
        "frontier-migrate-v39",
        help="Explicitly migrate the exact known V38 frontier shape to V39 authority metadata.",
    )
    audit_replicate_frontier_migrate.add_argument("run_dir", help="Pre-V39 run directory to migrate.")
    audit_replicate_scheduler_next = audit_replicate_subparsers.add_parser(
        "scheduler-next",
        help="Return the next ledger-derived frontier node without executing it.",
    )
    audit_replicate_scheduler_next.add_argument("run_dir", help="Run directory to inspect.")
    audit_replicate_scheduler_run = audit_replicate_subparsers.add_parser(
        "scheduler-run",
        help="Run one deterministic local scheduler step against the frontier ledger.",
    )
    audit_replicate_scheduler_run.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_scheduler_run.add_argument(
        "--mode",
        required=True,
        choices=["continue_once", "close_selected_node", "attempt_stop"],
        help="Local scheduler mode to execute.",
    )
    audit_replicate_scheduler_run.add_argument(
        "--selected-node-id",
        default=None,
        help="Frontier node id to close or attach to a stop attempt.",
    )
    audit_replicate_scheduler_run.add_argument(
        "--evidence-manifest",
        default=None,
        help="Required run-relative evidence manifest for close_selected_node.",
    )
    audit_replicate_scheduler_run.add_argument(
        "--endpoint-status",
        default="endpoint_open",
        choices=["declared_endpoint_passed", "endpoint_open"],
        help="Endpoint status used only for attempt_stop.",
    )
    audit_replicate_scheduler_run.add_argument(
        "--budget-frontier-status",
        default="budget_frontier_not_reached",
        choices=[
            "declared_budget_frontier_reached_with_state_preserved",
            "declared_budget_frontier_reached_without_state_preserved",
            "budget_frontier_not_reached",
        ],
        help="Budget frontier status used only for attempt_stop.",
    )
    audit_replicate_scheduler_run.add_argument(
        "--stop-note",
        default=None,
        help="Optional stop note recorded when mode is attempt_stop.",
    )
    audit_replicate_stop_check = audit_replicate_subparsers.add_parser(
        "stop-check",
        help="Record and evaluate whether an audit-replicate stop attempt is legitimate.",
    )
    audit_replicate_stop_check.add_argument("run_dir", help="Run directory to inspect.")
    audit_replicate_stop_check.add_argument(
        "--endpoint-status",
        required=True,
        choices=["declared_endpoint_passed", "endpoint_open"],
        help="Whether the declared endpoint passed or remains open.",
    )
    audit_replicate_stop_check.add_argument(
        "--safe-frontier-status",
        required=True,
        choices=["all_safe_source_backed_nodes_closed", "safe_frontier_open"],
        help="Whether safe source-backed frontier work remains.",
    )
    audit_replicate_stop_check.add_argument(
        "--senior-pi-boundary-status",
        required=True,
        choices=["real_senior_PI_decision_boundary_appeared", "no_senior_PI_boundary"],
        help="Whether a real senior-PI decision boundary appeared.",
    )
    audit_replicate_stop_check.add_argument(
        "--budget-frontier-status",
        required=True,
        choices=[
            "declared_budget_frontier_reached_with_state_preserved",
            "declared_budget_frontier_reached_without_state_preserved",
            "budget_frontier_not_reached",
        ],
        help="Whether the declared budget frontier was reached and state was preserved.",
    )
    audit_replicate_stop_check.add_argument(
        "--next-safe-node-or-true-blocker",
        required=True,
        help="Next safe node if blocked, or the true blocker/valid stop reason if accepted.",
    )
    audit_replicate_stop_check.add_argument("--stop-note", default=None, help="Optional human-readable stop note.")
    audit_replicate_objective_delta = audit_replicate_subparsers.add_parser(
        "objective-delta",
        help="Record and evaluate whether a report/document change is reader-facing objective progress.",
    )
    audit_replicate_objective_delta.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_objective_delta.add_argument("--delta-id", required=True, help="Stable objective-delta id.")
    audit_replicate_objective_delta.add_argument("--previous-artifact", required=True, help="Previous report or artifact.")
    audit_replicate_objective_delta.add_argument("--current-artifact", required=True, help="Current report or artifact.")
    audit_replicate_objective_delta.add_argument("--objective", required=True, help="Objective this delta is supposed to move.")
    audit_replicate_objective_delta.add_argument("--named-reader-gap", required=True, help="Named reader or endpoint gap narrowed by the body delta.")
    audit_replicate_objective_delta.add_argument(
        "--changed-body-section",
        action="append",
        default=[],
        help="Reader-facing body section changed; may be repeated.",
    )
    audit_replicate_objective_delta.add_argument(
        "--changed-sidecar-artifact",
        action="append",
        default=[],
        help="Sidecar or governance artifact changed; may be repeated.",
    )
    audit_replicate_objective_delta.add_argument(
        "--metadata-only-change",
        action="store_true",
        help="Declare that the change is metadata/title/version/build-only.",
    )
    audit_replicate_objective_delta.add_argument("--body-change-summary", required=True, help="Concrete reader-facing body change.")
    audit_replicate_objective_delta.add_argument(
        "--validator-or-test-surface",
        required=True,
        help="Validator, test, or readback surface that checks the claimed delta.",
    )
    audit_replicate_objective_delta.add_argument("--regression-fixture", required=True, help="Failure fixture or old episode this delta prevents.")
    audit_replicate_objective_delta.add_argument("--not-padding-rationale", required=True, help="Why this is not page/file/count padding.")
    audit_replicate_objective_delta.add_argument(
        "--rendered-readback-status",
        required=True,
        choices=[
            "rendered_readback_passed",
            "rendered_readback_passed_with_limits",
            "rendered_readback_pending_but_body_delta_inspected",
            "rendered_readback_failed",
            "rendered_readback_missing",
        ],
        help="Rendered artifact readback status for the claimed delta.",
    )
    audit_replicate_objective_delta.add_argument(
        "--nonclaim-boundary",
        default="not_product_ready_audit_replicate_automation",
        help="Additional nonclaim boundary attached to this delta.",
    )
    audit_replicate_runtime_rung = audit_replicate_subparsers.add_parser(
        "runtime-rung",
        help="Append a local runtime-rung evidence record without launching runtime.",
    )
    audit_replicate_runtime_rung.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_runtime_rung.add_argument("--rung-id", required=True, help="Stable runtime-rung identifier.")
    audit_replicate_runtime_rung.add_argument(
        "--rung-class",
        required=True,
        choices=[
            "seed_ingest",
            "parse",
            "setup",
            "likelihood",
            "posterior_mechanics",
            "cross_implementation_parity",
            "scientific_interpretation",
        ],
        help="Runtime evidence rung class.",
    )
    audit_replicate_runtime_rung.add_argument("--object-id", required=True, help="Object surface or candidate id.")
    audit_replicate_runtime_rung.add_argument("--implementation", required=True, help="Implementation or tool route.")
    audit_replicate_runtime_rung.add_argument("--route", required=True, help="Route label for the diagnostic or no-run evidence.")
    audit_replicate_runtime_rung.add_argument(
        "--status",
        required=True,
        choices=["accepted", "partial", "blocked", "diagnostic_only", "not_run"],
        help="Runtime-rung evidence status.",
    )
    audit_replicate_runtime_rung.add_argument("--primary-criterion", required=True, help="Primary pass/fail or diagnostic criterion.")
    audit_replicate_runtime_rung.add_argument(
        "--veto-diagnostic",
        action="append",
        default=[],
        help="Veto diagnostic for this rung; may be repeated.",
    )
    audit_replicate_runtime_rung.add_argument(
        "--explanatory-diagnostic",
        action="append",
        default=[],
        help="Explanatory diagnostic for this rung; may be repeated.",
    )
    audit_replicate_runtime_rung.add_argument("--allowed-claim", required=True, help="Claim allowed by this rung.")
    audit_replicate_runtime_rung.add_argument("--forbidden-claim", required=True, help="Claim forbidden by this rung.")
    audit_replicate_runtime_rung.add_argument("--next-action", required=True, help="Next justified action after this rung.")
    audit_replicate_bridge = audit_replicate_subparsers.add_parser(
        "same-object-bridge",
        help="Append a local same-object bridge record before interpreting cross-implementation claims.",
    )
    audit_replicate_bridge.add_argument("run_dir", help="Run directory to update.")
    audit_replicate_bridge.add_argument("--bridge-id", required=True, help="Stable same-object bridge id.")
    audit_replicate_bridge.add_argument("--object-id", required=True, help="Object surface or candidate id.")
    audit_replicate_bridge.add_argument("--left-implementation", required=True, help="Left implementation or evidence route.")
    audit_replicate_bridge.add_argument("--right-implementation", required=True, help="Right implementation or evidence route.")
    audit_replicate_bridge.add_argument(
        "--parameter-mapping-status",
        required=True,
        choices=["matched", "partial", "blocked", "not_applicable", "unknown"],
        help="Parameter mapping status for this bridge.",
    )
    audit_replicate_bridge.add_argument(
        "--data-mapping-status",
        required=True,
        choices=["matched", "partial", "blocked", "not_applicable", "unknown"],
        help="Data mapping status for this bridge.",
    )
    audit_replicate_bridge.add_argument(
        "--observable-mapping-status",
        required=True,
        choices=["matched", "partial", "blocked", "not_applicable", "unknown"],
        help="Observable mapping status for this bridge.",
    )
    audit_replicate_bridge.add_argument(
        "--evidence-class",
        required=True,
        choices=[
            "declared_same_surface",
            "restricted_bridge",
            "diagnostic_bridge",
            "blocked_bridge",
            "best_available_bridge",
        ],
        help="Bridge evidence class.",
    )
    audit_replicate_bridge.add_argument(
        "--bridge-status",
        required=True,
        choices=["matched", "partial", "blocked", "not_applicable", "unknown"],
        help="Overall bridge status.",
    )
    audit_replicate_bridge.add_argument("--allowed-claim", required=True, help="Claim allowed by this bridge.")
    audit_replicate_bridge.add_argument("--forbidden-claim", required=True, help="Claim forbidden by this bridge.")
    audit_replicate_bridge.add_argument("--next-action", required=True, help="Next justified action after this bridge.")
    audit_replicate_check_action = audit_replicate_subparsers.add_parser(
        "check-action",
        help="Check whether an audit-replicate action is currently authorized.",
    )
    audit_replicate_check_action.add_argument("run_dir", help="Run directory to inspect.")
    audit_replicate_check_action.add_argument("--action", required=True, help="Protected action id to check.")
    audit_replicate_quarantine_ingest = audit_replicate_subparsers.add_parser(
        "worker-output-quarantine",
        help="Quarantine one bounded existing local worker-output file without launching a worker.",
    )
    audit_replicate_quarantine_ingest.add_argument(
        "run_dir",
        help="Accepted V39 run directory whose sibling quarantine receives the file.",
    )
    audit_replicate_quarantine_ingest.add_argument(
        "input_file",
        help="Existing bounded regular local envelope or untyped-output file.",
    )
    audit_replicate_quarantine_status = audit_replicate_subparsers.add_parser(
        "quarantine-status",
        help="Validate and project finalized non-authoritative quarantine receipts and proposals.",
    )
    audit_replicate_quarantine_status.add_argument(
        "run_dir",
        help="Accepted V39 run directory whose sibling quarantine is inspected.",
    )

    ai_junior_pi_parser = subparsers.add_parser(
        "ai-junior-pi",
        help="Dispatch to the AI Junior PI mission-controlled command surface.",
    )
    ai_junior_pi_parser.add_argument(
        "ai_junior_pi_args",
        nargs=argparse.REMAINDER,
        help="Arguments passed through to aipostdoc.ai_junior_pi_cli.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "audit-replicate":
        if args.audit_replicate_command == "draft":
            from aipostdoc.audit.draft import produce_scientific_draft

            result = produce_scientific_draft(
                paper_path=Path(args.paper),
                corpus_root=Path(args.corpus),
                root=Path(args.out),
                stop_after=args.stop_after,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "review-validate":
            from aipostdoc.audit.reviewed_recipe import validate_scientific_review

            result = validate_scientific_review(
                draft_root=Path(args.draft),
                review_path=Path(args.review),
                corpus_root=Path(args.corpus),
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "compile-reviewed":
            from aipostdoc.audit.reviewed_recipe import compile_reviewed_recipe

            result = compile_reviewed_recipe(
                draft_root=Path(args.draft),
                review_path=Path(args.review),
                corpus_root=Path(args.corpus),
                root=Path(args.out),
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "run-reviewed":
            from aipostdoc.audit.domain import WorkflowStage
            from aipostdoc.audit.service import run_manifest

            result = run_manifest(
                paper_path=Path(args.paper),
                corpus_root=Path(args.corpus),
                root=Path(args.out),
                run_id=args.run_id,
                stop_after=(
                    None if args.stop_after is None else WorkflowStage(args.stop_after)
                ),
                reviewed_candidate_root=Path(args.candidate),
                allow_reviewed_command_runtime=args.allow_command_runtime,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "run-reviewed-from-source":
            from aipostdoc.audit.service import run_reviewed_from_source

            result = run_reviewed_from_source(
                paper_path=Path(args.paper),
                corpus_root=Path(args.corpus),
                review_path=Path(args.review),
                work_root=Path(args.work),
                root=Path(args.out),
                run_id=args.run_id,
                allow_reviewed_command_runtime=args.allow_command_runtime,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "blind-review-prepare":
            from aipostdoc.audit.blind_review import prepare_blind_review

            result = prepare_blind_review(
                corpus_root=Path(args.corpus),
                root=Path(args.out),
                review_id=args.review_id,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "blind-review-ingest":
            from aipostdoc.audit.blind_review import ingest_blind_review

            result = ingest_blind_review(
                root=Path(args.run),
                discovery_path=Path(args.discovery),
                red_team_path=Path(args.red_team),
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "blind-review-bind-red-team":
            from aipostdoc.audit.blind_review import bind_blind_red_team

            result = bind_blind_red_team(
                root=Path(args.run), discovery_path=Path(args.discovery)
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "blind-review-validate":
            from aipostdoc.audit.blind_review import validate_blind_review

            result = validate_blind_review(Path(args.run))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "scientific-reference-validate":
            from aipostdoc.audit.scientific_scoring import (
                validate_scientific_reference,
            )

            reference = json.loads(Path(args.reference).read_text(encoding="utf-8"))
            result = validate_scientific_reference(reference)
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "scientific-score":
            from aipostdoc.audit.scientific_scoring import score_scientific_files

            result = score_scientific_files(
                reference_path=Path(args.reference),
                candidate_path=Path(args.candidate),
                output_path=None if args.out is None else Path(args.out),
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "source-graph-build":
            from aipostdoc.audit.source_graph import build_normalized_source_graph

            result = build_normalized_source_graph(
                corpus_root=Path(args.corpus), output_path=Path(args.out)
            )
            summary = {
                key: result[key]
                for key in (
                    "schema_version",
                    "corpus_root",
                    "corpus_inventory_sha256",
                    "file_count",
                    "node_count",
                    "edge_count",
                    "unresolved_relation_count",
                    "output_path",
                    "output_sha256",
                    "nonclaims",
                )
            }
            summary["accepted"] = True
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "source-graph-validate":
            from aipostdoc.audit.source_graph import validate_normalized_source_graph

            graph = json.loads(Path(args.graph).read_text(encoding="utf-8"))
            result = validate_normalized_source_graph(
                graph, corpus_root=Path(args.corpus)
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command in {"paper-graph-build", "code-graph-build"}:
            from aipostdoc.audit.scientific_graphs import (
                build_code_artifact_graph,
                build_paper_claim_graph,
            )

            builder = (
                build_paper_claim_graph
                if args.audit_replicate_command == "paper-graph-build"
                else build_code_artifact_graph
            )
            result = builder(
                source_graph_path=Path(args.source_graph),
                corpus_root=Path(args.corpus),
                output_path=Path(args.out),
            )
            summary = {
                "accepted": True,
                "schema_version": result["schema_version"],
                "node_count": result["node_count"],
                "relation_count": result["relation_count"],
                "unresolved_count": len(result["unresolved"]),
                "output_path": result["output_path"],
                "output_sha256": result["output_sha256"],
                "nonclaims": result["nonclaims"],
            }
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "scientific-graph-validate":
            from aipostdoc.audit.scientific_graphs import (
                CODE_GRAPH_SCHEMA,
                PAPER_GRAPH_SCHEMA,
                validate_code_artifact_graph,
                validate_paper_claim_graph,
            )

            graph = json.loads(Path(args.graph).read_text(encoding="utf-8"))
            schema = graph.get("schema_version")
            if schema == PAPER_GRAPH_SCHEMA:
                result = validate_paper_claim_graph(graph)
            elif schema == CODE_GRAPH_SCHEMA:
                result = validate_code_artifact_graph(graph)
            else:
                result = {
                    "schema_version": "audit_scientific_graph_validation.v1",
                    "accepted": False,
                    "graph_schema": schema,
                    "node_count": 0,
                    "relation_count": 0,
                    "errors": ["scientific_graph_bad_schema"],
                }
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "obligations-build":
            from aipostdoc.audit.evidence_obligations import (
                generate_evidence_obligations,
            )

            result = generate_evidence_obligations(
                paper_graph_path=Path(args.paper_graph),
                code_graph_path=Path(args.code_graph),
                mathdev_sidecar_path=(
                    Path(args.mathdev_sidecar) if args.mathdev_sidecar else None
                ),
                output_path=Path(args.out),
            )
            summary = {
                "schema_version": result["schema_version"],
                "accepted": True,
                "obligation_count": result["obligation_count"],
                "hypothesis_count": result["hypothesis_count"],
                "diagnostic_role_counts": result["diagnostic_role_counts"],
                "kind_counts": result["kind_counts"],
                "output_path": result["output_path"],
                "output_sha256": result["output_sha256"],
                "nonclaims": result["nonclaims"],
            }
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "obligations-validate":
            from aipostdoc.audit.evidence_obligations import (
                validate_evidence_obligations,
            )

            ledger = json.loads(Path(args.ledger).read_text(encoding="utf-8"))
            result = validate_evidence_obligations(ledger)
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "specialist-packets-build":
            from aipostdoc.audit.specialist_review import build_specialist_packets

            result = build_specialist_packets(
                obligation_path=Path(args.obligations), output_path=Path(args.out)
            )
            summary = {
                "schema_version": result["schema_version"],
                "accepted": True,
                "packet_count": result["packet_count"],
                "selected_obligation_count": result["selected_obligation_count"],
                "deferred_obligation_count": len(result["deferred_obligation_ids"]),
                "packet_roles": [row["role"] for row in result["packets"]],
                "packet_obligation_counts": {
                    row["role"]: row["obligation_count"] for row in result["packets"]
                },
                "output_path": result["output_path"],
                "output_sha256": result["output_sha256"],
                "nonclaims": result["nonclaims"],
            }
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "specialist-packets-validate":
            from aipostdoc.audit.specialist_review import validate_specialist_packets

            packets = json.loads(Path(args.packets).read_text(encoding="utf-8"))
            result = validate_specialist_packets(packets)
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "specialist-result-adapt":
            from aipostdoc.audit.specialist_review import adapt_specialist_result

            result = adapt_specialist_result(
                packet_path=Path(args.packet),
                result_path=Path(args.result),
                output_path=Path(args.out),
            )
            summary = {
                key: result[key]
                for key in (
                    "schema_version",
                    "accepted",
                    "packet_id",
                    "packet_sha256",
                    "input_result_sha256",
                    "input_scientific_payload_sha256",
                    "output_scientific_payload_sha256",
                    "repair_operations",
                    "scientific_content_changed",
                    "output_path",
                    "output_sha256",
                    "nonclaims",
                )
            }
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "specialist-adjudicate":
            from aipostdoc.audit.adjudication import adjudicate_specialist_receipts

            result = adjudicate_specialist_receipts(
                packet_set_path=Path(args.packets),
                receipt_paths=[Path(value) for value in args.receipt],
                output_path=Path(args.out),
            )
            summary = {
                "schema_version": result["schema_version"],
                "accepted": True,
                "receipt_count": result["receipt_count"],
                "missing_packet_ids": result["missing_packet_ids"],
                "row_count": result["row_count"],
                "status_counts": result["status_counts"],
                "deferred_obligation_count": len(result["deferred_obligation_ids"]),
                "output_path": result["output_path"],
                "output_sha256": result["output_sha256"],
                "nonclaims": result["nonclaims"],
            }
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "adjudication-candidate-project":
            from aipostdoc.audit.adjudication import (
                project_adjudication_candidate_file,
            )

            result = project_adjudication_candidate_file(
                adjudication_path=Path(args.adjudication),
                output_path=Path(args.out),
            )
            summary = {
                "schema_version": result["schema_version"],
                "accepted": True,
                "candidate_set_id": result["candidate_set_id"],
                "finding_count": len(result["findings"]),
                "excluded_row_count": len(result["excluded_rows"]),
                "deferred_obligation_count": len(result["deferred_obligation_ids"]),
                "output_path": result["output_path"],
                "output_sha256": result["output_sha256"],
                "nonclaims": result["nonclaims"],
            }
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "review-bridge-build":
            from aipostdoc.audit.adjudication import build_review_bridge_candidate

            result = build_review_bridge_candidate(
                adjudication_path=Path(args.adjudication),
                draft_root=Path(args.draft),
                output_path=Path(args.out),
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "review-bridge-finalize":
            from aipostdoc.audit.adjudication import finalize_review_bridge

            result = finalize_review_bridge(
                candidate_path=Path(args.candidate),
                decision_path=Path(args.decision),
                corpus_root=Path(args.corpus),
                draft_root=Path(args.draft),
                output_path=Path(args.out),
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "scientific-engine-prepare":
            from aipostdoc.audit.scientific_engine import prepare_scientific_engine_run

            result = prepare_scientific_engine_run(
                corpus_root=Path(args.corpus),
                root=Path(args.out),
                stop_after=args.stop_after,
                mathdev_root=Path(args.mathdev_root) if args.mathdev_root else None,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "scientific-engine-validate":
            from aipostdoc.audit.scientific_engine import validate_scientific_engine_run

            result = validate_scientific_engine_run(
                Path(args.run), corpus_root=Path(args.corpus)
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "mathdev-sidecar-build":
            from aipostdoc.audit.mathdev_sidecar import build_mathdev_sidecar

            result = build_mathdev_sidecar(
                corpus_root=Path(args.corpus),
                mathdev_root=Path(args.mathdev_root),
                output_path=Path(args.out),
            )
            summary = {
                "schema_version": result["schema_version"],
                "accepted": True,
                "output_path": result["output_path"],
                "output_sha256": result["output_sha256"],
                "nomination_count": result["nomination_count"],
                "nomination_kind_counts": result["nomination_kind_counts"],
                "pair_coverage": result["pair_coverage"],
                "author_code_execution": result["author_code_execution"],
            }
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
        if args.audit_replicate_command == "mathdev-sidecar-validate":
            from aipostdoc.audit.mathdev_sidecar import validate_mathdev_sidecar

            artifact = json.loads(Path(args.artifact).read_text(encoding="utf-8"))
            result = validate_mathdev_sidecar(
                artifact,
                corpus_root=Path(args.corpus),
                mathdev_root=Path(args.mathdev_root),
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "run":
            from aipostdoc.audit.service import run_case, run_manifest
            from aipostdoc.audit.domain import WorkflowStage

            if args.paper is not None and args.corpus is None:
                parser.error("audit-replicate run: --corpus is required with --paper")
            if args.case is not None and args.corpus is not None:
                parser.error("audit-replicate run: --corpus cannot be used with --case")
            if args.case is not None and args.stop_after is not None:
                parser.error("audit-replicate run: --stop-after requires --paper")
            if args.paper is not None:
                result = run_manifest(
                    paper_path=Path(args.paper),
                    corpus_root=Path(args.corpus),
                    root=Path(args.out),
                    run_id=args.run_id,
                    stop_after=(
                        None
                        if args.stop_after is None
                        else WorkflowStage(args.stop_after)
                    ),
                )
            else:
                result = run_case(
                    plugin_id=args.case,
                    root=Path(args.out),
                    run_id=args.run_id,
                )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "repair":
            from aipostdoc.audit.service import repair_manifest_run

            result = repair_manifest_run(
                parent_root=Path(args.parent_run),
                paper_path=Path(args.paper),
                corpus_root=Path(args.corpus),
                root=Path(args.out),
                reason=args.reason,
                run_id=args.run_id,
                reviewed_candidate_root=(
                    None if args.candidate is None else Path(args.candidate)
                ),
                allow_reviewed_command_runtime=args.allow_command_runtime,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "init":
            result = initialize_audit_replicate_run(
                Path(args.out),
                legacy_paper=args.paper,
                profile_id=args.profile,
                paper_id=args.paper_id,
                paper_title=args.title,
                seed_root=Path(args.seed_root) if args.seed_root else None,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "reviewed-evidence-replay":
            result = run_reviewed_evidence_replay(
                Path(args.out),
                paper_id=args.paper_id,
                paper_title=args.title,
                evidence_root=Path(args.evidence_root),
                package_manifest=Path(args.package_manifest),
                package_validation=Path(args.package_validation),
                adapter_id=args.adapter_id,
                interrupt_after=args.interrupt_after,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "validate":
            run_dir = Path(args.run_dir)
            from aipostdoc.audit.service import is_core_run, validate_core_run

            result = (
                validate_core_run(run_dir)
                if is_core_run(run_dir)
                else validate_audit_replicate_run(run_dir)
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "status":
            run_dir = Path(args.run_dir)
            from aipostdoc.audit.service import inspect_core_status, is_core_run

            result = (
                inspect_core_status(run_dir)
                if is_core_run(run_dir)
                else inspect_audit_replicate_status(run_dir)
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "resume":
            run_dir = Path(args.run_dir)
            from aipostdoc.audit.service import is_core_run, resume_core_run

            result = (
                resume_core_run(run_dir)
                if is_core_run(run_dir)
                else resume_audit_replicate_run(run_dir)
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "report":
            from aipostdoc.audit.service import is_core_run, report_core_run

            run_dir = Path(args.run_dir)
            if not is_core_run(run_dir):
                result = {
                    "schema_version": "audit_core_report_result.v1",
                    "accepted": False,
                    "run_dir": str(run_dir),
                    "errors": ["compact_generic_run_required"],
                }
            else:
                result = report_core_run(run_dir)
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "replay-map":
            result = write_bgs_replay_adapter_map(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "source-corpus-manifest":
            result = write_source_corpus_manifest(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "phase-templates":
            result = write_phase_templates(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "protected-actions":
            result = write_protected_actions(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "state-machine":
            result = write_state_machine(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "pilot-screening":
            result = write_pilot_screening(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "no-run-certificate":
            result = write_no_run_certificate(
                Path(args.run_dir),
                candidate_id=args.candidate_id,
                title=args.title,
                blocking_action=args.blocking_action,
                reason=args.reason,
                unblocker=args.unblocker,
                best_local_reconstruction=args.best_local_reconstruction,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "foundation-contract":
            result = write_foundation_contract(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "foundation-workbench":
            result = write_foundation_workbench(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "report-blueprint":
            result = write_report_blueprint(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "report-readiness":
            result = write_report_readiness(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "report-draft-scaffold":
            result = write_report_draft_scaffold(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "tool-traceability":
            result = write_tool_design_traceability(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "implementation-manual":
            result = write_implementation_manual(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "hypothesis-node":
            result = write_hypothesis_node(
                Path(args.run_dir),
                node_id=args.node_id,
                lane=args.lane,
                ambiguity=args.ambiguity,
                hypothesis=args.hypothesis,
                source_support=args.source_support,
                code_support=args.code_support,
                diagnostic=args.diagnostic,
                falsifier=args.falsifier,
                rank_score=args.rank_score,
                nonclaim_boundary=args.nonclaim_boundary,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "candidate-family-registry":
            result = write_candidate_family_registry(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "frontier-node":
            result = write_frontier_node(
                Path(args.run_dir),
                node_id=args.node_id,
                node_type=args.node_type,
                status=args.status,
                priority=args.priority,
                target_phase=args.target_phase,
                claim_class=args.claim_class,
                description=args.description,
                source_or_reason=args.source_or_reason,
                required_artifact=args.required_artifact,
                close_condition=args.close_condition,
                next_action=args.next_action,
                protected_action=args.protected_action,
                nonclaim_boundary=args.nonclaim_boundary,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "frontier-status":
            result = inspect_audit_replicate_frontier_status(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "frontier-close":
            result = close_audit_replicate_frontier_node(
                Path(args.run_dir),
                node_id=args.node_id,
                evidence_manifest=args.evidence_manifest,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "frontier-migrate-v39":
            result = migrate_audit_replicate_frontier_v39(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "scheduler-next":
            result = inspect_audit_replicate_scheduler_next(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "scheduler-run":
            result = run_audit_replicate_scheduler_once(
                Path(args.run_dir),
                mode=args.mode,
                endpoint_status=args.endpoint_status,
                budget_frontier_status=args.budget_frontier_status,
                selected_node_id=args.selected_node_id,
                evidence_manifest=args.evidence_manifest,
                stop_note=args.stop_note,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "stop-check":
            result = check_audit_replicate_stop(
                Path(args.run_dir),
                endpoint_status=args.endpoint_status,
                safe_frontier_status=args.safe_frontier_status,
                senior_pi_boundary_status=args.senior_pi_boundary_status,
                budget_frontier_status=args.budget_frontier_status,
                next_safe_node_or_true_blocker=args.next_safe_node_or_true_blocker,
                stop_note=args.stop_note,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "objective-delta":
            result = write_objective_delta(
                Path(args.run_dir),
                delta_id=args.delta_id,
                previous_artifact=args.previous_artifact,
                current_artifact=args.current_artifact,
                objective=args.objective,
                named_reader_gap=args.named_reader_gap,
                changed_body_sections=args.changed_body_section,
                changed_sidecar_artifacts=args.changed_sidecar_artifact,
                metadata_only_change=args.metadata_only_change,
                body_change_summary=args.body_change_summary,
                validator_or_test_surface=args.validator_or_test_surface,
                regression_fixture=args.regression_fixture,
                not_padding_rationale=args.not_padding_rationale,
                rendered_readback_status=args.rendered_readback_status,
                nonclaim_boundary=args.nonclaim_boundary,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "runtime-rung":
            result = write_runtime_rung(
                Path(args.run_dir),
                rung_id=args.rung_id,
                rung_class=args.rung_class,
                object_id=args.object_id,
                implementation=args.implementation,
                route=args.route,
                status=args.status,
                primary_criterion=args.primary_criterion,
                veto_diagnostics=args.veto_diagnostic,
                explanatory_diagnostics=args.explanatory_diagnostic,
                allowed_claim=args.allowed_claim,
                forbidden_claim=args.forbidden_claim,
                next_action=args.next_action,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "same-object-bridge":
            result = write_same_object_bridge(
                Path(args.run_dir),
                bridge_id=args.bridge_id,
                object_id=args.object_id,
                left_implementation=args.left_implementation,
                right_implementation=args.right_implementation,
                parameter_mapping_status=args.parameter_mapping_status,
                data_mapping_status=args.data_mapping_status,
                observable_mapping_status=args.observable_mapping_status,
                evidence_class=args.evidence_class,
                bridge_status=args.bridge_status,
                allowed_claim=args.allowed_claim,
                forbidden_claim=args.forbidden_claim,
                next_action=args.next_action,
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "check-action":
            result = check_audit_replicate_action(Path(args.run_dir), args.action)
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "worker-output-quarantine":
            result = ingest_audit_replicate_worker_output(
                Path(args.run_dir),
                Path(args.input_file),
            )
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1
        if args.audit_replicate_command == "quarantine-status":
            result = project_audit_replicate_quarantine(Path(args.run_dir))
            print(json.dumps(result, indent=2, sort_keys=True))
            return 0 if result["accepted"] else 1

    if args.command == "ai-junior-pi":
        ai_junior_pi_args = list(args.ai_junior_pi_args)
        product_commands = {
            "start",
            "status",
            "resume",
            "approve",
            "deny",
            "validate",
            "packet",
        }
        if ai_junior_pi_args and ai_junior_pi_args[0] in product_commands:
            from aipostdoc.ai_junior_pi_product_cli import main as ai_junior_pi_main

            return ai_junior_pi_main(ai_junior_pi_args)
        from aipostdoc.ai_junior_pi_cli import main as ai_junior_pi_main

        if ai_junior_pi_args[:1] == ["legacy"]:
            ai_junior_pi_args = ai_junior_pi_args[1:]
        return ai_junior_pi_main(ai_junior_pi_args)

    parser.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
