from __future__ import annotations

"""Deterministic, source-bound normalization for mixed scholarly corpora."""

import ast
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from typing import Any, Iterable, Mapping

from aipostdoc.audit.domain import AuditContractError
from aipostdoc.audit.store import canonical_json_bytes, sha256_file


SOURCE_GRAPH_SCHEMA = "audit_normalized_source_graph.v1"
SOURCE_GRAPH_VALIDATION_SCHEMA = "audit_normalized_source_graph_validation.v1"

_LANGUAGES = {
    ".c": "c",
    ".cc": "cpp",
    ".cpp": "cpp",
    ".csv": "tabular",
    ".do": "stata",
    ".h": "c",
    ".hpp": "cpp",
    ".jl": "julia",
    ".json": "json",
    ".jsonl": "jsonl",
    ".m": "matlab_or_octave",
    ".md": "markdown",
    ".mod": "dynare",
    ".py": "python",
    ".r": "r",
    ".rst": "rst",
    ".sh": "shell",
    ".tex": "latex",
    ".toml": "toml",
    ".tsv": "tabular",
    ".txt": "text",
    ".yaml": "yaml",
    ".yml": "yaml",
}
_TEXT_SUFFIXES = set(_LANGUAGES) | {".bib", ".cfg", ".ini"}
_READ_CALLS = {
    "load",
    "open",
    "read",
    "read_csv",
    "read_json",
    "read_table",
    "read_text",
    "read_bytes",
    "loadmat",
}
_WRITE_CALLS = {
    "dump",
    "mkdir",
    "makedirs",
    "save",
    "savefig",
    "savemat",
    "to_csv",
    "to_json",
    "to_latex",
    "write",
    "write_bytes",
    "write_text",
}


def physical_source_lines(text: str) -> list[str]:
    """Split source coordinates on LF without treating page breaks as lines."""

    if not text:
        return []
    lines = text.split("\n")
    return lines[:-1] if lines[-1] == "" else lines


def build_normalized_source_graph(
    *, corpus_root: Path, output_path: Path | None = None
) -> dict[str, Any]:
    """Inventory and conservatively normalize a mixed paper/code corpus."""

    root = corpus_root.expanduser().resolve(strict=True)
    if not root.is_dir() or corpus_root.is_symlink():
        raise AuditContractError("source_graph_corpus_must_be_regular_directory")
    if output_path is not None:
        output = output_path.expanduser().resolve()
        if output == root or root in output.parents:
            raise AuditContractError("source_graph_output_must_be_outside_corpus")

    files: list[dict[str, Any]] = []
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        relative = path.relative_to(root).as_posix()
        language = _language(path)
        raw = path.read_bytes()
        text, text_status = _decode_text(path, raw)
        file_id = _stable_id("file", relative)
        file_row = {
            "file_id": file_id,
            "path": relative,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "size_bytes": len(raw),
            "language": language,
            "content_kind": _content_kind(relative, language),
            "text_status": text_status,
            "line_count": 0 if text is None else len(physical_source_lines(text)),
        }
        files.append(file_row)
        nodes.append(
            _node(
                node_id=file_id,
                node_type="file",
                name=relative,
                path=relative,
                start_line=None,
                end_line=None,
                language=language,
                attributes={"content_kind": file_row["content_kind"]},
            )
        )
        if text is None:
            unresolved.append(
                _unresolved(
                    relative,
                    None,
                    "binary_or_undecodable_file",
                    "No static text relations were extracted.",
                )
            )
            continue
        extracted_nodes, extracted_edges, extracted_unresolved = _extract_structure(
            text=text,
            relative=relative,
            language=language,
            file_id=file_id,
        )
        nodes.extend(extracted_nodes)
        edges.extend(extracted_edges)
        unresolved.extend(extracted_unresolved)

    inventory_sha256 = hashlib.sha256(canonical_json_bytes(files)).hexdigest()
    graph = {
        "schema_version": SOURCE_GRAPH_SCHEMA,
        "corpus_root": str(root),
        "corpus_inventory_sha256": inventory_sha256,
        "file_count": len(files),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "unresolved_relation_count": len(unresolved),
        "files": files,
        "nodes": sorted(nodes, key=lambda row: row["node_id"]),
        "edges": sorted(edges, key=lambda row: row["edge_id"]),
        "unresolved_relations": sorted(unresolved, key=lambda row: row["relation_id"]),
        "nonclaims": [
            "source_graph_is_not_paper_understanding",
            "static_relation_is_not_runtime_behavior",
            "unresolved_relation_is_not_a_defect",
            "graph_counts_are_not_scientific_recall_evidence",
        ],
    }
    validation = validate_normalized_source_graph(graph, corpus_root=root)
    if not validation["accepted"]:
        raise AuditContractError("source_graph_post_build_invalid:" + ",".join(validation["errors"]))
    if output_path is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        payload = canonical_json_bytes(graph)
        if output.exists() and output.read_bytes() != payload:
            raise FileExistsError("source_graph_output_exists_with_different_content")
        output.write_bytes(payload)
        graph = {**graph, "output_path": str(output), "output_sha256": sha256_file(output)}
    return graph


def validate_normalized_source_graph(
    value: Mapping[str, Any], *, corpus_root: Path | None = None
) -> dict[str, Any]:
    """Validate graph structure and optionally rebind it to current corpus bytes."""

    errors: list[str] = []
    if value.get("schema_version") != SOURCE_GRAPH_SCHEMA:
        errors.append("source_graph_bad_schema")
    files = value.get("files")
    nodes = value.get("nodes")
    edges = value.get("edges")
    unresolved = value.get("unresolved_relations")
    if not isinstance(files, list):
        errors.append("source_graph_files_not_list")
        files = []
    if not isinstance(nodes, list):
        errors.append("source_graph_nodes_not_list")
        nodes = []
    if not isinstance(edges, list):
        errors.append("source_graph_edges_not_list")
        edges = []
    if not isinstance(unresolved, list):
        errors.append("source_graph_unresolved_not_list")
        unresolved = []

    file_ids: set[str] = set()
    paths: set[str] = set()
    for index, row in enumerate(files):
        label = f"source_graph_file[{index}]"
        if not isinstance(row, Mapping):
            errors.append(f"{label}_not_object")
            continue
        file_id = row.get("file_id")
        path = row.get("path")
        if not _valid_id(file_id):
            errors.append(f"{label}_id_invalid")
        else:
            file_ids.add(str(file_id))
        if not _safe_relative(path):
            errors.append(f"{label}_path_invalid")
        else:
            paths.add(str(path))
        if not _sha256(row.get("sha256")):
            errors.append(f"{label}_sha256_invalid")
        if not isinstance(row.get("size_bytes"), int) or row["size_bytes"] < 0:
            errors.append(f"{label}_size_invalid")
    if len(file_ids) != len(files):
        errors.append("source_graph_file_ids_not_unique")
    if len(paths) != len(files):
        errors.append("source_graph_file_paths_not_unique")
    if value.get("file_count") != len(files):
        errors.append("source_graph_file_count_mismatch")
    if value.get("corpus_inventory_sha256") != hashlib.sha256(
        canonical_json_bytes(files)
    ).hexdigest():
        errors.append("source_graph_inventory_hash_mismatch")

    node_ids: set[str] = set()
    for index, row in enumerate(nodes):
        label = f"source_graph_node[{index}]"
        if not isinstance(row, Mapping) or not _valid_id(row.get("node_id")):
            errors.append(f"{label}_invalid")
            continue
        node_ids.add(str(row["node_id"]))
        if not _safe_relative(row.get("path")) or row.get("path") not in paths:
            errors.append(f"{label}_path_invalid")
        start = row.get("start_line")
        end = row.get("end_line")
        if (start is None) != (end is None):
            errors.append(f"{label}_span_partial")
        elif start is not None and (
            not isinstance(start, int)
            or not isinstance(end, int)
            or start < 1
            or end < start
        ):
            errors.append(f"{label}_span_invalid")
    if len(node_ids) != len(nodes):
        errors.append("source_graph_node_ids_not_unique")
    if not file_ids <= node_ids:
        errors.append("source_graph_file_nodes_missing")
    if value.get("node_count") != len(nodes):
        errors.append("source_graph_node_count_mismatch")

    edge_ids: set[str] = set()
    for index, row in enumerate(edges):
        label = f"source_graph_edge[{index}]"
        if not isinstance(row, Mapping) or not _valid_id(row.get("edge_id")):
            errors.append(f"{label}_invalid")
            continue
        edge_ids.add(str(row["edge_id"]))
        if row.get("source_node_id") not in node_ids:
            errors.append(f"{label}_source_dangling")
        target_node_id = row.get("target_node_id")
        target_ref = row.get("target_ref")
        if target_node_id is not None:
            if target_node_id not in node_ids:
                errors.append(f"{label}_target_dangling")
            if target_ref is not None:
                errors.append(f"{label}_target_ambiguous")
        elif not isinstance(target_ref, str) or not target_ref.strip():
            errors.append(f"{label}_target_missing")
        if not _safe_relative(row.get("path")) or row.get("path") not in paths:
            errors.append(f"{label}_path_invalid")
    if len(edge_ids) != len(edges):
        errors.append("source_graph_edge_ids_not_unique")
    if value.get("edge_count") != len(edges):
        errors.append("source_graph_edge_count_mismatch")

    relation_ids: set[str] = set()
    for index, row in enumerate(unresolved):
        label = f"source_graph_unresolved[{index}]"
        if not isinstance(row, Mapping) or not _valid_id(row.get("relation_id")):
            errors.append(f"{label}_invalid")
            continue
        relation_ids.add(str(row["relation_id"]))
        if not _safe_relative(row.get("path")) or row.get("path") not in paths:
            errors.append(f"{label}_path_invalid")
        if not isinstance(row.get("reason"), str) or not row["reason"].strip():
            errors.append(f"{label}_reason_missing")
    if len(relation_ids) != len(unresolved):
        errors.append("source_graph_unresolved_ids_not_unique")
    if value.get("unresolved_relation_count") != len(unresolved):
        errors.append("source_graph_unresolved_count_mismatch")

    if corpus_root is not None:
        root = corpus_root.expanduser().resolve(strict=True)
        current: list[dict[str, Any]] = []
        for row in files:
            if not isinstance(row, Mapping) or not _safe_relative(row.get("path")):
                continue
            path = root / str(row["path"])
            try:
                resolved = path.resolve(strict=True)
                resolved.relative_to(root)
            except (FileNotFoundError, ValueError):
                errors.append(f"source_graph_corpus_file_missing:{row.get('path')}")
                continue
            if path.is_symlink() or not resolved.is_file():
                errors.append(f"source_graph_corpus_file_not_regular:{row.get('path')}")
                continue
            if sha256_file(resolved) != row.get("sha256"):
                errors.append(f"source_graph_corpus_file_hash_mismatch:{row.get('path')}")
            current.append(dict(row))
        current_paths = {
            path.relative_to(root).as_posix()
            for path in root.rglob("*")
            if path.is_file() and not path.is_symlink()
        }
        if current_paths != paths:
            errors.append("source_graph_corpus_inventory_drift")
    nonclaims = value.get("nonclaims")
    if not isinstance(nonclaims, list) or "static_relation_is_not_runtime_behavior" not in nonclaims:
        errors.append("source_graph_runtime_nonclaim_missing")
    return {
        "schema_version": SOURCE_GRAPH_VALIDATION_SCHEMA,
        "accepted": not errors,
        "file_count": len(files),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "unresolved_relation_count": len(unresolved),
        "errors": sorted(set(errors)),
    }


def _extract_structure(
    *, text: str, relative: str, language: str, file_id: str
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    if language == "python":
        return _extract_python(text, relative, file_id)
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    lines = physical_source_lines(text)
    patterns = _patterns(language)
    for line_number, line in enumerate(lines, 1):
        stripped = line.strip()
        for node_type, pattern in patterns["nodes"]:
            match = pattern.search(stripped)
            if not match:
                continue
            name = next((group for group in match.groups() if group), stripped[:120])
            node_id = _stable_id(node_type, relative, str(line_number), name)
            nodes.append(
                _node(
                    node_id=node_id,
                    node_type=node_type,
                    name=name,
                    path=relative,
                    start_line=line_number,
                    end_line=line_number,
                    language=language,
                    attributes={},
                )
            )
            edges.append(_edge("contains", file_id, node_id, None, relative, line_number))
        for relation_type, pattern in patterns["relations"]:
            match = pattern.search(stripped)
            if not match:
                continue
            target = next((group for group in match.groups() if group), stripped[:160])
            edges.append(_edge(relation_type, file_id, None, target, relative, line_number))
    if language in {"unknown", "text", "tabular", "json", "jsonl", "yaml", "toml"}:
        unresolved.append(
            _unresolved(
                relative,
                None,
                "no_language_specific_semantic_parser",
                f"Only file-level normalization was available for language {language}.",
            )
        )
    return nodes, edges, unresolved


def _extract_python(
    text: str, relative: str, file_id: str
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    try:
        tree = ast.parse(text, filename=relative)
    except SyntaxError as exc:
        unresolved.append(
            _unresolved(
                relative,
                exc.lineno,
                "python_syntax_error",
                str(exc.msg),
            )
        )
        return nodes, edges, unresolved
    for item in ast.walk(tree):
        if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            node_type = "class" if isinstance(item, ast.ClassDef) else "function"
            node_id = _stable_id(node_type, relative, str(item.lineno), item.name)
            nodes.append(
                _node(
                    node_id=node_id,
                    node_type=node_type,
                    name=item.name,
                    path=relative,
                    start_line=item.lineno,
                    end_line=getattr(item, "end_lineno", item.lineno),
                    language="python",
                    attributes={},
                )
            )
            edges.append(
                _edge(
                    "contains",
                    file_id,
                    node_id,
                    None,
                    relative,
                    item.lineno,
                    column=getattr(item, "col_offset", None),
                )
            )
        elif isinstance(item, ast.Import):
            for alias in item.names:
                edges.append(
                    _edge(
                        "imports",
                        file_id,
                        None,
                        alias.name,
                        relative,
                        item.lineno,
                        column=getattr(item, "col_offset", None),
                    )
                )
        elif isinstance(item, ast.ImportFrom) and item.module:
            edges.append(
                _edge(
                    "imports",
                    file_id,
                    None,
                    item.module,
                    relative,
                    item.lineno,
                    column=getattr(item, "col_offset", None),
                )
            )
        elif isinstance(item, ast.Call):
            name = _call_name(item.func)
            if name == "<dynamic>":
                unresolved.append(
                    _unresolved(relative, item.lineno, "dynamic_python_call", "Call target is computed dynamically.")
                )
                continue
            method = name.rsplit(".", 1)[-1]
            relation_type = "reads" if method in _READ_CALLS else "writes" if method in _WRITE_CALLS else "calls"
            edges.append(
                _edge(
                    relation_type,
                    file_id,
                    None,
                    name,
                    relative,
                    item.lineno,
                    column=getattr(item, "col_offset", None),
                )
            )
    return nodes, edges, unresolved


def _patterns(language: str) -> dict[str, list[tuple[str, re.Pattern[str]]]]:
    heading = [("heading", re.compile(r"^#{1,6}\s+(.+)$"))]
    if language == "matlab_or_octave":
        return {
            "nodes": [("function", re.compile(r"^function\s+(?:\[[^]]+\]\s*=\s*)?(?:\w+\s*=\s*)?(\w+)")), ("class", re.compile(r"^classdef\s+(\w+)"))],
            "relations": [("includes", re.compile(r"^(?:run|addpath)\s*\(?['\"]?([^'\")]+)")), ("reads", re.compile(r"\b(?:load|readtable|csvread)\s*\(?['\"]([^'\"]+)")), ("writes", re.compile(r"\b(?:save|writetable|csvwrite)\s*\(?['\"]([^'\"]+)"))],
        }
    if language == "r":
        return {
            "nodes": [("function", re.compile(r"^(\w+)\s*<-\s*function\b"))],
            "relations": [("imports", re.compile(r"\b(?:library|require)\s*\(\s*['\"]?([^'\")]+)")), ("includes", re.compile(r"\bsource\s*\(\s*['\"]([^'\"]+)")), ("reads", re.compile(r"\b(?:read\.csv|readRDS|load)\s*\(\s*['\"]([^'\"]+)")), ("writes", re.compile(r"\b(?:write\.csv|saveRDS|save)\s*\(.*['\"]([^'\"]+)"))],
        }
    if language == "julia":
        return {
            "nodes": [("function", re.compile(r"^function\s+(\w+)")), ("function", re.compile(r"^(\w+)\([^)]*\)\s*="))],
            "relations": [("imports", re.compile(r"^(?:using|import)\s+([^: ]+)")), ("includes", re.compile(r"\binclude\s*\(\s*['\"]([^'\"]+)")), ("reads", re.compile(r"\b(?:readdlm|CSV\.read)\s*\(\s*['\"]([^'\"]+)")), ("writes", re.compile(r"\b(?:writedlm|CSV\.write)\s*\(\s*['\"]([^'\"]+)"))],
        }
    if language == "shell":
        return {
            "nodes": [("function", re.compile(r"^(\w+)\s*\(\)\s*\{"))],
            "relations": [("includes", re.compile(r"^(?:source|\.)\s+([^ ]+)")), ("writes", re.compile(r">>?'?([^ ;]+)"))],
        }
    if language == "latex":
        return {
            "nodes": [("heading", re.compile(r"^\\(?:part|chapter|section|subsection|subsubsection)\{([^}]+)")), ("equation_label", re.compile(r"\\label\{([^}]+)"))],
            "relations": [("includes", re.compile(r"\\(?:input|include)\{([^}]+)")), ("imports", re.compile(r"\\usepackage(?:\[[^]]*\])?\{([^}]+)"))],
        }
    if language in {"markdown", "rst"}:
        return {"nodes": heading, "relations": [("links", re.compile(r"\[[^]]+\]\(([^)]+)\)"))]}
    if language == "dynare":
        return {
            "nodes": [("model_block", re.compile(r"^(model|steady_state_model|estimated_params)\b")), ("symbol_declaration", re.compile(r"^(?:var|varexo|parameters)\s+(.+?);"))],
            "relations": [("includes", re.compile(r"^@#include\s+['\"]([^'\"]+)")), ("reads", re.compile(r"\b(?:datafile|load)\s*=\s*['\"]?([^;'\"]+)")), ("writes", re.compile(r"\b(?:save|write_latex_dynamic_model)\s+['\"]?([^;'\"]+)"))],
        }
    return {"nodes": [], "relations": []}


def _node(
    *, node_id: str, node_type: str, name: str, path: str, start_line: int | None,
    end_line: int | None, language: str, attributes: Mapping[str, Any]
) -> dict[str, Any]:
    return {
        "node_id": node_id,
        "node_type": node_type,
        "name": name,
        "path": path,
        "start_line": start_line,
        "end_line": end_line,
        "language": language,
        "evidence_status": "static_source_observation",
        "attributes": dict(attributes),
    }


def _edge(
    relation_type: str, source_node_id: str, target_node_id: str | None,
    target_ref: str | None, path: str, line: int, *, column: int | None = None
) -> dict[str, Any]:
    return {
        "edge_id": _stable_id(
            "edge",
            relation_type,
            source_node_id,
            str(target_node_id),
            str(target_ref),
            path,
            str(line),
            str(column),
        ),
        "relation_type": relation_type,
        "source_node_id": source_node_id,
        "target_node_id": target_node_id,
        "target_ref": target_ref,
        "path": path,
        "line": line,
        "column": column,
        "evidence_status": "static_source_observation",
    }


def _unresolved(path: str, line: int | None, reason: str, detail: str) -> dict[str, Any]:
    return {
        "relation_id": _stable_id("unresolved", path, str(line), reason, detail),
        "path": path,
        "line": line,
        "reason": reason,
        "detail": detail,
        "evidence_status": "unresolved_not_a_defect",
    }


def _call_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        prefix = _call_name(node.value)
        return f"{prefix}.{node.attr}" if prefix != "<dynamic>" else node.attr
    return "<dynamic>"


def _language(path: Path) -> str:
    suffix = path.suffix.casefold()
    return _LANGUAGES.get(suffix, "text" if suffix in _TEXT_SUFFIXES else "unknown")


def _content_kind(relative: str, language: str) -> str:
    lowered = relative.casefold()
    if language in {"latex", "markdown", "rst"} or "paper" in lowered or "supplement" in lowered:
        return "scholarly_document"
    if language == "tabular" or any(token in lowered for token in ("data/", "dataset", "observations")):
        return "data"
    if language in {"json", "jsonl", "yaml", "toml"} or any(token in lowered for token in ("config", "manifest", "requirements")):
        return "configuration_or_manifest"
    if language in {"python", "matlab_or_octave", "r", "julia", "shell", "dynare", "c", "cpp", "stata"}:
        return "source_code"
    return "unknown"


def _decode_text(path: Path, raw: bytes) -> tuple[str | None, str]:
    if b"\x00" in raw[:8192] and path.suffix.casefold() not in _TEXT_SUFFIXES:
        return None, "binary"
    try:
        return raw.decode("utf-8"), "utf8"
    except UnicodeDecodeError:
        if path.suffix.casefold() in _TEXT_SUFFIXES:
            return raw.decode("utf-8", errors="replace"), "utf8_with_replacement"
        return None, "undecodable"


def _stable_id(*parts: str) -> str:
    digest = hashlib.sha256("\x1f".join(parts).encode("utf-8")).hexdigest()[:20]
    return f"sg-{parts[0]}-{digest}"


def _valid_id(value: Any) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{1,127}", value) is not None


def _safe_relative(value: Any) -> bool:
    if not isinstance(value, str) or not value:
        return False
    path = PurePosixPath(value)
    return not path.is_absolute() and ".." not in path.parts and all(part not in {"", "."} for part in path.parts)


def _sha256(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(character in "0123456789abcdef" for character in value)
