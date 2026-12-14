#!/usr/bin/env python3
"""Create D56F stage variants from the dynamic full bridge."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
BASE = LOCAL / "d56f_dynamic_parafunc_full.mod"
DATA = LOCAL / "BGS_est_data_d56f.csv"
OUT_SMOKE = LOCAL / "d56f_dynamic_parafunc_smoke.mod"
OUT_MODE = LOCAL / "d56f_dynamic_parafunc_mode5.mod"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def make_variant(out_path: Path, model_name: str, estimation_line: str, label: str) -> None:
    text = BASE.read_text(encoding="utf-8")
    text = text.replace("d56f_dynamic_parafunc_full", model_name)
    text = text.replace(
        "// D56F PACKAGE-LOCAL BRIDGE: dynamic parafunc recomputation diagnostic after D56E.",
        f"// D56F PACKAGE-LOCAL BRIDGE: {label}.",
    )
    text = text.replace(
        "estimation(datafile='BGS_est_data_d56f.csv', first_obs=1, nobs=187, mode_compute=5, mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);",
        estimation_line,
    )
    out_path.write_text(text, encoding="utf-8")


def main() -> None:
    make_variant(
        OUT_SMOKE,
        "d56f_dynamic_parafunc_smoke",
        "estimation(datafile='BGS_est_data_d56f.csv', first_obs=1, nobs=187, mode_compute=0, mh_replic=0, lik_init=2, prefilter=0, nodisplay, nograph, nodiagnostic);",
        "dynamic parafunc recomputation smoke likelihood diagnostic after D56E",
    )
    make_variant(
        OUT_MODE,
        "d56f_dynamic_parafunc_mode5",
        "estimation(datafile='BGS_est_data_d56f.csv', first_obs=1, nobs=187, mode_compute=5, mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);",
        "dynamic parafunc recomputation full-surface mode/covariance diagnostic after D56E",
    )
    rows = [
        "variant_id\tpath\tbase_sha256\tvariant_sha256\tdata_sha256\trole",
        "\t".join(
            [
                "d56f_dynamic_parafunc_smoke",
                str(OUT_SMOKE.relative_to(ROOT)),
                sha256(BASE),
                sha256(OUT_SMOKE),
                sha256(DATA),
                "mode_compute=0 mh_replic=0 likelihood smoke",
            ]
        ),
        "\t".join(
            [
                "d56f_dynamic_parafunc_mode5",
                str(OUT_MODE.relative_to(ROOT)),
                sha256(BASE),
                sha256(OUT_MODE),
                sha256(DATA),
                "mode_compute=5 cova_compute=1 full-surface mode gate",
            ]
        ),
    ]
    (PACKAGE / "run/d56f_stage_variant_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
