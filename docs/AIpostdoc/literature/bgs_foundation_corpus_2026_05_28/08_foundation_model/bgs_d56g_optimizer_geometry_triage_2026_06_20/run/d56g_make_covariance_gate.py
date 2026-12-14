#!/usr/bin/env python3
"""Create a D56G covariance gate from a saved reduced dynamic mode file."""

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
    out = LOCAL / "d56g_w50_cov.mod"
    text = BASE.read_text(encoding="utf-8")
    text = text.replace("d56g_w50_m4c0", "d56g_w50_cov")
    text = text.replace("mode_file='d56g_w50_start_mode'", "mode_file='d56g_w50_m4c0/Output/d56g_w50_m4c0_mode'")
    text = text.replace("mode_compute=4", "mode_compute=0")
    text = text.replace("cova_compute=0", "cova_compute=1")
    text = text.replace(
        "// D56G optimizer-geometry diagnostic: mode_compute=4 and cova_compute=0; mode-save only, not covariance evidence.",
        (
            "// D56G covariance gate: consume saved d56g_w50_m4c0 mode with mode_compute=0 and cova_compute=1.\n"
            "// This tests covariance mechanics only; no posterior/convergence/final BGS claim."
        ),
    )
    out.write_text(text, encoding="utf-8")
    row = {
        "variant_id": "d56g_w50_cov",
        "path": str(out.relative_to(ROOT)),
        "base": str(BASE.relative_to(ROOT)),
        "base_sha256": sha256(BASE),
        "variant_sha256": sha256(out),
        "mode_file": "d56g_w50_m4c0/Output/d56g_w50_m4c0_mode",
        "role": "reduced dynamic saved-mode covariance gate",
        "non_claim": "Covariance gate only; no posterior validity or final BGS claim.",
    }
    (PACKAGE / "run/d56g_covariance_gate_manifest.json").write_text(json.dumps([row], indent=2) + "\n", encoding="utf-8")
    header = ["variant_id", "path", "base", "mode_file", "variant_sha256", "role", "non_claim"]
    (PACKAGE / "run/d56g_covariance_gate_manifest.tsv").write_text(
        "\t".join(header) + "\n" + "\t".join(row[key] for key in header) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
