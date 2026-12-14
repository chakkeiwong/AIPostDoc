#!/usr/bin/env python3
"""D145 one-step localization for the B16 extracted-simulation failure."""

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

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
CODE_SOURCES = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D144 = FOUNDATION / "bgs_d144_b16_extracted_simulation_stability_gate_2026_06_29"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"

D132_RUNNER = D132 / "run/d132_b16_thread_limited_long_replicate.py"
D144_NPZ = D144 / "run/output/d144_b16_one_draw_extract_simulate_arrays.npz"
SOURCE_YAML = CODE_SOURCES / "bgs_rnk_exo.yaml"
B16_YAML = D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"

RESULT_JSON = RUN / "d145_b16_transition_financial_block_localizer_result.json"
STATE_WINDOW_TSV = RUN / "d145_state_window.tsv"
TOP_STATE_TSV = RUN / "d145_top_state_magnitudes_pre_failure.tsv"
SHOCK_WINDOW_TSV = RUN / "d145_shock_window.tsv"
ONE_STEP_TSV = RUN / "d145_one_step_ablation.tsv"
SOURCE_WITNESS_TSV = RUN / "d145_source_equation_witness.tsv"
NODE_CARD = PKG / "node_cards/d145_node_001_financial_block_nonfinite_transition.md"

WATCHED_STATES = [
    "u",
    "lamb_k",
    "cbl",
    "rd",
    "rk",
    "rb",
    "excess_return_k",
    "excess_return_b",
    "lev",
    "n",
    "q",
    "kb",
    "qb",
    "bb",
    "lf",
    "keff_f",
    "capf",
    "i_f",
    "qf",
    "rkf",
    "yf",
    "cf",
    "cf_r",
    "rrf",
]
SOURCE_TOKENS = [
    "excess_return_b",
    "excess_return_k",
    "LEV*N_Y*(lev+n)",
    "rrf + u = rkf(+1)",
    "u            =",
    "lamb_k       =",
    "cbl          =",
    "NU_CBL",
    "N_Y     :",
    "D_Y     :",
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


def first_nonfinite(sim: np.ndarray, names: list[str]) -> dict[str, Any] | None:
    bad = np.argwhere(~np.isfinite(sim))
    if bad.size == 0:
        return None
    sample, time_idx, state_idx = [int(x) for x in bad[0]]
    return {
        "sample": sample,
        "time_index": time_idx,
        "state_index": state_idx,
        "state_name": names[state_idx] if state_idx < len(names) else f"state_{state_idx}",
        "value": finite_float(sim[sample, time_idx, state_idx]),
    }


def source_witness_rows(paths: list[Path]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in paths:
        if not path.exists():
            rows.append({"source_path": rel(path), "line": "", "token": "MISSING_FILE", "text": ""})
            continue
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            stripped = line.strip()
            for token in SOURCE_TOKENS:
                if token in stripped:
                    rows.append({"source_path": rel(path), "line": lineno, "token": token, "text": stripped})
                    break
    return rows


def state_window_rows(sim: np.ndarray, names: list[str], first_time: int) -> list[dict[str, Any]]:
    name_to_idx = {name: idx for idx, name in enumerate(names)}
    lo = max(0, first_time - 5)
    hi = min(sim.shape[1], first_time + 1)
    rows: list[dict[str, Any]] = []
    for t in range(lo, hi):
        for name in WATCHED_STATES:
            idx = name_to_idx.get(name)
            if idx is None:
                rows.append({"time_index": t, "state": name, "state_index": "", "value": "", "finite": "", "abs_value": "", "status": "missing_state_name"})
                continue
            value = sim[0, t, idx]
            rows.append(
                {
                    "time_index": t,
                    "state": name,
                    "state_index": idx,
                    "value": finite_float(value),
                    "finite": bool(np.isfinite(value)),
                    "abs_value": finite_float(abs(value)) if np.isfinite(value) else finite_float(value),
                    "status": "ok",
                }
            )
    return rows


def top_state_rows(sim: np.ndarray, names: list[str], time_idx: int, top_n: int = 35) -> list[dict[str, Any]]:
    x = np.asarray(sim[0, time_idx, :], dtype=float)
    finite = np.isfinite(x)
    order = np.argsort(np.where(finite, np.abs(x), -np.inf))[::-1]
    rows: list[dict[str, Any]] = []
    for rank, idx in enumerate(order[:top_n], start=1):
        rows.append(
            {
                "rank": rank,
                "time_index": time_idx,
                "state_index": int(idx),
                "state": names[idx] if idx < len(names) else f"state_{idx}",
                "value": finite_float(x[idx]),
                "abs_value": finite_float(abs(x[idx])) if np.isfinite(x[idx]) else finite_float(x[idx]),
                "finite": bool(np.isfinite(x[idx])),
            }
        )
    return rows


def shock_window_rows(resid: np.ndarray, shocks: list[str], center: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for t in range(max(0, center - 2), min(resid.shape[1], center + 3)):
        for shock_idx, shock in enumerate(shocks):
            value = resid[0, t, shock_idx]
            rows.append(
                {
                    "time_index": t,
                    "shock_index": shock_idx,
                    "shock": shock,
                    "value": finite_float(value),
                    "finite": bool(np.isfinite(value)),
                    "abs_value": finite_float(abs(value)) if np.isfinite(value) else finite_float(value),
                }
            )
    return rows


def one_step(mod: Any, state: np.ndarray, eps: np.ndarray, *, linear: bool) -> dict[str, Any]:
    with np.errstate(all="ignore"):
        out, lk, flag = mod.t_func(np.asarray(state, dtype=float).copy(), np.asarray(eps, dtype=float).copy(), return_k=True, linear=linear)
    out = np.asarray(out, dtype=float)
    bad = np.argwhere(~np.isfinite(out))
    first_bad_idx = int(bad[0][0]) if bad.size else -1
    names = [str(x) for x in getattr(mod, "vv", [])]
    return {
        "all_finite": bool(np.isfinite(out).all()),
        "flag": int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else str(flag),
        "first_bad_state_index": first_bad_idx,
        "first_bad_state": names[first_bad_idx] if first_bad_idx >= 0 and first_bad_idx < len(names) else "",
        "first_bad_value": finite_float(out[first_bad_idx]) if first_bad_idx >= 0 else "",
        "max_abs_finite": finite_float(np.nanmax(np.abs(out[np.isfinite(out)]))) if np.isfinite(out).any() else "",
        "n_nonfinite": int((~np.isfinite(out)).sum()),
    }


def ablation_rows(mod: Any, sim: np.ndarray, resid: np.ndarray, shocks: list[str], shock_time: int) -> list[dict[str, Any]]:
    base_state = np.asarray(sim[0, shock_time, :], dtype=float)
    base_eps = np.asarray(resid[0, shock_time, :], dtype=float)
    shock_to_idx = {shock: idx for idx, shock in enumerate(shocks)}

    variants: list[tuple[str, np.ndarray, bool, str]] = []
    variants.append(("baseline_nonlinear", base_eps.copy(), False, "exact D144 state[140] plus resid[140]"))
    variants.append(("baseline_linear", base_eps.copy(), True, "same input with linear=True"))
    variants.append(("zero_all_shocks", np.zeros_like(base_eps), False, "state stress test without shock row"))
    variants.append(("half_all_shocks", 0.5 * base_eps, False, "half shock row"))
    variants.append(("clip_all_abs3", np.clip(base_eps, -3.0, 3.0), False, "clip every shock to +/-3"))
    for shock in ["e_u", "e_lk", "e_cbl", "e_qe_b", "e_qe_k"]:
        eps = base_eps.copy()
        if shock in shock_to_idx:
            eps[shock_to_idx[shock]] = 0.0
        variants.append((f"zero_{shock}", eps, False, f"zero {shock} only"))
    eps = base_eps.copy()
    for shock in ["e_u", "e_lk", "e_cbl"]:
        if shock in shock_to_idx:
            eps[shock_to_idx[shock]] = 0.0
    variants.append(("zero_e_u_e_lk_e_cbl", eps, False, "zero the three large D144 shocks"))
    if shock_time > 0:
        variants.append(("previous_shock_row", np.asarray(resid[0, shock_time - 1, :], dtype=float), False, "state[140] with resid[139]"))
    if shock_time + 1 < resid.shape[1]:
        variants.append(("next_shock_row", np.asarray(resid[0, shock_time + 1, :], dtype=float), False, "state[140] with resid[141]"))
    if shock_time > 0:
        state139 = np.asarray(sim[0, shock_time - 1, :], dtype=float)
        res = one_step(mod, state139, np.asarray(resid[0, shock_time - 1, :], dtype=float), linear=False)
        res.update({"variant": "validation_state139_resid139", "linear": False, "description": "should reproduce finite D144 state[140]", "input_state_time": shock_time - 1, "input_shock_time": shock_time - 1})
        rows = [res]
    else:
        rows = []

    for variant, eps, linear, description in variants:
        res = one_step(mod, base_state, eps, linear=linear)
        res.update({"variant": variant, "linear": linear, "description": description, "input_state_time": shock_time, "input_shock_time": shock_time})
        rows.append(res)
    return rows


def write_node_card(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D145 Node 001: Financial-Block Nonfinite Transition",
                "",
                f"Verdict: `{result.get('verdict', 'UNKNOWN')}`",
                "",
                "Evidence:",
                f"- First nonfinite replay state: `{result.get('first_nonfinite', {})}`.",
                f"- One-step ablation table: `{rel(ONE_STEP_TSV)}`.",
                f"- Source equation witnesses: `{rel(SOURCE_WITNESS_TSV)}`.",
                "",
                "Interpretation:",
                result.get("interpretation", "pending"),
                "",
                "Nonclaims:",
                "- no independent counterfactual replication",
                "- no counterfactual mask readiness",
                "- no active lamb_cbl repair",
                "- no source YAML/data/model edit",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D145",
        "objective": "localize D144 B16 extracted baseline transition failure",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_independent_counterfactual_replication",
            "no_counterfactual_mask_readiness",
            "no_active_lamb_cbl_repair",
            "no_full_bgs_truth",
            "no_synthetic_correctness",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        missing = [rel(path) for path in [D132_RUNNER, D144_NPZ] if not path.exists()]
        if missing:
            result["verdict"] = "D145_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1

        d132 = load_module(D132_RUNNER, "d145_d132")
        d91 = d132.load_module(d132.D91_RUNNER, "d145_d91")
        d110 = d132.load_module(d132.D110_RUNNER, "d145_d110")
        wrapper, names, _loaded, _raw_mode = d132.setup_wrapper(d91, d110)
        mod = wrapper.mod
        mod.name = "d145_b16_transition_localizer"
        mod.path = str(RUN / "output")
        mod.debug = True
        if hasattr(mod, "pool") and mod.pool is not None:
            try:
                mod.pool.close()
            except Exception:
                pass
        if hasattr(mod, "pool"):
            delattr(mod, "pool")

        z = np.load(D144_NPZ)
        sim = np.asarray(z["sim"], dtype=float)
        resid = np.asarray(z["resid"], dtype=float)
        init = np.asarray(z["init"], dtype=float)
        raw = np.asarray(z["raw"], dtype=float)
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        first = first_nonfinite(sim, state_names)
        if first is None:
            result["verdict"] = "D145_BLOCKED_D144_ARRAYS_ALREADY_FINITE_UNEXPECTED"
            return 1
        first_time = int(first["time_index"])
        shock_time = first_time - 1

        if sim.shape[-1] != len(state_names):
            result["verdict"] = "D145_BLOCKED_STATE_NAME_DIMENSION_MISMATCH"
            result["sim_state_dim"] = int(sim.shape[-1])
            result["state_name_count"] = len(state_names)
            return 1
        if resid.shape[-1] != len(shock_names):
            result["verdict"] = "D145_BLOCKED_SHOCK_NAME_DIMENSION_MISMATCH"
            result["resid_shock_dim"] = int(resid.shape[-1])
            result["shock_name_count"] = len(shock_names)
            return 1

        witness_rows = source_witness_rows([SOURCE_YAML, B16_YAML])
        state_rows = state_window_rows(sim, state_names, first_time)
        top_rows = top_state_rows(sim, state_names, shock_time)
        shock_rows = shock_window_rows(resid, shock_names, shock_time)
        step_rows = ablation_rows(mod, sim, resid, shock_names, shock_time)

        write_tsv(SOURCE_WITNESS_TSV, witness_rows, ["source_path", "line", "token", "text"])
        write_tsv(STATE_WINDOW_TSV, state_rows, ["time_index", "state", "state_index", "value", "finite", "abs_value", "status"])
        write_tsv(TOP_STATE_TSV, top_rows, ["rank", "time_index", "state_index", "state", "value", "abs_value", "finite"])
        write_tsv(SHOCK_WINDOW_TSV, shock_rows, ["time_index", "shock_index", "shock", "value", "finite", "abs_value"])
        write_tsv(
            ONE_STEP_TSV,
            step_rows,
            [
                "variant",
                "linear",
                "description",
                "input_state_time",
                "input_shock_time",
                "all_finite",
                "flag",
                "first_bad_state_index",
                "first_bad_state",
                "first_bad_value",
                "max_abs_finite",
                "n_nonfinite",
            ],
        )

        baseline = next(row for row in step_rows if row["variant"] == "baseline_nonlinear")
        validation = next(row for row in step_rows if row["variant"] == "validation_state139_resid139")
        zero_all = next(row for row in step_rows if row["variant"] == "zero_all_shocks")
        zero_triplet = next(row for row in step_rows if row["variant"] == "zero_e_u_e_lk_e_cbl")
        linear = next(row for row in step_rows if row["variant"] == "baseline_linear")

        if baseline["all_finite"]:
            result["verdict"] = "D145_BLOCKED_ONE_STEP_REPLAY_DID_NOT_REPRODUCE_FAILURE"
            interpretation = "The one-step replay did not reproduce D144's nonfinite transition, so no repair claim is valid."
        else:
            if validation["all_finite"] and zero_all["all_finite"] and zero_triplet["all_finite"]:
                interpretation = (
                    "The saved D144 path is reproducible: state[139] plus resid[139] stays finite, "
                    "while state[140] plus resid[140] fails. Zeroing all shocks, and zeroing only "
                    "the e_u/e_lk/e_cbl episode, makes the one-step transition finite. This localizes "
                    "the first failure to the large finite shock episode interacting with the already "
                    "large time-140 financial/flexible-price state, not to a pure state-ordering mismatch."
                )
                result["verdict"] = "D145_B16_EXTRACTED_TRANSITION_FAILURE_LOCALIZED_WITH_NEXT_REPAIR_NODE"
                result["next_frontier"] = "D146 bounded shock-episode admissibility and source-contract repair before any counterfactual mask run"
            elif validation["all_finite"] and zero_all["all_finite"]:
                interpretation = (
                    "The failure is reproduced and disappears when all time-140 shocks are removed, "
                    "but the three large D144 shocks alone do not exhaust the instability. D146 should "
                    "test bounded shock-row admissibility across individual shocks before any mask run."
                )
                result["verdict"] = "D145_B16_EXTRACTED_TRANSITION_FAILURE_LOCALIZED_WITH_NEXT_REPAIR_NODE"
                result["next_frontier"] = "D146 bounded shock-row admissibility ladder"
            elif validation["all_finite"] and not zero_all["all_finite"]:
                interpretation = (
                    "The failure is reproduced, but state[140] is already dynamically inadmissible even "
                    "with zero shocks. The next node should inspect whether extracted state[140] itself "
                    "violates the nonlinear/OBC financial-block domain."
                )
                result["verdict"] = "D145_B16_EXTRACTED_TRANSITION_FAILURE_LOCALIZED_WITH_NEXT_REPAIR_NODE"
                result["next_frontier"] = "D146 extracted-state domain/admissibility repair"
            else:
                interpretation = (
                    "The replay finds instability before the D144 transition window, so the saved path "
                    "or transition mapping needs a deeper consistency audit."
                )
                result["verdict"] = "D145_B16_EXTRACTED_TRANSITION_STABILITY_BLOCKED_WITH_EXACT_REASON"
                result["next_frontier"] = "Audit saved-array and transition mapping consistency."

        result.update(
            {
                "d144_npz": rel(D144_NPZ),
                "raw_all_finite": bool(np.isfinite(raw).all()),
                "init_all_finite": bool(np.isfinite(init).all()),
                "resid_all_finite": bool(np.isfinite(resid).all()),
                "sim_shape": list(sim.shape),
                "resid_shape": list(resid.shape),
                "state_name_count": len(state_names),
                "shock_name_count": len(shock_names),
                "first_nonfinite": first,
                "shock_time_for_first_failure": shock_time,
                "baseline_replay": baseline,
                "validation_previous_step": validation,
                "zero_all_shocks": zero_all,
                "zero_large_triplet": zero_triplet,
                "linear_baseline": linear,
                "state_window_tsv": rel(STATE_WINDOW_TSV),
                "top_state_tsv": rel(TOP_STATE_TSV),
                "shock_window_tsv": rel(SHOCK_WINDOW_TSV),
                "one_step_ablation_tsv": rel(ONE_STEP_TSV),
                "source_witness_tsv": rel(SOURCE_WITNESS_TSV),
                "node_card": rel(NODE_CARD),
                "interpretation": interpretation,
            }
        )
        write_node_card(result)
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D145_B16_EXTRACTED_TRANSITION_STABILITY_BLOCKED_WITH_EXACT_REASON"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair the D145 localizer before interpreting transition stability."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
