#!/usr/bin/env python3
"""Create a D56G mode_compute=4 covariance variant from the saved reduced mode."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
BASE = LOCAL / "d56g_w50_m4c0.mod"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    out = LOCAL / "d56g_w50_m4cov.mod"
    text = BASE.read_text(encoding="utf-8")
    text = text.replace("d56g_w50_m4c0", "d56g_w50_m4cov")
    text = text.replace("mode_file='d56g_w50_start_mode'", "mode_file='d56g_w50_m4c0/Output/d56g_w50_m4c0_mode'")
    text = text.replace("cova_compute=0", "cova_compute=1")
    text = text.replace(
        "// D56G optimizer-geometry diagnostic: mode_compute=4 and cova_compute=0; mode-save only, not covariance evidence.",
        (
            "// D56G covariance diagnostic: mode_compute=4 from saved reduced mode and cova_compute=1.\n"
            "// This may compute hh; finite/PD inspection is required before any mechanics or posterior claim."
        ),
    )
    out.write_text(text, encoding="utf-8")
    row = {
        "variant_id": "d56g_w50_m4cov",
        "path": str(out.relative_to(ROOT)),
        "base": str(BASE.relative_to(ROOT)),
        "mode_file": "d56g_w50_m4c0/Output/d56g_w50_m4c0_mode",
        "base_sha256": sha256(BASE),
        "variant_sha256": sha256(out),
        "role": "reduced dynamic mode_compute=4 covariance diagnostic from saved mode",
        "non_claim": "Requires mode-file finite/PD inspection; no posterior/final BGS claim.",
    }
    (PACKAGE / "run/d56g_m4_covariance_variant_manifest.json").write_text(json.dumps([row], indent=2) + "\n", encoding="utf-8")
    header = ["variant_id", "path", "base", "mode_file", "variant_sha256", "role", "non_claim"]
    (PACKAGE / "run/d56g_m4_covariance_variant_manifest.tsv").write_text(
        "\t".join(header) + "\n" + "\t".join(row[key] for key in header) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
