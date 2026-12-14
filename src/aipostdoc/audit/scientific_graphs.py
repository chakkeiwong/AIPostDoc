from __future__ import annotations

"""Source-anchored scientific candidate graphs for papers and code packages."""

import ast
import hashlib
import json
from pathlib import Path
import re
from typing import Any, Mapping

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.source_graph import SOURCE_GRAPH_SCHEMA, physical_source_lines
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


PAPER_GRAPH_SCHEMA = "audit_paper_claim_experiment_graph.v1"
CODE_GRAPH_SCHEMA = "audit_code_data_artifact_graph.v1"

_PAPER_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("assumption", re.compile(r"\b(?:assume|assumption|suppose|under the condition|provided that)\b", re.I)),
    ("theorem_scope", re.compile(r"\b(?:theorem|proposition|lemma|corollary|proof|consisten\w*)\b", re.I)),
    ("algorithm_step", re.compile(r"\b(?:algorithm|initialize|initialise|update|iterate|resample|first|then|until|converge)\b", re.I)),
    ("experiment", re.compile(r"\b(?:experiments?|simulations?|datasets?|samples?|reali[sz]ations?|seeds?|batches?|particles?)\b", re.I)),
    ("comparison", re.compile(r"\b(?:compare|versus|vs\.?|baseline|outperform|superior|equivalent|better than)\b", re.I)),
    ("uncertainty", re.compile(r"\b(?:standard error|standard deviation|confidence|credible|bootstrap|uncertainty|variance)\b", re.I)),
    ("reported_result", re.compile(r"\b(?:table|figure|appendix|we find|results? show|reported|rmse|likelihood|elbo|ess)\b", re.I)),
    ("parameter_or_default", re.compile(r"(?:\b(?:parameter|covariance|variance|epsilon|learning rate|batch size|particle count)\b|\b[A-Za-z][A-Za-z0-9_]*\s*=\s*[-+]?\d)", re.I)),
    ("claimed_target", re.compile(r"\b(?:we (?:show|prove|establish|propose|claim)|the method|the estimator|the algorithm|computes?|estimates?|targets?)\b", re.I)),
    ("computed_object", re.compile(r"\b(?:objective|loss|gradient|derivative|statistic|estimate|mean|ratio|correlation|moment)\b", re.I)),
)

_CODE_NAME_TYPES = {
    "test": "test",
    "main": "entrypoint",
    "train": "entrypoint",
    "run": "entrypoint",
    "load": "data_read",
    "read": "data_read",
    "save": "artifact_write",
    "write": "artifact_write",
    "plot": "artifact_write",
    "loss": "computed_object",
    "objective": "computed_object",
    "gradient": "derivative",
    "grad": "derivative",
    "update": "state_update",
    "step": "state_update",
    "init": "initialization",
    "resample": "state_update",
}


def build_paper_claim_graph(
    *, source_graph_path: Path, corpus_root: Path, output_path: Path | None = None
) -> dict[str, Any]:
    source_graph = _load_source_graph(source_graph_path)
    root = _bound_root(source_graph, corpus_root)
    file_map = {row["path"]: row for row in source_graph["files"]}
    nodes: list[dict[str, Any]] = []
    for file_row in source_graph["files"]:
        if file_row["content_kind"] != "scholarly_document" or file_row["text_status"] == "binary":
            continue
        path = root / file_row["path"]
        for line_number, raw in enumerate(
            physical_source_lines(
                path.read_text(encoding="utf-8", errors="replace")
            ),
            1,
        ):
            excerpt = " ".join(raw.strip().split())
            if not excerpt or len(excerpt) < 12:
                continue
            types = sorted({kind for kind, pattern in _PAPER_PATTERNS if pattern.search(excerpt)})
            if not types:
                continue
            nodes.append(
                {
                    "node_id": _id("paper", file_row["path"], str(line_number), "|".join(types), excerpt),
                    "candidate_types": types,
                    "source_path": file_row["path"],
                    "source_sha256": file_row["sha256"],
                    "start_line": line_number,
                    "end_line": line_number,
                    "source_anchor": f"{file_row['path']}:{line_number}",
                    "excerpt": excerpt[:1000],
                    "review_status": "candidate_unreviewed",
                    "asserted_as_fact": False,
                }
            )
    nodes.sort(key=lambda row: row["node_id"])
    _validate_source_spans(nodes, file_map)
    relations = _paper_local_relations(nodes)
    graph = {
        "schema_version": PAPER_GRAPH_SCHEMA,
        "source_graph_sha256": sha256_file(source_graph_path.expanduser().resolve(strict=True)),
        "corpus_inventory_sha256": source_graph["corpus_inventory_sha256"],
        "node_count": len(nodes),
        "relation_count": len(relations),
        "nodes": nodes,
        "relations": relations,
        "unresolved": [
            {
                "path": row["path"],
                "reason": "binary_scholarly_source_requires_external_text_extraction",
            }
            for row in source_graph["files"]
            if row["content_kind"] == "scholarly_document" and row["text_status"] == "binary"
        ],
        "nonclaims": [
            "candidate_type_is_not_scientific_interpretation",
            "keyword_proximity_is_not_equation_or_claim_equivalence",
            "paper_graph_counts_are_not_recall_evidence",
        ],
    }
    _validate_scientific_graph(graph, PAPER_GRAPH_SCHEMA)
    return _persist(graph, output_path, "paper_graph")


def build_code_artifact_graph(
    *, source_graph_path: Path, corpus_root: Path, output_path: Path | None = None
) -> dict[str, Any]:
    source_graph = _load_source_graph(source_graph_path)
    root = _bound_root(source_graph, corpus_root)
    nodes: list[dict[str, Any]] = []
    relations: list[dict[str, Any]] = []
    for file_row in source_graph["files"]:
        if file_row["content_kind"] not in {"source_code", "configuration_or_manifest", "data"}:
            continue
        path = root / file_row["path"]
        if file_row["language"] == "python" and file_row["text_status"].startswith("utf8"):
            extracted, extracted_relations = _python_semantic_candidates(path, file_row)
            nodes.extend(extracted)
            relations.extend(extracted_relations)
        elif file_row["text_status"].startswith("utf8"):
            text = path.read_text(encoding="utf-8", errors="replace")
            extracted = _generic_code_candidates(text, file_row)
            nodes.extend(extracted)
        nodes.append(
            {
                "node_id": _id("code-file", file_row["path"]),
                "candidate_type": "file_role",
                "name": file_row["path"],
                "source_path": file_row["path"],
                "source_sha256": file_row["sha256"],
                "start_line": None,
                "end_line": None,
                "source_anchor": file_row["path"],
                "attributes": {
                    "language": file_row["language"],
                    "content_kind": file_row["content_kind"],
                    "is_test_candidate": _is_test_path(file_row["path"]),
                    "is_entrypoint_candidate": _is_entrypoint_path(file_row["path"]),
                },
                "review_status": "candidate_unreviewed",
                "runtime_status": "not_executed",
            }
        )
    for edge in source_graph["edges"]:
        if edge["relation_type"] not in {"imports", "includes", "reads", "writes", "calls"}:
            continue
        relations.append(
            {
                "relation_id": _id("code-relation", edge["edge_id"]),
                "relation_type": edge["relation_type"],
                "source_graph_edge_id": edge["edge_id"],
                "source_path": edge["path"],
                "line": edge["line"],
                "target_ref": edge["target_ref"],
                "review_status": "static_source_observation",
                "runtime_status": "not_executed",
            }
        )
    nodes.sort(key=lambda row: row["node_id"])
    file_map = {row["path"]: row for row in source_graph["files"]}
    _validate_source_spans(nodes, file_map)
    _validate_relation_spans(relations, file_map)
    relations.sort(key=lambda row: row["relation_id"])
    graph = {
        "schema_version": CODE_GRAPH_SCHEMA,
        "source_graph_sha256": sha256_file(source_graph_path.expanduser().resolve(strict=True)),
        "corpus_inventory_sha256": source_graph["corpus_inventory_sha256"],
        "node_count": len(nodes),
        "relation_count": len(relations),
        "nodes": nodes,
        "relations": relations,
        "unresolved": list(source_graph["unresolved_relations"]),
        "nonclaims": [
            "static_code_candidate_is_not_runtime_behavior",
            "name_based_role_is_not_scientific_alignment",
            "code_graph_counts_are_not_recall_evidence",
        ],
    }
    _validate_scientific_graph(graph, CODE_GRAPH_SCHEMA)
    return _persist(graph, output_path, "code_graph")


def validate_paper_claim_graph(value: Mapping[str, Any]) -> dict[str, Any]:
    return _validate_scientific_graph(value, PAPER_GRAPH_SCHEMA, raise_error=False)


def validate_code_artifact_graph(value: Mapping[str, Any]) -> dict[str, Any]:
    return _validate_scientific_graph(value, CODE_GRAPH_SCHEMA, raise_error=False)


def _python_semantic_candidates(path: Path, file_row: Mapping[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return [], []
    nodes: list[dict[str, Any]] = []
    relations: list[dict[str, Any]] = []
    parents = {
        child: parent
        for parent in ast.walk(tree)
        for child in ast.iter_child_nodes(parent)
    }
    node_by_ast: dict[ast.AST, dict[str, Any]] = {}

    def add_node(
        item: ast.AST,
        candidate_type: str,
        name: str,
        attributes: Mapping[str, Any],
    ) -> dict[str, Any]:
        node = _code_node(
            file_row,
            item.lineno,
            getattr(item, "end_lineno", item.lineno),
            candidate_type,
            name,
            {"column": getattr(item, "col_offset", None), **attributes},
        )
        nodes.append(node)
        node_by_ast[item] = node
        return node

    for item in ast.walk(tree):
        if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            add_node(item, _role_from_name(item.name), item.name, {})
        elif isinstance(item, (ast.Assign, ast.AnnAssign)):
            targets = item.targets if isinstance(item, ast.Assign) else [item.target]
            value_node = item.value
            literal = _literal(value_node)
            names = [name for target in targets if (name := _target_name(target))]
            if names:
                candidate_type = (
                    "parameter_or_default"
                    if literal is not None
                    else _assignment_role(names)
                )
                attributes: dict[str, Any] = {
                    "expression": _expression(value_node),
                    "dependencies": _loaded_names(value_node),
                }
                if literal is not None:
                    attributes["literal_value"] = literal
                add_node(item, candidate_type, ", ".join(names), attributes)
        elif isinstance(item, (ast.For, ast.While, ast.If)):
            condition = item.test if isinstance(item, (ast.While, ast.If)) else item.iter
            add_node(
                item,
                "control_flow",
                type(item).__name__.casefold(),
                {
                    "condition_or_iterator": _expression(condition),
                    "dependencies": _loaded_names(condition),
                },
            )
        elif isinstance(item, ast.Call):
            call_name = _call_name(item.func)
            method = call_name.rsplit(".", 1)[-1].casefold()
            candidate_type = (
                "data_read"
                if method.startswith(("read", "load", "open"))
                else "artifact_write"
                if method.startswith(
                    ("write", "save", "dump", "mkdir", "makedirs", "to_")
                )
                else "call"
            )
            add_node(
                item,
                candidate_type,
                call_name,
                {
                    "argument_literals": [
                        value
                        for arg in item.args
                        if (value := _literal(arg)) is not None
                    ],
                    "dependencies": _loaded_names(item),
                },
            )
        elif isinstance(item, ast.Return):
            add_node(
                item,
                "return_value",
                _expression(item.value),
                {"dependencies": _loaded_names(item.value)},
            )

    definition_nodes = {
        item: node
        for item, node in node_by_ast.items()
        if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
    }
    for item, node in node_by_ast.items():
        owner = _enclosing_definition(item, parents, definition_nodes)
        if owner is not None and owner["node_id"] != node["node_id"]:
            relations.append(
                _semantic_relation(
                    "contains_operation", owner, node, file_row=file_row
                )
            )
        if isinstance(item, ast.Call):
            relation_type = (
                "reads_data"
                if node["candidate_type"] == "data_read"
                else "writes_artifact"
                if node["candidate_type"] == "artifact_write"
                else "invokes"
            )
            relations.append(
                _semantic_relation(
                    relation_type,
                    node,
                    None,
                    file_row=file_row,
                    target_ref=node["name"],
                )
            )
        elif isinstance(item, (ast.Assign, ast.AnnAssign)):
            value_node = item.value
            relations.append(
                _semantic_relation(
                    "assigns_from",
                    node,
                    None,
                    file_row=file_row,
                    target_ref=_expression(value_node),
                )
            )
            for child in ast.walk(value_node):
                related = node_by_ast.get(child)
                if related is not None and isinstance(child, ast.Call):
                    relations.append(
                        _semantic_relation(
                            "derives_from_call",
                            node,
                            related,
                            file_row=file_row,
                            target_ref=related["name"],
                        )
                    )
        elif isinstance(item, (ast.For, ast.While, ast.If)):
            target = item.test if isinstance(item, (ast.While, ast.If)) else item.iter
            relations.append(
                _semantic_relation(
                    "condition_depends_on",
                    node,
                    None,
                    file_row=file_row,
                    target_ref=_expression(target),
                )
            )
        elif isinstance(item, ast.Return):
            relations.append(
                _semantic_relation(
                    "returns",
                    owner or node,
                    node,
                    file_row=file_row,
                    target_ref=_expression(item.value),
                )
            )
    return nodes, relations


def _generic_code_candidates(text: str, file_row: Mapping[str, Any]) -> list[dict[str, Any]]:
    nodes: list[dict[str, Any]] = []
    assignment = re.compile(r"^\s*([A-Za-z][A-Za-z0-9_.-]*)\s*(?:=|<-|:)\s*([-+]?\d+(?:\.\d+)?|true|false|['\"][^'\"]+['\"])", re.I)
    control = re.compile(r"\b(?:for|while|if|until|repeat|parfor|tf\.while_loop)\b", re.I)
    for line_number, line in enumerate(physical_source_lines(text), 1):
        match = assignment.search(line)
        if match:
            nodes.append(_code_node(file_row, line_number, line_number, "parameter_or_default", match.group(1), {"literal_value": match.group(2)}))
        if control.search(line):
            nodes.append(_code_node(file_row, line_number, line_number, "control_flow", line.strip()[:200], {}))
    return nodes


def _code_node(file_row: Mapping[str, Any], start: int, end: int, candidate_type: str, name: str, attributes: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "node_id": _id("code", str(file_row["path"]), str(start), candidate_type, name, json.dumps(attributes, sort_keys=True)),
        "candidate_type": candidate_type,
        "name": name,
        "source_path": file_row["path"],
        "source_sha256": file_row["sha256"],
        "start_line": start,
        "end_line": end,
        "source_anchor": f"{file_row['path']}:{start}" if start == end else f"{file_row['path']}:{start}-{end}",
        "attributes": dict(attributes),
        "review_status": "candidate_unreviewed",
        "runtime_status": "not_executed",
    }


def _semantic_relation(
    relation_type: str,
    source: Mapping[str, Any],
    target: Mapping[str, Any] | None,
    *,
    file_row: Mapping[str, Any],
    target_ref: str | None = None,
) -> dict[str, Any]:
    line = int(source["start_line"])
    return {
        "relation_id": _id(
            "code-semantic-relation",
            str(file_row["path"]),
            relation_type,
            str(source["node_id"]),
            str(target["node_id"] if target is not None else ""),
            str(target_ref or ""),
        ),
        "relation_type": relation_type,
        "source_node_id": source["node_id"],
        "target_node_id": target["node_id"] if target is not None else None,
        "source_candidate_type": source["candidate_type"],
        "target_candidate_type": (
            target["candidate_type"] if target is not None else None
        ),
        "source_name": source["name"],
        "target_name": target["name"] if target is not None else None,
        "source_path": file_row["path"],
        "source_anchor": f"{file_row['path']}:{line}",
        "target_anchor": target["source_anchor"] if target is not None else None,
        "line": line,
        "target_ref": target_ref,
        "review_status": "static_source_observation",
        "runtime_status": "not_executed",
    }


def _paper_local_relations(nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    relations: list[dict[str, Any]] = []
    by_path: dict[str, list[dict[str, Any]]] = {}
    for node in nodes:
        by_path.setdefault(node["source_path"], []).append(node)
    for path, rows in by_path.items():
        rows.sort(key=lambda row: row["start_line"])
        for left, right in zip(rows, rows[1:]):
            if right["start_line"] - left["end_line"] > 3:
                continue
            relations.append(
                {
                    "relation_id": _id("paper-relation", left["node_id"], right["node_id"]),
                    "relation_type": _paper_relation_type(left, right),
                    "source_node_id": left["node_id"],
                    "target_node_id": right["node_id"],
                    "source_path": path,
                    "source_anchor": left["source_anchor"],
                    "target_anchor": right["source_anchor"],
                    "source_candidate_types": left["candidate_types"],
                    "target_candidate_types": right["candidate_types"],
                    "review_status": "candidate_unreviewed",
                }
            )
    return sorted(relations, key=lambda row: row["relation_id"])


def _paper_relation_type(
    source: Mapping[str, Any], target: Mapping[str, Any]
) -> str:
    source_types = set(source["candidate_types"])
    target_types = set(target["candidate_types"])
    combined = source_types | target_types
    if "claimed_target" in combined and "computed_object" in combined:
        return "target_computed_context_candidate"
    if "assumption" in combined and "theorem_scope" in combined:
        return "assumption_scope_context_candidate"
    if "algorithm_step" in combined and "reported_result" in combined:
        return "algorithm_result_context_candidate"
    if "experiment" in combined and "reported_result" in combined:
        return "experiment_result_context_candidate"
    return "local_context_candidate"


def _validate_source_spans(
    nodes: list[dict[str, Any]], file_map: Mapping[str, Mapping[str, Any]]
) -> None:
    for row in nodes:
        start = row.get("start_line")
        end = row.get("end_line")
        if start is None and end is None:
            continue
        source = file_map.get(str(row.get("source_path")))
        if (
            source is None
            or not isinstance(start, int)
            or not isinstance(end, int)
            or start < 1
            or end < start
            or end > int(source.get("line_count", 0))
        ):
            raise AuditContractError(
                f"scientific_graph_source_span_out_of_bounds:{row.get('source_anchor')}"
            )


def _validate_relation_spans(
    relations: list[dict[str, Any]], file_map: Mapping[str, Mapping[str, Any]]
) -> None:
    for row in relations:
        line = row.get("line")
        if line is None:
            continue
        source = file_map.get(str(row.get("source_path")))
        if source is None or not isinstance(line, int) or not 1 <= line <= int(
            source.get("line_count", 0)
        ):
            raise AuditContractError(
                f"scientific_graph_relation_span_out_of_bounds:{row.get('source_path')}:{line}"
            )


def _validate_scientific_graph(value: Mapping[str, Any], schema: str, *, raise_error: bool = True) -> dict[str, Any]:
    errors: list[str] = []
    if value.get("schema_version") != schema:
        errors.append("scientific_graph_bad_schema")
    nodes = value.get("nodes")
    relations = value.get("relations")
    if not isinstance(nodes, list):
        errors.append("scientific_graph_nodes_not_list")
        nodes = []
    if not isinstance(relations, list):
        errors.append("scientific_graph_relations_not_list")
        relations = []
    node_ids = [row.get("node_id") for row in nodes if isinstance(row, Mapping)]
    relation_ids = [row.get("relation_id") for row in relations if isinstance(row, Mapping)]
    if len(node_ids) != len(nodes) or any(not isinstance(value, str) for value in node_ids):
        errors.append("scientific_graph_node_invalid")
    if len(node_ids) != len(set(node_ids)):
        errors.append("scientific_graph_node_ids_not_unique")
    if len(relation_ids) != len(relations) or any(not isinstance(value, str) for value in relation_ids):
        errors.append("scientific_graph_relation_invalid")
    if len(relation_ids) != len(set(relation_ids)):
        errors.append("scientific_graph_relation_ids_not_unique")
    if value.get("node_count") != len(nodes):
        errors.append("scientific_graph_node_count_mismatch")
    if value.get("relation_count") != len(relations):
        errors.append("scientific_graph_relation_count_mismatch")
    for index, row in enumerate(nodes):
        if not isinstance(row, Mapping):
            continue
        if not isinstance(row.get("source_path"), str) or not isinstance(row.get("source_sha256"), str):
            errors.append(f"scientific_graph_node_source_invalid:{index}")
        if schema == PAPER_GRAPH_SCHEMA and row.get("asserted_as_fact") is not False:
            errors.append(f"paper_graph_candidate_promoted:{index}")
        if schema == CODE_GRAPH_SCHEMA and row.get("runtime_status") != "not_executed":
            errors.append(f"code_graph_runtime_overclaim:{index}")
    for index, row in enumerate(relations):
        if not isinstance(row, Mapping):
            continue
        if not isinstance(row.get("source_path"), str):
            errors.append(f"scientific_graph_relation_source_invalid:{index}")
        if schema == CODE_GRAPH_SCHEMA:
            if row.get("review_status") != "static_source_observation":
                errors.append(f"code_graph_relation_authority_overclaim:{index}")
            if row.get("runtime_status") != "not_executed":
                errors.append(f"code_graph_relation_runtime_overclaim:{index}")
    result = {
        "schema_version": "audit_scientific_graph_validation.v1",
        "accepted": not errors,
        "graph_schema": schema,
        "node_count": len(nodes),
        "relation_count": len(relations),
        "errors": sorted(set(errors)),
    }
    if errors and raise_error:
        raise AuditContractError("scientific_graph_invalid:" + ",".join(result["errors"]))
    return result


def _load_source_graph(path: Path) -> dict[str, Any]:
    resolved = path.expanduser().resolve(strict=True)
    value = json.loads(resolved.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or value.get("schema_version") != SOURCE_GRAPH_SCHEMA:
        raise AuditContractError("scientific_graph_source_graph_invalid")
    return value


def _bound_root(source_graph: Mapping[str, Any], corpus_root: Path) -> Path:
    root = corpus_root.expanduser().resolve(strict=True)
    if str(root) != source_graph.get("corpus_root"):
        raise AuditContractError("scientific_graph_corpus_root_mismatch")
    return root


def _persist(value: dict[str, Any], output_path: Path | None, label: str) -> dict[str, Any]:
    if output_path is None:
        return value
    output = output_path.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = canonical_json_bytes(value)
    if output.exists() and output.read_bytes() != payload:
        raise FileExistsError(f"{label}_output_exists_with_different_content")
    output.write_bytes(payload)
    return {**value, "output_path": str(output), "output_sha256": sha256_file(output)}


def _id(*parts: str) -> str:
    return f"sci-{parts[0]}-{hashlib.sha256(chr(31).join(parts).encode()).hexdigest()[:20]}"


def _is_test_path(path: str) -> bool:
    lowered = path.casefold()
    return "/test" in f"/{lowered}" or lowered.startswith("test") or "_test." in lowered


def _is_entrypoint_path(path: str) -> bool:
    name = Path(path).name.casefold()
    return name.startswith(("run", "train", "main")) or name in {"cli.py", "__main__.py"}


def _role_from_name(name: str) -> str:
    lowered = name.casefold()
    for token, role in _CODE_NAME_TYPES.items():
        if token in lowered:
            return role
    return "symbol"


def _assignment_role(names: list[str]) -> str:
    combined = " ".join(names).casefold()
    if any(token in combined for token in ("state", "particle", "weight", "index")):
        return "state_update"
    if any(
        token in combined
        for token in ("loss", "objective", "gradient", "estimate", "statistic", "mean")
    ):
        return "computed_object"
    return "assignment"


def _enclosing_definition(
    item: ast.AST,
    parents: Mapping[ast.AST, ast.AST],
    definitions: Mapping[ast.AST, Mapping[str, Any]],
) -> Mapping[str, Any] | None:
    parent = parents.get(item)
    while parent is not None:
        if parent in definitions:
            return definitions[parent]
        parent = parents.get(parent)
    return None


def _expression(node: ast.AST | None) -> str:
    if node is None:
        return "<none>"
    try:
        return ast.unparse(node)[:500]
    except (AttributeError, ValueError):
        return type(node).__name__


def _loaded_names(node: ast.AST | None) -> list[str]:
    if node is None:
        return []
    return sorted(
        {
            item.id
            for item in ast.walk(node)
            if isinstance(item, ast.Name) and isinstance(item.ctx, ast.Load)
        }
    )


def _target_name(node: ast.AST) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        prefix = _target_name(node.value)
        return f"{prefix}.{node.attr}" if prefix else node.attr
    return None


def _literal(node: ast.AST | None) -> Any | None:
    if node is None:
        return None
    try:
        value = ast.literal_eval(node)
    except (ValueError, TypeError):
        return None
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if isinstance(value, (list, tuple)) and len(value) <= 12 and all(isinstance(item, (str, int, float, bool)) for item in value):
        return list(value)
    return None


def _call_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        prefix = _call_name(node.value)
        return f"{prefix}.{node.attr}" if prefix else node.attr
    return "<dynamic>"
