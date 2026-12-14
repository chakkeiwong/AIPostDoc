from __future__ import annotations

"""Generate source-derived scientific questions from paper and code graphs."""

from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
from typing import Any, Mapping, Sequence

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.mathdev_sidecar import validate_mathdev_sidecar
from aipostdoc.audit.scientific_graphs import CODE_GRAPH_SCHEMA, PAPER_GRAPH_SCHEMA
from aipostdoc.audit.source_graph import build_normalized_source_graph
from aipostdoc.audit.scientific_scoring import normalize_scientific_text
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


OBLIGATION_SCHEMA = "audit_evidence_obligation_ledger.v1"
HYPOTHESIS_SCHEMA = "audit_discrepancy_hypothesis.v1"

_OBLIGATION_SPECS = (
    {
        "kind": "parameter_and_default_alignment",
        "paper_types": {"parameter_or_default", "experiment"},
        "code_types": {"parameter_or_default"},
        "role": "promotion_veto",
        "question": "Do paper values and executable defaults describe the same experiment object?",
        "diagnostic": "Bind each paper parameter/default to code literals and invocation overrides, then compare values and scope.",
        "failure_mode": "A successful run can execute a different parameterization or protocol.",
    },
    {
        "kind": "timing_index_and_state_alignment",
        "paper_types": {"algorithm_step"},
        "code_types": {"initialization", "state_update", "control_flow"},
        "role": "promotion_veto",
        "question": "Does code initialization and update order implement the paper timing and state-transition sequence?",
        "diagnostic": "Construct a line-by-line timing map and, only if needed, a smallest first-step state trace.",
        "failure_mode": "Indexing, first-observation handling, or state transport can change the computed algorithm.",
    },
    {
        "kind": "objective_derivative_alignment",
        "paper_types": {"claimed_target", "computed_object"},
        "code_types": {"computed_object", "derivative"},
        "role": "promotion_veto",
        "question": "Does the implementation compute the claimed objective and its stated derivative rather than a modified quantity?",
        "diagnostic": "Map objective terms and derivative operations; use symbolic or finite-difference checks only after source alignment.",
        "failure_mode": "Omitted terms, clipping, partial derivatives, or aggregation changes can alter the claimed target.",
    },
    {
        "kind": "output_assembly_alignment",
        "paper_types": {"reported_result"},
        "code_types": {"artifact_write", "computed_object", "entrypoint"},
        "role": "promotion_veto",
        "question": "Does the package assemble the exact reported table, figure, statistic, or appendix object?",
        "diagnostic": "Trace reported components through aggregation and artifact writes to the final reader-facing object.",
        "failure_mode": "A script can emit components without constructing the published estimand.",
    },
    {
        "kind": "experiment_protocol_and_provenance",
        "paper_types": {"experiment"},
        "code_types": {"entrypoint", "parameter_or_default", "data_read", "artifact_write"},
        "role": "continuation_veto",
        "question": "Are data, seeds, budgets, invocation settings, and outputs bound to the reported experiment?",
        "diagnostic": "Create a protocol manifest mapping paper settings to entrypoint arguments, inputs, seeds, and output artifacts.",
        "failure_mode": "Reported results can be irreproducible or attached to the wrong run.",
    },
    {
        "kind": "theorem_and_variant_scope",
        "paper_types": {"theorem_scope", "assumption"},
        "code_types": {"file_role", "symbol", "entrypoint", "state_update"},
        "role": "promotion_veto",
        "question": "Do theorem assumptions and proof scope cover the implemented and empirically reported variants?",
        "diagnostic": "Map every material implementation variant to theorem assumptions or mark it outside the proved scope.",
        "failure_mode": "A narrow result can be presented as support for an unproved implementation family.",
    },
    {
        "kind": "baseline_budget_and_uncertainty",
        "paper_types": {"comparison", "uncertainty"},
        "code_types": {"parameter_or_default", "computed_object", "artifact_write"},
        "role": "promotion_veto",
        "question": "Are comparator budgets, estimands, replications, and uncertainty sufficient for the stated ranking?",
        "diagnostic": "Bind each comparison arm to budgets, seeds, estimands, aggregation, and uncertainty evidence.",
        "failure_mode": "Descriptive or unequal-budget results can be overinterpreted as superiority.",
    },
    {
        "kind": "test_and_failure_path_coverage",
        "paper_types": {"claimed_target", "algorithm_step", "experiment"},
        "code_types": {"test", "control_flow", "entrypoint"},
        "role": "repair_trigger",
        "question": "Do tests and failure paths exercise the scientific mechanism and its invalid-input boundaries?",
        "diagnostic": "Map target mechanisms to positive, negative, and failure-reporting tests without executing unrelated suites.",
        "failure_mode": "Passing utility tests can leave paper-facing paths and scientific invariants unchecked.",
    },
)

_CODE_ONLY_OBLIGATION_SPEC = {
    "kind": "code_only_artifact_protocol_package_risk",
    "code_types": {
        "artifact_write",
        "data_read",
        "entrypoint",
        "parameter_or_default",
        "computed_object",
        "derivative",
        "control_flow",
        "test",
    },
    "role": "continuation_veto",
    "question": "Does this code-only package surface have a source-bound protocol, artifact, or failure-path obligation that remains unchecked?",
    "diagnostic": "Bind the code node to an explicit paper target or record the missing source/protocol mapping before interpreting outputs.",
    "failure_mode": "A package can run or write artifacts while omitting the reported protocol, object assembly, or failure boundary.",
}

_STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "each", "for",
    "from", "in", "is", "it", "of", "on", "or", "our", "the", "their", "this",
    "to", "under", "using", "we", "with",
}
_REVIEW_QUEUE_LIMIT = 12
_RELATION_CONTEXT_LIMIT = 24
_MATHDEV_KIND_MAP = {
    "batch_reduction_termination_question": "timing_index_and_state_alignment",
    "loop_variable_state_source_question": "timing_index_and_state_alignment",
    "custom_gradient_clipping_question": "objective_derivative_alignment",
    "output_directory_precondition_question": "output_assembly_alignment",
    "shape_policy_question": "test_and_failure_path_coverage",
}
_SPEC_BY_KIND = {str(row["kind"]): row for row in _OBLIGATION_SPECS}
_RELATION_SYNTHESIS_SCHEMA = "audit_consequence_relation_synthesis.v1"
_CONSEQUENCE_LABELS = {
    "parameter_and_default_alignment": ("parameterization", "state or computed quantity"),
    "timing_index_and_state_alignment": ("algorithm timing", "state transition or termination"),
    "objective_derivative_alignment": ("claimed objective", "computed quantity or derivative"),
    "output_assembly_alignment": ("reported object", "assembled artifact or statistic"),
    "experiment_protocol_and_provenance": ("reported experiment", "protocol, input, or output binding"),
    "theorem_and_variant_scope": ("theorem or assumption scope", "variant coverage"),
    "baseline_budget_and_uncertainty": ("comparison", "ranking or uncertainty interpretation"),
    "test_and_failure_path_coverage": ("tested mechanism", "failure path or reported coverage"),
    "code_only_artifact_protocol_package_risk": ("paper-facing target", "package behavior or artifact"),
}


def generate_evidence_obligations(
    *,
    paper_graph_path: Path,
    code_graph_path: Path,
    mathdev_sidecar_path: Path | None = None,
    output_path: Path | None = None,
) -> dict[str, Any]:
    paper_path = paper_graph_path.expanduser().resolve(strict=True)
    code_path = code_graph_path.expanduser().resolve(strict=True)
    paper = _read_graph(paper_path, PAPER_GRAPH_SCHEMA)
    code = _read_graph(code_path, CODE_GRAPH_SCHEMA)
    if paper.get("corpus_inventory_sha256") != code.get("corpus_inventory_sha256"):
        raise AuditContractError("obligation_graph_corpus_binding_mismatch")

    code_by_type: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for node in code["nodes"]:
        code_by_type[str(node["candidate_type"])].append(node)
    relations_by_node: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for relation in code["relations"]:
        for field in ("source_node_id", "target_node_id"):
            node_id = relation.get(field)
            if isinstance(node_id, str):
                relations_by_node[node_id].append(relation)
    paper_relations_by_node: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for relation in paper.get("relations", []):
        for field in ("source_node_id", "target_node_id"):
            node_id = relation.get(field)
            if isinstance(node_id, str):
                paper_relations_by_node[node_id].append(relation)
    obligations: list[dict[str, Any]] = []
    aligned_code_node_ids: set[str] = set()
    for paper_node in paper["nodes"]:
        paper_types = set(paper_node["candidate_types"])
        for spec in _OBLIGATION_SPECS:
            matched_types = sorted(paper_types & spec["paper_types"])
            if not matched_types:
                continue
            code_candidates: list[Mapping[str, Any]] = []
            for code_type in spec["code_types"]:
                code_candidates.extend(code_by_type.get(code_type, []))
            ranked = _rank_code_candidates(
                paper_node, code_candidates, relations_by_node
            )[:5]
            aligned_code_node_ids.update(str(row["node_id"]) for row in ranked)
            numeric = _numeric_comparison(paper_node, ranked)
            compatible_candidate_count = sum(
                len(code_by_type.get(str(code_type), []))
                for code_type in spec["code_types"]
            )
            status = (
                "candidate_literal_mismatch_requires_adjudication"
                if numeric["conflicting_literal_pairs"]
                else "candidate_alignment_requires_adjudication"
                if ranked
                else "candidate_mapping_absent_requires_adjudication"
                if compatible_candidate_count
                else "missing_code_candidate_requires_adjudication"
            )
            obligation_id = _id("obligation", spec["kind"], paper_node["node_id"])
            evidence_refs = [paper_node["node_id"], *[row["node_id"] for row in ranked]]
            relation_context = _relation_context(ranked)
            absence_evidence = _absence_evidence(
                spec=spec,
                code_by_type=code_by_type,
                code_graph_sha256=sha256_file(code_path),
                corpus_inventory_sha256=str(code["corpus_inventory_sha256"]),
                ranked=ranked,
            )
            relation_synthesis = _relation_synthesis(
                paper_node=paper_node,
                paper_relations=paper_relations_by_node.get(
                    str(paper_node["node_id"]), []
                ),
                ranked=ranked,
                absence=absence_evidence,
                kind=str(spec["kind"]),
            )
            obligation = {
                    "obligation_id": obligation_id,
                    "kind": spec["kind"],
                    "status": status,
                    "authority": "unadjudicated_question",
                    "paper_node_id": paper_node["node_id"],
                    "paper_candidate_types": matched_types,
                    "paper_source_anchor": paper_node["source_anchor"],
                    "paper_excerpt": paper_node["excerpt"],
                    "code_candidates": [
                        _obligation_code_candidate(row)
                        for row in ranked
                    ],
                    "relation_context": relation_context,
                    "relation_inventory": _relation_inventory(
                        ranked, relation_context
                    ),
                    "absence_evidence": absence_evidence,
                    "relation_synthesis": relation_synthesis,
                    "missing_operation_questions": _missing_operation_questions(
                        paper_node=paper_node,
                        spec=spec,
                        absence=absence_evidence,
                    ),
                    "consequence_question": _consequence_question(
                        kind=str(spec["kind"]),
                        relation_synthesis=relation_synthesis,
                        absence=absence_evidence,
                    ),
                    "numeric_comparison": numeric,
                    "question": spec["question"],
                    "expected_failure_mode": spec["failure_mode"],
                    "diagnostic_role": spec["role"],
                    "smallest_discriminating_check": spec["diagnostic"],
                    "repair_trigger": "source mapping is missing, contradictory, or insufficient to answer the question",
                    "falsifier": "A complete source-bound alignment or valid diagnostic demonstrates the same target, protocol, and consequence.",
                    "evidence_refs": evidence_refs,
                    "code_only": False,
                    "nonclaim_boundary": "This obligation is a question, not a finding, paper error, runtime result, or severity assessment.",
                }
            obligation["alignment_context"], obligation["alignment_fingerprint"] = _alignment_context(
                obligation
            )
            obligation["priority_score"], obligation["priority_reasons"] = _priority(obligation)
            obligations.append(obligation)
    for node in sorted(code["nodes"], key=lambda row: row["node_id"]):
        if (
            node["candidate_type"] not in _CODE_ONLY_OBLIGATION_SPEC["code_types"]
            or node["node_id"] in aligned_code_node_ids
        ):
            continue
        obligation = _code_only_obligation(
            node,
            relations=relations_by_node.get(str(node["node_id"]), []),
            code_graph_sha256=sha256_file(code_path),
            corpus_inventory_sha256=str(code["corpus_inventory_sha256"]),
        )
        obligation["alignment_context"], obligation["alignment_fingerprint"] = _alignment_context(
            obligation
        )
        obligation["priority_score"], obligation["priority_reasons"] = _priority(obligation)
        obligations.append(obligation)
    sidecar_binding = None
    if mathdev_sidecar_path is not None:
        sidecar_path = mathdev_sidecar_path.expanduser().resolve(strict=True)
        sidecar = _read_sidecar(sidecar_path, paper["corpus_inventory_sha256"])
        sidecar_binding = {
            "sha256": sha256_file(sidecar_path),
            "schema_version": sidecar["schema_version"],
            "corpus_inventory_sha256": sidecar["corpus_inventory_sha256"],
            "dependency": sidecar["dependency"],
            "nomination_count": sidecar["nomination_count"],
            "nomination_ids_sha256": hashlib.sha256(
                canonical_json_bytes(
                    sorted(row["nomination_id"] for row in sidecar["nominations"])
                )
            ).hexdigest(),
        }
        grouped_nominations = _group_mathdev_nominations(sidecar["nominations"])
        sidecar_binding["obligation_group_count"] = len(grouped_nominations)
        sidecar_binding["grouping_rule"] = "original_kind_and_source_file"
        for group in grouped_nominations:
            obligation = _mathdev_obligation(group)
            obligation["alignment_context"], obligation["alignment_fingerprint"] = (
                _alignment_context(obligation)
            )
            obligation["priority_score"], obligation["priority_reasons"] = _priority(
                obligation
            )
            obligations.append(obligation)
    obligations.sort(key=lambda row: row["obligation_id"])
    hypotheses = [_hypothesis(row) for row in obligations]
    review_queues = _review_queues(obligations)
    ledger = {
        "schema_version": OBLIGATION_SCHEMA,
        "paper_graph_sha256": sha256_file(paper_path),
        "code_graph_sha256": sha256_file(code_path),
        "corpus_inventory_sha256": paper["corpus_inventory_sha256"],
        "obligation_count": len(obligations),
        "hypothesis_count": len(hypotheses),
        "obligations": obligations,
        "hypotheses": hypotheses,
        "review_queue_limit_per_kind": _REVIEW_QUEUE_LIMIT,
        "review_queues": review_queues,
        "diagnostic_role_counts": dict(sorted(_counts(obligations, "diagnostic_role").items())),
        "kind_counts": dict(sorted(_counts(obligations, "kind").items())),
        "nonclaims": [
            "obligation_is_not_a_finding",
            "candidate_literal_mismatch_is_not_proof_of_wrongness",
            "lexical_alignment_is_not_scientific_equivalence",
            "obligation_counts_are_not_recall_evidence",
        ],
    }
    if sidecar_binding is not None:
        ledger["mathdev_sidecar"] = sidecar_binding
        ledger["nonclaims"].append("mathdev_sidecar_nomination_is_not_a_finding")
    validation = validate_evidence_obligations(ledger)
    if not validation["accepted"]:
        raise AuditContractError("obligation_post_build_invalid:" + ",".join(validation["errors"]))
    return _persist(ledger, output_path)


def validate_evidence_obligations(value: Mapping[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    if value.get("schema_version") != OBLIGATION_SCHEMA:
        errors.append("obligation_bad_schema")
    obligations = value.get("obligations")
    hypotheses = value.get("hypotheses")
    review_queues = value.get("review_queues")
    if not isinstance(obligations, list):
        errors.append("obligation_rows_not_list")
        obligations = []
    if not isinstance(hypotheses, list):
        errors.append("hypothesis_rows_not_list")
        hypotheses = []
    if not isinstance(review_queues, list):
        errors.append("obligation_review_queues_not_list")
        review_queues = []
    ids: list[str] = []
    allowed_roles = {"promotion_criterion", "promotion_veto", "continuation_veto", "repair_trigger", "explanatory_only"}
    for index, row in enumerate(obligations):
        if not isinstance(row, Mapping):
            errors.append(f"obligation_row_not_object:{index}")
            continue
        obligation_id = row.get("obligation_id")
        if not isinstance(obligation_id, str):
            errors.append(f"obligation_id_invalid:{index}")
        else:
            ids.append(obligation_id)
        if row.get("authority") != "unadjudicated_question":
            errors.append(f"obligation_authority_overclaim:{index}")
        if row.get("diagnostic_role") not in allowed_roles:
            errors.append(f"obligation_diagnostic_role_invalid:{index}")
        if not isinstance(row.get("question"), str) or not row["question"].strip():
            errors.append(f"obligation_question_missing:{index}")
        if "not a finding" not in str(row.get("nonclaim_boundary", "")):
            errors.append(f"obligation_nonclaim_missing:{index}")
        context = row.get("alignment_context")
        fingerprint = row.get("alignment_fingerprint")
        if not isinstance(context, Mapping) or not isinstance(fingerprint, str):
            errors.append(f"obligation_alignment_context_missing:{index}")
        elif fingerprint != hashlib.sha256(canonical_json_bytes(context)).hexdigest():
            errors.append(f"obligation_alignment_fingerprint_mismatch:{index}")
        if "severity" in row or "verdict" in row:
            errors.append(f"obligation_premature_finding_fields:{index}")
        if not isinstance(row.get("priority_score"), int):
            errors.append(f"obligation_priority_invalid:{index}")
        absence = row.get("absence_evidence")
        if not isinstance(absence, Mapping):
            errors.append(f"obligation_absence_evidence_missing:{index}")
        else:
            allowed_absence_statuses = {
                "compatible_source_candidates_mapped",
                "compatible_source_candidates_present_but_unaligned",
                "compatible_operation_or_artifact_absent_from_bound_graph",
                "paper_target_mapping_absent_from_bound_graph",
                "not_applicable_mathdev_nomination",
            }
            if absence.get("status") not in allowed_absence_statuses:
                errors.append(f"obligation_absence_status_invalid:{index}")
            if absence.get("scope") != "bound_graph_only":
                errors.append(f"obligation_absence_scope_overclaim:{index}")
            searched = absence.get("searched_candidate_types")
            counts = absence.get("available_candidate_count_by_type")
            if (
                not isinstance(searched, list)
                or not all(isinstance(item, str) and item for item in searched)
                or not isinstance(counts, Mapping)
                or sorted(counts) != sorted(searched)
                or not all(isinstance(value, int) and value >= 0 for value in counts.values())
            ):
                errors.append(f"obligation_absence_inventory_invalid:{index}")
            if absence.get("status") == "compatible_operation_or_artifact_absent_from_bound_graph" and any(
                counts.values() if isinstance(counts, Mapping) else []
            ):
                errors.append(f"obligation_absence_claim_contradicted:{index}")
            absent_types = absence.get("absent_candidate_types")
            expected_absent_types = sorted(
                str(candidate_type)
                for candidate_type, count in (counts.items() if isinstance(counts, Mapping) else [])
                if count == 0
            )
            if absent_types != expected_absent_types:
                errors.append(f"obligation_absence_missing_type_inventory_invalid:{index}")
        if not isinstance(row.get("relation_context"), list):
            errors.append(f"obligation_relation_context_invalid:{index}")
        synthesis = row.get("relation_synthesis")
        if not isinstance(synthesis, Mapping):
            errors.append(f"obligation_relation_synthesis_missing:{index}")
        else:
            if synthesis.get("schema_version") != _RELATION_SYNTHESIS_SCHEMA:
                errors.append(f"obligation_relation_synthesis_schema_invalid:{index}")
            steps = synthesis.get("steps")
            if (
                not isinstance(steps, list)
                or synthesis.get("step_count") != len(steps)
                or not steps
            ):
                errors.append(f"obligation_relation_synthesis_steps_invalid:{index}")
            elif not all(
                isinstance(step, Mapping)
                and isinstance(step.get("step_type"), str)
                and isinstance(step.get("authority"), str)
                for step in steps
            ):
                errors.append(f"obligation_relation_synthesis_step_invalid:{index}")
            if not isinstance(synthesis.get("nonclaims"), list) or not synthesis.get("nonclaims"):
                errors.append(f"obligation_relation_synthesis_nonclaim_missing:{index}")
        missing_questions = row.get("missing_operation_questions")
        if not isinstance(missing_questions, list):
            errors.append(f"obligation_missing_operation_questions_invalid:{index}")
        elif any(
            not isinstance(question, Mapping)
            or question.get("status") != "question_only_bound_graph_absence"
            or question.get("question_type") != "missing_compatible_operation_class"
            for question in missing_questions
        ):
            errors.append(f"obligation_missing_operation_question_invalid:{index}")
        inventory = row.get("relation_inventory")
        if not isinstance(inventory, Mapping):
            errors.append(f"obligation_relation_inventory_invalid:{index}")
        else:
            total_relations = inventory.get("total_relation_count")
            selected_relations = inventory.get("selected_relation_count")
            relation_context = row.get("relation_context", [])
            if (
                not isinstance(total_relations, int)
                or not isinstance(selected_relations, int)
                or total_relations < selected_relations
                or selected_relations != len(relation_context)
                or selected_relations > _RELATION_CONTEXT_LIMIT
            ):
                errors.append(f"obligation_relation_inventory_count_invalid:{index}")
        if not isinstance(row.get("consequence_question"), str) or not row[
            "consequence_question"
        ].strip():
            errors.append(f"obligation_consequence_question_missing:{index}")
    if len(ids) != len(set(ids)):
        errors.append("obligation_ids_not_unique")
    if value.get("obligation_count") != len(obligations):
        errors.append("obligation_count_mismatch")
    if value.get("hypothesis_count") != len(hypotheses):
        errors.append("hypothesis_count_mismatch")
    obligation_ids = set(ids)
    hypothesis_ids: set[str] = set()
    for index, row in enumerate(hypotheses):
        if not isinstance(row, Mapping) or row.get("schema_version") != HYPOTHESIS_SCHEMA:
            errors.append(f"hypothesis_invalid:{index}")
            continue
        hypothesis_ids.add(str(row.get("hypothesis_id")))
        if row.get("obligation_id") not in obligation_ids:
            errors.append(f"hypothesis_obligation_dangling:{index}")
        if row.get("status") != "unadjudicated":
            errors.append(f"hypothesis_status_overclaim:{index}")
    if len(hypothesis_ids) != len(hypotheses):
        errors.append("hypothesis_ids_not_unique")
    queued_ids: set[str] = set()
    for index, queue in enumerate(review_queues):
        if not isinstance(queue, Mapping):
            errors.append(f"obligation_review_queue_not_object:{index}")
            continue
        selected = queue.get("selected_obligation_ids")
        deferred = queue.get("deferred_obligation_ids")
        if not isinstance(selected, list) or not isinstance(deferred, list):
            errors.append(f"obligation_review_queue_partition_invalid:{index}")
            continue
        if set(selected) & set(deferred):
            errors.append(f"obligation_review_queue_partition_overlap:{index}")
        required_categories = queue.get("required_coverage_categories")
        selected_categories = queue.get("selected_coverage_categories")
        if not isinstance(required_categories, list) or not isinstance(selected_categories, list):
            errors.append(f"obligation_review_queue_coverage_missing:{index}")
        elif not set(required_categories) <= set(selected_categories):
            errors.append(f"obligation_review_queue_coverage_incomplete:{index}")
        queued_ids.update(selected)
        queued_ids.update(deferred)
    if queued_ids != obligation_ids:
        errors.append("obligation_review_queue_partition_incomplete")
    if "obligation_is_not_a_finding" not in value.get("nonclaims", []):
        errors.append("obligation_ledger_nonclaim_missing")
    sidecar = value.get("mathdev_sidecar")
    sidecar_rows = [
        row
        for row in obligations
        if isinstance(row, Mapping) and row.get("candidate_source") == "mathdev_sidecar"
    ]
    if sidecar is not None:
        if not isinstance(sidecar, Mapping) or not _sha256(sidecar.get("sha256")):
            errors.append("obligation_mathdev_sidecar_binding_invalid")
        if "mathdev_sidecar_nomination_is_not_a_finding" not in value.get("nonclaims", []):
            errors.append("obligation_mathdev_sidecar_nonclaim_missing")
        if not sidecar_rows or sidecar.get("obligation_group_count") != len(sidecar_rows):
            errors.append("obligation_mathdev_sidecar_count_mismatch")
    elif sidecar_rows:
        errors.append("obligation_mathdev_sidecar_binding_missing")
    observed_nomination_ids: list[str] = []
    for index, row in enumerate(sidecar_rows):
        provenance = row.get("candidate_provenance")
        if not isinstance(provenance, Mapping):
            errors.append(f"obligation_mathdev_provenance_missing:{index}")
            continue
        original_kind = provenance.get("original_kind")
        if original_kind not in _MATHDEV_KIND_MAP:
            errors.append(f"obligation_mathdev_kind_invalid:{index}")
        if _MATHDEV_KIND_MAP.get(str(original_kind)) != row.get("kind"):
            errors.append(f"obligation_mathdev_kind_translation_invalid:{index}")
        if provenance.get("grouping_rule") != "original_kind_and_source_file":
            errors.append(f"obligation_mathdev_grouping_rule_invalid:{index}")
        source_file = provenance.get("source_file")
        members = provenance.get("members")
        if not isinstance(source_file, str) or not source_file or not isinstance(members, list) or not members:
            errors.append(f"obligation_mathdev_group_invalid:{index}")
            continue
        if provenance.get("member_count") != len(members):
            errors.append(f"obligation_mathdev_group_count_invalid:{index}")
        expected_group_sha256 = hashlib.sha256(canonical_json_bytes(members)).hexdigest()
        if provenance.get("group_sha256") != expected_group_sha256:
            errors.append(f"obligation_mathdev_group_hash_invalid:{index}")
        if row.get("obligation_id") != _id(
            "obligation", str(row.get("kind")), expected_group_sha256
        ):
            errors.append(f"obligation_mathdev_group_id_invalid:{index}")
        member_ids: list[str] = []
        for member_index, member in enumerate(members):
            if not isinstance(member, Mapping):
                errors.append(f"obligation_mathdev_member_invalid:{index}:{member_index}")
                continue
            nomination_id = member.get("nomination_id")
            if not isinstance(nomination_id, str) or not nomination_id:
                errors.append(f"obligation_mathdev_member_id_invalid:{index}:{member_index}")
            else:
                member_ids.append(nomination_id)
                observed_nomination_ids.append(nomination_id)
            if member.get("kind") != original_kind:
                errors.append(f"obligation_mathdev_member_kind_invalid:{index}:{member_index}")
            anchors = member.get("source_anchors")
            if not isinstance(anchors, list) or not anchors or any(
                _anchor_path(anchor) != source_file for anchor in anchors
            ):
                errors.append(f"obligation_mathdev_member_file_invalid:{index}:{member_index}")
        if len(member_ids) != len(set(member_ids)):
            errors.append(f"obligation_mathdev_member_ids_not_unique:{index}")
    if sidecar is not None:
        if len(observed_nomination_ids) != len(set(observed_nomination_ids)):
            errors.append("obligation_mathdev_nomination_ids_not_unique")
        if sidecar.get("nomination_count") != len(observed_nomination_ids):
            errors.append("obligation_mathdev_nomination_count_not_conserved")
        observed_ids_sha256 = hashlib.sha256(
            canonical_json_bytes(sorted(observed_nomination_ids))
        ).hexdigest()
        if sidecar.get("nomination_ids_sha256") != observed_ids_sha256:
            errors.append("obligation_mathdev_nomination_identity_not_conserved")
    return {
        "schema_version": "audit_evidence_obligation_validation.v1",
        "accepted": not errors,
        "obligation_count": len(obligations),
        "hypothesis_count": len(hypotheses),
        "errors": sorted(set(errors)),
    }


def _rank_code_candidates(
    paper_node: Mapping[str, Any],
    candidates: Sequence[Mapping[str, Any]],
    relations_by_node: Mapping[str, Sequence[Mapping[str, Any]]],
) -> list[dict[str, Any]]:
    paper_terms = _terms(str(paper_node["excerpt"]))
    ranked: list[dict[str, Any]] = []
    for node in candidates:
        candidate_text = " ".join(
            [str(node.get("name", "")), str(node.get("source_path", "")), json.dumps(node.get("attributes", {}), sort_keys=True)]
        )
        overlap = sorted(paper_terms & _terms(candidate_text))
        if not overlap:
            continue
        ranked.append(
            {
                **node,
                "lexical_overlap": overlap,
                "relations": sorted(
                    (
                        _relation_projection(row)
                        for row in relations_by_node.get(str(node["node_id"]), [])
                    ),
                    key=lambda row: row["relation_id"],
                ),
            }
        )
    return sorted(ranked, key=lambda row: (-len(row["lexical_overlap"]), row["node_id"]))


def _code_only_obligation(
    node: Mapping[str, Any],
    *,
    relations: Sequence[Mapping[str, Any]],
    code_graph_sha256: str,
    corpus_inventory_sha256: str,
) -> dict[str, Any]:
    all_relations = sorted(
        (_relation_projection(row) for row in relations),
        key=lambda row: row["relation_id"],
    )
    projected_relations = _select_relation_rows(all_relations)
    absence_evidence = {
        "status": "paper_target_mapping_absent_from_bound_graph",
        "searched_candidate_types": [str(node["candidate_type"])],
        "available_candidate_count_by_type": {
            str(node["candidate_type"]): 1
        },
        "absent_candidate_types": [],
        "matched_candidate_count": 0,
        "code_graph_sha256": code_graph_sha256,
        "corpus_inventory_sha256": corpus_inventory_sha256,
        "scope": "bound_graph_only",
    }
    synthesis_node = {**dict(node), "relations": all_relations}
    synthesis = _relation_synthesis(
        paper_node={
            "source_anchor": node["source_anchor"],
            "candidate_types": [],
        },
        paper_relations=[],
        ranked=[synthesis_node],
        absence=absence_evidence,
        kind=str(_CODE_ONLY_OBLIGATION_SPEC["kind"]),
    )
    return {
        "obligation_id": _id(
            "obligation", _CODE_ONLY_OBLIGATION_SPEC["kind"], str(node["node_id"])
        ),
        "kind": _CODE_ONLY_OBLIGATION_SPEC["kind"],
        "status": "code_only_candidate_requires_source_mapping",
        "authority": "unadjudicated_question",
        "paper_node_id": None,
        "paper_candidate_types": [],
        "paper_source_anchor": node["source_anchor"],
        "paper_excerpt": "No paper node was lexically aligned to this code candidate.",
        "code_candidates": [
            {
                "node_id": node["node_id"],
                "candidate_type": node["candidate_type"],
                "source_anchor": node["source_anchor"],
                "name": node["name"],
                "attributes": node["attributes"],
                "lexical_overlap": [],
                "relations": projected_relations,
            }
        ],
        "relation_context": projected_relations,
        "relation_inventory": {
            "total_relation_count": len(all_relations),
            "selected_relation_count": len(projected_relations),
            "relation_type_counts": dict(
                sorted(_counts(all_relations, "relation_type").items())
            ),
            "selection_rule": (
                "one_per_relation_type_then_relation_id_up_to_"
                f"{_RELATION_CONTEXT_LIMIT}"
            ),
        },
        "absence_evidence": absence_evidence,
        "relation_synthesis": synthesis,
        "missing_operation_questions": [],
        "consequence_question": _consequence_question(
            kind=str(_CODE_ONLY_OBLIGATION_SPEC["kind"]),
            relation_synthesis=synthesis,
            absence=absence_evidence,
        ),
        "numeric_comparison": {
            "paper_literals": [],
            "code_literals": [],
            "shared_literals": [],
            "conflicting_literal_pairs": [],
            "status": "code_only_requires_source_mapping",
        },
        "question": _CODE_ONLY_OBLIGATION_SPEC["question"],
        "expected_failure_mode": _CODE_ONLY_OBLIGATION_SPEC["failure_mode"],
        "diagnostic_role": _CODE_ONLY_OBLIGATION_SPEC["role"],
        "smallest_discriminating_check": _CODE_ONLY_OBLIGATION_SPEC["diagnostic"],
        "repair_trigger": "A code-only scientific-risk surface lacks a paper-bound target, protocol, or failure-path disposition.",
        "falsifier": "A source-bound mapping or explicit no-relevance certificate explains why this code surface cannot affect the target.",
        "evidence_refs": [node["node_id"]],
        "code_only": True,
        "nonclaim_boundary": "This code-only obligation is a question, not a finding, proof of a defect, runtime result, or absent source evidence.",
    }


def _obligation_code_candidate(node: Mapping[str, Any]) -> dict[str, Any]:
    all_relations = [dict(row) for row in node.get("relations", [])]
    selected_relations = _select_relation_rows(all_relations)
    return {
        "node_id": node["node_id"],
        "candidate_type": node["candidate_type"],
        "source_anchor": node["source_anchor"],
        "name": node["name"],
        "attributes": node["attributes"],
        "lexical_overlap": node["lexical_overlap"],
        "relations": selected_relations,
        "relation_inventory": {
            "total_relation_count": len(all_relations),
            "selected_relation_count": len(selected_relations),
            "relation_type_counts": dict(
                sorted(_counts(all_relations, "relation_type").items())
            ),
            "selection_rule": (
                "one_per_relation_type_then_relation_id_up_to_"
                f"{_RELATION_CONTEXT_LIMIT}"
            ),
        },
    }


def _relation_projection(relation: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "relation_id": str(relation["relation_id"]),
        "relation_type": str(relation["relation_type"]),
        "source_node_id": relation.get("source_node_id"),
        "target_node_id": relation.get("target_node_id"),
        "source_candidate_type": relation.get("source_candidate_type"),
        "target_candidate_type": relation.get("target_candidate_type"),
        "source_name": relation.get("source_name"),
        "target_name": relation.get("target_name"),
        "source_path": str(relation["source_path"]),
        "source_anchor": relation.get("source_anchor"),
        "target_anchor": relation.get("target_anchor"),
        "line": relation.get("line"),
        "target_ref": relation.get("target_ref"),
        "review_status": str(relation["review_status"]),
        "runtime_status": str(relation["runtime_status"]),
    }


def _relation_context(ranked: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    unique: dict[str, dict[str, Any]] = {}
    for node in ranked:
        for relation in node.get("relations", []):
            unique[str(relation["relation_id"])] = dict(relation)
    return _select_relation_rows(list(unique.values()))


def _select_relation_rows(
    relations: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    unique = {str(row["relation_id"]): dict(row) for row in relations}
    by_type: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for relation in unique.values():
        by_type[str(relation["relation_type"])].append(relation)
    selected = [
        sorted(rows, key=lambda row: row["relation_id"])[0]
        for _, rows in sorted(by_type.items())
    ]
    selected_ids = {row["relation_id"] for row in selected}
    selected.extend(
        unique[relation_id]
        for relation_id in sorted(unique)
        if relation_id not in selected_ids
    )
    return selected[:_RELATION_CONTEXT_LIMIT]


def _relation_inventory(
    ranked: Sequence[Mapping[str, Any]], selected: Sequence[Mapping[str, Any]]
) -> dict[str, Any]:
    unique = {
        str(relation["relation_id"]): relation
        for node in ranked
        for relation in node.get("relations", [])
    }
    return {
        "total_relation_count": len(unique),
        "selected_relation_count": len(selected),
        "relation_type_counts": dict(
            sorted(_counts(list(unique.values()), "relation_type").items())
        ),
        "selection_rule": (
            "one_per_relation_type_then_relation_id_up_to_"
            f"{_RELATION_CONTEXT_LIMIT}"
        ),
    }


def _relation_synthesis(
    *,
    paper_node: Mapping[str, Any],
    paper_relations: Sequence[Mapping[str, Any]],
    ranked: Sequence[Mapping[str, Any]],
    absence: Mapping[str, Any],
    kind: str,
) -> dict[str, Any]:
    """Build a typed, source-bound chain without interpreting it as a finding."""

    target_label, consequence_label = _CONSEQUENCE_LABELS.get(
        kind, ("paper-facing target", "downstream quantity or artifact")
    )
    steps: list[dict[str, Any]] = [
        {
            "step_type": "paper_target",
            "label": target_label,
            "source_anchor": str(paper_node["source_anchor"]),
            "candidate_types": sorted(str(item) for item in paper_node["candidate_types"]),
            "authority": "candidate_unreviewed",
        }
    ]
    for relation in sorted(
        paper_relations, key=lambda row: str(row.get("relation_id", ""))
    )[:4]:
        steps.append(
            {
                "step_type": "paper_context_relation",
                "label": str(relation.get("relation_type", "context")),
                "source_anchor": relation.get("source_anchor"),
                "target_anchor": relation.get("target_anchor"),
                "relation_id": str(relation.get("relation_id")),
                "authority": "candidate_unreviewed",
            }
        )
    for node in ranked[:5]:
        node_type = str(node.get("candidate_type", "unknown"))
        steps.append(
            {
                "step_type": "code_operation",
                "label": node_type,
                "name": str(node.get("name", "")),
                "source_anchor": str(node.get("source_anchor", "")),
                "node_id": str(node.get("node_id", "")),
                "authority": "static_source_observation",
            }
        )
        for relation in _select_relation_rows(node.get("relations", []))[:4]:
            steps.append(
                {
                    "step_type": "code_relation",
                    "label": str(relation.get("relation_type", "relation")),
                    "source_anchor": relation.get("source_anchor"),
                    "target_anchor": relation.get("target_anchor"),
                    "relation_id": str(relation.get("relation_id")),
                    "source_node_id": relation.get("source_node_id"),
                    "target_node_id": relation.get("target_node_id"),
                    "source_name": relation.get("source_name"),
                    "target_name": relation.get("target_name"),
                    "target_ref": relation.get("target_ref"),
                    "possible_effect_question": _relation_effect_question(relation),
                    "authority": "static_source_observation",
                }
            )
    if not ranked:
        steps.append(
            {
                "step_type": "missing_operation",
                "label": "no compatible operation mapped in bound graph",
                "searched_candidate_types": list(absence.get("searched_candidate_types", [])),
                "source_anchor": str(paper_node["source_anchor"]),
                "authority": "bound_graph_inventory",
            }
        )
    steps.extend(
        [
            {
                "step_type": "derived_consequence",
                "label": consequence_label,
                "source_anchor": str(paper_node["source_anchor"]),
                "authority": "unadjudicated_question",
            },
            {
                "step_type": "review_falsifier",
                "label": "source-bound alignment or smallest discriminating check",
                "source_anchor": str(paper_node["source_anchor"]),
                "authority": "unadjudicated_question",
            },
        ]
    )
    return {
        "schema_version": _RELATION_SYNTHESIS_SCHEMA,
        "relation_status": "source_anchored_static_chain_requires_adjudication",
        "step_count": len(steps),
        "steps": steps,
        "nonclaims": [
            "relation_chain_is_not_semantic_equivalence",
            "derived_consequence_is_not_a_finding",
            "static_chain_is_not_runtime_evidence",
        ],
    }


def _missing_operation_questions(
    *,
    paper_node: Mapping[str, Any],
    spec: Mapping[str, Any],
    absence: Mapping[str, Any],
) -> list[dict[str, Any]]:
    counts = absence.get("available_candidate_count_by_type", {})
    if not isinstance(counts, Mapping):
        return []
    questions: list[dict[str, Any]] = []
    for candidate_type in sorted(str(item) for item in spec["code_types"]):
        count = int(counts.get(candidate_type, 0))
        if count:
            continue
        questions.append(
            {
                "question_type": "missing_compatible_operation_class",
                "candidate_type": candidate_type,
                "searched_count": 0,
                "paper_source_anchor": str(paper_node["source_anchor"]),
                "status": "question_only_bound_graph_absence",
                "question": (
                    f"Is a {candidate_type} operation required by the paper-facing "
                    "target but absent from the supplied bound code graph?"
                ),
                "nonclaim": "Absence is limited to the searched bound graph; it does not establish public or private nonexistence.",
            }
        )
    return questions


def _relation_effect_question(relation: Mapping[str, Any]) -> str:
    relation_type = str(relation.get("relation_type", "relation"))
    effects = {
        "assigns_from": "Would changing the source expression change the assigned state or computed object?",
        "condition_depends_on": "Would changing this dependency alter branch selection or loop termination?",
        "derives_from_call": "Would changing the invoked result alter the derived quantity?",
        "returns": "Would changing the source quantity alter the returned state or computed value?",
        "writes_artifact": "Would changing the source quantity alter the written artifact?",
        "reads_data": "Would changing the bound input alter the downstream computed object or artifact?",
        "invokes": "Can the invoked operation alter the owning state, quantity, or artifact?",
        "contains_operation": "Can the contained operation alter the owning function's return, state, or artifact?",
    }
    return effects.get(
        relation_type,
        "Can this static relation alter the paper-facing state, quantity, scope, or artifact?",
    )


def _mathdev_relation_synthesis(
    *, members: Sequence[Mapping[str, Any]], mapped_kind: str
) -> dict[str, Any]:
    steps: list[dict[str, Any]] = []
    for member in members:
        anchors = [str(anchor) for anchor in member["source_anchors"]]
        anchor = anchors[0]
        nomination_id = str(member["nomination_id"])
        steps.extend(
            [
                {
                    "step_type": "paper_target",
                    "label": str(member["claimed_target"]),
                    "source_anchor": anchor,
                    "nomination_id": nomination_id,
                    "authority": "unadjudicated_question",
                },
                {
                    "step_type": "observed_static_quantity",
                    "label": str(member["observed_static_quantity"]),
                    "source_anchor": anchor,
                    "nomination_id": nomination_id,
                    "source_excerpt": str(member["source_excerpt"]),
                    "authority": "static_source_observation",
                },
                {
                    "step_type": "derived_consequence",
                    "label": str(member["possible_consequence"]),
                    "source_anchor": anchor,
                    "nomination_id": nomination_id,
                    "authority": "unadjudicated_question",
                },
                {
                    "step_type": "review_falsifier",
                    "label": str(member["smallest_discriminating_check"]),
                    "source_anchor": anchor,
                    "nomination_id": nomination_id,
                    "authority": "unadjudicated_question",
                },
            ]
        )
    return {
        "schema_version": _RELATION_SYNTHESIS_SCHEMA,
        "relation_status": "source_anchored_static_chain_requires_adjudication",
        "relation_family": mapped_kind,
        "step_count": len(steps),
        "steps": steps,
        "nonclaims": [
            "relation_chain_is_not_semantic_equivalence",
            "derived_consequence_is_not_a_finding",
            "static_chain_is_not_runtime_evidence",
        ],
    }


def _consequence_question(
    *,
    kind: str,
    relation_synthesis: Mapping[str, Any] | None,
    absence: Mapping[str, Any],
) -> str:
    target_label, consequence_label = _CONSEQUENCE_LABELS.get(
        kind, ("paper-facing target", "downstream quantity or artifact")
    )
    if absence.get("status") == "compatible_operation_or_artifact_absent_from_bound_graph":
        return (
            f"The bound graph contains no compatible operation for the {target_label}. "
            f"Would that missing operation change the {consequence_label}, and what "
            "source-bound evidence would falsify the absence-based question?"
        )
    relation_count = int((relation_synthesis or {}).get("step_count", 0))
    consequences = [
        str(step.get("label"))
        for step in (relation_synthesis or {}).get("steps", [])
        if isinstance(step, Mapping)
        and step.get("step_type") == "derived_consequence"
        and isinstance(step.get("label"), str)
    ]
    consequence_prompt = (
        f"Review the nominated consequence: {'; '.join(consequences[:3])}. "
        if consequences
        else ""
    )
    return (
        f"Trace the {target_label} through the {relation_count}-step source relation "
        f"chain. {consequence_prompt}Does the mapped operation change the {consequence_label}, and what "
        "source-bound check would falsify that consequence?"
    )


def _absence_evidence(
    *,
    spec: Mapping[str, Any],
    code_by_type: Mapping[str, Sequence[Mapping[str, Any]]],
    code_graph_sha256: str,
    corpus_inventory_sha256: str,
    ranked: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    searched_types = sorted(str(item) for item in spec["code_types"])
    available = {
        candidate_type: len(code_by_type.get(candidate_type, []))
        for candidate_type in searched_types
    }
    if ranked:
        status = "compatible_source_candidates_mapped"
    elif any(available.values()):
        status = "compatible_source_candidates_present_but_unaligned"
    else:
        status = "compatible_operation_or_artifact_absent_from_bound_graph"
    return {
        "status": status,
        "searched_candidate_types": searched_types,
        "available_candidate_count_by_type": available,
        "absent_candidate_types": sorted(
            candidate_type for candidate_type, count in available.items() if count == 0
        ),
        "matched_candidate_count": len(ranked),
        "code_graph_sha256": code_graph_sha256,
        "corpus_inventory_sha256": corpus_inventory_sha256,
        "scope": "bound_graph_only",
    }


def _group_mathdev_nominations(
    nominations: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for nomination in nominations:
        anchors = [str(item) for item in nomination["source_anchors"]]
        source_files = {_anchor_path(anchor) for anchor in anchors}
        if len(source_files) != 1 or "" in source_files:
            raise AuditContractError("obligation_mathdev_nomination_cross_file")
        grouped[(str(nomination["kind"]), source_files.pop())].append(dict(nomination))
    return [
        {
            "original_kind": original_kind,
            "source_file": source_file,
            "members": sorted(rows, key=lambda row: str(row["nomination_id"])),
        }
        for (original_kind, source_file), rows in sorted(grouped.items())
    ]


def _mathdev_obligation(group: Mapping[str, Any]) -> dict[str, Any]:
    original_kind = str(group["original_kind"])
    mapped_kind = _MATHDEV_KIND_MAP.get(original_kind)
    if mapped_kind is None:
        raise AuditContractError(f"obligation_mathdev_kind_unowned:{original_kind}")
    spec = _SPEC_BY_KIND[mapped_kind]
    source_file = str(group["source_file"])
    members = [dict(item) for item in group["members"]]
    group_sha256 = hashlib.sha256(canonical_json_bytes(members)).hexdigest()
    anchors = sorted(
        {str(anchor) for member in members for anchor in member["source_anchors"]}
    )
    code_candidates = [
        {
            "node_id": _id("mathdev-source", member["nomination_id"], anchor),
            "candidate_type": "static_diagnostic",
            "source_anchor": anchor,
            "name": original_kind,
            "attributes": {
                "mathdev_nomination_id": member["nomination_id"],
                "runtime_status": member["runtime_status"],
            },
            "lexical_overlap": sorted(
                normalize_scientific_text(str(item))
                for item in member["concept_ids"]
            ),
        }
        for member in members
        for anchor in member["source_anchors"]
    ]
    member_count = len(members)
    absence_evidence = {
        "status": "not_applicable_mathdev_nomination",
        "searched_candidate_types": ["static_diagnostic"],
        "available_candidate_count_by_type": {"static_diagnostic": len(code_candidates)},
        "absent_candidate_types": [],
        "matched_candidate_count": len(code_candidates),
        "code_graph_sha256": None,
        "corpus_inventory_sha256": None,
        "scope": "bound_graph_only",
    }
    synthesis = _mathdev_relation_synthesis(
        members=members,
        mapped_kind=mapped_kind,
    )
    return {
        "obligation_id": _id("obligation", mapped_kind, group_sha256),
        "kind": mapped_kind,
        "status": "mathdev_static_nomination_requires_adjudication",
        "authority": "unadjudicated_question",
        "paper_node_id": None,
        "paper_candidate_types": ["mathdev_sidecar_nomination"],
        "paper_source_anchor": anchors[0],
        "paper_excerpt": "\n".join(
            f"[{member['nomination_id']}] {member['source_excerpt']}" for member in members
        ),
        "code_candidates": code_candidates,
        "relation_context": [],
        "relation_inventory": {
            "total_relation_count": 0,
            "selected_relation_count": 0,
            "relation_type_counts": {},
            "selection_rule": "not_applicable_mathdev_nomination",
        },
        "absence_evidence": absence_evidence,
        "relation_synthesis": synthesis,
        "missing_operation_questions": [],
        "consequence_question": _consequence_question(
            kind=mapped_kind,
            relation_synthesis=synthesis,
            absence=absence_evidence,
        ),
        "numeric_comparison": {
            "paper_literals": [],
            "code_literals": [],
            "shared_literals": [],
            "conflicting_literal_pairs": [],
            "status": "mathdev_static_nomination_requires_scientific_review",
        },
        "question": (
            f"Review all {member_count} {original_kind} questions in {source_file}; "
            "which members, if any, identify a source-supported difference from the "
            "paper-facing target?"
        ),
        "expected_failure_mode": (
            "One or more grouped static relations may indicate a material mismatch, "
            "or may be intentional or satisfied by caller context; each member requires disposition."
        ),
        "diagnostic_role": spec["role"],
        "smallest_discriminating_check": (
            "Apply each member's recorded smallest discriminating check and return a "
            "narrowed result if the evidence differs across members."
        ),
        "repair_trigger": (
            "Specialist review supports at least one member or identifies missing "
            "source/runtime evidence needed to distinguish the grouped relations."
        ),
        "falsifier": (
            "Source review or an authorized smallest diagnostic shows the nominated "
            "relation does not alter the claimed paper-facing quantity."
        ),
        "evidence_refs": [
            *[str(member["nomination_id"]) for member in members],
            *anchors,
        ],
        "code_only": False,
        "candidate_source": "mathdev_sidecar",
        "candidate_provenance": {
            "grouping_rule": "original_kind_and_source_file",
            "group_sha256": group_sha256,
            "member_count": member_count,
            "source_file": source_file,
            "original_kind": original_kind,
            "mapped_kind": mapped_kind,
            "nomination_ids": [str(member["nomination_id"]) for member in members],
            "mathdev_contracts": sorted(
                {
                    str(contract)
                    for member in members
                    for contract in member["mathdev_contracts"]
                }
            ),
            "source_anchors": anchors,
            "primary_source_sha256": members[0]["primary_source_sha256"],
            "concept_ids": sorted(
                {
                    str(concept)
                    for member in members
                    for concept in member["concept_ids"]
                }
            ),
            "runtime_status": "not_executed",
            "members": members,
        },
        "nonclaim_boundary": (
            "This grouped MathDevMCP-derived obligation is a question, not a finding, "
            "proof, semantic-equivalence result, severity assessment, runtime result, "
            "or clearance of any member not explicitly reviewed."
        ),
    }


def _numeric_comparison(paper_node: Mapping[str, Any], code_candidates: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    paper_literals = _numbers(str(paper_node["excerpt"]))
    code_literals: list[str] = []
    for node in code_candidates:
        value = node.get("attributes", {}).get("literal_value")
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            code_literals.append(_number(value))
        code_literals.extend(_numbers(str(node.get("name", ""))))
    paper_set = sorted(set(paper_literals))
    code_set = sorted(set(code_literals))
    conflicts = [
        {"paper_literal": paper_value, "code_literal": code_value}
        for paper_value in paper_set
        for code_value in code_set
        if paper_value != code_value
    ]
    return {
        "paper_literals": paper_set,
        "code_literals": code_set,
        "shared_literals": sorted(set(paper_set) & set(code_set)),
        "conflicting_literal_pairs": conflicts[:20],
        "status": "candidate_only_requires_scientific_context",
    }


def _hypothesis(obligation: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": HYPOTHESIS_SCHEMA,
        "hypothesis_id": _id("hypothesis", obligation["obligation_id"]),
        "obligation_id": obligation["obligation_id"],
        "status": "unadjudicated",
        "hypothesis": f"The paper target and supplied implementation may differ for {obligation['kind']}.",
        "source_support": obligation["evidence_refs"],
        "falsifier": obligation["falsifier"],
        "smallest_discriminating_check": obligation["smallest_discriminating_check"],
        "diagnostic_role": obligation["diagnostic_role"],
        "nonclaim_boundary": "A discrepancy hypothesis is falsifiable review work, not a finding or claim that the paper is wrong.",
    }


def _priority(obligation: Mapping[str, Any]) -> tuple[int, list[str]]:
    score = 0
    reasons: list[str] = []
    status_weight = {
        "candidate_literal_mismatch_requires_adjudication": 8,
        "missing_code_candidate_requires_adjudication": 5,
        "candidate_mapping_absent_requires_adjudication": 4,
        "candidate_alignment_requires_adjudication": 3,
        "code_only_candidate_requires_source_mapping": 6,
        "mathdev_static_nomination_requires_adjudication": 5,
    }
    role_weight = {"continuation_veto": 5, "promotion_veto": 4, "repair_trigger": 2}
    kind_weight = {
        "timing_index_and_state_alignment": 4,
        "objective_derivative_alignment": 4,
        "output_assembly_alignment": 4,
        "theorem_and_variant_scope": 3,
        "parameter_and_default_alignment": 3,
        "experiment_protocol_and_provenance": 3,
        "baseline_budget_and_uncertainty": 3,
        "test_and_failure_path_coverage": 2,
        "code_only_artifact_protocol_package_risk": 4,
    }
    for label, weight in (
        (f"status:{obligation['status']}", status_weight[str(obligation["status"])]),
        (f"role:{obligation['diagnostic_role']}", role_weight[str(obligation["diagnostic_role"])]),
        (f"kind:{obligation['kind']}", kind_weight[str(obligation["kind"])]),
    ):
        score += weight
        reasons.append(f"{label}=+{weight}")
    if obligation.get("code_only") is True:
        score += 7
        reasons.append("code_only_surface=+7")
    overlap = max((len(row["lexical_overlap"]) for row in obligation["code_candidates"]), default=0)
    if overlap:
        weight = min(overlap, 4)
        score += weight
        reasons.append(f"max_lexical_overlap=+{weight}")
    return score, reasons


def _review_queues(obligations: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    by_kind: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for row in obligations:
        by_kind[str(row["kind"])].append(row)
    queues: list[dict[str, Any]] = []
    for kind, rows in sorted(by_kind.items()):
        ranked = sorted(rows, key=lambda row: (-int(row["priority_score"]), str(row["obligation_id"])))
        categories: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
        for row in ranked:
            categories[_coverage_category(row)].append(row)
        required_categories = sorted(categories)
        selected: list[Mapping[str, Any]] = [
            categories[category][0] for category in required_categories
        ]
        selected_ids = {row["obligation_id"] for row in selected}
        selected.extend(
            row for row in ranked if row["obligation_id"] not in selected_ids
        )
        selected = selected[:_REVIEW_QUEUE_LIMIT]
        selected_ids = {row["obligation_id"] for row in selected}
        deferred = [
            row for row in ranked if row["obligation_id"] not in selected_ids
        ]
        queues.append(
            {
                "kind": kind,
                "selection_rule": "one_best_row_per_coverage_category_then_priority_score_desc_then_obligation_id",
                "required_coverage_categories": required_categories,
                "selected_coverage_categories": sorted(
                    {_coverage_category(row) for row in selected}
                ),
                "selected_obligation_ids": [row["obligation_id"] for row in selected],
                "deferred_obligation_ids": [row["obligation_id"] for row in deferred],
                "deferred_is_unreviewed_not_cleared": True,
            }
        )
    return queues


def _coverage_category(obligation: Mapping[str, Any]) -> str:
    if obligation.get("candidate_source") == "mathdev_sidecar":
        provenance = obligation.get("candidate_provenance", {})
        return f"mathdev_sidecar:{provenance.get('original_kind', 'unknown')}"
    if obligation.get("code_only") is True:
        candidates = obligation.get("code_candidates", [])
        candidate_type = (
            str(candidates[0].get("candidate_type", "unknown"))
            if candidates and isinstance(candidates[0], Mapping)
            else "unknown"
        )
        return f"code_only_surface:{candidate_type}"
    if obligation.get("status") == "missing_code_candidate_requires_adjudication":
        return "missing_code_candidate"
    if obligation.get("status") == "candidate_mapping_absent_requires_adjudication":
        return "candidate_mapping_absent"
    if obligation.get("numeric_comparison", {}).get("conflicting_literal_pairs"):
        return "literal_mismatch"
    if obligation.get("diagnostic_role") == "continuation_veto":
        return "continuation_veto"
    return "paper_code_alignment"


def _alignment_context(obligation: Mapping[str, Any]) -> tuple[dict[str, Any], str]:
    context = {
        "paper_node_id": obligation.get("paper_node_id"),
        "paper_candidate_types": sorted(
            str(item) for item in obligation.get("paper_candidate_types", [])
        ),
        "paper_source_anchor": obligation.get("paper_source_anchor"),
        "code_only": bool(obligation.get("code_only", False)),
        "code_candidates": [
            {
                "node_id": str(row["node_id"]),
                "candidate_type": str(row["candidate_type"]),
                "source_anchor": str(row["source_anchor"]),
                "lexical_overlap": sorted(
                    str(item) for item in row.get("lexical_overlap", [])
                ),
            }
            for row in obligation.get("code_candidates", [])
        ],
        "numeric_status": str(
            obligation.get("numeric_comparison", {}).get("status", "unknown")
        ),
        "relation_context": obligation.get("relation_context", []),
        "relation_inventory": obligation.get("relation_inventory"),
        "relation_synthesis": obligation.get("relation_synthesis"),
        "missing_operation_questions": obligation.get("missing_operation_questions", []),
        "absence_evidence": obligation.get("absence_evidence"),
        "consequence_question": obligation.get("consequence_question"),
    }
    if obligation.get("candidate_source") == "mathdev_sidecar":
        context["candidate_source"] = "mathdev_sidecar"
        context["candidate_provenance"] = obligation.get("candidate_provenance")
    fingerprint = hashlib.sha256(canonical_json_bytes(context)).hexdigest()
    return context, fingerprint


def _terms(value: str) -> set[str]:
    return {
        token
        for token in normalize_scientific_text(value).split()
        if re.fullmatch(r"[a-z][a-z0-9]{2,}", token)
        if token not in _STOP_WORDS
    }


def _anchor_path(value: Any) -> str:
    if not isinstance(value, str) or ":" not in value:
        return ""
    path, _, line = value.rpartition(":")
    try:
        int(line.split("-", 1)[0])
    except ValueError:
        return ""
    return path


def _numbers(value: str) -> list[str]:
    return [_number(float(item)) for item in re.findall(r"(?<![A-Za-z0-9])[-+]?\d+(?:\.\d+)?", value)]


def _number(value: float | int) -> str:
    return f"{float(value):.12g}"


def _counts(rows: Sequence[Mapping[str, Any]], field: str) -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for row in rows:
        counts[str(row[field])] += 1
    return dict(counts)


def _read_graph(path: Path, schema: str) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or value.get("schema_version") != schema:
        raise AuditContractError(f"obligation_input_graph_invalid:{schema}")
    return value


def _read_sidecar(path: Path, expected_corpus_inventory_sha256: str) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise AuditContractError("obligation_mathdev_sidecar_not_object")
    corpus_root = Path(str(value.get("corpus_root", "")))
    validation = validate_mathdev_sidecar(value, corpus_root=corpus_root)
    if not validation["accepted"]:
        raise AuditContractError(
            "obligation_mathdev_sidecar_invalid:" + ",".join(validation["errors"])
        )
    source_graph = build_normalized_source_graph(corpus_root=corpus_root)
    if source_graph["corpus_inventory_sha256"] != expected_corpus_inventory_sha256:
        raise AuditContractError("obligation_mathdev_sidecar_corpus_binding_mismatch")
    return value


def _persist(value: dict[str, Any], output_path: Path | None) -> dict[str, Any]:
    if output_path is None:
        return value
    output = output_path.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = canonical_json_bytes(value)
    if output.exists() and output.read_bytes() != payload:
        raise FileExistsError("obligation_output_exists_with_different_content")
    output.write_bytes(payload)
    return {**value, "output_path": str(output), "output_sha256": sha256_file(output)}


def _id(*parts: str) -> str:
    return f"eo-{parts[0]}-{hashlib.sha256(chr(31).join(parts).encode()).hexdigest()[:20]}"


def _sha256(value: Any) -> bool:
    return (
        isinstance(value, str)
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )
