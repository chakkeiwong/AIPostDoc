#!/usr/bin/env python3
"""Audit posterior mass outside the Dynare bridge prior-support bounds.

D139A bridges pydsge and Dynare at the raw/mode point, but the posterior
backend-best point fails Dynare before likelihood evaluation because `phi_y` is
outside Dynare's declared prior bounds. This script quantifies whether that is
an isolated point or a material support mismatch over the D136 B16 chains.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D136 = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28"
D139A = FOUNDATION / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"

D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D139A_MOD = D139A / "local_inputs/d139a_m.mod"
D139A_POINT_TABLE = D139A / "run/parameter_point_table.tsv"
D139A_OBJECTIVE = D139A / "run/objective_accounting.tsv"

SUPPORT_TSV = RUN / "d143_dynare_support_mismatch_audit.tsv"
RESULT_JSON = RUN / "d143_dynare_support_mismatch_audit_result.json"

EXPECTED_NDIM = 45
SEED_BACKENDS = {
    13221: (
        D132 / "run/output/d132_b16_tau_ext1_64w12288_4p_seed13221_64w12288_4p.h5",
        D136 / "run/output/d136_b16_strong_tau_seed13221_append4096_4p.h5",
    ),
    13222: (
        D132 / "run/output/d132_b16_tau_ext2_64w12288_4p_seed13222_64w12288_4p.h5",
        D136 / "run/output/d136_b16_strong_tau_seed13222_append4096_4p.h5",
    ),
}


SHOCK_NAME_MAP = {
    "e_z": "sig_z",
    "e_u": "sig_u",
    "e_g": "sig_g",
    "e_i": "sig_i",
    "e_r": "sig_r",
    "e_p": "sig_p",
    "e_w": "sig_w",
    "e_lk": "sig_lk",
    "e_qe_b": "sig_qe_b",
    "e_qe_k": "sig_qe_k",
    "e_cbl": "sig_cbl",
}


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def active_hdf_steps(path: Path) -> int:
    with h5py.File(path, "r") as handle:
        return int(handle["mcmc"].attrs["iteration"])


def read_chain(path: Path) -> np.ndarray:
    steps = active_hdf_steps(path)
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:steps], dtype=float)
    if chain.ndim != 3 or chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"unexpected backend chain shape for {path}: {chain.shape}")
    return chain


def parse_dynare_bounds(mod_path: Path) -> dict[str, dict[str, Any]]:
    text = mod_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"estimated_params\s*;(.*?)end\s*;", text, re.S)
    if not match:
        raise RuntimeError(f"estimated_params block not found in {mod_path}")
    bounds: dict[str, dict[str, Any]] = {}
    for raw_line in match.group(1).splitlines():
        line = raw_line.split("//", 1)[0].strip().rstrip(";")
        if not line:
            continue
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 7:
            continue
        name = parts[0]
        if name.startswith("stderr "):
            name = SHOCK_NAME_MAP.get(name.split(None, 1)[1], name.split(None, 1)[1])
        try:
            lower = float(parts[2])
            upper = float(parts[3])
        except ValueError:
            continue
        bounds[name] = {
            "lower": lower,
            "upper": upper,
            "dynare_initial": parts[1],
            "pdf": parts[4],
            "p1": parts[5],
            "p2": parts[6],
        }
    return bounds


def read_point_table(path: Path) -> dict[str, dict[str, float]]:
    points: dict[str, dict[str, float]] = {}
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            try:
                value = float(row["value"])
            except Exception:
                continue
            points.setdefault(row["point"], {})[row["parameter"]] = value
    return points


def read_objective_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D143",
        "objective": "Dynare prior-support mismatch audit for B16 posterior bridge",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "env_threads": {
            "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS", "NA"),
            "OPENBLAS_NUM_THREADS": os.environ.get("OPENBLAS_NUM_THREADS", "NA"),
            "MKL_NUM_THREADS": os.environ.get("MKL_NUM_THREADS", "NA"),
            "NUMEXPR_NUM_THREADS": os.environ.get("NUMEXPR_NUM_THREADS", "NA"),
        },
        "non_claims": [
            "no_new_dynare_runtime",
            "no_source_yaml_data_model_edit",
            "no_publication_grade_dynare_bridge",
            "no_active_lamb_cbl_repair",
            "no_unique_bgs_truth",
        ],
    }
    try:
        missing = [
            rel(path)
            for path in [D132_RUNNER, D139A_MOD, D139A_POINT_TABLE, D139A_OBJECTIVE]
            if not path.exists()
        ]
        for old_backend, new_backend in SEED_BACKENDS.values():
            for path in [old_backend, new_backend]:
                if not path.exists():
                    missing.append(rel(path))
        if missing:
            result["verdict"] = "D143_DYNARE_SUPPORT_AUDIT_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        d132 = load_module(D132_RUNNER, "d143_support_d132")
        d91 = d132.load_module(d132.D91_RUNNER, "d143_support_d91")
        d110 = d132.load_module(d132.D110_RUNNER, "d143_support_d110")
        wrapper, names, _loaded, _raw_mode = d132.setup_wrapper(d91, d110)
        if len(names) != EXPECTED_NDIM:
            raise RuntimeError(f"expected {EXPECTED_NDIM} names, got {len(names)}")
        bounds = parse_dynare_bounds(D139A_MOD)
        point_table = read_point_table(D139A_POINT_TABLE)
        objective_rows = read_objective_rows(D139A_OBJECTIVE)

        coord_chains = []
        for old_backend, new_backend in SEED_BACKENDS.values():
            coord_chains.append(read_chain(old_backend))
            coord_chains.append(read_chain(new_backend))
        coord_chain = np.concatenate(coord_chains, axis=0)
        raw_chain, _coord_series = wrapper.raw_chain_from_coord_chain(coord_chain)
        flat = raw_chain.reshape((-1, EXPECTED_NDIM))

        rows: list[dict[str, Any]] = []
        for idx, name in enumerate(names):
            values = flat[:, idx]
            bound = bounds.get(name)
            if bound is None:
                rows.append(
                    {
                        "parameter": name,
                        "in_dynare_estimated_params": False,
                        "lower": "",
                        "upper": "",
                        "posterior_mass_below_lower": "",
                        "posterior_mass_above_upper": "",
                        "posterior_mass_outside": "",
                        "q01": float(np.nanquantile(values, 0.01)),
                        "q05": float(np.nanquantile(values, 0.05)),
                        "q50": float(np.nanquantile(values, 0.50)),
                        "q95": float(np.nanquantile(values, 0.95)),
                        "q99": float(np.nanquantile(values, 0.99)),
                        "mode_point_value": point_table.get("b16_dynare_mode", {}).get(name, math.nan),
                        "backend_best_value": point_table.get("b16_backend_best_raw", {}).get(name, math.nan),
                        "backend_best_inside_dynare_bounds": "",
                        "status": "NOT_ESTIMATED_IN_DYNARE_BRIDGE",
                    }
                )
                continue
            lower = float(bound["lower"])
            upper = float(bound["upper"])
            below = float(np.nanmean(values < lower))
            above = float(np.nanmean(values > upper))
            outside = below + above
            best_value = point_table.get("b16_backend_best_raw", {}).get(name, math.nan)
            best_inside = bool(math.isfinite(best_value) and lower <= best_value <= upper)
            status = "OK"
            if outside > 0.10:
                status = "MATERIAL_POSTERIOR_MASS_OUTSIDE_DYNARE_BOUNDS"
            elif outside > 0.01:
                status = "NONTRIVIAL_POSTERIOR_MASS_OUTSIDE_DYNARE_BOUNDS"
            elif not best_inside:
                status = "BACKEND_BEST_OUTSIDE_DYNARE_BOUNDS"
            rows.append(
                {
                    "parameter": name,
                    "in_dynare_estimated_params": True,
                    "lower": lower,
                    "upper": upper,
                    "posterior_mass_below_lower": below,
                    "posterior_mass_above_upper": above,
                    "posterior_mass_outside": outside,
                    "q01": float(np.nanquantile(values, 0.01)),
                    "q05": float(np.nanquantile(values, 0.05)),
                    "q50": float(np.nanquantile(values, 0.50)),
                    "q95": float(np.nanquantile(values, 0.95)),
                    "q99": float(np.nanquantile(values, 0.99)),
                    "mode_point_value": point_table.get("b16_dynare_mode", {}).get(name, math.nan),
                    "backend_best_value": best_value,
                    "backend_best_inside_dynare_bounds": best_inside,
                    "status": status,
                }
            )
        rows = sorted(rows, key=lambda row: float(row["posterior_mass_outside"] or 0), reverse=True)
        write_tsv(
            SUPPORT_TSV,
            rows,
            [
                "parameter",
                "in_dynare_estimated_params",
                "lower",
                "upper",
                "posterior_mass_below_lower",
                "posterior_mass_above_upper",
                "posterior_mass_outside",
                "q01",
                "q05",
                "q50",
                "q95",
                "q99",
                "mode_point_value",
                "backend_best_value",
                "backend_best_inside_dynare_bounds",
                "status",
            ],
        )
        material = [row for row in rows if row["status"] == "MATERIAL_POSTERIOR_MASS_OUTSIDE_DYNARE_BOUNDS"]
        nontrivial = [row for row in rows if row["status"] == "NONTRIVIAL_POSTERIOR_MASS_OUTSIDE_DYNARE_BOUNDS"]
        backend_best_outside = [
            row
            for row in rows
            if row["in_dynare_estimated_params"] and row["backend_best_inside_dynare_bounds"] is False
        ]
        result.update(
            {
                "support_tsv": rel(SUPPORT_TSV),
                "objective_rows": objective_rows,
                "total_draws": int(flat.shape[0]),
                "estimated_params_in_dynare_bridge": len(bounds),
                "material_support_mismatch_parameters": material,
                "nontrivial_support_mismatch_parameters": nontrivial,
                "backend_best_outside_bound_parameters": backend_best_outside,
            }
        )
        if material or backend_best_outside:
            result["verdict"] = "D143_DYNARE_BRIDGE_BROADER_POSTERIOR_BLOCKED_BY_SUPPORT_MISMATCH"
            result["interpretation"] = (
                "The D139A bridge is valid at the Dynare-compatible raw/mode point, "
                "but a broader posterior bridge is blocked unless the pydsge and "
                "Dynare prior-support conventions are reconciled or points are "
                "conditioned on Dynare-admissible support."
            )
        else:
            result["verdict"] = "D143_DYNARE_BRIDGE_SUPPORT_AUDIT_PASS"
            result["interpretation"] = (
                "No material posterior support mismatch was found; a broader "
                "same-surface bridge could proceed with bounded Dynare point checks."
            )
        return 0
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
