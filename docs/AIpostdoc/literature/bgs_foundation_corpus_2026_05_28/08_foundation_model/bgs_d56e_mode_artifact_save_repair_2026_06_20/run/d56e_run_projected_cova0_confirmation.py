#!/usr/bin/env python3
"""Generate and run the D56E projected-mode cova_compute=0 confirmation."""

from __future__ import annotations

import hashlib
import json
import subprocess
import time
from pathlib import Path

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
LOGS = PACKAGE / "run/logs"
SRC_MOD = LOCAL / "d56e_projected_mode_mh40.mod"
OUT_MOD = LOCAL / "d56e_projected_mode_mh40_cova0.mod"
DATA = LOCAL / "BGS_est_data_d56e_projected.csv"
MODE_FILE = "../local_inputs/d56e_freeze_both_projected_mode/Output/d56e_freeze_both_projected_mode_mode"
SUMMARY_JSON = PACKAGE / "run/d56e_projected_cova0_confirmation_summary.json"
SUMMARY_TSV = PACKAGE / "run/d56e_projected_cova0_confirmation_summary.tsv"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_logged(
    cmd: list[str],
    cwd: Path,
    stdout_path: Path,
    stderr_path: Path,
    timeout_seconds: int,
) -> tuple[int, float]:
    start = time.time()
    try:
        completed = subprocess.run(
            cmd,
            cwd=cwd,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )
        stdout_path.write_text(completed.stdout, encoding="utf-8")
        stderr_path.write_text(completed.stderr, encoding="utf-8")
        return completed.returncode, time.time() - start
    except subprocess.TimeoutExpired as exc:
        stdout_path.write_text(exc.stdout or "", encoding="utf-8")
        stderr_path.write_text((exc.stderr or "") + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - start


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def inspect_mat(path: Path) -> dict[str, object]:
    result: dict[str, object] = {"present": path.exists()}
    if not path.exists():
        return result
    data = sio.loadmat(path)
    if "xparam1" in data:
        xparam1 = np.asarray(data["xparam1"])
        result["xparam1_shape"] = list(xparam1.shape)
        result["xparam1_finite"] = finite_count(xparam1)
    if "hh" in data:
        hh = np.asarray(data["hh"])
        result["hh_shape"] = list(hh.shape)
        result["hh_finite"] = finite_count(hh)
        result["hh_sym_abs_max"] = float(np.nanmax(np.abs(hh - hh.T)))
        try:
            np.linalg.cholesky(hh)
            result["hh_cholesky"] = "pass"
        except Exception as exc:  # pragma: no cover - diagnostic script
            result["hh_cholesky"] = f"fail:{type(exc).__name__}"
        try:
            vals = np.linalg.eigvalsh((hh + hh.T) / 2)
            result["hh_sym_eig_min"] = float(vals.min())
            result["hh_sym_nonpositive_count"] = int((vals <= 0).sum())
        except Exception as exc:  # pragma: no cover - diagnostic script
            result["hh_sym_eig_status"] = f"fail:{type(exc).__name__}"
    if "fval" in data:
        result["fval"] = float(np.asarray(data["fval"]).reshape(-1)[0])
    return result


def inspect_chain(path: Path) -> dict[str, object]:
    result: dict[str, object] = {"present": path.exists()}
    if not path.exists():
        return result
    data = sio.loadmat(path)
    if "x2" in data:
        x2 = np.asarray(data["x2"])
        result["x2_shape"] = list(x2.shape)
        result["x2_finite"] = finite_count(x2)
    if "logpo2" in data:
        logpo2 = np.asarray(data["logpo2"])
        result["logpo2_shape"] = list(logpo2.shape)
        result["logpo2_finite"] = finite_count(logpo2)
    for key in ("accepted_draws_this_chain", "accepted_draws_this_file", "feval_this_chain", "feval_this_file"):
        if key in data:
            result[key] = float(np.asarray(data[key]).reshape(-1)[0])
    return result


def main() -> None:
    LOGS.mkdir(parents=True, exist_ok=True)
    text = SRC_MOD.read_text(encoding="utf-8")
    text = text.replace("d56e_projected_mode_mh40", "d56e_projected_mode_mh40_cova0")
    text = text.replace("cova_compute=1", "cova_compute=0")
    text = text.replace(
        "// D56E PACKAGE-LOCAL PROJECTED-MODE CONFIRMATION: reduced 50-parameter mode file.",
        "// D56E PACKAGE-LOCAL PROJECTED-MODE COVA0 CONFIRMATION: consume reduced mode without covariance recomputation.",
    )
    OUT_MOD.write_text(text, encoding="utf-8")

    parser_stdout = LOGS / "d56e_projected_cova0_parser_stdout.log"
    parser_stderr = LOGS / "d56e_projected_cova0_parser_stderr.log"
    dynare_stdout = LOGS / "d56e_projected_cova0_dynare_stdout.log"
    dynare_stderr = LOGS / "d56e_projected_cova0_dynare_stderr.log"

    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", OUT_MOD.name, "onlyjson", "json=parse", "notime"],
        LOCAL,
        parser_stdout,
        parser_stderr,
        60,
    )
    dynare_rc = None
    dynare_seconds = 0.0
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "/usr/bin/octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    "setenv('XDG_RUNTIME_DIR','/tmp/bgs-d56e-cova0-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {OUT_MOD.name} noclearall nograph nointeractive"
                ),
            ],
            LOCAL,
            dynare_stdout,
            dynare_stderr,
            180,
        )

    output_dir = LOCAL / "d56e_projected_mode_mh40_cova0/Output"
    chain_dir = LOCAL / "d56e_projected_mode_mh40_cova0/metropolis"
    summary: dict[str, object] = {
        "variant": str(OUT_MOD.relative_to(ROOT)),
        "data": str(DATA.relative_to(ROOT)),
        "mode_file": MODE_FILE,
        "source_mod_sha256": sha256(SRC_MOD),
        "variant_sha256": sha256(OUT_MOD),
        "data_sha256": sha256(DATA),
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3),
        "input_projected_mode": inspect_mat(PACKAGE / "local_inputs/d56e_freeze_both_projected_mode/Output/d56e_freeze_both_projected_mode_mode.mat"),
        "emitted_mode": inspect_mat(output_dir / "d56e_projected_mode_mh40_cova0_mh_mode.mat"),
        "chain": inspect_chain(chain_dir / "d56e_projected_mode_mh40_cova0_mh1_blck1.mat"),
        "non_claim": (
            "No-covariance tiny confirmation only; does not establish posterior validity, "
            "convergence, full 52-parameter covariance repair, or pydsge-Dynare equivalence."
        ),
    }

    SUMMARY_JSON.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"]
    for key, value in summary.items():
        rows.append(f"{key}\t{value}")
    SUMMARY_TSV.write_text("\n".join(rows) + "\n", encoding="utf-8")

    if parser_rc != 0:
        raise SystemExit(parser_rc)
    raise SystemExit(int(dynare_rc or 0))


if __name__ == "__main__":
    main()
