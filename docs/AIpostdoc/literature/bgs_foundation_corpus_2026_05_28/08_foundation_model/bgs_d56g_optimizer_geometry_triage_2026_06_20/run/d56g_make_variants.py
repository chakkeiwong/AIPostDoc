#!/usr/bin/env python3
"""Create package-local D56G optimizer-geometry diagnostic variants."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
D56F = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56f_parafunc_dynamic_bridge_2026_06_20"
)

SRC_MOD = D56F / "local_inputs/d56f_dynamic_freeze_both_warm50_mode5.mod"
SRC_DATA = D56F / "local_inputs/BGS_est_data_d56f.csv"
SRC_START = D56F / "local_inputs/d56f_dynamic_freeze_both_warm50_start_mode.mat"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_variant() -> dict[str, str]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    data_out = LOCAL / "BGS_est_data_d56g.csv"
    start_out = LOCAL / "d56g_w50_start_mode.mat"
    mod_out = LOCAL / "d56g_w50_m4c0.mod"
    data_out.write_bytes(SRC_DATA.read_bytes())
    start_out.write_bytes(SRC_START.read_bytes())

    text = SRC_MOD.read_text(encoding="utf-8")
    text = text.replace("d56f_dynamic_freeze_both_warm50_mode5", "d56g_w50_m4c0")
    text = text.replace("BGS_est_data_d56f.csv", "BGS_est_data_d56g.csv")
    text = text.replace("d56f_dynamic_freeze_both_warm50_start_mode", "d56g_w50_start_mode")
    text = text.replace("mode_compute=5", "mode_compute=4")
    text = text.replace("cova_compute=1", "cova_compute=0")
    text = text.replace(
        "// D56F warm-start diagnostic:",
        (
            "// D56G optimizer-geometry diagnostic: mode_compute=4 and cova_compute=0; "
            "mode-save only, not covariance evidence.\n// D56F warm-start diagnostic:"
        ),
    )
    mod_out.write_text(text, encoding="utf-8")
    return {
        "variant_id": "d56g_w50_m4c0",
        "mod": str(mod_out.relative_to(ROOT)),
        "data": str(data_out.relative_to(ROOT)),
        "start_mode": str(start_out.relative_to(ROOT)),
        "source_mod": str(SRC_MOD.relative_to(ROOT)),
        "source_start": str(SRC_START.relative_to(ROOT)),
        "source_mod_sha256": sha256(SRC_MOD),
        "source_data_sha256": sha256(SRC_DATA),
        "source_start_sha256": sha256(SRC_START),
        "variant_sha256": sha256(mod_out),
        "data_sha256": sha256(data_out),
        "start_sha256": sha256(start_out),
        "role": "reduced dynamic warm-start mode_compute=4 cova0 mode-save diagnostic",
        "non_claim": "No covariance, posterior, convergence, or final BGS model claim.",
    }


def main() -> None:
    row = write_variant()
    (PACKAGE / "run/d56g_variant_manifest.json").write_text(json.dumps([row], indent=2) + "\n", encoding="utf-8")
    header = ["variant_id", "mod", "data", "start_mode", "variant_sha256", "role", "non_claim"]
    lines = ["\t".join(header), "\t".join(row[key] for key in header)]
    (PACKAGE / "run/d56g_variant_manifest.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
