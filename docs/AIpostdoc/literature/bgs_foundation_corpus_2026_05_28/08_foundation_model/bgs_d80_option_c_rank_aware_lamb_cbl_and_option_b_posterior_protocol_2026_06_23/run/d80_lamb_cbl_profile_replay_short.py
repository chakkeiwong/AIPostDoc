#!/usr/bin/env python3
"""Short-name D80 fixed-lamb_cbl replay/profile diagnostics."""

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
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
PROGRESS = PKG / "progress_ledger.md"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D75 = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"

BASE_MOD = D75 / "local_inputs/d75d_joint.mod"
BASE_MODE = D75 / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
BASE_DATA = D75 / "local_inputs/BGS_est_data_d75d_joint.csv"

PROFILE = [
    ("d80p0", 0.0),
    ("d80p005", 0.05),
    ("d80p0149", 0.149),
    ("d80p05", 0.5),
    ("d80p1", 1.0),
    ("d80p2", 2.0),
    ("d80p3", 3.0),
]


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


def patch_text(source: str, variant: str, value: float) -> str:
    data_name = f"data_{variant}.csv"
    text = replace_one(
        source,
        r"lamb_cbl[ \t]*=[ \t]*[-+0-9.eE]+;[ \t]*(?://[^\n]*)?",
        f"lamb_cbl = {value:.16g}; // D80 short fixed-lamb_cbl replay for {variant}",
    )
    match = re.search(r"estimation\s*\((.*?)\)\s*;", text, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    body = match.group(1)
    replacements = {
        "mode_file": f"'{variant}_mode'",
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
    for key, repl in replacements.items():
        if re.search(rf"{key}\s*=", body):
            body = re.sub(rf"{key}\s*=\s*[^,\)]+", f"{key}={repl}", body)
        else:
            body = body.rstrip() + f", {key}={repl}"
    text = text[: match.start()] + f"estimation({body});" + text[match.end() :]
    return (
        "// D80 package-local short-name fixed-lamb_cbl profile replay.\n"
        "// Bounded no-MCMC replay; no posterior/convergence/final BGS truth claim.\n"
        f"// lamb_cbl_profile_value = {value:.16g}\n"
        + text
    )


def parse_initial_value(log_path: Path) -> float:
    if not log_path.exists():
        return math.nan
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def parse_laplace(log_path: Path) -> float:
    if not log_path.exists():
        return math.nan
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"Log data density \[Laplace approximation\] is\s*([-+0-9.eE]+)\.", text)
    return float(match.group(1)) if match else math.nan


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
    rc, seconds = run_logged(["octave", "--no-gui", "--quiet", "--eval", code], f"{variant}_inspect_results", 120, ROOT)
    stdout = (LOGS / f"{variant}_inspect_results_stdout.log").read_text(encoding="utf-8", errors="replace")
    parsed: dict[str, Any] = {"results_mat_exists": True, "results_mat": str(mat_path), "inspect_returncode": rc, "inspect_seconds": round(seconds, 3)}
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            parsed[parts[0]] = parts[1]
    return parsed


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    audit = [
        {"role": "base_mod", "path": str(BASE_MOD), "exists": BASE_MOD.exists(), "sha256": sha256(BASE_MOD) if BASE_MOD.exists() else ""},
        {"role": "base_mode", "path": str(BASE_MODE), "exists": BASE_MODE.exists(), "sha256": sha256(BASE_MODE) if BASE_MODE.exists() else ""},
        {"role": "base_data", "path": str(BASE_DATA), "exists": BASE_DATA.exists(), "sha256": sha256(BASE_DATA) if BASE_DATA.exists() else ""},
    ]
    write_tsv(RUN / "d80_profile_short_source_audit.tsv", audit, ["role", "path", "exists", "sha256"])
    if not all(row["exists"] for row in audit):
        raise SystemExit("missing source artifact")

    rows: list[dict[str, Any]] = []
    source = BASE_MOD.read_text(encoding="utf-8")
    for variant, value in PROFILE:
        data_name = f"data_{variant}.csv"
        shutil.copy2(BASE_DATA, LOCAL / data_name)
        shutil.copy2(BASE_MODE, LOCAL / f"{variant}_mode.mat")
        mod_path = LOCAL / f"{variant}.mod"
        mod_path.write_text(patch_text(source, variant, value), encoding="utf-8")
        (RUN / f"{variant}_manifest.json").write_text(
            json.dumps(
                {
                    "variant": variant,
                    "lamb_cbl": value,
                    "mod": str(mod_path.relative_to(ROOT)),
                    "data": str((LOCAL / data_name).relative_to(ROOT)),
                    "mode": str((LOCAL / f"{variant}_mode.mat").relative_to(ROOT)),
                    "source_mod_sha256": sha256(BASE_MOD),
                    "variant_mod_sha256": sha256(mod_path),
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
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
                        f"setenv('XDG_RUNTIME_DIR','/tmp/{variant}-rt'); "
                        "addpath('/usr/lib/dynare/matlab'); "
                        f"dynare {variant}.mod noclearall nograph nointeractive"
                    ),
                ],
                f"{variant}_dynare",
                900,
                LOCAL,
            )
        stdout = LOGS / f"{variant}_dynare_stdout.log"
        stderr = LOGS / f"{variant}_dynare_stderr.log"
        row = {
            "variant": variant,
            "lamb_cbl": value,
            "parser_returncode": parser_rc,
            "parser_seconds": round(parser_seconds, 3),
            "dynare_returncode": dynare_rc,
            "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
            "initial_log_posterior_or_likelihood": parse_initial_value(stdout),
            "laplace_log_data_density": parse_laplace(stdout),
            "stdout_log": str(stdout),
            "stderr_log": str(stderr),
            "stderr_contains_runtime_permission_warning": "QStandardPaths" in stderr.read_text(encoding="utf-8", errors="replace") if stderr.exists() else False,
            "non_claim": "D80 short-name no-MCMC profile only.",
            **inspect_results(variant),
        }
        rows.append(row)
        (RUN / f"{variant}_summary.json").write_text(json.dumps(row, indent=2) + "\n", encoding="utf-8")

    finite_rows = [row for row in rows if math.isfinite(float(row["initial_log_posterior_or_likelihood"]))]
    best_initial = max(finite_rows, key=lambda row: row["initial_log_posterior_or_likelihood"]) if finite_rows else None
    best_laplace_rows = [row for row in rows if math.isfinite(float(row["laplace_log_data_density"]))]
    best_laplace = max(best_laplace_rows, key=lambda row: row["laplace_log_data_density"]) if best_laplace_rows else None
    result = {
        "summary": {
            "finite_initial_points": len(finite_rows),
            "results_mat_points": sum(1 for row in rows if row.get("results_mat_exists")),
            "best_by_initial_log_posterior_higher_is_better": best_initial["lamb_cbl"] if best_initial else None,
            "best_by_laplace_log_data_density_higher_is_better": best_laplace["lamb_cbl"] if best_laplace else None,
            "baseline": 0.149,
            "non_claim": "Profile only; no posterior convergence and no active lamb_cbl repair.",
        },
        "rows": rows,
    }
    (RUN / "d80_lamb_cbl_profile_short_result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    fields = [
        "variant",
        "lamb_cbl",
        "parser_returncode",
        "dynare_returncode",
        "dynare_seconds",
        "initial_log_posterior_or_likelihood",
        "laplace_log_data_density",
        "results_mat_exists",
        "H_DIM",
        "H_DIAG_SUM",
        "EST_NVX",
        "EST_NVN",
        "EST_NP",
        "stderr_contains_runtime_permission_warning",
        "non_claim",
    ]
    write_tsv(RUN / "d80_lamb_cbl_profile_short_summary.tsv", rows, fields)
    PROGRESS.write_text(
        PROGRESS.read_text(encoding="utf-8")
        + "| 2026-06-23 diagnostic | Ran short-name fixed-`lamb_cbl` no-MCMC replay profile from D75-D mode. | `run/d80_lamb_cbl_profile_short_*` | complete |\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
