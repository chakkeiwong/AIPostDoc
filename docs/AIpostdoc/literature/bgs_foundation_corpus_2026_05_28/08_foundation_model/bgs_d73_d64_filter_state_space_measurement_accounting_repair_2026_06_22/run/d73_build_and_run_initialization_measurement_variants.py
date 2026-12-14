#!/usr/bin/env python3
"""Build D73 package-local no-MCMC Dynare initialization/measurement probes."""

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

SUMMARY_PATH = RUN / "d73_initialization_measurement_variant_summary.tsv"
RESULT_PATH = RUN / "d73_initialization_measurement_variant_result.json"
NODE_PATH = PKG / "node_cards/d73_node_001_initialization_measurement_covariance_probe.md"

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

VARIANTS = [
    {
        "variant_kind": "likinit4_no_measurement_error",
        "lik_init": 4,
        "measurement_error": False,
        "rationale": "Dynare built-in Riccati/steady-state Kalman initialization closest to pydsge Lyapunov initialization; no measurement-error bridge.",
    },
    {
        "variant_kind": "likinit1_qe_R_measurement_error",
        "lik_init": 1,
        "measurement_error": True,
        "rationale": "Dynare standard Lyapunov initialization plus fixed measurement-error standard deviations matching pydsge QE filter.R diagonal.",
    },
    {
        "variant_kind": "likinit4_qe_R_measurement_error",
        "lik_init": 4,
        "measurement_error": True,
        "rationale": "Dynare Riccati/steady-state initialization plus fixed measurement-error standard deviations matching pydsge QE filter.R diagonal.",
    },
]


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


def run_logged(cmd: list[str], label: str, timeout_seconds: int) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    try:
        proc = subprocess.run(cmd, cwd=LOCAL, capture_output=True, text=True, timeout=timeout_seconds, check=False)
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


def measurement_error_rows() -> str:
    rows = [
        "// D73 fixed measurement-error probe: standard deviations are sqrt(pydsge QE filter.R diagonal).",
        "// These rows are package-local diagnostics, not new priors or posterior evidence.",
    ]
    for obs, variance in OBS_R_DIAG.items():
        rows.append(f"stderr {obs}, {math.sqrt(variance):.16g};")
    return "\n".join(rows) + "\n"


def patch_measurement_error(source: str) -> str:
    block = measurement_error_rows()
    marker = "estimated_params;"
    idx = source.find(marker)
    if idx < 0:
        raise RuntimeError("estimated_params block not found")
    return source[: idx + len(marker)] + "\n" + block + source[idx + len(marker) :]


def parse_initial_value(log_text: str) -> str:
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", log_text)
    return match.group(1) if match else "MISSING"


def parse_mh_message(log_text: str) -> str:
    interesting = []
    for line in log_text.splitlines():
        if "Initial value" in line or "Measurement" in line or "mode_file" in line or "M_.H" in line:
            interesting.append(line.strip())
    return " | ".join(interesting[-8:])


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, Any]] = []
    result: dict[str, Any] = {
        "phase": "D73",
        "role": "package_local_no_mcmc_initialization_measurement_variants",
        "non_claims": [
            "no_source_edit",
            "no_mcmc",
            "no_posterior_validity",
            "no_convergence",
            "no_pydsge_dynare_equivalence",
        ],
    }
    NODE_PATH.write_text(
        "# D73 Node 001: Initialization And Measurement Covariance Probe\n\n"
        "Question: can a Dynare built-in initialization variant or a fixed measurement-error\n"
        "bridge explain the D64-only D72 mismatch?\n\n"
        "Source/code rationale:\n\n"
        "- pydsge KalmanFilter initializes `P` from a Lyapunov equation when `init_cov` is\n"
        "  absent.\n"
        "- Dynare `lik_init=1` uses a Lyapunov initialization, `lik_init=2` uses a large\n"
        "  Harvey-scale diagonal covariance, and `lik_init=4` uses a steady-state/Riccati\n"
        "  Kalman initialization.\n"
        "- Dynare accepts measurement-error standard deviations in `estimated_params` for\n"
        "  variables declared in `varobs`; `set_prior.m` and `set_all_parameters.m` map\n"
        "  those rows into `M_.H`.\n"
        "- D71/D72 pydsge best frontier uses nonzero `filter.R`; current Dynare candidates\n"
        "  have `M_.H=0`.\n\n"
        "Boundary: package-local no-MCMC diagnostics only. No posterior/equivalence/final\n"
        "BGS claim follows from this node.\n",
        encoding="utf-8",
    )
    for candidate, info in CANDIDATES.items():
        shutil.copy2(info["source_data"], LOCAL / info["data_name"])
        shutil.copy2(info["source_mode"], LOCAL / f"{info['mode_name']}.mat")
        source_text = info["source_mod"].read_text(encoding="utf-8")
        for variant in VARIANTS:
            variant_name = f"d73_{candidate.lower()}_{variant['variant_kind']}"
            mod_path = LOCAL / f"{variant_name}.mod"
            mod_text = patch_estimation(source_text, candidate, int(variant["lik_init"]))
            if variant["measurement_error"]:
                mod_text = patch_measurement_error(mod_text)
            header = (
                f"// D73 package-local no-MCMC diagnostic variant: {variant_name}.\n"
                f"// Rationale: {variant['rationale']}\n"
                "// Not source BGS code. Not posterior evidence. No source data/YAML/model edit.\n"
            )
            mod_path.write_text(header + mod_text, encoding="utf-8")
            parser_rc, parser_seconds = run_logged(
                ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
                f"{variant_name}_parser",
                90,
            )
            dynare_rc: int | str = "SKIPPED"
            dynare_seconds: float | str = "SKIPPED"
            initial_value = "SKIPPED"
            log_message = ""
            if parser_rc == 0:
                dynare_rc, dynare_seconds = run_logged(
                    [
                        "/usr/bin/octave",
                        "--no-gui",
                        "--quiet",
                        "--eval",
                        (
                            f"setenv('XDG_RUNTIME_DIR','/tmp/{variant_name}-runtime'); "
                            "addpath('/usr/lib/dynare/matlab'); "
                            f"dynare {mod_path.name} noclearall nograph nointeractive"
                        ),
                    ],
                    f"{variant_name}_dynare",
                    360,
                )
                log_path = LOCAL / f"{variant_name}.log"
                if log_path.exists():
                    log_text = log_path.read_text(encoding="utf-8", errors="replace")
                    initial_value = parse_initial_value(log_text)
                    log_message = parse_mh_message(log_text)
            rows.append(
                {
                    "candidate": candidate,
                    "variant": variant_name,
                    "variant_kind": variant["variant_kind"],
                    "lik_init": variant["lik_init"],
                    "measurement_error": variant["measurement_error"],
                    "rationale": variant["rationale"],
                    "mod_path": str(mod_path),
                    "mod_sha256": sha256(mod_path),
                    "parser_returncode": parser_rc,
                    "parser_seconds": round(parser_seconds, 3),
                    "dynare_returncode": dynare_rc,
                    "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
                    "initial_log_posterior_or_likelihood": initial_value,
                    "log_message": log_message,
                    "stdout_log": str(LOGS / f"{variant_name}_dynare_stdout.log"),
                    "stderr_log": str(LOGS / f"{variant_name}_dynare_stderr.log"),
                }
            )
    write_tsv(
        SUMMARY_PATH,
        rows,
        [
            "candidate",
            "variant",
            "variant_kind",
            "lik_init",
            "measurement_error",
            "rationale",
            "mod_path",
            "mod_sha256",
            "parser_returncode",
            "parser_seconds",
            "dynare_returncode",
            "dynare_seconds",
            "initial_log_posterior_or_likelihood",
            "log_message",
            "stdout_log",
            "stderr_log",
        ],
    )
    result["summary_path"] = str(SUMMARY_PATH)
    result["node_path"] = str(NODE_PATH)
    result["rows"] = rows
    result["all_parser_pass"] = all(row["parser_returncode"] == 0 for row in rows)
    result["any_dynare_completed"] = any(row["dynare_returncode"] == 0 for row in rows)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
