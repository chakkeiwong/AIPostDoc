#!/usr/bin/env python3
"""Build and run D72 package-local no-MCMC Dynare lik_init variants."""

from __future__ import annotations

import csv
import hashlib
import json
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

SUMMARY_PATH = RUN / "d72_likinit_variant_summary.tsv"
RESULT_PATH = RUN / "d72_likinit_variant_result.json"

CANDIDATES = {
    "D63": {
        "source_mod": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod",
        "source_data": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/BGS_est_data_d63.csv",
        "source_mode": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat",
        "source_cov": FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/Output/d63_candidate_mh40_mh_mode.mat",
        "mode_name": "d63_candidate_mode",
        "data_name": "BGS_est_data_d63.csv",
    },
    "D64": {
        "source_mod": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod",
        "source_data": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv",
        "source_mode": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "source_cov": FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/Output/d64i_integrated_candidate_mh40_mh_mode.mat",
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


def patch_mod_text(source: str, candidate: str, variant_name: str, lik_init: int) -> str:
    old = re.search(r"estimation\s*\((.*?)\)\s*;", source, flags=re.S)
    if not old:
        raise RuntimeError("estimation command not found")
    body = old.group(1)
    body = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{CANDIDATES[candidate]['mode_name']}'", body)
    body = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{CANDIDATES[candidate]['data_name']}'", body)
    body = re.sub(r"mode_compute\s*=\s*[^,\)]+", "mode_compute=0", body)
    body = re.sub(r"mh_replic\s*=\s*[^,\)]+", "mh_replic=0", body)
    body = re.sub(r"cova_compute\s*=\s*[^,\)]+", "cova_compute=1", body)
    body = re.sub(r"lik_init\s*=\s*[^,\)]+", f"lik_init={lik_init}", body)
    header = (
        f"// D72 package-local no-MCMC lik_init diagnostic variant: {variant_name}.\n"
        "// Source candidate and data are copied, not edited. This variant is not posterior evidence.\n"
    )
    return header + source[: old.start()] + f"estimation({body});" + source[old.end() :]


def parse_initial_value(log_text: str) -> str:
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", log_text)
    return match.group(1) if match else "MISSING"


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, Any]] = []
    result: dict[str, Any] = {
        "phase": "D72",
        "role": "package_local_no_mcmc_lik_init_variants",
        "non_claims": [
            "no_source_edit",
            "no_mcmc",
            "no_posterior_validity",
            "no_convergence",
            "no_pydsge_dynare_equivalence",
        ],
    }
    for candidate, info in CANDIDATES.items():
        shutil.copy2(info["source_data"], LOCAL / info["data_name"])
        shutil.copy2(info["source_mode"], LOCAL / f"{info['mode_name']}.mat")
        source_text = info["source_mod"].read_text(encoding="utf-8")
        for lik_init in [1, 2, 3]:
            variant_name = f"d72_{candidate.lower()}_likinit{lik_init}_nomcmc"
            mod_path = LOCAL / f"{variant_name}.mod"
            mod_text = patch_mod_text(source_text, candidate, variant_name, lik_init)
            mod_path.write_text(mod_text, encoding="utf-8")
            parser_rc, parser_seconds = run_logged(
                ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
                f"{variant_name}_parser",
                90,
            )
            dynare_rc = "SKIPPED"
            dynare_seconds: float | str = "SKIPPED"
            initial_value = "SKIPPED"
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
                    300,
                )
                log_path = LOCAL / f"{variant_name}.log"
                if log_path.exists():
                    initial_value = parse_initial_value(log_path.read_text(encoding="utf-8", errors="replace"))
            rows.append(
                {
                    "candidate": candidate,
                    "variant": variant_name,
                    "lik_init": lik_init,
                    "mod_path": str(mod_path),
                    "mod_sha256": sha256(mod_path),
                    "parser_returncode": parser_rc,
                    "parser_seconds": round(parser_seconds, 3),
                    "dynare_returncode": dynare_rc,
                    "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
                    "initial_log_posterior_or_likelihood": initial_value,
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
            "lik_init",
            "mod_path",
            "mod_sha256",
            "parser_returncode",
            "parser_seconds",
            "dynare_returncode",
            "dynare_seconds",
            "initial_log_posterior_or_likelihood",
            "stdout_log",
            "stderr_log",
        ],
    )
    result["summary_path"] = str(SUMMARY_PATH)
    result["rows"] = rows
    result["all_parser_pass"] = all(row["parser_returncode"] == 0 for row in rows)
    result["any_dynare_completed"] = any(row["dynare_returncode"] == 0 for row in rows)
    RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
