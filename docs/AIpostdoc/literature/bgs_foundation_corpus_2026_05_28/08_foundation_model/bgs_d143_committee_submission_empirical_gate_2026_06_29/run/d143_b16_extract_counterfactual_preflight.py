#!/usr/bin/env python3
"""Tiny B16-local extraction/counterfactual readiness preflight.

This is the smallest executable probe for the independent counterfactual gate:
take a few raw posterior draws from the accepted B16 chains, call pydsge's
`extract` method to produce a result dictionary with `pars/init/resid`, and
try the baseline `simulate` path. It does not run MCMC and does not claim
counterfactual replication.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import os
import platform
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
OUTPUT = RUN / "output"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D136 = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28"

D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
SOURCE_BACKEND = D136 / "run/output/d136_b16_strong_tau_seed13222_append4096_4p.h5"

RESULT_JSON = RUN / "d143_b16_extract_counterfactual_preflight_result.json"
ATTEMPT_JSON = RUN / "d143_b16_extract_counterfactual_preflight_attempt_manifest.json"
SHAPE_TSV = RUN / "d143_b16_extract_shapes.tsv"

EXPECTED_NDIM = 45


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


def select_raw_draws(wrapper, backend: Path, sample_cap: int) -> tuple[np.ndarray, dict[str, Any]]:
    steps = active_hdf_steps(backend)
    with h5py.File(backend, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:steps], dtype=float)
        log_prob = np.asarray(handle["mcmc/log_prob"][:steps], dtype=float)
    if chain.ndim != 3 or chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"unexpected backend shape {chain.shape}")
    flat_order = np.argsort(log_prob.reshape(-1))[::-1]
    raw_rows = []
    selected = []
    for flat in flat_order:
        step, walker = np.unravel_index(int(flat), log_prob.shape)
        raw, meta = wrapper.coord_to_raw(np.asarray(chain[step, walker, :], dtype=float))
        if raw is None or not np.isfinite(raw).all():
            continue
        raw_rows.append(raw)
        selected.append({"step": int(step), "walker": int(walker), "log_prob": float(log_prob[step, walker]), **meta})
        if len(raw_rows) >= sample_cap:
            break
    if len(raw_rows) < sample_cap:
        raise RuntimeError(f"only selected {len(raw_rows)} finite raw draws out of requested {sample_cap}")
    return np.asarray(raw_rows, dtype=float), {"source_backend": rel(backend), "selected_draws": selected}


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--sample-cap", type=int, default=1)
    parser.add_argument("--bound-sigma", type=float, default=6.0)
    parser.add_argument("--seed", type=int, default=143)
    args = parser.parse_args()

    started = time.time()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D143",
        "objective": "tiny B16-local extract/simulate preflight for independent counterfactual gate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_counterfactual_replication",
            "no_shock_extraction_readiness_beyond_tiny_preflight",
            "no_publication_grade_posterior_claim",
            "no_active_lamb_cbl_repair",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        missing = [rel(path) for path in [D132_RUNNER, SOURCE_BACKEND] if not path.exists()]
        if missing:
            result["verdict"] = "D143_B16_EXTRACT_PREFLIGHT_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        d132 = load_module(D132_RUNNER, "d143_extract_d132")
        d91 = d132.load_module(d132.D91_RUNNER, "d143_extract_d91")
        d110 = d132.load_module(d132.D110_RUNNER, "d143_extract_d110")
        wrapper, names, loaded, raw_mode = d132.setup_wrapper(d91, d110)
        if len(names) != EXPECTED_NDIM:
            raise RuntimeError(f"expected {EXPECTED_NDIM} prior names, got {len(names)}")

        mod = wrapper.mod
        mod.name = "d143_b16_extract_preflight"
        mod.path = str(OUTPUT)
        mod.debug = True
        if hasattr(mod, "pool") and mod.pool is not None:
            try:
                mod.pool.close()
            except Exception:
                pass
        if hasattr(mod, "pool"):
            delattr(mod, "pool")
        pars, selection = select_raw_draws(wrapper, SOURCE_BACKEND, args.sample_cap)
        result["selection"] = selection
        result["pars_shape"] = list(pars.shape)
        result["loaded_data_shape"] = list(getattr(loaded, "shape", []))
        ATTEMPT_JSON.write_text(
            json.dumps(
                {
                    "phase": "D143",
                    "attempt": "b16_local_extract_serial_debug_preflight",
                    "runtime": vars(args),
                    "source_backend": rel(SOURCE_BACKEND),
                    "pars_shape": list(pars.shape),
                    "pool_attribute_present_before_extract": hasattr(mod, "pool"),
                    "debug": bool(getattr(mod, "debug", False)),
                    "note": "Written before mod.extract because prior non-serial attempt reached lower-level crash before result JSON could update.",
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        np.random.seed(args.seed)
        extract_started = time.time()
        epsd = mod.extract(pars, nsamples=1, bound_sigma=args.bound_sigma, verbose=False, debug=True)
        result["extract_seconds"] = time.time() - extract_started
        result["extract_keys"] = sorted(epsd.keys())
        result["extract_shapes"] = {key: list(np.asarray(value).shape) for key, value in epsd.items()}
        result["extract_flag_sum"] = int(np.asarray(epsd.get("flags", [])).sum()) if "flags" in epsd else "NO_FLAGS"
        shapes = [{"key": key, "shape": "x".join(map(str, np.asarray(value).shape)), "dtype": str(np.asarray(value).dtype)} for key, value in epsd.items()]
        write_tsv(SHAPE_TSV, shapes, ["key", "shape", "dtype"])
        result["shape_tsv"] = rel(SHAPE_TSV)
        simulate_started = time.time()
        sim, lk, flags = mod.simulate(epsd, verbose=False, debug=True)
        result["simulate_seconds"] = time.time() - simulate_started
        result["simulate_shape"] = list(np.asarray(sim).shape)
        result["simulate_lk_shape"] = list(np.asarray(lk).shape)
        result["simulate_flag_sum"] = int(np.asarray(flags).sum())
        result["simulate_all_finite"] = bool(np.isfinite(sim).all())
        if bool(result["simulate_all_finite"]):
            result["verdict"] = "D143_B16_TINY_EXTRACT_AND_SIMULATE_PREFLIGHT_PASS_WITH_LIMITS"
            result["next_frontier"] = (
                "Scale this preflight to a bounded B16-local result dictionary, "
                "then run the author-mask counterfactual sequence on B16 draws."
            )
        else:
            result["verdict"] = "D143_B16_TINY_EXTRACT_PREFLIGHT_BLOCKED_NONFINITE_SIMULATION"
            result["next_frontier"] = "Localize nonfinite simulated states before counterfactual masks."
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D143_B16_EXTRACT_PREFLIGHT_BLOCKED_WITH_EXACT_REASON"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair B16-local extraction before independent counterfactual generation."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
