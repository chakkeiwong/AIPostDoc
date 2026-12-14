#!/usr/bin/env python3
"""Evaluate the BGS term-spread/leverage steady-state chain for D60."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
RUN = PACKAGE / "run"
D59_PACKAGE = PACKAGE.parent / "bgs_d59_source_code_alignment_repair_2026_06_21"
D59_LOCAL = D59_PACKAGE / "local_inputs"
BASE_MOD = D59_LOCAL / "d59f_spreadgz_termsrc46_m4cov.mod"

MODE_PATHS = {
    "d59f_base_pass": D59_LOCAL / "d59f_spreadgz_termsrc46_m4cov" / "Output" / "d59f_spreadgz_termsrc46_m4cov_mode.mat",
    "d59g_lev_fail": D59_LOCAL / "d59g_lev_from_f46_m4cov" / "Output" / "d59g_lev_from_f46_m4cov_mode.mat",
    "d60b_lev_rhozfmode_fail": PACKAGE / "local_inputs" / "d60b_levactive_rhozfmode_m4cov" / "Output" / "d60b_levactive_rhozfmode_m4cov_mode.mat",
    "d60b_lev_rhozsrc_fail": PACKAGE / "local_inputs" / "d60b_levactive_rhozsrc_m4cov" / "Output" / "d60b_levactive_rhozsrc_m4cov_mode.mat",
    "d60c_lev_rzsrc_rwsrc_fail": PACKAGE / "local_inputs" / "d60c_lev_rzsrc_rwsrc_m4cov" / "Output" / "d60c_lev_rzsrc_rwsrc_m4cov_mode.mat",
    "d60b_pac_rhoisrc_fail": PACKAGE / "local_inputs" / "d60b_pacactive_rhoisrc_m4cov" / "Output" / "d60b_pacactive_rhoisrc_m4cov_mode.mat",
    "d60c_pac_risrc_rb2src_fail": PACKAGE / "local_inputs" / "d60c_pac_risrc_rb2src_m4cov" / "Output" / "d60c_pac_risrc_rb2src_m4cov_mode.mat",
    "d60d_lev_source_banker_support_fail": PACKAGE / "local_inputs" / "d60d_lev_sb" / "Output" / "d60d_lev_sb_mode.mat",
    "d60d_theta_source_banker_support_fail": PACKAGE / "local_inputs" / "d60d_theta_sb" / "Output" / "d60d_theta_sb_mode.mat",
    "d60d_lcbl_source_banker_support_fail": PACKAGE / "local_inputs" / "d60d_lcbl_sb" / "Output" / "d60d_lcbl_sb_mode.mat",
    "d60e_lev_source_banker_rhoz_support_fail": PACKAGE / "local_inputs" / "d60e_lev_sbrz" / "Output" / "d60e_lev_sbrz_mode.mat",
    "d60e_lcbl_source_banker_rhoz_support_fail": PACKAGE / "local_inputs" / "d60e_lcbl_sbrz" / "Output" / "d60e_lcbl_sbrz_mode.mat",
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
}


def parse_assignments(path: Path) -> dict[str, float]:
    text = path.read_text(encoding="utf-8")
    out: dict[str, float] = {}
    for line in text.splitlines():
        m = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([-+0-9.eE]+)\s*;", line)
        if m:
            out[m.group(1)] = float(m.group(2))
    return out


def mat_names(raw: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in np.asarray(raw)[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def mode_values(path: Path) -> dict[str, float]:
    if not path.exists():
        return {}
    data = sio.loadmat(path)
    names = mat_names(data["parameter_names"])
    vals = np.asarray(data["xparam1"], dtype=float).reshape(-1)
    return dict(zip(names, [float(x) for x in vals]))


def chain(params: dict[str, float]) -> dict[str, Any]:
    p = dict(params)
    delta = p["delta"]
    G_Y = p["G_Y"]
    epsilon = p["epsilon"]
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
    zeta_p = p["zeta_p"]
    zeta_w = p["zeta_w"]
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
    K_Y = Phi_p * (L_K) ** (alpha - 1)
    I_Y = I_K * K_Y
    C_Y = 1 - G_Y - I_Y
    QB = r_c / (RB - mat)
    BB_Y = B_Y * 0.25
    KB_Y = K_Y * 0.5
    N_Y = (KB_Y + QB * BB_Y) / LEV
    D_Y = (KB_Y + QB * BB_Y) * (1 - 1 / LEV)
    N_O = theta / gamma * (RK * KB_Y + RB * QB * BB_Y - R * D_Y)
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
    return {
        "gamma": gamma,
        "beta": beta,
        "R": R,
        "RB": RB,
        "RB_minus_mat": RB - mat,
        "RK": RK,
        "RK_minus_R": RK - R,
        "RB_minus_R": RB - R,
        "MPK": MPK,
        "W": W,
        "K_Y": K_Y,
        "I_Y": I_Y,
        "C_Y": C_Y,
        "QB": QB,
        "KB_Y": KB_Y,
        "BB_Y": BB_Y,
        "N_Y": N_Y,
        "D_Y": D_Y,
        "N_O": N_O,
        "N_N": N_N,
        "N_N_over_N_Y": N_N / N_Y if N_Y else None,
        "asset_growth": asset_growth,
        "OM_den": OM_den,
        "OM": OM,
        "NU_N": NU_N,
        "NU_B": NU_B,
        "NU_K": NU_K,
        "LAMB_den": LAMB_den,
        "LAMB_K": LAMB_K,
        "MU_den": MU_den,
        "MU": MU,
        "NU_CBL_den": NU_CBL_den,
        "NU_CBL": NU_CBL,
        "finite": bool(np.isfinite(list(filter(lambda x: x is not None, [
            gamma, beta, R, RB, RK, MPK, W, K_Y, I_Y, C_Y, QB, N_Y, D_Y,
            N_O, N_N, asset_growth, OM_den, OM, NU_N, NU_B, NU_K, LAMB_K,
            MU, NU_CBL,
        ]))).all()),
    }


def scenario(label: str, overrides: dict[str, float], assignments: dict[str, float]) -> dict[str, Any]:
    params = dict(assignments)
    params.update(overrides)
    return {
        "label": label,
        "overrides": overrides,
        "chain": chain(params),
    }


def main() -> None:
    assignments = parse_assignments(BASE_MOD)
    scenarios = [scenario("source_calibration", SOURCE, assignments)]
    for label, path in MODE_PATHS.items():
        vals = mode_values(path)
        if not vals:
            scenarios.append({"label": label, "missing_mode": str(path.relative_to(ROOT))})
            continue
        scenarios.append(scenario(label, vals, assignments))
    out = {
        "source": str(BASE_MOD.relative_to(ROOT)),
        "non_claim": "D60 term-spread chain diagnostic only; no posterior/convergence/final BGS claim.",
        "scenarios": scenarios,
    }
    out_json = RUN / "d60_termspread_chain_diagnostic.json"
    out_tsv = RUN / "d60_termspread_chain_diagnostic.tsv"
    out_json.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    keys = [
        "RB_minus_mat", "QB", "LEV", "mean_term_spread", "mean_spread", "N_Y", "D_Y",
        "N_N_over_N_Y", "asset_growth", "OM_den", "OM", "MU_den", "NU_CBL_den", "finite",
    ]
    rows = ["label\t" + "\t".join(keys)]
    for item in scenarios:
        if "chain" not in item:
            rows.append(item["label"] + "\t" + "\t".join(["missing"] * len(keys)))
            continue
        ch = item["chain"]
        ov = item["overrides"]
        row = []
        for key in keys:
            if key == "LEV":
                row.append(str(ov.get("LEV", assignments["LEV"])))
            elif key == "mean_term_spread":
                row.append(str(ov.get("mean_term_spread", assignments["mean_term_spread"])))
            elif key == "mean_spread":
                row.append(str(ov.get("mean_spread", assignments["mean_spread"])))
            else:
                row.append(str(ch[key]))
        rows.append(item["label"] + "\t" + "\t".join(row))
    out_tsv.write_text("\n".join(rows) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 inspect | Ran D60 term-spread steady-state chain diagnostic across source, D59F, and D60 mode artifacts. | `run/d60_termspread_chain_diagnostic.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
