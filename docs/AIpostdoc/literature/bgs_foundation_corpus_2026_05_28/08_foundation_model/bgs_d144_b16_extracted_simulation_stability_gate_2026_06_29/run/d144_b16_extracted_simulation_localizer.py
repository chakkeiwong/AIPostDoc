#!/usr/bin/env python3
"""Localize nonfinite B16 extracted baseline simulation failures."""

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

RESULT_JSON = RUN / "d144_b16_extracted_simulation_localizer_result.json"
ATTEMPT_JSON = RUN / "d144_b16_extracted_simulation_attempt_manifest.json"
SELECTED_PARAMS_TSV = RUN / "d144_selected_parameter_vector.tsv"
FINITE_LOCATION_TSV = RUN / "d144_first_nonfinite_locations.tsv"
RESID_WINDOW_TSV = RUN / "d144_resid_window_around_failure.tsv"
SUMMARY_TSV = RUN / "d144_draw_summary.tsv"
NPZ_OUT = OUTPUT / "d144_b16_one_draw_extract_simulate_arrays.npz"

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


def read_backend(path: Path) -> tuple[np.ndarray, np.ndarray]:
    steps = active_hdf_steps(path)
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"][:steps], dtype=float)
        log_prob = np.asarray(handle["mcmc/log_prob"][:steps], dtype=float)
    if chain.ndim != 3 or chain.shape[-1] != EXPECTED_NDIM:
        raise RuntimeError(f"unexpected backend shape {chain.shape}")
    return chain, log_prob


def selected_raw_draw(wrapper, backend: Path, rank: int) -> tuple[np.ndarray, dict[str, Any]]:
    chain, log_prob = read_backend(backend)
    flat_order = np.argsort(log_prob.reshape(-1))[::-1]
    seen: set[tuple[float, ...]] = set()
    unique_rank = 0
    for flat in flat_order:
        step, walker = np.unravel_index(int(flat), log_prob.shape)
        raw, meta = wrapper.coord_to_raw(np.asarray(chain[step, walker, :], dtype=float))
        if raw is None or not np.isfinite(raw).all():
            continue
        key = tuple(np.round(raw, 12))
        if key in seen:
            continue
        seen.add(key)
        if unique_rank == rank:
            return np.asarray(raw, dtype=float), {
                "source_backend": rel(backend),
                "rank": rank,
                "step": int(step),
                "walker": int(walker),
                "log_prob": float(log_prob[step, walker]),
                **meta,
            }
        unique_rank += 1
    raise RuntimeError(f"could not find finite unique raw draw rank {rank}")


def first_nonfinite_locations(sim: np.ndarray, names: list[str]) -> list[dict[str, Any]]:
    bad = np.argwhere(~np.isfinite(sim))
    rows: list[dict[str, Any]] = []
    for pos in bad[:50]:
        sample, time_idx, state_idx = [int(x) for x in pos]
        rows.append(
            {
                "sample": sample,
                "time_index": time_idx,
                "state_index": state_idx,
                "state_name": names[state_idx] if state_idx < len(names) else f"state_{state_idx}",
                "value": sim[sample, time_idx, state_idx],
            }
        )
    return rows


def resid_window_rows(resid: np.ndarray, shocks: list[str], center_time: int, width: int = 2) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    lo = max(0, center_time - width)
    hi = min(resid.shape[1], center_time + width + 1)
    for t in range(lo, hi):
        for shock_idx, shock in enumerate(shocks):
            rows.append(
                {
                    "sample": 0,
                    "time_index": t,
                    "shock_index": shock_idx,
                    "shock": shock,
                    "value": float(resid[0, t, shock_idx]),
                    "finite": bool(np.isfinite(resid[0, t, shock_idx])),
                }
            )
    return rows


def param_rows(names: list[str], raw: np.ndarray) -> list[dict[str, Any]]:
    return [{"index": idx, "parameter": name, "value": float(raw[idx])} for idx, name in enumerate(names)]


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--rank", type=int, default=0, help="Unique finite raw draw rank by log probability.")
    parser.add_argument("--bound-sigma", type=float, default=6.0)
    parser.add_argument("--seed", type=int, default=144)
    parser.add_argument("--save-arrays", action="store_true")
    args = parser.parse_args()

    started = time.time()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D144",
        "objective": "localize B16 extracted baseline simulation nonfinite path",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_counterfactual_replication",
            "no_active_lamb_cbl_repair",
            "no_full_bgs_truth",
            "no_synthetic_correctness",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        missing = [rel(path) for path in [D132_RUNNER, SOURCE_BACKEND] if not path.exists()]
        if missing:
            result["verdict"] = "D144_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        d132 = load_module(D132_RUNNER, "d144_d132")
        d91 = d132.load_module(d132.D91_RUNNER, "d144_d91")
        d110 = d132.load_module(d132.D110_RUNNER, "d144_d110")
        wrapper, names, loaded, _raw_mode = d132.setup_wrapper(d91, d110)
        mod = wrapper.mod
        mod.name = "d144_b16_simulation_localizer"
        mod.path = str(OUTPUT)
        mod.debug = True
        if hasattr(mod, "pool") and mod.pool is not None:
            try:
                mod.pool.close()
            except Exception:
                pass
        if hasattr(mod, "pool"):
            delattr(mod, "pool")

        raw, selection = selected_raw_draw(wrapper, SOURCE_BACKEND, args.rank)
        write_tsv(SELECTED_PARAMS_TSV, param_rows(names, raw), ["index", "parameter", "value"])
        ATTEMPT_JSON.write_text(
            json.dumps(
                {
                    "phase": "D144",
                    "selection": selection,
                    "raw_parameter_tsv": rel(SELECTED_PARAMS_TSV),
                    "debug": bool(mod.debug),
                    "pool_attribute_present_before_extract": hasattr(mod, "pool"),
                },
                indent=2,
                sort_keys=True,
                default=json_default,
            )
            + "\n",
            encoding="utf-8",
        )

        np.random.seed(args.seed)
        extract_started = time.time()
        epsd = mod.extract(raw.reshape(1, -1), nsamples=1, bound_sigma=args.bound_sigma, verbose=False, debug=True)
        extract_seconds = time.time() - extract_started
        sim_started = time.time()
        sim, lk, flags = mod.simulate(epsd, verbose=False, debug=True)
        sim_seconds = time.time() - sim_started
        sim = np.asarray(sim)
        lk = np.asarray(lk)
        flags = np.asarray(flags)
        resid = np.asarray(epsd["resid"])
        init = np.asarray(epsd["init"])
        locations = first_nonfinite_locations(sim, list(getattr(mod, "vv", [])))
        first_time = int(locations[0]["time_index"]) if locations else -1
        write_tsv(
            FINITE_LOCATION_TSV,
            locations,
            ["sample", "time_index", "state_index", "state_name", "value"],
        )
        write_tsv(
            RESID_WINDOW_TSV,
            resid_window_rows(resid, list(getattr(mod, "shocks", [])), max(first_time - 1, 0)),
            ["sample", "time_index", "shock_index", "shock", "value", "finite"],
        )
        summary_rows = [
            {
                "rank": args.rank,
                "log_prob": selection["log_prob"],
                "extract_flags": int(np.asarray(epsd.get("flags", [])).sum()),
                "simulate_flags": int(flags.sum()),
                "simulate_all_finite": bool(np.isfinite(sim).all()),
                "first_nonfinite_time": first_time,
                "first_nonfinite_state": locations[0]["state_name"] if locations else "",
                "first_nonfinite_state_index": locations[0]["state_index"] if locations else "",
            }
        ]
        write_tsv(
            SUMMARY_TSV,
            summary_rows,
            [
                "rank",
                "log_prob",
                "extract_flags",
                "simulate_flags",
                "simulate_all_finite",
                "first_nonfinite_time",
                "first_nonfinite_state",
                "first_nonfinite_state_index",
            ],
        )
        if args.save_arrays:
            np.savez_compressed(NPZ_OUT, raw=raw, pars=epsd["pars"], init=init, resid=resid, flags=epsd["flags"], sim=sim, lk=lk, sim_flags=flags)
            result["array_npz"] = rel(NPZ_OUT)
        result.update(
            {
                "selection": selection,
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "extract_seconds": extract_seconds,
                "simulate_seconds": sim_seconds,
                "extract_shapes": {key: list(np.asarray(value).shape) for key, value in epsd.items()},
                "extract_flag_sum": int(np.asarray(epsd.get("flags", [])).sum()),
                "simulate_shape": list(sim.shape),
                "simulate_lk_shape": list(lk.shape),
                "simulate_flag_sum": int(flags.sum()),
                "simulate_all_finite": bool(np.isfinite(sim).all()),
                "init_all_finite": bool(np.isfinite(init).all()),
                "resid_all_finite": bool(np.isfinite(resid).all()),
                "first_nonfinite_locations": locations[:10],
                "selected_parameter_tsv": rel(SELECTED_PARAMS_TSV),
                "first_nonfinite_tsv": rel(FINITE_LOCATION_TSV),
                "resid_window_tsv": rel(RESID_WINDOW_TSV),
                "summary_tsv": rel(SUMMARY_TSV),
            }
        )
        if bool(result["simulate_all_finite"]) and int(result["simulate_flag_sum"]) == 0:
            result["verdict"] = "D144_B16_EXTRACTED_BASELINE_SIMULATION_FINITE_PREFLIGHT_PASS_WITH_LIMITS"
            result["next_frontier"] = "Run a tiny selected-draw ladder, then a bounded author-mask counterfactual preflight."
        else:
            result["verdict"] = "D144_B16_EXTRACTED_BASELINE_SIMULATION_BLOCKED_WITH_FIRST_NONFINITE_LOCATION"
            result["next_frontier"] = "Use first nonfinite state/date/shock evidence to repair extracted baseline simulation before masks."
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D144_B16_EXTRACTED_SIMULATION_LOCALIZER_BLOCKED_WITH_EXACT_REASON"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair localizer before interpreting simulation stability."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
