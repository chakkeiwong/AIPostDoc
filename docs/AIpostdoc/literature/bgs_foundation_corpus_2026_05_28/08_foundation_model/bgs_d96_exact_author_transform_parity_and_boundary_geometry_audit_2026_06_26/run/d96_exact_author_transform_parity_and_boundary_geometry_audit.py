#!/usr/bin/env python3
"""D96 exact author-transform parity and boundary geometry audit."""

from __future__ import annotations

import csv
import importlib
import importlib.util
import inspect
import json
import math
import os
import pkgutil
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
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D93 = FOUNDATION / "bgs_d93_mode_centered_transformed_dime_diagnostic_2026_06_26"
D94 = FOUNDATION / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26"
D95 = FOUNDATION / "bgs_d95_financial_root_source_model_geometry_audit_2026_06_26"

D93_RUNNER = D93 / "run/d93_mode_centered_transformed_dime_diagnostic.py"
D94_YAML = D94 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
D94_DATA = D94 / "local_inputs/BGS_est_data_d94_copy.csv"
D94_MODE = D94 / "local_inputs/d94_d75d_mode.mat"
D94_HDF = D94 / "run/output/d94_medium_radius_jacobian_128w256.h5"
D95_OFFENDERS = D95 / "run/d95_offender_source_model_map.tsv"
AUTHOR_SCRIPT = SRC / "projectlib_bgs_estimation_script_raw.py"

RESULT_JSON = RUN / "d96_exact_author_transform_parity_and_boundary_geometry_audit_result.json"
PACKAGE_API_TSV = RUN / "d96_installed_package_api_probe.tsv"
SOURCE_SEARCH_TSV = RUN / "d96_installed_source_transform_search.tsv"
MODEL_OBJECT_TSV = RUN / "d96_model_object_transform_probe.tsv"
ARTIFACT_SEARCH_TSV = RUN / "d96_local_artifact_transform_search.tsv"
BOUNDARY_TSV = RUN / "d96_boundary_geometry_summary.tsv"
RECOMMENDATION_TSV = RUN / "d96_next_frontier_recommendation.tsv"
NODE_CARD = NODE_CARDS / "d96_node_001_exact_author_transform_parity_and_boundary_geometry_audit.md"

BOUNDARY_PARAMS = ["rho_p", "rho_lk", "rootb1"]
SEARCH_TERMS = ["bptrans", "use_prior_transform", "prior_transform", "prep_estim", "prior_sampler"]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def load_d93_module():
    spec = importlib.util.spec_from_file_location("d93_runner_for_d96", D93_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D93 runner from {D93_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d93_runner_for_d96"] = module
    spec.loader.exec_module(module)
    return module


def package_api_probe() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    package_info: dict[str, Any] = {}
    for package_name in ["pydsge", "emcwrap", "grgrlib"]:
        try:
            module = importlib.import_module(package_name)
            package_path = Path(getattr(module, "__file__", ""))
            package_info[package_name] = {
                "file": str(package_path),
                "version": getattr(module, "__version__", ""),
            }
            rows.append({
                "object": package_name,
                "probe": "import",
                "status": "OK",
                "detail": str(package_path),
            })
        except Exception as exc:  # noqa: BLE001
            package_info[package_name] = {"error": f"{type(exc).__name__}:{exc}"}
            rows.append({"object": package_name, "probe": "import", "status": "ERROR", "detail": str(exc)})
    try:
        from pydsge import DSGE

        for attr in ["read", "prep_estim", "prior_sampler", "bptrans", "mcmc", "get_par", "extract", "load_data"]:
            rows.append({
                "object": "pydsge.DSGE_class",
                "probe": attr,
                "status": str(hasattr(DSGE, attr)),
                "detail": "class attribute",
            })
    except Exception as exc:  # noqa: BLE001
        rows.append({"object": "pydsge.DSGE_class", "probe": "class_import", "status": "ERROR", "detail": str(exc)})
    return rows, package_info


def source_search(package_info: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    search_roots: list[Path] = []
    for info in package_info.values():
        file_value = info.get("file") if isinstance(info, dict) else None
        if file_value:
            path = Path(file_value)
            if path.exists():
                search_roots.append(path.parent)
    for root in sorted(set(search_roots)):
        for path in root.rglob("*.py"):
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for term in SEARCH_TERMS:
                if term not in text:
                    continue
                for line_no, line in enumerate(text.splitlines(), start=1):
                    if term in line:
                        rows.append({
                            "package_root": str(root),
                            "file": str(path),
                            "line": line_no,
                            "term": term,
                            "text": line.strip()[:240],
                        })
                        break
    return rows


def model_object_probe() -> tuple[list[dict[str, Any]], Any, Any, list[str], np.ndarray, dict[str, Any]]:
    d93 = load_d93_module()
    d92 = d93.load_d92_module()
    d91 = d92.load_d91_module()
    d91.LOCAL_YAML = D94_YAML
    d91.LOCAL_DATA = D94_DATA
    d91.LOCAL_MODE = D94_MODE
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from pydsge import DSGE
    from emcwrap.tools import get_prior as get_emc_prior

    mod, loaded = d91.setup_model(DSGE)
    prior_names = d91.prior_names(mod)
    vector, _rows = d92.mode_vector(d91, mod, prior_names)
    _frozen, _log_prior, bptrans, _initv, _bounds = get_emc_prior(mod.prior, verbose=False)
    rows: list[dict[str, Any]] = []
    for attr in ["bptrans", "prep_estim", "prior_sampler", "mcmc", "get_par", "filter", "prior", "ndim"]:
        value = getattr(mod, attr, None)
        rows.append({
            "object": "setup_model_instance",
            "attribute": attr,
            "present": hasattr(mod, attr),
            "callable": callable(value),
            "type": type(value).__name__ if value is not None else "",
            "detail": str(value)[:160] if attr in {"ndim"} else "",
        })
    try:
        rows.append({
            "object": "emcwrap.tools.get_prior",
            "attribute": "bptrans_return",
            "present": True,
            "callable": callable(bptrans),
            "type": type(bptrans).__name__,
            "detail": inspect.getsource(bptrans).splitlines()[0][:160] if inspect.isfunction(bptrans) else str(bptrans)[:160],
        })
    except Exception as exc:  # noqa: BLE001
        rows.append({
            "object": "emcwrap.tools.get_prior",
            "attribute": "bptrans_return",
            "present": True,
            "callable": callable(bptrans),
            "type": type(bptrans).__name__,
            "detail": f"source_unavailable:{type(exc).__name__}:{exc}",
        })
    meta = {
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
        "ndim": int(getattr(mod, "ndim")),
        "prior_count": len(prior_names),
    }
    return rows, mod, bptrans, prior_names, vector, meta


def local_artifact_search() -> list[dict[str, Any]]:
    roots = [
        SRC,
        FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26",
        FOUNDATION / "bgs_d92_reconstructed_prior_transform_author_dime_diagnostic_2026_06_26",
        D93,
        D94,
        D95,
    ]
    rows: list[dict[str, Any]] = []
    for root in roots:
        if not root.exists():
            continue
        for path in root.rglob("*"):
            if not path.is_file() or path.stat().st_size > 5_000_000:
                continue
            if path.suffix.lower() not in {".py", ".md", ".txt", ".tsv", ".json", ".yaml", ".yml", ".html"}:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for term in SEARCH_TERMS:
                if term not in text:
                    continue
                for line_no, line in enumerate(text.splitlines(), start=1):
                    if term in line:
                        rows.append({
                            "artifact": rel(path),
                            "line": line_no,
                            "term": term,
                            "text": line.strip()[:240],
                        })
                        break
    return rows


def boundary_geometry(bptrans, prior_names: list[str], raw_mode: np.ndarray) -> list[dict[str, Any]]:
    with h5py.File(D94_HDF, "r") as handle:
        z_chain = np.asarray(handle["mcmc/chain"])
    raw_chain = bptrans(z_chain, True)
    z_flat = z_chain.reshape(-1, z_chain.shape[-1])
    raw_flat = raw_chain.reshape(-1, raw_chain.shape[-1])
    z_mode = bptrans(raw_mode, False)
    rows: list[dict[str, Any]] = []
    offender_rows = {row["parameter"]: row for row in read_tsv(D95_OFFENDERS)}
    for parameter in BOUNDARY_PARAMS:
        idx = prior_names.index(parameter)
        raw = raw_flat[:, idx]
        z = z_flat[:, idx]
        raw_mean = float(np.mean(raw))
        raw_min = float(np.min(raw))
        raw_max = float(np.max(raw))
        dist_to_upper = 1.0 - raw
        rows.append({
            "parameter": parameter,
            "d95_rank": offender_rows.get(parameter, {}).get("rank", ""),
            "smoke_split_rhat": offender_rows.get(parameter, {}).get("smoke_split_rhat", ""),
            "raw_mode": float(raw_mode[idx]),
            "z_mode": float(z_mode[idx]),
            "raw_mean": raw_mean,
            "raw_min": raw_min,
            "raw_max": raw_max,
            "z_mean": float(np.mean(z)),
            "z_min": float(np.min(z)),
            "z_max": float(np.max(z)),
            "distance_to_upper_mean": float(np.mean(dist_to_upper)),
            "distance_to_upper_min": float(np.min(dist_to_upper)),
            "fraction_above_0p95": float(np.mean(raw > 0.95)),
            "fraction_above_0p98": float(np.mean(raw > 0.98)),
            "fraction_above_0p99": float(np.mean(raw > 0.99)),
            "z_sd": float(np.std(z)),
            "raw_sd": float(np.std(raw)),
        })
    return rows


def main() -> None:
    started = time.time()
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D96",
        "goal": "D96_EXACT_AUTHOR_TRANSFORM_PARITY_AND_BOUNDARY_GEOMETRY_AUDIT",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "non_claims": [
            "no_sampler_runtime",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_model_file_edit",
            "no_source_yaml_edit",
            "no_final_bgs_truth",
        ],
    }
    required = [D93_RUNNER, D94_YAML, D94_DATA, D94_MODE, D94_HDF, D95_OFFENDERS, AUTHOR_SCRIPT]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result["verdict"] = "D96_PARITY_BOUNDARY_AUDIT_BLOCKED_WITH_EXACT_REASON"
        result["missing_inputs"] = missing
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        return

    try:
        api_rows, package_info = package_api_probe()
        source_rows = source_search(package_info)
        object_rows, _mod, bptrans, prior_names, raw_mode, model_meta = model_object_probe()
        artifact_rows = local_artifact_search()
        boundary_rows = boundary_geometry(bptrans, prior_names, raw_mode)

        write_tsv(PACKAGE_API_TSV, api_rows, ["object", "probe", "status", "detail"])
        write_tsv(SOURCE_SEARCH_TSV, source_rows, ["package_root", "file", "line", "term", "text"])
        write_tsv(MODEL_OBJECT_TSV, object_rows, ["object", "attribute", "present", "callable", "type", "detail"])
        write_tsv(ARTIFACT_SEARCH_TSV, artifact_rows, ["artifact", "line", "term", "text"])
        write_tsv(
            BOUNDARY_TSV,
            boundary_rows,
            [
                "parameter",
                "d95_rank",
                "smoke_split_rhat",
                "raw_mode",
                "z_mode",
                "raw_mean",
                "raw_min",
                "raw_max",
                "z_mean",
                "z_min",
                "z_max",
                "distance_to_upper_mean",
                "distance_to_upper_min",
                "fraction_above_0p95",
                "fraction_above_0p98",
                "fraction_above_0p99",
                "z_sd",
                "raw_sd",
            ],
        )

        native_instance_bptrans = any(row["attribute"] == "bptrans" and row["present"] for row in object_rows)
        class_bptrans = any(row["object"] == "pydsge.DSGE_class" and row["probe"] == "bptrans" and row["status"] == "True" for row in api_rows)
        source_bptrans_hits = [row for row in source_rows if row["term"] == "bptrans"]
        artifact_bptrans_hits = [row for row in artifact_rows if row["term"] == "bptrans"]
        boundary_high = [
            row["parameter"]
            for row in boundary_rows
            if float(row["fraction_above_0p95"]) > 0.5 or float(row["distance_to_upper_mean"]) < 0.05
        ]
        if native_instance_bptrans or class_bptrans:
            verdict = "D96_EXACT_AUTHOR_TRANSFORM_FOUND_AND_NEXT_RUNTIME_NOMINATED"
            recommendation = "Native bptrans appears present; next runtime should exercise exact author path before more reconstructed-transform sampling."
        else:
            verdict = "D96_EXACT_AUTHOR_TRANSFORM_ABSENT_BOUNDARY_REPAIR_NOMINATED"
            recommendation = "Native bptrans remains absent on the D91-D94 model object; next work should target boundary/root parameterization and financial/QE measurement-contract repair before more sampler lengthening."

        recommendation_rows = [
            {
                "decision": "native_author_transform_parity",
                "status": "found" if native_instance_bptrans or class_bptrans else "not_found_on_live_model_object",
                "evidence": f"instance_bptrans={native_instance_bptrans}; class_bptrans={class_bptrans}; source_hits={len(source_bptrans_hits)}; artifact_hits={len(artifact_bptrans_hits)}",
                "next_action": "exercise native path" if native_instance_bptrans or class_bptrans else "do not claim exact author parity; continue with boundary/model repair",
            },
            {
                "decision": "near_upper_boundary_geometry",
                "status": "active",
                "evidence": "near-upper parameters: " + ", ".join(boundary_high),
                "next_action": "audit beta/root transformed parameterization and consider source-backed reparameterization/constraint handling before more MCMC",
            },
            {
                "decision": "financial_qe_measurement_contract",
                "status": "active_from_d95",
                "evidence": "D95 financial offenders: rho_lk, LEV, sig_lk, kap_tau, rootb1",
                "next_action": "D97 source/model measurement-contract audit for GZSpread, CB_Bonds_10Y, CBL, LEV, lamb_k, QE roots",
            },
        ]
        write_tsv(RECOMMENDATION_TSV, recommendation_rows, ["decision", "status", "evidence", "next_action"])

        result.update({
            "package_info": package_info,
            "model_meta": model_meta,
            "native_instance_bptrans": native_instance_bptrans,
            "class_bptrans": class_bptrans,
            "source_bptrans_hit_count": len(source_bptrans_hits),
            "artifact_bptrans_hit_count": len(artifact_bptrans_hits),
            "boundary_high_parameters": boundary_high,
            "boundary_rows": boundary_rows,
            "recommendation": recommendation,
            "verdict": verdict,
        })
        NODE_CARD.write_text(
            "# D96 Node 001: Exact Author Transform Parity And Boundary Geometry Audit\n\n"
            f"Verdict: `{verdict}`.\n\n"
            f"{recommendation}\n",
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D96_PARITY_BOUNDARY_AUDIT_BLOCKED_WITH_EXACT_REASON"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
