#!/usr/bin/env python3
"""Build D64 bounded mechanics candidate from the D64-H mode."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
RUN = PACKAGE / "run"

SRC_MOD = LOCAL / "d64h_pac_theta_phiy_levfix.mod"
SRC_MODE = LOCAL / "d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat"
SRC_DATA = LOCAL / "BGS_est_data_d64.csv"
MODE_COPY = LOCAL / "d64i_integrated_candidate_mode.mat"
MECH_MOD = LOCAL / "d64i_integrated_candidate_mh40.mod"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replace_estimation(text: str) -> str:
    repl = (
        "estimation(mode_file='d64i_integrated_candidate_mode', datafile='BGS_est_data_d64.csv', "
        "first_obs=1, nobs=187, mode_compute=0, mh_replic=40, mh_nblocks=1, "
        "mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, "
        "sub_draws=0, nodisplay, nograph, nodiagnostic);"
    )
    text, count = re.subn(r"estimation\(.*?\);", repl, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation replacement, got {count}")
    return text


def main() -> None:
    for path in (SRC_MOD, SRC_MODE, SRC_DATA):
        if not path.exists():
            raise FileNotFoundError(path)
    shutil.copy2(SRC_MODE, MODE_COPY)
    text = SRC_MOD.read_text(encoding="utf-8")
    text = (
        "// D64 bounded mechanics candidate from D64-H integrated finite/PD mode.\n"
        "// node_card = node_cards/d64_node_005_integrated_candidate_mechanics.md\n"
        "// Nonclaim: mechanics only; no posterior/convergence/final BGS truth claim.\n"
        + text
    )
    text = text.replace("d64h_pac_theta_phiy_levfix", "d64i_integrated_candidate_mh40")
    text = replace_estimation(text)
    MECH_MOD.write_text(text, encoding="utf-8")
    manifest = {
        "variant_id": "d64i_integrated_candidate_mh40",
        "source_candidate": str(SRC_MOD.relative_to(ROOT)),
        "source_mode": str(SRC_MODE.relative_to(ROOT)),
        "source_data": str(SRC_DATA.relative_to(ROOT)),
        "mechanics_mod": str(MECH_MOD.relative_to(ROOT)),
        "mode_copy": str(MODE_COPY.relative_to(ROOT)),
        "hashes": {
            "source_mod_sha256": sha256(SRC_MOD),
            "source_mode_sha256": sha256(SRC_MODE),
            "source_data_sha256": sha256(SRC_DATA),
            "mechanics_mod_sha256": sha256(MECH_MOD),
            "mode_copy_sha256": sha256(MODE_COPY),
        },
        "mechanics_contract": "mode_compute=0, mh_replic=40, mh_nblocks=1, cova_compute=1, no posterior/convergence claim",
    }
    (RUN / "d64i_integrated_candidate_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / "d64i_integrated_candidate_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 build | Built D64 integrated candidate bounded mechanics file from D64-H mode. | `run/d64i_integrated_candidate_manifest.*`; `local_inputs/d64i_integrated_candidate_mh40.mod` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
