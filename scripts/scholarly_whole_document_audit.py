#!/usr/bin/env python3
"""Build and validate evidence for a whole-document scholarly readability pass.

The validator checks exhaustive, hash-bound process evidence. It deliberately
does not score prose or certify readability, mathematical truth, or source truth.
"""

from __future__ import annotations

import argparse
import bisect
import gzip
import hashlib
import json
import re
import struct
import subprocess
import sys
from pathlib import Path
from typing import Any


SCHEMA_VERSION = "scholarly_whole_document_audit.v2"
HEADING_RE = re.compile(
    r"^\s*\\(?P<kind>part|chapter|section|subsection|subsubsection|paragraph)(?P<star>\*)?"
    r"(?:\[(?P<short>[^\]]*)\])?\{(?P<title>.*)\}\s*(?:%.*)?$"
)
BEGIN_EQUATION_RE = re.compile(r"\\begin\{(?P<kind>equation\*?|align\*?|gather\*?|multline\*?)\}")
END_EQUATION_RE = re.compile(r"\\end\{(?P<kind>equation\*?|align\*?|gather\*?|multline\*?)\}")
DISPLAY_OPEN_RE = re.compile(r"^\s*\\\[\s*$")
DISPLAY_CLOSE_RE = re.compile(r"^\s*\\\]\s*$")
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
INLINE_PARAGRAPH_RE = re.compile(r"^\s*\\paragraph(?P<star>\*)?\{(?P<title>[^{}]*)\}(?P<rest>.*)$")
INPUT_RE = re.compile(r"^\s*\\(?:input|include)\{([^}]+)\}")
CLAIM_SCOPES = {
    "not_reviewed",
    "structurally_reviewed",
    "diagnosis_complete",
    "author_repaired_and_regressed_independent_reader_pending",
    "independent_reader_complete_pi_pending",
    "human_accepted",
}
ANTI_LOCAL_TESTS = ("removal", "swap", "entry", "exit", "promise", "distinct_contribution")
GLOBAL_AUDITS = (
    "contradiction",
    "repeated_introduction",
    "terminology_drift",
    "promise_payoff",
    "introduction_conclusion",
)
MECHANISM_EQUATION_FIELDS = (
    "reader_need",
    "role",
    "definitions_and_timing",
    "assumptions",
    "plain_language_meaning",
    "establishes",
    "cannot_establish",
    "source_anchor",
    "limiting_case_or_sign_intuition",
    "next_connection",
    "evidence_anchor",
)
PLACEHOLDER_PATTERNS = (
    re.compile(r"^The reader arrives at .+ after the preceding argument unit and its stated open question\.?$", re.I),
    re.compile(r"^What does .+ add that the preceding unit could not establish\??$", re.I),
    re.compile(r"^This unit advances its parent by making the role of .+ explicit rather than leaving it as an independent paper summary\.?$", re.I),
    re.compile(r"^The unit contributes its source-grounded object, boundary, or comparison to the cumulative argument at pages? .+\.?$", re.I),
    re.compile(r"^What specific unresolved question does .+ leave for the next unit\??$", re.I),
    re.compile(r"^What unresolved question does pages? .+ make concrete, and what evidence is needed next\??$", re.I),
    re.compile(r"^Why must the argument continue after page .+ rather than stop at the current source or checkpoint\??$", re.I),
    re.compile(r"^This display connects the .+ mechanism, measurement object, or empirical estimand to its surrounding claim\.?$", re.I),
    re.compile(r"^Definition, identity, equilibrium condition, estimator, or source-grounded local restatement as stated in the adjacent prose; not independently re-derived in this diagnosis\.?$", re.I),
    re.compile(r"^The adjacent text states the assumptions that control interpretation; no unstated assumption is promoted by this review\.?$", re.I),
    re.compile(r"^The relation states the quantitative mapping used by its argument unit at page .+, with its direction and target explained nearby\.?$", re.I),
    re.compile(r"^Only the source or local relation named by the unit, not the broader causal or structural claim rejected by its boundary text\.?$", re.I),
    re.compile(r"^Identification, empirical truth, model equivalence, scientific correctness, or project benchmark choice by itself\.?$", re.I),
    re.compile(r"^The adjacent prose supplies the relevant sign, limiting case, timing, or comparison where available; otherwise that deeper mathematical check remains not checked\.?$", re.I),
    re.compile(r"^The following prose states which next evidence or object follows from the display\.?$", re.I),
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _scholarly_text_error(value: Any) -> str | None:
    """Reject empty, token, and known title-substitution evidence.

    This is deliberately a narrow veto. Passing it does not certify that a
    judgment is insightful; it prevents boilerplate known to have impersonated
    whole-document review from satisfying the evidence schema.
    """
    if not _nonempty(value):
        return "must be substantive"
    text = " ".join(value.split())
    if len(re.findall(r"[A-Za-z0-9]+", text)) < 5:
        return "is too short to preserve a scholarly judgment"
    if any(pattern.fullmatch(text) for pattern in PLACEHOLDER_PATTERNS):
        return "is a known title-substitution or generic evidence template"
    return None


def _duplicate_evidence_errors(
    rows: list[tuple[str, dict[str, Any]]], fields: tuple[str, ...], *, label: str
) -> list[str]:
    """Flag one stock sentence reused as evidence across many distinct rows."""
    errors: list[str] = []
    threshold = max(4, len(rows) // 10)
    for field in fields:
        occurrences: dict[str, list[str]] = {}
        for row_id, row in rows:
            value = row.get(field)
            if _nonempty(value):
                normalized = " ".join(value.lower().split())
                occurrences.setdefault(normalized, []).append(row_id)
        for repeated_ids in occurrences.values():
            if len(repeated_ids) > threshold:
                errors.append(
                    f"{label}.{field} repeats identical evidence across {len(repeated_ids)} rows; "
                    "whole-document judgments must be unit-specific"
                )
    return errors


def _slug(value: str) -> str:
    plain = re.sub(r"\\[A-Za-z@]+\*?(?:\{([^{}]*)\})?", lambda match: match.group(1) or "", value)
    plain = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")
    return plain[:42] or "untitled"


def _stable_id(kind: str, hierarchy: list[str], title: str, occurrence: int = 1) -> str:
    key = "|".join([kind, *hierarchy, title, str(occurrence)])
    return f"{kind}-{_slug(title)}-{hashlib.sha1(key.encode('utf-8')).hexdigest()[:8]}"


def _resolve_include(parent: Path, raw: str) -> Path:
    candidate = (parent / raw).resolve()
    if candidate.suffix:
        return candidate
    return candidate.with_suffix(".tex")


def _source_files(entry: Path) -> list[Path]:
    ordered: list[Path] = []
    visiting: set[Path] = set()

    def visit(path: Path) -> None:
        path = path.resolve()
        if path in visiting:
            raise ValueError(f"recursive TeX include: {path}")
        if path in ordered:
            return
        if not path.is_file():
            raise FileNotFoundError(path)
        visiting.add(path)
        ordered.append(path)
        for line in path.read_text(encoding="utf-8").splitlines():
            match = INPUT_RE.match(line)
            if match:
                include = _resolve_include(path.parent, match.group(1))
                if include.is_file():
                    visit(include)
        visiting.remove(path)

    visit(entry)
    return ordered


def _conditional_value(line: str, env: dict[str, str]) -> bool | None:
    """Evaluate the bounded conditional subset used by the BGS render route."""
    stripped = line.strip()
    if stripped.startswith(r"\iffalse"):
        return False
    if stripped.startswith(r"\iftrue"):
        return True
    match = re.match(r"\\ifdefined\\([A-Za-z@]+)", stripped)
    if match:
        return match.group(1) in env
    match = re.match(r"\\ifnum\\([A-Za-z@]+)\s*=\s*(-?\d+)", stripped)
    if match:
        return env.get(match.group(1)) == match.group(2)
    match = re.match(r"\\if([A-Za-z@]+)\s*$", stripped)
    if match and match.group(1) in env:
        return env[match.group(1)] in {"1", "true"}
    # Unknown conditionals occur inside macro definitions. Treating them as
    # active preserves balanced source scanning without claiming TeX semantics.
    if stripped.startswith(r"\if"):
        return True
    return None


def _update_definitions(line: str, env: dict[str, str]) -> None:
    undefined = re.match(r"\s*\\let\\([A-Za-z@]+)\\undefined\s*$", line)
    if undefined:
        env.pop(undefined.group(1), None)
        return
    match = re.match(r"\s*\\def\\([A-Za-z@]+)(?:\s*\{([^}]*)\})?", line)
    if match:
        env[match.group(1)] = match.group(2) or ""
        return
    match = re.match(r"\s*\\([A-Za-z@]+)(true|false)\s*$", line)
    if match:
        env[match.group(1)] = "1" if match.group(2) == "true" else "0"


_DISPATCH_WINDOWS = {
    "bgsrenderpartiiisourcecompact": (
        "BGSORIGINALPARTIIISOURCECOMPACTSTART",
        "BGSORIGINALPARTIIIEND",
    ),
    "bgsrenderpartiiiscalarconcordance": (
        "BGSORIGINALPARTIIISCALARCONCORDANCESTART",
        "BGSORIGINALPARTIIISCALARCONCORDANCEEND",
    ),
    "bgsrenderpartiidetails": ("BGSORIGINALPARTIISTART", "BGSORIGINALPARTIIEND"),
    "bgsrenderpartiiidetails": ("BGSORIGINALPARTIIISTART", "BGSORIGINALPARTIIIEND"),
    "bgsrenderpydsgeissues": ("BGSORIGINALPYDSGESTART", "BGSORIGINALPYDSGEEND"),
    "bgsrenderpartvdetails": ("BGSORIGINALPYDSGEEND", "BGSRENDERPARTVDETAILSEND"),
    "bgsrenderpartsvviarchive": ("BGSORIGINALPARTSVVISTART", "BGSORIGINALPARTSVVIEND"),
    "bgsrenderpartsiithreearchive": ("BGSORIGINALPARTSSTART", "BGSORIGINALPARTSEND"),
}


def _dispatch_window(path: Path, env: dict[str, str]) -> tuple[int, int] | None:
    """Return the token interval selected by the source's marker dispatcher.

    Several BGS archive wrappers share one large TeX file and use a macro that
    consumes everything up to a named start marker, then stops at an end marker
    defined as ``\\endinput``.  Scanning the raw file would count all of those
    mutually exclusive branches.  The bounded walker models the selected token
    interval directly; the ordinary route remains ``None`` and is scanned with
    the conditional subset below.
    """
    selected = next((pair for flag, pair in _DISPATCH_WINDOWS.items() if flag in env), None)
    if selected is None:
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    start_marker, end_marker = selected
    # The dispatcher definitions at the top repeat the marker names.  The
    # actual source interval occurs in the body after the preamble.
    start = next((i for i, line in enumerate(lines) if i > 100 and line.strip() == rf"\{start_marker}"), None)
    end = next((i for i, line in enumerate(lines[start + 1 :], start + 1) if line.strip() == rf"\{end_marker}"), None) if start is not None else None
    if start is None and end is None:
        return None
    if start is None or end is None or end <= start:
        raise ValueError(f"incomplete dispatch markers {start_marker}/{end_marker} in {path}")
    return start + 1, end


def _active_source_lines(entry: Path) -> tuple[list[tuple[Path, int, str]], list[Path]]:
    """Expand active inputs while skipping `\\iffalse` archival branches."""
    lines: list[tuple[Path, int, str]] = []
    files: list[Path] = []
    stack: set[Path] = set()
    visited: set[tuple[Path, tuple[tuple[str, str], ...], int]] = set()

    root = entry.resolve().parent

    def resolve_input(parent: Path, raw: str) -> Path:
        # TeX resolves namespace-qualified inputs from the compilation cwd,
        # while unqualified local inputs are naturally relative to the source.
        candidate = _resolve_include(root, raw)
        if candidate.is_file():
            return candidate
        return _resolve_include(parent, raw)

    def visit(path: Path, env: dict[str, str]) -> None:
        path = path.resolve()
        if path in stack:
            raise ValueError(f"recursive TeX include: {path}")
        # The same archive file is intentionally included under several live
        # reader routes.  Preserve every route selector in the visit key;
        # otherwise a prior detailed visit can suppress a later compact route
        # and make the source inventory disagree with the rendered TOC.
        route_key = tuple(
            sorted(
                (key, value)
                for key, value in env.items()
                if key in _DISPATCH_WINDOWS
                or key.startswith("bgsrender")
                or key in {"bgscontinuousflag", "bgschapterbodyrepairflag", "bgscompanionflag"}
            )
        )
        visit_key = (path, route_key, len(lines))
        if visit_key in visited:
            return
        if not path.is_file():
            raise FileNotFoundError(path)
        stack.add(path)
        visited.add(visit_key)
        files.append(path)
        frames: list[tuple[bool, bool]] = []
        groups: list[dict[str, str]] = []
        active = True
        stop_on_dispatch = False
        source_lines = path.read_text(encoding="utf-8").splitlines()
        window = _dispatch_window(path, env)
        for number, line in enumerate(source_lines, 1):
            if window is not None and not (window[0] <= number - 1 < window[1]):
                continue
            condition = _conditional_value(line, env)
            if condition is not None:
                frames.append((active, condition))
                active = active and condition
                continue
            stripped = line.strip()
            if stripped == r"\else":
                if frames:
                    parent, condition = frames[-1]
                    active = parent and not condition
                continue
            if stripped == r"\fi":
                if frames:
                    parent, _ = frames.pop()
                    active = parent
                continue
            if not active:
                continue
            if stripped == r"\begingroup":
                groups.append(dict(env))
                continue
            if stripped == r"\endgroup":
                if groups:
                    env.clear()
                    env.update(groups.pop())
                continue
            if stripped := line.strip():
                if stripped == r"\bgsoriginaldispatch" and stop_on_dispatch:
                    break
                if re.match(r"\\def\\BGS[A-Za-z@]+\{\\endinput\}", stripped):
                    stop_on_dispatch = True
            _update_definitions(line, env)
            match = INPUT_RE.match(line)
            if match:
                include = resolve_input(path.parent, match.group(1))
                if include.is_file():
                    visit(include, env)
            else:
                lines.append((path, number, line))
        stack.remove(path)

    visit(entry, {"bgscontinuousflag": "1", "bgschapterbodyrepairflag": "1"})
    return lines, files


def _source_tree_sha256(entry: Path) -> str:
    """Hash the active expanded TeX source, not only its wrapper file.

    Long documents commonly keep a stable wrapper while changing included body
    files.  Binding only the wrapper would make a real reader-facing repair look
    unchanged and would not detect an included-file edit after regression.
    Basenames and source line numbers preserve expansion boundaries without
    making the digest depend on the absolute workspace location.
    """
    entry = entry.resolve()
    lines, _ = _active_source_lines(entry)
    digest = hashlib.sha256()
    for path, line_number, line in lines:
        resolved = path.resolve()
        if resolved == entry:
            relative = Path("__ENTRY__.tex")
        else:
            try:
                relative = resolved.relative_to(entry.parent)
            except ValueError:
                relative = Path(path.name)
        digest.update(str(relative).encode("utf-8"))
        digest.update(b"\0")
        digest.update(str(line_number).encode("ascii"))
        digest.update(b"\0")
        digest.update(line.encode("utf-8"))
        digest.update(b"\n")
    return digest.hexdigest()


def _brace_argument(line: str, start: int) -> tuple[str, int]:
    if start >= len(line) or line[start] != "{":
        raise ValueError("brace argument does not start with {")
    depth = 0
    for index in range(start, len(line)):
        if line[index] == "{" and (index == 0 or line[index - 1] != "\\"):
            depth += 1
        elif line[index] == "}" and (index == 0 or line[index - 1] != "\\"):
            depth -= 1
            if depth == 0:
                return line[start + 1 : index], index + 1
    raise ValueError("unterminated brace argument")


def _toc_rows(toc_path: Path) -> list[dict[str, Any]]:
    if not toc_path.is_file():
        return []
    rows: list[dict[str, Any]] = []
    for line in toc_path.read_text(encoding="utf-8").splitlines():
        marker = "\\contentsline {"
        if not line.startswith(marker):
            continue
        cursor = len("\\contentsline ")
        try:
            kind, cursor = _brace_argument(line, cursor)
            title, cursor = _brace_argument(line, cursor)
            page, _ = _brace_argument(line, cursor)
        except ValueError:
            continue
        if kind in {"part", "chapter", "section", "subsection", "subsubsection", "paragraph"}:
            # Keep chapters distinct from Parts.  The hierarchy validator uses
            # these rows to bind included-file headings to rendered pages.
            rows.append({"kind": kind, "title": title, "printed_page": page})
    return rows


def _pdf_page_texts(pdf: Path) -> list[str]:
    """Extract one text string per physical PDF page for route anchoring."""
    try:
        completed = subprocess.run(
            ["pdftotext", "-layout", str(pdf), "-"],
            check=True,
            capture_output=True,
            text=True,
            timeout=120,
        )
    except (FileNotFoundError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return []
    return completed.stdout.split("\f")[:-1]


def _plain_title(value: str) -> str:
    value = _clean_heading_title(value).lower()
    value = re.sub(r"^[ivxlcdm]+(?=[a-z])", "", value)
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def _physical_page_for_title(title: str, pages: list[str], start: int) -> int | None:
    target = _plain_title(title)
    if not target:
        return None
    words = target.split()
    for index in range(max(0, start), len(pages)):
        candidate = _plain_title(pages[index])
        if target in candidate or (len(words) >= 4 and all(word in candidate for word in words[:4])):
            return index + 1
    return None


def _printed_to_physical(page: str, *, pdf_page_count: int | None = None) -> int | None:
    roman = {"i": 2, "ii": 3, "iii": 4, "iv": 5, "v": 6, "vi": 7, "vii": 8, "viii": 9, "ix": 10, "x": 11, "xi": 12, "xii": 13, "xiii": 14, "xiv": 15, "xv": 16, "xvi": 17, "xvii": 18}
    if page in roman:
        return roman[page]
    try:
        return int(page) + (18 if pdf_page_count and pdf_page_count > 100 else 0)
    except ValueError:
        return None


def _clean_heading_title(value: str) -> str:
    """Normalize the small title macro subset used in `.toc` headings."""
    value = re.sub(r"\\numberline\s*\{[^}]*\}", "", value)
    value = re.sub(r"\\hspace\*?\s*\{[^{}]*\}", "", value)
    value = re.sub(r"\\(?:protect|ignorespaces|unskip)\b", "", value)
    value = re.sub(
        r"\\(?:texttt|textbf|emph|texorpdfstring)\s*\{([^{}]*)\}",
        lambda match: match.group(1),
        value,
    )
    value = re.sub(r"\\[A-Za-z@]+(?:\s*\{([^{}]*)\})?", lambda match: match.group(1) or "", value)
    value = re.sub(r"\s+\$", "$", value)
    return " ".join(value.split()).strip()


def _toc_title_matches(source_title: str, toc_title: str) -> bool:
    """Match a source heading to a `.toc` title without numbering artifacts."""
    source = _clean_heading_title(source_title)
    target = _clean_heading_title(toc_title)
    normalized = lambda value: re.sub(
        r"^\s*(?:\d+(?:\.\d+)*|[IVX]+)\s+", "", re.sub(r"\s+", " ", value.lower()).strip()
    )
    return normalized(source) == normalized(target) or normalized(source) == normalized(re.sub(r"^[IVX]+\s*", "", target))


PROSE_COMMAND_RE = re.compile(
    r"\\(?:caption|visualcaption|BGSVisualAfter|readerbox|wherebox|gentleaside|partopening|scenequestion|sceneturn)\s*\{"
)
ENVIRONMENT_RE = re.compile(r"\\(?P<operation>begin|end)\{(?P<name>[^}]+)\}")


def _plain_source_text(lines: list[str]) -> str:
    """Return a compact witness text without pretending TeX is a renderer."""
    text = " ".join(line.strip() for line in lines)
    text = re.sub(r"%.*", "", text)
    text = re.sub(r"\\(?:label|ref|eqref|cite|hyperref)\s*(?:\[[^]]*\])?\s*\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\[A-Za-z@]+\*?(?:\s*\[[^]]*\])?", " ", text)
    text = re.sub(r"[{}]", " ", text)
    return " ".join(text.split())


def _command_arguments(text: str, command: str) -> list[str]:
    match = re.search(rf"\\{re.escape(command)}\b", text)
    if not match:
        return []
    cursor = match.end()
    arguments: list[str] = []
    while cursor < len(text):
        while cursor < len(text) and (text[cursor].isspace() or text[cursor] == "%"):
            cursor += 1
        if cursor >= len(text) or text[cursor] != "{":
            break
        argument, cursor = _brace_argument(text, cursor)
        arguments.append(argument)
    return arguments


def _visual_catalog(files: list[Path]) -> dict[str, dict[str, str]]:
    catalog = next((path for path in files if path.name == "visual_master_catalog.tex"), None)
    if catalog is None:
        return {}
    text = catalog.read_text(encoding="utf-8")
    starts = list(re.finditer(r"\\expandafter\\def\\csname bgsvisual@(P\d+)\\endcsname\{", text))
    result: dict[str, dict[str, str]] = {}
    visual_commands = (
        "BGSVisualFlow", "BGSVisualTimeline", "BGSVisualCompare", "BGSVisualMatched",
        "BGSVisualTree", "BGSVisualCycle", "BGSVisualCards", "BGSVisualLayer",
        "BGSVisualGeometry", "BGSVisualBudget", "BGSVisualIsoquant",
        "BGSVisualPortfolio", "BGSVisualPosterior", "BGSVisualLinearization",
        "BGSVisualSearch", "BGSVisualCapacity", "BGSVisualResponse",
    )
    for index, start in enumerate(starts):
        end = starts[index + 1].start() if index + 1 < len(starts) else len(text)
        block = text[start.start():end]
        question = (_command_arguments(block, "BGSVisualQuestion") or [""])[0]
        caption = ""
        for command in visual_commands:
            arguments = _command_arguments(block, command)
            if arguments:
                caption = arguments[-1]
                break
        result[start.group(1)] = {
            "question": _plain_source_text([question]),
            "caption": _plain_source_text([caption]),
            "catalog_path": str(catalog),
        }
    return result


def _prose_inventory(
    active_lines: list[tuple[Path, int, str]],
    units: list[dict[str, Any]],
    visual_catalog: dict[str, dict[str, str]],
    aux_pages: dict[str, int],
    synctex_pages: dict[tuple[str, int], list[int]] | None = None,
) -> list[dict[str, Any]]:
    """Inventory reader-facing prose blocks from the already selected route.

    This is deliberately a source-bound coverage surface, not a prose score.
    Displays, headings, and TeX environments are separate nodes; blank-line
    prose blocks, list items, and caption/callout macros receive their own IDs.
    """
    unit_anchors: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for unit in sorted(units, key=lambda row: row.get("raw_order", 0)):
        unit_anchors.setdefault((Path(unit["source_path"]).name, unit["source_line"]), []).append(unit)
    anchor_cursors: dict[tuple[str, int], int] = {}
    current_heading: dict[str, Any] | None = None
    environment_stack: list[str] = []
    prose_lines: list[tuple[Path, int, str]] = []
    prose_kind = "paragraph"
    rows: list[dict[str, Any]] = []
    occurrence: dict[str, int] = {}
    synctex_cursors: dict[tuple[str, int], int] = {}
    document_started = False

    suppress_environments = {
        "equation", "equation*", "align", "align*", "gather", "gather*",
        "multline", "multline*", "aligned", "gathered", "array", "cases",
        "matrix", "bmatrix", "pmatrix", "smallmatrix", "tikzpicture",
        "tabular", "tabularx", "longtable", "figure", "table",
    }

    def append_row(kind: str, source: Path, line: int, line_end: int, text: str, **extra: Any) -> None:
        key = f"{kind}|{source}|{line}|{text[:100]}|{extra.get('visual_id', '')}"
        occurrence[key] = occurrence.get(key, 0) + 1
        page_hint = extra.pop("page_hint", None)
        if page_hint is None and synctex_pages:
            synctex_key = (source.name, line)
            pages = synctex_pages.get(synctex_key, [])
            cursor = synctex_cursors.get(synctex_key, 0)
            if pages:
                page_hint = pages[min(cursor, len(pages) - 1)]
                synctex_cursors[synctex_key] = cursor + 1
            if page_hint is None:
                page_hint = _synctex_nearest_page(
                    synctex_pages,
                    source,
                    line,
                    current_heading.get("page_start") if current_heading else None,
                )
        rows.append({
            "id": f"prose-{kind}-{hashlib.sha1((key + str(occurrence[key])).encode('utf-8')).hexdigest()[:10]}",
            "kind": kind,
            "source_path": str(source),
            "source_line": line,
            "source_line_end": line_end,
            "parent_id": current_heading["id"] if current_heading else "document",
            "text_witness": text,
            "page_hint": page_hint if page_hint is not None else (current_heading.get("page_start") if current_heading else None),
            **extra,
        })

    def flush() -> None:
        nonlocal prose_lines, prose_kind
        if not prose_lines:
            return
        text = _plain_source_text([line for _, _, line in prose_lines])
        if len(re.findall(r"[A-Za-z0-9]+", text)) >= 5:
            source, line, _ = prose_lines[0]
            append_row(prose_kind, source, line, prose_lines[-1][1], text)
        prose_lines = []
        prose_kind = "paragraph"

    def collect_balanced(start_index: int) -> tuple[list[tuple[Path, int, str]], int]:
        collected: list[tuple[Path, int, str]] = []
        depth = 0
        seen_open = False
        index = start_index
        while index < len(active_lines):
            source, number, raw = active_lines[index]
            collected.append((source, number, raw))
            for char_index, char in enumerate(raw):
                if char == "{" and (char_index == 0 or raw[char_index - 1] != "\\"):
                    depth += 1
                    seen_open = True
                elif char == "}" and (char_index == 0 or raw[char_index - 1] != "\\"):
                    depth -= 1
            index += 1
            if seen_open and depth <= 0:
                break
        return collected, index

    index = 0
    while index < len(active_lines):
        source, line_number, raw = active_lines[index]
        line = raw.rstrip()
        if line.strip() == r"\begin{document}":
            document_started = True
            index += 1
            continue
        if line.strip() == r"\end{document}":
            flush()
            index += 1
            continue
        if not document_started:
            index += 1
            continue
        if re.match(r"^\s*\\(?:part|chapter|section|subsection|subsubsection|paragraph)\*?(?:\s*\[[^]]*\])?\s*\{", line):
            flush()
            collected, next_index = collect_balanced(index)
            anchor = (source.name, line_number)
            candidates = unit_anchors.get(anchor, [])
            cursor = anchor_cursors.get(anchor, 0)
            if cursor < len(candidates):
                current_heading = candidates[cursor]
                anchor_cursors[anchor] = cursor + 1
            inline = INLINE_PARAGRAPH_RE.match(line)
            if inline and inline.group("rest").strip():
                prose_kind = "paragraph"
                prose_lines = [(source, line_number, inline.group("rest").strip())]
            index = next_index
            continue
        environments = list(ENVIRONMENT_RE.finditer(line))
        if environments and not line[:environments[0].start()].strip():
            flush()
            for env in environments:
                name = env.group("name")
                if env.group("operation") == "end":
                    if name in environment_stack:
                        reverse_index = len(environment_stack) - 1 - environment_stack[::-1].index(name)
                        environment_stack.pop(reverse_index)
                else:
                    environment_stack.append(name)
                    if name in {"figure", "table", "longtable", "tabular", "tabularx"}:
                        append_row("figure" if name == "figure" else "table", source, line_number, line_number, "", environment=name)
            index += 1
            continue
        placement = re.match(r"^\s*\\BGSVisualPlacement\{(P\d+)\}", line)
        if placement:
            flush()
            visual_id = placement.group(1)
            catalog = visual_catalog.get(visual_id, {})
            caption = catalog.get("caption", "")
            page = aux_pages.get(f"vis:{visual_id}")
            append_row("generated_visual", source, line_number, line_number, catalog.get("question", ""), visual_id=visual_id, page_hint=page)
            append_row("caption", source, line_number, line_number, caption, visual_id=visual_id, generated=True, page_hint=page, catalog_path=catalog.get("catalog_path"))
            index += 1
            continue
        recall = re.search(r"\\BGSVisualRecall\{([^}]*)\}", line)
        if recall:
            flush()
            collected, next_index = collect_balanced(index)
            text = _plain_source_text([entry[2] for entry in collected])
            append_row("visual_recall", source, line_number, collected[-1][1], text, visual_id=recall.group(1) or None)
            index = next_index
            continue
        if line.lstrip().startswith("\\item"):
            flush()
            prose_kind = "list_item"
            prose_lines = [(source, line_number, re.sub(r"^\s*\\item\s*", "", line))]
            index += 1
            continue
        if PROSE_COMMAND_RE.search(line):
            flush()
            collected, next_index = collect_balanced(index)
            text = _plain_source_text([entry[2] for entry in collected])
            command_kind = "caption" if "caption" in line.lower() else "callout"
            if len(re.findall(r"[A-Za-z0-9]+", text)) >= 5:
                append_row(command_kind, source, line_number, collected[-1][1], text)
            index = next_index
            continue
        suppressed = any(name in suppress_environments for name in environment_stack)
        if not line.strip() and not suppressed:
            flush()
            index += 1
            continue
        if suppressed:
            index += 1
            continue
        if re.match(r"^\s*\\(?:label|typeout|def|let|newcommand|renewcommand|setcounter|addcontentsline|chaptermark|sectionmark|pagebreak|clearpage|newpage|vspace|medskip|smallskip|bigskip|noindent|centering|includegraphics|BGSORIGINAL|endinput)\b", line):
            index += 1
            continue
        if line.strip():
            prose_lines.append((source, line_number, line))
        index += 1
    flush()
    return rows


def _aux_label_pages(aux_path: Path, *, pdf_page_count: int | None = None) -> dict[str, int]:
    if not aux_path.is_file():
        return {}
    pages: dict[str, int] = {}
    pattern = re.compile(r"\\newlabel\{([^}]+)\}\{\{[^{}]*\}\{([^{}]+)\}")
    for line in aux_path.read_text(encoding="utf-8").splitlines():
        match = pattern.search(line)
        if match:
            physical = _printed_to_physical(match.group(2), pdf_page_count=pdf_page_count)
            if physical is not None:
                pages[match.group(1)] = physical
    return pages


def _synctex_page_sequences(synctex_path: Path | None) -> dict[tuple[str, int], list[int]]:
    """Map source lines to their rendered-page occurrences."""
    if synctex_path is None or not synctex_path.is_file():
        return {}
    opener = gzip.open if synctex_path.suffix == ".gz" else open
    sequences: dict[tuple[str, int], list[int]] = {}
    input_names: dict[int, str] = {}
    current_page: int | None = None
    record_re = re.compile(r"^[($xgkhv](?P<input>\d+),(?P<line>\d+):")
    with opener(synctex_path, "rt", encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            line = raw.rstrip("\n")
            input_match = re.match(r"^Input:(\d+):(.*)$", line)
            if input_match:
                input_names[int(input_match.group(1))] = input_match.group(2)
                continue
            page_match = re.match(r"^\{(\d+)$", line)
            if page_match:
                current_page = int(page_match.group(1))
                continue
            if line.startswith("}"):
                current_page = None
                continue
            if current_page is None:
                continue
            record_match = record_re.match(line)
            if not record_match:
                continue
            source = input_names.get(int(record_match.group("input")))
            if not source:
                continue
            key = (Path(source).name, int(record_match.group("line")))
            pages = sequences.setdefault(key, [])
            if not pages or pages[-1] != current_page:
                pages.append(current_page)
    return sequences


def _synctex_nearest_page(
    pages: dict[tuple[str, int], list[int]],
    source: Path,
    line: int,
    preferred_page: int | None = None,
) -> int | None:
    """Find a nearby rendered page when a macro line has no own text box."""
    exact = pages.get((source.name, line), [])
    if exact:
        candidates = exact
    else:
        line_keys = sorted(number for name, number in pages if name == source.name)
        if not line_keys:
            return None
        position = bisect.bisect_left(line_keys, line)
        nearby = []
        for candidate_position in (position - 1, position):
            if 0 <= candidate_position < len(line_keys):
                candidate_line = line_keys[candidate_position]
                if abs(candidate_line - line) <= 80:
                    nearby.extend(pages.get((source.name, candidate_line), []))
        candidates = nearby
    if not candidates:
        return None
    if preferred_page is None:
        return candidates[0]
    return min(candidates, key=lambda page: abs(page - preferred_page))


def _pdf_page_count(pdf: Path) -> int:
    try:
        completed = subprocess.run(
            ["pdfinfo", str(pdf)],
            check=True,
            capture_output=True,
            text=True,
            timeout=30,
        )
        match = re.search(r"^Pages:\s+(\d+)\s*$", completed.stdout, flags=re.MULTILINE)
        if match:
            return int(match.group(1))
    except (FileNotFoundError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        pass
    data = pdf.read_bytes()
    count = len(re.findall(rb"/Type\s*/Page\b", data))
    if not count:
        raise ValueError(f"could not determine PDF page count: {pdf}")
    return count


def _png_dimensions(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) >= 24 and header[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", header[16:24])
    return None


def _inventory(tex: Path, pdf: Path, synctex: Path | None = None) -> dict[str, Any]:
    active_lines, files = _active_source_lines(tex)
    toc = _toc_rows(tex.with_suffix(".toc"))
    if not toc:
        # Minimal fixtures used by the harness may not carry a `.toc`; source
        # headings remain the only available structural authority in that case.
        toc = []
    pdf_pages = _pdf_page_texts(pdf)
    pdf_page_count = _pdf_page_count(pdf)
    aux_pages = _aux_label_pages(tex.with_suffix(".aux"), pdf_page_count=pdf_page_count)
    toc_index = 0
    toc_titles = [(row["kind"], _clean_heading_title(row["title"])) for row in toc]
    hierarchy: dict[str, tuple[str, str] | None] = {
        "part": None,
        "chapter": None,
        "section": None,
        "subsection": None,
        "subsubsection": None,
        "paragraph": None,
    }
    units: list[dict[str, Any]] = []
    equations: list[dict[str, Any]] = []
    occurrences: dict[str, int] = {}
    equation_occurrences: dict[str, int] = {}
    open_equation: dict[str, Any] | None = None
    equation_lines: list[str] = []
    last_closed_equation: dict[str, Any] | None = None
    # These bounded reader/archive macros expand to visible section headings
    # on the compiled BGS route.  The dormant branches may contain the same
    # title under a different TeX heading level; the live flag determines the
    # macro's actual structural level.
    macro_heading_re = re.compile(r"^\\(?P<macro>BGSArchiveSection|BGSReaderDivision)\{(?P<title>.*)\}")
    heading_aliases = {
        "part": "part",
        "chapter": "chapter",
        "section": "section",
        "subsection": "subsection",
        "subsubsection": "subsubsection",
        "paragraph": "paragraph",
    }

    index = 0
    while index < len(active_lines):
        source, line_number, line = active_lines[index]
        # TeX permits a long heading argument to continue on later lines.
        # Join until the command's outer brace closes; source anchors retain
        # the command's first line.
        heading_start = re.match(r"^\s*\\(?:part|chapter|section|subsection|subsubsection|paragraph)\*?(?:\s*\[[^]]*\])?\s*\{", line)
        if heading_start:
            joined = line
            cursor = index + 1
            depth = joined.count("{") - joined.count("}")
            while cursor < len(active_lines) and depth > 0:
                joined += " " + active_lines[cursor][2].strip()
                depth += active_lines[cursor][2].count("{") - active_lines[cursor][2].count("}")
                cursor += 1
            if depth == 0:
                line = joined
                index = cursor - 1
        relative = str(source.relative_to(tex.parent.resolve())) if source != tex.resolve() else tex.name
        stripped = line.strip()
        if stripped == r"\let\section\subsection":
            heading_aliases["section"] = "subsection"
            index += 1
            continue
        if stripped == r"\let\section\bgsreaderoriginsection":
            heading_aliases["section"] = "section"
            index += 1
            continue
        heading = HEADING_RE.match(line)
        macro_heading = macro_heading_re.match(line)
        inline_paragraph = INLINE_PARAGRAPH_RE.match(line)
        if inline_paragraph:
            line = rf"\paragraph{{{inline_paragraph.group('title')}}}"
            heading = HEADING_RE.match(line)
        if macro_heading:
            macro_kind = (
                "section"
                if macro_heading.group("macro") == "BGSReaderDivision"
                else heading_aliases["section"]
            )
            line = rf"\{macro_kind}{{{macro_heading.group('title')}}}"
            heading = HEADING_RE.match(line)
        if heading:
            # A chapter is a child of the current Part, not another Part.
            source_kind = heading.group("kind")
            kind = (
                source_kind
                if macro_heading and macro_heading.group("macro") == "BGSReaderDivision"
                else heading_aliases[source_kind]
            )
            title = heading.group("title").strip()
            parent_chain = [item[1] for level, item in hierarchy.items() if item and level != kind]
            occurrence_key = f"{kind}|{'|'.join(parent_chain)}|{title}"
            occurrences[occurrence_key] = occurrences.get(occurrence_key, 0) + 1
            node_id = _stable_id(kind, parent_chain, title, occurrences[occurrence_key])
            parent_id = next(
                (hierarchy[level][0] for level in ("paragraph", "subsubsection", "subsection", "section", "chapter", "part") if hierarchy[level]),
                "document",
            )
            if kind == "part":
                parent_id = "document"
                hierarchy.update({"part": (node_id, title), "chapter": None, "section": None, "subsection": None, "subsubsection": None, "paragraph": None})
            elif kind == "chapter":
                parent_id = hierarchy["part"][0] if hierarchy["part"] else "document"
                hierarchy.update({"chapter": (node_id, title), "section": None, "subsection": None, "subsubsection": None, "paragraph": None})
            elif kind == "section":
                parent_id = hierarchy["chapter"][0] if hierarchy["chapter"] else (hierarchy["part"][0] if hierarchy["part"] else "document")
                hierarchy.update({"section": (node_id, title), "subsection": None, "subsubsection": None, "paragraph": None})
            elif kind == "subsection":
                parent_id = hierarchy["section"][0] if hierarchy["section"] else (hierarchy["chapter"][0] if hierarchy["chapter"] else (hierarchy["part"][0] if hierarchy["part"] else "document"))
                hierarchy.update({"subsection": (node_id, title), "subsubsection": None, "paragraph": None})
            elif kind == "subsubsection":
                parent_id = hierarchy["subsection"][0] if hierarchy["subsection"] else (hierarchy["section"][0] if hierarchy["section"] else (hierarchy["chapter"][0] if hierarchy["chapter"] else (hierarchy["part"][0] if hierarchy["part"] else "document")))
                hierarchy["subsubsection"] = (node_id, title)
                hierarchy["paragraph"] = None
            else:
                parent_id = next(
                    (hierarchy[level][0] for level in ("subsubsection", "subsection", "section", "chapter", "part") if hierarchy[level]),
                    "document",
                )
                hierarchy["paragraph"] = (node_id, title)
            page = None
            printed_page = None
            if not heading.group("star"):
                wanted = _clean_heading_title((heading.group("short") or title).strip())
                for candidate_index in range(toc_index, len(toc)):
                    candidate = toc[candidate_index]
                    if candidate["kind"] == kind and _toc_title_matches(wanted, candidate["title"]):
                        page = _physical_page_for_title(candidate["title"], pdf_pages, page or 0)
                        printed_page = candidate.get("printed_page")
                        toc_index = candidate_index + 1
                        break
            units.append({
                "id": node_id,
                "kind": kind,
                "title": title,
                "short_title": _clean_heading_title(heading.group("short") or title),
                "parent_id": parent_id,
                "source_path": relative,
                "source_line": line_number,
                "page_start": page,
                "printed_page_start": printed_page,
                "starred": bool(heading.group("star")),
                "raw_order": len(units),
            })

        # Some source blocks attach additional equation labels on the line
        # immediately after the display environment closes.  They are live
        # equation anchors in the compiled `.aux`, not ordinary prose labels.
        if open_equation is None and last_closed_equation is not None and line_number == last_closed_equation.get("last_trailing_line", last_closed_equation["closed_line"]) + 1:
            trailing_labels = re.findall(r"\\label\{(eq:[^}]+)\}", line)
            if trailing_labels and re.sub(r"\\label\{eq:[^}]+\}", "", line).strip() == "":
                for label in trailing_labels:
                    if any(row.get("label") == label for row in equations):
                        continue
                    occurrence_key = f"{last_closed_equation['parent_id']}|{label}"
                    equation_occurrences[occurrence_key] = equation_occurrences.get(occurrence_key, 0) + 1
                    occurrence = equation_occurrences[occurrence_key]
                    equation_id = (
                        f"equation-{_slug(label)}-"
                        f"{hashlib.sha1((occurrence_key + '|' + str(occurrence)).encode('utf-8')).hexdigest()[:8]}"
                    )
                    equations.append({
                        "id": equation_id,
                        "environment": last_closed_equation["environment"],
                        "source_path": relative,
                        "source_line": line_number,
                        "parent_id": last_closed_equation["parent_id"],
                        "label": label,
                        "display_label_index": None,
                        "display_label_count": last_closed_equation.get("display_label_count", 0),
                        "page": aux_pages.get(label),
                        "body_sha256": last_closed_equation["body_sha256"],
                        "trailing_label": True,
                    })
                last_closed_equation["last_trailing_line"] = line_number
            else:
                last_closed_equation = None

        begin = BEGIN_EQUATION_RE.search(line)
        display_open = DISPLAY_OPEN_RE.match(line)
        if begin:
            if open_equation is not None:
                raise ValueError(f"nested supported equation at {relative}:{line_number}")
            parent = next((hierarchy[level] for level in ("paragraph", "subsubsection", "subsection", "section", "chapter", "part") if hierarchy[level]), None)
            open_equation = {
                "environment": begin.group("kind"),
                "source_path": relative,
                "source_line": line_number,
                "parent_id": parent[0] if parent else "document",
            }
            equation_lines = [line]
        elif display_open:
            if open_equation is not None:
                raise ValueError(f"nested supported equation at {relative}:{line_number}")
            parent = next((hierarchy[level] for level in ("paragraph", "subsubsection", "subsection", "section", "chapter", "part") if hierarchy[level]), None)
            open_equation = {
                "environment": "display",
                "source_path": relative,
                "source_line": line_number,
                "parent_id": parent[0] if parent else "document",
            }
            equation_lines = [line]
        elif open_equation is not None:
            equation_lines.append(line)

        if open_equation is not None:
            end = END_EQUATION_RE.search(line)
            display_close = DISPLAY_CLOSE_RE.match(line)
            if (end and end.group("kind") == open_equation["environment"]) or (
                open_equation["environment"] == "display" and display_close
            ):
                body = "\n".join(equation_lines)
                labels = LABEL_RE.findall(body) or [None]
                for label_index, label in enumerate(labels, start=1):
                    identity = label or hashlib.sha1(body.encode("utf-8")).hexdigest()[:12]
                    occurrence_key = f"{open_equation['parent_id']}|{identity}"
                    equation_occurrences[occurrence_key] = equation_occurrences.get(occurrence_key, 0) + 1
                    occurrence = equation_occurrences[occurrence_key]
                    equation_id = (
                        f"equation-{_slug(identity)}-"
                        f"{hashlib.sha1((occurrence_key + '|' + str(occurrence)).encode('utf-8')).hexdigest()[:8]}"
                    )
                    row = {
                        "id": equation_id,
                        **open_equation,
                        "label": label,
                        "display_label_index": label_index if label else None,
                        "display_label_count": len(labels) if label else 0,
                        "page": aux_pages.get(label) if label else None,
                        "body_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
                    }
                    equations.append(row)
                    last_closed_equation = {
                        **row,
                        "closed_line": line_number,
                    }
                open_equation = None
                equation_lines = []

        index += 1

    if open_equation is not None:
        raise ValueError("unterminated supported equation environment")

    # The compiled `.toc` is the authority for the visible route.  Source
    # namespaces retain starred headings, archive branches, and repeated
    # wrapper inputs that do not all appear in the PDF.  Select the matching
    # source event for each visible TOC row and discard the rest.
    all_units = units
    visible_units: list[dict[str, Any]] = []
    if not toc:
        toc = [{"kind": u["kind"], "title": u["title"], "printed_page": None} for u in units]
    physical_cursor = 0
    raw_index = 0
    for row in toc:
        match_index = None
        for candidate_index in range(raw_index, len(units)):
            candidate = units[candidate_index]
            if candidate["kind"] != row["kind"]:
                continue
            if _toc_title_matches(candidate.get("short_title", candidate["title"]), row["title"]):
                match_index = candidate_index
                break
        if match_index is None:
            same_title = [
                f"{candidate['kind']} {candidate['source_path']}:{candidate['source_line']}"
                for candidate in units[raw_index:]
                if _toc_title_matches(candidate.get("short_title", candidate["title"]), row["title"])
            ]
            before_title = [
                f"{candidate['kind']} {candidate['source_path']}:{candidate['source_line']}"
                for candidate in units[:raw_index]
                if _toc_title_matches(candidate.get("short_title", candidate["title"]), row["title"])
            ]
            raise ValueError(
                f"visible TOC row has no active source heading: {row['kind']} {row['title']}; "
                f"same-title candidates after cursor: {same_title[:8]}; before cursor: {before_title[-8:]}"
            )
        selected = units[match_index]
        physical_page = _printed_to_physical(str(row.get("printed_page", "")), pdf_page_count=pdf_page_count)
        if physical_page is None:
            physical_page = _physical_page_for_title(row["title"], pdf_pages, physical_cursor)
        selected["page_start"] = physical_page
        selected["printed_page_start"] = row.get("printed_page")
        visible_units.append(selected)
        if physical_page is not None:
            physical_cursor = physical_page - 1
        raw_index = match_index + 1
    selected_ids = {unit["id"] for unit in visible_units}
    # Starred headings are reader-visible even when intentionally absent from
    # the table of contents.  Preserve their source-event position alongside
    # the exact TOC-backed route rather than defining coverage by navigation
    # metadata alone.
    starred_units = [
        unit for unit in all_units
        if unit.get("starred") and unit["id"] not in selected_ids
    ]
    units = sorted([*visible_units, *starred_units], key=lambda unit: unit["raw_order"])

    # The source scan may pass through starred/archive headings that are not
    # present in the compiled TOC.  Their IDs are still useful while parsing
    # equations, but they cannot remain parents in the visible hierarchy.
    # Collapse every selected unit and display to its nearest selected
    # ancestor, preserving the document root when no visible ancestor exists.
    visible_ids = {unit["id"] for unit in units}
    raw_by_id = {unit["id"]: unit for unit in all_units}

    def nearest_visible_parent(parent_id: str | None) -> str:
        current = parent_id
        seen: set[str] = set()
        while current and current != "document" and current not in seen:
            if current in visible_ids:
                return current
            seen.add(current)
            parent = raw_by_id.get(current)
            current = parent.get("parent_id") if parent else None
        return "document"

    for unit in units:
        unit["parent_id"] = nearest_visible_parent(unit.get("parent_id"))
    for equation in equations:
        equation["parent_id"] = nearest_visible_parent(equation.get("parent_id"))

    # Starred headings are intentionally absent from the `.toc`; use the
    # source-line SyncTeX witness when available so they remain page-bound
    # reader-visible units rather than metadata-only nodes.
    synctex_pages = _synctex_page_sequences(synctex)
    for unit in units:
        if unit.get("page_start") is None and synctex_pages:
            unit["page_start"] = _synctex_nearest_page(
                synctex_pages,
                Path(unit["source_path"]),
                unit["source_line"],
                None,
            )

    page_count = _pdf_page_count(pdf)
    for index, unit in enumerate(units):
        start = unit["page_start"]
        later_pages = [other["page_start"] for other in units[index + 1 :] if other["page_start"] is not None]
        unit["page_end"] = (later_pages[0] if later_pages else page_count) if start is None else max(start, (later_pages[0] - 1 if later_pages else page_count))
    # Prose coverage needs the same live source file set as the structural
    # inventory.  Generated visuals are declared in the catalog rather than in
    # the wrapper, while rendered page hints live in the compiled `.aux`.
    prose = _prose_inventory(
        active_lines,
        units,
        _visual_catalog(files),
        aux_pages,
        synctex_pages,
    )
    return {
        "source_files": [{"path": str(path), "sha256": _sha256(path)} for path in files],
        "units": units,
        "equations": equations,
        "prose": prose,
    }


def _empty_anti_local() -> dict[str, dict[str, str]]:
    return {
        name: {"verdict": "pending", "rationale": "", "evidence_anchor": ""}
        for name in ANTI_LOCAL_TESTS
    }


def _new_ledger(tex: Path, pdf: Path, synctex: Path | None = None) -> dict[str, Any]:
    inventory = _inventory(tex, pdf, synctex)
    return {
        "schema_version": SCHEMA_VERSION,
        "stage": "diagnosis",
        "claim_scope": "not_reviewed",
        "certification_boundary": "process_evidence_only_not_readability_mathematical_or_source_truth",
        "document": {
            "tex_path": str(tex.resolve()),
            "pdf_path": str(pdf.resolve()),
            "tex_sha256": _sha256(tex),
            "source_tree_sha256": _source_tree_sha256(tex),
            "pdf_sha256": _sha256(pdf),
            "pdf_pages": _pdf_page_count(pdf),
            "synctex_path": str(synctex.resolve()) if synctex else "",
            "synctex_sha256": _sha256(synctex) if synctex and synctex.is_file() else "",
        },
        "reader_contract": {
            "target_reader": "",
            "document_purpose": "",
            "whole_document_question": "",
            "answer_target": "",
            "claim_boundary": "",
        },
        "inventory": inventory,
        "unit_reviews": {
            unit["id"]: {
                "review_state": "not_reviewed",
                "entry_belief": "",
                "open_question": "",
                "parent_contribution": "",
                "belief_update": "",
                "exit_question": "",
                "page_evidence": [],
                "anti_local_tests": _empty_anti_local(),
                "finding_ids": [],
            }
            for unit in inventory["units"]
        },
        "prose_reviews": {
            row["id"]: {
                "review_state": "not_reviewed",
                "preceding_result": "",
                "open_question": "",
                "distinct_contribution": "",
                "belief_update": "",
                "why_next_follows": "",
                "continuity_verdict": "pending",
                "page_evidence": [],
                "finding_ids": [],
            }
            for row in inventory["prose"]
        },
        "equation_reviews": {
            equation["id"]: {
                "review_state": "not_reviewed",
                "classification": "pending",
                "classification_reason": "",
            }
            for equation in inventory["equations"]
        },
        "findings": [],
        "sequential_read": {
            "reader_role": "author",
            "reading_mode": "pending",
            "segments": [],
        },
        "global_audits": {
            name: {"status": "pending", "evidence_anchor": "", "finding_ids": []}
            for name in GLOBAL_AUDITS
        },
        "baseline": None,
        "repairs": [],
        "regressions": {"parts": [], "cumulative": [], "document": None},
        "independent_reader": None,
        "pi_verdict": None,
    }


def _evidence_file_errors(path_value: Any, *, image: bool = False) -> list[str]:
    if not _nonempty(path_value):
        return ["missing evidence path"]
    path = Path(path_value)
    if not path.is_file() or path.stat().st_size == 0:
        return [f"evidence file is missing or empty: {path}"]
    if image:
        dimensions = _png_dimensions(path)
        if dimensions is None:
            return [f"rendered evidence is not a PNG: {path}"]
        if dimensions[0] < 1000 or dimensions[1] < 1000:
            return [f"rendered page evidence is below normal reading resolution: {path} {dimensions}"]
    return []


def _validate_read(ledger: dict[str, Any], errors: list[str]) -> None:
    read = ledger.get("sequential_read")
    if not isinstance(read, dict):
        errors.append("sequential_read must be an object")
        return
    if read.get("reader_role") not in {"author", "independent"}:
        errors.append("sequential read requires an explicit author or independent reader role")
    if read.get("reading_mode") != "normal_resolution_sequential":
        errors.append("contact-sheet or structural inspection cannot substitute for normal-resolution sequential reading")
    segments = read.get("segments")
    if not isinstance(segments, list) or not segments:
        errors.append("sequential read requires ordered segments")
        errors.append("sequential read does not cover every PDF page exactly once in order")
        return
    expected_pages = list(range(1, int(ledger["document"]["pdf_pages"]) + 1))
    observed: list[int] = []
    previous_exit: str | None = None
    rendered_pages: list[int] = []
    for index, segment in enumerate(segments):
        if not isinstance(segment, dict):
            errors.append(f"read segment {index} must be an object")
            continue
        pages = segment.get("pages")
        if not isinstance(pages, list) or not pages or pages != list(range(pages[0], pages[-1] + 1)):
            errors.append(f"read segment {index} pages must be nonempty, contiguous, and ordered")
            continue
        if len(pages) > 6:
            errors.append(f"read segment {index} exceeds the six-page comprehension frontier")
        observed.extend(pages)
        for field in ("entry_belief", "open_question", "belief_update", "exit_state", "next_question"):
            if error := _scholarly_text_error(segment.get(field)):
                errors.append(f"read segment {index}.{field} {error}")
        if index and segment.get("entry_belief") != previous_exit:
            errors.append(f"read segment {index} does not carry forward the prior exit state verbatim")
        previous_exit = segment.get("exit_state")
        errors.extend(f"read segment {index}: {error}" for error in _evidence_file_errors(segment.get("text_evidence_path")))
        rendered = segment.get("rendered_pages")
        if not isinstance(rendered, list) or [row.get("page") for row in rendered if isinstance(row, dict)] != pages:
            errors.append(f"read segment {index} requires one rendered evidence row per page")
        else:
            for row in rendered:
                rendered_pages.append(row["page"])
                errors.extend(f"read segment {index} page {row['page']}: {error}" for error in _evidence_file_errors(row.get("path"), image=True))
        if not isinstance(segment.get("findings"), list):
            errors.append(f"read segment {index}.findings must be a list")
    if observed != expected_pages:
        errors.append("sequential read does not cover every PDF page exactly once in order")
    if rendered_pages != expected_pages:
        errors.append("rendered evidence does not cover every PDF page exactly once in order")


def _validate_units(ledger: dict[str, Any], errors: list[str]) -> None:
    inventory = ledger["inventory"]
    expected = {unit["id"] for unit in inventory["units"]}
    reviews = ledger.get("unit_reviews")
    if not isinstance(reviews, dict) or set(reviews) != expected:
        errors.append("unit review coverage must exactly match the complete heading inventory")
        return
    finding_ids = {row.get("id") for row in ledger.get("findings", []) if isinstance(row, dict)}
    for node_id, review in reviews.items():
        if not isinstance(review, dict):
            errors.append(f"unit review {node_id} must be an object")
            continue
        if review.get("review_state") not in {"continuously_read", "repaired_and_regressed", "independent_reader_pending", "human_accepted"}:
            errors.append(f"unit {node_id} has not been continuously read")
        for field in ("entry_belief", "open_question", "parent_contribution", "belief_update", "exit_question"):
            if error := _scholarly_text_error(review.get(field)):
                errors.append(f"unit {node_id}.{field} {error}")
        if not isinstance(review.get("page_evidence"), list) or not review["page_evidence"]:
            errors.append(f"unit {node_id} requires page evidence")
        tests = review.get("anti_local_tests")
        if not isinstance(tests, dict) or set(tests) != set(ANTI_LOCAL_TESTS):
            errors.append(f"unit {node_id} requires all six anti-local tests")
        else:
            for name, result in tests.items():
                if not isinstance(result, dict) or result.get("verdict") not in {"pass", "fail", "not_applicable"}:
                    errors.append(f"unit {node_id} anti-local test {name} lacks a verdict")
                    continue
                if error := _scholarly_text_error(result.get("rationale")):
                    errors.append(f"unit {node_id} anti-local test {name}.rationale {error}")
                if not _nonempty(result.get("evidence_anchor")):
                    errors.append(f"unit {node_id} anti-local test {name} lacks exact evidence")
        ids = review.get("finding_ids")
        if not isinstance(ids, list) or any(finding_id not in finding_ids for finding_id in ids):
            errors.append(f"unit {node_id} cites an unknown finding")
    errors.extend(
        _duplicate_evidence_errors(
            list(reviews.items()),
            ("entry_belief", "open_question", "parent_contribution", "belief_update", "exit_question"),
            label="unit_reviews",
        )
    )


def _validate_prose(ledger: dict[str, Any], errors: list[str]) -> None:
    expected = {row["id"] for row in ledger["inventory"].get("prose", [])}
    reviews = ledger.get("prose_reviews")
    if not isinstance(reviews, dict) or set(reviews) != expected:
        errors.append("prose review coverage must exactly match every paragraph, caption, visual, list, figure, and table block")
        return
    finding_ids = {row.get("id") for row in ledger.get("findings", []) if isinstance(row, dict)}
    allowed_states = {"continuously_read", "repaired_and_regressed", "independent_reader_pending", "human_accepted"}
    for row_id, review in reviews.items():
        if not isinstance(review, dict):
            errors.append(f"prose review {row_id} must be an object")
            continue
        if review.get("review_state") not in allowed_states:
            errors.append(f"prose block {row_id} has not been continuously read")
        for field in ("preceding_result", "open_question", "distinct_contribution", "belief_update", "why_next_follows"):
            if error := _scholarly_text_error(review.get(field)):
                errors.append(f"prose block {row_id}.{field} {error}")
        if review.get("continuity_verdict") not in {"pass", "repair_required", "repaired_and_regressed"}:
            errors.append(f"prose block {row_id} lacks a continuity verdict")
        if not isinstance(review.get("page_evidence"), list) or not review["page_evidence"]:
            errors.append(f"prose block {row_id} requires page evidence")
        ids = review.get("finding_ids")
        if not isinstance(ids, list) or any(finding_id not in finding_ids for finding_id in ids):
            errors.append(f"prose block {row_id} cites an unknown finding")
    errors.extend(
        _duplicate_evidence_errors(
            list(reviews.items()),
            ("preceding_result", "open_question", "distinct_contribution", "belief_update", "why_next_follows"),
            label="prose_reviews",
        )
    )


def _validate_equations(ledger: dict[str, Any], errors: list[str]) -> None:
    expected = {row["id"] for row in ledger["inventory"]["equations"]}
    reviews = ledger.get("equation_reviews")
    if not isinstance(reviews, dict) or set(reviews) != expected:
        errors.append("equation review coverage must exactly match the complete displayed-equation inventory")
        return
    for equation_id, review in reviews.items():
        if not isinstance(review, dict):
            errors.append(f"equation review {equation_id} must be an object")
            continue
        if review.get("review_state") not in {"continuously_read", "repaired_and_regressed", "independent_reader_pending", "human_accepted"}:
            errors.append(f"equation {equation_id} has not been reviewed in context")
        classification = review.get("classification")
        if classification == "non_mechanism_display":
            if not _nonempty(review.get("classification_reason")) or not _nonempty(review.get("evidence_anchor")):
                errors.append(f"equation {equation_id} non-mechanism classification requires reason and evidence")
        elif classification == "mechanism_bearing":
            for field in MECHANISM_EQUATION_FIELDS:
                if error := _scholarly_text_error(review.get(field)):
                    errors.append(f"equation {equation_id}.{field} {error}")
        else:
            errors.append(f"equation {equation_id} requires a mechanism-bearing or non-mechanism classification")
    errors.extend(
        _duplicate_evidence_errors(
            list(reviews.items()),
            MECHANISM_EQUATION_FIELDS,
            label="equation_reviews",
        )
    )


def _validate_global(ledger: dict[str, Any], errors: list[str]) -> None:
    audits = ledger.get("global_audits")
    if not isinstance(audits, dict) or set(audits) != set(GLOBAL_AUDITS):
        errors.append("all five global semantic audits are required")
        return
    finding_ids = {row.get("id") for row in ledger.get("findings", []) if isinstance(row, dict)}
    for name, audit in audits.items():
        if not isinstance(audit, dict) or audit.get("status") not in {"pass", "fail", "unresolved"}:
            errors.append(f"global audit {name} requires pass, fail, or unresolved")
            continue
        if not _nonempty(audit.get("evidence_anchor")):
            errors.append(f"global audit {name} requires exact evidence")
        ids = audit.get("finding_ids")
        if not isinstance(ids, list) or any(finding_id not in finding_ids for finding_id in ids):
            errors.append(f"global audit {name} cites an unknown finding")


def _validate_findings(ledger: dict[str, Any], errors: list[str]) -> set[str]:
    rows = ledger.get("findings")
    if not isinstance(rows, list):
        errors.append("findings must be a list")
        return set()
    seen: set[str] = set()
    failed: set[str] = set()
    valid_units = {unit["id"] for unit in ledger["inventory"]["units"]} | {"document"}
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"finding {index} must be an object")
            continue
        finding_id = row.get("id")
        if not _nonempty(finding_id) or finding_id in seen:
            errors.append(f"finding {index} requires a unique id")
            continue
        seen.add(finding_id)
        if row.get("unit_id") not in valid_units:
            errors.append(f"finding {finding_id} cites an unknown unit")
        if row.get("status") not in {"pass", "fail", "unresolved"}:
            errors.append(f"finding {finding_id} requires pass, fail, or unresolved")
        for field in ("standard", "diagnosis", "evidence_anchor"):
            if not _nonempty(row.get(field)):
                errors.append(f"finding {finding_id}.{field} must be substantive")
        if row.get("status") in {"fail", "unresolved"}:
            failed.add(finding_id)
    return failed


def _validate_regression_row(
    row: Any,
    *,
    tex_hash: str,
    source_tree_hash: str,
    pdf_hash: str,
    label: str,
    errors: list[str],
) -> None:
    if not isinstance(row, dict):
        errors.append(f"{label} regression must be an object")
        return
    if row.get("tex_sha256") != tex_hash or row.get("pdf_sha256") != pdf_hash:
        errors.append(f"{label} regression is stale")
    if row.get("source_tree_sha256") != source_tree_hash:
        errors.append(f"{label} regression source-tree binding is stale")
    if row.get("verdict") not in {"pass", "fail"}:
        errors.append(f"{label} regression requires a verdict")
    for field in ("entry_state", "contribution", "exit_state", "next_question", "evidence_anchor"):
        if not _nonempty(row.get(field)):
            errors.append(f"{label} regression {field} must be substantive")


def _validate_final(ledger: dict[str, Any], failed_findings: set[str], errors: list[str]) -> None:
    baseline = ledger.get("baseline")
    if not isinstance(baseline, dict) or not _nonempty(baseline.get("diagnosis_ledger_path")):
        errors.append("final candidate requires a frozen diagnosis ledger")
        baseline_failed = set()
    else:
        path = Path(baseline["diagnosis_ledger_path"])
        if not path.is_file() or _sha256(path) != baseline.get("diagnosis_ledger_sha256"):
            errors.append("frozen diagnosis ledger is missing or stale")
            baseline_failed = set()
        else:
            diagnosis = json.loads(path.read_text(encoding="utf-8"))
            diagnosis_validation = validate_ledger(path)
            if not diagnosis_validation["accepted"]:
                errors.append("frozen diagnosis ledger does not pass the current evidence-quality contract")
            baseline_failed = {
                row["id"] for row in diagnosis.get("findings", [])
                if isinstance(row, dict) and row.get("status") in {"fail", "unresolved"}
            }
            if diagnosis.get("claim_scope") != "diagnosis_complete":
                errors.append("baseline ledger was not validated as diagnosis complete")
    repairs = ledger.get("repairs")
    repaired_ids: set[str] = set()
    if not isinstance(repairs, list):
        errors.append("final candidate repairs must be a list")
    else:
        for index, repair in enumerate(repairs):
            if not isinstance(repair, dict):
                errors.append(f"repair {index} must be an object")
                continue
            finding_id = repair.get("finding_id")
            if finding_id not in baseline_failed:
                errors.append(f"repair {index} does not map to a baseline failure")
            if repair.get("status") not in {"repaired", "unresolved"}:
                errors.append(f"repair {index} requires repaired or unresolved status")
            for field in ("unit_id", "tex_anchor", "reader_facing_delta", "part_regression_id", "cumulative_regression_id"):
                if not _nonempty(repair.get(field)):
                    errors.append(f"repair {index}.{field} must be substantive")
            repaired_ids.add(finding_id)
    if baseline_failed - repaired_ids:
        errors.append("not every diagnosis failure has a repair or explicit unresolved disposition")
    if (
        isinstance(baseline, dict)
        and ledger["document"]["source_tree_sha256"] == baseline.get("source_tree_sha256")
    ):
        errors.append("final candidate has no reader-facing TeX source-tree delta from the diagnosed baseline")

    parts = [unit for unit in ledger["inventory"]["units"] if unit["kind"] == "part"]
    regressions = ledger.get("regressions")
    if not isinstance(regressions, dict):
        errors.append("final candidate requires regressions")
        return
    part_rows = regressions.get("parts")
    expected_parts = {part["id"] for part in parts}
    if not isinstance(part_rows, list) or {row.get("part_id") for row in part_rows if isinstance(row, dict)} != expected_parts:
        errors.append("Part regressions must cover every Part exactly once")
    else:
        for row in part_rows:
            _validate_regression_row(
                row,
                tex_hash=ledger["document"]["tex_sha256"],
                source_tree_hash=ledger["document"]["source_tree_sha256"],
                pdf_hash=ledger["document"]["pdf_sha256"],
                label=f"Part {row.get('part_id')}",
                errors=errors,
            )
    expected_cumulative = {part["id"] for index, part in enumerate(parts, start=1) if index % 2 == 0 or index == len(parts)}
    cumulative = regressions.get("cumulative")
    if not isinstance(cumulative, list) or {row.get("through_part_id") for row in cumulative if isinstance(row, dict)} != expected_cumulative:
        errors.append("cumulative regressions must cover every two Parts and the final Part")
    else:
        for row in cumulative:
            _validate_regression_row(
                row,
                tex_hash=ledger["document"]["tex_sha256"],
                source_tree_hash=ledger["document"]["source_tree_sha256"],
                pdf_hash=ledger["document"]["pdf_sha256"],
                label=f"cumulative {row.get('through_part_id')}",
                errors=errors,
            )
    _validate_regression_row(
        regressions.get("document"),
        tex_hash=ledger["document"]["tex_sha256"],
        source_tree_hash=ledger["document"]["source_tree_sha256"],
        pdf_hash=ledger["document"]["pdf_sha256"],
        label="document",
        errors=errors,
    )


def validate_ledger(ledger_path: Path) -> dict[str, Any]:
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if ledger.get("schema_version") != SCHEMA_VERSION:
        errors.append("unsupported schema version")
    stage = ledger.get("stage")
    if stage not in {"diagnosis", "final"}:
        errors.append("stage must be diagnosis or final")
    scope = ledger.get("claim_scope")
    if scope not in CLAIM_SCOPES:
        errors.append("unsupported claim scope")
    document = ledger.get("document")
    if not isinstance(document, dict):
        errors.append("document binding is missing")
        return {"accepted": False, "errors": errors}
    for kind in ("tex", "pdf"):
        path = Path(document.get(f"{kind}_path", ""))
        if not path.is_file() or _sha256(path) != document.get(f"{kind}_sha256"):
            errors.append(f"{kind.upper()} binding is missing or stale")
    tex_path = Path(document.get("tex_path", ""))
    if tex_path.is_file() and _source_tree_sha256(tex_path) != document.get("source_tree_sha256"):
        errors.append("active TeX source-tree binding is missing or stale")
    contract = ledger.get("reader_contract")
    if not isinstance(contract, dict):
        errors.append("reader contract is missing")
    else:
        for field in ("target_reader", "document_purpose", "whole_document_question", "answer_target", "claim_boundary"):
            if not _nonempty(contract.get(field)):
                errors.append(f"reader contract {field} must be substantive")
    _validate_read(ledger, errors)
    _validate_units(ledger, errors)
    _validate_prose(ledger, errors)
    _validate_equations(ledger, errors)
    failed = _validate_findings(ledger, errors)
    _validate_global(ledger, errors)
    if stage == "diagnosis":
        if scope != "diagnosis_complete":
            errors.append("completed diagnosis must use claim_scope=diagnosis_complete")
        if ledger.get("repairs"):
            errors.append("diagnosis must complete before repair records are added")
    elif stage == "final":
        if scope not in {
            "author_repaired_and_regressed_independent_reader_pending",
            "independent_reader_complete_pi_pending",
            "human_accepted",
        }:
            errors.append("final candidate claim scope is too weak or invalid")
        _validate_final(ledger, failed, errors)
    independent = ledger.get("independent_reader")
    if scope in {"independent_reader_complete_pi_pending", "human_accepted"}:
        if not isinstance(independent, dict) or independent.get("reviewer_role") != "independent_low_context_reader":
            errors.append("author self-review cannot satisfy the independent-reader boundary")
        elif not _nonempty(independent.get("verdict")) or not _nonempty(independent.get("evidence_anchor")):
            errors.append("independent-reader record lacks verdict or evidence")
    if scope == "human_accepted":
        pi = ledger.get("pi_verdict")
        if not isinstance(pi, dict) or pi.get("reviewer_role") != "principal_investigator" or pi.get("verdict") != "accept":
            errors.append("human acceptance requires an explicit PI accept verdict")
    return {
        "accepted": not errors,
        "schema_version": SCHEMA_VERSION,
        "stage": stage,
        "claim_scope": scope,
        "certification": "process_evidence_complete_not_readability_certified" if not errors else "incomplete",
        "counts": {
            "pages": document.get("pdf_pages"),
            "units": len(ledger.get("inventory", {}).get("units", [])),
            "prose_blocks": len(ledger.get("inventory", {}).get("prose", [])),
            "equations": len(ledger.get("inventory", {}).get("equations", [])),
            "findings": len(ledger.get("findings", [])),
            "failed_or_unresolved_findings": len(failed),
        },
        "errors": errors,
    }


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    initialize = subparsers.add_parser("init")
    initialize.add_argument("--tex", type=Path, required=True)
    initialize.add_argument("--pdf", type=Path, required=True)
    initialize.add_argument("--output", type=Path, required=True)
    initialize.add_argument("--synctex", type=Path)
    validate = subparsers.add_parser("validate")
    validate.add_argument("--ledger", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            payload = _new_ledger(args.tex, args.pdf, args.synctex)
            _write_json(args.output, payload)
            result = {
                "accepted": True,
                "output": str(args.output),
                "units": len(payload["inventory"]["units"]),
                "equations": len(payload["inventory"]["equations"]),
                "pages": payload["document"]["pdf_pages"],
                "claim_scope": "not_reviewed",
            }
        else:
            result = validate_ledger(args.ledger)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        result = {"accepted": False, "errors": [str(error)]}
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    sys.exit(main())
