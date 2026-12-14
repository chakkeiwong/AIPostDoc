#!/usr/bin/env python3
"""D123-A1b incremental runtime probe.

This writes every row immediately so a slow/stalled timing leg still leaves
evidence.
"""

from __future__ import annotations

import csv
import importlib.util
import json
import os
import platform
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D91 = FOUNDATION / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = FOUNDATION / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RUNNER = D110 / "run/d110_d107_confirmatory_longer_protocol.py"
LANE_A_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_d115_lane_a.yaml"
LANE_A_DATA = D115 / "local_inputs/BGS_est_data_d115_lane_a.csv"
LANE_A_MODE = D115 / "local_inputs/d115_lane_a_d75d_mode.mat"

RESULT_JSON = RUN / "d123_a1b_incremental_runtime_probe_result.json"
SUMMARY_TSV = RUN / "d123_a1b_incremental_runtime_probe.tsv"
NODE_CARD = PKG / "node_cards/d123_node_a1b_incremental_runtime_probe.md"
EXPECTED_NDIM = 45
FIELDS = [
    "node",
    "status",
    "detail",
    "elapsed_seconds",
    "count",
    "seconds_per_unit",
    "value",
]


def write_row(row: dict[str, Any]) -> None:
    exists = SUMMARY_TSV.exists()
    SUMMARY_TSV.parent.mkdir(parents=True, exist_ok=True)
    with SUMMARY_TSV.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=FIELDS, extrasaction="ignore")
        if not exists:
            writer.writeheader()
        writer.writerow(row)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def setup_wrapper(d91, d110):
    d91.LOCAL_YAML = LANE_A_YAML
    d91.LOCAL_DATA = LANE_A_DATA
    d91.LOCAL_MODE = LANE_A_MODE
    d91.COMPAT_PATH = RUN / "d123_a1b_compatibility.tsv"
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from emcwrap.tools import get_prior as get_emc_prior
    from pydsge import DSGE

    mod, loaded = d91.setup_model(DSGE)
    names = d91.prior_names(mod)
    raw_mode, projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
    if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM or not projection_complete:
        raise RuntimeError(f"setup gate failed: ndim={getattr(mod, 'ndim')} names={len(names)} missing={projection_missing}")
    frozen, log_prior, bptrans, initv, bounds = get_emc_prior(mod.prior, verbose=False)
    wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
    return wrapper, wrapper.raw_to_coord(raw_mode)


def main() -> None:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D123-A1b",
        "objective": "incremental restricted runtime probe",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "artifacts": {"summary_tsv": str(SUMMARY_TSV.relative_to(ROOT))},
        "non_claims": ["runtime_probe_only", "no_posterior_validity", "no_final_bgs_truth"],
    }
    try:
        t0 = time.perf_counter()
        d91 = load_module(D91_RUNNER, "d123_a1b_d91")
        d110 = load_module(D110_RUNNER, "d123_a1b_d110")
        write_row({"node": "import_modules", "status": "OK", "detail": "D91_D110", "elapsed_seconds": time.perf_counter() - t0, "count": 2})
        t0 = time.perf_counter()
        wrapper, coord_mode = setup_wrapper(d91, d110)
        setup_elapsed = time.perf_counter() - t0
        write_row({"node": "setup_wrapper", "status": "OK", "detail": "restricted_lane", "elapsed_seconds": setup_elapsed, "count": 1})
        for n in [1, 2, 5]:
            t0 = time.perf_counter()
            vals = [float(wrapper.target(coord_mode)) for _ in range(n)]
            elapsed = time.perf_counter() - t0
            write_row(
                {
                    "node": "target_eval",
                    "status": "OK" if np.isfinite(vals).all() else "NONFINITE",
                    "detail": f"{n}_evals",
                    "elapsed_seconds": elapsed,
                    "count": n,
                    "seconds_per_unit": elapsed / n,
                    "value": vals[-1],
                }
            )
        result["verdict"] = "D123_A1B_INCREMENTAL_TARGET_TIMING_COMPLETE"
        result["next_frontier"] = "D123_A1C_SHORT_CHAIN_TIMING_IF_TARGET_COST_OK"
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D123_A1B_RUNTIME_BLOCKED_WITH_EXACT_REASON"
        result["next_frontier"] = "D123_A1B_REPAIR"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
        write_row({"node": "error", "status": "ERROR", "detail": f"{type(exc).__name__}: {exc}", "elapsed_seconds": time.time() - started})
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
        NODE_CARD.write_text(
            "# D123 Node A1b: Incremental Runtime Probe\n\n"
            f"Verdict: `{result.get('verdict', 'UNKNOWN')}`.\n\n"
            f"Next frontier: `{result.get('next_frontier', 'UNKNOWN')}`.\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
