#!/usr/bin/env python3
"""Run D75 fixed-low lamb_cbl finite-family sensitivity diagnostics."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import shutil
import subprocess
import time
from dataclasses import dataclass, field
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

LOW_LAMB_CBL = 0.149


@dataclass(frozen=True)
class Variant:
    variant_id: str
    source_mod: Path
    source_data: Path
    source_mode: Path
    data_name: str
    purpose: str
    fixed_assignments: dict[str, float] = field(default_factory=dict)
    restore_rows: dict[str, str] = field(default_factory=dict)
    start_overrides: dict[str, float] = field(default_factory=dict)
    conditional_on: list[str] = field(default_factory=list)


VARIANTS = [
    Variant(
        variant_id="d75b_d63_lcbl_fixed0149",
        source_mod=D74 / "local_inputs/d74_d63_matched_finite_family.mod",
        source_data=D74 / "local_inputs/BGS_est_data_d74_d63.csv",
        source_mode=D74 / "local_inputs/d74_d63_candidate_mode.mat",
        data_name="BGS_est_data_d75b_d63.csv",
        purpose="D63 active phi_y/LEV family with lamb_cbl fixed at paper-posterior proxy 0.149.",
        fixed_assignments={"lamb_cbl": LOW_LAMB_CBL, "pac": 1.0, "theta": 0.95},
    ),
    Variant(
        variant_id="d75c_d64_lcbl_fixed0149",
        source_mod=D74 / "local_inputs/d74_d64_matched_finite_family.mod",
        source_data=D74 / "local_inputs/BGS_est_data_d74_d64.csv",
        source_mode=D74 / "local_inputs/d74_d64_candidate_mode.mat",
        data_name="BGS_est_data_d75c_d64.csv",
        purpose="D64 active pac/theta family with lamb_cbl fixed at paper-posterior proxy 0.149.",
        fixed_assignments={"lamb_cbl": LOW_LAMB_CBL},
    ),
    Variant(
        variant_id="d75d_joint_phiy_lev_pac_theta_lcbl_fixed0149",
        source_mod=D74 / "local_inputs/d74_d64_matched_finite_family.mod",
        source_data=D74 / "local_inputs/BGS_est_data_d74_d64.csv",
        source_mode=D74 / "local_inputs/d74_d64_candidate_mode.mat",
        data_name="BGS_est_data_d75d_joint.csv",
        purpose=(
            "One conditional integration probe: active phi_y/LEV/pac/theta with "
            "lamb_cbl fixed at paper-posterior proxy 0.149."
        ),
        fixed_assignments={"lamb_cbl": LOW_LAMB_CBL},
        restore_rows={
            "phi_y": "phi_y,0.01788098939115143,0.001,0.5,NORMAL_PDF,0.125,0.05;",
            "LEV": "LEV,1.298515716540152,0.5,10,NORMAL_PDF,3.0,1.;",
        },
        start_overrides={"phi_y": 0.01788098939115143, "LEV": 1.298515716540152},
        conditional_on=["d75b_d63_lcbl_fixed0149", "d75c_d64_lcbl_fixed0149"],
    ),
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


def restore_or_insert_row(text: str, name: str, row: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if f"{name}," in line and ("removed from estimated_params" in line or "fixed row" in line or "quarantined" in line):
            lines[idx] = row
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"could not restore estimated row for {name}")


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


def patch_estimation(text: str, variant: Variant) -> str:
    return replace_one(
        text,
        r"estimation\(.*?\);",
        (
            f"estimation(mode_file='{variant.variant_id}_start_mode', datafile='{variant.data_name}', "
            "first_obs=1, nobs=187, mode_compute=4, mh_replic=0, mh_nblocks=1, mh_drop=0, "
            "mh_jscale=0.05, cova_compute=1, lik_init=1, prefilter=0, sub_draws=0, "
            "nodisplay, nograph, nodiagnostic);"
        ),
        flags=re.S,
    )


def write_start_mode(variant: Variant, active_order: list[str], out: Path) -> dict[str, Any]:
    names, values = load_mode(variant.source_mode)
    base = dict(zip(names, values))
    out_values: list[float] = []
    missing: list[str] = []
    for name in active_order:
        if name in variant.start_overrides:
            out_values.append(float(variant.start_overrides[name]))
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
        "start_overrides": variant.start_overrides,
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
            bad_mask = ~np.isfinite(hh)
            rows: list[dict[str, Any]] = []
            for idx, name in enumerate(names):
                row_bad = int(bad_mask[idx, :].sum())
                col_bad = int(bad_mask[:, idx].sum())
                if row_bad or col_bad:
                    rows.append({"parameter": name, "row_nonfinite": row_bad, "col_nonfinite": col_bad, "combined": row_bad + col_bad})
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


def build_variant(variant: Variant) -> dict[str, Any]:
    shutil.copy2(variant.source_data, LOCAL / variant.data_name)
    text = variant.source_mod.read_text(encoding="utf-8")
    for name, value in variant.fixed_assignments.items():
        text = set_assignment(text, name, value, f"D75 fixed-low lamb_cbl sensitivity for {variant.variant_id}")
    for name, row in variant.restore_rows.items():
        text = restore_or_insert_row(text, name, row)
        text = set_assignment(text, name, variant.start_overrides[name], f"D75 active-row start for {variant.variant_id}")
    text = patch_estimation(text, variant)
    text = (
        "// D75 fixed-low lamb_cbl finite-family sensitivity.\n"
        "// Node card: node_cards/d75_node_002_fixed_low_lamb_cbl_sensitivity.md\n"
        f"// variant_id = {variant.variant_id}\n"
        f"// purpose = {variant.purpose}\n"
        "// Bounded mode/covariance diagnostic only; no posterior/convergence/final-truth claim.\n"
        + text
    )
    mod_path = LOCAL / f"{variant.variant_id}.mod"
    mod_path.write_text(text, encoding="utf-8")
    active_order = active_order_from_mod(text)
    start_mode = LOCAL / f"{variant.variant_id}_start_mode.mat"
    start_manifest = write_start_mode(variant, active_order, start_mode)
    manifest = {
        "variant": variant.variant_id,
        "purpose": variant.purpose,
        "source_mod": str(variant.source_mod.relative_to(ROOT)),
        "source_data": str(variant.source_data.relative_to(ROOT)),
        "source_mode": str(variant.source_mode.relative_to(ROOT)),
        "variant_mod": str(mod_path.relative_to(ROOT)),
        "variant_data": str((LOCAL / variant.data_name).relative_to(ROOT)),
        "variant_start_mode": str(start_mode.relative_to(ROOT)),
        "fixed_assignments": variant.fixed_assignments,
        "restore_rows": variant.restore_rows,
        "start_manifest": start_manifest,
        "hashes": {
            "source_mod_sha256": sha256(variant.source_mod),
            "source_data_sha256": sha256(variant.source_data),
            "source_mode_sha256": sha256(variant.source_mode),
            "variant_mod_sha256": sha256(mod_path),
            "variant_data_sha256": sha256(LOCAL / variant.data_name),
            "variant_start_mode_sha256": sha256(start_mode),
        },
    }
    (RUN / f"{variant.variant_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def run_variant(variant: Variant) -> dict[str, Any]:
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", f"{variant.variant_id}.mod", "onlyjson", "json=parse", "notime"],
        f"{variant.variant_id}_parser",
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
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{variant.variant_id}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {variant.variant_id}.mod noclearall nograph nointeractive"
                ),
            ],
            f"{variant.variant_id}_dynare",
            1800,
            LOCAL,
        )
    mode_path = LOCAL / variant.variant_id / "Output" / f"{variant.variant_id}_mode.mat"
    inspection = inspect_mode(mode_path)
    (RUN / f"{variant.variant_id}_mode_inspection.json").write_text(json.dumps(inspection, indent=2) + "\n", encoding="utf-8")
    if isinstance(inspection.get("hessian_nonfinite_rowcol"), list):
        write_tsv(
            RUN / f"{variant.variant_id}_hessian_rowcol.tsv",
            inspection["hessian_nonfinite_rowcol"],
            ["parameter", "row_nonfinite", "col_nonfinite", "combined"],
        )
    summary = {
        "variant": variant.variant_id,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "mode_file_present": inspection.get("mode_file_present"),
        "passes_finite_pd_covariance_gate": inspection.get("passes_finite_pd_covariance_gate"),
        "parameter_count": inspection.get("parameter_count"),
        "fval": inspection.get("fval"),
        "hh_finite": inspection.get("hh_finite"),
        "hh_cholesky": inspection.get("hh_cholesky"),
        "key_values": {
            key: inspection.get("xparam1_by_name", {}).get(key)
            for key in ["phi_y", "LEV", "pac", "theta"]
            if isinstance(inspection.get("xparam1_by_name"), dict)
        },
        "hh_nonfinite_parameter_names": inspection.get("hh_nonfinite_parameter_names"),
    }
    (RUN / f"{variant.variant_id}_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    results: dict[str, dict[str, Any]] = {}
    summaries: list[dict[str, Any]] = []
    for variant in VARIANTS:
        if variant.conditional_on:
            blockers = [
                dep
                for dep in variant.conditional_on
                if not results.get(dep, {}).get("passes_finite_pd_covariance_gate")
            ]
            if blockers:
                summary = {
                    "variant": variant.variant_id,
                    "parser_returncode": "SKIPPED",
                    "parser_seconds": "SKIPPED",
                    "dynare_returncode": "SKIPPED",
                    "dynare_seconds": "SKIPPED",
                    "mode_file_present": False,
                    "passes_finite_pd_covariance_gate": False,
                    "parameter_count": None,
                    "fval": None,
                    "hh_finite": None,
                    "hh_cholesky": None,
                    "key_values": {},
                    "hh_nonfinite_parameter_names": f"SKIPPED_BECAUSE_DEPENDENCIES_BLOCKED:{blockers}",
                }
                (RUN / f"{variant.variant_id}_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
                results[variant.variant_id] = summary
                summaries.append(summary)
                continue
        build_variant(variant)
        summary = run_variant(variant)
        results[variant.variant_id] = summary
        summaries.append(summary)

    fields = [
        "variant",
        "parser_returncode",
        "parser_seconds",
        "dynare_returncode",
        "dynare_seconds",
        "mode_file_present",
        "passes_finite_pd_covariance_gate",
        "parameter_count",
        "fval",
        "hh_finite",
        "hh_cholesky",
        "key_values",
        "hh_nonfinite_parameter_names",
    ]
    write_tsv(RUN / "d75_fixed_low_lamb_cbl_sensitivity_summary.tsv", summaries, fields)
    (RUN / "d75_fixed_low_lamb_cbl_sensitivity_summary.json").write_text(
        json.dumps(summaries, indent=2) + "\n", encoding="utf-8"
    )
    with (PKG / "progress_ledger.md").open("a", encoding="utf-8") as handle:
        handle.write(
            "| 2026-06-23 runtime | Ran D75 fixed-low lamb_cbl sensitivity ladder. | "
            "`run/d75_fixed_low_lamb_cbl_sensitivity_summary.*` | complete |\n"
        )
    print(json.dumps(summaries, indent=2))


if __name__ == "__main__":
    main()
