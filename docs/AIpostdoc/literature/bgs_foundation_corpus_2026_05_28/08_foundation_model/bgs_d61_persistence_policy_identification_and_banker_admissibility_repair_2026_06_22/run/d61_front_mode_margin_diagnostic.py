#!/usr/bin/env python3
"""D61 source-backed mode-margin diagnostics.

This reads existing D59/D60 mode artifacts and computes two things D61 needs
before any new runtime branch:

1. banker admissibility margins implied by the BGS YAML/calibration chain;
2. proximity of persistence/root parameters to their estimated upper bounds.
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
RUN = PACKAGE / "run"
D60 = PACKAGE.parent / "bgs_d60_termspread_leverage_repair_2026_06_21"
D59 = PACKAGE.parent / "bgs_d59_source_code_alignment_repair_2026_06_21"
BASE_MOD = D60 / "local_inputs" / "d60_base_d59f.mod"

MODE_PATHS = {
    "source_calibration": None,
    "d59f_base_pass": D59 / "local_inputs" / "d59f_spreadgz_termsrc46_m4cov" / "Output" / "d59f_spreadgz_termsrc46_m4cov_mode.mat",
    "d59g_phiy_fail": D59 / "local_inputs" / "d59g_phiy_from_f46_m4cov" / "Output" / "d59g_phiy_from_f46_m4cov_mode.mat",
    "d59g_lev_fail": D59 / "local_inputs" / "d59g_lev_from_f46_m4cov" / "Output" / "d59g_lev_from_f46_m4cov_mode.mat",
    "d59g_theta_fail": D59 / "local_inputs" / "d59g_theta_from_f46_m4cov" / "Output" / "d59g_theta_from_f46_m4cov_mode.mat",
    "d59g_lcbl_fail": D59 / "local_inputs" / "d59g_lcbl_from_f46_m4cov" / "Output" / "d59g_lcbl_from_f46_m4cov_mode.mat",
    "d59g_pac_fail": D59 / "local_inputs" / "d59g_pac_from_f46_m4cov" / "Output" / "d59g_pac_from_f46_m4cov_mode.mat",
    "d60b_phiy_rhoisrc_fail": D60 / "local_inputs" / "d60b_phiyactive_rhoisrc_m4cov" / "Output" / "d60b_phiyactive_rhoisrc_m4cov_mode.mat",
    "d60b_pac_rhoisrc_fail": D60 / "local_inputs" / "d60b_pacactive_rhoisrc_m4cov" / "Output" / "d60b_pacactive_rhoisrc_m4cov_mode.mat",
    "d60c_pac_risrc_rb2src_fail": D60 / "local_inputs" / "d60c_pac_risrc_rb2src_m4cov" / "Output" / "d60c_pac_risrc_rb2src_m4cov_mode.mat",
    "d60d_lev_source_banker_support_fail": D60 / "local_inputs" / "d60d_lev_sb" / "Output" / "d60d_lev_sb_mode.mat",
    "d60d_theta_source_banker_support_fail": D60 / "local_inputs" / "d60d_theta_sb" / "Output" / "d60d_theta_sb_mode.mat",
    "d60d_lcbl_source_banker_support_fail": D60 / "local_inputs" / "d60d_lcbl_sb" / "Output" / "d60d_lcbl_sb_mode.mat",
    "d60e_lev_source_banker_rhoz_support_fail": D60 / "local_inputs" / "d60e_lev_sbrz" / "Output" / "d60e_lev_sbrz_mode.mat",
    "d60e_lcbl_source_banker_rhoz_support_fail": D60 / "local_inputs" / "d60e_lcbl_sbrz" / "Output" / "d60e_lcbl_sbrz_mode.mat",
    "d61a_lev_sb_phiyfix": PACKAGE / "local_inputs" / "d61a_lev_sb_phiyfix" / "Output" / "d61a_lev_sb_phiyfix_mode.mat",
    "d61a_lcbl_sb_phiyfix": PACKAGE / "local_inputs" / "d61a_lcbl_sb_phiyfix" / "Output" / "d61a_lcbl_sb_phiyfix_mode.mat",
    "d61a_pac_sb_rirb2_phiyfix": PACKAGE / "local_inputs" / "d61a_pac_sb_rirb2_phiyfix" / "Output" / "d61a_pac_sb_rirb2_phiyfix_mode.mat",
    "d61a_phiy_active_sbri": PACKAGE / "local_inputs" / "d61a_phiy_active_sbri" / "Output" / "d61a_phiy_active_sbri_mode.mat",
    "d61b_lev_sb_phiy_rwfix": PACKAGE / "local_inputs" / "d61b_lev_sb_phiy_rwfix" / "Output" / "d61b_lev_sb_phiy_rwfix_mode.mat",
    "d61b_lcbl_sb_phiy_rwfix": PACKAGE / "local_inputs" / "d61b_lcbl_sb_phiy_rwfix" / "Output" / "d61b_lcbl_sb_phiy_rwfix_mode.mat",
    "d61b_pac_sb_rirb2_phiy_rwfix": PACKAGE / "local_inputs" / "d61b_pac_sb_rirb2_phiy_rwfix" / "Output" / "d61b_pac_sb_rirb2_phiy_rwfix_mode.mat",
    "d61b_phiy_active_sbri_rwfix": PACKAGE / "local_inputs" / "d61b_phiy_active_sbri_rwfix" / "Output" / "d61b_phiy_active_sbri_rwfix_mode.mat",
    "d61c_lev_sb_phiy_rw_rzfix": PACKAGE / "local_inputs" / "d61c_lev_sb_phiy_rw_rzfix" / "Output" / "d61c_lev_sb_phiy_rw_rzfix_mode.mat",
    "d61c_lcbl_sb_phiy_rw_rzfix": PACKAGE / "local_inputs" / "d61c_lcbl_sb_phiy_rw_rzfix" / "Output" / "d61c_lcbl_sb_phiy_rw_rzfix_mode.mat",
    "d61c_phiy_active_sbri_rw_rzfix": PACKAGE / "local_inputs" / "d61c_phiy_active_sbri_rw_rzfix" / "Output" / "d61c_phiy_active_sbri_rw_rzfix_mode.mat",
}

ROWCOL_DIAGNOSTICS = {
    "d60d_lev_source_banker_support_fail": D60 / "run" / "d60d_lev_sb_hessian_rowcol_diagnostic.tsv",
    "d60d_theta_source_banker_support_fail": D60 / "run" / "d60d_theta_sb_hessian_rowcol_diagnostic.tsv",
    "d60d_lcbl_source_banker_support_fail": D60 / "run" / "d60d_lcbl_sb_hessian_rowcol_diagnostic.tsv",
    "d60e_lev_source_banker_rhoz_support_fail": D60 / "run" / "d60e_lev_sbrz_hessian_rowcol_diagnostic.tsv",
    "d60e_lcbl_source_banker_rhoz_support_fail": D60 / "run" / "d60e_lcbl_sbrz_hessian_rowcol_diagnostic.tsv",
    "d61a_lev_sb_phiyfix": PACKAGE / "run" / "d61a_lev_sb_phiyfix_hessian_rowcol_diagnostic.tsv",
    "d61a_lcbl_sb_phiyfix": PACKAGE / "run" / "d61a_lcbl_sb_phiyfix_hessian_rowcol_diagnostic.tsv",
    "d61a_pac_sb_rirb2_phiyfix": PACKAGE / "run" / "d61a_pac_sb_rirb2_phiyfix_hessian_rowcol_diagnostic.tsv",
    "d61a_phiy_active_sbri": PACKAGE / "run" / "d61a_phiy_active_sbri_hessian_rowcol_diagnostic.tsv",
    "d61b_lev_sb_phiy_rwfix": PACKAGE / "run" / "d61b_lev_sb_phiy_rwfix_hessian_rowcol_diagnostic.tsv",
    "d61b_lcbl_sb_phiy_rwfix": PACKAGE / "run" / "d61b_lcbl_sb_phiy_rwfix_hessian_rowcol_diagnostic.tsv",
    "d61b_pac_sb_rirb2_phiy_rwfix": PACKAGE / "run" / "d61b_pac_sb_rirb2_phiy_rwfix_hessian_rowcol_diagnostic.tsv",
    "d61b_phiy_active_sbri_rwfix": PACKAGE / "run" / "d61b_phiy_active_sbri_rwfix_hessian_rowcol_diagnostic.tsv",
    "d61c_lev_sb_phiy_rw_rzfix": PACKAGE / "run" / "d61c_lev_sb_phiy_rw_rzfix_hessian_rowcol_diagnostic.tsv",
    "d61c_lcbl_sb_phiy_rw_rzfix": PACKAGE / "run" / "d61c_lcbl_sb_phiy_rw_rzfix_hessian_rowcol_diagnostic.tsv",
    "d61c_phiy_active_sbri_rw_rzfix": PACKAGE / "run" / "d61c_phiy_active_sbri_rw_rzfix_hessian_rowcol_diagnostic.tsv",
}

SOURCE = {
    "trend": 0.4123,
    "mean_Pi": 0.5475,
    "tpr_beta": 0.25,
    "sig_c": 1.5,
    "mean_term_spread": 0.1975,
    "mean_spread": 0.5739,
    "LEV": 2.0,
    "alpha": 0.1901,
    "Phi_p": 1.8,
    "G_Y": 0.18,
    "lamb_w": 1.1,
    "theta": 0.95,
    "rho_cbl": 0.5,
    "lamb_cbl": 2.0,
    "pac": 1.0,
    "phi_y": 0.125,
    "rho_i": 0.5,
    "rho_z": 0.7,
    "rho_p": 0.7,
    "rho_w": 0.7,
    "rootb1": 0.95,
    "rootb2": 0.55,
    "rootk1": 0.95,
    "rootk2": 0.55,
}


def parse_assignments(path: Path) -> dict[str, float]:
    text = path.read_text(encoding="utf-8")
    out: dict[str, float] = {}
    for line in text.splitlines():
        match = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([-+0-9.eE]+)\s*;", line)
        if match:
            out[match.group(1)] = float(match.group(2))
    return out


def mat_names(raw: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in np.asarray(raw)[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def mode_values(path: Path | None) -> tuple[dict[str, float], dict[str, Any]]:
    if path is None:
        return dict(SOURCE), {"mode_present": "source_calibration"}
    meta: dict[str, Any] = {"mode_path": str(path.relative_to(ROOT)), "mode_present": path.exists()}
    if not path.exists():
        return {}, meta
    data = sio.loadmat(path)
    names = mat_names(data["parameter_names"])
    vals = np.asarray(data["xparam1"], dtype=float).reshape(-1)
    meta["parameter_count"] = len(names)
    meta["fval"] = float(np.asarray(data.get("fval", [[math.nan]])).reshape(-1)[0])
    if "hh" in data:
        hh = np.asarray(data["hh"], dtype=float)
        meta["hh_nonfinite_entries"] = int((~np.isfinite(hh)).sum())
        meta["hh_finite"] = bool(np.isfinite(hh).all())
        if np.isfinite(hh).all():
            try:
                np.linalg.cholesky(hh)
                meta["hh_pd"] = True
            except Exception:
                meta["hh_pd"] = False
        else:
            meta["hh_pd"] = False
    return dict(zip(names, [float(x) for x in vals])), meta


def banker_chain(params: dict[str, float]) -> dict[str, Any]:
    p = dict(params)
    delta = p["delta"]
    G_Y = p["G_Y"]
    lamb_w = p["lamb_w"]
    theta = p["theta"]
    mat = p["mat"]
    r_c = p["r_c"]
    B_Y = p["B_Y"]
    LEV = p["LEV"]
    mean_spread = p["mean_spread"]
    mean_term_spread = p["mean_term_spread"]
    trend = p["trend"]
    mean_Pi = p["mean_Pi"]
    alpha = p["alpha"]
    sig_c = p["sig_c"]
    Phi_p = p["Phi_p"]
    tpr_beta = p["tpr_beta"]
    rho_cbl = p["rho_cbl"]
    lamb_cbl = p["lamb_cbl"]

    gamma = trend / 100 + 1
    beta = 100 / (tpr_beta + 100)
    PI = mean_Pi / 100 + 1
    betabar = beta * gamma ** (-sig_c)
    R = 1 / (beta * gamma ** (-sig_c))
    RB = R + mean_term_spread / 100
    RK = RB + mean_spread / 100
    MPK = RK - (1 - delta)
    W = (alpha**alpha * (1 - alpha) ** (1 - alpha) / (Phi_p * MPK**alpha)) ** (1 / (1 - alpha))
    I_K = (1 - (1 - delta) / gamma) * gamma
    L_K = (1 - alpha) / alpha * MPK / W
    K_Y = Phi_p * L_K ** (alpha - 1)
    I_Y = I_K * K_Y
    C_Y = 1 - G_Y - I_Y
    QB = r_c / (RB - mat)
    BB_Y = B_Y * 0.25
    KB_Y = K_Y * 0.5
    A = KB_Y + QB * BB_Y
    N_Y = A / LEV
    D_Y = A * (1 - 1 / LEV)
    old_return_net = RK * KB_Y + RB * QB * BB_Y - R * D_Y
    N_O = theta / gamma * old_return_net
    N_N = N_Y - N_O
    asset_growth = ((RK - R) * KB_Y + (RB - R) * QB * BB_Y + R * N_Y) / N_Y * gamma
    OM_den = 1 - betabar * theta * asset_growth
    OM = (1 - theta) / OM_den
    NU_N = betabar * OM * R
    NU_B = betabar * OM * (RB - R)
    NU_K = betabar * OM * (RK - R)
    LAMB_den = KB_Y + (RB - R) / (RK - R) * QB * BB_Y
    LAMB_K = (NU_K * KB_Y + NU_B * QB * BB_Y + NU_N * N_Y) / LAMB_den
    MU_den = LAMB_K - NU_K
    MU = NU_K / MU_den
    NU_CBL_den = 1 - betabar * theta * rho_cbl * (1 + MU)
    NU_CBL = betabar * theta * rho_cbl * (MU * lamb_cbl + OM * R) / NU_CBL_den

    theta_max_nn = gamma * N_Y / old_return_net if old_return_net != 0 else math.nan
    theta_max_om = 1 / (betabar * asset_growth) if betabar * asset_growth != 0 else math.nan
    theta_admissible_cap = min(theta_max_nn, theta_max_om)

    numeric = [
        gamma, beta, R, RB, RK, MPK, W, K_Y, I_Y, C_Y, QB, N_Y, D_Y,
        old_return_net, N_O, N_N, asset_growth, OM_den, OM, NU_N, NU_B,
        NU_K, LAMB_den, LAMB_K, MU_den, MU, NU_CBL_den, NU_CBL,
        theta_max_nn, theta_max_om,
    ]
    return {
        "RB_minus_mat": RB - mat,
        "QB": QB,
        "LEV": LEV,
        "theta": theta,
        "rho_cbl": rho_cbl,
        "lamb_cbl": lamb_cbl,
        "mean_term_spread": mean_term_spread,
        "mean_spread": mean_spread,
        "N_Y": N_Y,
        "D_Y": D_Y,
        "old_return_net": old_return_net,
        "N_N": N_N,
        "N_N_over_N_Y": N_N / N_Y if N_Y else math.nan,
        "asset_growth": asset_growth,
        "OM_den": OM_den,
        "OM": OM,
        "MU_den": MU_den,
        "MU": MU,
        "NU_CBL_den": NU_CBL_den,
        "NU_CBL": NU_CBL,
        "theta_max_N_N_positive": theta_max_nn,
        "theta_max_OM_den_positive": theta_max_om,
        "theta_admissible_cap": theta_admissible_cap,
        "theta_margin_to_N_N_cap": theta_max_nn - theta,
        "theta_margin_to_OM_cap": theta_max_om - theta,
        "finite": bool(np.isfinite(np.asarray(numeric, dtype=float)).all()),
        "admissible": bool(N_N > 0 and OM_den > 0 and NU_CBL_den > 0 and np.isfinite(np.asarray(numeric, dtype=float)).all()),
    }


def rowcol_summary(path: Path | None) -> str:
    if path is None or not path.exists():
        return ""
    rows = path.read_text(encoding="utf-8").splitlines()
    if len(rows) <= 1:
        return ""
    pieces = []
    for row in rows[1:6]:
        parts = row.split("\t")
        if len(parts) >= 4:
            pieces.append(f"{parts[0]}:{parts[3]}")
    return ",".join(pieces)


def parameter_margins(params: dict[str, float]) -> dict[str, float]:
    keys = ["rho_i", "rho_z", "rho_p", "rho_w", "rho", "rho_r", "rho_u", "rho_cbl", "rootb1", "rootb2", "rootk1", "rootk2", "phi_y", "pac"]
    out: dict[str, float] = {}
    for key in keys:
        if key in params:
            out[key] = float(params[key])
            upper = 0.999
            if key == "phi_y":
                upper = 0.5
            elif key == "pac":
                upper = 20.0
            out[f"{key}_upper_distance"] = upper - float(params[key])
    return out


def main() -> None:
    assignments = parse_assignments(BASE_MOD)
    records: list[dict[str, Any]] = []
    for label, mode_path in MODE_PATHS.items():
        vals, meta = mode_values(mode_path)
        if not vals:
            records.append({"label": label, **meta, "status": "missing_mode"})
            continue
        params = dict(assignments)
        params.update(vals)
        chain = banker_chain(params)
        margins = parameter_margins(params)
        records.append(
            {
                "label": label,
                **meta,
                **chain,
                **margins,
                "bad_hessian_top": rowcol_summary(ROWCOL_DIAGNOSTICS.get(label)),
            }
        )

    out = {
        "question": "D61 F1/F2 margin diagnostic for banker admissibility and persistence-boundary proximity.",
        "source_chain": "BGS YAML calibration rows 191-204, mirrored by D60 dynamic parafunc bridge.",
        "non_claim": "Diagnostic only; no posterior, convergence, final BGS, or model-truth claim.",
        "records": records,
    }
    RUN.mkdir(parents=True, exist_ok=True)
    (RUN / "d61_front_mode_margin_diagnostic.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    keys = [
        "label", "admissible", "finite", "hh_nonfinite_entries", "hh_pd",
        "theta", "theta_admissible_cap", "theta_margin_to_N_N_cap", "theta_margin_to_OM_cap",
        "N_N_over_N_Y", "OM_den", "OM", "NU_CBL_den", "NU_CBL",
        "rho_i", "rho_i_upper_distance", "rho_z", "rho_z_upper_distance",
        "rho_p", "rho_p_upper_distance", "rho_w", "rho_w_upper_distance",
        "rootb2", "rootb2_upper_distance", "phi_y", "phi_y_upper_distance",
        "pac", "pac_upper_distance", "bad_hessian_top",
    ]
    lines = ["\t".join(keys)]
    for record in records:
        lines.append("\t".join(str(record.get(key, "")) for key in keys))
    (RUN / "d61_front_mode_margin_diagnostic.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 diagnostic | Ran D61 F1/F2 mode-margin diagnostic for banker admissibility and persistence-boundary proximity. | `run/d61_front_mode_margin_diagnostic.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
