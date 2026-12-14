#!/usr/bin/env python3
"""Fast D83 warm-start replay probe for CBL zero-effect variants."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import shutil
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D75_DIR = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"

D75_MODE = D75_DIR / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
D75_DATA = D75_DIR / "local_inputs/BGS_est_data_d75d_joint.csv"
D76_REPLAY_MOD = D76_DIR / "local_inputs/d76_d75d_matchedH_replay.mod"

SUMMARY_TSV = RUN / "d83_fast_replay_probe_summary.tsv"
RESULT_JSON = RUN / "d83_fast_replay_probe_result.json"


@dataclass(frozen=True)
class Variant:
    variant_id: str
    short_name: str
    interpretation: str
    lamb_cbl: float
    zero_nu_cbl: bool
    zero_lagged_networth_cbl: bool

    @property
    def replay_variant(self) -> str:
        return f"{self.short_name}fast"

    @property
    def data_name(self) -> str:
        return f"BGS_est_data_{self.short_name}_fast.csv"


VARIANTS = [
    Variant(
        variant_id="H1_current_code_zero_negative_control",
        short_name="d83h1zero",
        interpretation="set lamb_cbl=0 but retain current NU_CBL formula and lagged CBL net-worth cashflow",
        lamb_cbl=0.0,
        zero_nu_cbl=False,
        zero_lagged_networth_cbl=False,
    ),
    Variant(
        variant_id="H2_total_incentive_zero",
        short_name="d83h2zincent",
        interpretation="set lamb_cbl=0 and NU_CBL=0, preserving lagged CBL net-worth cashflow",
        lamb_cbl=0.0,
        zero_nu_cbl=True,
        zero_lagged_networth_cbl=False,
    ),
    Variant(
        variant_id="H3_full_bank_dynamics_zero",
        short_name="d83h3zfull",
        interpretation="set lamb_cbl=0 and NU_CBL=0, and remove lagged CBL bank net-worth cashflow",
        lamb_cbl=0.0,
        zero_nu_cbl=True,
        zero_lagged_networth_cbl=True,
    ),
]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def patch_lamb_cbl_assignment(text: str, variant: Variant) -> str:
    text, count = re.subn(
        r"lamb_cbl\s*=\s*[-+0-9.eE]+;\s*(?://[^\n]*)?",
        f"lamb_cbl = {variant.lamb_cbl:.16g}; // D83 fast replay: {variant.variant_id}",
        text,
        count=1,
    )
    if count != 1:
        raise RuntimeError(f"expected one lamb_cbl assignment, found {count}")
    return text


def patch_nu_cbl(text: str, variant: Variant) -> str:
    if not variant.zero_nu_cbl:
        return text
    text, count1 = re.subn(
        r"NU_CBL\s*=\s*betabar\*theta\*rho_cbl\*\(MU\*lamb_cbl\+OM\*R\)/\(1-betabar\*theta\*rho_cbl\*\(1\+MU\)\);\s*(?://[^\n]*)?",
        "NU_CBL = 0; // D83 fast replay paper-zero-effect hypothesis",
        text,
        count=1,
    )
    text, count2 = re.subn(
        r"#DYN_NU_CBL\s*=\s*DYN_betabar\*theta\*rho_cbl\*\(DYN_MU\*lamb_cbl\+DYN_OM\*DYN_R\)/\(1-DYN_betabar\*theta\*rho_cbl\*\(1\+DYN_MU\)\);",
        "#DYN_NU_CBL = 0; // D83 fast replay paper-zero-effect hypothesis",
        text,
        count=1,
    )
    if count1 != 1 or count2 != 1:
        raise RuntimeError(f"expected one NU_CBL assignment and one macro, found {count1} and {count2}")
    return text


def patch_lagged_networth_cbl(text: str, variant: Variant) -> str:
    if not variant.zero_lagged_networth_cbl:
        return text
    text, count = re.subn(r"\+ \(DYN_R-DYN_RCBL\)/DYN_Y\*cbl\(-1\)", "+ 0*cbl(-1)", text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one lagged CBL net-worth term, found {count}")
    return text


def patch_estimation(text: str, variant: Variant) -> str:
    command = (
        f"estimation(mode_file='{variant.replay_variant}_mode', datafile='{variant.data_name}', "
        "first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, "
        "mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=1, prefilter=0, "
        "sub_draws=0, nodisplay, nograph, nodiagnostic);"
    )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*;", command, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    return text


def parse_log_value(log_path: Path, pattern: str) -> float | str:
    if not log_path.exists():
        return "MISSING_LOG"
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def build_variant(variant: Variant) -> Path:
    data_path = LOCAL / variant.data_name
    shutil.copy2(D75_DATA, data_path)
    mode_copy = LOCAL / f"{variant.replay_variant}_mode.mat"
    shutil.copy2(D75_MODE, mode_copy)

    text = D76_REPLAY_MOD.read_text(encoding="utf-8")
    text = patch_lamb_cbl_assignment(text, variant)
    text = patch_nu_cbl(text, variant)
    text = patch_lagged_networth_cbl(text, variant)
    text = patch_estimation(text, variant)
    mod_path = LOCAL / f"{variant.replay_variant}.mod"
    header = (
        f"// D83 fast warm-start replay probe.\n"
        f"// variant_id = {variant.variant_id}\n"
        f"// interpretation = {variant.interpretation}\n"
        "// Uses D75-D mode as warm start; no optimization, no posterior, no final truth claim.\n"
    )
    mod_path.write_text(header + text, encoding="utf-8")
    return mod_path


def run_variant(variant: Variant) -> dict[str, Any]:
    mod_path = build_variant(variant)
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"{variant.replay_variant}_parser",
        90,
        LOCAL,
    )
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{variant.replay_variant}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {variant.replay_variant}.mod noclearall nograph nointeractive"
                ),
            ],
            f"{variant.replay_variant}_dynare",
            240,
            LOCAL,
        )
    log_path = LOCAL / f"{variant.replay_variant}.log"
    results_path = LOCAL / variant.replay_variant / "Output" / f"{variant.replay_variant}_results.mat"
    return {
        "variant_id": variant.variant_id,
        "interpretation": variant.interpretation,
        "replay_variant": variant.replay_variant,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "results_mat": rel(results_path),
        "results_mat_exists": results_path.exists(),
        "initial_objective_printed": parse_log_value(log_path, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_log_value(log_path, r"Log data density \[Laplace approximation\]\s*=\s*([-+0-9.eE]+)"),
        "mod_path": rel(mod_path),
        "mode_copy": rel(LOCAL / f"{variant.replay_variant}_mode.mat"),
        "mod_sha256": sha256(mod_path),
    }


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    rows = [run_variant(variant) for variant in VARIANTS]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))
    result = {
        "phase": "D83-fast-replay",
        "elapsed_seconds": round(time.time() - started, 3),
        "rows": rows,
        "verdict": "FAST_REPLAY_RESULTS_ARTIFACT_PASS" if any(row["results_mat_exists"] for row in rows) else "FAST_REPLAY_RESULTS_ARTIFACT_BLOCKED",
        "nonclaims": [
            "no_source_yaml_data_model_edit",
            "no_optimization",
            "no_posterior_convergence",
            "no_final_bgs_truth",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
