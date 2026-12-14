from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
from types import MappingProxyType
from typing import Any, Mapping


PROFILE_SCHEMA_VERSION = "audit_replicate_profile.v1"
BGS_PROFILE_ID = "bgs_d447_replay_v1"
GENERIC_PROFILE_ID = "generic_paper_v1"
BGS_PAPER_ID = "BGS"
BGS_PAPER_TITLE = "A Structural Investigation of Quantitative Easing"
BGS_EXPECTED_VERDICT = "RESTRICTED_FORENSIC_RECONSTRUCTION_ACCEPTED_WITH_EXPLICIT_NONCLAIMS"
BGS_LEGACY_CONTROLLER_VERSION = "audit_replicate_skeleton.v1"
BGS_EXPLICIT_CONTROLLER_VERSION = "audit_replicate_profile_substrate.v2"

GENERIC_BGS_DERIVED_PATTERNS = (
    r"bgs",
    r"d447",
    r"\bactive[- _]lambda\b",
    r"\bpydsge\b",
    r"\bdynare\s+parity\b",
    r"\bappendix\s+(?:i|j|k|l)\b",
    r"\bqe\b",
    r"\bquantitative\s+easing\b",
)

GENERIC_REQUIRED_DIRECTORIES = (
    "source_corpus",
    "candidate_tree",
    "diagnostics",
)

GENERIC_REQUIRED_FILES = (
    "run_manifest.json",
    "controller_state.json",
    "evidence_contract.md",
    "phase_ledger.md",
    "source_corpus/intake_scaffold.json",
    "source_witnesses.jsonl",
    "object_surfaces.jsonl",
    "hypothesis_nodes.jsonl",
    "candidate_tree/candidate_family_registry.jsonl",
    "runtime_rungs.jsonl",
    "validation_rungs.jsonl",
    "same_object_bridges.jsonl",
    "blocker_certificates.jsonl",
    "best_reconstruction_verdicts.jsonl",
    "report_objective_deltas.jsonl",
    "frontier_node_ledger.jsonl",
    "frontier_definition_anchor.json",
    "frontier_transition_ledger.jsonl",
    "frontier_migration_ledger.jsonl",
    "scheduler_progress_ledger.jsonl",
    "scheduler_heartbeat.jsonl",
    "stop_checks.jsonl",
    "protected_actions.json",
    "authorization_records.jsonl",
    "controller_state_machine.json",
)

GENERIC_SCIENTIFIC_LEDGER_FILES = (
    "source_witnesses.jsonl",
    "object_surfaces.jsonl",
    "hypothesis_nodes.jsonl",
    "candidate_tree/candidate_family_registry.jsonl",
    "runtime_rungs.jsonl",
    "validation_rungs.jsonl",
    "same_object_bridges.jsonl",
    "blocker_certificates.jsonl",
    "best_reconstruction_verdicts.jsonl",
    "report_objective_deltas.jsonl",
)

GENERIC_REQUIRED_NONCLAIMS = (
    "not_arbitrary_paper_replication",
    "not_scientific_correctness",
    "not_exact_replication_without_same_object_evidence",
    "not_worker_output_ingestion",
    "not_runtime_or_retrieval_authorized",
    "not_report_or_close_readiness",
    "not_product_ready_audit_replicate_automation",
    "not_universal_paper_replication_capability",
)

GENERIC_FORBIDDEN_FILES = (
    "foundation",
    "inventories",
    "code",
    "figures_tables",
    "appendix_lanes",
    "report",
    "reviews",
    "source_corpus/corpus_manifest.json",
    "candidate_tree/candidate_family_registry.json",
    "bgs_backtest_gates.json",
    "bgs_replay_adapter_manifest.json",
    "phase_templates.json",
    "repair_loop_policy.json",
    "pilot_screening_package.json",
    "candidate_no_run_certificates.jsonl",
    "report_gate.json",
    "human_report_blueprint.json",
    "human_report_readiness.json",
    "tool_design_traceability.json",
    "tool_implementation_manual.json",
    "close_record.md",
    "foundation_contract.json",
    "profile.json",
    "profile_definition.json",
    "worker_receipts.jsonl",
    "worker_proposals.jsonl",
    "promotion_records.jsonl",
    "final_packet.json",
)

LEGACY_BGS_FORBIDDEN_PHASE3_TOKENS = (
    "audit_replicate_worker",
    "worker_output_receipt",
    "worker_receipt",
    "worker_proposal",
    "frontier_node_proposal",
    "promotion_record",
    "promotion_schema",
    "final_packet",
)

LEGACY_BGS_MANIFEST_FIELDS = frozenset(
    {
        "schema_version",
        "run_id",
        "paper_id",
        "paper_title",
        "mode",
        "controller_version",
        "active_milestone_id",
        "output_dir",
        "corpus_dir",
        "seed_artifacts",
        "expected_verdict",
        "nonclaim_boundary",
        "forbidden_actions",
    }
)

LEGACY_BGS_STATE_FIELDS = frozenset(
    {
        "schema_version",
        "run_id",
        "paper_id",
        "status",
        "active_phase",
        "active_milestone_id",
        "current_gate",
        "next_frontier",
        "expected_verdict",
        "nonclaims",
    }
)

LEGACY_BGS_REQUIRED_DIRECTORIES = frozenset(
    {
        "appendix_lanes",
        "candidate_tree",
        "code",
        "diagnostics",
        "figures_tables",
        "foundation",
        "inventories",
        "report",
        "reviews",
        "source_corpus",
    }
)

LEGACY_BGS_REQUIRED_FILES = frozenset(
    {
        "authorization_records.jsonl",
        "best_reconstruction_verdicts.jsonl",
        "bgs_backtest_gates.json",
        "bgs_replay_adapter_manifest.json",
        "blocker_certificates.jsonl",
        "candidate_no_run_certificates.jsonl",
        "candidate_tree/candidate_family_registry.json",
        "close_record.md",
        "code/code_or_no_run_alignment.json",
        "controller_state.json",
        "controller_state_machine.json",
        "evidence_contract.md",
        "foundation/derivation_obligation_ledger.json",
        "foundation/project_delta_map.json",
        "foundation/reader_comprehension_repair_pass.json",
        "foundation/source_equation_sequence.json",
        "foundation/source_grounded_notation_map.json",
        "foundation_contract.json",
        "frontier_node_ledger.jsonl",
        "human_report_blueprint.json",
        "human_report_readiness.json",
        "hypothesis_nodes.jsonl",
        "inventories/assumption_inventory.json",
        "object_surfaces.jsonl",
        "phase_ledger.md",
        "phase_templates.json",
        "pilot_screening_package.json",
        "protected_actions.json",
        "repair_loop_policy.json",
        "report/human_report_draft_scaffold.md",
        "report/tool_design_traceability.md",
        "report/tool_implementation_manual.md",
        "report_gate.json",
        "report_objective_deltas.jsonl",
        "run_manifest.json",
        "runtime_rungs.jsonl",
        "same_object_bridges.jsonl",
        "scheduler_heartbeat.jsonl",
        "scheduler_progress_ledger.jsonl",
        "source_corpus/corpus_manifest.json",
        "source_witnesses.jsonl",
        "stop_checks.jsonl",
        "tool_design_traceability.json",
        "tool_implementation_manual.json",
        "validation_rungs.jsonl",
    }
)

LEGACY_BGS_V39_AUTHORITY_FILES = frozenset(
    {
        "frontier_definition_anchor.json",
        "frontier_transition_ledger.jsonl",
        "frontier_migration_ledger.jsonl",
    }
)

LEGACY_BGS_TRANSACTION_DIRECTORIES = frozenset(
    {
        ".audit_replicate_v39_migration_transaction",
        ".audit_replicate_v39_transition_transaction",
    }
)

LEGACY_BGS_SCHEDULER_TRANSACTION_FILE = ".audit_replicate_v39_scheduler_operation.json"

# These hashes bind recursive object keys and JSON value types, while leaving
# run-specific paths, hashes, and status values to the semantic validators.
LEGACY_BGS_V38_SCHEMA_SHAPE_SHA256 = MappingProxyType(
    {
        "authorization_records.jsonl": "3fa2f18c2034a5b09b0206372559ad85b477299deded6b826b4059a73626df6c",
        "best_reconstruction_verdicts.jsonl": "d0a76844d9e0358cc525f6c2db305c67f19a0922ebad6f40d59e40696ca44928",
        "bgs_backtest_gates.json": "7f9a8f537a2829f82296871bb43166c048cda1d0e6b48dcf920a058c181d76d7",
        "bgs_replay_adapter_manifest.json": "5cdf966a4ee1f04c4fda258f358189d489d16a22569f19d88e862ce357115d5f",
        "blocker_certificates.jsonl": "9ccda500f04fdc7dfa37274d57535282fdfdbe8c353b9b19fa9920061c85e404",
        "candidate_no_run_certificates.jsonl": "ee36e512257b711b1c7f8dc269ab3d443bcf2152cdca61e0581120fdb41d8b80",
        "candidate_tree/candidate_family_registry.json": "a4bd1aafe514e677b33f33963311c7837ff4e4092cf65f20afca75e32ac86df8",
        "code/code_or_no_run_alignment.json": "831baf8085e10d8717805f4032e1f7ab25c1457a65913aed941a593f5afb40a3",
        "controller_state.json": "efeac4c3abf86c4937fa3487d7f852bf6b868ac20afc159180b86047cce54b08",
        "controller_state_machine.json": "a8292fd40ec406bf85ddf4119cbf99fe44802b052e673786a857d94b594c0d52",
        "foundation/derivation_obligation_ledger.json": "af1e61287eb6acb5b48116b124bc4b441953babbcfd0f6074cdd67b01a501afd",
        "foundation/project_delta_map.json": "831baf8085e10d8717805f4032e1f7ab25c1457a65913aed941a593f5afb40a3",
        "foundation/reader_comprehension_repair_pass.json": "af1e61287eb6acb5b48116b124bc4b441953babbcfd0f6074cdd67b01a501afd",
        "foundation/source_equation_sequence.json": "ba6b0b48fabca748f3583be8ed6e9fe28889445283b5b2d6984776743453b3a6",
        "foundation/source_grounded_notation_map.json": "af1e61287eb6acb5b48116b124bc4b441953babbcfd0f6074cdd67b01a501afd",
        "foundation_contract.json": "37b0af46f5525df69996ef2ae1107b117e28aeddd05c471bd30c3f86ad1206ea",
        "frontier_node_ledger.jsonl": "3968a1d3dd9feab31974b0e77fc5f7146d76474efd2f3ba247232bd91ea43ab0",
        "human_report_blueprint.json": "f435c7f051b1aed58c2491b69299cc1826788e73d76aa7a3830c2e903df1de49",
        "human_report_readiness.json": "e11c36c959ae0f78fe7ed548786626f7e044385118cf3cfd1bdfa0c38b66644f",
        "hypothesis_nodes.jsonl": "e166547b3036e0a3e45356bc3cb68bb6434b5aa47d515358ff0829693cf2ea20",
        "inventories/assumption_inventory.json": "831baf8085e10d8717805f4032e1f7ab25c1457a65913aed941a593f5afb40a3",
        "object_surfaces.jsonl": "c4fcbef3c2cd12eaad973b3af5720308af15851a3b4c3f1ffd792a0dd431c6d3",
        "phase_templates.json": "cc8a558c458db0eb05162b8e406881f0d899ba6511202b5163b432ab434ea9a7",
        "pilot_screening_package.json": "73a26c382c6ffe1462d4e944f8480e2c7be411dbb104a873fe03702d0fcb088a",
        "protected_actions.json": "672dca9a2522dfccc02df6899b732cdc99d14feb56ea597069d128af2b31566f",
        "repair_loop_policy.json": "ebdc85546efdbb95bed25cdac8638eb362128ef2d15ce4e371e331f0c6840e11",
        "report_gate.json": "b290ce11a5f28043d1893cfc4d1b5176485bf1e0845ab385247cdf7de36cdca0",
        "report_objective_deltas.jsonl": "ee36e512257b711b1c7f8dc269ab3d443bcf2152cdca61e0581120fdb41d8b80",
        "run_manifest.json": "e51533ae354a60ed9917009bfe18c9434216510a1891dd9d07f83bcfc2f7bf0e",
        "runtime_rungs.jsonl": "4a28005189c8e835764865d559dcf6d65fb15308ff778559d0169c8fe358055e",
        "same_object_bridges.jsonl": "91c54ef8c6634f93b4b948b13ef7e3020956edd75685d1b271aa478d09434708",
        "scheduler_heartbeat.jsonl": "6410ae674f19bf3f15653e38b39f7df5db76371c68f38f4c4c810fe7f01702d1",
        "scheduler_progress_ledger.jsonl": "25860c24eab54279a6e22eda814931befa398f5af921effd6180feef9c857f1f",
        "source_corpus/corpus_manifest.json": "fa00a49d6913abd9034eec9406401a1bcdc1a8f9c2fcf42b738bd3449c55ee3a",
        "source_witnesses.jsonl": "07bb293b8bcd3b242520934cb1a5de66efb25cb7cf90bbb4bd5a94748953500b",
        "stop_checks.jsonl": "230d40a5b013cd468d05c53d4e825002cada4c35300b2a8fb43e2662f5885847",
        "tool_design_traceability.json": "052a4d7ae719394061b542c27fe24d0a706ba7dbe2a39e0ff60594dbb2af6c90",
        "tool_implementation_manual.json": "8d80f4e932e99950b1597d16ed210351f46c4e53fc5444058e4e96dee59f93a1",
        "validation_rungs.jsonl": "29113b345f51094e8e3854d77de614c43866dd268d1dfccc3ba2e63aa5cf1263",
    }
)

# Shape validation cannot distinguish same-shaped row permutations. This
# second commitment preserves ordered stable IDs and endpoint/scheduler
# decisions while deliberately excluding run-specific paths, hashes, prose,
# sizes, and the run directory-derived run_id.
LEGACY_BGS_V38_SEMANTIC_ORDER_FIELDS = frozenset(
    {
        "mode",
        "verdict",
        "stop_verdict",
        "valid_stop_condition",
        "endpoint_status",
        "safe_frontier_status",
        "senior_PI_boundary_status",
        "budget_frontier_status",
        "declared_safe_frontier_status",
        "ledger_safe_frontier_status",
        "declared_senior_PI_boundary_status",
        "ledger_senior_PI_boundary_status",
        "next_safe_node_or_true_blocker",
        "true_blocker_status",
        "authorized_scope",
    }
)

LEGACY_BGS_V38_SEMANTIC_ORDER_EXCLUDED_ID_FIELDS = frozenset({"run_id"})

# The built-in authorization row is authority-bearing, so legacy profile
# resolution binds its complete canonical value before any migration lock.
LEGACY_BGS_V38_BUILTIN_AUTHORIZATION_SHA256 = (
    "40fbacc2cdfe03cf45aa4d2c5d4910aa296b483380b3095b04ac598af4f5d2d8"
)

LEGACY_BGS_V38_SEMANTIC_ORDER_SHA256 = MappingProxyType(
    {
        "authorization_records.jsonl": "24fdf0b7f575d0c7ef331b01eb0d5c31d2e58b34e2c3f4405dd74028ad314467",
        "best_reconstruction_verdicts.jsonl": "21cdfe33df04f246d52291f8b70c80201e26d5bc2520b3dd0835e5b3e41d62b2",
        "bgs_backtest_gates.json": "ed90b668fa443a77d3f011c6395505233eabeea7624cd7066483ee60bd3a48b6",
        "bgs_replay_adapter_manifest.json": "ebd611eec975c8fafa00b1c3e8f90420248df35f4a97642751b7ba143734bd77",
        "blocker_certificates.jsonl": "a92b8f42470d5b5197f99c07f210cf88947d698d85f8b727b4d010f02d4684b4",
        "candidate_tree/candidate_family_registry.json": "4375225c1fed08a49106d60ca67f9f65433a67b9196ee6303d275638049c6b99",
        "code/code_or_no_run_alignment.json": "fe0182be2fbd17e73fa55ee25c4ee07bbc267486148bb7c84c303de2d06b2d58",
        "controller_state.json": "daaa9fa192ca40d60ebbb7e033776c3b0d6a60c79a9c8729ed521f3c8289cb69",
        "controller_state_machine.json": "5d9b1b4c153b5ae65f6e3bc9adb38546ab37e9006ed59dfa3f8953b20a830a34",
        "foundation/derivation_obligation_ledger.json": "100ec5e6b7faedbe4b12182c092db220f4e0cfbba12790ff242fb5ac3a76889a",
        "foundation/project_delta_map.json": "d6ec1f46c85e40ffc5c1676a8627d176223d694e06e4a675d1fec7a1b7c3106c",
        "foundation/reader_comprehension_repair_pass.json": "bb3990ebb0625dfa476ff7ef1c5a5239885de21f76a367868abaa9c0cc50c855",
        "foundation/source_equation_sequence.json": "c5f590da2ec630d3e81175c24890628755b8b4821fc917db102356f896e4074d",
        "foundation/source_grounded_notation_map.json": "a933bcc0bf0c5120c033f850fd4ebaab742b64a5a4be848b16789f76bf630a4b",
        "foundation_contract.json": "df7b07c94443769e9bda62fc7d4c227ea66696708350642d507f2113beb5e455",
        "frontier_node_ledger.jsonl": "663d43f7179325348023c0a74018944c426f18316e9f8c878c4da3bc41333d54",
        "human_report_blueprint.json": "a2791640b84b5c1c3ae8b9f7f458950dbf6d8726cfb544443ff79ff8845f16ce",
        "human_report_readiness.json": "aeccb3d3ab27be6586aaf1ff6ca06049548747824157e331d6eaa4afb62f2ecf",
        "hypothesis_nodes.jsonl": "179954163cf6c94a72fcb7b7998c05641b6ff92e3e56bba6d7cd44f36c1cb2f5",
        "inventories/assumption_inventory.json": "fb62df47df6a24e4931bd6cd325ad9ac8f9ce8e124f83afd3b067b74b4ef93b2",
        "object_surfaces.jsonl": "d8bdb101a3703b9a5ecdf390654d2b4369ab65bd973c2ba2277a15648253051f",
        "phase_templates.json": "d3e5d154674a58d7419023e8872d7f81ee0fba4819c304e3d56bc2d33197274a",
        "pilot_screening_package.json": "4cc6e3f3314d4a55d122b34e6c44fcb733103a5ac4df3bbad9654b8ac4495788",
        "protected_actions.json": "a19a967be79a2d43eb764683c13e83780b281c9632193bce8f567bbfc175e950",
        "repair_loop_policy.json": "2f5fa264ffd460746d64ad4c67e12e545250107cd33119e471a574d276ca2c31",
        "report_gate.json": "72cfb3e335e2bdbd37ac64db98ca3cfb6127b58eb9533d33a21f0b93ac9e036d",
        "run_manifest.json": "e71c27122a74274aa7a1f3be4444aad227ba6490a4ec4c10765f0744d53e615a",
        "runtime_rungs.jsonl": "cfc9ac66c44fd22d864c9bf00608c330c650f9f51ff7cabe61a3a18910cc7c4d",
        "same_object_bridges.jsonl": "50fd3bc7928533a3b28eaf2d6d00759f36a572d34dd8ae635bf73d75c5ff4bc5",
        "scheduler_heartbeat.jsonl": "4139c5731990cdb94a723b14cd316b547eef165af28faa8d9f4d7a2c16b28d86",
        "scheduler_progress_ledger.jsonl": "5de9da73db8adb91736821ffdbac6933cd55f0b0237954b2c3b8556408542a91",
        "source_corpus/corpus_manifest.json": "c57709fc5e46ef012a5515fcdc23c1e4baabcdc792549ebb15fef0c8bdb79be4",
        "source_witnesses.jsonl": "9498c76fac485a70176c9bb5d1c2a89db2be7ae3dcf089d3ecd3c3a6d73abe43",
        "stop_checks.jsonl": "e435c26a40422697e6cd006c3d2c2ae97e57f9e3e1f99f0ffaa8536d29a46e84",
        "tool_design_traceability.json": "29d8033423134b88b73942450c4046f3adbfb66eafe3b157cdf8bd6ecf64a25c",
        "tool_implementation_manual.json": "40209e0da23057068557711fd3b24a0d4c2eafdea1f79554fa2296b15415a781",
        "validation_rungs.jsonl": "127fdb01f93c78fd91edf5bc528e8c5ccb54cebc86b6f9603a64808ab0963010",
    }
)

LEGACY_BGS_V39_MUTABLE_SCHEMA_FILES = frozenset(
    {
        "controller_state_machine.json",
        "frontier_node_ledger.jsonl",
        "scheduler_heartbeat.jsonl",
        "scheduler_progress_ledger.jsonl",
        "stop_checks.jsonl",
    }
)


@dataclass(frozen=True)
class AuditReplicateProfile:
    schema_version: str
    profile_id: str
    initialization_mode: str
    validator_id: str
    compatibility_policy: str
    required_directories: tuple[str, ...]
    required_files: tuple[str, ...]
    required_nonclaims: tuple[str, ...]
    forbidden_inherited_files: tuple[str, ...]


@dataclass(frozen=True)
class ResolvedRunIdentity:
    profile: AuditReplicateProfile
    paper_id: str
    paper_title: str
    resolution_mode: str

    def binding(self) -> dict[str, str]:
        return {
            "profile_schema_version": self.profile.schema_version,
            "profile_id": self.profile.profile_id,
            "paper_id": self.paper_id,
            "paper_title": self.paper_title,
        }


BGS_PROFILE = AuditReplicateProfile(
    schema_version=PROFILE_SCHEMA_VERSION,
    profile_id=BGS_PROFILE_ID,
    initialization_mode="bgs_d447_replay_backtest",
    validator_id="bgs_d447_replay_validator_v1",
    compatibility_policy="exact_phase1_bgs_shape_read_only",
    required_directories=(),
    required_files=(),
    required_nonclaims=(),
    forbidden_inherited_files=(),
)

GENERIC_PROFILE = AuditReplicateProfile(
    schema_version=PROFILE_SCHEMA_VERSION,
    profile_id=GENERIC_PROFILE_ID,
    initialization_mode="target_neutral_intake",
    validator_id="generic_target_neutral_validator_v1",
    compatibility_policy="explicit_profile_only_no_inference",
    required_directories=GENERIC_REQUIRED_DIRECTORIES,
    required_files=GENERIC_REQUIRED_FILES,
    required_nonclaims=GENERIC_REQUIRED_NONCLAIMS,
    forbidden_inherited_files=GENERIC_FORBIDDEN_FILES,
)

PROFILES: Mapping[str, AuditReplicateProfile] = MappingProxyType(
    {
        BGS_PROFILE.profile_id: BGS_PROFILE,
        GENERIC_PROFILE.profile_id: GENERIC_PROFILE,
    }
)


def profile_by_id(profile_id: str) -> AuditReplicateProfile:
    try:
        return PROFILES[profile_id]
    except KeyError as exc:
        raise ValueError("unknown_audit_replicate_profile") from exc


def resolve_initialization_profile(
    *,
    legacy_paper: str | None,
    profile_id: str | None,
    paper_id: str | None,
    paper_title: str | None,
) -> ResolvedRunIdentity:
    profile_identity_supplied = any(value is not None for value in (profile_id, paper_id, paper_title))
    if legacy_paper is not None and profile_identity_supplied:
        raise ValueError("ambiguous_legacy_and_profile_init_arguments")
    if legacy_paper is not None:
        if legacy_paper != BGS_PAPER_ID:
            raise ValueError(f"unknown_legacy_audit_replicate_paper:{legacy_paper}")
        return ResolvedRunIdentity(
            profile=BGS_PROFILE,
            paper_id=BGS_PAPER_ID,
            paper_title=BGS_PAPER_TITLE,
            resolution_mode="legacy_bgs_cli_compatibility",
        )
    if profile_id is None:
        raise ValueError("audit_replicate_init_requires_legacy_paper_or_explicit_profile")

    profile = profile_by_id(profile_id)
    if profile.profile_id == BGS_PROFILE_ID:
        if paper_id is not None or paper_title is not None:
            raise ValueError("bgs_profile_uses_fixed_identity")
        return ResolvedRunIdentity(
            profile=profile,
            paper_id=BGS_PAPER_ID,
            paper_title=BGS_PAPER_TITLE,
            resolution_mode="explicit_static_profile",
        )

    if paper_id is None or paper_title is None:
        raise ValueError("generic_profile_requires_paper_id_and_title")
    clean_paper_id, clean_title = _validated_generic_identity(paper_id, paper_title)
    return ResolvedRunIdentity(
        profile=profile,
        paper_id=clean_paper_id,
        paper_title=clean_title,
        resolution_mode="explicit_static_profile",
    )


def resolve_run_profile(
    run_dir: Path,
    *,
    pending_close_manifest: str | None = None,
) -> ResolvedRunIdentity:
    manifest = _read_json_object(run_dir / "run_manifest.json")
    state = _read_json_object(run_dir / "controller_state.json")
    manifest_profile = manifest.get("profile_id")
    state_profile = state.get("profile_id")

    if manifest_profile is not None or state_profile is not None:
        if not isinstance(manifest_profile, str) or not isinstance(state_profile, str):
            raise ValueError("explicit_run_profile_must_exist_in_manifest_and_state")
        if manifest_profile != state_profile:
            raise ValueError("explicit_run_profile_mismatch")
        profile = profile_by_id(manifest_profile)
        paper_id = _matching_nonempty_string(manifest, state, "paper_id")
        paper_title = _matching_nonempty_string(manifest, state, "paper_title")
        if profile.profile_id == BGS_PROFILE_ID:
            if paper_id != BGS_PAPER_ID or paper_title != BGS_PAPER_TITLE:
                raise ValueError("explicit_bgs_profile_identity_mismatch")
            if manifest.get("mode") != "replay_backtest":
                raise ValueError("explicit_bgs_profile_mode_mismatch")
            if manifest.get("controller_version") != BGS_EXPLICIT_CONTROLLER_VERSION:
                raise ValueError("explicit_bgs_profile_controller_version_mismatch")
        else:
            if manifest.get("mode") not in {
                "target_neutral_intake",
                "reviewed_evidence_replay",
            }:
                raise ValueError("explicit_generic_profile_mode_mismatch")
            _validated_generic_identity(paper_id, paper_title)
        return ResolvedRunIdentity(
            profile=profile,
            paper_id=paper_id,
            paper_title=paper_title,
            resolution_mode="explicit_profile_from_run",
        )

    _validate_legacy_bgs_shape(
        run_dir,
        manifest,
        state,
        pending_close_manifest=pending_close_manifest,
    )
    return ResolvedRunIdentity(
        profile=BGS_PROFILE,
        paper_id=BGS_PAPER_ID,
        paper_title=str(manifest.get("paper_title") or BGS_PAPER_TITLE),
        resolution_mode="legacy_phase1_bgs_read_only",
    )


def run_has_explicit_profile_marker(run_dir: Path) -> bool:
    for filename in ("run_manifest.json", "controller_state.json"):
        try:
            payload = _read_json_object(run_dir / filename)
        except ValueError:
            continue
        if "profile_id" in payload:
            return True
    return False


def run_looks_like_legacy_bgs(run_dir: Path) -> bool:
    for filename in ("run_manifest.json", "controller_state.json"):
        try:
            payload = _read_json_object(run_dir / filename)
        except ValueError:
            continue
        if payload.get("paper_id") == BGS_PAPER_ID and "profile_id" not in payload:
            return True
    return False


def legacy_bgs_forbidden_addition_errors(run_dir: Path) -> list[str]:
    errors: list[str] = []
    for path in sorted(run_dir.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        relative_path = str(path.relative_to(run_dir))
        lowered_path = relative_path.lower()
        for token in LEGACY_BGS_FORBIDDEN_PHASE3_TOKENS:
            if token in lowered_path:
                errors.append(f"legacy_bgs_forbidden_phase3_artifact:{relative_path}:{token}")
        try:
            lowered_content = path.read_text(encoding="utf-8").lower()
        except (OSError, UnicodeDecodeError):
            continue
        for token in LEGACY_BGS_FORBIDDEN_PHASE3_TOKENS:
            if token in lowered_content:
                errors.append(f"legacy_bgs_forbidden_phase3_schema:{relative_path}:{token}")
    return errors


def _json_schema_shape(value: Any) -> Any:
    if isinstance(value, dict):
        return [
            "object",
            [[key, _json_schema_shape(item)] for key, item in sorted(value.items())],
        ]
    if isinstance(value, list):
        return ["array", len(value), [_json_schema_shape(item) for item in value]]
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    return f"unsupported:{type(value).__name__}"


def _json_schema_shape_sha256(value: Any) -> str:
    shape_bytes = json.dumps(
        _json_schema_shape(value),
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(shape_bytes).hexdigest()


def _json_semantic_order_projection(value: Any) -> Any | None:
    if isinstance(value, dict):
        entries: list[list[Any]] = []
        for key, item in sorted(value.items()):
            is_stable_id = (
                (key.endswith("_id") or key.endswith("_ids"))
                and key not in LEGACY_BGS_V38_SEMANTIC_ORDER_EXCLUDED_ID_FIELDS
            )
            if is_stable_id or key in LEGACY_BGS_V38_SEMANTIC_ORDER_FIELDS:
                entries.append([key, item])
                continue
            child = _json_semantic_order_projection(item)
            if child is not None:
                entries.append([key, child])
        return ["object", entries] if entries else None
    if isinstance(value, list):
        children: list[list[Any]] = []
        for index, item in enumerate(value):
            child = _json_semantic_order_projection(item)
            if child is not None:
                children.append([index, child])
        return ["array", len(value), children] if children else None
    return None


def _json_semantic_order_sha256(value: Any) -> str:
    projection_bytes = json.dumps(
        _json_semantic_order_projection(value),
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(projection_bytes).hexdigest()


def _json_exact_sha256(value: Any) -> str:
    value_bytes = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(value_bytes).hexdigest()


def _safe_relative_file(value: Any) -> str | None:
    if not isinstance(value, str) or not value or "\\" in value:
        return None
    path = Path(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        return None
    return str(path)


def _legacy_transition_bound_files(run_dir: Path) -> set[str]:
    path = run_dir / "frontier_transition_ledger.jsonl"
    if not path.is_file() or path.is_symlink():
        return set()
    try:
        transitions = [
            json.loads(line)
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    except (OSError, json.JSONDecodeError):
        return set()
    allowed: set[str] = set()
    for transition in transitions:
        if not isinstance(transition, dict):
            continue
        manifest_path = _safe_relative_file(transition.get("manifest_path"))
        if manifest_path is not None:
            allowed.add(manifest_path)
        artifact_results = transition.get("artifact_results")
        if not isinstance(artifact_results, list):
            continue
        for result in artifact_results:
            if not isinstance(result, dict):
                continue
            artifact_path = _safe_relative_file(result.get("path"))
            if artifact_path is not None:
                allowed.add(artifact_path)
    return allowed


def _legacy_pending_close_files(
    run_dir: Path,
    pending_close_manifest: str | None,
) -> set[str]:
    manifest_path = _safe_relative_file(pending_close_manifest)
    if manifest_path is None:
        return set()
    allowed = {manifest_path}
    node_path = run_dir / "frontier_node_ledger.jsonl"
    try:
        nodes = [
            json.loads(line)
            for line in node_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    except (OSError, json.JSONDecodeError):
        return allowed
    for node in nodes:
        gate = node.get("close_gate") if isinstance(node, dict) else None
        artifacts = gate.get("required_artifacts") if isinstance(gate, dict) else None
        if not isinstance(artifacts, list):
            continue
        for artifact in artifacts:
            artifact_path = (
                _safe_relative_file(artifact.get("path"))
                if isinstance(artifact, dict)
                else None
            )
            if artifact_path is not None:
                allowed.add(artifact_path)
    return allowed


def legacy_bgs_tree_shape_errors(
    run_dir: Path,
    *,
    pending_close_manifest: str | None = None,
) -> list[str]:
    errors: list[str] = []
    has_v39_authority = any(
        (run_dir / relative_path).exists()
        for relative_path in LEGACY_BGS_V39_AUTHORITY_FILES
    ) or (run_dir / ".audit_replicate_v39_migration_transaction").exists()
    allowed_files = set(LEGACY_BGS_REQUIRED_FILES)
    if has_v39_authority:
        allowed_files.update(LEGACY_BGS_V39_AUTHORITY_FILES)
        allowed_files.update(_legacy_transition_bound_files(run_dir))
    allowed_files.update(_legacy_pending_close_files(run_dir, pending_close_manifest))
    scheduler_transaction = run_dir / LEGACY_BGS_SCHEDULER_TRANSACTION_FILE
    if scheduler_transaction.exists() or scheduler_transaction.is_symlink():
        allowed_files.add(LEGACY_BGS_SCHEDULER_TRANSACTION_FILE)

    allowed_directories = {".", *LEGACY_BGS_REQUIRED_DIRECTORIES}
    for relative_path in allowed_files:
        parent = Path(relative_path).parent
        while str(parent) != ".":
            allowed_directories.add(str(parent))
            parent = parent.parent

    for path in sorted(run_dir.rglob("*")):
        relative_path = str(path.relative_to(run_dir))
        parts = Path(relative_path).parts
        if parts and parts[0] in LEGACY_BGS_TRANSACTION_DIRECTORIES:
            continue
        if path.is_symlink():
            errors.append(f"legacy_bgs_tree_symlink_forbidden:{relative_path}")
        elif path.is_dir():
            if relative_path not in allowed_directories:
                errors.append(f"legacy_bgs_unexpected_directory:{relative_path}")
        elif path.is_file():
            if relative_path not in allowed_files:
                errors.append(f"legacy_bgs_unexpected_file:{relative_path}")
        else:
            errors.append(f"legacy_bgs_tree_entry_must_be_regular:{relative_path}")

    missing_directories = sorted(
        relative_path
        for relative_path in LEGACY_BGS_REQUIRED_DIRECTORIES
        if not (run_dir / relative_path).is_dir()
    )
    errors.extend(
        f"legacy_bgs_missing_required_directory:{relative_path}"
        for relative_path in missing_directories
    )
    missing_files = sorted(
        relative_path
        for relative_path in LEGACY_BGS_REQUIRED_FILES
        if not (run_dir / relative_path).is_file()
    )
    errors.extend(
        f"legacy_bgs_missing_required_file:{relative_path}"
        for relative_path in missing_files
    )

    commitment_paths = sorted(
        set(LEGACY_BGS_V38_SCHEMA_SHAPE_SHA256)
        | set(LEGACY_BGS_V38_SEMANTIC_ORDER_SHA256)
    )
    for relative_path in commitment_paths:
        if has_v39_authority and relative_path in LEGACY_BGS_V39_MUTABLE_SCHEMA_FILES:
            continue
        path = run_dir / relative_path
        if not path.is_file() or path.is_symlink():
            continue
        try:
            if path.suffix == ".json":
                payload: Any = json.loads(path.read_text(encoding="utf-8"))
            else:
                payload = [
                    json.loads(line)
                    for line in path.read_text(encoding="utf-8").splitlines()
                    if line.strip()
                ]
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"legacy_bgs_schema_unreadable:{relative_path}:{exc}")
            continue
        expected_shape_sha256 = LEGACY_BGS_V38_SCHEMA_SHAPE_SHA256.get(relative_path)
        if (
            expected_shape_sha256 is not None
            and _json_schema_shape_sha256(payload) != expected_shape_sha256
        ):
            errors.append(f"legacy_bgs_schema_shape_mismatch:{relative_path}")
        expected_semantic_sha256 = LEGACY_BGS_V38_SEMANTIC_ORDER_SHA256.get(relative_path)
        semantic_mismatch = (
            expected_semantic_sha256 is not None
            and _json_semantic_order_sha256(payload) != expected_semantic_sha256
        )
        if relative_path == "authorization_records.jsonl":
            builtin_record = payload[0] if isinstance(payload, list) and payload else None
            semantic_mismatch = semantic_mismatch or (
                _json_exact_sha256(builtin_record)
                != LEGACY_BGS_V38_BUILTIN_AUTHORIZATION_SHA256
            )
        if semantic_mismatch:
            errors.append(f"legacy_bgs_semantic_order_mismatch:{relative_path}")
    return errors


def _matching_nonempty_string(
    manifest: Mapping[str, Any],
    state: Mapping[str, Any],
    field: str,
) -> str:
    left = manifest.get(field)
    right = state.get(field)
    if not isinstance(left, str) or not left.strip():
        raise ValueError(f"explicit_run_{field}_missing_or_empty")
    if not isinstance(right, str) or not right.strip():
        raise ValueError(f"explicit_run_{field}_missing_or_empty")
    if left != right:
        raise ValueError(f"explicit_run_{field}_mismatch")
    return left


def _validate_legacy_bgs_shape(
    run_dir: Path,
    manifest: Mapping[str, Any],
    state: Mapping[str, Any],
    *,
    pending_close_manifest: str | None = None,
) -> None:
    gates = _read_json_object(run_dir / "bgs_backtest_gates.json")
    replay = _read_json_object(run_dir / "bgs_replay_adapter_manifest.json")
    anchor_path = run_dir / "frontier_definition_anchor.json"
    anchor = _read_json_object(anchor_path) if anchor_path.exists() else None
    gate_ids = [
        gate.get("gate_id")
        for gate in gates.get("gates", [])
        if isinstance(gate, dict)
    ]
    expected_gate_ids = [
        "gate_01_seed_package_present",
        "gate_02_nonclaims_preserved",
        "gate_03_surface_status_correct",
        "gate_04_code_evidence_scoped",
        "gate_05_obc_boundary_correct",
        "gate_06_appendix_I_L_classification_correct",
        "gate_07_report_readability",
    ]
    conditions = (
        set(manifest) == LEGACY_BGS_MANIFEST_FIELDS,
        manifest.get("schema_version") == "audit_replicate_run_manifest.v1",
        manifest.get("paper_id") == BGS_PAPER_ID,
        manifest.get("mode") == "replay_backtest",
        manifest.get("controller_version") == BGS_LEGACY_CONTROLLER_VERSION,
        manifest.get("expected_verdict") == BGS_EXPECTED_VERDICT,
        isinstance(manifest.get("seed_artifacts"), list),
        set(state) == LEGACY_BGS_STATE_FIELDS,
        state.get("schema_version") == "audit_replicate_controller_state.v1",
        state.get("paper_id") == BGS_PAPER_ID,
        state.get("expected_verdict") == BGS_EXPECTED_VERDICT,
        "paper_title" not in state,
        gates.get("schema_version") == "bgs_backtest_gates.v1",
        set(gates) == {"schema_version", "paper_id", "expected_verdict", "gates"},
        gates.get("paper_id") == BGS_PAPER_ID,
        gate_ids == expected_gate_ids,
        replay.get("schema_version") == "audit_replicate_bgs_replay_adapter.v1",
        set(replay)
        == {
            "schema_version",
            "paper_id",
            "mode",
            "adapter_status",
            "expected_verdict",
            "d447_phase_records",
            "workflow_phase_mappings",
            "gate_crosswalk",
            "evidence_mode_policy",
            "nonclaim_boundary",
        },
        replay.get("paper_id") == BGS_PAPER_ID,
        replay.get("adapter_status") == "referenced_existing_evidence_only",
        anchor is None or "profile_binding" not in anchor,
    )
    if not all(conditions):
        raise ValueError("unknown_or_unmigrated_audit_replicate_profile")
    forbidden_additions = legacy_bgs_forbidden_addition_errors(run_dir)
    if forbidden_additions:
        raise ValueError(forbidden_additions[0])
    tree_errors = legacy_bgs_tree_shape_errors(
        run_dir,
        pending_close_manifest=pending_close_manifest,
    )
    if tree_errors:
        raise ValueError(tree_errors[0])


def _validated_generic_identity(paper_id: str, paper_title: str) -> tuple[str, str]:
    clean_paper_id = paper_id.strip()
    clean_title = paper_title.strip()
    if not clean_paper_id or not clean_title:
        raise ValueError("generic_identity_fields_must_be_nonempty")
    if len(clean_paper_id) > 128 or not re.fullmatch(r"[A-Za-z0-9_.:-]+", clean_paper_id):
        raise ValueError("generic_paper_id_must_be_stable_non_path_token")
    if len(clean_title) > 500 or any(ord(char) < 32 for char in clean_title):
        raise ValueError("generic_title_contains_forbidden_control_or_length")
    reserved_identity = f"{clean_paper_id} {clean_title}"
    if any(re.search(pattern, reserved_identity, flags=re.IGNORECASE) for pattern in GENERIC_BGS_DERIVED_PATTERNS):
        raise ValueError("generic_identity_must_not_select_bgs")
    return clean_paper_id, clean_title


def _read_json_object(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"profile_identity_file_unreadable:{path.name}") from exc
    if not isinstance(payload, dict):
        raise ValueError(f"profile_identity_file_must_be_object:{path.name}")
    return payload
