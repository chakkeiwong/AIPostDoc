#!/usr/bin/env python3
"""D82 warm-start no-MCMC replay probe for the lambda_CBL=0 current-code variant."""

from __future__ import annotations

import csv
import hashlib
import os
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
D75_MODE = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint/Output/d75d_joint_mode.mat"

VARIANT = "d82a0r"
MOD = LOCAL / f"{VARIANT}.mod"
MODE_COPY = LOCAL / f"{VARIANT}_mode.mat"
RESULTS_MAT = LOCAL / VARIANT / "Output" / f"{VARIANT}_results.mat"
OUT_TSV = RUN / "d82_zero_warm_replay_probe.tsv"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout_seconds, check=False)
    (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
    (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
    return proc.returncode, time.time() - start


def normalize_generated_mtimes(variant: str) -> None:
    stamp = time.time() - 10.0
    for base in [LOCAL / f"+{variant}", LOCAL / variant]:
        if base.exists():
            for path in [base, *base.rglob("*")]:
                try:
                    os.utime(path, (stamp, stamp))
                except OSError:
                    pass


def parse_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def main() -> None:
    if not MOD.exists():
        raise FileNotFoundError(MOD)
    shutil.copy2(D75_MODE, MODE_COPY)
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", MOD.name, "onlyjson", "json=parse", "notime"],
        f"{VARIANT}_warm_replay_parser",
        90,
        LOCAL,
    )
    normalize_generated_mtimes(VARIANT)
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "/usr/bin/octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{VARIANT}-warm-replay-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {MOD.name} noclearall nograph nointeractive"
                ),
            ],
            f"{VARIANT}_warm_replay_dynare",
            1200,
            LOCAL,
        )
    log_path = LOCAL / f"{VARIANT}.log"
    log_text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    stderr_path = LOGS / f"{VARIANT}_warm_replay_dynare_stderr.log"
    stderr_text = stderr_path.read_text(encoding="utf-8", errors="replace") if stderr_path.exists() else ""
    row = {
        "variant": VARIANT,
        "lambda_CBL": 0.0,
        "probe": "warm_start_no_mcmc_replay_from_D75D_mode",
        "source_mode": rel(D75_MODE),
        "source_mode_sha256": sha256(D75_MODE),
        "mode_copy": rel(MODE_COPY),
        "mode_copy_sha256": sha256(MODE_COPY),
        "mod": rel(MOD),
        "mod_sha256": sha256(MOD),
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "results_mat": rel(RESULTS_MAT),
        "results_mat_exists": RESULTS_MAT.exists(),
        "initial_log_posterior_or_likelihood": parse_value(
            log_text,
            r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)",
        ),
        "laplace_log_data_density": parse_value(
            log_text,
            r"Log data density \[Laplace approximation\] is\s*([-+0-9.eE]+)\.",
        ),
        "future_timestamp_warning_count": stderr_text.count("time stamp"),
        "nonclaim": "debug probe only; does not pass D82 posterior/economic gate",
    }
    write_tsv(OUT_TSV, [row], list(row.keys()))
    print(row)


if __name__ == "__main__":
    main()
