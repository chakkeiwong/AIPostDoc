#!/usr/bin/env python3
"""Create D56E projected-mode short MH mechanics confirmation variant."""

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
SRC_MOD = D56D_PACKAGE / "local_inputs/d56d_freeze_both.mod"
SRC_DATA = D56D_PACKAGE / "local_inputs/BGS_est_data_d56d.csv"
LOCAL = PACKAGE / "local_inputs"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    data_out = LOCAL / "BGS_est_data_d56e_projected.csv"
    mod_out = LOCAL / "d56e_projected_mode_mh40.mod"
    data_out.write_bytes(SRC_DATA.read_bytes())
    text = SRC_MOD.read_text(encoding="utf-8")
    text = text.replace(
        "// D56D PACKAGE-LOCAL DIAGNOSTIC VARIANT: reviewed boundary repair after D56-C.",
        "// D56E PACKAGE-LOCAL PROJECTED-MODE CONFIRMATION: reduced 50-parameter mode file.",
    )
    text = text.replace("d56d_freeze_both", "d56e_projected_mode_mh40")
    text = text.replace("BGS_est_data_d56d.csv", "BGS_est_data_d56e_projected.csv")
    text = text.replace("mode_compute=5", "mode_compute=0")
    text = text.replace("mh_replic=0", "mh_replic=40")
    text = text.replace("mh_drop=0", "mh_drop=0")
    text = text.replace("cova_compute=1", "cova_compute=1")
    text = text.replace(
        "estimation(datafile=",
        "estimation(mode_file='../local_inputs/d56e_freeze_both_projected_mode/Output/d56e_freeze_both_projected_mode_mode', datafile=",
    )
    mod_out.write_text(text, encoding="utf-8")
    rows = [
        "variant_id\tpath\tsource_mod_sha256\tvariant_sha256\tdata_sha256\tmode_file",
        "\t".join(
            [
                "d56e_projected_mode_mh40",
                str(mod_out.relative_to(ROOT)),
                sha256(SRC_MOD),
                sha256(mod_out),
                sha256(data_out),
                "../local_inputs/d56e_freeze_both_projected_mode/Output/d56e_freeze_both_projected_mode_mode",
            ]
        ),
    ]
    (PACKAGE / "run/d56e_projected_confirmation_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
