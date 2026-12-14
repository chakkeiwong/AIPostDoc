#!/usr/bin/env python3
"""Create D56E package-local cova_compute=0 mode-save diagnostic variant."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
D56D_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56d_d57_supervised_prior_identification_matching_report_2026_06_20"
)
SRC_MOD = D56D_PACKAGE / "local_inputs/d56d_freeze_rho_g.mod"
SRC_DATA = D56D_PACKAGE / "local_inputs/BGS_est_data_d56d.csv"
OUT_DIR = PACKAGE / "local_inputs"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    data_out = OUT_DIR / "BGS_est_data_d56e.csv"
    mod_out = OUT_DIR / "d56e_freeze_rho_g_mode_save.mod"
    data_out.write_bytes(SRC_DATA.read_bytes())
    text = SRC_MOD.read_text(encoding="utf-8")
    text = text.replace(
        "// D56D PACKAGE-LOCAL DIAGNOSTIC VARIANT: reviewed boundary repair after D56-C.",
        "// D56E PACKAGE-LOCAL MODE-SAVE DIAGNOSTIC: cova_compute=0 after D56D timeout.",
    )
    text = text.replace("d56d_freeze_rho_g", "d56e_freeze_rho_g_mode_save")
    text = text.replace("BGS_est_data_d56d.csv", "BGS_est_data_d56e.csv")
    text = text.replace("cova_compute=1", "cova_compute=0")
    mod_out.write_text(text, encoding="utf-8")
    manifest = "\t".join(
        [
            "variant_id",
            "path",
            "source_mod_sha256",
            "variant_sha256",
            "data_sha256",
            "only_material_change",
        ]
    )
    row = "\t".join(
        [
            "d56e_freeze_rho_g_mode_save",
            str(mod_out.relative_to(ROOT)),
            sha256(SRC_MOD),
            sha256(mod_out),
            sha256(data_out),
            "cova_compute=0 plus package-local names/data",
        ]
    )
    (PACKAGE / "run/d56e_variant_manifest.tsv").write_text(manifest + "\n" + row + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
