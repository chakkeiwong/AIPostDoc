#!/usr/bin/env python3
"""D269 committee-submission gate over the current BGS monograph.

The gate is intentionally conservative. Text anchors prove that a condition is
visible in the report; they do not prove the underlying scientific claim.
Rows may pass as required-content rows while the overall committee submission
still remains blocked by permission or scientific boundaries.
"""

from __future__ import annotations

import csv
import json
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
REPORT_DIR = ROOT / "docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29"
TEXT_PATH = REPORT_DIR / "bgs_human_derivation_monograph_d176_pdf_text.txt"
TEX_PATH = REPORT_DIR / "bgs_human_derivation_monograph_d176.tex"
D268_DIR = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d268_committee_submission_objective_delta_blocker_queue_2026_07_01"
OUT_DIR = Path(__file__).resolve().parent


@dataclass
class GateRow:
    condition_id: str
    condition: str
    status: str
    evidence: str
    next_action: str
    stop_implication: str


def has_all(text: str, anchors: list[str]) -> bool:
    haystack = normalize(text)
    return all(normalize(anchor) in haystack for anchor in anchors)


def has_any(text: str, anchors: list[str]) -> bool:
    haystack = normalize(text)
    return any(normalize(anchor) in haystack for anchor in anchors)


def normalize(text: str) -> str:
    """Normalize TeX/PDF text anchors for conservative content checks.

    The PDF extractor sometimes emits control bytes for TeX ligatures and
    en-dashes. The gate therefore checks the compiled-PDF extraction together
    with the TeX source and uses whitespace/punctuation normalization.
    """
    text = unicodedata.normalize("NFKD", text)
    text = text.replace("--", "-")
    text = re.sub(r"[\x00-\x1f]+", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.lower()


def exists(rel: str) -> bool:
    return (D268_DIR / rel).exists()


def main() -> None:
    pdf_text = TEXT_PATH.read_text(encoding="utf-8", errors="replace")
    tex_text = TEX_PATH.read_text(encoding="utf-8", errors="replace")
    text = pdf_text + "\n\n" + tex_text

    rows: list[GateRow] = []

    figure_files = [
        "comparison_sheets/figure1_official_vs_generated_side_by_side.png",
        "comparison_sheets/figure2_official_vs_generated_side_by_side.png",
        "comparison_sheets/figure3_official_vs_generated_side_by_side.png",
        "comparison_sheets/figure4_official_vs_generated_side_by_side.png",
        "comparison_sheets/figure5_official_vs_generated_side_by_side.png",
    ]
    figures_present = all(exists(p) for p in figure_files) and has_all(
        text,
        [
            "embedded main-paper replication figures",
            "official-rendered side-by-side comparison sheets for",
            "object-level author-path replay and comparison",
        ],
    )
    rows.append(
        GateRow(
            "C01",
            "embedded main-paper replication/comparison figures",
            "PASS" if figures_present else "FAIL",
            "Figure 1--5 comparison sheets exist and are embedded in Chapter 12" if figures_present else "missing embedded Figure 1--5 comparison evidence",
            "If fail, rebuild report with embedded comparison sheets",
            "may stop only if all other rows are pass or true blockers",
        )
    )

    table_status = has_all(
        text,
        [
            "main tables and sampler access",
            "445,401,808",
            "authorized download",
            "bounded table-regeneration check",
        ],
    ) and exists("sampler_access_certificate.md")
    rows.append(
        GateRow(
            "C02",
            "main table comparison and sampler/access certificate",
            "PASS" if table_status else "FAIL",
            "Stored-draw table comparison is described; author sampler URL is reachable, and exact 445,401,808-byte sampler rerun is stated as an authorization-gated nonclaim" if table_status else "table/sampler status is missing or stale",
            "For stronger exact-table replication, authorize large public sampler capture, hash inspection, and exact mcmc_summary/table rerun",
            "required committee-report content passes; exact sampler-backed table replication remains a nonclaim",
        )
    )

    fig45 = has_all(
        text,
        [
            "figures 4 and 5 status",
            "bounded author-path artifacts for figures 4 and 5",
            "not exact sampler-backed reproduction",
        ],
    )
    rows.append(
        GateRow(
            "C03",
            "Figures 4--5 status",
            "PASS" if fig45 else "FAIL",
            "Report states bounded author-path Figure 4--5 diagnostics and exact-sampler nonclaim" if fig45 else "Figure 4--5 status missing",
            "If fail, patch Chapter 12 Figure 4--5 status",
            "may stop only if all other rows are pass or true blockers",
        )
    )

    appendix = has_all(
        text,
        [
            "appendix triage",
            "baseline posterior and convergence lane",
            "benchmark-mechanism lane",
            "robustness or model-extension lane",
        ],
    ) and exists("appendix_object_triage.md")
    rows.append(
        GateRow(
            "C04",
            "appendix triage",
            "PASS" if appendix else "FAIL",
            "Chapter 12 and appendix sidecar identify baseline posterior/convergence, mechanism, and robustness/extension lanes" if appendix else "appendix triage missing",
            "If fail, patch appendix triage and Chapter 12",
            "may stop only if all other rows are pass or true blockers",
        )
    )

    obc = has_all(
        text,
        [
            "obc boundary",
            "have not passed exact structural obc validation",
            "no accepted approximation-error bound",
        ],
    ) and exists("obc_current_status_certificate.md")
    rows.append(
        GateRow(
            "C05",
            "OBC boundary",
            "PASS" if obc else "FAIL",
            "Report and sidecar state official masks are runtime/approximation objects; exact OBC and accepted approximation remain unpassed" if obc else "OBC boundary missing",
            "Build accepted exact comparator, quantitative approximation bound, or source-backed corrected object",
            "required committee-report boundary passes; exact structural effect-size validation remains a nonclaim",
        )
    )

    surface = has_all(
        text,
        [
            "final candidate surface",
            "restricted d246 paper-shadow reconstruction",
            "not the final full-bgs model",
        ],
    ) and exists("final_surface_decision_packet.md")
    rows.append(
        GateRow(
            "C06",
            "final candidate-surface statement",
            "PASS" if surface else "FAIL",
            "D246 is declared as restricted committee surface; final full-BGS remains unselected" if surface else "candidate-surface statement missing",
            "Solve five-object CBL full-BGS candidate and rerun implementation/validation gates",
            "required committee-report surface statement passes; final full-BGS recovery remains a nonclaim",
        )
    )

    verdict = has_all(
        text,
        [
            "final verdict and nonclaims",
            "does not claim that the published paper is wrong",
            "full bgs model has been recovered",
            "exact sampler-backed tables 1 and 2 have been rerun",
        ],
    )
    rows.append(
        GateRow(
            "C07",
            "clear final verdict with nonclaims",
            "PASS" if verdict else "FAIL",
            "Final verdict states reproducible public output, restricted D246 bridge, active boundaries, and nonclaims" if verdict else "final verdict/nonclaims missing",
            "If fail, patch final verdict",
            "may stop only if all other rows are pass or true blockers",
        )
    )

    stale_phrases = [
        "blocked by missing sampler file",
        "figures 1--3 need formal comparison",
        "formal rendered-figure comparisons still need",
        "current code endpoint is a limited b16",
        "limited b16 is the surface of record",
    ]
    stale_hits = [p for p in stale_phrases if p in text.lower()]
    if has_any(
        text,
        [
            "not ``no public sampler exists.''",
            "not \"no public sampler exists.\"",
            "not 'no public sampler exists.'",
        ],
    ):
        stale_hits = [p for p in stale_hits if p != "no public sampler exists"]
    rows.append(
        GateRow(
            "C08",
            "stale-claim veto",
            "PASS" if not stale_hits else "FAIL",
            "No stale blocker phrases found" if not stale_hits else "; ".join(stale_hits),
            "Patch stale language before any stop",
            "hard veto if fail",
        )
    )

    statuses = {r.status for r in rows}
    if "FAIL" in statuses:
        overall = "FAIL_CONTINUE_SAFE_GAPS"
    else:
        overall = "COMMITTEE_SUBMISSION_REPORT_REQUIRED_CONTENT_PRESENT_WITH_NONCLAIMS"

    tsv_path = OUT_DIR / "d269_committee_submission_gate.tsv"
    with tsv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "condition_id",
                "condition",
                "status",
                "evidence",
                "next_action",
                "stop_implication",
            ],
            delimiter="\t",
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(row.__dict__)

    result = {
        "overall": overall,
        "rows": [row.__dict__ for row in rows],
        "text_path": str(TEXT_PATH),
        "tex_path": str(TEX_PATH),
        "d268_dir": str(D268_DIR),
        "tsv_path": str(tsv_path),
        "scope_boundary": "This gate certifies required reader-facing committee-report content, not final full-BGS recovery, exact sampler-backed posterior replication, exact OBC validation, or full appendix replication.",
    }
    result_path = OUT_DIR / "d269_committee_submission_gate_result.json"
    result_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
