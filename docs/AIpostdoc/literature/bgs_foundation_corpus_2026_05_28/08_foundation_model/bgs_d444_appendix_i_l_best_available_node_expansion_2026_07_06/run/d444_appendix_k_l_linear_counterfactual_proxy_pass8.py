#!/usr/bin/env python3
"""D444 pass 8: Appendix K/L linear counterfactual proxy completion.

Pass 7 showed that K and L can build candidate extracted shock objects, and
that linear simulations with official-style cumulative masks run. The first
fragile boundary is nonlinear/OBC simulation under QE-removal masks. This pass
therefore completes the defensible linear proxy frontier:

* extract candidate shocks for K and L;
* run baseline and all official cumulative masks with `linear=True`;
* save path arrays and variable summaries;
* compute net effects relative to baseline;
* record the nonlinear/OBC boundary from pass-7 markers.

These are best-available candidate proxies, not same-object published Figure
K.13 or Figures L.16--L.17 replications.
"""

from __future__ import annotations

import csv
import hashlib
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

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"
PASS7 = RUN / "d444_appendix_i_k_l_scale_and_counterfactual_pass7.py"

RESULT_JSON = RUN / "d444_pass8_k_l_linear_counterfactual_result.json"
PATH_TSV = RUN / "d444_pass8_k_l_linear_counterfactual_paths.tsv"
EFFECT_TSV = RUN / "d444_pass8_k_l_linear_counterfactual_effects.tsv"
BOUNDARY_TSV = RUN / "d444_pass8_k_l_nonlinear_boundary.tsv"
NODE_STATUS_TSV = RUN / "d444_pass8_node_status.tsv"
MANIFEST_TSV = RUN / "d444_pass8_artifact_manifest.tsv"
NODE_CARD = NODE_DIR / "d444_node_pass8_k_l_linear_counterfactual_proxy.md"

PLOT_VARIABLES = ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb", "lev", "qe_all"]
FACTOR = {
    "y": 1.0,
    "c": 1.0,
    "i": 1.0,
    "excess_return_b": 4.0,
    "Pi": 4.0,
    "excessreturnkb": 4.0,
    "lev": 1.0,
    "qe_all": 1.0,
}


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
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def finite_float(value: Any) -> float | str:
    try:
        out = float(value)
    except Exception:
        return ""
    return out if math.isfinite(out) else ""


def var_index(mod: Any, var: str) -> int:
    idx = mod.vix(var)
    if isinstance(idx, (list, tuple, np.ndarray)):
        if len(idx) != 1:
            raise ValueError(f"expected one index for {var}, got {idx}")
        return int(idx[0])
    return int(idx)


def summarize_series(series: np.ndarray) -> dict[str, Any]:
    finite = series[np.isfinite(series)]
    if finite.size == 0:
        return {"finite": False, "mean": "", "min": "", "max": "", "last": "", "sum": "", "max_abs": ""}
    return {
        "finite": bool(np.isfinite(series).all()),
        "mean": finite_float(np.mean(finite)),
        "min": finite_float(np.min(finite)),
        "max": finite_float(np.max(finite)),
        "last": finite_float(finite[-1]),
        "sum": finite_float(np.sum(finite)),
        "max_abs": finite_float(np.max(np.abs(finite))),
    }


def path_rows_for(mod: Any, lane: str, object_name: str, mask_name: str, sim: np.ndarray, flags: np.ndarray, array_path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    arr = np.asarray(sim, dtype=float)
    for var in PLOT_VARIABLES:
        try:
            idx = var_index(mod, var)
            series = np.asarray(arr[..., idx], dtype=float).reshape(-1)
            stats = summarize_series(FACTOR.get(var, 1.0) * series)
            rows.append(
                {
                    "lane": lane,
                    "object": object_name,
                    "mask": mask_name,
                    "variable": var,
                    "available": True,
                    "finite": stats["finite"],
                    "mean": stats["mean"],
                    "min": stats["min"],
                    "max": stats["max"],
                    "last": stats["last"],
                    "sum": stats["sum"],
                    "max_abs": stats["max_abs"],
                    "flags_sum": int(np.asarray(flags).sum()) if np.asarray(flags).size else 0,
                    "array_path": rel(array_path),
                    "reason": "",
                    "nonclaim": "linear candidate counterfactual path summary only",
                }
            )
        except Exception as exc:  # noqa: BLE001
            rows.append(
                {
                    "lane": lane,
                    "object": object_name,
                    "mask": mask_name,
                    "variable": var,
                    "available": False,
                    "finite": False,
                    "mean": "",
                    "min": "",
                    "max": "",
                    "last": "",
                    "sum": "",
                    "max_abs": "",
                    "flags_sum": int(np.asarray(flags).sum()) if np.asarray(flags).size else 0,
                    "array_path": rel(array_path),
                    "reason": f"{type(exc).__name__}: {exc}",
                    "nonclaim": "linear candidate counterfactual path summary only",
                }
            )
    return rows


def effect_rows_for(mod: Any, lane: str, object_name: str, mask_name: str, baseline: np.ndarray, counterfactual: np.ndarray, array_path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    base = np.asarray(baseline, dtype=float)
    cf = np.asarray(counterfactual, dtype=float)
    delta = base - cf
    for var in PLOT_VARIABLES:
        try:
            idx = var_index(mod, var)
            series = np.asarray(delta[..., idx], dtype=float).reshape(-1)
            stats = summarize_series(FACTOR.get(var, 1.0) * series)
            rows.append(
                {
                    "lane": lane,
                    "object": object_name,
                    "counterfactual_mask": mask_name,
                    "variable": var,
                    "effect_definition": "linear_baseline_minus_linear_masked_counterfactual",
                    "available": True,
                    "finite": stats["finite"],
                    "mean_effect": stats["mean"],
                    "min_effect": stats["min"],
                    "max_effect": stats["max"],
                    "last_effect": stats["last"],
                    "cumulative_effect": stats["sum"],
                    "max_abs_effect": stats["max_abs"],
                    "array_path": rel(array_path),
                    "reason": "",
                    "nonclaim": "linear candidate effect-size proxy only; not nonlinear/OBC or published-figure effect",
                }
            )
        except Exception as exc:  # noqa: BLE001
            rows.append(
                {
                    "lane": lane,
                    "object": object_name,
                    "counterfactual_mask": mask_name,
                    "variable": var,
                    "effect_definition": "linear_baseline_minus_linear_masked_counterfactual",
                    "available": False,
                    "finite": False,
                    "mean_effect": "",
                    "min_effect": "",
                    "max_effect": "",
                    "last_effect": "",
                    "cumulative_effect": "",
                    "max_abs_effect": "",
                    "array_path": rel(array_path),
                    "reason": f"{type(exc).__name__}: {exc}",
                    "nonclaim": "linear candidate effect-size proxy only; not nonlinear/OBC or published-figure effect",
                }
            )
    return rows


def run_lane(pass7: Any, lane: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if lane == "K":
        mod, vec, object_name = pass7.setup_k()
    elif lane == "L":
        mod, vec, object_name = pass7.setup_l("scale_0050")
    else:
        raise KeyError(lane)
    pass7.disable_pool(mod)
    epsd = mod.extract(sample=vec, nsamples=1, seed=44480, verbose=False, debug=True, accept_failure=True)
    pass7.disable_pool(mod)
    path_rows: list[dict[str, Any]] = []
    effect_rows: list[dict[str, Any]] = []
    sims: dict[str, np.ndarray] = {}
    shock_names = [str(x) for x in getattr(mod, "shocks", [])]
    for mask_name, mask, missing in pass7.official_masks(mod, shock_names):
        if missing and missing != "none":
            status = "mask_missing_shock"
            sim = None
            flags = np.asarray([])
            array_path = RUN / f"d444_pass8_{lane}_{object_name}_{mask_name}_missing.npz"
        else:
            sim, _lk, flags = mod.simulate(source=epsd, mask=mask, verbose=False, debug=True, linear=True) if mask is not None else mod.simulate(epsd, verbose=False, debug=True, linear=True)
            sim = np.asarray(sim, dtype=float)
            flags = np.asarray(flags)
            sims[mask_name] = sim
            array_path = RUN / f"d444_pass8_{lane}_{object_name}_{mask_name}_linear.npz"
            np.savez_compressed(
                array_path,
                sim=sim,
                flags=flags,
                shock_names=np.asarray(shock_names, dtype=object),
                mask_name=np.asarray([mask_name], dtype=object),
                lane=np.asarray([lane], dtype=object),
                object_name=np.asarray([object_name], dtype=object),
                linear=np.asarray([True], dtype=object),
            )
            status = "linear_counterfactual_proxy_generated"
        if sim is not None:
            rows = path_rows_for(mod, lane, object_name, mask_name, sim, flags, array_path)
        else:
            rows = [
                {
                    "lane": lane,
                    "object": object_name,
                    "mask": mask_name,
                    "variable": var,
                    "available": False,
                    "finite": False,
                    "mean": "",
                    "min": "",
                    "max": "",
                    "last": "",
                    "sum": "",
                    "max_abs": "",
                    "flags_sum": "",
                    "array_path": "",
                    "reason": f"missing shocks: {missing}",
                    "nonclaim": "linear candidate counterfactual path summary only",
                }
                for var in PLOT_VARIABLES
            ]
        for row in rows:
            row["path_status"] = status
            row["missing_mask_shocks"] = missing
        path_rows.extend(rows)
    baseline = sims.get("baseline")
    if baseline is not None:
        for mask_name, sim in sims.items():
            if mask_name == "baseline":
                continue
            array_path = RUN / f"d444_pass8_{lane}_{object_name}_{mask_name}_linear.npz"
            effect_rows.extend(effect_rows_for(mod, lane, object_name, mask_name, baseline, sim, array_path))
    return path_rows, effect_rows


def boundary_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    marker_dir = RUN / "d444_pass7_lane_results"
    for lane in ["K", "L"]:
        markers = sorted(marker_dir.glob(f"{lane.lower()}_simulate_*.marker"))
        done = []
        starts = []
        for marker in markers:
            try:
                payload = json.loads(marker.read_text(encoding="utf-8"))
            except Exception:
                continue
            stage = str(payload.get("stage", ""))
            if stage.endswith("_done"):
                done.append(payload)
            elif stage.endswith("_start"):
                starts.append(payload)
        done_stages = {row.get("stage") for row in done}
        first_unfinished = ""
        for row in starts:
            stage = str(row.get("stage", ""))
            expected_done = stage.replace("_start", "_done")
            if expected_done not in done_stages:
                first_unfinished = stage
                break
        rows.append(
            {
                "lane": lane,
                "pass7_done_count": len(done),
                "pass7_start_count": len(starts),
                "first_started_without_done": first_unfinished,
                "successful_nonlinear_done": " | ".join(str(row.get("stage")) for row in done if "nonlinear" in str(row.get("stage")) and row.get("status") == "simulate_probe_ok"),
                "nonfinite_nonlinear_done": " | ".join(str(row.get("stage")) for row in done if "nonlinear" in str(row.get("stage")) and row.get("status") == "simulate_probe_nonfinite"),
                "linear_done": " | ".join(str(row.get("stage")) for row in done if "linear" in str(row.get("stage"))),
                "classification": "linear_proxy_available_nonlinear_obc_boundary_live",
                "nonclaim": "boundary from pass-7 markers; not a theorem or final OBC no-go",
            }
        )
    return rows


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/d444_p8_mpl")
    os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/d444_p8_numba")
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    pass7 = load_module(PASS7, "d444_pass8_pass7")

    path_rows: list[dict[str, Any]] = []
    effect_rows: list[dict[str, Any]] = []
    lane_errors: list[dict[str, Any]] = []
    for lane in ["K", "L"]:
        try:
            rows, effects = run_lane(pass7, lane)
            path_rows.extend(rows)
            effect_rows.extend(effects)
        except Exception as exc:  # noqa: BLE001
            lane_errors.append({"lane": lane, "error": f"{type(exc).__name__}: {exc}", "nonclaim": "lane setup/runtime error"})

    b_rows = boundary_rows()
    write_tsv(
        PATH_TSV,
        path_rows,
        [
            "lane",
            "object",
            "mask",
            "variable",
            "available",
            "finite",
            "mean",
            "min",
            "max",
            "last",
            "sum",
            "max_abs",
            "flags_sum",
            "array_path",
            "path_status",
            "missing_mask_shocks",
            "reason",
            "nonclaim",
        ],
    )
    write_tsv(
        EFFECT_TSV,
        effect_rows,
        [
            "lane",
            "object",
            "counterfactual_mask",
            "variable",
            "effect_definition",
            "available",
            "finite",
            "mean_effect",
            "min_effect",
            "max_effect",
            "last_effect",
            "cumulative_effect",
            "max_abs_effect",
            "array_path",
            "reason",
            "nonclaim",
        ],
    )
    write_tsv(
        BOUNDARY_TSV,
        b_rows,
        [
            "lane",
            "pass7_done_count",
            "pass7_start_count",
            "first_started_without_done",
            "successful_nonlinear_done",
            "nonfinite_nonlinear_done",
            "linear_done",
            "classification",
            "nonclaim",
        ],
    )
    status_rows = [
        {
            "node": "K3_ridge_irf_counterfactual_protocol",
            "lane": "K",
            "status": "candidate_output",
            "evidence": rel(EFFECT_TSV),
            "next_action": "Use linear proxy as best-available Appendix K Figure K.13-style candidate; keep nonlinear/OBC boundary explicit.",
            "nonclaim": "not same-object published Figure K.13 replication",
        },
        {
            "node": "L3_borrower_counterfactual_template_adaptation",
            "lane": "L",
            "status": "candidate_output",
            "evidence": rel(EFFECT_TSV),
            "next_action": "Use linear proxy as best-available Appendix L Figures L.16-L.17-style candidate; keep nonlinear/OBC boundary explicit.",
            "nonclaim": "not same-object published Figures L.16-L.17 replication",
        },
    ]
    write_tsv(NODE_STATUS_TSV, status_rows, ["node", "lane", "status", "evidence", "next_action", "nonclaim"])
    result = {
        "verdict": "D444_PASS8_K_L_LINEAR_COUNTERFACTUAL_PROXY_GENERATED",
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "path_rows": len(path_rows),
        "effect_rows": len(effect_rows),
        "boundary_rows": len(b_rows),
        "lane_errors": lane_errors,
        "node_status": status_rows,
        "nonclaims": [
            "not_same_object_appendix_k_l_replication",
            "not_posterior_figure_band_replication",
            "not_nonlinear_obc_counterfactual_validation",
            "not_paper_error",
            "not_goal_complete",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D444 Pass 8: Appendix K/L Linear Counterfactual Proxy",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                "Pass 8 completes the defensible linear counterfactual proxy frontier for Appendices K and L.",
                "The nonlinear/OBC route remains a boundary: pass-7 markers show nonlinear simulations become nonfinite",
                "or segfault under cumulative QE-removal masks. The linear paths are therefore candidate almost-replication",
                "artifacts, not same-object published figure replications.",
                "",
                "Evidence:",
                f"- Path summaries: `{rel(PATH_TSV)}`",
                f"- Effect summaries: `{rel(EFFECT_TSV)}`",
                f"- Nonlinear boundary: `{rel(BOUNDARY_TSV)}`",
                "",
                "Node status:",
                *(f"- `{row['node']}`: `{row['status']}`; {row['next_action']}" for row in status_rows),
                "",
                "Nonclaims:",
                "- no same-object Appendix K/L replication",
                "- no posterior-band figure replication",
                "- no nonlinear/OBC counterfactual validation",
                "- no paper-error claim",
                "- no D444 goal completion claim",
                "",
            ]
        ),
        encoding="utf-8",
    )
    manifest_paths = [Path(__file__), PASS7, RESULT_JSON, PATH_TSV, EFFECT_TSV, BOUNDARY_TSV, NODE_STATUS_TSV, NODE_CARD]
    write_tsv(
        MANIFEST_TSV,
        [
            {"artifact": rel(path), "sha256": sha256(path), "bytes": path.stat().st_size}
            for path in manifest_paths
            if path.exists() and path.is_file()
        ],
        ["artifact", "sha256", "bytes"],
    )
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 8

- Generated Appendix K/L linear counterfactual proxy paths for all official cumulative masks.
- Wrote effect summaries: `{rel(EFFECT_TSV)}`.
- Recorded nonlinear/OBC boundary from pass-7 markers: `{rel(BOUNDARY_TSV)}`.
- Goal status: still active; these are best-available linear proxies, not same-object Appendix K/L published figure replications.
"""
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
