#!/usr/bin/env python3
"""Build and run the D75 calibrated-H active-lamb_cbl retest."""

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

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"

FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D74 = FOUNDATION / "bgs_d74_final_matched_finite_family_code_and_report_2026_06_22"

BASE_MOD = D74 / "local_inputs/d74_d63_matched_finite_family.mod"
BASE_DATA = D74 / "local_inputs/BGS_est_data_d74_d63.csv"
BASE_MODE = D74 / "local_inputs/d74_d63_candidate_mode.mat"

VARIANT = "d75a_calibrated_h_lcbl_active"
MODE_NAME = f"{VARIANT}_start_mode"
DATA_NAME = "BGS_est_data_d75a.csv"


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


def mat_names(raw: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in np.asarray(raw)[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def load_mode(path: Path) -> tuple[list[str], np.ndarray]:
    data = sio.loadmat(path)
    return mat_names(data["parameter_names"]), np.asarray(data["xparam1"], dtype=float).reshape(-1)


def replace_one(text: str, pattern: str, repl: str, *, flags: int = 0) -> str:
    text, count = re.subn(pattern, repl, text, count=1, flags=flags)
    if count != 1:
        raise RuntimeError(f"expected one replacement for {pattern!r}, got {count}")
    return text


def set_assignment(text: str, name: str, value: float, comment: str) -> str:
    return replace_one(
        text,
        rf"{name}[ \t]*=[ \t]*[-+0-9.eE]+;[ \t]*(?://[^\n]*)?",
        f"{name} = {value:.16g}; // {comment}",
    )


def restore_lamb_cbl_row(text: str) -> str:
    row = "lamb_cbl,0.149,1e-6,20,GAMMA_PDF,3.0,3.0;"
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if "lamb_cbl," in line and "removed from estimated_params" in line:
            lines[idx] = row
            return "\n".join(lines) + "\n"
    raise RuntimeError("could not find commented lamb_cbl estimated_params row")


def patch_estimation(text: str) -> str:
    return replace_one(
        text,
        r"estimation\(.*?\);",
        (
            f"estimation(mode_file='{MODE_NAME}', datafile='{DATA_NAME}', first_obs=1, nobs=187, "
            "mode_compute=4, mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, "
            "cova_compute=1, lik_init=1, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);"
        ),
        flags=re.S,
    )


def active_order_from_mod(text: str) -> list[str]:
    in_block = False
    names: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if line == "estimated_params;":
            in_block = True
            continue
        if in_block and line == "end;":
            return names
        if not in_block or not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        first = line.split(",", 1)[0].strip()
        if first.startswith("stderr "):
            names.append(first.split(None, 1)[1].strip())
        elif "," in line:
            names.append(first)
    raise RuntimeError("estimated_params block did not end")


def write_start_mode(active_order: list[str], out: Path) -> dict[str, Any]:
    names, values = load_mode(BASE_MODE)
    base = dict(zip(names, values))
    out_values: list[float] = []
    missing: list[str] = []
    for name in active_order:
        if name == "lamb_cbl":
            out_values.append(0.149)
        elif name in base:
            out_values.append(float(base[name]))
        else:
            missing.append(name)
    if missing:
        raise RuntimeError(f"missing start values for {missing}")
    sio.savemat(
        out,
        {
            "xparam1": np.asarray(out_values, dtype=float).reshape(-1, 1),
            "parameter_names": np.asarray(active_order, dtype=object).reshape(-1, 1),
        },
    )
    return {
        "parameter_count": len(active_order),
        "active_order": active_order,
        "start_overrides": {"lamb_cbl": 0.149},
    }


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def cholesky_status(matrix: np.ndarray) -> str:
    if not np.isfinite(matrix).all():
        return "fail:nonfinite"
    try:
        np.linalg.cholesky(matrix)
        return "pass"
    except Exception as exc:
        return f"fail:{type(exc).__name__}"


def inspect_mode(path: Path) -> dict[str, Any]:
    result: dict[str, Any] = {
        "mode_path": str(path),
        "mode_file_present": path.exists(),
        "passes_finite_pd_covariance_gate": False,
    }
    if not path.exists():
        return result
    data = sio.loadmat(path)
    names = mat_names(data["parameter_names"]) if "parameter_names" in data else []
    if names:
        result["parameter_count"] = len(names)
        result["parameter_names"] = names
    if "xparam1" in data:
        xparam1 = np.asarray(data["xparam1"], dtype=float)
        result["xparam1_shape"] = list(xparam1.shape)
        result["xparam1_finite"] = finite_count(xparam1)
        if names and xparam1.size == len(names):
            result["xparam1_by_name"] = dict(zip(names, [float(x) for x in xparam1.reshape(-1)]))
    if "hh" in data:
        hh = np.asarray(data["hh"], dtype=float)
        result["hh_shape"] = list(hh.shape)
        result["hh_finite"] = finite_count(hh)
        result["hh_nonfinite_entries"] = int((~np.isfinite(hh)).sum())
        result["hh_cholesky"] = cholesky_status(hh)
        if names and hh.shape[0] == len(names):
            bad = sorted(
                {names[i] for i, _ in np.argwhere(~np.isfinite(hh))}
                | {names[j] for _, j in np.argwhere(~np.isfinite(hh))}
            )
            result["hh_nonfinite_parameter_names"] = bad
            rows: list[dict[str, Any]] = []
            bad_mask = ~np.isfinite(hh)
            for idx, name in enumerate(names):
                row_bad = int(bad_mask[idx, :].sum())
                col_bad = int(bad_mask[:, idx].sum())
                if row_bad or col_bad:
                    rows.append(
                        {
                            "parameter": name,
                            "row_nonfinite": row_bad,
                            "col_nonfinite": col_bad,
                            "combined": row_bad + col_bad,
                        }
                    )
            rows.sort(key=lambda item: (-int(item["combined"]), str(item["parameter"])))
            result["hessian_nonfinite_rowcol"] = rows
    if "fval" in data:
        result["fval"] = float(np.asarray(data["fval"]).reshape(-1)[0])
    x_num, x_den = result.get("xparam1_finite", "0/1").split("/")
    h_num, h_den = result.get("hh_finite", "0/1").split("/")
    result["passes_finite_pd_covariance_gate"] = bool(
        x_num == x_den and h_num == h_den and result.get("hh_cholesky") == "pass"
    )
    return result


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)

    shutil.copy2(BASE_DATA, LOCAL / DATA_NAME)
    source = BASE_MOD.read_text(encoding="utf-8")
    patched = restore_lamb_cbl_row(source)
    patched = set_assignment(patched, "lamb_cbl", 0.149, "D75 active-row start for calibrated-H lamb_cbl retest")
    patched = set_assignment(patched, "pac", 1.0, "D75 fixed source support for isolated lamb_cbl retest")
    patched = set_assignment(patched, "theta", 0.95, "D75 fixed source support for isolated lamb_cbl retest")
    patched = patch_estimation(patched)
    patched = (
        "// D75 calibrated-H active-lamb_cbl retest.\n"
        "// Node card: node_cards/d75_node_001_calibrated_h_active_lamb_cbl_retest.md\n"
        "// Starts from D74 D63 matched finite-family candidate and restores only lamb_cbl.\n"
        "// Bounded mode/covariance diagnostic only; no posterior/convergence/final-truth claim.\n"
        + patched
    )
    mod_path = LOCAL / f"{VARIANT}.mod"
    mod_path.write_text(patched, encoding="utf-8")
    start_manifest = write_start_mode(active_order_from_mod(patched), LOCAL / f"{MODE_NAME}.mat")

    manifest = {
        "variant": VARIANT,
        "base_mod": str(BASE_MOD.relative_to(ROOT)),
        "base_data": str(BASE_DATA.relative_to(ROOT)),
        "base_mode": str(BASE_MODE.relative_to(ROOT)),
        "variant_mod": str(mod_path.relative_to(ROOT)),
        "variant_data": str((LOCAL / DATA_NAME).relative_to(ROOT)),
        "variant_start_mode": str((LOCAL / f"{MODE_NAME}.mat").relative_to(ROOT)),
        "hashes": {
            "base_mod_sha256": sha256(BASE_MOD),
            "base_data_sha256": sha256(BASE_DATA),
            "base_mode_sha256": sha256(BASE_MODE),
            "variant_mod_sha256": sha256(mod_path),
            "variant_data_sha256": sha256(LOCAL / DATA_NAME),
            "variant_start_mode_sha256": sha256(LOCAL / f"{MODE_NAME}.mat"),
        },
        "start_manifest": start_manifest,
        "non_claim": "D75 bounded diagnostic only; no posterior/convergence/final BGS truth claim.",
    }
    (RUN / f"{VARIANT}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"{VARIANT}_parser",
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{VARIANT}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{VARIANT}_dynare",
            1800,
            LOCAL,
        )

    mode_path = LOCAL / VARIANT / "Output" / f"{VARIANT}_mode.mat"
    mode_inspection = inspect_mode(mode_path)
    (RUN / f"{VARIANT}_mode_inspection.json").write_text(
        json.dumps(mode_inspection, indent=2) + "\n", encoding="utf-8"
    )

    hessian_rows = mode_inspection.get("hessian_nonfinite_rowcol", [])
    if isinstance(hessian_rows, list):
        write_tsv(
            RUN / f"{VARIANT}_hessian_rowcol.tsv",
            hessian_rows,
            ["parameter", "row_nonfinite", "col_nonfinite", "combined"],
        )

    summary = {
        "variant": VARIANT,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "mode_file_present": mode_inspection.get("mode_file_present"),
        "passes_finite_pd_covariance_gate": mode_inspection.get("passes_finite_pd_covariance_gate"),
        "lamb_cbl_mode_value": mode_inspection.get("xparam1_by_name", {}).get("lamb_cbl")
        if isinstance(mode_inspection.get("xparam1_by_name"), dict)
        else None,
        "hh_finite": mode_inspection.get("hh_finite"),
        "hh_cholesky": mode_inspection.get("hh_cholesky"),
        "hh_nonfinite_parameter_names": mode_inspection.get("hh_nonfinite_parameter_names"),
        "fval": mode_inspection.get("fval"),
    }
    (RUN / f"{VARIANT}_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    write_tsv(RUN / f"{VARIANT}_summary.tsv", [summary], list(summary.keys()))

    progress = PKG / "progress_ledger.md"
    with progress.open("a", encoding="utf-8") as handle:
        handle.write(
            f"| 2026-06-23 runtime | Built and ran `{VARIANT}` bounded diagnostic. | "
            f"`run/{VARIANT}_summary.*` | parser={parser_rc}, dynare={dynare_rc} |\n"
        )

    print(json.dumps(summary, indent=2))
    raise SystemExit(0 if parser_rc == 0 and dynare_rc == 0 else 1)


if __name__ == "__main__":
    main()
