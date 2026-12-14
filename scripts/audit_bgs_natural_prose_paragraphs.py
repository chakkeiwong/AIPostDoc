#!/usr/bin/env python3
"""Inventory and validate BGS prose paragraphs against the rendered PDF.

This tool provides coverage evidence only. It does not score prose, decide that
a paragraph is natural, or generate rewrites.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path
from typing import TYPE_CHECKING, Any, Iterable

if TYPE_CHECKING:
    import fitz


SCHEMA_VERSION = "bgs_natural_prose_paragraph_audit.v7"
PARLOG_RE = re.compile(
    r"^N=(?P<number>\d+)\|PATH=(?P<path>.*?)\|FILE=(?P<file>.*?)"
    r"\|LINE=(?P<line>\d+)\|PAGE=(?P<page>.*?)\|ABS=(?P<abs>\d+)"
    r"\|ENV=(?P<env>.*?)\|MATH=(?P<math>[01])\|MINIPAGE=(?P<minipage>[01])$"
)
HEADING_RE = re.compile(
    r"\\(?P<kind>part|chapter|section|subsection|subsubsection)\*?"
    r"(?:\[[^]]*\])?\s*\{(?P<title>[^{}]*)\}"
)
HEADING_INTERFACE_RE = re.compile(
    r"\\(?:partopening|BGSArchive(?:Section|Subsection|Question))\s*\{"
)
ITEM_RE = re.compile(r"(?m)^[ \t]*\\item(?:\[[^]]*\])?[ \t]*")
VISUAL_PLACEMENT_RE = re.compile(r"\\BGSVisualPlacement\s*\{(?P<visual_id>P\d+)\}")
VISUAL_DEFINITION_RE = re.compile(
    r"\\expandafter\\def\\csname bgsvisual@(?P<visual_id>P\d+)"
    r"\\endcsname\s*\{"
)
VISUAL_DIAGRAM_RE = re.compile(
    r"\\BGSVisual(?!Question\b|After\b|Recall\b|Placement\b)[A-Za-z]+"
)
EXCLUDED_ENVIRONMENTS = {
    "tikzpicture",
    "tabular",
    "tabular*",
    "tabularx",
    "array",
    "matrix",
    "pmatrix",
    "bmatrix",
    "cases",
    "equation",
    "equation*",
    "align",
    "align*",
    "gather",
    "gather*",
    "multline",
    "multline*",
    "thebibliography",
}
STRUCTURAL_COMMANDS = (
    "\\part",
    "\\chapter",
    "\\section",
    "\\subsection",
    "\\subsubsection",
    "\\addcontentsline",
    "\\tableofcontents",
    "\\maketitle",
    "\\frontmatter",
    "\\mainmatter",
    "\\backmatter",
    "\\newpage",
    "\\clearpage",
    "\\cleardoublepage",
    "\\input",
    "\\include",
    "\\endinput",
)
TEXT_COMMANDS = {
    "emph",
    "textbf",
    "textit",
    "texttt",
    "textrm",
    "textsf",
    "textnormal",
    "underline",
    "mbox",
    "hbox",
    "code",
    "gentleaside",
    "readerbox",
    "wherebox",
    "visualcaption",
    "partopening",
    "scenequestion",
    "sceneturn",
}
PARAGRAPH_MACROS = {
    "caption",
    "gentleaside",
    "partopening",
    "readerbox",
    "scenequestion",
    "sceneturn",
    "visualcaption",
    "wherebox",
}
SOURCE_MACHINERY_RE = re.compile(
    r"\\(?:documentclass|usepackage|newcommand|renewcommand|providecommand|"
    r"NewDocumentCommand|def|gdef|xdef|let|newif|ifdefined|if[a-zA-Z@]+|"
    r"else|fi|makeatletter|makeatother|usetikzlibrary|tikzset|definecolor|"
    r"setcounter|setlength|hypersetup|title|author|date|begin\{document\}|"
    r"end\{document\})\b"
)
LAYOUT_OR_ASSET_RE = re.compile(
    r"\\(?:includegraphics|draw|node|path|coordinate|fill|clip|toprule|"
    r"midrule|bottomrule|hline|cline|multicolumn|cmidrule)\b"
)
TOKEN_RE = re.compile(r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)?")
MATCH_TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def normalize_path(root: Path, raw_path: str, raw_file: str) -> Path:
    path = Path(raw_path)
    if not path.is_absolute():
        path = root / path
    return (path / raw_file).resolve()


def parse_parlog(path: Path, root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        match = PARLOG_RE.match(raw)
        if not match:
            raise ValueError(f"malformed paragraph log row: {raw[:160]}")
        item: dict[str, Any] = match.groupdict()
        item["number"] = int(item["number"])
        item["line"] = int(item["line"])
        item["physical_page"] = int(item.pop("abs"))
        item["math"] = item["math"] == "1"
        item["minipage"] = item["minipage"] == "1"
        item["source_path"] = str(normalize_path(root, item.pop("path"), item.pop("file")))
        rows.append(item)
    if [row["number"] for row in rows] != list(range(1, len(rows) + 1)):
        raise ValueError("paragraph hook sequence is not contiguous")
    return rows


def strip_comment(line: str) -> str:
    escaped = False
    for index, char in enumerate(line):
        if char == "%" and not escaped:
            return line[:index]
        escaped = char == "\\" and not escaped
        if char != "\\":
            escaped = False
    return line


def line_for_offset(text: str, start_line: int, offset: int) -> int:
    return start_line + text.count("\n", 0, offset)


def balanced_argument_end(text: str, open_brace: int) -> int | None:
    depth = 0
    escaped = False
    for index in range(open_brace, len(text)):
        char = text[index]
        if escaped:
            escaped = False
            continue
        if char == "\\":
            escaped = True
            continue
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return index + 1
    return None


def paragraph_macro_blocks(text: str, start_line: int) -> list[dict[str, Any]]:
    blocks: list[dict[str, Any]] = []
    pattern = re.compile(r"\\(?P<name>" + "|".join(sorted(PARAGRAPH_MACROS)) + r")\s*\{")
    for match in pattern.finditer(text):
        end = balanced_argument_end(text, match.end() - 1)
        if end is None:
            continue
        macro_tex = text[match.start() : end]
        blocks.append(
            {
                "start_line": line_for_offset(text, start_line, match.start()),
                "end_line": line_for_offset(text, start_line, end - 1),
                "source_tex": macro_tex,
                "kind_hint": "reader_macro",
                "reader_macro": match.group("name"),
            }
        )
    return blocks


def macro_arguments(text: str, command_end: int) -> list[dict[str, Any]]:
    """Parse consecutive balanced arguments after a TeX command."""

    arguments: list[dict[str, Any]] = []
    cursor = command_end
    while cursor < len(text):
        while cursor < len(text) and text[cursor].isspace():
            cursor += 1
        if cursor < len(text) and text[cursor] == "%":
            newline = text.find("\n", cursor)
            if newline < 0:
                break
            cursor = newline + 1
            continue
        if cursor >= len(text) or text[cursor] != "{":
            break
        end = balanced_argument_end(text, cursor)
        if end is None:
            break
        arguments.append(
            {
                "open": cursor,
                "end": end,
                "body": text[cursor + 1 : end - 1],
            }
        )
        cursor = end
    return arguments


def visual_catalog_entries(path: Path) -> dict[str, dict[str, Any]]:
    """Extract the prose question and after-caption from each visual definition."""

    text = path.read_text(encoding="utf-8")
    entries: dict[str, dict[str, Any]] = {}
    for definition in VISUAL_DEFINITION_RE.finditer(text):
        definition_end = balanced_argument_end(text, definition.end() - 1)
        if definition_end is None:
            continue
        visual_id = definition.group("visual_id")
        body_start = definition.end()
        body = text[body_start : definition_end - 1]

        question_match = re.search(r"\\BGSVisualQuestion\s*", body)
        diagram_match = VISUAL_DIAGRAM_RE.search(body)
        if question_match is None or diagram_match is None:
            continue
        question_args = macro_arguments(body, question_match.end())
        diagram_args = macro_arguments(body, diagram_match.end())
        if len(question_args) != 1 or len(diagram_args) != 5:
            continue

        question = question_args[0]
        after = diagram_args[-1]
        question_start = body_start + question_match.start()
        question_end = body_start + question["end"]
        diagram_start = body_start + diagram_match.start()
        diagram_end = body_start + diagram_args[-1]["end"]
        entries[visual_id] = {
            "visual_id": visual_id,
            "definition_source_path": str(path),
            "definition_source_sha256": sha256(path),
            "question": {
                "source_start_line": line_for_offset(text, 1, question_start),
                "source_end_line": line_for_offset(text, 1, question_end - 1),
                "source_tex": f"\\BGSVisualQuestion{{{question['body']}}}",
                "plain_text": tex_to_plain(question["body"]),
                "candidate_tex_anchor": (
                    f"{path}:{line_for_offset(text, 1, question_start)}:question"
                ),
            },
            "after": {
                "source_start_line": line_for_offset(text, 1, diagram_start),
                "source_end_line": line_for_offset(text, 1, diagram_end - 1),
                "source_tex": f"\\BGSVisualAfter{{{after['body']}}}",
                "plain_text": tex_to_plain(after["body"]),
                "catalog_invocation_tex": text[diagram_start:diagram_end],
                "candidate_tex_anchor": (
                    f"{path}:{line_for_offset(text, 1, diagram_start)}:argument-5"
                ),
            },
        }
    return entries


def split_visual_placement_events(
    events: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Allocate expanded placement hooks to question, diagram, and caption."""

    tikz_indexes = [
        index for index, event in enumerate(events) if "tikz" in event.get("env", "")
    ]
    if not tikz_indexes:
        raise ValueError("visual placement emitted no TikZ hook events")
    question = events[: tikz_indexes[0]]
    diagram = events[tikz_indexes[0] : tikz_indexes[-1] + 1]
    after = events[tikz_indexes[-1] + 1 :]
    if not question or not after:
        raise ValueError("visual placement lacks a question or after-caption hook")
    if len({event["physical_page"] for event in question}) != 1:
        raise ValueError("visual question spans multiple rendered pages")
    if len({event["physical_page"] for event in after}) != 1:
        raise ValueError("visual after-caption spans multiple rendered pages")
    return question, diagram, after


def explicit_paragraph_boundaries(text: str, start_line: int) -> list[int]:
    """Return source lines that start prose after an explicit ``\\par``."""

    boundaries: list[int] = []
    for match in re.finditer(r"\\par\b", text):
        suffix = text[match.end() :]
        newline = suffix.find("\n")
        if newline < 0:
            continue
        remainder = suffix[newline + 1 :]
        nonspace = re.search(r"\S", remainder)
        if nonspace is None:
            continue
        offset = match.end() + newline + 1 + nonspace.start()
        boundaries.append(line_for_offset(text, start_line, offset))
    return boundaries


def split_source_block_on_explicit_par(
    text: str,
    start_line: int,
    end_line: int,
    macro_blocks: Iterable[dict[str, Any]] = (),
) -> list[dict[str, Any]]:
    boundaries = explicit_paragraph_boundaries(text, start_line)
    for boundary in tuple(boundaries):
        for macro in macro_blocks:
            if macro["start_line"] == boundary and macro["end_line"] < end_line:
                boundaries.append(macro["end_line"] + 1)
    boundaries = sorted(set(boundaries))
    if not boundaries:
        return [
            {
                "start_line": start_line,
                "end_line": end_line,
                "source_tex": text.strip(),
                "kind_hint": "source_block",
            }
        ]

    lines = text.splitlines()
    starts = [start_line, *boundaries]
    blocks: list[dict[str, Any]] = []
    for index, block_start in enumerate(starts):
        block_end = starts[index + 1] - 1 if index + 1 < len(starts) else end_line
        relative_start = block_start - start_line
        relative_end = block_end - start_line + 1
        source_tex = "\n".join(lines[relative_start:relative_end]).strip()
        if source_tex:
            blocks.append(
                {
                    "start_line": block_start,
                    "end_line": block_end,
                    "source_tex": source_tex,
                    "kind_hint": "source_block",
                }
            )
    return blocks


def split_source_block_on_structural_center(
    text: str, start_line: int, end_line: int
) -> list[dict[str, Any]]:
    """Isolate centered hard-layout content without splitting display math.

    TeX equations can occur inside one prose paragraph, so blank-line source
    blocks deliberately keep them together. A ``center`` environment, however,
    ends the surrounding paragraph. When that environment contains a diagram,
    table, or image, keeping the full source block together lets the layout
    classifier discard prose on either side of it.
    """

    lines = text.splitlines()
    ranges: list[tuple[int, int]] = []
    depth = 0
    range_start: int | None = None
    for index, line in enumerate(lines):
        begins = len(re.findall(r"\\begin\s*\{center\}", line))
        ends = len(re.findall(r"\\end\s*\{center\}", line))
        if begins and depth == 0:
            range_start = index
        depth += begins
        depth -= ends
        if depth < 0:
            return [
                {
                    "start_line": start_line,
                    "end_line": end_line,
                    "source_tex": text.strip(),
                    "kind_hint": "source_block",
                }
            ]
        if range_start is not None and depth == 0:
            candidate = "\n".join(lines[range_start : index + 1])
            if (
                "\\begin{tikzpicture}" in candidate
                or "\\begin{tabular" in candidate
                or "\\includegraphics" in candidate
            ):
                ranges.append((range_start, index))
            range_start = None
    if depth != 0 or not ranges:
        return [
            {
                "start_line": start_line,
                "end_line": end_line,
                "source_tex": text.strip(),
                "kind_hint": "source_block",
            }
        ]

    blocks: list[dict[str, Any]] = []
    cursor = 0
    for range_start, range_end in ranges:
        if cursor < range_start:
            source_tex = "\n".join(lines[cursor:range_start]).strip()
            if source_tex:
                blocks.append(
                    {
                        "start_line": start_line + cursor,
                        "end_line": start_line + range_start - 1,
                        "source_tex": source_tex,
                        "kind_hint": "source_block",
                    }
                )
        source_tex = "\n".join(lines[range_start : range_end + 1]).strip()
        blocks.append(
            {
                "start_line": start_line + range_start,
                "end_line": start_line + range_end,
                "source_tex": source_tex,
                "kind_hint": "structural_center",
            }
        )
        cursor = range_end + 1
    if cursor < len(lines):
        source_tex = "\n".join(lines[cursor:]).strip()
        if source_tex:
            blocks.append(
                {
                    "start_line": start_line + cursor,
                    "end_line": end_line,
                    "source_tex": source_tex,
                    "kind_hint": "source_block",
                }
            )
    return blocks


def source_blocks(path: Path) -> list[dict[str, Any]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks: list[dict[str, Any]] = []
    start: int | None = None
    current: list[str] = []

    def flush(end_line: int) -> None:
        nonlocal start, current
        if start is not None and any(strip_comment(line).strip() for line in current):
            text = "\n".join(current)
            center_blocks = split_source_block_on_structural_center(
                text, start, end_line
            )
            for center_block in center_blocks:
                if center_block["kind_hint"] == "structural_center":
                    blocks.extend(
                        paragraph_macro_blocks(
                            center_block["source_tex"], center_block["start_line"]
                        )
                    )
                    blocks.append(center_block)
                    continue
                block_text = center_block["source_tex"]
                block_start = center_block["start_line"]
                block_end = center_block["end_line"]
                macro_blocks = paragraph_macro_blocks(block_text, block_start)
                item_matches = list(ITEM_RE.finditer(block_text))
                blocks.extend(macro_blocks)
                if item_matches:
                    offsets = [0]
                    for index, char in enumerate(block_text):
                        if char == "\n":
                            offsets.append(index + 1)
                    prefix = block_text[: item_matches[0].start()].strip()
                    if prefix:
                        prefix_end = item_matches[0].start()
                        blocks.append(
                            {
                                "start_line": block_start,
                                "end_line": max(
                                    block_start,
                                    block_start
                                    + sum(offset < prefix_end for offset in offsets)
                                    - 2,
                                ),
                                "source_tex": prefix,
                                "kind_hint": "source_block",
                            }
                        )
                    for item_index, match in enumerate(item_matches):
                        item_end = (
                            item_matches[item_index + 1].start()
                            if item_index + 1 < len(item_matches)
                            else len(block_text)
                        )
                        item_start_line = line_for_offset(
                            block_text, block_start, match.start()
                        )
                        item_end_line = (
                            line_for_offset(block_text, block_start, item_end) - 1
                            if item_index + 1 < len(item_matches)
                            else block_end
                        )
                        blocks.append(
                            {
                                "start_line": item_start_line,
                                "end_line": max(item_start_line, item_end_line),
                                "source_tex": block_text[
                                    match.start() : item_end
                                ].strip(),
                                "kind_hint": "list_item",
                            }
                        )
                else:
                    blocks.extend(
                        split_source_block_on_explicit_par(
                            block_text, block_start, block_end, macro_blocks
                        )
                    )
        start = None
        current = []

    for number, line in enumerate(lines, start=1):
        if not strip_comment(line).strip():
            flush(number - 1)
            continue
        if start is None:
            start = number
        current.append(line)
    flush(len(lines))
    return blocks


def block_for_line(blocks: list[dict[str, Any]], line: int) -> dict[str, Any] | None:
    candidates = [row for row in blocks if row["start_line"] <= line <= row["end_line"]]
    if not candidates:
        # TeX can begin a paragraph on the first token after a macro closes.
        later = [row for row in blocks if row["start_line"] > line]
        return later[0] if later and later[0]["start_line"] - line <= 1 else None
    return min(candidates, key=lambda row: row["end_line"] - row["start_line"])


def unwrap_text_commands(text: str) -> str:
    pattern = re.compile(r"\\([A-Za-z@]+)\*?\{([^{}]*)\}")
    previous = None
    while text != previous:
        previous = text

        def replace(match: re.Match[str]) -> str:
            name, body = match.group(1), match.group(2)
            if name in TEXT_COMMANDS:
                return body
            if name in {"cite", "citep", "citet"}:
                return " [citation] "
            if name in {"ref", "eqref", "pageref", "label", "addcontentsline"}:
                return " "
            return body if TOKEN_RE.search(body) else " "

        text = pattern.sub(replace, text)
    return text


def tex_to_plain(text: str) -> str:
    text = "\n".join(strip_comment(line) for line in text.splitlines())
    text = re.sub(r"\\\[(?:.|\n)*?\\\]", " ", text)
    text = re.sub(
        r"\\begin\{(?:equation\*?|align\*?|gather\*?|multline\*?)\}(?:.|\n)*?"
        r"\\end\{(?:equation\*?|align\*?|gather\*?|multline\*?)\}",
        " ",
        text,
    )
    text = re.sub(r"\\begin\{[^}]+\}(?:\[[^]]*\])?", " ", text)
    text = re.sub(r"\\end\{[^}]+\}", " ", text)
    text = re.sub(r"\$[^$]*\$", " [math] ", text)
    text = ITEM_RE.sub(" ", text)
    text = unwrap_text_commands(text)
    text = re.sub(r"\\[A-Za-z@]+\*?(?:\[[^]]*\])?", " ", text)
    text = re.sub(r"(?:\.\.?/)?(?:[A-Za-z0-9_.-]+/){2,}[A-Za-z0-9_.-]+", " ", text)
    text = text.replace("~", " ").replace("---", "-").replace("--", "-")
    text = re.sub(r"[{}&]", " ", text)
    text = re.sub(r"\\\\", " ", text)
    return " ".join(text.split())


def structural_reason(
    source_tex: str, environments: set[str], kind_hint: str = "source_block"
) -> str | None:
    stripped = source_tex.lstrip()
    if SOURCE_MACHINERY_RE.search(source_tex):
        return "preamble_or_conditional_source_machinery"
    if HEADING_RE.search(source_tex) or HEADING_INTERFACE_RE.search(source_tex):
        return "heading_or_document_structure"
    if any(
        command in source_tex
        for command in (
            "\\tableofcontents",
            "\\maketitle",
            "\\addcontentsline",
            "\\BGSVisualPlacement",
        )
    ):
        return "generated_front_matter"
    if LAYOUT_OR_ASSET_RE.search(source_tex):
        if "\\includegraphics" in source_tex:
            return "image_or_layout_interface"
        if any(token in source_tex for token in ("\\draw", "\\node", "\\path", "\\coordinate")):
            return "visual_node_or_diagram_label"
        return "table_or_layout_interface"
    if any(env in EXCLUDED_ENVIRONMENTS for env in environments):
        if any("tikz" in env for env in environments):
            return "visual_node_or_diagram_label"
        if any(env in {"tabular", "tabular*", "tabularx", "array", "matrix", "pmatrix", "bmatrix", "cases"} for env in environments):
            return "table_or_math_cell"
        if any("bibliography" in env for env in environments) or "\\bibitem" in source_tex:
            return "bibliography_entry"
        return "displayed_mathematics"
    if kind_hint == "reader_macro":
        return None
    if "\\bibitem" in source_tex:
        return "bibliography_entry"
    if stripped.startswith(STRUCTURAL_COMMANDS):
        # A block can contain a heading followed by actual prose only when the
        # author deliberately kept them together. Keep it if enough prose follows.
        plain = tex_to_plain(source_tex)
        heading = HEADING_RE.search(source_tex)
        heading_words = len(TOKEN_RE.findall(heading.group("title"))) if heading else 0
        if len(TOKEN_RE.findall(plain)) <= heading_words + 3:
            return "heading_or_document_structure"
    if re.fullmatch(r"(?:\\(?:begin|end)\{[^}]+\}|\\[A-Za-z@]+\*?(?:\{[^}]*\})?\s*)+", stripped, re.S):
        return "layout_or_environment_structure"
    return None


def generated_contents_pages(document: fitz.Document) -> set[int]:
    pages: set[int] = set()
    started = False
    for page_number, page in enumerate(document, start=1):
        text = " ".join(page.get_text().split())
        if text == "Contents" or text.startswith("Contents "):
            started = True
        if started and (text.startswith("CONTENTS ") or text.startswith("Contents")):
            pages.add(page_number)
            continue
        if started:
            break
    return pages


def token_text(text: str) -> str:
    # tex_to_plain uses [math] as a source-only placeholder. Treating it as a
    # literal word can make short prose beside a display lose to unrelated text.
    return " ".join(
        token.lower()
        for token in MATCH_TOKEN_RE.findall(text)
        if token.lower() != "math"
    )


def ordered_token_coverage(source: str, rendered: str) -> float:
    source_tokens = source.split()
    rendered_tokens = rendered.split()
    if not source_tokens:
        return 0.0
    matcher = SequenceMatcher(None, source_tokens, rendered_tokens, autojunk=False)
    matched = sum(block.size for block in matcher.get_matching_blocks())
    return matched / len(source_tokens)


def opening_token_coverage(source: str, rendered: str, limit: int = 8) -> float:
    source_tokens = source.split()[:limit]
    rendered_tokens = rendered.split()
    if not source_tokens:
        return 0.0
    matcher = SequenceMatcher(None, source_tokens, rendered_tokens, autojunk=False)
    matched = max(
        (block.size for block in matcher.get_matching_blocks() if block.a == 0),
        default=0,
    )
    return matched / len(source_tokens)


def rendered_coverage_fallback(
    document: fitz.Document,
    physical_page: int,
    plain: str,
    search_ahead: int,
) -> dict[str, Any]:
    source_tokens = token_text(plain).split()
    if not source_tokens:
        return {"score": 0.0, "physical_page": physical_page, "bbox": None, "text": ""}
    best = {
        "score": 0.0,
        "physical_page": physical_page,
        "physical_pages": [physical_page],
        "bbox": None,
        "text": "",
        "method": "ordered_token_coverage",
    }
    last_page = min(len(document), physical_page + search_ahead)
    for start_page in range(max(1, physical_page), last_page + 1):
        max_window = 1 if search_ahead > 3 else 3
        for window_size in range(1, max_window + 1):
            end_page = min(len(document), start_page + window_size - 1)
            if end_page > last_page:
                break
            page_text = " ".join(
                document[page_number - 1].get_text(sort=True)
                for page_number in range(start_page, end_page + 1)
            )
            rendered_tokens = token_text(page_text).split()
            matcher = SequenceMatcher(None, source_tokens, rendered_tokens, autojunk=False)
            matched = sum(block.size for block in matcher.get_matching_blocks() if block.size >= 2)
            coverage = matched / max(1, len(source_tokens))
            if coverage > best["score"]:
                best = {
                    "score": round(coverage, 4),
                    "physical_page": start_page,
                    "physical_pages": list(range(start_page, end_page + 1)),
                    "bbox": None,
                    "text": " ".join(page_text.split())[:5000],
                    "method": "ordered_token_coverage",
                }
    return best


def best_rendered_block(
    document: fitz.Document, physical_page: int, plain: str, search_ahead: int = 2
) -> dict[str, Any]:
    source_tokens = token_text(plain)
    if not source_tokens:
        return {"score": 0.0, "physical_page": physical_page, "bbox": None, "text": ""}
    best = {
        "score": 0.0,
        "opening_score": 0.0,
        "physical_page": physical_page,
        "bbox": None,
        "text": "",
    }
    last_page = min(len(document), physical_page + search_ahead)
    for page_number in range(max(1, physical_page), last_page + 1):
        page = document[page_number - 1]
        blocks = [block for block in page.get_text("blocks", sort=True) if str(block[4]).strip()]
        for start in range(len(blocks)):
            combined = ""
            x0, y0, x1, y1 = blocks[start][0], blocks[start][1], blocks[start][2], blocks[start][3]
            for end in range(start, min(start + 3, len(blocks))):
                block = blocks[end]
                combined += " " + str(block[4])
                x0, y0, x1, y1 = min(x0, block[0]), min(y0, block[1]), max(x1, block[2]), max(y1, block[3])
                rendered_tokens = token_text(combined)
                score = SequenceMatcher(None, source_tokens[:1200], rendered_tokens[:1600]).ratio()
                source_set = set(source_tokens.split())
                rendered_set = set(rendered_tokens.split())
                overlap = len(source_set & rendered_set) / max(1, len(source_set))
                local_coverage = ordered_token_coverage(source_tokens, rendered_tokens)
                score = max(local_coverage, 0.65 * score + 0.35 * overlap)
                opening_score = opening_token_coverage(source_tokens, rendered_tokens)
                candidate_key = (opening_score >= 0.5, opening_score, score)
                best_key = (
                    best["opening_score"] >= 0.5,
                    best["opening_score"],
                    best["score"],
                )
                if candidate_key > best_key:
                    best = {
                        "score": round(score, 4),
                        "opening_score": round(opening_score, 4),
                        "physical_page": page_number,
                        "bbox": [round(value, 2) for value in (x0, y0, x1, y1)],
                        "text": " ".join(combined.split()),
                    }
    best["method"] = "opening_anchored_local_block_similarity"
    if best["score"] < 0.35:
        fallback = rendered_coverage_fallback(document, physical_page, plain, search_ahead)
        if fallback["score"] > best["score"]:
            best = fallback
    return best


def inventory_fixture_errors(
    events: list[dict[str, Any]],
    included: list[dict[str, Any]],
    excluded: list[dict[str, Any]],
    visual_stats: dict[str, Any] | None = None,
) -> list[str]:
    errors: list[str] = []
    intro_rows = [row for row in included if row["source_path"].endswith("forensic_introduction.tex")]
    required = {
        (4, None),
        (13, None),
        (20, None),
        (44, "visualcaption"),
        (54, None),
        (58, None),
        (66, None),
        (68, None),
        (75, None),
        (81, None),
        (105, "visualcaption"),
        (114, None),
        (123, None),
        (155, "visualcaption"),
    }
    present = {(row["source_start_line"], row.get("reader_macro")) for row in intro_rows}
    for fixture in sorted(required, key=lambda item: item[0]):
        if fixture not in present:
            errors.append(f"missing introduction prose fixture {fixture}")
    forbidden_lines = {1, 52, 79, 112, *range(134, 149)}
    for row in intro_rows:
        if row["source_start_line"] in forbidden_lines:
            errors.append(
                f"included non-prose introduction fixture at line {row['source_start_line']}"
            )
        if "includegraphics" in row["source_tex"] or "\\node" in row["source_tex"]:
            errors.append(f"{row['paragraph_id']} includes image or TikZ source")
    unresolved = [row for row in excluded if row["reason"] == "source_block_unresolved"]
    if unresolved:
        errors.append(f"{len(unresolved)} hook groups remain source-block unresolved")
    assigned = [number for row in included + excluded for number in row["event_numbers"]]
    expected = [row["number"] for row in events]
    if sorted(assigned) != expected:
        errors.append("hook event numbers are missing, duplicated, or out of range")
    weak = [row["paragraph_id"] for row in included if row["rendered_match"]["score"] < 0.2]
    if weak:
        errors.append(f"{len(weak)} prose rows lack credible rendered evidence: {weak[:12]}")
    structural_leaks: list[str] = []
    for row in included:
        source_tex = row["source_tex"]
        if (
            HEADING_RE.search(source_tex)
            or HEADING_INTERFACE_RE.search(source_tex)
            or any(
                token in source_tex
                for token in (
                    "\\addcontentsline",
                    "\\BGSVisualPlacement",
                    "\\begin{tabular",
                    "\\includegraphics",
                    "\\node",
                    "\\draw",
                )
            )
        ):
            structural_leaks.append(row["paragraph_id"])
    if structural_leaks:
        errors.append(
            f"{len(structural_leaks)} structural rows leaked into prose: "
            f"{structural_leaks[:12]}"
        )
    if visual_stats:
        if visual_stats["errors"]:
            errors.extend(visual_stats["errors"])
        expected = visual_stats["placements"] * 2
        if visual_stats["included_rows"] != expected:
            errors.append(
                "visual placement prose coverage mismatch: "
                f"expected {expected}, found {visual_stats['included_rows']}"
            )
    return errors


def event_groups(
    events: list[dict[str, Any]],
    cross_page_keys: set[tuple[str, int]] | None = None,
) -> Iterable[list[dict[str, Any]]]:
    cross_page_keys = cross_page_keys or set()
    grouped: dict[tuple[str, int, int | None], list[dict[str, Any]]] = defaultdict(list)
    for event in events:
        source_line = (event["source_path"], event["line"])
        rendered_page = None if source_line in cross_page_keys else event["physical_page"]
        grouped[(event["source_path"], event["line"], rendered_page)].append(event)
    return sorted(grouped.values(), key=lambda group: min(row["number"] for row in group))


def append_event_numbers(target: dict[str, Any], group: list[dict[str, Any]]) -> None:
    target["event_numbers"] = sorted(
        {*target["event_numbers"], *(row["number"] for row in group)}
    )
    target["hook_source_lines"] = sorted(
        {*target.get("hook_source_lines", []), *(row["line"] for row in group)}
    )
    target["hook_physical_pages"] = sorted(
        {*target.get("hook_physical_pages", []), *(row["physical_page"] for row in group)}
    )
    target["environments"] = sorted(
        {*target.get("environments", []), *(row["env"] for row in group)}
    )


def _open_pdf(path: Path) -> fitz.Document:
    # Text-only parsing and ledger validation do not require PyMuPDF.
    import fitz

    try:
        return fitz.open(path)
    except fitz.FileDataError as error:
        raise ValueError(str(error)) from error


def inventory(args: argparse.Namespace) -> dict[str, Any]:
    root = args.root.resolve()
    events = parse_parlog(args.parlog, root)
    source_cache: dict[Path, list[dict[str, Any]]] = {}
    document = _open_pdf(args.pdf)
    contents_pages = generated_contents_pages(document)
    hierarchy: dict[str, str | None] = {
        "part": None,
        "chapter": None,
        "section": None,
        "subsection": None,
        "subsubsection": None,
    }
    included: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    seen_blocks: dict[tuple[str, int, int], dict[str, Any]] = {}
    visual_catalog = visual_catalog_entries(args.visual_catalog.resolve())
    visual_placement_keys: set[tuple[str, int]] = set()
    for event in events:
        source = Path(event["source_path"])
        if not source.is_file():
            continue
        blocks = source_cache.setdefault(source, source_blocks(source))
        block = block_for_line(blocks, event["line"])
        if block and VISUAL_PLACEMENT_RE.fullmatch(block["source_tex"].strip()):
            visual_placement_keys.add((event["source_path"], event["line"]))
    grouped_events = list(event_groups(events, visual_placement_keys))
    visual_stats: dict[str, Any] = {
        "catalog_entries": len(visual_catalog),
        "placements": 0,
        "included_rows": 0,
        "errors": [],
    }

    def include_visual_row(
        placement_group: list[dict[str, Any]],
        placement_source: Path,
        placement_line: int,
        visual_id: str,
        prose_kind: str,
        prose: dict[str, Any],
    ) -> None:
        plain = prose["plain_text"]
        words = TOKEN_RE.findall(plain)
        if len(words) < 4:
            visual_stats["errors"].append(
                f"visual {visual_id} {prose_kind} is too short for prose"
            )
            return
        physical_page = placement_group[0]["physical_page"]
        rendered = best_rendered_block(document, physical_page, plain, search_ahead=1)
        row = {
            "schema_version": SCHEMA_VERSION,
            "paragraph_id": f"P{len(included) + 1:05d}",
            "order": len(included) + 1,
            "event_numbers": [item["number"] for item in placement_group],
            "hook_source_lines": sorted({item["line"] for item in placement_group}),
            "hook_physical_pages": sorted(
                {item["physical_page"] for item in placement_group}
            ),
            "source_path": prose["definition_source_path"],
            "source_start_line": prose["source_start_line"],
            "source_end_line": prose["source_end_line"],
            "source_sha256": prose["definition_source_sha256"],
            "occurrence_source_path": str(placement_source),
            "occurrence_source_line": placement_line,
            "physical_page": physical_page,
            "printed_page": placement_group[0]["page"],
            "environments": sorted({item["env"] for item in placement_group}),
            "kind_hint": "visual_reader_prose",
            "reader_macro": (
                "BGSVisualQuestion" if prose_kind == "question" else "BGSVisualAfter"
            ),
            "visual_id": visual_id,
            "visual_prose_kind": prose_kind,
            "owner": dict(hierarchy),
            "source_tex": prose["source_tex"],
            "plain_text": plain,
            "plain_sha256": hashlib.sha256(plain.encode("utf-8")).hexdigest(),
            "word_count": len(words),
            "rendered_match": rendered,
            "epistemic_roles": [],
            "disposition": "pending",
            "rationale": "",
            "issue_codes": [],
            "revised_text": "",
            "meaning_preservation": "",
            "candidate_tex_anchor": prose["candidate_tex_anchor"],
        }
        included.append(row)
        visual_stats["included_rows"] += 1

    for group in grouped_events:
        event = group[0]
        if event["physical_page"] in contents_pages:
            excluded.append(
                {
                    "event_numbers": [row["number"] for row in group],
                    "source_path": event["source_path"],
                    "source_line": event["line"],
                    "physical_page": event["physical_page"],
                    "reason": "generated_table_of_contents_entry",
                }
            )
            continue
        source = Path(event["source_path"])
        if not source.is_file():
            excluded.append(
                {
                    "event_numbers": [row["number"] for row in group],
                    "source_path": str(source),
                    "source_line": event["line"],
                    "physical_page": event["physical_page"],
                    "reason": "source_file_missing",
                }
            )
            continue
        blocks = source_cache.setdefault(source, source_blocks(source))
        block = block_for_line(blocks, event["line"])
        if block is None:
            excluded.append(
                {
                    "event_numbers": [row["number"] for row in group],
                    "source_path": str(source),
                    "source_line": event["line"],
                    "physical_page": event["physical_page"],
                    "reason": "source_block_unresolved",
                }
            )
            continue
        source_tex = block["source_tex"]
        heading = HEADING_RE.search(source_tex)
        if heading:
            kind = heading.group("kind")
            hierarchy[kind] = tex_to_plain(heading.group("title"))
            levels = ["part", "chapter", "section", "subsection", "subsubsection"]
            for later in levels[levels.index(kind) + 1 :]:
                hierarchy[later] = None

        environments = {row["env"] for row in group}
        placement_match = VISUAL_PLACEMENT_RE.fullmatch(source_tex.strip())
        if placement_match:
            visual_id = placement_match.group("visual_id")
            visual_stats["placements"] += 1
            definition = visual_catalog.get(visual_id)
            if definition is None:
                visual_stats["errors"].append(
                    f"active visual placement {visual_id} has no catalog definition"
                )
                excluded.append(
                    {
                        "event_numbers": [row["number"] for row in group],
                        "source_path": str(source),
                        "source_line": event["line"],
                        "physical_page": event["physical_page"],
                        "reason": "visual_placement_definition_missing",
                        "source_excerpt": source_tex,
                    }
                )
                continue
            try:
                question_events, diagram_events, after_events = split_visual_placement_events(
                    sorted(group, key=lambda row: row["number"])
                )
            except ValueError as error:
                visual_stats["errors"].append(f"{visual_id}: {error}")
                excluded.append(
                    {
                        "event_numbers": [row["number"] for row in group],
                        "source_path": str(source),
                        "source_line": event["line"],
                        "physical_page": event["physical_page"],
                        "reason": "visual_placement_event_allocation_failed",
                        "source_excerpt": source_tex,
                    }
                )
                continue
            definition_common = {
                "definition_source_path": definition["definition_source_path"],
                "definition_source_sha256": definition["definition_source_sha256"],
            }
            include_visual_row(
                question_events,
                source,
                event["line"],
                visual_id,
                "question",
                {**definition_common, **definition["question"]},
            )
            excluded.append(
                {
                    "event_numbers": [row["number"] for row in diagram_events],
                    "source_path": str(source),
                    "source_line": event["line"],
                    "physical_page": diagram_events[0]["physical_page"],
                    "reason": "visual_node_or_diagram_label",
                    "source_excerpt": source_tex,
                    "visual_id": visual_id,
                }
            )
            include_visual_row(
                after_events,
                source,
                event["line"],
                visual_id,
                "after",
                {**definition_common, **definition["after"]},
            )
            continue
        reason = structural_reason(source_tex, environments, block.get("kind_hint", "source_block"))
        plain = tex_to_plain(source_tex)
        words = TOKEN_RE.findall(plain)
        if reason is None and len(words) < 4:
            reason = "too_short_to_be_prose_paragraph"
        block_key = (str(source), block["start_line"], block["end_line"])
        if block_key in seen_blocks:
            append_event_numbers(seen_blocks[block_key], group)
            continue
        if reason:
            excluded.append(
                {
                    "event_numbers": [row["number"] for row in group],
                    "source_path": str(source),
                    "source_line": event["line"],
                    "source_start_line": block["start_line"],
                    "source_end_line": block["end_line"],
                    "physical_page": event["physical_page"],
                    "reason": reason,
                    "source_excerpt": source_tex[:500],
                }
            )
            continue
        paragraph_id = f"P{len(included) + 1:05d}"
        rendered = best_rendered_block(
            document,
            event["physical_page"],
            plain,
            search_ahead=20 if block.get("reader_macro") == "caption" else 4,
        )
        row = {
            "schema_version": SCHEMA_VERSION,
            "paragraph_id": paragraph_id,
            "order": len(included) + 1,
            "event_numbers": [item["number"] for item in group],
            "hook_source_lines": sorted({item["line"] for item in group}),
            "hook_physical_pages": sorted({item["physical_page"] for item in group}),
            "source_path": str(source),
            "source_start_line": block["start_line"],
            "source_end_line": block["end_line"],
            "source_sha256": sha256(source),
            "physical_page": event["physical_page"],
            "printed_page": event["page"],
            "environments": sorted(environments),
            "kind_hint": block.get("kind_hint", "source_block"),
            "reader_macro": block.get("reader_macro"),
            "owner": dict(hierarchy),
            "source_tex": source_tex,
            "plain_text": plain,
            "plain_sha256": hashlib.sha256(plain.encode("utf-8")).hexdigest(),
            "word_count": len(words),
            "rendered_match": rendered,
            "epistemic_roles": [],
            "disposition": "pending",
            "rationale": "",
            "issue_codes": [],
            "revised_text": "",
            "meaning_preservation": "",
            "candidate_tex_anchor": "",
        }
        seen_blocks[block_key] = row
        included.append(row)

    document.close()
    args.output_jsonl.parent.mkdir(parents=True, exist_ok=True)
    args.output_jsonl.write_text(
        "".join(json.dumps(row, ensure_ascii=True) + "\n" for row in included),
        encoding="utf-8",
    )
    fixture_errors = inventory_fixture_errors(
        events, included, excluded, visual_stats=visual_stats
    )
    payload = {
        "accepted": not fixture_errors,
        "schema_version": SCHEMA_VERSION,
        "status": (
            "inventory_fixture_validation_passed_dispositions_pending"
            if not fixture_errors
            else "inventory_validation_failed"
        ),
        "baseline": {
            "pdf": str(args.pdf.resolve()),
            "pdf_sha256": sha256(args.pdf),
            "parlog": str(args.parlog.resolve()),
            "parlog_sha256": sha256(args.parlog),
            "pages": len(_open_pdf(args.pdf)),
        },
        "counts": {
            "hook_events": len(events),
            "event_groups": len(grouped_events),
            "auditable_paragraphs": len(included),
            "excluded_groups": len(excluded),
            "excluded_reasons": dict(Counter(row["reason"] for row in excluded)),
            "generated_contents_pages": sorted(contents_pages),
            "low_render_match": sum(row["rendered_match"]["score"] < 0.35 for row in included),
            "visual_catalog_entries": visual_stats["catalog_entries"],
            "active_visual_placements": visual_stats["placements"],
            "visual_reader_prose_rows": visual_stats["included_rows"],
        },
        "ledger": str(args.output_jsonl.resolve()),
        "excluded": excluded,
        "fixture_errors": fixture_errors,
        "certification_boundary": "coverage_inventory_only_not_prose_judgment",
    }
    args.summary_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as error:
                raise ValueError(f"invalid JSONL at line {line_number}: {error}") from error
    return rows


def rows_for_rendered_pages(rows: list[dict[str, Any]], start: int, end: int) -> list[dict[str, Any]]:
    return [
        row
        for row in rows
        if start <= int(row.get("rendered_match", {}).get("physical_page", row["physical_page"])) <= end
    ]


def select_paragraph_ids(
    rows: list[dict[str, Any]], paragraph_ids: list[str] | None
) -> list[dict[str, Any]]:
    if not paragraph_ids:
        return rows
    by_id = {row["paragraph_id"]: row for row in rows}
    if len(set(paragraph_ids)) != len(paragraph_ids):
        raise ValueError("paragraph ID filter contains duplicates")
    missing = [paragraph_id for paragraph_id in paragraph_ids if paragraph_id not in by_id]
    if missing:
        raise ValueError(f"paragraph ID filter is outside the page range: {missing}")
    ordered = [row["paragraph_id"] for row in rows if row["paragraph_id"] in paragraph_ids]
    if ordered != paragraph_ids:
        raise ValueError("paragraph ID filter must follow ledger order")
    return [by_id[paragraph_id] for paragraph_id in paragraph_ids]


def make_packet(args: argparse.Namespace) -> dict[str, Any]:
    if args.end_page < args.start_page or args.end_page - args.start_page > 5:
        raise ValueError("review packets must cover one to six ordered rendered pages")
    rows = select_paragraph_ids(
        rows_for_rendered_pages(load_jsonl(args.ledger), args.start_page, args.end_page),
        args.paragraph_ids,
    )
    document = _open_pdf(args.pdf)
    if args.start_page < 1 or args.end_page > len(document):
        raise ValueError("packet page range is outside the PDF")
    entry_state = (
        args.entry_state.read_text(encoding="utf-8").strip()
        if args.entry_state and args.entry_state.is_file()
        else "Document entry: no prior segment."
    )
    lines = [
        f"# BGS Prose Review Packet: Pages {args.start_page}-{args.end_page}",
        "",
        "## Role Contract",
        "",
        "Codex is supervisor and editor. Claude is a read-only paragraph reviewer.",
        "Do not edit files, run commands, launch agents, or inspect anything outside this packet.",
        "Review every listed paragraph exactly once. The PDF text is context; only listed",
        "paragraph IDs receive prose dispositions.",
        "",
        "## Reader And Meaning Contract",
        "",
        "Target: an educated public reader willing to learn macro-finance but not already",
        "fluent in DSGE notation or repository history. Genre: a source-grounded forensic",
        "research monograph with direct, economical, concrete, calibrated analytical prose.",
        "Preserve every equation, citation, number, assumption, uncertainty, attribution,",
        "reproduction-versus-validation boundary, restricted-model scope, lower-bound result,",
        "identification conclusion, and scientific verdict. Do not imitate a publication.",
        "",
        "For each paragraph, identify its epistemic job and choose exactly one disposition:",
        "`fine`, `revised`, or `unresolved`. A `fine` reason must name the paragraph's actual",
        "actors, statement, inference, or boundary and explain why its architecture is natural.",
        "A `revised` row must provide complete replacement TeX and a meaning-preservation record.",
        "Use `unresolved` only for a concrete source, mathematical, or human decision blocker.",
        "Do not use readability scores, keyword counts, or generic reasons as verdicts.",
        "",
        "Useful role labels: `fact`, `source_claim`, `mechanism`, `derivation`, `inference`,",
        "`uncertainty`, `judgment`, `qualification`, `definition`, `navigation`.",
        "Useful issue codes: `abstract_actor`, `finding_buried`, `epistemic_blur`,",
        "`administrative_register`, `defensive_qualification`, `repeated_boundary`,",
        "`self_reference`, `modifier_stack`, `nominalization`, `vague_referent`,",
        "`unnatural_cadence`, `overcompressed`, `mixed_metaphor`.",
        "",
        "## Continuity",
        "",
        f"Entry state carried from the prior segment: {entry_state}",
        "",
        "## Rendered PDF Context",
        "",
    ]
    for page_number in range(args.start_page, args.end_page + 1):
        page_text = document[page_number - 1].get_text(sort=True).strip()
        lines.extend([f"### Physical page {page_number}", "", "```text", page_text, "```", ""])
    document.close()
    lines.extend(["## Paragraphs", ""])
    for row in rows:
        owner = " > ".join(
            value
            for value in (
                row["owner"].get("part"),
                row["owner"].get("chapter"),
                row["owner"].get("section"),
                row["owner"].get("subsection"),
                row["owner"].get("subsubsection"),
            )
            if value
        ) or "front matter"
        rendered_page = row["rendered_match"].get("physical_page", row["physical_page"])
        lines.extend(
            [
                f"### {row['paragraph_id']}",
                "",
                f"Rendered page: {rendered_page}; source: `{row['source_path']}:{row['source_start_line']}`",
                f"Owner: {owner}",
                "",
                "```tex",
                row["source_tex"],
                "```",
                "",
            ]
        )
    expected_ids = [row["paragraph_id"] for row in rows]
    lines.extend(
        [
            "## Required Output",
            "",
            "Return one JSON object and no Markdown. Use this exact shape:",
            "",
            "```json",
            "{",
            f'  "segment_id": "pages_{args.start_page:03d}_{args.end_page:03d}",',
            '  "entry_state": "repeat the supplied entry state verbatim",',
            '  "segment_reading_notes": "specific account of the argument across these pages",',
            '  "exit_state": "what the reader now knows at this exact boundary",',
            '  "next_question": "the live question carried into the next segment",',
            '  "paragraphs": [',
            "    {",
            '      "paragraph_id": "P00001",',
            '      "epistemic_roles": ["fact", "source_claim"],',
            '      "disposition": "fine",',
            '      "rationale": "paragraph-specific reason of at least twelve words",',
            '      "issue_codes": [],',
            '      "revised_tex": "",',
            '      "meaning_preservation": ""',
            "    }",
            "  ]",
            "}",
            "```",
            "",
            f"Expected paragraph IDs, in order: `{json.dumps(expected_ids)}`",
            "",
            "Do not omit or add IDs. For `fine`, leave revision fields empty. For `revised`,",
            "supply the complete replacement TeX and explicitly list the preserved facts,",
            "citations, equations, numbers, attribution, inference, judgment, and boundaries",
            "that apply. End after the JSON object.",
        ]
    )
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "accepted": True,
        "packet": str(args.output_md.resolve()),
        "pages": [args.start_page, args.end_page],
        "paragraphs": len(rows),
        "paragraph_ids": expected_ids,
        "packet_sha256": sha256(args.output_md),
    }


def parse_json_object(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8").strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.S)
        if not match:
            raise ValueError(f"no JSON object found in {path}")
        return json.loads(match.group(0))


def validate_review(args: argparse.Namespace) -> dict[str, Any]:
    inventory_rows = select_paragraph_ids(
        rows_for_rendered_pages(load_jsonl(args.ledger), args.start_page, args.end_page),
        args.paragraph_ids,
    )
    expected_ids = [row["paragraph_id"] for row in inventory_rows]
    baseline_by_id = {row["paragraph_id"]: row for row in inventory_rows}
    review = parse_json_object(args.review_json)
    errors: list[str] = []
    reviewed = review.get("paragraphs")
    if not isinstance(reviewed, list):
        errors.append("paragraphs is not a list")
        reviewed = []
    actual_ids = [row.get("paragraph_id") for row in reviewed if isinstance(row, dict)]
    if actual_ids != expected_ids:
        errors.append("review paragraph IDs do not exactly match the packet order")
    if len(TOKEN_RE.findall(str(review.get("segment_reading_notes", "")))) < 20:
        errors.append("segment_reading_notes is missing or too weak")
    if len(TOKEN_RE.findall(str(review.get("exit_state", "")))) < 8:
        errors.append("exit_state is missing or too weak")
    if len(TOKEN_RE.findall(str(review.get("next_question", "")))) < 5:
        errors.append("next_question is missing or too weak")
    allowed_roles = {
        "fact", "source_claim", "mechanism", "derivation", "inference",
        "uncertainty", "judgment", "qualification", "definition", "navigation",
    }
    rationale_counts: Counter[str] = Counter()
    for row in reviewed:
        if not isinstance(row, dict):
            errors.append("review contains a non-object paragraph row")
            continue
        paragraph_id = row.get("paragraph_id", "unknown")
        roles = row.get("epistemic_roles")
        if not isinstance(roles, list) or not roles or any(role not in allowed_roles for role in roles):
            errors.append(f"{paragraph_id} has missing or invalid epistemic roles")
        disposition = row.get("disposition")
        if disposition not in {"fine", "revised", "unresolved"}:
            errors.append(f"{paragraph_id} has invalid disposition")
        rationale = " ".join(str(row.get("rationale", "")).split())
        if len(TOKEN_RE.findall(rationale)) < 12:
            errors.append(f"{paragraph_id} rationale has fewer than twelve words")
        rationale_counts[rationale.lower()] += 1
        issue_codes = row.get("issue_codes")
        if not isinstance(issue_codes, list):
            errors.append(f"{paragraph_id} issue_codes is not a list")
        revised_tex = str(row.get("revised_tex", "")).strip()
        preservation = str(row.get("meaning_preservation", "")).strip()
        if disposition == "fine" and (revised_tex or issue_codes):
            errors.append(f"{paragraph_id} fine row has revision content or issue codes")
        if disposition == "revised":
            if len(TOKEN_RE.findall(revised_tex)) < 4:
                errors.append(f"{paragraph_id} revised_tex is missing or too weak")
            if len(TOKEN_RE.findall(preservation)) < 10:
                errors.append(f"{paragraph_id} meaning_preservation is missing or too weak")
            baseline = baseline_by_id.get(paragraph_id, {})
            for command in re.findall(r"\\(?:cite\w*|ref|eqref|label)\{[^{}]+\}", baseline.get("source_tex", "")):
                if command not in revised_tex:
                    errors.append(f"{paragraph_id} revision drops protected command {command}")
            for number in re.findall(r"(?<![A-Za-z])[-+]?\d+(?:[.,]\d+)*(?:\\?%|\s*pp)?", baseline.get("source_tex", "")):
                if number not in revised_tex:
                    errors.append(f"{paragraph_id} revision may drop protected number {number}")
        if disposition == "unresolved" and not issue_codes:
            errors.append(f"{paragraph_id} unresolved row lacks a concrete issue code")
    for rationale, count in rationale_counts.items():
        if rationale and count > 1:
            errors.append(f"stock rationale repeats {count} times: {rationale[:120]}")
    return {
        "accepted": not errors,
        "review": str(args.review_json.resolve()),
        "review_sha256": sha256(args.review_json),
        "pages": [args.start_page, args.end_page],
        "paragraphs": len(reviewed),
        "dispositions": dict(Counter(row.get("disposition") for row in reviewed if isinstance(row, dict))),
        "errors": errors[:500],
    }


def validate(args: argparse.Namespace) -> dict[str, Any]:
    rows = load_jsonl(args.ledger)
    errors: list[str] = []
    expected_ids = [f"P{index:05d}" for index in range(1, len(rows) + 1)]
    if [row.get("paragraph_id") for row in rows] != expected_ids:
        errors.append("paragraph IDs are not contiguous and ordered")
    allowed = {"fine", "revised", "unresolved"}
    rationale_occurrences: dict[str, list[str]] = defaultdict(list)
    source_keys: set[tuple[Any, ...]] = set()
    for row in rows:
        paragraph_id = row.get("paragraph_id", "unknown")
        key = (
            row.get("source_path"),
            row.get("source_start_line"),
            row.get("source_end_line"),
            row.get("physical_page"),
        )
        if key in source_keys:
            errors.append(f"{paragraph_id} duplicates a source/page paragraph key")
        source_keys.add(key)
        if row.get("disposition") not in allowed:
            errors.append(f"{paragraph_id} has pending or invalid disposition")
        rationale = " ".join(str(row.get("rationale", "")).split())
        if len(TOKEN_RE.findall(rationale)) < 8:
            errors.append(f"{paragraph_id} rationale is too short or missing")
        rationale_occurrences[rationale.lower()].append(paragraph_id)
        if not row.get("epistemic_roles"):
            errors.append(f"{paragraph_id} lacks epistemic-role judgment")
        if row.get("rendered_match", {}).get("score", 0) < 0.2:
            errors.append(f"{paragraph_id} lacks credible rendered-text mapping")
        if row.get("disposition") == "revised":
            for field in ("revised_text", "meaning_preservation", "candidate_tex_anchor"):
                if len(TOKEN_RE.findall(str(row.get(field, "")))) < 4:
                    errors.append(f"{paragraph_id}.{field} is missing or too weak")
        if row.get("disposition") == "unresolved" and not row.get("issue_codes"):
            errors.append(f"{paragraph_id} unresolved row lacks issue code")
    repeat_threshold = max(4, len(rows) // 100)
    for rationale, paragraph_ids in rationale_occurrences.items():
        if rationale and len(paragraph_ids) > repeat_threshold:
            errors.append(
                f"stock rationale repeats across {len(paragraph_ids)} paragraphs: {paragraph_ids[:8]}"
            )
    return {
        "accepted": not errors,
        "schema_version": SCHEMA_VERSION,
        "ledger": str(args.ledger.resolve()),
        "ledger_sha256": sha256(args.ledger),
        "counts": {
            "paragraphs": len(rows),
            "dispositions": dict(Counter(row.get("disposition") for row in rows)),
            "errors": len(errors),
        },
        "certification": (
            "paragraph_dispositions_complete_process_evidence_only"
            if not errors
            else "incomplete"
        ),
        "errors": errors[:500],
    }


def report(args: argparse.Namespace) -> dict[str, Any]:
    rows = load_jsonl(args.ledger)
    validation_args = argparse.Namespace(ledger=args.ledger)
    validation = validate(validation_args)
    lines = [
        "# BGS Whole-Document Natural Analytical Prose Audit",
        "",
        f"Ledger: `{args.ledger.resolve()}`",
        f"Ledger SHA-256: `{sha256(args.ledger)}`",
        f"Paragraph rows: {len(rows)}",
        f"Validation: `{'pass' if validation['accepted'] else 'fail'}`",
        "",
        "This report lists every auditable rendered prose paragraph. It does not",
        "treat author review, model review, or validation as human acceptance.",
        "",
        "## Counts",
        "",
    ]
    for name, count in sorted(Counter(row.get("disposition") for row in rows).items()):
        lines.append(f"- `{name}`: {count}")
    lines.extend(
        [
            "",
            "## Paragraph Ledger",
            "",
            "| ID | Physical page | Owner | Source | Roles | Disposition | Reason | Revision |",
            "| --- | ---: | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for row in rows:
        owner = next(
            (row["owner"].get(kind) for kind in ("subsubsection", "subsection", "section", "chapter", "part") if row["owner"].get(kind)),
            "front matter",
        )
        source = f"{Path(row['source_path']).name}:{row['source_start_line']}"
        roles = ", ".join(row.get("epistemic_roles", []))
        reason = " ".join(str(row.get("rationale", "")).split()).replace("|", "\\|")
        revision = " ".join(str(row.get("revised_text", "")).split()).replace("|", "\\|")
        lines.append(
            f"| {row['paragraph_id']} | {row['physical_page']} | {owner} | `{source}` | "
            f"{roles} | `{row.get('disposition')}` | {reason} | {revision} |"
        )
    args.output_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"accepted": validation["accepted"], "output": str(args.output_md), "paragraphs": len(rows)}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    inv = subparsers.add_parser("inventory")
    inv.add_argument("--parlog", type=Path, required=True)
    inv.add_argument("--pdf", type=Path, required=True)
    inv.add_argument("--root", type=Path, required=True)
    inv.add_argument("--visual-catalog", type=Path, required=True)
    inv.add_argument("--output-jsonl", type=Path, required=True)
    inv.add_argument("--summary-json", type=Path, required=True)
    val = subparsers.add_parser("validate")
    val.add_argument("--ledger", type=Path, required=True)
    rep = subparsers.add_parser("report")
    rep.add_argument("--ledger", type=Path, required=True)
    rep.add_argument("--output-md", type=Path, required=True)
    packet = subparsers.add_parser("make-packet")
    packet.add_argument("--ledger", type=Path, required=True)
    packet.add_argument("--pdf", type=Path, required=True)
    packet.add_argument("--start-page", type=int, required=True)
    packet.add_argument("--end-page", type=int, required=True)
    packet.add_argument("--entry-state", type=Path)
    packet.add_argument("--paragraph-ids", nargs="+")
    packet.add_argument("--output-md", type=Path, required=True)
    review = subparsers.add_parser("validate-review")
    review.add_argument("--ledger", type=Path, required=True)
    review.add_argument("--review-json", type=Path, required=True)
    review.add_argument("--start-page", type=int, required=True)
    review.add_argument("--end-page", type=int, required=True)
    review.add_argument("--paragraph-ids", nargs="+")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "inventory":
            result = inventory(args)
        elif args.command == "validate":
            result = validate(args)
        elif args.command == "report":
            result = report(args)
        elif args.command == "make-packet":
            result = make_packet(args)
        else:
            result = validate_review(args)
    except (OSError, ValueError, KeyError, ImportError) as error:
        result = {"accepted": False, "errors": [str(error)]}
    console_result = dict(result)
    if args.command == "inventory":
        console_result.pop("excluded", None)
    print(json.dumps(console_result, indent=2))
    return 0 if result.get("accepted", True) else 1


if __name__ == "__main__":
    sys.exit(main())
