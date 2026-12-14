from __future__ import annotations

"""Optional MathDevMCP diagnostics for paper-neutral audit candidate discovery."""

import ast
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
from typing import Any, Mapping

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.scientific_scoring import (
    CANDIDATE_SCHEMA,
    normalize_scientific_text,
    validate_scientific_candidate,
)
from aipostdoc.audit.source_graph import physical_source_lines
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


MATHDEV_SIDECAR_SCHEMA = "audit_mathdev_sidecar.v1"
MATHDEV_SIDECAR_VALIDATION_SCHEMA = "audit_mathdev_sidecar_validation.v1"
MATHDEV_SIDECAR_CANDIDATE_SOURCE = "audit_mathdev_sidecar.v1"

_PINNED_MATHDEV_COMMIT = "655a9efeb338d56c11f287dbd8eb2a4bfe19c470"
_PINNED_MODULE_SHA256 = {
    "ast_operation_graph.py": "2e79283e000550bac298b3e4d5cba8cd4c2e694b850215b0096afcadcc75d07d",
    "shape_semantics.py": "78974e6f5930c1fcc05158f5e9285b02e72e8fa855a0d5aecee3a9b43b8f3480",
    "equation_code_match.py": "28586278728d71a228c297c4fa78c30e6b9398a73e7f7696bdbd44ecc15da2d1",
}

_MODULES = tuple(_PINNED_MODULE_SHA256)
_EXPECTED_CONTRACTS = {
    "ast": "ast_operation_graph",
    "shape": "shape_semantic_report",
    "equation": "equation_code_match_result",
}
_PATH_WRITE_CALLS = {
    "save",
    "savefig",
    "savemat",
    "savetxt",
    "to_csv",
    "to_json",
    "to_latex",
    "write_bytes",
    "write_text",
}
_DIRECTORY_CALLS = {"makedirs", "mkdir"}
_EQUATION_LINE = re.compile(r"(?P<equation>[^=]{1,180}=[^=]{1,240})")
_TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9_]{1,63}")


def build_mathdev_sidecar(
    *, corpus_root: Path, mathdev_root: Path, output_path: Path | None = None
) -> dict[str, Any]:
    corpus = _regular_root(corpus_root, "mathdev_sidecar_corpus")
    checkout = _regular_root(mathdev_root, "mathdev_sidecar_checkout")
    dependency = _dependency_identity(checkout)
    files = _source_inventory(corpus)
    python_files = [row for row in files if row["language"] == "python"]
    paper_files = [row for row in files if row["language"] in {"latex", "markdown", "text"}]

    ast_results: list[dict[str, Any]] = []
    nominations: list[dict[str, Any]] = []
    abstentions: list[dict[str, Any]] = []
    for row in python_files:
        source = (corpus / row["path"]).read_text(encoding="utf-8", errors="replace")
        result = _run_mathdev(
            checkout,
            {
                "operation": "ast_and_shape",
                "source_path": row["path"],
                "source_text": source,
            },
        )
        _validate_mathdev_result(result, "ast_and_shape")
        bound = {
            "source_path": row["path"],
            "source_sha256": row["sha256"],
            "ast": result["ast"],
            "shape": result["shape"],
        }
        ast_results.append(bound)
        if result["ast"]["status"] == "inconclusive":
            abstentions.append(
                {
                    "source_path": row["path"],
                    "source_sha256": row["sha256"],
                    "reason": "mathdev_ast_inconclusive",
                    "diagnostics": result["ast"].get("diagnostics", []),
                }
            )
            continue
        nominations.extend(_nominate_source_relations(row=row, source=source, result=result))

    equation_candidates = _equation_candidates(paper_files, corpus)
    pair_rows, pair_coverage = _equation_pairs(equation_candidates, python_files, corpus)
    equation_results: list[dict[str, Any]] = []
    for pair in pair_rows:
        code = (corpus / pair["code_path"]).read_text(encoding="utf-8", errors="replace")
        result = _run_mathdev(
            checkout,
            {"operation": "equation_code", "equation": pair["equation"], "code": code},
        )
        _validate_mathdev_result(result, "equation_code")
        bound = {
            **pair,
            "result": result["equation"],
            "candidate_status": "raw_diagnostic_unreviewed_no_authenticated_binding",
        }
        equation_results.append(bound)

    nominations = sorted(_deduplicate_nominations(nominations), key=lambda row: row["nomination_id"])
    result = {
        "schema_version": MATHDEV_SIDECAR_SCHEMA,
        "corpus_root": str(corpus),
        "corpus_inventory_sha256": hashlib.sha256(canonical_json_bytes(files)).hexdigest(),
        "dependency": dependency,
        "source_inventory": files,
        "diagnostics": {
            "ast_and_shape": sorted(ast_results, key=lambda row: row["source_path"]),
            "equation_code": sorted(
                equation_results,
                key=lambda row: (row["paper_anchor"], row["code_path"]),
            ),
        },
        "pair_coverage": pair_coverage,
        "nomination_count": len(nominations),
        "nomination_kind_counts": dict(
            sorted(Counter(row["kind"] for row in nominations).items())
        ),
        "nominations": nominations,
        "abstentions": sorted(abstentions, key=lambda row: row["source_path"]),
        "authority": "unadjudicated_question",
        "author_code_execution": False,
        "runtime_status": "not_executed",
        "temporal_binding_invented": False,
        "nonclaims": [
            "mathdevmcp_static_diagnostic_is_not_a_scientific_finding",
            "structural_code_match_is_not_semantic_equivalence",
            "lexically_paired_equation_code_diagnostics_are_not_candidate_questions_without_authenticated_binding",
            "deferred_equation_code_pairs_are_unreviewed_not_cleared",
            "no_author_code_or_model_runtime_was_executed",
        ],
    }
    validation = validate_mathdev_sidecar(result, corpus_root=corpus, mathdev_root=checkout)
    if not validation["accepted"]:
        raise AuditContractError(
            "mathdev_sidecar_post_build_invalid:" + ",".join(validation["errors"])
        )
    return _persist(result, output_path, "mathdev_sidecar")


def validate_mathdev_sidecar(
    value: Mapping[str, Any], *, corpus_root: Path | None = None, mathdev_root: Path | None = None
) -> dict[str, Any]:
    errors: list[str] = []
    if value.get("schema_version") != MATHDEV_SIDECAR_SCHEMA:
        errors.append("mathdev_sidecar_bad_schema")
    if value.get("authority") != "unadjudicated_question":
        errors.append("mathdev_sidecar_authority_overclaim")
    if value.get("author_code_execution") is not False or value.get("runtime_status") != "not_executed":
        errors.append("mathdev_sidecar_runtime_overclaim")
    if value.get("temporal_binding_invented") is not False:
        errors.append("mathdev_sidecar_temporal_binding_invented")
    files = value.get("source_inventory")
    if not isinstance(files, list):
        errors.append("mathdev_sidecar_inventory_not_list")
        files = []
    paths: set[str] = set()
    file_map: dict[str, Mapping[str, Any]] = {}
    for index, row in enumerate(files):
        if not isinstance(row, Mapping) or not _safe_relative(row.get("path")):
            errors.append(f"mathdev_sidecar_inventory_path_invalid:{index}")
            continue
        path = str(row["path"])
        paths.add(path)
        file_map[path] = row
        if not _is_sha256(row.get("sha256")):
            errors.append(f"mathdev_sidecar_inventory_hash_invalid:{index}")
    if len(paths) != len(files):
        errors.append("mathdev_sidecar_inventory_paths_not_unique")
    if value.get("corpus_inventory_sha256") != hashlib.sha256(
        canonical_json_bytes(files)
    ).hexdigest():
        errors.append("mathdev_sidecar_inventory_hash_mismatch")

    dependency = value.get("dependency")
    if not isinstance(dependency, Mapping):
        errors.append("mathdev_sidecar_dependency_missing")
    else:
        if dependency.get("git_commit") != _PINNED_MATHDEV_COMMIT:
            errors.append("mathdev_sidecar_dependency_commit_not_pinned")
        if dependency.get("worktree_clean") is not True:
            errors.append("mathdev_sidecar_dependency_worktree_not_clean")
        dependency_root = dependency.get("checkout_root")
        if not isinstance(dependency_root, str) or not Path(dependency_root).is_absolute():
            errors.append("mathdev_sidecar_dependency_root_invalid")
        modules = dependency.get("modules")
        if not isinstance(modules, list) or {
            row.get("name") for row in modules if isinstance(row, Mapping)
        } != set(_MODULES):
            errors.append("mathdev_sidecar_dependency_modules_invalid")
        elif {
            str(row["name"]): row.get("sha256")
            for row in modules
            if isinstance(row, Mapping) and row.get("name") in _MODULES
        } != _PINNED_MODULE_SHA256:
            errors.append("mathdev_sidecar_dependency_modules_not_pinned")
        elif isinstance(dependency_root, str):
            expected_origins = {
                name: str((Path(dependency_root) / "src/mathdevmcp" / name).resolve())
                for name in _MODULES
            }
            observed_origins = {
                str(row["name"]): row.get("origin")
                for row in modules
                if isinstance(row, Mapping) and row.get("name") in _MODULES
            }
            if observed_origins != expected_origins:
                errors.append("mathdev_sidecar_dependency_module_origins_invalid")

    diagnostics = value.get("diagnostics")
    if not isinstance(diagnostics, Mapping):
        errors.append("mathdev_sidecar_diagnostics_missing")
        diagnostics = {}
    for index, row in enumerate(diagnostics.get("ast_and_shape", [])):
        if not isinstance(row, Mapping):
            errors.append(f"mathdev_sidecar_ast_row_invalid:{index}")
            continue
        _validate_bound_path(row, file_map, f"mathdev_sidecar_ast:{index}", errors)
        if _contract(row.get("ast")) != _EXPECTED_CONTRACTS["ast"]:
            errors.append(f"mathdev_sidecar_ast_contract_invalid:{index}")
        if _contract(row.get("shape")) != _EXPECTED_CONTRACTS["shape"]:
            errors.append(f"mathdev_sidecar_shape_contract_invalid:{index}")
    for index, row in enumerate(diagnostics.get("equation_code", [])):
        if not isinstance(row, Mapping):
            errors.append(f"mathdev_sidecar_equation_row_invalid:{index}")
            continue
        code_row = file_map.get(str(row.get("code_path")))
        if code_row is None or code_row.get("sha256") != row.get("code_sha256"):
            errors.append(f"mathdev_sidecar_equation_code_binding_invalid:{index}")
        paper_row = file_map.get(str(row.get("paper_path")))
        if paper_row is None or paper_row.get("sha256") != row.get("paper_sha256"):
            errors.append(f"mathdev_sidecar_equation_paper_binding_invalid:{index}")
        if _contract(row.get("result")) != _EXPECTED_CONTRACTS["equation"]:
            errors.append(f"mathdev_sidecar_equation_contract_invalid:{index}")
        if row.get("candidate_status") != "raw_diagnostic_unreviewed_no_authenticated_binding":
            errors.append(f"mathdev_sidecar_equation_authority_invalid:{index}")

    nominations = value.get("nominations")
    if not isinstance(nominations, list):
        errors.append("mathdev_sidecar_nominations_not_list")
        nominations = []
    ids: list[str] = []
    for index, row in enumerate(nominations):
        if not isinstance(row, Mapping):
            errors.append(f"mathdev_sidecar_nomination_invalid:{index}")
            continue
        ids.append(str(row.get("nomination_id")))
        if row.get("authority") != "unadjudicated_question":
            errors.append(f"mathdev_sidecar_nomination_authority_overclaim:{index}")
        if "severity" in row or "verdict" in row:
            errors.append(f"mathdev_sidecar_nomination_premature_finding_fields:{index}")
        required_strings = (
            "nomination_id",
            "kind",
            "question",
            "claimed_target",
            "observed_static_quantity",
            "possible_consequence",
            "smallest_discriminating_check",
            "source_excerpt",
            "nonclaim_boundary",
        )
        if any(not isinstance(row.get(field), str) or not row[field].strip() for field in required_strings):
            errors.append(f"mathdev_sidecar_nomination_fields_invalid:{index}")
        anchors = row.get("source_anchors")
        if not isinstance(anchors, list) or not anchors:
            errors.append(f"mathdev_sidecar_nomination_anchors_missing:{index}")
        else:
            for anchor in anchors:
                path, line = _split_anchor(anchor)
                source = file_map.get(path)
                if source is None or line is None or line < 1 or line > source.get("line_count", 0):
                    errors.append(f"mathdev_sidecar_nomination_anchor_invalid:{index}:{anchor}")
        if row.get("primary_source_sha256") not in {
            source.get("sha256") for source in file_map.values()
        }:
            errors.append(f"mathdev_sidecar_nomination_source_hash_invalid:{index}")
        concepts = row.get("concept_ids")
        if not isinstance(concepts, list) or not concepts or not all(
            isinstance(item, str) and item for item in concepts
        ):
            errors.append(f"mathdev_sidecar_nomination_concepts_invalid:{index}")
        contracts = row.get("mathdev_contracts")
        if not isinstance(contracts, list) or not contracts or not set(contracts) <= set(
            _EXPECTED_CONTRACTS.values()
        ):
            errors.append(f"mathdev_sidecar_nomination_contracts_invalid:{index}")
        if row.get("runtime_status") != "not_executed":
            errors.append(f"mathdev_sidecar_nomination_runtime_overclaim:{index}")
        if not isinstance(row.get("question"), str) or not row["question"].strip():
            errors.append(f"mathdev_sidecar_nomination_question_missing:{index}")
        if isinstance(anchors, list) and all(isinstance(anchor, str) for anchor in anchors):
            expected_id = _nomination_id(row)
            if row.get("nomination_id") != expected_id:
                errors.append(f"mathdev_sidecar_nomination_id_mismatch:{index}")
    if len(ids) != len(set(ids)):
        errors.append("mathdev_sidecar_nomination_ids_not_unique")
    if value.get("nomination_count") != len(nominations):
        errors.append("mathdev_sidecar_nomination_count_mismatch")
    expected_counts = dict(sorted(Counter(row.get("kind") for row in nominations if isinstance(row, Mapping)).items()))
    if value.get("nomination_kind_counts") != expected_counts:
        errors.append("mathdev_sidecar_nomination_kind_counts_mismatch")

    coverage = value.get("pair_coverage")
    if not isinstance(coverage, Mapping):
        errors.append("mathdev_sidecar_pair_coverage_missing")
    elif coverage.get("selected_pair_count", 0) > 64 or coverage.get("deferred_pairs_unreviewed_not_cleared") is not True:
        errors.append("mathdev_sidecar_pair_coverage_invalid")
    if corpus_root is not None:
        corpus = _regular_root(corpus_root, "mathdev_sidecar_validation_corpus")
        if str(corpus) != value.get("corpus_root"):
            errors.append("mathdev_sidecar_corpus_root_mismatch")
        current = _source_inventory(corpus)
        if current != files:
            errors.append("mathdev_sidecar_corpus_inventory_drift")
    if mathdev_root is not None:
        checkout = _regular_root(mathdev_root, "mathdev_sidecar_validation_checkout")
        try:
            if _dependency_identity(checkout) != dependency:
                errors.append("mathdev_sidecar_dependency_drift")
        except (OSError, subprocess.SubprocessError, AuditContractError):
            errors.append("mathdev_sidecar_dependency_unavailable")
    return {
        "schema_version": MATHDEV_SIDECAR_VALIDATION_SCHEMA,
        "accepted": not errors,
        "nomination_count": len(nominations),
        "errors": sorted(set(errors)),
    }


def project_mathdev_sidecar_candidate(value: Mapping[str, Any]) -> dict[str, Any]:
    validation = validate_mathdev_sidecar(value)
    if not validation["accepted"]:
        raise AuditContractError("mathdev_sidecar_candidate_source_invalid")
    source_sha256 = hashlib.sha256(canonical_json_bytes(value)).hexdigest()
    findings = []
    for row in value["nominations"]:
        findings.append(
            {
                "candidate_id": row["nomination_id"],
                "title": row["question"],
                "claimed_target": row["claimed_target"],
                "computed_quantity": row["observed_static_quantity"],
                "consequence": row["possible_consequence"],
                "discriminating_check": row["smallest_discriminating_check"],
                "family": row["kind"],
                "severity": "not_adjudicated",
                "evidence_class": "mathdevmcp_static_diagnostic",
                "verdict": "unadjudicated_question",
                "mechanism_ids": [row["kind"]],
                "concept_ids": sorted(set(row["concept_ids"])),
                "source_anchors": row["source_anchors"],
            }
        )
    candidate = {
        "schema_version": CANDIDATE_SCHEMA,
        "candidate_set_id": f"mathdev-sidecar-{source_sha256[:16]}",
        "source_schema": MATHDEV_SIDECAR_CANDIDATE_SOURCE,
        "source_sha256": source_sha256,
        "findings": sorted(findings, key=lambda row: row["candidate_id"]),
        "nonclaims": [
            "scorer_projection_does_not_adjudicate_mathdevmcp_questions",
            "mapping_is_an_explanatory_nomination_ceiling_not_scientific_recall",
        ],
    }
    candidate_validation = validate_scientific_candidate(candidate)
    if not candidate_validation["accepted"]:
        raise AuditContractError(
            "mathdev_sidecar_candidate_invalid:" + ",".join(candidate_validation["errors"])
        )
    return candidate


def _nominate_source_relations(
    *, row: Mapping[str, Any], source: str, result: Mapping[str, Any]
) -> list[dict[str, Any]]:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    parent = _parent_map(tree)
    lines = physical_source_lines(source)
    nominations: list[dict[str, Any]] = []
    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
    call_names = [(node, _call_name(node.func)) for node in calls]
    directory_calls = [node for node, name in call_names if _short_name(name) in _DIRECTORY_CALLS]

    for node, name in call_names:
        short = _short_name(name)
        if short in {"reduce_all", "reduce_any"} and _inside_control_function(node, parent):
            nominations.append(
                _nomination(
                    kind="batch_reduction_termination_question",
                    path=str(row["path"]),
                    sha256=str(row["sha256"]),
                    line=node.lineno,
                    excerpt=_source_segment(lines, node.lineno, getattr(node, "end_lineno", node.lineno)),
                    question="Does the batch reduction used by this loop condition preserve per-member continuation, or can one member determine termination for the whole batch?",
                    claimed_target="Each batch member should satisfy the intended iteration termination rule.",
                    observed="A whole-batch reduction is statically visible inside a control-function surface.",
                    consequence="If the reduction direction disagrees with the continuation semantics, unconverged members may stop early or converged members may continue unnecessarily.",
                    check="Inspect the boolean convention and test a mixed batch containing both converged and unconverged members.",
                    concepts=["batch reduction", "termination", "continuation", short.replace("_", " ")],
                    raw_contracts=[_EXPECTED_CONTRACTS["ast"]],
                )
            )
        clip_role = _returned_gradient_clip_role(node, parent)
        if short in {"clip_by_value", "clip", "clamp"} and clip_role is not None:
            role_label = clip_role.replace("_", " ")
            nominations.append(
                _nomination(
                    kind="custom_gradient_clipping_question",
                    path=str(row["path"]),
                    sha256=str(row["sha256"]),
                    line=node.lineno,
                    excerpt=_source_segment(lines, node.lineno, getattr(node, "end_lineno", node.lineno)),
                    question="Does clipping inside this returned gradient callback change the derivative or chain-rule target claimed by its caller?",
                    claimed_target="A returned gradient callback should compute the derivative claimed for its associated forward quantity.",
                    observed=f"A clipping call is statically visible on a {role_label} inside a returned gradient callback.",
                    consequence="Outside the clipping range the backward rule may compute a modified gradient rather than the unmodified derivative.",
                    check="Compare the callback against autodiff or finite differences on inputs whose upstream adjoint lies inside and outside the clipping range.",
                    concepts=["returned gradient callback", "clip by value", role_label, "modified backward rule"],
                    raw_contracts=[_EXPECTED_CONTRACTS["ast"]],
                )
            )
        destination = _filesystem_write_destination(node, name)
        if destination is not None and not _directory_creation_dominates(node, directory_calls):
            nominations.append(
                _nomination(
                    kind="output_directory_precondition_question",
                    path=str(row["path"]),
                    sha256=str(row["sha256"]),
                    line=node.lineno,
                    excerpt=_source_segment(lines, node.lineno, getattr(node, "end_lineno", node.lineno)),
                    question="Can this artifact-write path run from a clean working directory, or is an output-directory precondition undocumented?",
                    claimed_target="A paper-facing artifact writer should either create its destination or declare and validate the precondition.",
                    observed=f"A path-bearing artifact-write call ({destination}) has no preceding directory-creation call in the same source file.",
                    consequence="A clean launch may fail before producing the requested artifact.",
                    check="Run the entry point in a fresh temporary working directory with the write branch enabled, or prove the destination is created by a bound caller.",
                    concepts=["output directory", "no directory creation", "clean launch", "artifact write"],
                    raw_contracts=[_EXPECTED_CONTRACTS["ast"]],
                )
            )

    for loop in [node for node in ast.walk(tree) if isinstance(node, ast.For)]:
        loop_name = _target_name(loop.target)
        if not loop_name:
            continue
        body = list(ast.walk(ast.Module(body=loop.body, type_ignores=[])))
        getters = [node for node in body if isinstance(node, ast.Call) and _short_name(_call_name(node.func)) == "getattr"]
        matmuls = [node for node in body if isinstance(node, ast.Call) and _short_name(_call_name(node.func)) in {"matmul", "dot", "einsum"}]
        if not getters or not matmuls:
            continue
        own_names = {_source_text(node, source) for node in getters if loop_name in _source_text(node, source)}
        for node in matmuls:
            expression = _source_text(node, source)
            if own_names and not any(name in expression for name in own_names):
                nominations.append(
                    _nomination(
                        kind="loop_variable_state_source_question",
                        path=str(row["path"]),
                        sha256=str(row["sha256"]),
                        line=node.lineno,
                        excerpt=expression,
                        question="Does this loop transform each selected state variable from its own value, or repeatedly use a different shared tensor?",
                        claimed_target="Each loop-selected state variable should be transformed from the value selected for that iteration.",
                        observed="The loop retrieves an iteration-specific value but the visible matrix operation does not consume that retrieved expression.",
                        consequence="Returned auxiliary state may be mathematically different from the intended transported state.",
                        check="Construct two distinct auxiliary-state tensors and verify each output depends on its corresponding input rather than on the shared particle tensor.",
                        concepts=["additional state variables", "own values", "shared tensor", "state transport"],
                        raw_contracts=[_EXPECTED_CONTRACTS["ast"]],
                    )
                )
    for missing in result["shape"].get("missing_policies", []):
        evidence = result["shape"].get("evidence", [])
        if not evidence:
            continue
        line = min(int(item.get("line") or 1) for item in evidence)
        nominations.append(
            _nomination(
                kind="shape_policy_question",
                path=str(row["path"]),
                sha256=str(row["sha256"]),
                line=line,
                excerpt=str(missing.get("reason", "shape policy diagnostic")),
                question="Is the required batch, broadcasting, or invertibility policy explicit and tested for this numerical operation?",
                claimed_target="Numerical code with batch or matrix semantics should state the relevant shape and domain policy.",
                observed=str(missing.get("reason", "MathDevMCP nominated a missing shape policy.")),
                consequence="An implicit policy may permit silent broadcasting, invalid matrix domains, or batch-dependent behavior.",
                check="Add the smallest shape/domain invariant test covering one valid and one invalid input.",
                concepts=[str(missing.get("kind", "shape policy")), "batch policy", "shape semantics"],
                raw_contracts=[_EXPECTED_CONTRACTS["shape"]],
            )
        )
    return nominations


def _equation_candidates(
    files: list[Mapping[str, Any]], corpus: Path
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for file_row in files:
        text = (corpus / str(file_row["path"])).read_text(
            encoding="utf-8", errors="replace"
        )
        lines = physical_source_lines(text)
        for number, raw in enumerate(lines, 1):
            for match in _EQUATION_LINE.finditer(raw):
                equation = " ".join(match.group("equation").split()).strip()
                if len(equation) < 8 or not re.search(r"[A-Za-z]", equation):
                    continue
                rows.append(
                    {
                        "paper_path": file_row["path"],
                        "paper_sha256": file_row["sha256"],
                        "paper_anchor": f"{file_row['path']}:{number}",
                        "equation": equation[:420],
                        "tokens": sorted(_tokens(equation)),
                    }
                )
    return sorted(rows, key=lambda row: (row["paper_anchor"], row["equation"]))


def _equation_pairs(
    equations: list[dict[str, Any]], code_files: list[Mapping[str, Any]], corpus: Path
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    code_tokens = {
        str(row["path"]): _tokens(
            (corpus / str(row["path"])).read_text(encoding="utf-8", errors="replace")
        )
        for row in code_files
    }
    eligible = 0
    selected: list[dict[str, Any]] = []
    for equation in equations:
        ranked = []
        eq_tokens = set(equation["tokens"])
        for code in code_files:
            overlap = sorted(eq_tokens & code_tokens[str(code["path"])])
            if not overlap:
                continue
            eligible += 1
            ranked.append((-len(overlap), str(code["path"]), overlap, code))
        for _, _, overlap, code in sorted(ranked)[:2]:
            if len(selected) >= 64:
                break
            selected.append(
                {
                    **equation,
                    "code_path": code["path"],
                    "code_sha256": code["sha256"],
                    "pairing_basis": "normalized_lexical_overlap",
                    "overlap_tokens": overlap,
                }
            )
        if len(selected) >= 64:
            break
    coverage = {
        "equation_candidate_count": len(equations),
        "code_file_count": len(code_files),
        "eligible_pair_count": eligible,
        "selected_pair_count": len(selected),
        "deferred_pair_count": max(0, eligible - len(selected)),
        "per_equation_limit": 2,
        "total_pair_limit": 64,
        "deferred_pairs_unreviewed_not_cleared": True,
    }
    return selected, coverage


def _nomination(
    *,
    kind: str,
    path: str,
    sha256: str,
    line: int,
    excerpt: str,
    question: str,
    claimed_target: str,
    observed: str,
    consequence: str,
    check: str,
    concepts: list[str],
    raw_contracts: list[str],
    extra_anchors: list[str] | None = None,
) -> dict[str, Any]:
    anchors = sorted({f"{path}:{line}", *(extra_anchors or [])})
    row = {
        "kind": kind,
        "authority": "unadjudicated_question",
        "question": question,
        "claimed_target": claimed_target,
        "observed_static_quantity": observed,
        "possible_consequence": consequence,
        "smallest_discriminating_check": check,
        "diagnostic_role": "repair_trigger_and_explanatory_diagnostic",
        "repair_trigger": "Specialist review confirms the relation is material and source-bound.",
        "source_anchors": anchors,
        "primary_source_sha256": sha256,
        "source_excerpt": excerpt[:1200],
        "concept_ids": sorted({item for item in concepts if item}),
        "mathdev_contracts": sorted(set(raw_contracts)),
        "runtime_status": "not_executed",
        "nonclaim_boundary": "This static MathDevMCP relation is an unadjudicated question, not a defect, proof, semantic-equivalence result, or runtime observation.",
    }
    return {"nomination_id": _nomination_id(row), **row}


def _nomination_id(row: Mapping[str, Any]) -> str:
    identity = canonical_json_bytes(
        {key: value for key, value in row.items() if key != "nomination_id"}
    )
    return f"mathdev-{hashlib.sha256(identity).hexdigest()[:20]}"


def _run_mathdev(checkout: Path, request: Mapping[str, Any]) -> dict[str, Any]:
    worker = f'''import sys
sys.path.insert(0, {str(checkout / "src")!r})
''' + r'''
import hashlib, json, pathlib, sys
import mathdevmcp.ast_operation_graph as ast_operation_graph_module
import mathdevmcp.shape_semantics as shape_semantics_module
import mathdevmcp.equation_code_match as equation_code_match_module
from mathdevmcp.ast_operation_graph import build_ast_operation_graph
from mathdevmcp.shape_semantics import analyze_shape_semantics
from mathdevmcp.equation_code_match import code_implements_equation
request = json.load(sys.stdin)
if request["operation"] == "ast_and_shape":
    graph = build_ast_operation_graph(request["source_text"], source_path=request["source_path"])
    result = {"ast": graph, "shape": analyze_shape_semantics(graph, require_batch_policy=True, require_broadcasting_policy=True)}
elif request["operation"] == "equation_code":
    result = {"equation": code_implements_equation(request["equation"], request["code"])}
else:
    raise ValueError("unsupported_operation")
result["_worker_dependency"] = [
    {
        "name": pathlib.Path(module.__file__).name,
        "origin": str(pathlib.Path(module.__file__).resolve()),
        "sha256": hashlib.sha256(pathlib.Path(module.__file__).read_bytes()).hexdigest(),
    }
    for module in (
        ast_operation_graph_module,
        shape_semantics_module,
        equation_code_match_module,
    )
]
json.dump(result, sys.stdout, sort_keys=True, separators=(",", ":"))
'''
    completed = subprocess.run(
        [sys.executable, "-I", "-c", worker],
        input=json.dumps(dict(request), sort_keys=True),
        text=True,
        capture_output=True,
        check=False,
        timeout=30,
        env={**os.environ},
        cwd="/tmp",
    )
    if completed.returncode != 0:
        raise AuditContractError(
            "mathdev_sidecar_worker_failed:" + completed.stderr.strip()[:500]
        )
    try:
        value = json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        raise AuditContractError("mathdev_sidecar_worker_invalid_json") from exc
    if not isinstance(value, dict):
        raise AuditContractError("mathdev_sidecar_worker_result_not_object")
    _validate_worker_dependency(value.pop("_worker_dependency", None), checkout)
    return value


def _validate_worker_dependency(value: Any, checkout: Path) -> None:
    if not isinstance(value, list):
        raise AuditContractError("mathdev_sidecar_worker_dependency_missing")
    observed = {
        str(row.get("name")): {
            "origin": str(row.get("origin")),
            "sha256": row.get("sha256"),
        }
        for row in value
        if isinstance(row, Mapping)
    }
    expected = {
        name: {
            "origin": str((checkout / "src/mathdevmcp" / name).resolve()),
            "sha256": digest,
        }
        for name, digest in _PINNED_MODULE_SHA256.items()
    }
    if observed != expected:
        raise AuditContractError("mathdev_sidecar_worker_dependency_mismatch")


def _validate_mathdev_result(value: Mapping[str, Any], operation: str) -> None:
    if operation == "ast_and_shape":
        if _contract(value.get("ast")) != _EXPECTED_CONTRACTS["ast"]:
            raise AuditContractError("mathdev_sidecar_ast_contract_mismatch")
        if _contract(value.get("shape")) != _EXPECTED_CONTRACTS["shape"]:
            raise AuditContractError("mathdev_sidecar_shape_contract_mismatch")
        if not isinstance(value["ast"].get("nodes"), list) or not isinstance(
            value["shape"].get("missing_policies"), list
        ):
            raise AuditContractError("mathdev_sidecar_ast_shape_payload_invalid")
    elif operation == "equation_code":
        if _contract(value.get("equation")) != _EXPECTED_CONTRACTS["equation"]:
            raise AuditContractError("mathdev_sidecar_equation_contract_mismatch")
        if not isinstance(value["equation"].get("trace_map"), Mapping):
            raise AuditContractError("mathdev_sidecar_equation_payload_invalid")


def _dependency_identity(checkout: Path) -> dict[str, Any]:
    package = checkout / "src/mathdevmcp"
    modules = []
    for name in _MODULES:
        path = package / name
        if not path.is_file() or path.is_symlink():
            raise AuditContractError(f"mathdev_sidecar_module_missing:{name}")
        observed = sha256_file(path)
        if observed != _PINNED_MODULE_SHA256[name]:
            raise AuditContractError(f"mathdev_sidecar_module_not_pinned:{name}")
        modules.append(
            {
                "name": name,
                "origin": str(path.resolve()),
                "sha256": observed,
            }
        )
    try:
        commit = subprocess.run(
            ["git", "-C", str(checkout), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        ).stdout.strip()
        status = subprocess.run(
            ["git", "-C", str(checkout), "status", "--porcelain", "--untracked-files=all"],
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError) as exc:
        raise AuditContractError("mathdev_sidecar_checkout_commit_unavailable") from exc
    if commit != _PINNED_MATHDEV_COMMIT:
        raise AuditContractError("mathdev_sidecar_checkout_commit_not_pinned")
    if status:
        raise AuditContractError("mathdev_sidecar_checkout_worktree_not_clean")
    return {
        "checkout_root": str(checkout),
        "git_commit": commit,
        "worktree_clean": True,
        "modules": modules,
    }


def _source_inventory(root: Path) -> list[dict[str, Any]]:
    rows = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise AuditContractError(f"mathdev_sidecar_symlink_source_forbidden:{path.relative_to(root)}")
        if not path.is_file():
            continue
        relative = path.relative_to(root).as_posix()
        raw = path.read_bytes()
        suffix = path.suffix.casefold()
        language = {".py": "python", ".tex": "latex", ".md": "markdown", ".txt": "text"}.get(suffix, "other")
        text = raw.decode("utf-8", errors="replace") if language != "other" else ""
        rows.append(
            {
                "path": relative,
                "sha256": hashlib.sha256(raw).hexdigest(),
                "size_bytes": len(raw),
                "line_count": len(physical_source_lines(text)),
                "language": language,
            }
        )
    return rows


def _regular_root(path: Path, label: str) -> Path:
    resolved = path.expanduser().resolve(strict=True)
    if not resolved.is_dir() or path.is_symlink():
        raise AuditContractError(f"{label}_must_be_regular_directory")
    return resolved


def _persist(value: dict[str, Any], output_path: Path | None, label: str) -> dict[str, Any]:
    if output_path is None:
        return value
    output = output_path.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = canonical_json_bytes(value)
    if output.exists() and output.read_bytes() != payload:
        raise FileExistsError(f"{label}_output_exists_with_different_content")
    temporary = output.with_name(f".{output.name}.tmp-{secrets.token_hex(6)}")
    try:
        temporary.write_bytes(payload)
        os.replace(temporary, output)
    finally:
        if temporary.exists():
            temporary.unlink()
    return {**value, "output_path": str(output), "output_sha256": sha256_file(output)}


def _contract(value: Any) -> str | None:
    if not isinstance(value, Mapping):
        return None
    metadata = value.get("metadata")
    return str(metadata.get("contract")) if isinstance(metadata, Mapping) else None


def _validate_bound_path(
    row: Mapping[str, Any], file_map: Mapping[str, Mapping[str, Any]], label: str, errors: list[str]
) -> None:
    source = file_map.get(str(row.get("source_path")))
    if source is None or source.get("sha256") != row.get("source_sha256"):
        errors.append(f"{label}_source_binding_invalid")


def _safe_relative(value: Any) -> bool:
    if not isinstance(value, str) or not value:
        return False
    path = Path(value)
    return not path.is_absolute() and ".." not in path.parts


def _is_sha256(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(
        char in "0123456789abcdef" for char in value
    )


def _split_anchor(value: Any) -> tuple[str, int | None]:
    if not isinstance(value, str) or ":" not in value:
        return "", None
    path, _, raw = value.rpartition(":")
    try:
        return path, int(raw.split("-", 1)[0])
    except ValueError:
        return path, None


def _tokens(text: str) -> set[str]:
    return {
        normalize_scientific_text(token)
        for token in _TOKEN.findall(text)
        if len(normalize_scientific_text(token)) >= 3
    }


def _deduplicate_nominations(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for row in rows:
        result.setdefault(row["nomination_id"], row)
    return list(result.values())


def _parent_map(tree: ast.AST) -> dict[ast.AST, ast.AST]:
    return {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}


def _ancestors(node: ast.AST, parents: Mapping[ast.AST, ast.AST]) -> list[ast.AST]:
    result = []
    while node in parents:
        node = parents[node]
        result.append(node)
    return result


def _inside_control_function(node: ast.AST, parents: Mapping[ast.AST, ast.AST]) -> bool:
    for parent in _ancestors(node, parents):
        if isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return any(token in parent.name.casefold() for token in ("cond", "condition", "stop", "continue", "terminate"))
    return False


def _returned_gradient_clip_role(
    node: ast.Call, parents: Mapping[ast.AST, ast.AST]
) -> str | None:
    ancestors = _ancestors(node, parents)
    callback = next(
        (
            item
            for item in ancestors
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))
        ),
        None,
    )
    if callback is None:
        return None
    if callback.name.casefold() not in {"grad", "gradient", "backward", "vjp"}:
        return None
    outer = next(
        (
            item
            for item in ancestors[ancestors.index(callback) + 1 :]
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))
        ),
        None,
    )
    if outer is None or not _function_returns_callback(outer, callback.name, parents):
        return None

    argument_names = {
        argument.arg
        for argument in (
            *callback.args.posonlyargs,
            *callback.args.args,
            *callback.args.kwonlyargs,
        )
    }
    if callback.args.vararg is not None:
        argument_names.add(callback.args.vararg.arg)
    if callback.args.kwarg is not None:
        argument_names.add(callback.args.kwarg.arg)
    if node.args and argument_names & {
        item.id for item in ast.walk(node.args[0]) if isinstance(item, ast.Name)
    }:
        return "upstream_adjoint_clip"
    if any(isinstance(item, ast.Return) for item in ancestors[: ancestors.index(callback)]):
        return "returned_gradient_clip"
    return None


def _function_returns_callback(
    function: ast.FunctionDef | ast.AsyncFunctionDef,
    callback_name: str,
    parents: Mapping[ast.AST, ast.AST],
) -> bool:
    for item in ast.walk(function):
        if not isinstance(item, ast.Return) or item.value is None:
            continue
        owner = next(
            (
                ancestor
                for ancestor in _ancestors(item, parents)
                if isinstance(ancestor, (ast.FunctionDef, ast.AsyncFunctionDef))
            ),
            None,
        )
        if owner is function and any(
            isinstance(value, ast.Name) and value.id == callback_name
            for value in ast.walk(item.value)
        ):
            return True
    return False


def _filesystem_write_destination(node: ast.Call, name: str) -> str | None:
    short = _short_name(name)
    if short not in _PATH_WRITE_CALLS:
        return None
    if short in {"write_bytes", "write_text"}:
        receiver = name.rsplit(".", 1)[0] if "." in name else ""
        return receiver or None
    keyword_names = {
        "buf",
        "file",
        "filename",
        "fname",
        "path",
        "path_or_buf",
    }
    for keyword in node.keywords:
        if keyword.arg in keyword_names and not (
            isinstance(keyword.value, ast.Constant) and keyword.value.value is None
        ):
            return ast.unparse(keyword.value)
    if node.args:
        return ast.unparse(node.args[0])
    return None


def _directory_creation_dominates(node: ast.Call, calls: list[ast.Call]) -> bool:
    return any(call.lineno < node.lineno for call in calls)


def _call_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        parent = _call_name(node.value)
        return f"{parent}.{node.attr}" if parent else node.attr
    if isinstance(node, ast.Call):
        return _call_name(node.func)
    return ""


def _short_name(name: str) -> str:
    return name.rsplit(".", 1)[-1].casefold()


def _target_name(node: ast.AST) -> str | None:
    return node.id if isinstance(node, ast.Name) else None


def _source_text(node: ast.AST, source: str) -> str:
    return ast.get_source_segment(source, node) or ast.unparse(node)


def _source_segment(lines: list[str], start: int, end: int) -> str:
    return " ".join(line.strip() for line in lines[max(0, start - 1) : end])[:1200]
