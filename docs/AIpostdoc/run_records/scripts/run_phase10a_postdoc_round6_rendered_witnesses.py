#!/usr/bin/env python3
"""Phase 10a Round 6: rendered page and equation-region witness manifest.

Round 5 showed that extracted text is not enough for thesis-grade derivations. This script crops
stable page-image witnesses from already-rendered local PDF pages and writes a manifest with hashes
and interpretation notes. It does not perform OCR and does not claim final equation correctness.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from PIL import Image


ROOT = Path("docs/FullRealLifeCaseStudy")
ROUND6 = ROOT / "09_review_loops" / "phase10a_postdoc_round_06"
PAGES = ROUND6 / "rendered_pages"
CROPS = ROUND6 / "equation_crops"
HK = timezone(timedelta(hours=5))
NOW = datetime.now(HK).replace(microsecond=0).isoformat()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def crop(spec: dict) -> dict:
    src = PAGES / spec["source"]
    dst = CROPS / spec["file"]
    CROPS.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as image:
        box = tuple(spec["box"])
        cropped = image.crop(box)
        cropped.save(dst)
    return {
        **spec,
        "path": str(dst),
        "source_path": str(src),
        "source_sha256": sha256(src),
        "sha256": sha256(dst),
        "size_bytes": dst.stat().st_size,
        "image_size": Image.open(dst).size,
    }


def main() -> None:
    specs = [
        {
            "id": "bank_page49_balance_networth_entry",
            "source": "page_049.png",
            "file": "bank_page49_balance_networth_entry.png",
            "pdf_page": 49,
            "box": [170, 250, 1190, 1430],
            "objects": ["C.22 bank balance sheet", "C.24 old-bank net worth", "C.25 new-bank net worth"],
            "interpretation": "Primitive banking balance-sheet and net-worth witnesses.",
        },
        {
            "id": "bank_page50_incentive_focs",
            "source": "page_050.png",
            "file": "bank_page50_incentive_focs.png",
            "pdf_page": 50,
            "box": [165, 220, 1210, 1530],
            "objects": ["C.26 aggregate net worth", "C.27 incentive constraint", "C.28 value function", "C.29-C.31 FOCs"],
            "interpretation": "Primitive witness for deriving C.71 from the binding incentive-constraint FOC.",
        },
        {
            "id": "household_page54_c52_c56",
            "source": "page_054.png",
            "file": "household_page54_c52_c56.png",
            "pdf_page": 54,
            "box": [160, 620, 1210, 1530],
            "objects": ["C.52 Euler equation", "C.53 deposit rate", "C.54 Fisher equation", "C.55-C.56 portfolio FOCs"],
            "interpretation": "Household witness for C.52-C.56 and Smets-Wouters reference statement.",
        },
        {
            "id": "real_side_page55_c57_c68",
            "source": "page_055.png",
            "file": "real_side_page55_c57_c68.png",
            "pdf_page": 55,
            "box": [165, 170, 1220, 1460],
            "objects": ["C.57 MRS/habit", "C.58 investment", "C.59 capital accumulation", "C.60-C.68 real-side equations"],
            "interpretation": "Real-side and C.57 growth-normalization witness.",
        },
        {
            "id": "bank_page56_c69_c71",
            "source": "page_056.png",
            "file": "bank_page56_c69_c71.png",
            "pdf_page": 56,
            "box": [160, 760, 1220, 1430],
            "objects": ["C.69-C.70 banking FOCs", "C.71 linearized incentive-constraint FOC"],
            "interpretation": "Linearized banking witness. This crop is needed because text extraction garbles hats/subscripts.",
        },
        {
            "id": "bank_page57_c72_c81",
            "source": "page_057.png",
            "file": "bank_page57_c72_c81.png",
            "pdf_page": 57,
            "box": [160, 190, 1220, 1480],
            "objects": ["C.72-C.74 shadow values", "C.75 SDF", "C.76 old-bank law", "C.77 new-bank law", "C.80 lower bound"],
            "interpretation": "Rendered witness for C.75-C.80. Page image clarifies symbols that text extraction muddled.",
        },
    ]
    manifest = [crop(spec) for spec in specs]
    write(ROUND6 / "rendered_witness_manifest.json", json.dumps(manifest, indent=2))
    rows = [
        "| ID | Page | Crop | Objects | SHA256 prefix | Interpretation |",
        "| --- | ---: | --- | --- | --- | --- |",
    ]
    for item in manifest:
        rows.append(
            f"| `{item['id']}` | {item['pdf_page']} | `{item['path']}` | "
            f"{', '.join(item['objects'])} | `{item['sha256'][:12]}` | {item['interpretation']} |"
        )
    write(
        ROUND6 / "rendered_witness_manifest.md",
        f"""# Phase 10a Round 6 Rendered Witness Manifest

Date: {NOW}
Status: rendered page/equation-region witnesses from local PDF fixture.

## Purpose

Round 5 upgraded text witnesses and proof obligations, but text extraction garbled hats, subscripts,
and line breaks in key equations. Round 6 creates stable rendered witnesses so future Phase 10a
derivations and the final monograph can cite visual evidence rather than chat screenshots or loose
OCR snippets.

{chr(10).join(rows)}

## Interpretation

These crops are evidence objects, not equation corrections. They support later proof work by making
the source expressions auditable. A future ResearchAssistant page-crop tool should automate this
with equation bounding boxes, OCR alternatives, and source citations.
""",
    )
    write(
        ROUND6 / "postdoc_round6_report.md",
        f"""# Phase 10a Post-Doc Research Round 6

Date: {NOW}
Status: evidence-producing research pass; no final model/report promotion.

## Work Completed

- Rendered local PDF pages 49, 50, 54, 55, 56, and 57 at 160 dpi.
- Cropped equation-region witnesses for:
  - banking primitives C.22-C.31;
  - household C.52-C.56;
  - real-side C.57-C.68;
  - banking linearized C.69-C.71;
  - banking/policy C.72-C.81.
- Wrote SHA256 hashes for each page and crop.

## Local Promotions

The evidence quality of C.71, C.76, C.57, and C.52-C.56 witnesses improves from text-only to
rendered source-image backed. No mathematical equation is promoted to corrected or implementation
ready.

## Remaining Blockers

- Need coefficient-level derivations for C.71 and C.76.
- Need growth-normalized household derivation for C.52/C.57.
- Need equation-by-equation atlas linked to these rendered witnesses.
- Need raw-source data parity for the observable contract anomaly.
""",
    )


if __name__ == "__main__":
    main()
