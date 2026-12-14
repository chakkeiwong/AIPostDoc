#!/usr/bin/env python3
"""Create a D56H tiny mechanics variant from the finite/PD W48 mode."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"

SRC_MOD = LOCAL / "d56h_w48_freeze_phi_y_lev_m4cov.mod"
OUT_MOD = LOCAL / "d56h_w48_freeze_phi_y_lev_mh40.mod"
COVA1_MOD = LOCAL / "d56h_w48_freeze_phi_y_lev_mh40_cova1.mod"
DATA = LOCAL / "BGS_est_data_d56h.csv"
MODE_FILE_STEM = "d56h_w48_freeze_phi_y_lev_m4cov/Output/d56h_w48_freeze_phi_y_lev_m4cov_mode"
OLD_ESTIMATION = (
    "estimation(mode_file='d56h_w48_freeze_phi_y_lev_m4cov_start_mode', "
    "datafile='BGS_est_data_d56h.csv', first_obs=1, nobs=187, mode_compute=4, "
    "mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, cova_compute=1, "
    "lik_init=2, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);"
)
NEW_ESTIMATION_COVA0 = (
    "estimation(mode_file='"
    + MODE_FILE_STEM
    + "', datafile='BGS_est_data_d56h.csv', first_obs=1, nobs=187, "
    "mode_compute=0, mh_replic=40, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, "
    "cova_compute=0, lik_init=2, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);"
)
NEW_ESTIMATION_COVA1 = NEW_ESTIMATION_COVA0.replace("cova_compute=0", "cova_compute=1")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    text = SRC_MOD.read_text(encoding="utf-8")
    if OLD_ESTIMATION not in text:
        raise SystemExit("Expected D56H W48 estimation line not found")
    text = text.replace(
        "// D56F PACKAGE-LOCAL BRIDGE: dynamic parafunc boundary diagnostic; frozen=lamb_cbl,rho_g.",
        "// D56H PACKAGE-LOCAL MH40 CONFIRMATION: consume finite/PD W48 mode; mechanics only.",
    )
    text = text.replace(
        "DYNARE_SHORT_CONFIRMATION_MCMC_ONLY_IF_REAL_MODE_COVARIANCE_PASSES",
        "DYNARE_SHORT_CONFIRMATION_MCMC_AFTER_W48_FINITE_PD_MODE",
    )
    text = text.replace(OLD_ESTIMATION, NEW_ESTIMATION_COVA0)
    OUT_MOD.write_text(text, encoding="utf-8")

    cova1_text = text.replace(
        "// D56H PACKAGE-LOCAL MH40 CONFIRMATION: consume finite/PD W48 mode; mechanics only.",
        "// D56H PACKAGE-LOCAL MH40 COVA1 CONFIRMATION: consume finite/PD W48 mode; mechanics only.",
    ).replace(NEW_ESTIMATION_COVA0, NEW_ESTIMATION_COVA1)
    COVA1_MOD.write_text(cova1_text, encoding="utf-8")

    rows = [
        "field\tvalue",
        f"variant_id\t{OUT_MOD.stem}",
        f"source_mod\t{SRC_MOD.relative_to(ROOT)}",
        f"variant_mod\t{OUT_MOD.relative_to(ROOT)}",
        f"cova1_variant_mod\t{COVA1_MOD.relative_to(ROOT)}",
        f"data\t{DATA.relative_to(ROOT)}",
        f"mode_file\t{MODE_FILE_STEM}",
        f"source_mod_sha256\t{sha256(SRC_MOD)}",
        f"variant_mod_sha256\t{sha256(OUT_MOD)}",
        f"cova1_variant_mod_sha256\t{sha256(COVA1_MOD)}",
        f"data_sha256\t{sha256(DATA)}",
        "non_claim\tTiny mechanics variant only; no posterior validity, convergence, final BGS model, or production prior claim.",
    ]
    (PACKAGE / "run/d56h_w48_freeze_phi_y_lev_mh40_manifest.tsv").write_text(
        "\n".join(rows) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
