#!/usr/bin/env python3
"""D80 fixed-lamb_cbl replay/profile diagnostics from the D75-D baseline."""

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

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
PROGRESS = PKG / "progress_ledger.md"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D75 = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"

BASE_MOD = D75 / "local_inputs/d75d_joint.mod"
BASE_MODE = D75 / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
BASE_DATA = D75 / "local_inputs/BGS_est_data_d75d_joint.csv"

PROFILE_VALUES = [0.0, 0.05, 0.149, 0.5, 1.0, 2.0, 3.0]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    try:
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
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - start


def replace_one(text: str, pattern: str, repl: str, *, flags: int = 0) -> str:
    text, count = re.subn(pattern, repl, text, count=1, flags=flags)
    if count != 1:
        raise RuntimeError(f"expected one replacement for {pattern!r}, got {count}")
    return text


def set_lamb_cbl(text: str, value: float, variant: str) -> str:
    return replace_one(
        text,
        r"lamb_cbl[ \t]*=[ \t]*[-+0-9.eE]+;[ \t]*(?://[^\n]*)?",
        f"lamb_cbl = {value:.16g}; // D80 fixed-lamb_cbl profile replay for {variant}",
    )


def patch_estimation(source: str, variant: str, mode_name: str, data_name: str) -> str:
    match = re.search(r"estimation\s*\((.*?)\)\s*;", source, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    body = match.group(1)
    replacements = {
        "mode_file": f"'{mode_name}'",
        "datafile": f"'{data_name}'",
        "mode_compute": "0",
        "mh_replic": "0",
        "mh_nblocks": "1",
        "mh_drop": "0",
        "mh_jscale": "0.05",
        "cova_compute": "1",
        "lik_init": "1",
        "prefilter": "0",
        "sub_draws": "0",
    }
    for key, value in replacements.items():
        if re.search(rf"{key}\s*=", body):
            body = re.sub(rf"{key}\s*=\s*[^,\)]+", f"{key}={value}", body)
        else:
            body = body.rstrip() + f", {key}={value}"
    return source[: match.start()] + f"estimation({body});" + source[match.end() :]


def parse_initial_value(log_path: Path) -> float:
    if not log_path.exists():
        return math.nan
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def parse_warning_flags(log_path: Path) -> dict[str, Any]:
    text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    patterns = {
        "contains_nan": r"\bNaN\b|nan",
        "contains_inf": r"\bInf\b|inf",
        "contains_error": r"\bERROR\b|error:",
        "contains_warning": r"\bWARNING\b|warning:",
        "contains_complex": r"complex",
    }
    return {key: bool(re.search(pattern, text, flags=re.I)) for key, pattern in patterns.items()}


def inspect_results(variant: str) -> dict[str, Any]:
    mat_path = LOCAL / variant / "Output" / f"{variant}_results.mat"
    if not mat_path.exists():
        return {"results_mat": str(mat_path), "results_mat_exists": False}
    code = (
        f"load('{mat_path}'); "
        "printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); "
        "printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); "
        "printf('EST_NVX %d\\n', estim_params_.nvx); "
        "printf('EST_NVN %d\\n', estim_params_.nvn); "
        "printf('EST_NP %d\\n', estim_params_.np); "
        "if exist('oo_','var') && isfield(oo_,'posterior_mode') "
        "printf('HAS_POSTERIOR_MODE 1\\n'); else printf('HAS_POSTERIOR_MODE 0\\n'); endif;"
    )
    rc, seconds = run_logged(["octave", "--no-gui", "--quiet", "--eval", code], f"{variant}_inspect_results", 120, ROOT)
    stdout = (LOGS / f"{variant}_inspect_results_stdout.log").read_text(encoding="utf-8", errors="replace")
    parsed: dict[str, Any] = {
        "results_mat": str(mat_path),
        "results_mat_exists": True,
        "inspect_returncode": rc,
        "inspect_seconds": round(seconds, 3),
    }
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            parsed[parts[0]] = parts[1]
    return parsed


def build_variant(value: float) -> dict[str, Any]:
    value_label = f"{value:.3f}".replace(".", "p").replace("-", "m")
    variant = f"d80_lcbl_profile_{value_label}"
    data_name = f"BGS_est_data_{variant}.csv"
    mode_name = f"{variant}_mode"
    shutil.copy2(BASE_DATA, LOCAL / data_name)
    shutil.copy2(BASE_MODE, LOCAL / f"{mode_name}.mat")
    source = BASE_MOD.read_text(encoding="utf-8")
    patched = set_lamb_cbl(source, value, variant)
    patched = patch_estimation(patched, variant, mode_name, data_name)
    patched = (
        "// D80 package-local fixed-lamb_cbl profile replay.\n"
        "// Starts from D75-D active-parameter mode; changes only lamb_cbl calibration.\n"
        "// Bounded no-MCMC replay only; no posterior/convergence/final BGS truth claim.\n"
        f"// lamb_cbl_profile_value = {value:.16g}\n"
        + patched
    )
    mod_path = LOCAL / f"{variant}.mod"
    mod_path.write_text(patched, encoding="utf-8")
    manifest = {
        "variant": variant,
        "lamb_cbl": value,
        "source_mod": str(BASE_MOD.relative_to(ROOT)),
        "source_mode": str(BASE_MODE.relative_to(ROOT)),
        "source_data": str(BASE_DATA.relative_to(ROOT)),
        "mod_path": str(mod_path.relative_to(ROOT)),
        "mode_file": str((LOCAL / f"{mode_name}.mat").relative_to(ROOT)),
        "data_file": str((LOCAL / data_name).relative_to(ROOT)),
        "hashes": {
            "source_mod_sha256": sha256(BASE_MOD),
            "source_mode_sha256": sha256(BASE_MODE),
            "source_data_sha256": sha256(BASE_DATA),
            "variant_mod_sha256": sha256(mod_path),
        },
    }
    (RUN / f"{variant}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def run_variant(manifest: dict[str, Any]) -> dict[str, Any]:
    variant = manifest["variant"]
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", f"{variant}.mod", "onlyjson", "json=parse", "notime"],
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{variant}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {variant}.mod noclearall nograph nointeractive"
                ),
            ],
            f"{variant}_dynare",
            900,
            LOCAL,
        )
    stdout_log = LOGS / f"{variant}_dynare_stdout.log"
    stderr_log = LOGS / f"{variant}_dynare_stderr.log"
    initial_value = parse_initial_value(stdout_log)
    warnings = parse_warning_flags(stdout_log)
    warnings.update({f"stderr_{k}": v for k, v in parse_warning_flags(stderr_log).items()})
    result = {
        "variant": variant,
        "lamb_cbl": manifest["lamb_cbl"],
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "initial_log_posterior_or_likelihood": initial_value,
        "stdout_log": str(stdout_log),
        "stderr_log": str(stderr_log),
        "non_claim": "D80 no-MCMC fixed-lamb_cbl replay/profile only.",
        **warnings,
        **inspect_results(variant),
    }
    (RUN / f"{variant}_summary.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    source_audit = [
        {"role": "base_mod", "path": str(BASE_MOD), "exists": BASE_MOD.exists(), "sha256": sha256(BASE_MOD) if BASE_MOD.exists() else ""},
        {"role": "base_mode", "path": str(BASE_MODE), "exists": BASE_MODE.exists(), "sha256": sha256(BASE_MODE) if BASE_MODE.exists() else ""},
        {"role": "base_data", "path": str(BASE_DATA), "exists": BASE_DATA.exists(), "sha256": sha256(BASE_DATA) if BASE_DATA.exists() else ""},
    ]
    write_tsv(RUN / "d80_profile_source_audit.tsv", source_audit, ["role", "path", "exists", "sha256"])
    if not all(row["exists"] for row in source_audit):
        raise SystemExit("missing source artifact for D80 profile")

    rows = []
    for value in PROFILE_VALUES:
        manifest = build_variant(value)
        rows.append(run_variant(manifest))
    finite_values = [
        row["initial_log_posterior_or_likelihood"]
        for row in rows
        if isinstance(row["initial_log_posterior_or_likelihood"], float)
        and math.isfinite(row["initial_log_posterior_or_likelihood"])
    ]
    best_value = None
    if finite_values:
        # Dynare prints log posterior/likelihood values here; higher is better.
        best_row = max(
            [
                row
                for row in rows
                if isinstance(row["initial_log_posterior_or_likelihood"], float)
                and math.isfinite(row["initial_log_posterior_or_likelihood"])
            ],
            key=lambda row: row["initial_log_posterior_or_likelihood"],
        )
        best_value = best_row["lamb_cbl"]
    summary = {
        "profile_values": PROFILE_VALUES,
        "finite_profile_points": len(finite_values),
        "best_value_by_dynare_initial_log_posterior_higher_is_better": best_value,
        "baseline_value": 0.149,
        "non_claim": "Profile replay only; no active lamb_cbl repair and no posterior convergence claim.",
    }
    (RUN / "d80_lamb_cbl_profile_replay_result.json").write_text(
        json.dumps({"summary": summary, "rows": rows}, indent=2) + "\n",
        encoding="utf-8",
    )
    fields = [
        "variant",
        "lamb_cbl",
        "parser_returncode",
        "dynare_returncode",
        "dynare_seconds",
        "initial_log_posterior_or_likelihood",
        "results_mat_exists",
        "H_DIM",
        "H_DIAG_SUM",
        "EST_NVX",
        "EST_NVN",
        "EST_NP",
        "contains_nan",
        "contains_inf",
        "contains_error",
        "stderr_contains_error",
        "non_claim",
    ]
    write_tsv(RUN / "d80_lamb_cbl_profile_replay_summary.tsv", rows, fields)
    PROGRESS.write_text(
        PROGRESS.read_text(encoding="utf-8")
        + "| 2026-06-23 diagnostic | Ran fixed-`lamb_cbl` no-MCMC replay profile from D75-D mode. | `run/d80_lamb_cbl_profile_replay_*` | complete |\n",
        encoding="utf-8",
    )
    print(json.dumps({"summary": summary, "rows": rows}, indent=2))


if __name__ == "__main__":
    main()
