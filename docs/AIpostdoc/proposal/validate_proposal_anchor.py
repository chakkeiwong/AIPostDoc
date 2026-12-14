#!/usr/bin/env python3
"""Validate the canonical AI Junior PI proposal anchor."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "proposal_manifest.json"
README = ROOT / "README.md"
MASTER = ROOT / "ai_junior_pi_agent_build_master_program_2026_07_03.md"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pdf_pages(path: Path) -> int:
    output = subprocess.check_output(["pdfinfo", str(path)], text=True)
    match = re.search(r"^Pages:\s+(\d+)$", output, re.MULTILINE)
    if not match:
        raise RuntimeError(f"could not parse page count from {path}")
    return int(match.group(1))


def validate() -> dict[str, Any]:
    manifest = load_json(MANIFEST)
    source = Path(manifest["canonical_source"])
    pdf = Path(manifest["canonical_pdf"])
    vetoes: list[str] = []

    if not source.exists():
        vetoes.append("canonical_source_missing")
    if not pdf.exists():
        vetoes.append("canonical_pdf_missing")
    if source.exists() and sha256_file(source) != manifest["source_sha256"]:
        vetoes.append("source_hash_mismatch")
    if pdf.exists() and sha256_file(pdf) != manifest["pdf_sha256"]:
        vetoes.append("pdf_hash_mismatch")
    if pdf.exists() and pdf_pages(pdf) != manifest["page_count"]:
        vetoes.append("pdf_page_count_mismatch")
    if source.exists():
        line_count = sum(1 for _ in source.open(encoding="utf-8"))
        if line_count != manifest["source_line_count"]:
            vetoes.append("source_line_count_mismatch")

    for row in manifest.get("local_input_fragments", []):
        path = Path(row["path"])
        if not path.exists():
            vetoes.append(f"input_fragment_missing:{path.name}")
        elif sha256_file(path) != row["sha256"]:
            vetoes.append(f"input_fragment_hash_mismatch:{path.name}")

    readme = README.read_text(encoding="utf-8")
    master = MASTER.read_text(encoding="utf-8")
    for required in [
        "CANONICAL_AI_JUNIOR_PI_FULL_PROPOSAL_V0_ANCHOR",
        "159",
        "ai_junior_pi_full_proposal_v0.tex",
        "ai_junior_pi_full_proposal_v0.pdf",
    ]:
        if required not in readme:
            vetoes.append(f"readme_required_term_missing:{required}")
    for required in [
        "AI_JUNIOR_PI_AGENT_BUILD_MASTER_PROGRAM_DRAFT",
        "Build a rough prototype of AI Junior PI as specified in the proposal",
        "Safe supervision interval",
        "Capability 1: bad-paper reading and reconstruction",
        "Capability 2: proposal and paper development",
        "benchmark_lane_without_proposal_mapping",
    ]:
        if required not in master:
            vetoes.append(f"master_required_term_missing:{required}")

    result = {
        "status": "AI_JUNIOR_PI_PROPOSAL_ANCHOR_VALIDATION",
        "passes_validation": not vetoes,
        "vetoes": sorted(vetoes),
        "canonical_source": manifest["canonical_source"],
        "canonical_pdf": manifest["canonical_pdf"],
        "page_count": manifest["page_count"],
        "source_sha256": manifest["source_sha256"],
        "pdf_sha256": manifest["pdf_sha256"],
        "non_claim_boundary": [
            "proposal anchor validation only",
            "not product prototype evidence",
            "not funding readiness",
            "not benchmark victory",
        ],
    }
    return result


def main() -> int:
    result = validate()
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
