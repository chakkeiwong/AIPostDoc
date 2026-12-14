#!/usr/bin/env python3
"""Create D56F warm-started mode-save diagnostics with cova_compute=0."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"


SPECS = [
    {
        "variant_id": "d56f_w50_cova0",
        "base": LOCAL / "d56f_dynamic_freeze_both_warm50_mode5.mod",
        "role": "reduced warm-start mode-save diagnostic without separate covariance gate",
    },
    {
        "variant_id": "d56f_w52_cova0",
        "base": LOCAL / "d56f_dynamic_parafunc_warm52_mode5.mod",
        "role": "full warm-start mode-save diagnostic without separate covariance gate",
    },
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def make_variant(spec: dict[str, str | Path]) -> dict[str, str]:
    variant_id = str(spec["variant_id"])
    base = Path(spec["base"])
    out_path = LOCAL / f"{variant_id}.mod"
    text = base.read_text(encoding="utf-8")
    text = text.replace(base.stem, variant_id)
    text = text.replace("cova_compute=1", "cova_compute=0")
    text = text.replace(
        "// D56F warm-start diagnostic:",
        "// D56F warm-start cova0 diagnostic: covariance gate intentionally skipped for blocker localization.\n// D56F warm-start diagnostic:",
    )
    out_path.write_text(text, encoding="utf-8")
    return {
        "variant_id": variant_id,
        "path": str(out_path.relative_to(ROOT)),
        "base": str(base.relative_to(ROOT)),
        "base_sha256": sha256(base),
        "variant_sha256": sha256(out_path),
        "role": str(spec["role"]),
        "non_claim": "cova_compute=0 mode-save diagnostic; not final covariance/posterior evidence.",
    }


def main() -> None:
    rows = [make_variant(spec) for spec in SPECS]
    (PACKAGE / "run/d56f_warm_cova0_variant_manifest.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    header = ["variant_id", "path", "base", "variant_sha256", "role", "non_claim"]
    lines = ["\t".join(header)]
    for row in rows:
        lines.append("\t".join(row[key] for key in header))
    (PACKAGE / "run/d56f_warm_cova0_variant_manifest.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
