#!/usr/bin/env python3
"""D81 one-point clean replay probe for the D80 profile exit issue."""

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
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76_MOD = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod"
D76_DATA = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_mode.mat"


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
    completed = subprocess.run(
        cmd,
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=timeout_seconds,
        check=False,
    )
    (LOGS / f"{label}_stdout.log").write_text(completed.stdout, encoding="utf-8")
    (LOGS / f"{label}_stderr.log").write_text(completed.stderr, encoding="utf-8")
    return completed.returncode, time.time() - start


def patch_mod(text: str, variant: str, value: float) -> str:
    text = re.sub(
        r"lamb_cbl\s*=\s*[-+0-9.eE]+;\s*(?://[^\n]*)?",
        f"lamb_cbl = {value:.16g}; // D81 clean profile probe",
        text,
        count=1,
    )
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{variant}_mode'", text, count=1)
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='BGS_est_data_{variant}.csv'", text, count=1)
    return (
        "// D81 clean profile replay probe copied from D76 proven replay layout.\n"
        "// One-point no-MCMC probe only; no posterior/convergence/final claim.\n"
        f"// lambda_CBL_profile_value = {value:.16g}\n"
        + text
    )


def parse_log_value(log_path: Path, pattern: str) -> float | str:
    if not log_path.exists():
        return "MISSING_LOG"
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def inspect_results(variant: str) -> dict[str, Any]:
    mat_path = LOCAL / variant / "Output" / f"{variant}_results.mat"
    if not mat_path.exists():
        return {"results_mat_exists": False, "results_mat": str(mat_path)}
    code = (
        f"load('{mat_path}'); "
        "printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); "
        "printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); "
        "printf('EST_NVX %d\\n', estim_params_.nvx); "
        "printf('EST_NVN %d\\n', estim_params_.nvn); "
        "printf('EST_NP %d\\n', estim_params_.np);"
    )
    rc, seconds = run_logged(["octave", "--no-gui", "--quiet", "--eval", code], f"{variant}_inspect", 120, ROOT)
    stdout = (LOGS / f"{variant}_inspect_stdout.log").read_text(encoding="utf-8", errors="replace")
    parsed: dict[str, Any] = {
        "results_mat_exists": True,
        "results_mat": str(mat_path),
        "inspect_returncode": rc,
        "inspect_seconds": round(seconds, 3),
    }
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            parsed[parts[0]] = parts[1]
    return parsed


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    variant = "d81p0149_clean"
    value = 0.149
    mod_path = LOCAL / f"{variant}.mod"
    data_path = LOCAL / f"BGS_est_data_{variant}.csv"
    mode_path = LOCAL / f"{variant}_mode.mat"
    shutil.copy2(D76_DATA, data_path)
    shutil.copy2(D76_MODE, mode_path)
    mod_path.write_text(patch_mod(D76_MOD.read_text(encoding="utf-8"), variant, value), encoding="utf-8")

    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"{variant}_parser",
        90,
        LOCAL,
    )
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    "setenv('XDG_RUNTIME_DIR','/tmp/d81-clean-profile-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{variant}_dynare",
            900,
            LOCAL,
        )

    log_path = LOCAL / f"{variant}.log"
    row = {
        "variant": variant,
        "lambda_CBL": value,
        "source_layout": "D76 proven replay",
        "source_mod_sha256": sha256(D76_MOD),
        "variant_mod_sha256": sha256(mod_path),
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "initial_log_posterior_or_likelihood": parse_log_value(log_path, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_log_value(log_path, r"Log data density \[Laplace approximation\] is\s*([-+0-9.eE]+)\."),
        **inspect_results(variant),
        "nonclaim": "one-point clean replay probe only",
    }
    write_tsv(RUN / "d81_clean_profile_replay_probe.tsv", [row], list(row.keys()))
    (RUN / "d81_clean_profile_replay_probe.json").write_text(json.dumps(row, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
