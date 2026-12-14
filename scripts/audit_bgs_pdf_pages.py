#!/usr/bin/env python3
"""Create page-specific diagnostics for a long scholarly PDF.

The output is an inspection surface, not a readability score. Suspected page
breaks must be confirmed against rendered pages before they become findings.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
import re
import subprocess
from pathlib import Path


CONTINUATION_STARTS = {
    "and",
    "but",
    "because",
    "however",
    "so",
    "therefore",
    "these",
    "this",
    "those",
    "thus",
    "which",
    "while",
}
SENTENCE_END = re.compile(r"[.!?:;)}\]']$")
MATH_HEAVY = re.compile(r"(?:=|\\|\bEt\b|\bsum\b|\bmax\b|\bmin\b)")
NUMBER_ONLY = re.compile(r"^[ivxlcdm]+$|^\d+$", re.I)
RUNNING_HEADER = re.compile(r"^(?:CHAPTER|PART)\s+\d+\b", re.I)
CHAPTER_PAGE = re.compile(r"^Chapter\s+\d+\s*$", re.I)


def command_output(args: list[str]) -> str:
    return subprocess.run(args, check=True, text=True, capture_output=True).stdout


def pdf_pages(pdf: Path) -> int:
    match = re.search(r"^Pages:\s+(\d+)$", command_output(["pdfinfo", str(pdf)]), re.M)
    if not match:
        raise ValueError(f"Cannot determine page count for {pdf}")
    return int(match.group(1))


def page_texts(pdf: Path) -> list[str]:
    raw = command_output(["pdftotext", "-layout", str(pdf), "-"])
    pages = raw.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def tex_plain(value: str) -> str:
    value = re.sub(r"\\numberline\s*\{[^{}]*\}", "", value)
    value = re.sub(r"\\(?:textbf|emph|texorpdfstring)\s*\{([^{}]*)\}", r"\1", value)
    value = re.sub(r"\\[A-Za-z@]+\*?(?:\{([^{}]*)\})?", lambda m: m.group(1) or "", value)
    value = value.replace("{", "").replace("}", "")
    return " ".join(value.split()).strip()


def toc_anchors(toc: Path, offset: int) -> list[dict[str, object]]:
    anchors: list[dict[str, object]] = []
    pattern = re.compile(
        r"^\\contentsline \{(part|chapter|section|subsection|subsubsection)\}"
        r"\{(.*)\}\{(\d+)\}\{[^{}]*\}%?$"
    )
    for order, line in enumerate(toc.read_text(encoding="utf-8").splitlines()):
        match = pattern.match(line)
        if not match:
            continue
        kind, title, printed = match.groups()
        number_match = re.search(r"\\numberline\s*\{(\d+)\}", title)
        anchors.append(
            {
                "kind": kind,
                "title": tex_plain(title),
                "number": int(number_match.group(1)) if number_match else None,
                "printed_page": int(printed),
                "physical_page": int(printed) + offset,
                "order": order,
            }
        )
    anchors.sort(key=lambda row: (int(row["physical_page"]), int(row["order"])))
    return anchors


def normalized_text(value: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", value.lower()))


def infer_toc_offset(toc: Path, texts: list[str]) -> int:
    """Infer physical-to-printed pagination from numbered chapter title pages."""
    provisional = toc_anchors(toc, offset=0)
    offsets: list[int] = []
    for anchor in provisional:
        if anchor["kind"] != "chapter" or anchor["number"] is None:
            continue
        number = int(anchor["number"])
        for physical_page, text in enumerate(texts, start=1):
            visible_lines = [" ".join(line.split()) for line in text.splitlines() if line.strip()]
            if not visible_lines or not CHAPTER_PAGE.fullmatch(visible_lines[0]):
                continue
            if int(re.search(r"\d+", visible_lines[0]).group()) != number:
                continue
            offsets.append(physical_page - int(anchor["printed_page"]))
            break
    if not offsets:
        raise ValueError("Cannot infer the physical-to-printed page offset from chapter title pages")
    offset, support = Counter(offsets).most_common(1)[0]
    if support < 3:
        raise ValueError(f"Pagination offset {offset} has only {support} agreeing chapter anchors")
    inconsistent = sorted(set(value for value in offsets if value != offset))
    if inconsistent:
        raise ValueError(
            f"Inconsistent physical-to-printed offsets: selected {offset}, also observed {inconsistent}"
        )
    return offset


def clean_lines(text: str) -> list[tuple[int, str]]:
    rows: list[tuple[int, str]] = []
    for index, raw in enumerate(text.expandtabs(4).splitlines(), start=1):
        line = " ".join(raw.strip().split())
        if not line or NUMBER_ONLY.fullmatch(line) or RUNNING_HEADER.match(line):
            continue
        rows.append((index, line))
    return rows


def text_blocks(text: str) -> list[dict[str, object]]:
    lines = text.expandtabs(4).splitlines()
    blocks: list[dict[str, object]] = []
    current: list[str] = []
    start = 0
    for index, raw in enumerate(lines, start=1):
        line = " ".join(raw.strip().split())
        ignorable = NUMBER_ONLY.fullmatch(line or "") or RUNNING_HEADER.match(line or "")
        if not line or ignorable:
            if current:
                blocks.append({"start_line": start, "end_line": index - 1, "text": " ".join(current)})
                current = []
            continue
        if not current:
            start = index
        current.append(line)
    if current:
        blocks.append({"start_line": start, "end_line": len(lines), "text": " ".join(current)})
    return blocks


def words(value: str) -> int:
    return len(re.findall(r"[A-Za-z0-9]+", value))


def clipped(value: str, limit: int = 150) -> str:
    value = " ".join(value.split())
    return value if len(value) <= limit else value[: limit - 3].rstrip() + "..."


def heading_like(block: str) -> bool:
    count = words(block)
    if not 1 <= count <= 16:
        return False
    if SENTENCE_END.search(block):
        return False
    title_words = re.findall(r"[A-Za-z]+", block)
    if not title_words:
        return False
    capitalized = sum(word[0].isupper() for word in title_words if word)
    numbered = bool(re.match(r"^\d+(?:\.\d+)*\s+", block))
    return numbered or capitalized >= max(1, len(title_words) // 2)


def owner_for_page(page: int, anchors: list[dict[str, object]], main_start: int) -> dict[str, str]:
    if page == 1:
        return {"part": "Front matter", "chapter": "Title page", "section": ""}
    if page < main_start:
        return {"part": "Front matter", "chapter": "Introduction and contents", "section": ""}
    state = {"part": "", "chapter": "", "section": ""}
    for anchor in anchors:
        if int(anchor["physical_page"]) > page:
            break
        kind = str(anchor["kind"])
        title = str(anchor["title"])
        if kind == "part":
            state = {"part": title, "chapter": "", "section": ""}
        elif kind == "chapter":
            state["chapter"] = title
            state["section"] = ""
        else:
            state["section"] = title
    return state


def page_diagnostics(
    page: int,
    text: str,
    previous_text: str,
    next_text: str,
    owner: dict[str, str],
    offset: int,
) -> dict[str, object]:
    blocks = text_blocks(text)
    previous_blocks = text_blocks(previous_text) if previous_text else []
    next_blocks = text_blocks(next_text) if next_text else []
    first = str(blocks[0]["text"]) if blocks else ""
    last = str(blocks[-1]["text"]) if blocks else ""
    previous_last = str(previous_blocks[-1]["text"]) if previous_blocks else ""
    next_first = str(next_blocks[0]["text"]) if next_blocks else ""
    line_count = len(text.splitlines())
    word_count = words(" ".join(str(block["text"]) for block in blocks))
    flags: list[str] = []

    if not blocks:
        flags.append("blank_page")
    elif word_count < 45:
        flags.append("sparse_page")

    if blocks:
        first_words = re.findall(r"[A-Za-z]+", first.lower())
        starts_like_continuation = bool(first_words and first_words[0] in CONTINUATION_STARTS)
        if starts_like_continuation and previous_last and not SENTENCE_END.search(previous_last):
            flags.append("top_paragraph_continuation")
        if words(first) <= 16 and int(blocks[0]["end_line"]) <= 5 and SENTENCE_END.search(first):
            if previous_last and not heading_like(first):
                flags.append("possible_top_orphan_lines")

        final = blocks[-1]
        if words(last) <= 18 and int(final["start_line"]) >= max(38, line_count - 12):
            if not heading_like(last):
                flags.append("possible_bottom_orphan_lines")
        if heading_like(last) and int(final["start_line"]) >= max(35, line_count - 14):
            flags.append("heading_without_following_prose")
        if len(blocks) >= 2:
            penultimate = blocks[-2]
            if heading_like(str(penultimate["text"])) and words(last) < 25:
                flags.append("heading_with_thin_following_prose")

        if last and not SENTENCE_END.search(last) and next_first:
            flags.append("cross_page_text_continuation")
        if MATH_HEAVY.search(last) and next_first and not MATH_HEAVY.search(next_first):
            flags.append("possible_equation_readback_separation")
        if re.search(r"\b(?:Figure|Table)\s+\d", last, re.I):
            flags.append("possible_caption_separation")

    normal_continuity_only = set(flags) <= {"cross_page_text_continuation", "top_paragraph_continuation"}
    if not flags:
        disposition = "not_a_defect"
        reason = "No page-boundary orphan signal; the page has an identifiable owner and continuous body text."
    elif normal_continuity_only:
        disposition = "acceptable_page_break"
        reason = "The prose continues across the page boundary without a stranded heading, equation, or caption signal."
    else:
        disposition = "requires_rendered_review"
        reason = "One or more page-layout signals require confirmation against the rendered page."

    return {
        "page": page,
        "printed_page": page - offset if page > offset else None,
        "owner": owner,
        "word_count": word_count,
        "first_block": clipped(first),
        "last_block": clipped(last),
        "previous_last": clipped(previous_last, 90),
        "next_first": clipped(next_first, 90),
        "flags": flags,
        "disposition": disposition,
        "reason": reason,
    }


def write_markdown(path: Path, payload: dict[str, object]) -> None:
    rows = payload["pages"]
    counts: dict[str, int] = {}
    for row in rows:
        disposition = str(row["disposition"])
        counts[disposition] = counts.get(disposition, 0) + 1
    lines = [
        "# BGS Page-By-Page Readability And Orphan Diagnostic",
        "",
        "This ledger covers every physical PDF page. Automated signals are inspection",
        "prompts, not readability verdicts. Rows marked `requires_rendered_review` must",
        "be confirmed against the page image before a repair decision is made.",
        "",
        "## Coverage",
        "",
        f"- PDF: `{payload['pdf']}`",
        f"- Pages: {len(rows)}",
        f"- `not_a_defect`: {counts.get('not_a_defect', 0)}",
        f"- `acceptable_page_break`: {counts.get('acceptable_page_break', 0)}",
        f"- `requires_rendered_review`: {counts.get('requires_rendered_review', 0)}",
        "",
        "## Page Ledger",
        "",
        "| Physical page | Printed page | Owner | First text | Last text | Signals | Initial disposition |",
        "| ---: | ---: | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        owner = row["owner"]
        owner_text = " / ".join(value for value in (owner["part"], owner["chapter"], owner["section"]) if value)
        first = str(row["first_block"]).replace("|", "\\|")
        last = str(row["last_block"]).replace("|", "\\|")
        flags = ", ".join(row["flags"]) or "none"
        printed = row["printed_page"] if row["printed_page"] is not None else "front"
        lines.append(
            f"| {row['page']} | {printed} | {owner_text} | {first} | {last} | {flags} | {row['disposition']} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--toc", type=Path, required=True)
    parser.add_argument("--output-json", type=Path, required=True)
    parser.add_argument("--output-md", type=Path, required=True)
    args = parser.parse_args()

    page_count = pdf_pages(args.pdf)
    texts = page_texts(args.pdf)
    if len(texts) != page_count:
        raise ValueError(f"Extracted {len(texts)} pages from a {page_count}-page PDF")
    offset = infer_toc_offset(args.toc, texts)
    anchors = toc_anchors(args.toc, offset=offset)
    rows = []
    for index, text in enumerate(texts):
        page = index + 1
        rows.append(
            page_diagnostics(
                page,
                text,
                texts[index - 1] if index else "",
                texts[index + 1] if index + 1 < len(texts) else "",
                owner_for_page(page, anchors, main_start=offset + 1),
                offset,
            )
        )
    payload = {
        "schema_version": "bgs_page_readability_audit.v1",
        "pdf": str(args.pdf.resolve()),
        "toc": str(args.toc.resolve()),
        "physical_to_printed_offset": offset,
        "certification_boundary": "page_diagnostics_only_not_reader_acceptance",
        "pages": rows,
    }
    args.output_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_markdown(args.output_md, payload)
    flagged = sum(row["disposition"] == "requires_rendered_review" for row in rows)
    print(
        json.dumps(
            {
                "pages": page_count,
                "physical_to_printed_offset": offset,
                "requires_rendered_review": flagged,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
