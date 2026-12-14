#!/usr/bin/env python3
"""D77 D75-D leading-candidate consolidation and MH200 readiness preflight."""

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
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D63_DIR = FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22"
D64_DIR = FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22"
D74_DIR = FOUNDATION / "bgs_d74_final_matched_finite_family_code_and_report_2026_06_22"
D75_DIR = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"

D75_MH40_MOD = D75_DIR / "local_inputs/d75d_mh40.mod"
D75_MODE = D75_DIR / "local_inputs/d75d_joint/Output/d75d_joint_mode.mat"
D75_MODE_COPY = D75_DIR / "local_inputs/d75d_joint_mode.mat"
D75_DATA = D75_DIR / "local_inputs/BGS_est_data_d75d_joint.csv"
D75_MH40_CHAIN = D75_DIR / "local_inputs/d75d_mh40/metropolis/d75d_mh40_mh1_blck1.mat"
D76_RESTRICTED_YAML = D76_DIR / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_REPLAY_MOD = D76_DIR / "local_inputs/d76_d75d_matchedH_replay.mod"

LOCAL_MODE = LOCAL / "d77_d75d_mode.mat"
LOCAL_DATA = LOCAL / "BGS_est_data_d77_d75d.csv"
LOCAL_MH200_MOD = LOCAL / "d77_d75d_mh200.mod"

SOURCE_AUDIT = PKG / "d77_source_artifact_audit.tsv"
CANDIDATE_TABLE = RUN / "d77_candidate_comparison.tsv"
MH200_SUMMARY = RUN / "d77_mh200_summary.tsv"
MH200_RESULT_JSON = RUN / "d77_consolidate_and_mh200_preflight_result.json"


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


def mat_names(values: np.ndarray) -> list[str]:
    arr = np.asarray(values)
    iterable = arr if arr.ndim == 1 else arr[:, 0]
    names: list[str] = []
    for item in iterable:
        if isinstance(item, np.ndarray):
            flat = item.reshape(-1)
            names.append(str(flat[0]) if flat.size else "")
        else:
            names.append(str(item))
    return names


def mode_info(path: Path) -> dict[str, Any]:
    data = sio.loadmat(path)
    xparam = np.asarray(data["xparam1"]).reshape(-1)
    hh = np.asarray(data["hh"])
    return {
        "parameter_count": int(xparam.size),
        "xparam_finite": f"{int(np.isfinite(xparam).sum())}/{int(xparam.size)}",
        "hh_shape": list(hh.shape),
        "hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}",
        "hh_cholesky": "pass" if np.isfinite(hh).all() and hh.shape[0] == hh.shape[1] and _chol_ok(hh) else "fail",
        "fval": float(np.asarray(data["fval"]).reshape(-1)[0]),
        "names": mat_names(data["parameter_names"]),
    }


def _chol_ok(matrix: np.ndarray) -> bool:
    try:
        np.linalg.cholesky(matrix)
        return True
    except Exception:
        return False


def chain_info(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {
            "chain_path": str(path),
            "exists": False,
            "x2_shape": "MISSING",
            "x2_finite": "MISSING",
            "logpo2_shape": "MISSING",
            "logpo2_finite": "MISSING",
            "logpo2_min": math.nan,
            "logpo2_max": math.nan,
            "logpo2_median": math.nan,
            "acceptance_proxy_unique_rows": "MISSING",
        }
    data = sio.loadmat(path)
    x2 = np.asarray(data.get("x2", np.array([])))
    logpo2 = np.asarray(data.get("logpo2", np.array([]))).reshape(-1)
    unique_rows: Any = "NA"
    if x2.size and x2.ndim == 2:
        unique_rows = int(np.unique(x2, axis=0).shape[0])
    return {
        "chain_path": str(path),
        "exists": True,
        "x2_shape": list(x2.shape),
        "x2_finite": f"{int(np.isfinite(x2).sum())}/{int(x2.size)}",
        "logpo2_shape": list(logpo2.shape),
        "logpo2_finite": f"{int(np.isfinite(logpo2).sum())}/{int(logpo2.size)}",
        "logpo2_min": float(np.min(logpo2)) if logpo2.size else math.nan,
        "logpo2_max": float(np.max(logpo2)) if logpo2.size else math.nan,
        "logpo2_median": float(np.median(logpo2)) if logpo2.size else math.nan,
        "acceptance_proxy_unique_rows": unique_rows,
    }


def patch_mh_replic(source: str) -> str:
    match = re.search(r"estimation\s*\((.*?)\)\s*;", source, flags=re.S)
    if not match:
        raise RuntimeError("estimation command not found")
    body = match.group(1)
    replacements = {
        "mode_file": "'d77_d75d_mode'",
        "datafile": "'BGS_est_data_d77_d75d.csv'",
        "mode_compute": "0",
        "mh_replic": "200",
        "mh_nblocks": "1",
        "mh_drop": "0",
        "mh_jscale": "0.05",
        "cova_compute": "1",
        "lik_init": "1",
        "prefilter": "0",
    }
    for key, value in replacements.items():
        if re.search(rf"{key}\s*=", body):
            body = re.sub(rf"{key}\s*=\s*[^,\)]+", f"{key}={value}", body)
        else:
            body = body.rstrip() + f", {key}={value}"
    return source[: match.start()] + f"estimation({body});" + source[match.end() :]


def build_mh200_variant() -> None:
    shutil.copy2(D75_MODE, LOCAL_MODE)
    shutil.copy2(D75_DATA, LOCAL_DATA)
    source = D75_MH40_MOD.read_text(encoding="utf-8")
    patched = patch_mh_replic(source)
    LOCAL_MH200_MOD.write_text(
        "// D77 package-local D75-D MH200 readiness preflight.\n"
        "// Bounded mechanics/readiness only: no posterior convergence, no validity claim, no shock/counterfactual.\n"
        + patched,
        encoding="utf-8",
    )


def candidate_rows() -> list[dict[str, Any]]:
    return [
        {
            "candidate": "D63/D74",
            "active_key_dimensions": "phi_y, LEV",
            "fixed_key_dimensions": "lamb_cbl=2, pac=1, theta=0.95 plus source persistence rows",
            "dynare_status": "finite/PD, matched-H no-MCMC",
            "pydsge_status": "43-row restricted setup/objective bridge",
            "role_after_d77": "control/predecessor",
        },
        {
            "candidate": "D64/D74",
            "active_key_dimensions": "pac, theta",
            "fixed_key_dimensions": "phi_y, LEV, lamb_cbl=2 plus source persistence rows",
            "dynare_status": "finite/PD, matched-H no-MCMC",
            "pydsge_status": "43-row restricted setup/objective bridge",
            "role_after_d77": "control/predecessor",
        },
        {
            "candidate": "D75-D/D76",
            "active_key_dimensions": "phi_y, LEV, pac, theta",
            "fixed_key_dimensions": "lamb_cbl=0.149 plus 8 fixed/deferred rows",
            "dynare_status": "finite/PD, MH40 pass, matched-H no-MCMC pass",
            "pydsge_status": "45-row restricted setup/objective bridge",
            "role_after_d77": "leading restricted matched candidate if MH200 passes",
        },
    ]


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)

    source_paths = [
        ("d75_mh40_mod", D75_MH40_MOD),
        ("d75_mode", D75_MODE),
        ("d75_mode_copy", D75_MODE_COPY),
        ("d75_data", D75_DATA),
        ("d75_mh40_chain", D75_MH40_CHAIN),
        ("d76_restricted_yaml", D76_RESTRICTED_YAML),
        ("d76_replay_mod", D76_REPLAY_MOD),
        ("d74_report", D74_DIR / "final_matched_finite_family_report_d74.md"),
        ("d63_mode", D63_DIR / "local_inputs/d63_candidate_mode.mat"),
        ("d64_mode", D64_DIR / "local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat"),
    ]
    source_rows = [
        {"role": role, "path": str(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() and path.is_file() else ""}
        for role, path in source_paths
    ]
    write_tsv(SOURCE_AUDIT, source_rows, ["role", "path", "exists", "sha256"])
    missing = [row for row in source_rows if not row["exists"]]

    rows = candidate_rows()
    write_tsv(CANDIDATE_TABLE, rows, ["candidate", "active_key_dimensions", "fixed_key_dimensions", "dynare_status", "pydsge_status", "role_after_d77"])

    result: dict[str, Any] = {
        "phase": "D77",
        "role": "leading_d75d_candidate_consolidation_and_bounded_mh200_preflight",
        "non_claims": [
            "no_source_edit",
            "no_unbounded_mcmc",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_active_lamb_cbl_repair",
            "no_full_54_parameter_model",
            "no_shock_extraction",
            "no_counterfactual",
            "no_final_bgs_truth",
        ],
        "source_missing": missing,
    }
    if missing:
        result["verdict"] = "D77_BLOCKED_SOURCE_ARTIFACT_MISSING"
        MH200_RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    d75_mode = mode_info(D75_MODE)
    result["d75_mode_info"] = {k: v for k, v in d75_mode.items() if k != "names"}
    result["d75_mh40_chain_info"] = chain_info(D75_MH40_CHAIN)

    build_mh200_variant()
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", LOCAL_MH200_MOD.name, "onlyjson", "json=parse", "notime"],
        "d77_d75d_mh200_parser",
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
                    "setenv('XDG_RUNTIME_DIR','/tmp/d77-d75d-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {LOCAL_MH200_MOD.name} noclearall nograph nointeractive"
                ),
            ],
            "d77_d75d_mh200_dynare",
            900,
            LOCAL,
        )

    chain_path = LOCAL / "d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat"
    chain = chain_info(chain_path)
    gate_pass = bool(
        parser_rc == 0
        and dynare_rc == 0
        and chain.get("exists")
        and chain.get("x2_finite") == "9000/9000"
        and chain.get("logpo2_finite") == "200/200"
    )
    summary = {
        "variant": "d77_d75d_mh200",
        "mod_path": str(LOCAL_MH200_MOD),
        "mode_path": str(LOCAL_MODE),
        "data_path": str(LOCAL_DATA),
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "gate_pass": gate_pass,
        "stdout_log": str(LOGS / "d77_d75d_mh200_dynare_stdout.log"),
        "stderr_log": str(LOGS / "d77_d75d_mh200_dynare_stderr.log"),
        **chain,
    }
    write_tsv(
        MH200_SUMMARY,
        [summary],
        [
            "variant",
            "mod_path",
            "mode_path",
            "data_path",
            "parser_returncode",
            "parser_seconds",
            "dynare_returncode",
            "dynare_seconds",
            "gate_pass",
            "chain_path",
            "exists",
            "x2_shape",
            "x2_finite",
            "logpo2_shape",
            "logpo2_finite",
            "logpo2_min",
            "logpo2_max",
            "logpo2_median",
            "acceptance_proxy_unique_rows",
            "stdout_log",
            "stderr_log",
        ],
    )
    result.update(
        {
            "candidate_table": str(CANDIDATE_TABLE),
            "mh200_summary": summary,
            "wall_seconds": round(time.time() - started, 6),
            "verdict": "D77_D75D_LEADING_RESTRICTED_CANDIDATE_AND_MH200_READINESS_PASS_WITH_NONCLAIMS" if gate_pass else "D77_D75D_MH200_READINESS_BLOCKED_OR_PARTIAL",
        }
    )
    MH200_RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
