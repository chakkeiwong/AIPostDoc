from __future__ import annotations

import hashlib
import json
import re
from dataclasses import replace
from pathlib import Path
from typing import Iterable

from .models import DocumentIndex, DocumentNode, NodeKind, PageSpan


_HEADING_RE = re.compile(r"^\s*\\(?P<kind>part|chapter|section|subsection)\*?\{(?P<title>.*)\}\s*(?:%.*)?$")
_INPUT_RE = re.compile(r"\\(?:input|include)\{([^}]+)\}")
_BEGIN_EQUATION_RE = re.compile(r"\\begin\{(?P<kind>equation\*?|align\*?|gather\*?|multline\*?)\}")
_END_EQUATION_RE = re.compile(r"\\end\{(?P<kind>equation\*?|align\*?|gather\*?|multline\*?)\}")
_LABEL_RE = re.compile(r"\\label\{([^}]+)\}")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical_hash(rows: Iterable[tuple[str, bytes]]) -> str:
    digest = hashlib.sha256()
    for path, data in sorted(rows):
        digest.update(path.encode("utf-8"))
        digest.update(b"\0")
        digest.update(data)
        digest.update(b"\0")
    return digest.hexdigest()


def _strip_comment(line: str) -> str:
    escaped = False
    result: list[str] = []
    for char in line:
        if char == "%" and not escaped:
            break
        result.append(char)
        escaped = char == "\\" and not escaped
        if char != "\\":
            escaped = False
    return "".join(result)


def _resolve_include(parent: Path, raw: str) -> Path:
    candidate = (parent.parent / raw).resolve()
    if candidate.suffix == "":
        candidate = candidate.with_suffix(".tex")
    return candidate


def _collect_sources(entry: Path) -> tuple[list[Path], list[str]]:
    ordered: list[Path] = []
    warnings: list[str] = []
    active: set[Path] = set()
    seen: set[Path] = set()

    def visit(path: Path) -> None:
        resolved = path.resolve()
        if resolved in active:
            raise ValueError(f"cyclic TeX include detected at {resolved}")
        if resolved in seen:
            return
        if not resolved.is_file():
            raise FileNotFoundError(resolved)
        active.add(resolved)
        seen.add(resolved)
        ordered.append(resolved)
        text = resolved.read_text(encoding="utf-8")
        for line in text.splitlines():
            for match in _INPUT_RE.finditer(_strip_comment(line)):
                visit(_resolve_include(resolved, match.group(1)))
        active.remove(resolved)

    visit(entry)
    return ordered, warnings


def _expanded_lines(entry: Path) -> Iterable[tuple[Path, int, str]]:
    active: set[Path] = set()

    def expand(path: Path) -> Iterable[tuple[Path, int, str]]:
        resolved = path.resolve()
        if resolved in active:
            raise ValueError(f"cyclic TeX include detected at {resolved}")
        active.add(resolved)
        for line_number, raw_line in enumerate(resolved.read_text(encoding="utf-8").splitlines(), start=1):
            clean = _strip_comment(raw_line)
            matches = list(_INPUT_RE.finditer(clean))
            if not matches:
                yield resolved, line_number, raw_line
                continue
            # Scholarly source normally places includes on their own line. Keep
            # surrounding text visible, but expand each include at its position.
            cursor = 0
            for match in matches:
                prefix = clean[cursor : match.start()]
                if prefix.strip():
                    yield resolved, line_number, prefix
                yield from expand(_resolve_include(resolved, match.group(1)))
                cursor = match.end()
            suffix = clean[cursor:]
            if suffix.strip():
                yield resolved, line_number, suffix
        active.remove(resolved)

    yield from expand(entry)


def _load_page_map(path: Path | None) -> dict[str, PageSpan]:
    if path is None:
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    raw_nodes = payload.get("nodes", payload)
    if not isinstance(raw_nodes, dict):
        raise ValueError("page map must be an object or contain a nodes object")
    result: dict[str, PageSpan] = {}
    for node_id, raw in raw_nodes.items():
        if not isinstance(raw, dict):
            raise ValueError(f"page map row {node_id} must be an object")
        result[str(node_id)] = PageSpan(start=int(raw["start"]), end=int(raw["end"]))
    return result


def index_tex_document(entry_path: Path, *, page_map_path: Path | None = None) -> DocumentIndex:
    entry = entry_path.expanduser().resolve()
    root = entry.parent
    files, warnings = _collect_sources(entry)
    rows = [(str(path.relative_to(root)), path.read_bytes()) for path in files]
    document_hash = _canonical_hash(rows)
    page_map = _load_page_map(page_map_path)

    nodes: list[DocumentNode] = [
        DocumentNode(
            node_id="document",
            kind=NodeKind.DOCUMENT,
            title=entry.stem,
            ordinal=0,
            parent_id=None,
            source_path=str(entry.relative_to(root)),
            start_line=1,
            end_line=len(entry.read_text(encoding="utf-8").splitlines()),
            source_hash=_sha256(entry.read_bytes()),
            page_span=page_map.get("document"),
        )
    ]
    ordinal = 1
    counters = {kind: 0 for kind in NodeKind}
    current_part = "document"
    current_section = "document"
    current_subsection = "document"
    open_equation: dict[str, object] | None = None

    file_lines = {path: path.read_text(encoding="utf-8").splitlines() for path in files}
    for path, line_number, raw_line in _expanded_lines(entry):
        relative = str(path.relative_to(root))
        lines = file_lines[path]
        line = _strip_comment(raw_line)
        heading = _HEADING_RE.match(line)
        if heading:
            raw_kind = heading.group("kind")
            title = heading.group("title").strip()
            if raw_kind in {"part", "chapter"}:
                kind = NodeKind.PART
                parent = "document"
            elif raw_kind == "section":
                kind = NodeKind.SECTION
                parent = current_part
            else:
                kind = NodeKind.SUBSECTION
                parent = current_section
            counters[kind] += 1
            prefix = {
                NodeKind.PART: "part",
                NodeKind.SECTION: "section",
                NodeKind.SUBSECTION: "subsection",
            }[kind]
            node_id = f"{prefix}-{counters[kind]:03d}"
            node = DocumentNode(
                node_id=node_id,
                kind=kind,
                title=title,
                ordinal=ordinal,
                parent_id=parent,
                source_path=relative,
                start_line=line_number,
                end_line=len(lines),
                source_hash=_sha256(path.read_bytes()),
                page_span=page_map.get(node_id),
                metadata={"source_construct": raw_kind},
            )
            nodes.append(node)
            ordinal += 1
            if kind == NodeKind.PART:
                current_part = node_id
                current_section = node_id
                current_subsection = node_id
            elif kind == NodeKind.SECTION:
                current_section = node_id
                current_subsection = node_id
            else:
                current_subsection = node_id
            continue

        begin = _BEGIN_EQUATION_RE.search(line)
        if begin:
            if open_equation is not None:
                raise ValueError(f"nested supported equation environment at {relative}:{line_number}")
            open_equation = {
                "start_line": line_number,
                "environment": begin.group("kind"),
                "source_path": relative,
                "source_hash": _sha256(path.read_bytes()),
                "parent_id": current_subsection if current_subsection != "document" else current_section,
                "label": None,
            }
        if open_equation is not None:
            label_match = _LABEL_RE.search(line)
            if label_match:
                open_equation["label"] = label_match.group(1)
            end = _END_EQUATION_RE.search(line)
            if end and end.group("kind") == open_equation["environment"]:
                counters[NodeKind.EQUATION] += 1
                node_id = f"equation-{counters[NodeKind.EQUATION]:03d}"
                label = open_equation["label"]
                nodes.append(
                    DocumentNode(
                        node_id=node_id,
                        kind=NodeKind.EQUATION,
                        title=str(label or open_equation["environment"]),
                        ordinal=ordinal,
                        parent_id=str(open_equation["parent_id"]),
                        source_path=str(open_equation["source_path"]),
                        start_line=int(open_equation["start_line"]),
                        end_line=line_number,
                        source_hash=str(open_equation["source_hash"]),
                        label=str(label) if label else None,
                        page_span=page_map.get(node_id),
                        metadata={"environment": str(open_equation["environment"])},
                    )
                )
                ordinal += 1
                open_equation = None

    if open_equation is not None:
        raise ValueError("unterminated supported equation environment")

    _close_node_spans(nodes)
    if not any(node.kind == NodeKind.PART for node in nodes):
        nodes = _promote_top_sections(nodes)
        warnings.append("no part or chapter found; top-level sections promoted to argument Parts")
    return DocumentIndex(
        entry_path=str(entry),
        source_hash=document_hash,
        nodes=tuple(nodes),
        source_files=tuple(str(path) for path in files),
        warnings=tuple(warnings),
    )


def _close_node_spans(nodes: list[DocumentNode]) -> None:
    for index, node in enumerate(nodes):
        if node.kind in {NodeKind.DOCUMENT, NodeKind.EQUATION}:
            continue
        end_line = node.end_line
        for later in nodes[index + 1 :]:
            if later.source_path != node.source_path:
                continue
            if later.kind == NodeKind.EQUATION:
                continue
            if later.ordinal > node.ordinal:
                end_line = max(node.start_line, later.start_line - 1)
                break
        nodes[index] = replace(node, end_line=end_line)


def _promote_top_sections(nodes: list[DocumentNode]) -> list[DocumentNode]:
    promoted: list[DocumentNode] = []
    part_counter = 0
    current_part = "document"
    for node in nodes:
        if node.kind == NodeKind.SECTION and node.parent_id == "document":
            part_counter += 1
            current_part = f"part-{part_counter:03d}"
            promoted.append(
                replace(
                    node,
                    node_id=current_part,
                    kind=NodeKind.PART,
                    parent_id="document",
                    metadata={**node.metadata, "promoted_from": "section"},
                )
            )
        elif node.kind == NodeKind.SUBSECTION and node.parent_id.startswith("section-"):
            promoted.append(replace(node, kind=NodeKind.SECTION, parent_id=current_part))
        elif node.kind == NodeKind.EQUATION and node.parent_id.startswith("section-"):
            promoted.append(replace(node, parent_id=current_part))
        else:
            promoted.append(node)
    return promoted
