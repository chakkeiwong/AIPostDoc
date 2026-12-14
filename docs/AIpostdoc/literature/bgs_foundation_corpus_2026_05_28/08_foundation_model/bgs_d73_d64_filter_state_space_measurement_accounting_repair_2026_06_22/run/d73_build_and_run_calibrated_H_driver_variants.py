#!/usr/bin/env python3
"""D73 calibrated measurement-covariance probes that preserve mode dimension."""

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

SUMMARY_PATH = RUN / "d73_calibrated_H_variant_summary.tsv"
RESULT_PATH = RUN / "d73_calibrated_H_variant_result.json"
NODE_PATH = PKG / "node_cards/d73_node_002_calibrated_H_mode_preserving_probe.md"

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
        "mode_name": "d63_candidate_mode",
        "data_name": "BGS_est_data_d63.csv",
    },
    "D64": {
        "source_mod": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod",
        "source_data": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv",
        "source_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "mode_name": "d64i_integrated_candidate_mode",
        "data_name": "BGS_est_data_d64.csv",
    },
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_tsv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, extrasaction="ignore")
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


def patch_estimation(source: str, candidate: str, lik_init: int) -> str:
    match = re.search(r"estimation\s*\((.*?)\)\s*;", source, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    body = match.group(1)
    body = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{CANDIDATES[candidate]['mode_name']}'", body)
    body = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{CANDIDATES[candidate]['data_name']}'", body)
    body = re.sub(r"mode_compute\s*=\s*[^,\)]+", "mode_compute=0", body)
    body = re.sub(r"mh_replic\s*=\s*[^,\)]+", "mh_replic=0", body)
    body = re.sub(r"cova_compute\s*=\s*[^,\)]+", "cova_compute=1", body)
    body = re.sub(r"lik_init\s*=\s*[^,\)]+", f"lik_init={lik_init}", body)
    return source[: match.start()] + f"estimation({body});" + source[match.end() :]


def observable_shocks_rows() -> str:
    rows = [
        "  // D73 calibrated observable measurement-variance probe.",
        "  // Variances equal the pydsge QE filter.R diagonal; this is not an estimated_params row.",
    ]
    for obs, variance in OBS_R_DIAG.items():
        rows.append(f"  var {obs};")
        rows.append(f"  stderr {math.sqrt(variance):.16g};")
    return "\n".join(rows) + "\n"


def patch_shocks_observable_H(source: str) -> str:
    match = re.search(r"(shocks\s*;.*?)(\nend\s*;)", source, flags=re.S)
    if not match:
        raise RuntimeError("shocks block not found")
    return source[: match.start()] + match.group(1) + "\n" + observable_shocks_rows() + match.group(2) + source[match.end() :]


def H_driver_block() -> str:
    diag_entries = ", ".join(f"{value:.17g}" for value in OBS_R_DIAG.values())
    return (
        "% D73 package-local calibrated measurement covariance injection.\n"
        "% H diagonal equals the pydsge QE filter.R diagonal in varobs order.\n"
        "% This preserves the estimated-parameter and mode-file dimensions.\n"
        f"M_.H = diag([{diag_entries}]);\n"
        f"M_.Correlation_matrix_ME = eye({len(OBS_R_DIAG)});\n"
    )


def patch_generated_driver(driver_path: Path) -> None:
    text = driver_path.read_text(encoding="utf-8")
    old = "M_.H = 0;\nM_.Correlation_matrix_ME = 1;"
    if old not in text:
        raise RuntimeError(f"driver injection anchor not found in {driver_path}")
    driver_path.write_text(text.replace(old, H_driver_block(), 1), encoding="utf-8")


def parse_initial_value(stdout_text: str, log_text: str = "") -> str:
    joined = stdout_text + "\n" + log_text
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", joined)
    return match.group(1) if match else "MISSING"


def parse_message(text: str) -> str:
    interesting = []
    needles = (
        "Initial value",
        "M_.H",
        "Measurement",
        "Estimation must be",
        "kalman_steady_state",
        "unsupported",
        "syntax error",
        "ERROR",
    )
    for line in text.splitlines():
        if any(needle in line for needle in needles):
            interesting.append(line.strip())
    return " | ".join(interesting[-10:])


def octave_direct_driver_command(variant_name: str) -> list[str]:
    return [
        "/usr/bin/octave",
        "--no-gui",
        "--quiet",
        "--eval",
        (
            f"setenv('XDG_RUNTIME_DIR','/tmp/{variant_name}-runtime'); "
            "addpath('/usr/lib/dynare/matlab'); "
            "warning_config; check_matlab_path(true); dynareroot=dynare_config(); "
            f"cd('{LOCAL}'); "
            f"{variant_name}.driver"
        ),
    ]


def dynare_wrapper_command(mod_name: str, variant_name: str) -> list[str]:
    return [
        "/usr/bin/octave",
        "--no-gui",
        "--quiet",
        "--eval",
        (
            f"setenv('XDG_RUNTIME_DIR','/tmp/{variant_name}-runtime'); "
            "addpath('/usr/lib/dynare/matlab'); "
            f"dynare {mod_name} noclearall nograph nointeractive"
        ),
    ]


def run_shocks_route(candidate: str, lik_init: int, source_text: str) -> dict[str, Any]:
    variant_name = f"d73_{candidate.lower()}_likinit{lik_init}_shocks_calibrated_H"
    mod_path = LOCAL / f"{variant_name}.mod"
    mod_text = patch_estimation(source_text, candidate, lik_init)
    mod_text = patch_shocks_observable_H(mod_text)
    mod_path.write_text(
        f"// D73 package-local shocks-block calibrated-H probe: {variant_name}.\n"
        "// No estimated_params measurement-error rows; no source file edit; no MCMC.\n"
        + mod_text,
        encoding="utf-8",
    )
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"{variant_name}_parser",
        90,
        LOCAL,
    )
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    initial_value = "SKIPPED"
    message = ""
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(dynare_wrapper_command(mod_path.name, variant_name), f"{variant_name}_dynare", 360, LOCAL)
        stdout = (LOGS / f"{variant_name}_dynare_stdout.log").read_text(encoding="utf-8", errors="replace")
        stderr = (LOGS / f"{variant_name}_dynare_stderr.log").read_text(encoding="utf-8", errors="replace")
        log_path = LOCAL / f"{variant_name}.log"
        log_text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
        initial_value = parse_initial_value(stdout, log_text)
        message = parse_message(stdout + "\n" + stderr + "\n" + log_text)
    return {
        "candidate": candidate,
        "variant": variant_name,
        "route": "shocks_block_observable_H",
        "lik_init": lik_init,
        "mod_path": str(mod_path),
        "mod_sha256": sha256(mod_path),
        "driver_path": "",
        "driver_sha256": "",
        "mode_dimension_preserved_by_design": True,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "run_returncode": dynare_rc,
        "run_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "initial_log_posterior_or_likelihood": initial_value,
        "message": message,
        "stdout_log": str(LOGS / f"{variant_name}_dynare_stdout.log"),
        "stderr_log": str(LOGS / f"{variant_name}_dynare_stderr.log"),
    }


def run_driver_injection_route(candidate: str, lik_init: int, source_text: str) -> dict[str, Any]:
    variant_name = f"d73_{candidate.lower()}_likinit{lik_init}_driver_injected_H"
    mod_path = LOCAL / f"{variant_name}.mod"
    mod_text = patch_estimation(source_text, candidate, lik_init)
    mod_path.write_text(
        f"// D73 package-local generated-driver calibrated-H probe: {variant_name}.\n"
        "// The generated driver is patched after preprocessing to set M_.H=diag(pydsge filter.R).\n"
        "// No estimated_params measurement-error rows; no source file edit; no MCMC.\n"
        + mod_text,
        encoding="utf-8",
    )
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "notime"],
        f"{variant_name}_parser",
        90,
        LOCAL,
    )
    driver_path = LOCAL / f"+{variant_name}/driver.m"
    driver_sha = ""
    run_rc: int | str = "SKIPPED"
    run_seconds: float | str = "SKIPPED"
    initial_value = "SKIPPED"
    message = ""
    if parser_rc == 0:
        patch_generated_driver(driver_path)
        driver_sha = sha256(driver_path)
        run_rc, run_seconds = run_logged(octave_direct_driver_command(variant_name), f"{variant_name}_direct_driver", 360, LOCAL)
        stdout = (LOGS / f"{variant_name}_direct_driver_stdout.log").read_text(encoding="utf-8", errors="replace")
        stderr = (LOGS / f"{variant_name}_direct_driver_stderr.log").read_text(encoding="utf-8", errors="replace")
        initial_value = parse_initial_value(stdout)
        message = parse_message(stdout + "\n" + stderr)
    return {
        "candidate": candidate,
        "variant": variant_name,
        "route": "generated_driver_M_H_injection",
        "lik_init": lik_init,
        "mod_path": str(mod_path),
        "mod_sha256": sha256(mod_path),
        "driver_path": str(driver_path),
        "driver_sha256": driver_sha,
        "mode_dimension_preserved_by_design": True,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "run_returncode": run_rc,
        "run_seconds": round(run_seconds, 3) if isinstance(run_seconds, float) else run_seconds,
        "initial_log_posterior_or_likelihood": initial_value,
        "message": message,
        "stdout_log": str(LOGS / f"{variant_name}_direct_driver_stdout.log"),
        "stderr_log": str(LOGS / f"{variant_name}_direct_driver_stderr.log"),
    }


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_PATH.write_text(
        "# D73 Node 002: Calibrated H Mode-Preserving Probe\n\n"
        "Question: can the pydsge QE `filter.R` covariance be represented in Dynare\n"
        "without changing the existing Bayesian mode-file dimension?\n\n"
        "Source/code rationale:\n\n"
        "- Dynare's `dsge_likelihood.m` takes measurement covariance `H` as a likelihood input.\n"
        "- Dynare's `set_measurement_errors.m` and `set_all_parameters.m` preserve a calibrated\n"
        "  `M_.H` unless measurement errors are added as estimated parameters.\n"
        "- D73 Node 001 showed that `estimated_params` measurement-error rows parse but change\n"
        "  the Bayesian parameter structure and block the comparison.\n"
        "- This node therefore tests only routes that keep the original mode vector intact:\n"
        "  observable variances in the `shocks` block if accepted by the preprocessor, and a\n"
        "  package-local generated-driver `M_.H` injection before `dynare_estimation`.\n\n"
        "Boundary: package-local no-MCMC diagnostics only. This node can classify the remaining\n"
        "D64 mismatch but cannot certify final BGS truth, posterior validity, convergence, or\n"
        "pydsge-Dynare equivalence.\n",
        encoding="utf-8",
    )
    rows: list[dict[str, Any]] = []
    for candidate, info in CANDIDATES.items():
        shutil.copy2(info["source_data"], LOCAL / info["data_name"])
        shutil.copy2(info["source_mode"], LOCAL / f"{info['mode_name']}.mat")
        source_text = info["source_mod"].read_text(encoding="utf-8")
        for lik_init in (1, 4):
            rows.append(run_shocks_route(candidate, lik_init, source_text))
            rows.append(run_driver_injection_route(candidate, lik_init, source_text))

    fields = [
        "candidate",
        "variant",
        "route",
        "lik_init",
        "mod_path",
        "mod_sha256",
        "driver_path",
        "driver_sha256",
        "mode_dimension_preserved_by_design",
        "parser_returncode",
        "parser_seconds",
        "run_returncode",
        "run_seconds",
        "initial_log_posterior_or_likelihood",
        "message",
        "stdout_log",
        "stderr_log",
    ]
    write_tsv(SUMMARY_PATH, rows, fields)
    RESULT_PATH.write_text(
        json.dumps(
            {
                "phase": "D73",
                "node": "D73-NODE-002",
                "role": "mode_preserving_calibrated_measurement_covariance_probe",
                "obs_order": list(OBS_R_DIAG.keys()),
                "obs_R_diag": OBS_R_DIAG,
                "rows": rows,
                "non_claims": [
                    "no_source_edit",
                    "no_mcmc",
                    "no_posterior_validity",
                    "no_convergence",
                    "no_final_bgs_truth",
                    "no_pydsge_dynare_equivalence",
                ],
            },
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
