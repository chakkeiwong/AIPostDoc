#!/usr/bin/env python3
"""D146 bounded residual-shock admissibility diagnostics for B16 extraction."""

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
from typing import Any, Callable

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D144 = FOUNDATION / "bgs_d144_b16_extracted_simulation_stability_gate_2026_06_29"
D145 = FOUNDATION / "bgs_d145_b16_extracted_transition_financial_block_stability_repair_2026_06_29"

D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D144_NPZ = D144 / "run/output/d144_b16_one_draw_extract_simulate_arrays.npz"
D145_RESULT = D145 / "run/d145_b16_transition_financial_block_localizer_result.json"

RESULT_JSON = RUN / "d146_b16_shock_episode_admissibility_result.json"
VARIANT_TSV = RUN / "d146_variant_simulation_summary.tsv"
CHANGE_TSV = RUN / "d146_residual_change_summary.tsv"
NODE_CARD = PKG / "node_cards/d146_node_001_shock_domain_candidate.md"
VARIANT_DIR = RUN / "variant_results"
LOG_DIR = RUN / "logs"
VARIANT_LABELS = [
    "original",
    "zero_e_u_t140",
    "half_e_u_t140",
    "clip_e_u_t140_abs3",
    "clip_e_u_t140_abs2",
    "zero_triplet_t140",
    "clip_triplet_t140_abs3",
    "clip_triplet_t140_abs2",
    "scale_t140_row_075",
    "scale_t140_row_050",
    "clip_all_abs6",
    "clip_all_abs4",
    "clip_all_abs3",
    "clip_window_138_141_abs3",
]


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


def finite_float(value: Any) -> float | str:
    try:
        v = float(value)
    except Exception:
        return str(value)
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return v


def first_nonfinite(sim: np.ndarray, names: list[str]) -> dict[str, Any]:
    bad = np.argwhere(~np.isfinite(sim))
    if bad.size == 0:
        return {"time_index": -1, "state_index": -1, "state_name": "", "value": ""}
    sample, time_idx, state_idx = [int(x) for x in bad[0]]
    return {
        "sample": sample,
        "time_index": time_idx,
        "state_index": state_idx,
        "state_name": names[state_idx] if state_idx < len(names) else f"state_{state_idx}",
        "value": finite_float(sim[sample, time_idx, state_idx]),
    }


def simulate_variant(mod: Any, pars: np.ndarray, init: np.ndarray, resid: np.ndarray, names: list[str], label: str, description: str) -> dict[str, Any]:
    # Use the primitive transition loop rather than pydsge.tools.simulate. The
    # higher-level simulate mapper segfaulted before worker JSON could be
    # written, while D145 showed direct t_func calls are stable enough to
    # localize this path.
    started = time.perf_counter()
    states = [np.asarray(init[0], dtype=float).copy()]
    flag_sum = 0
    first_flag_time = -1
    stopped_reason = "completed"
    with np.errstate(all="ignore"):
        for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float)):
            state, _lk, flag = mod.t_func(states[-1], eps_t, return_k=True, linear=False)
            state = np.asarray(state, dtype=float)
            flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
            flag_sum += flag_int
            if flag_int and first_flag_time < 0:
                first_flag_time = int(time_idx + 1)
            states.append(state)
            if not np.isfinite(state).all():
                stopped_reason = "first_nonfinite"
                break
            if flag_int:
                stopped_reason = "first_flag"
                break
    elapsed = time.perf_counter() - started
    sim = np.asarray(states, dtype=float).reshape(1, len(states), -1)
    finite_vals = sim[np.isfinite(sim)]
    first = first_nonfinite(sim, names)
    return {
        "variant": label,
        "description": description,
        "simulation_method": "manual_t_func_stop_on_first_nonfinite_or_flag",
        "all_finite": bool(np.isfinite(sim).all()),
        "simulate_flag_sum": int(flag_sum),
        "first_flag_time": first_flag_time,
        "stopped_reason": stopped_reason,
        "simulated_time_points": int(sim.shape[1]),
        "first_nonfinite_time": first["time_index"],
        "first_nonfinite_state_index": first["state_index"],
        "first_nonfinite_state": first["state_name"],
        "first_nonfinite_value": first["value"],
        "max_abs_finite": finite_float(np.max(np.abs(finite_vals))) if finite_vals.size else "",
        "n_nonfinite": int((~np.isfinite(sim)).sum()),
        "wall_seconds": round(elapsed, 6),
    }


def change_summary(label: str, original: np.ndarray, candidate: np.ndarray, shocks: list[str]) -> list[dict[str, Any]]:
    delta = candidate - original
    changed = np.argwhere(np.abs(delta) > 1e-12)
    rows: list[dict[str, Any]] = []
    for sample, time_idx, shock_idx in changed[:200]:
        rows.append(
            {
                "variant": label,
                "sample": int(sample),
                "time_index": int(time_idx),
                "shock_index": int(shock_idx),
                "shock": shocks[int(shock_idx)] if int(shock_idx) < len(shocks) else f"shock_{shock_idx}",
                "original": finite_float(original[sample, time_idx, shock_idx]),
                "candidate": finite_float(candidate[sample, time_idx, shock_idx]),
                "delta": finite_float(delta[sample, time_idx, shock_idx]),
            }
        )
    if not rows:
        rows.append({"variant": label, "sample": "", "time_index": "", "shock_index": "", "shock": "NO_CHANGE", "original": "", "candidate": "", "delta": ""})
    return rows


def make_variants(resid: np.ndarray, shocks: list[str]) -> list[tuple[str, str, np.ndarray]]:
    shock_to_idx = {shock: idx for idx, shock in enumerate(shocks)}
    variants: list[tuple[str, str, np.ndarray]] = [("original", "D144 saved residuals", resid.copy())]

    def add(label: str, description: str, func: Callable[[np.ndarray], None]) -> None:
        cand = resid.copy()
        func(cand)
        variants.append((label, description, cand))

    e_u = shock_to_idx.get("e_u")
    e_lk = shock_to_idx.get("e_lk")
    e_cbl = shock_to_idx.get("e_cbl")
    large = [idx for idx in [e_u, e_lk, e_cbl] if idx is not None]

    add("zero_e_u_t140", "zero e_u only at time 140", lambda x: x.__setitem__((0, 140, e_u), 0.0) if e_u is not None else None)
    add("half_e_u_t140", "halve e_u only at time 140", lambda x: x.__setitem__((0, 140, e_u), 0.5 * x[0, 140, e_u]) if e_u is not None else None)
    add("clip_e_u_t140_abs3", "clip e_u at time 140 to +/-3", lambda x: x.__setitem__((0, 140, e_u), np.clip(x[0, 140, e_u], -3.0, 3.0)) if e_u is not None else None)
    add("clip_e_u_t140_abs2", "clip e_u at time 140 to +/-2", lambda x: x.__setitem__((0, 140, e_u), np.clip(x[0, 140, e_u], -2.0, 2.0)) if e_u is not None else None)
    add("zero_triplet_t140", "zero e_u/e_lk/e_cbl at time 140", lambda x: [x.__setitem__((0, 140, idx), 0.0) for idx in large])
    add("clip_triplet_t140_abs3", "clip e_u/e_lk/e_cbl at time 140 to +/-3", lambda x: [x.__setitem__((0, 140, idx), np.clip(x[0, 140, idx], -3.0, 3.0)) for idx in large])
    add("clip_triplet_t140_abs2", "clip e_u/e_lk/e_cbl at time 140 to +/-2", lambda x: [x.__setitem__((0, 140, idx), np.clip(x[0, 140, idx], -2.0, 2.0)) for idx in large])
    add("scale_t140_row_075", "scale every shock at time 140 by 0.75", lambda x: x.__setitem__((0, 140, slice(None)), 0.75 * x[0, 140, :]))
    add("scale_t140_row_050", "scale every shock at time 140 by 0.50", lambda x: x.__setitem__((0, 140, slice(None)), 0.50 * x[0, 140, :]))
    add("clip_all_abs6", "clip every residual shock to +/-6", lambda x: np.copyto(x, np.clip(x, -6.0, 6.0)))
    add("clip_all_abs4", "clip every residual shock to +/-4", lambda x: np.copyto(x, np.clip(x, -4.0, 4.0)))
    add("clip_all_abs3", "clip every residual shock to +/-3", lambda x: np.copyto(x, np.clip(x, -3.0, 3.0)))
    add("clip_window_138_141_abs3", "clip shocks in rows 138-141 to +/-3", lambda x: np.copyto(x[:, 138:142, :], np.clip(x[:, 138:142, :], -3.0, 3.0)))
    return variants


def write_node_card(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    finite = result.get("finite_zero_flag_variants", [])
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D146 Node 001: B16 Shock-Domain Diagnostic Candidate",
                "",
                f"Verdict: `{result.get('verdict', 'UNKNOWN')}`",
                "",
                "Finite zero-flag variants:",
                *(f"- `{item}`" for item in finite),
                "",
                "Interpretation:",
                result.get("interpretation", "pending"),
                "",
                "Nonclaims:",
                "- these variants are diagnostic shock-domain restrictions, not final counterfactuals",
                "- no independent counterfactual replication",
                "- no source YAML/data/model edit",
                "- no publication-grade correctness claim",
                "",
            ]
        ),
        encoding="utf-8",
    )


def setup_model() -> tuple[Any, np.ndarray, np.ndarray, np.ndarray, list[str], list[str]]:
    d132 = load_module(D132_RUNNER, "d146_d132")
    d91 = d132.load_module(d132.D91_RUNNER, "d146_d91")
    d110 = d132.load_module(d132.D110_RUNNER, "d146_d110")
    wrapper, _param_names, _loaded, _raw_mode = d132.setup_wrapper(d91, d110)
    mod = wrapper.mod
    mod.name = "d146_b16_shock_domain"
    mod.path = str(OUTPUT)
    mod.debug = True
    if hasattr(mod, "pool") and mod.pool is not None:
        try:
            mod.pool.close()
        except Exception:
            pass
    if hasattr(mod, "pool"):
        delattr(mod, "pool")

    z = np.load(D144_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    names = [str(x) for x in getattr(mod, "vv", [])]
    shocks = [str(x) for x in getattr(mod, "shocks", [])]
    return mod, pars, init, resid, names, shocks


def worker_main(label: str) -> int:
    VARIANT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    out_json = VARIANT_DIR / f"{label}.json"
    attempt_json = VARIANT_DIR / f"{label}_attempt.json"
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D146",
        "mode": "worker",
        "variant": label,
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
    }
    try:
        mod, pars, init, resid, names, shocks = setup_model()
        variants = {variant_label: (description, candidate) for variant_label, description, candidate in make_variants(resid, shocks)}
        if label not in variants:
            result["status"] = "ERROR_UNKNOWN_VARIANT"
            result["known_variants"] = sorted(variants)
            return 2
        description, candidate = variants[label]
        attempt_json.write_text(
            json.dumps(
                {
                    "phase": "D146",
                    "variant": label,
                    "description": description,
                    "candidate_shape": list(candidate.shape),
                    "resid_all_finite": bool(np.isfinite(candidate).all()),
                    "attempt_written_before_simulate": True,
                },
                indent=2,
                sort_keys=True,
                default=json_default,
            )
            + "\n",
            encoding="utf-8",
        )
        row = simulate_variant(mod, pars, init, candidate, names, label, description)
        row["worker_returncode"] = 0
        row["worker_json"] = rel(out_json)
        changes = change_summary(label, resid, candidate, shocks)
        result.update(
            {
                "status": "OK",
                "summary": row,
                "change_rows": changes,
                "changed_entry_count_capped": len([item for item in changes if item.get("shock") != "NO_CHANGE"]),
            }
        )
        if row["all_finite"] and row["simulate_flag_sum"] == 0:
            np.savez_compressed(
                OUTPUT / f"d146_{label}_result_dict.npz",
                pars=pars,
                init=init,
                resid=candidate,
                flags=np.zeros((pars.shape[0],), dtype=int),
            )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["status"] = "PYTHON_EXCEPTION"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        out_json.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


def controller_run_variants(timeout_seconds: int) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    VARIANT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    summary_rows: list[dict[str, Any]] = []
    change_rows: list[dict[str, Any]] = []
    for label in VARIANT_LABELS:
        out_json = VARIANT_DIR / f"{label}.json"
        if out_json.exists():
            out_json.unlink()
        cmd = [sys.executable, str(Path(__file__).resolve()), "--worker", "--variant", label]
        started = time.time()
        try:
            proc = subprocess.run(cmd, cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_seconds, check=False)
            returncode = proc.returncode
            timed_out = False
        except subprocess.TimeoutExpired as exc:
            returncode = 124
            timed_out = True
            proc = exc
        stdout = proc.stdout if isinstance(proc.stdout, str) else (proc.stdout.decode() if proc.stdout else "")
        stderr = proc.stderr if isinstance(proc.stderr, str) else (proc.stderr.decode() if proc.stderr else "")
        (LOG_DIR / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOG_DIR / f"{label}_stderr.log").write_text(stderr, encoding="utf-8")
        elapsed = round(time.time() - started, 6)
        if out_json.exists():
            payload = json.loads(out_json.read_text(encoding="utf-8"))
            row = dict(payload.get("summary", {}))
            row.setdefault("variant", label)
            row.setdefault("description", "")
            row["worker_returncode"] = returncode
            row["worker_timed_out"] = timed_out
            row["worker_wall_seconds"] = elapsed
            row["worker_json"] = rel(out_json)
            summary_rows.append(row)
            change_rows.extend(payload.get("change_rows", []))
        else:
            summary_rows.append(
                {
                    "variant": label,
                    "description": "worker produced no JSON",
                    "all_finite": False,
                    "simulate_flag_sum": "",
                    "first_nonfinite_time": "",
                    "first_nonfinite_state_index": "",
                    "first_nonfinite_state": "WORKER_NO_JSON",
                    "first_nonfinite_value": "",
                    "max_abs_finite": "",
                    "n_nonfinite": "",
                    "wall_seconds": "",
                    "worker_returncode": returncode,
                    "worker_timed_out": timed_out,
                    "worker_wall_seconds": elapsed,
                    "worker_json": "",
                }
            )
            change_rows.append(
                {
                    "variant": label,
                    "sample": "",
                    "time_index": "",
                    "shock_index": "",
                    "shock": "WORKER_NO_JSON",
                    "original": "",
                    "candidate": "",
                    "delta": "",
                }
            )
    return summary_rows, change_rows


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", action="store_true")
    parser.add_argument("--variant", default="")
    parser.add_argument("--variant-timeout", type=int, default=180)
    args = parser.parse_args()
    if args.worker:
        if not args.variant:
            raise SystemExit("--variant is required in --worker mode")
        return worker_main(args.variant)

    started = time.time()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D146",
        "objective": "bounded residual-shock admissibility diagnostics for D144 B16 extraction",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_independent_counterfactual_replication",
            "no_final_shock_extraction_policy",
            "no_active_lamb_cbl_repair",
            "no_full_bgs_truth",
            "no_synthetic_correctness",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        missing = [rel(path) for path in [D132_RUNNER, D144_NPZ, D145_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D146_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        summary_rows, change_rows = controller_run_variants(args.variant_timeout)

        write_tsv(
            VARIANT_TSV,
            summary_rows,
            [
                "variant",
                "description",
                "all_finite",
                "simulate_flag_sum",
                "simulation_method",
                "first_flag_time",
                "stopped_reason",
                "simulated_time_points",
                "first_nonfinite_time",
                "first_nonfinite_state_index",
                "first_nonfinite_state",
                "first_nonfinite_value",
                "max_abs_finite",
                "n_nonfinite",
                "wall_seconds",
                "worker_returncode",
                "worker_timed_out",
                "worker_wall_seconds",
                "worker_json",
            ],
        )
        write_tsv(CHANGE_TSV, change_rows, ["variant", "sample", "time_index", "shock_index", "shock", "original", "candidate", "delta"])

        original = next(row for row in summary_rows if row["variant"] == "original")
        finite_zero_flag = [row["variant"] for row in summary_rows if row["all_finite"] and row["simulate_flag_sum"] == 0 and row["variant"] != "original"]
        if original["all_finite"]:
            result["verdict"] = "D146_BLOCKED_ORIGINAL_BASELINE_UNEXPECTEDLY_FINITE"
            interpretation = "The original D144 baseline did not reproduce the failure, so D146 variants are not interpretable."
        elif finite_zero_flag:
            result["verdict"] = "D146_B16_EXTRACTED_SHOCK_DOMAIN_FINITE_DIAGNOSTIC_CANDIDATE_WITH_NONCLAIMS"
            interpretation = (
                "At least one bounded residual-only diagnostic variant makes the full B16 baseline simulation finite with zero flags. "
                "This supports a next source-contract node about extracted-shock admissibility, not a final counterfactual claim."
            )
            result["next_frontier"] = "D147 source-contract review of shock extraction/admissibility and finite-baseline candidate selection before any mask counterfactual"
        else:
            result["verdict"] = "D146_B16_EXTRACTED_SHOCK_DOMAIN_REPAIR_BLOCKED_WITH_EXACT_FAILURE_LEDGER"
            interpretation = (
                "No bounded residual-only variant made the full B16 baseline simulation finite with zero flags. "
                "The next node should inspect extracted-state/OBC domain consistency rather than shock clipping."
            )
            result["next_frontier"] = "D147 extracted-state/OBC domain consistency audit"

        result.update(
            {
                "d144_npz": rel(D144_NPZ),
                "d145_result": rel(D145_RESULT),
                "variant_summary_tsv": rel(VARIANT_TSV),
                "change_summary_tsv": rel(CHANGE_TSV),
                "finite_zero_flag_variants": finite_zero_flag,
                "original_summary": original,
                "interpretation": interpretation,
                "node_card": rel(NODE_CARD),
            }
        )
        write_node_card(result)
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D146_B16_EXTRACTED_SHOCK_DOMAIN_REPAIR_BLOCKED_WITH_EXACT_FAILURE_LEDGER"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair D146 diagnostic before interpreting shock-domain evidence."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
