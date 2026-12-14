#!/usr/bin/env python3
"""Generate a package-local Dynare estimation bridge for D56-A."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL_INPUTS = PACKAGE / "local_inputs"

D5_MOD = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_2026_06_18"
    / "run/cand_l64a_l68a_eq8a_d5.mod"
)
D54A_YAML = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19"
    / "local_inputs/bgs_rnk_exo_l68a_benchmark_variant.yaml"
)
D54A_DATA = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19"
    / "local_inputs/BGS_est_data_copy.csv"
)

BRIDGE_MOD = LOCAL_INPUTS / "d56a_est.mod"
BRIDGE_DATA = LOCAL_INPUTS / "BGS_est_data_d56a.csv"
MANIFEST = PACKAGE / "run/d56a_bridge_manifest.json"

OBSERVABLES = [
    ("GDP", "trend + dy"),
    ("Cons", "trend + dc"),
    ("Inv", "trend + di"),
    ("Lab", "mean_l + l"),
    ("Infl", "mean_Pi + Pi"),
    ("Wage", "trend + dw"),
    ("FFR", "(PI/((beta)*(gamma)^(-sig_c))-1)*100 + r"),
    ("CB_Bonds_10Y", "eps_qe_b_GDP"),
    ("CBL", "cbl"),
    ("CB_Loans", "eps_qe_k_GDP"),
    ("GZSpread", "mean_spread + excessreturnkb"),
]

SHOCK_STD_PARAMS = {
    "e_z": "sig_z",
    "e_u": "sig_u",
    "e_g": "sig_g",
    "e_i": "sig_i",
    "e_r": "sig_r",
    "e_p": "sig_p",
    "e_w": "sig_w",
    "e_lk": "sig_lk",
    "e_qe_b": "sig_qe_b",
    "e_qe_k": "sig_qe_k",
    "e_cbl": "sig_cbl",
}

PARAM_BOUNDS = {
    "sig_c": ("0.25", "5"),
    "sig_l": ("0.25", "10"),
    "tpr_beta": ("0.01", "2"),
    "h": ("0.001", "0.99"),
    "phiss": ("0.5", "15"),
    "i_p": ("0.01", "0.99"),
    "i_w": ("0.01", "0.99"),
    "alpha": ("0.01", "0.99"),
    "zeta_p": ("0.01", "0.99"),
    "zeta_w": ("0.01", "0.99"),
    "Phi_p": ("1.0", "3.0"),
    "psi": ("0.01", "0.99"),
    "phi_pi": ("1.0", "3.0"),
    "phi_y": ("0.001", "0.5"),
    "phi_dy": ("0.001", "0.5"),
    "phi_sprd": ("0.001", "0.5"),
    "rho": ("0.01", "0.999"),
    "rho_r": ("0.01", "0.999"),
    "rho_g": ("0.01", "0.999"),
    "rho_i": ("0.01", "0.999"),
    "rho_z": ("0.01", "0.999"),
    "rho_p": ("0.01", "0.999"),
    "rho_w": ("0.01", "0.999"),
    "rho_u": ("0.01", "0.999"),
    "rho_lk": ("0.01", "0.999"),
    "rho_cbl": ("0.01", "0.999"),
    "rootb1": ("0.01", "0.999"),
    "rootb2": ("0.01", "0.999"),
    "rootk1": ("0.01", "0.999"),
    "rootk2": ("0.01", "0.999"),
    "mu_p": ("0.001", "0.999"),
    "mu_w": ("0.001", "0.999"),
    "rho_gz": ("-2", "2"),
    "kap_tau": ("0.001", "2"),
    "pac": ("0.1", "20"),
    "LEV": ("0.5", "10"),
    "theta": ("0.01", "0.999"),
    "lamb_cbl": ("0.1", "20"),
    "mean_term_spread": ("0.001", "2"),
    "mean_spread": ("-2", "2"),
    "trend": ("0.01", "2"),
    "mean_Pi": ("0.001", "2"),
    "mean_l": ("-10", "10"),
}

DIST_MAP = {
    "normal": "NORMAL_PDF",
    "gamma": "GAMMA_PDF",
    "beta": "BETA_PDF",
    "inv_gamma": "INV_GAMMA_PDF",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def extract_yaml_prior(text: str) -> list[tuple[str, str, str, str]]:
    rows: list[tuple[str, str, str, str]] = []
    in_prior = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped == "prior:" or stripped == "prior":
            in_prior = True
            continue
        if in_prior and stripped and not line.startswith(" "):
            break
        if not in_prior or not stripped or stripped.startswith("#"):
            continue
        match = re.match(r"([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\[([A-Za-z_]+),\s*([^,\]]+),\s*([^\]]+)\]", stripped)
        if match:
            rows.append(tuple(item.strip() for item in match.groups()))
    return rows


def csv_profile(path: Path) -> dict[str, object]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter=";")
        rows = list(reader)
    fields = reader.fieldnames or []
    missing = {
        field: sum(1 for row in rows if row.get(field, "") in {"", ".", "NA", "NaN", "nan"})
        for field in fields
    }
    return {"rows": len(rows), "columns": fields, "missing_counts": missing}


def comma_copy_data(source: Path, target: Path) -> None:
    with source.open(newline="", encoding="utf-8") as src:
        reader = csv.reader(src, delimiter=";")
        rows = list(reader)
    if rows and rows[0] and rows[0][0] == "date":
        for idx, row in enumerate(rows[1:], start=0):
            if row:
                year = 1973 + idx // 4
                quarter = idx % 4 + 1
                row[0] = f"{year}Q{quarter}"
    with target.open("w", newline="", encoding="utf-8") as dst:
        writer = csv.writer(dst)
        writer.writerows(rows)


def strip_diagnostic_tail(mod_text: str) -> str:
    marker = "\nresid(1);\nsteady;\ncheck;\nmodel_diagnostics;\n"
    if marker not in mod_text:
        raise RuntimeError("D5 diagnostic tail not found")
    cleaned = mod_text.replace(marker, "\n")
    cleaned = cleaned.replace(
        "// ALLOWED_COMMANDS_IN_THIS_FILE: resid(1), steady, check, model_diagnostics.\n"
        "// FORBIDDEN: simulation, estimation, likelihood/posterior, MCMC/HMC, YAML edit.\n",
        "// D56-A PACKAGE-LOCAL BRIDGE: parser/preflight and bounded mh_replic=0 estimation smoke only.\n"
        "// FORBIDDEN: source edits, full MCMC/posterior sampling, shock extraction, counterfactuals, final claims.\n",
    )
    cleaned = cleaned.replace(
        "// Authorized in this isolated package:\n"
        "//   DYNARE_OCTAVE_RESID_1_ONLY\n"
        "// Forbidden in this package:\n"
        "//   NO_PYDSGE_RUN\n"
        "//   NO_STEADY\n"
        "//   NO_CHECK\n"
        "//   NO_SOLVER_RUN\n"
        "//   NO_SIMULATION\n"
        "//   NO_LIKELIHOOD_OR_POSTERIOR\n"
        "//   NO_MCMC_OR_HMC\n"
        "//   NO_EMPIRICAL_CODE\n"
        "//   NO_BGS_CORRECTNESS_CLAIM\n",
        "// Authorized in this D56-A isolated package:\n"
        "//   DYNARE_PREPROCESSOR\n"
        "//   DYNARE_OCTAVE_STEADY_CHECK_AS_PART_OF_ESTIMATION_PREFLIGHT\n"
        "//   DYNARE_ESTIMATION_MH_REPLIC_0_SMOKE_ONLY\n"
        "// Forbidden in this D56-A package:\n"
        "//   NO_SOURCE_YAML_DATA_MODEL_EDIT\n"
        "//   NO_FULL_MCMC_OR_LONG_POSTERIOR\n"
        "//   NO_SHOCK_EXTRACTION\n"
        "//   NO_COUNTERFACTUAL\n"
        "//   NO_BRANCH_DEMOTION_OR_TRUTH_CLAIM\n"
        "//   NO_BGS_CORRECTNESS_CLAIM\n",
    )
    return cleaned


def add_observable_vars(mod_text: str) -> str:
    names = " ".join(name for name, _ in OBSERVABLES)
    return mod_text.replace("var\n  ", f"var\n  {names}\n  ", 1)


def add_measurement_rows(mod_text: str) -> str:
    rows = ["", "  // D56-A package-local measurement equations from pydsge YAML observables."]
    for name, expression in OBSERVABLES:
        rows.append(f"  [name='D56A measurement {name}']")
        rows.append(f"  {name} = {expression};")
        rows.append("")
    return mod_text.replace("\nend;\n\n// Measurement witness rows", "\n".join(rows) + "\nend;\n\n// Measurement witness rows", 1)


def dynare_prior_line(name: str, dist: str, mean: str, spread: str) -> str:
    lb, ub = PARAM_BOUNDS.get(name, ("-Inf", "Inf"))
    dynare_dist = DIST_MAP[dist]
    init = mean
    return f"{name},{init},{lb},{ub},{dynare_dist},{mean},{spread};"


def build_bridge_mod() -> dict[str, object]:
    mod_text = strip_diagnostic_tail(read(D5_MOD))
    mod_text = add_observable_vars(mod_text)
    mod_text = add_measurement_rows(mod_text)

    prior_rows = extract_yaml_prior(read(D54A_YAML))
    prior_lines = []
    shock_lines = ["shocks;"]
    estimated_lines = [
        "estimated_params;",
        "// D56-A package-local prior translation from pydsge YAML.",
        "// Syntax smoke only; this does not certify a production Dynare posterior surface.",
    ]
    for shock, sigma in SHOCK_STD_PARAMS.items():
        shock_lines.append(f"  var {shock};")
        shock_lines.append(f"  stderr {sigma};")
    shock_lines.append("end;")

    prior_by_name = {name: (dist, mean, spread) for name, dist, mean, spread in prior_rows}
    for shock, sigma in SHOCK_STD_PARAMS.items():
        if sigma in prior_by_name:
            dist, mean, spread = prior_by_name[sigma]
            estimated_lines.append(
                f"stderr {shock},{mean},0.0001,100,{DIST_MAP[dist]},{mean},{spread};"
            )
    for name, dist, mean, spread in prior_rows:
        if name in set(SHOCK_STD_PARAMS.values()):
            continue
        estimated_lines.append(dynare_prior_line(name, dist, mean, spread))
    estimated_lines.append("end;")

    varobs = "varobs " + " ".join(name for name, _ in OBSERVABLES) + ";"
    estimation = (
        "estimation(datafile='BGS_est_data_d56a.csv', first_obs=1, nobs=187, "
        "mode_compute=0, mh_replic=0, lik_init=2, prefilter=0, nodisplay, nograph, nodiagnostic);"
    )

    bridge_text = (
        mod_text
        + "\n\n// D56-A package-local estimation bridge. Not source BGS/Dynare code.\n"
        + "\n".join(shock_lines)
        + "\n\n"
        + "\n".join(estimated_lines)
        + "\n\n"
        + varobs
        + "\n\n"
        + estimation
        + "\n"
    )
    BRIDGE_MOD.write_text(bridge_text, encoding="utf-8")
    return {
        "prior_count": len(prior_rows),
        "estimated_param_lines": len(estimated_lines) - 4,
        "shock_stderr_lines": len(SHOCK_STD_PARAMS),
        "observable_count": len(OBSERVABLES),
    }


def main() -> None:
    LOCAL_INPUTS.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "run").mkdir(parents=True, exist_ok=True)
    comma_copy_data(D54A_DATA, BRIDGE_DATA)
    bridge_counts = build_bridge_mod()
    profile = csv_profile(D54A_DATA)
    missing_observables = [name for name, _ in OBSERVABLES if name not in set(profile["columns"])]
    manifest = {
        "source_mod": str(D5_MOD.relative_to(ROOT)),
        "source_mod_sha256": sha256(D5_MOD),
        "source_yaml": str(D54A_YAML.relative_to(ROOT)),
        "source_yaml_sha256": sha256(D54A_YAML),
        "source_data": str(D54A_DATA.relative_to(ROOT)),
        "source_data_sha256": sha256(D54A_DATA),
        "bridge_mod": str(BRIDGE_MOD.relative_to(ROOT)),
        "bridge_mod_sha256": sha256(BRIDGE_MOD),
        "bridge_data": str(BRIDGE_DATA.relative_to(ROOT)),
        "bridge_data_sha256": sha256(BRIDGE_DATA),
        "data_profile": profile,
        "missing_observables_in_source_data": missing_observables,
        "data_transform": "semicolon-to-comma copy; date column normalized to YYYYQ# labels for Dynare dseries parsing",
        "observables": [name for name, _ in OBSERVABLES],
        **bridge_counts,
        "non_claims": [
            "no source edit",
            "no full MCMC",
            "no posterior validity",
            "no convergence",
            "no final BGS model",
        ],
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
