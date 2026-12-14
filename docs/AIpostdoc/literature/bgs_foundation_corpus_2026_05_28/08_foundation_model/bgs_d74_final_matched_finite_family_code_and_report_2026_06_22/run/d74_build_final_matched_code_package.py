#!/usr/bin/env python3
"""Build and check D74 final matched finite-family Dynare code artifacts."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

SOURCE_AUDIT = PKG / "d74_source_artifact_audit.tsv"
CODE_SUMMARY = RUN / "d74_final_matched_code_summary.tsv"
RESULT_JSON = RUN / "d74_final_matched_code_result.json"

OBS_R_DIAG = {
    "GDP": 0.0057164976565316945,
    "Cons": 0.002347605996371317,
    "Inv": 0.07946734964832966,
    "Lab": 0.12080351301698967,
    "Infl": 0.0036882049161945877,
    "Wage": 0.005399107696385118,
    "FFR": 0.000994257342176621,
    "CB_Bonds_10Y": 0.012865047632030304,
    "CBL": 0.0007970174102701662,
    "CB_Loans": 0.011732580070607526,
    "GZSpread": 0.0005450721663324582,
}

CANDIDATES = {
    "D63": {
        "source_mod": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod",
        "source_data": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/BGS_est_data_d63.csv",
        "source_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat",
        "mode_name": "d74_d63_candidate_mode",
        "data_name": "BGS_est_data_d74_d63.csv",
        "artifact_name": "d74_d63_matched_finite_family",
        "family_description": "D63 active phi_y/LEV family with source-fixed lamb_cbl, pac, theta, zeta_w, rho_i, rho_w, rho_z",
    },
    "D64": {
        "source_mod": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod",
        "source_data": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv",
        "source_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "mode_name": "d74_d64_candidate_mode",
        "data_name": "BGS_est_data_d74_d64.csv",
        "artifact_name": "d74_d64_matched_finite_family",
        "family_description": "D64 active pac/theta family with fixed phi_y, LEV, lamb_cbl, zeta_w, rho_i, rho_w, rho_z",
    },
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout_seconds, check=False)
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - start
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - start


def patch_estimation(source: str, candidate: str) -> str:
    match = re.search(r"estimation\s*\((.*?)\)\s*;", source, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    body = match.group(1)
    info = CANDIDATES[candidate]
    body = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{info['mode_name']}'", body)
    body = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{info['data_name']}'", body)
    body = re.sub(r"mode_compute\s*=\s*[^,\)]+", "mode_compute=0", body)
    body = re.sub(r"mh_replic\s*=\s*[^,\)]+", "mh_replic=0", body)
    body = re.sub(r"cova_compute\s*=\s*[^,\)]+", "cova_compute=1", body)
    body = re.sub(r"lik_init\s*=\s*[^,\)]+", "lik_init=1", body)
    return source[: match.start()] + f"estimation({body});" + source[match.end() :]


def measurement_rows() -> str:
    rows = [
        "  // D74 calibrated observable measurement variances.",
        "  // Variances match the pydsge QE author-script filter.R diagonal in varobs order.",
    ]
    for obs, variance in OBS_R_DIAG.items():
        rows.append(f"  var {obs};")
        rows.append(f"  stderr {math.sqrt(variance):.16g};")
    return "\n".join(rows) + "\n"


def patch_shocks(source: str) -> str:
    match = re.search(r"(shocks\s*;.*?)(\nend\s*;)", source, flags=re.S)
    if not match:
        raise RuntimeError("shocks block not found")
    return source[: match.start()] + match.group(1) + "\n" + measurement_rows() + match.group(2) + source[match.end() :]


def parse_initial_value(text: str) -> str:
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return match.group(1) if match else "MISSING"


def inspect_results(variant: str) -> dict[str, str]:
    mat_path = LOCAL / variant / "Output" / f"{variant}_results.mat"
    if not mat_path.exists():
        return {
            "results_mat": str(mat_path),
            "results_mat_exists": "False",
            "H_dim": "MISSING",
            "H_diag_sum": "MISSING",
            "estim_params_nvx": "MISSING",
            "estim_params_nvn": "MISSING",
            "estim_params_np": "MISSING",
            "estimated_dimension_check": "MISSING",
        }
    cmd = [
        "/usr/bin/octave",
        "--no-gui",
        "--quiet",
        "--eval",
        (
            f"load('{mat_path}'); "
            "printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); "
            "printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); "
            "printf('EST_NVX %d\\n', estim_params_.nvx); "
            "printf('EST_NVN %d\\n', estim_params_.nvn); "
            "printf('EST_NP %d\\n', estim_params_.np);"
        ),
    ]
    rc, seconds = run_logged(cmd, f"{variant}_inspect_results", 120, ROOT)
    stdout = (LOGS / f"{variant}_inspect_results_stdout.log").read_text(encoding="utf-8", errors="replace")
    parsed = {
        "results_mat": str(mat_path),
        "results_mat_exists": "True",
        "inspect_returncode": str(rc),
        "inspect_seconds": f"{seconds:.3f}",
        "H_dim": "MISSING",
        "H_diag_sum": "MISSING",
        "estim_params_nvx": "MISSING",
        "estim_params_nvn": "MISSING",
        "estim_params_np": "MISSING",
        "estimated_dimension_check": "MISSING",
    }
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            key, value = parts
            if key == "H_DIM":
                parsed["H_dim"] = value
            elif key == "H_DIAG_SUM":
                parsed["H_diag_sum"] = value
            elif key == "EST_NVX":
                parsed["estim_params_nvx"] = value
            elif key == "EST_NVN":
                parsed["estim_params_nvn"] = value
            elif key == "EST_NP":
                parsed["estim_params_np"] = value
    parsed["estimated_dimension_check"] = (
        "PASS_43D_NO_ESTIMATED_MEASUREMENT_ERROR"
        if parsed["estim_params_nvx"] == "11" and parsed["estim_params_nvn"] == "0" and parsed["estim_params_np"] == "32"
        else "FAIL_DIMENSION_CHANGED_OR_MISSING"
    )
    return parsed


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    source_rows: list[dict[str, Any]] = []
    code_rows: list[dict[str, Any]] = []

    for candidate, info in CANDIDATES.items():
        for role, path in (
            ("source_mod", info["source_mod"]),
            ("source_data", info["source_data"]),
            ("source_mode", info["source_mode"]),
        ):
            source_rows.append(
                {
                    "candidate": candidate,
                    "role": role,
                    "path": str(path),
                    "exists": path.exists(),
                    "sha256": sha256(path) if path.exists() and path.is_file() else "",
                }
            )
        shutil.copy2(info["source_data"], LOCAL / info["data_name"])
        shutil.copy2(info["source_mode"], LOCAL / f"{info['mode_name']}.mat")
        source = info["source_mod"].read_text(encoding="utf-8")
        patched = patch_shocks(patch_estimation(source, candidate))
        variant = info["artifact_name"]
        mod_path = LOCAL / f"{variant}.mod"
        mod_path.write_text(
            f"// D74 final matched finite-family candidate: {variant}.\n"
            f"// Family: {info['family_description']}.\n"
            "// Adds calibrated observable measurement variances matching pydsge filter.R.\n"
            "// Uses lik_init=1 for objective-accounting comparison and mh_replic=0.\n"
            "// No source YAML/data/model edit. No posterior/MCMC/convergence claim.\n"
            + patched,
            encoding="utf-8",
        )
        parser_rc, parser_seconds = run_logged(
            ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
            f"{variant}_parser",
            90,
            LOCAL,
        )
        run_rc: int | str = "SKIPPED"
        run_seconds: float | str = "SKIPPED"
        initial_value = "SKIPPED"
        if parser_rc == 0:
            run_rc, run_seconds = run_logged(
                [
                    "/usr/bin/octave",
                    "--no-gui",
                    "--quiet",
                    "--eval",
                    (
                        f"setenv('XDG_RUNTIME_DIR','/tmp/{variant}-runtime'); "
                        "addpath('/usr/lib/dynare/matlab'); "
                        f"dynare {mod_path.name} noclearall nograph nointeractive"
                    ),
                ],
                f"{variant}_dynare",
                360,
                LOCAL,
            )
            log_path = LOCAL / f"{variant}.log"
            if log_path.exists():
                initial_value = parse_initial_value(log_path.read_text(encoding="utf-8", errors="replace"))
        inspect = inspect_results(variant)
        code_rows.append(
            {
                "candidate": candidate,
                "variant": variant,
                "family_description": info["family_description"],
                "mod_path": str(mod_path),
                "mod_sha256": sha256(mod_path),
                "data_path": str(LOCAL / info["data_name"]),
                "mode_path": str(LOCAL / f"{info['mode_name']}.mat"),
                "measurement_covariance": "pydsge_QE_filter_R_diagonal",
                "lik_init": 1,
                "mh_replic": 0,
                "parser_returncode": parser_rc,
                "parser_seconds": f"{parser_seconds:.3f}",
                "dynare_returncode": run_rc,
                "dynare_seconds": f"{run_seconds:.3f}" if isinstance(run_seconds, float) else run_seconds,
                "initial_log_posterior_or_likelihood": initial_value,
                "stdout_log": str(LOGS / f"{variant}_dynare_stdout.log"),
                "stderr_log": str(LOGS / f"{variant}_dynare_stderr.log"),
                **inspect,
            }
        )

    write_tsv(SOURCE_AUDIT, source_rows, ["candidate", "role", "path", "exists", "sha256"])
    fields = [
        "candidate",
        "variant",
        "family_description",
        "mod_path",
        "mod_sha256",
        "data_path",
        "mode_path",
        "measurement_covariance",
        "lik_init",
        "mh_replic",
        "parser_returncode",
        "parser_seconds",
        "dynare_returncode",
        "dynare_seconds",
        "initial_log_posterior_or_likelihood",
        "results_mat",
        "results_mat_exists",
        "inspect_returncode",
        "inspect_seconds",
        "H_dim",
        "H_diag_sum",
        "estim_params_nvx",
        "estim_params_nvn",
        "estim_params_np",
        "estimated_dimension_check",
        "stdout_log",
        "stderr_log",
    ]
    write_tsv(CODE_SUMMARY, code_rows, fields)
    RESULT_JSON.write_text(
        json.dumps(
            {
                "phase": "D74",
                "role": "final_matched_finite_family_code_package",
                "obs_order": list(OBS_R_DIAG.keys()),
                "obs_R_diag": OBS_R_DIAG,
                "source_rows": source_rows,
                "code_rows": code_rows,
                "non_claims": [
                    "no_source_edit",
                    "no_mcmc",
                    "no_posterior_validity",
                    "no_convergence",
                    "no_shock_extraction",
                    "no_counterfactual_readiness",
                    "no_unique_54_parameter_bgs_model",
                    "no_final_bgs_truth",
                ],
            },
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
