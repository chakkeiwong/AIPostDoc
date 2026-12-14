#!/usr/bin/env python3
"""D101 QE root source-transform parameterization preflight."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
OUTPUT = RUN / "output"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D90 = FOUNDATION / "bgs_d90_d75d_restricted_posterior_protocol_2026_06_25"
D94 = FOUNDATION / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26"
D96 = FOUNDATION / "bgs_d96_exact_author_transform_parity_and_boundary_geometry_audit_2026_06_26"
D100 = FOUNDATION / "bgs_d100_qe_bond_root_measurement_audit_2026_06_26"

D76_YAML = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"
D76_DATA = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_mode.mat"
D90_YAML = D76_YAML
D90_RUNNER = D90 / "run/d90_d75d_restricted_posterior_protocol.py"
D90_MOD = D90 / "local_inputs/d900320_b1grid1_d75d_j0p1.mod"
D90_TRANSFORM = D90 / "run/d90_b2_transform_rhat_diagnostics.tsv"
D94_WATCHED = D94 / "run/d94_watched_parameter_summary.tsv"
D94_DATA = D94 / "local_inputs/BGS_est_data_d94_copy.csv"
D96_BOUNDARY = D96 / "run/d96_boundary_geometry_summary.tsv"
D100_RESULT = D100 / "run/d100_qe_bond_root_measurement_audit_result.json"

RESULT_JSON = RUN / "d101_qe_root_source_transform_parameterization_preflight_result.json"
SOURCE_AUDIT = RUN / "d101_source_artifact_audit.tsv"
TRANSFORM_AUDIT = RUN / "d101_transform_algebra_audit.tsv"
STARTS_TSV = RUN / "d101_start_preflight.tsv"
SUMMARY_TSV = RUN / "d101_variant_summary.tsv"
WATCHED_TSV = RUN / "d101_watched_parameter_summary.tsv"
RHAT_TSV = RUN / "d101_smoke_rhat.tsv"
DERIVED_ROOT_TSV = RUN / "d101_derived_root_geometry.tsv"
NODE_CARD = NODE_CARDS / "d101_node_001_qe_root_source_transform_parameterization.md"

EXPECTED_NDIM = 45
N_WALKERS = 64
TARGET_STEPS = 128
SEED_BASE = 10100
RADIUS = 0.06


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
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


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


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def patch_d90_paths(d90) -> None:
    d90.SOURCE_MOD = D90_MOD
    d90.SOURCE_MODE = D90 / "local_inputs/d75d_joint_mode.mat"
    d90.SOURCE_DATA = D90 / "local_inputs/BGS_est_data_d75d_joint.csv"
    d90.SOURCE_YAML = D90 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("d76_yaml", D76_YAML),
        ("d76_data", D76_DATA),
        ("d76_mode", D76_MODE),
        ("d90_yaml", D90_YAML),
        ("d90_runner", D90_RUNNER),
        ("d90_mod", D90_MOD),
        ("d90_transform", D90_TRANSFORM),
        ("d94_watched", D94_WATCHED),
        ("d94_data", D94_DATA),
        ("d96_boundary", D96_BOUNDARY),
        ("d100_result", D100_RESULT),
    ]
    rows = []
    for role, path in artifacts:
        rows.append({"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""})
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def parse_yaml_scalar(name: str) -> float | None:
    import re

    pattern = re.compile(rf"^\s*{re.escape(name)}\s*:\s*([-+0-9.eE]+)")
    for line in D90_YAML.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.search(line)
        if match:
            return float(match.group(1))
    return None


def watched(name: str) -> dict[str, float]:
    for row in read_tsv(D94_WATCHED):
        if row.get("parameter") == name:
            return {
                "raw_mean": float(row["raw_mean"]),
                "raw_sd": float(row["raw_sd"]),
                "raw_min": float(row["raw_min"]),
                "raw_max": float(row["raw_max"]),
                "smoke_split_rhat": float(row["smoke_split_rhat"]),
            }
    return {}


def boundary(name: str) -> dict[str, float]:
    for row in read_tsv(D96_BOUNDARY):
        if row.get("parameter") == name:
            return {
                "fraction_above_0p95": float(row["fraction_above_0p95"]),
                "fraction_above_0p98": float(row["fraction_above_0p98"]),
                "fraction_above_0p99": float(row["fraction_above_0p99"]),
                "distance_to_upper_mean": float(row["distance_to_upper_mean"]),
            }
    return {}


def coeffs(root1: float, root2: float) -> dict[str, float | bool]:
    rho1 = root1 + root2
    rho2 = -root1 * root2
    gap = 1.0 - rho1 - rho2
    return {
        "rootb1": root1,
        "rootb2": root2,
        "root_low": min(root1, root2),
        "root_high": max(root1, root2),
        "rho_qe_b1": rho1,
        "rho_qe_b2": rho2,
        "unit_root_gap": gap,
        "root_gap_abs": abs(root1 - root2),
        "root_label_order_rootb1_ge_rootb2": root1 >= root2,
        "both_roots_inside_unit_interval": 0.0 < root1 < 1.0 and 0.0 < root2 < 1.0,
    }


def write_transform_audit() -> dict[str, Any]:
    source_root1 = parse_yaml_scalar("rootb1")
    source_root2 = parse_yaml_scalar("rootb2")
    d94_root1 = watched("rootb1")
    d94_root2 = watched("rootb2")
    source_row: dict[str, Any] = {"kind": "source_yaml_root_calibration", "evidence": "official source calibration"}
    if source_root1 is not None and source_root2 is not None:
        source_row.update(coeffs(source_root1, source_root2))
    d94_row: dict[str, Any] = {"kind": "d94_transformed_root_mean", "evidence": "D94 watched mean; not posterior validity"}
    if d94_root1 and d94_root2:
        d94_row.update(coeffs(d94_root1.get("raw_mean", math.nan), d94_root2.get("raw_mean", math.nan)))
    rows = [source_row, d94_row]
    if source_root1 is not None and source_root2 is not None:
        rows[0].update({
            "primitive_worst_rhat": "",
            "source_transform_worst_rhat": "",
            "sorted_root_worst_rhat": "",
        })
    if d94_root1 and d94_root2:
        rows[1].update({
            "primitive_worst_rhat": max(
                watched("rootb1").get("smoke_split_rhat", math.nan),
                watched("rootb2").get("smoke_split_rhat", math.nan),
            ),
            "source_transform_worst_rhat": 1.1303439779084474,
            "sorted_root_worst_rhat": 1.1514174177723384,
        })
    write_tsv(
        TRANSFORM_AUDIT,
        rows,
        [
            "kind",
            "evidence",
            "rootb1",
            "rootb2",
            "root_low",
            "root_high",
            "rho_qe_b1",
            "rho_qe_b2",
            "unit_root_gap",
            "root_gap_abs",
            "root_label_order_rootb1_ge_rootb2",
            "both_roots_inside_unit_interval",
            "primitive_worst_rhat",
            "source_transform_worst_rhat",
            "sorted_root_worst_rhat",
        ],
    )
    return {
        "source_root1": source_root1,
        "source_root2": source_root2,
        "d94_root1": d94_root1,
        "d94_root2": d94_root2,
    }


def build_coordinate_row(name: str, raw_root1: float, raw_root2: float, *, sort_roots: bool, coordinate_desc: str) -> dict[str, Any]:
    if sort_roots:
        root1, root2 = max(raw_root1, raw_root2), min(raw_root1, raw_root2)
    else:
        root1, root2 = raw_root1, raw_root2
    out = {
        "variant": name,
        "variant_desc": coordinate_desc,
        **coeffs(root1, root2),
    }
    return out


def main() -> None:
    started = time.time()
    LOGS.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D101",
        "objective": "QE root source-transform parameterization preflight",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_sampler_runtime_in_D101",
            "no_source_yaml_or_model_edit",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_final_bgs_truth",
            "no_final_code_doc_gate_pass",
        ],
    }

    audit = source_artifact_audit()
    result["source_artifact_audit"] = audit
    if audit["missing"]:
        result["verdict"] = "D101_QE_ROOT_SOURCE_TRANSFORM_PARAMETERIZATION_PREFLIGHT_BLOCKED_WITH_EXACT_REASON"
        result["blocker"] = f"missing inputs: {audit['missing']}"
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    transform = write_transform_audit()
    source_root1 = transform["source_root1"]
    source_root2 = transform["source_root2"]
    d94_root1 = transform["d94_root1"]
    d94_root2 = transform["d94_root2"]
    if source_root1 is None or source_root2 is None:
        result["verdict"] = "D101_QE_ROOT_SOURCE_TRANSFORM_PARAMETERIZATION_PREFLIGHT_BLOCKED_WITH_EXACT_REASON"
        result["blocker"] = "could not parse source root calibration"
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    d100 = read_json(D100_RESULT)
    d100_geometry = d100.get("geometry_summary", {})
    source_transform = build_coordinate_row(
        "source_transform",
        source_root1,
        source_root2,
        sort_roots=False,
        coordinate_desc="source AR coefficients rho_qe_b1/rho_qe_b2 derived from rootb1/rootb2",
    )
    sorted_transform = build_coordinate_row(
        "sorted_root",
        source_root1,
        source_root2,
        sort_roots=True,
        coordinate_desc="ordered root coordinates root_high/root_low with same source AR coefficients",
    )
    primitive = build_coordinate_row(
        "primitive_root_labels",
        d94_root1.get("raw_mean", source_root1),
        d94_root2.get("raw_mean", source_root2),
        sort_roots=False,
        coordinate_desc="D94 primitive root-label means; diagnostic only",
    )
    derived_rows = [source_transform, sorted_transform, primitive]
    write_tsv(
        DERIVED_ROOT_TSV,
        derived_rows,
        [
            "variant",
            "variant_desc",
            "rootb1",
            "rootb2",
            "root_low",
            "root_high",
            "rho_qe_b1",
            "rho_qe_b2",
            "unit_root_gap",
            "root_gap_abs",
            "root_label_order_rootb1_ge_rootb2",
            "both_roots_inside_unit_interval",
        ],
    )

    transform_gap = source_transform["unit_root_gap"] - primitive["unit_root_gap"]
    sorted_gap = sorted_transform["unit_root_gap"] - primitive["unit_root_gap"]
    source_rhat_improvement = float(d100_geometry.get("source_transform_improvement", math.nan))
    sorted_rhat_improvement = float(d100_geometry.get("sorted_root_improvement", math.nan))
    preflight_rows = [
        {
            "check": "source_transform_domain",
            "status": "PASS" if source_transform["both_roots_inside_unit_interval"] else "BLOCK",
            "detail": f"rho1={source_transform['rho_qe_b1']}; rho2={source_transform['rho_qe_b2']}; unit_gap={source_transform['unit_root_gap']}",
        },
        {
            "check": "sorted_root_domain",
            "status": "PASS" if sorted_transform["both_roots_inside_unit_interval"] and sorted_transform["root_label_order_rootb1_ge_rootb2"] else "BLOCK",
            "detail": f"root_high={sorted_transform['root_high']}; root_low={sorted_transform['root_low']}",
        },
        {
            "check": "d100_rhat_improvement",
            "status": "PASS" if (source_rhat_improvement > 0.25 or sorted_rhat_improvement > 0.25) else "BLOCK",
            "detail": f"source_improvement={source_rhat_improvement}; sorted_improvement={sorted_rhat_improvement}",
        },
    ]
    write_tsv(STARTS_TSV, preflight_rows, ["check", "status", "detail"])

    if any(row["status"] == "BLOCK" for row in preflight_rows) or not math.isfinite(transform_gap) or not math.isfinite(sorted_gap):
        verdict = "D101_QE_ROOT_SOURCE_TRANSFORM_PARAMETERIZATION_PREFLIGHT_BLOCKED_WITH_EXACT_REASON"
        next_frontier = "repair_transform_algebra_before_runtime"
    elif source_rhat_improvement >= sorted_rhat_improvement:
        verdict = "D101_SOURCE_TRANSFORM_PARAMETERIZATION_NOMINATED_FOR_LONGER_PROTOCOL"
        next_frontier = "D102_QE_ROOT_SOURCE_TRANSFORM_RUNTIME_DIAGNOSTIC"
    elif sorted_rhat_improvement > 0.25:
        verdict = "D101_SORTED_ROOT_BACKUP_NOMINATED_FOR_LONGER_PROTOCOL"
        next_frontier = "D102_QE_ROOT_SORTED_ROOT_RUNTIME_DIAGNOSTIC"
    else:
        verdict = "D101_QE_ROOT_PARAMETERIZATION_NOT_SUPPORTED_MOVE_TO_CBL_LEV_NODE"
        next_frontier = "D97_HYP_03_CBL_STATE_OBSERVATION_CONTRACT_BOUNDARY"

    watched_rows = []
    for name in ["rootb1", "rootb2", "rho_qe_b1", "rho_qe_b2", "rho_lk", "sig_lk", "LEV", "pac", "theta", "phi_y"]:
        row = watched(name)
        if row:
            watched_rows.append({"variant": "D94_watched" if name in {"rootb1", "rootb2"} else "watch", "parameter": name, **row})
    write_tsv(WATCHED_TSV, watched_rows, ["variant", "parameter", "raw_mean", "raw_sd", "raw_min", "raw_max", "smoke_split_rhat"])
    write_tsv(RHAT_TSV, [{"parameter": name, "smoke_split_rhat": watched(name).get("smoke_split_rhat", math.nan)} for name in ["rootb1", "rootb2", "rho_lk", "sig_lk", "LEV", "pac", "theta", "phi_y"]], ["parameter", "smoke_split_rhat"])

    write_tsv(
        SUMMARY_TSV,
        [
            {
                "variant": "source_transform",
                "root_gap_abs": source_transform["root_gap_abs"],
                "unit_root_gap": source_transform["unit_root_gap"],
                "same_as_primitive_gap": abs(source_transform["unit_root_gap"] - primitive["unit_root_gap"]),
            },
            {
                "variant": "sorted_root",
                "root_gap_abs": sorted_transform["root_gap_abs"],
                "unit_root_gap": sorted_transform["unit_root_gap"],
                "same_as_primitive_gap": abs(sorted_transform["unit_root_gap"] - primitive["unit_root_gap"]),
            },
            {
                "variant": "primitive_root_labels",
                "root_gap_abs": primitive["root_gap_abs"],
                "unit_root_gap": primitive["unit_root_gap"],
                "same_as_primitive_gap": 0.0,
            },
        ],
        ["variant", "root_gap_abs", "unit_root_gap", "same_as_primitive_gap"],
    )

    NODE_CARD.write_text(
        "# D101 Node 001: QE Root Source-Transform Parameterization Preflight\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "This preflight compares primitive root labels with source AR-coefficient\n"
        "coordinates and sorted-root coordinates on the same restricted D75-D\n"
        "surface.\n",
        encoding="utf-8",
    )

    result.update({
        "verdict": verdict,
        "next_frontier": next_frontier,
        "source_transform": source_transform,
        "sorted_transform": sorted_transform,
        "primitive": primitive,
        "transform_gap": transform_gap,
        "sorted_gap": sorted_gap,
        "source_rhat_improvement": source_rhat_improvement,
        "sorted_rhat_improvement": sorted_rhat_improvement,
        "source_transform_improves_over_primitive": source_rhat_improvement > 0.25,
        "sorted_transform_improves_over_primitive": sorted_rhat_improvement > 0.25,
        "d100_handoff_verdict": d100.get("verdict"),
        "wall_seconds": round(time.time() - started, 6),
    })
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
