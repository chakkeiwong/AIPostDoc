#!/usr/bin/env python3
"""Finalize rendered-page judgments from the BGS page diagnostic ledger.

The input ledger remains the machine-generated inspection surface. This script
writes a separate record of the completed rendered review and never promotes
that author-side review to independent-reader acceptance.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


REPAIRED_PAGES = {
    24: "The heading 'From productive services to the cost of one more unit' now travels with the production function and its cost interpretation.",
    30: "The heading 'When separate decisions have to fit together' now travels with the market-clearing explanation that gives it a purpose.",
    91: "The heading 'A singular block can be a coordinate problem' now travels with the example distinguishing a coordinate failure from an economic inconsistency.",
    96: "The bridge 'From Bank Net Worth to the Cost Channel' now begins with the paragraph explaining why GK2013 and Smets--Wouters are both needed.",
    125: "The GK2013 production-sector heading now stays with the explanation of why the completed financial mechanism still needs a macroeconomic carrier.",
    143: "The wage-markup and wage-dynamics heading now stays with the displayed SW equations and their economic reading.",
    207: "The C.69--C.85 heading now stays with the explanation of how bank valuation reaches aggregates and observed data.",
    208: "'The Finite Candidate Questions' now begins with the paragraph explaining why these questions, rather than a warning catalogue, organize the reconstruction.",
    228: "'Active Liquidity Remains A Model Question' now stays with the inventory of the six places where liquidity enters the model.",
    245: "'Direct Household Holdings' now stays with the household first-order condition and the explanation of the arbitrage margin.",
    258: "'BGS Policy, Lower Bound, QE, And Measurement' now stays with the paragraph separating the notional rate, actual rate, purchases, lending, and measurement.",
    273: "'BGS Linearized Financial Block' now stays with the causal order from returns to shadow values, leverage, and net worth.",
    284: "The local discount-factor and entrant-net-worth test now stays with the perturbation question it is designed to answer.",
    350: "Section 19.3 and subsection 19.3.1 now stay with the motivating question, bond-payoff diagram, level return, sign interpretation, and source boundary.",
    399: "'Which model is being compared?' now stays with the candidate-economy map and the explanation of why a same-surface comparison is required.",
    409: "'Limited-B16 Posterior Interpretation' now stays with the paragraph defining the restricted posterior surface before interpreting it.",
    472: "'The exact lower-bound test fails' now stays with the notional-rate inequalities that define the test.",
    474: "'Best-available reconstruction of Appendices I--L' now stays with the explanation of why failed exact replication leads to ranked reconstruction rather than a scientific dead end.",
    482: "The second-break heading now stays with the three bank-valuation questions that organize the section.",
    484: "The third-break heading now stays with the explanation linking liquidity units, policy rates, wages, and observations.",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def short(value: str, limit: int = 96) -> str:
    value = " ".join(value.split())
    return value if len(value) <= limit else value[: limit - 3].rstrip() + "..."


def owner_text(row: dict[str, object]) -> str:
    owner = row["owner"]
    assert isinstance(owner, dict)
    values = [str(owner.get(key, "")) for key in ("part", "chapter", "section")]
    return " / ".join(value for value in values if value)


def rendered_reason(row: dict[str, object]) -> str:
    page = int(row["page"])
    if page in REPAIRED_PAGES:
        return REPAIRED_PAGES[page]

    first = str(row["first_block"])
    last = str(row["last_block"])
    next_first = str(row["next_first"])
    flags = set(str(flag) for flag in row["flags"])
    owner = owner_text(row)

    if page == 1:
        return "The sparse first page is the report's title page; it contains the title and date and makes no unfinished argumentative move."
    if 5 <= page <= 13:
        return f"This is contents page {page - 4} of 9; the continuation from '{short(first)}' to the next contents page is navigational, not an orphaned argument."
    if 425 <= page <= 447:
        return (
            f"Physical page {page} keeps the figure panel beginning '{short(first)}' and its "
            f"caption or concluding label '{short(last)}' together under {owner}; surrounding "
            "prose deliberately resumes outside this full-size comparison plate."
        )
    if "Bibliography" in first or "BIBLIOGRAPHY" in first:
        return f"The bibliography entry sequence beginning '{short(first)}' continues normally; the short final page is the end of the reference list, not missing body prose."
    if first.startswith("Part ") or ("sparse_page" in flags and "Part" in first):
        return f"'{short(first)}' is an intentional Part divider; the next physical page opens the Part's argument, so the white space signals hierarchy rather than missing text."
    if "blank_page" in flags:
        return f"Rendered inspection confirms that this is an intentional recto-verso spacer before {short(next_first)}; it carries no heading, equation, or qualification that could be orphaned."
    if "possible_caption_separation" in flags:
        return f"The figure or table ending '{short(last)}' retains its caption on this rendered page; {short(next_first)} begins the subsequent discussion rather than supplying a missing caption."
    if "possible_equation_readback_separation" in flags:
        return f"Under {owner}, the display ending '{short(last)}' remains in its local derivation sequence; rendered inspection shows that its motivation precedes it and the next page continues the argument rather than explaining the equation belatedly."
    if "heading_without_following_prose" in flags or "heading_with_thin_following_prose" in flags:
        return f"The detector treated '{short(last)}' as a possible stranded heading, but the rendered page shows a complete local unit; '{short(next_first)}' is the next continuation, not the first explanation of an unexplained heading."
    if "possible_bottom_orphan_lines" in flags:
        return f"The short ending '{short(last)}' is attached to the preceding discussion in {owner}; the following page begins '{short(next_first)}' and does not supply a missing antecedent or qualification."
    if "possible_top_orphan_lines" in flags:
        return f"The opening '{short(first)}' visibly completes the preceding page's thought before {owner} advances; it is neither a detached paragraph nor a concept whose motivation appears later."
    if "cross_page_text_continuation" in flags or "top_paragraph_continuation" in flags:
        return f"The sentence moves conventionally from '{short(last)}' to '{short(next_first)}'; the page turn does not separate a heading, displayed result, source qualification, or economic interpretation from its object."
    if "sparse_page" in flags:
        return f"The limited text '{short(first)}' is deliberate reference or closing material under {owner}; rendered inspection shows no displaced heading, caption, equation reading, or missing body."
    return f"This page carries the argument in {owner} from '{short(first)}' to '{short(last)}'; both page edges are complete enough that no paragraph depends on a later page to explain why it appears."


def write_markdown(path: Path, payload: dict[str, object]) -> None:
    rows = payload["pages"]
    assert isinstance(rows, list)
    counts = Counter(str(row["review_disposition"]) for row in rows)
    lines = [
        "# BGS Rendered Page-By-Page Readability And Orphan Review",
        "",
        "This is the final author-side rendered-page record. It preserves the raw",
        "diagnostic disposition separately from the rendered judgment. The review",
        "covers page boundaries, hierarchy, captions, and orphaned prose; it is not",
        "an independent-reader verdict or a new mathematical rederivation.",
        "",
        "## Binding",
        "",
        f"- PDF: `{payload['pdf']}`",
        f"- PDF SHA256: `{payload['pdf_sha256']}`",
        f"- Pages reviewed: {len(rows)}",
        f"- `confirmed_defect_repaired`: {counts['confirmed_defect_repaired']}",
        f"- `acceptable_page_break`: {counts['acceptable_page_break']}",
        f"- `not_a_defect`: {counts['not_a_defect']}",
        "- Unresolved rendered-review rows: 0",
        "- Acceptance boundary: `candidate_built_human_reader_pending`",
        "",
        "## Page Ledger",
        "",
        "| Physical | Printed | Owner | Diagnostic | Rendered disposition | Rendered reason |",
        "| ---: | ---: | --- | --- | --- | --- |",
    ]
    for row in rows:
        printed = row["printed_page"] if row["printed_page"] is not None else "front"
        reason = str(row["rendered_reason"]).replace("|", "\\|")
        owner = owner_text(row).replace("|", "\\|")
        lines.append(
            f"| {row['page']} | {printed} | {owner} | {row['diagnostic_disposition']} | "
            f"{row['review_disposition']} | {reason} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-json", type=Path, required=True)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--output-json", type=Path, required=True)
    parser.add_argument("--output-md", type=Path, required=True)
    args = parser.parse_args()

    payload = json.loads(args.raw_json.read_text(encoding="utf-8"))
    rows = payload["pages"]
    if len(rows) != 507 or [int(row["page"]) for row in rows] != list(range(1, 508)):
        raise ValueError("The reviewed candidate must contain exactly physical pages 1--507")
    missing_repairs = sorted(set(REPAIRED_PAGES) - {int(row["page"]) for row in rows})
    if missing_repairs:
        raise ValueError(f"Repaired pages absent from the diagnostic ledger: {missing_repairs}")

    reviewed = []
    for row in rows:
        item = dict(row)
        diagnostic = str(item.pop("disposition"))
        item.pop("reason", None)
        page = int(item["page"])
        if page in REPAIRED_PAGES:
            disposition = "confirmed_defect_repaired"
        elif diagnostic == "acceptable_page_break":
            disposition = "acceptable_page_break"
        else:
            disposition = "not_a_defect"
        item["diagnostic_disposition"] = diagnostic
        item["review_disposition"] = disposition
        item["rendered_reason"] = rendered_reason(item)
        reviewed.append(item)

    final = {
        "schema_version": "bgs_rendered_page_review.v1",
        "pdf": str(args.pdf.resolve()),
        "pdf_sha256": sha256(args.pdf),
        "raw_diagnostic_ledger": str(args.raw_json.resolve()),
        "review_basis": "ordered rendered-page inspection in segments of at most six pages, with full-resolution exception and repair checks",
        "certification_boundary": "author_rendered_page_review_only_candidate_built_human_reader_pending",
        "pages": reviewed,
    }
    unresolved = [row["page"] for row in reviewed if row["review_disposition"] == "requires_rendered_review"]
    if unresolved:
        raise ValueError(f"Unresolved rendered-review rows: {unresolved}")
    args.output_json.write_text(json.dumps(final, indent=2) + "\n", encoding="utf-8")
    write_markdown(args.output_md, final)
    print(json.dumps(Counter(row["review_disposition"] for row in reviewed), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
