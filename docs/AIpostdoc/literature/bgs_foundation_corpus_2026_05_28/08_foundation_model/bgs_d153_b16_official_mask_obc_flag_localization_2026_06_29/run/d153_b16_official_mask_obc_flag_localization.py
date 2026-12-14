#!/usr/bin/env python3
"""D153 B16 official cumulative mask OBC flag localization."""

from __future__ import annotations

import argparse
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
OUTPUT = RUN / "output"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D151 = FOUNDATION / "bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29"
D152 = FOUNDATION / "bgs_d152_b16_official_cumulative_mask_simulation_semantics_2026_06_29"

D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D151_OUTPUT = D151 / "run/output"
D152_SEMANTICS = D152 / "run/d152_official_mask_semantics.tsv"
AUTHOR_COUNTERFACTUALS = SRC / "projectlib_counterfactuals_raw.py"
AUTHOR_ESTIMATION = SRC / "projectlib_estimation_current_pydsge_raw.py"

PYDSGE_ENGINE = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py")
PYDSGE_TOOLS = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/tools.py")
PYDSGE_ESTIMATION = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/estimation.py")

PLAN = ROOT / "docs/plans/bgs_d153_b16_official_mask_obc_flag_localization_plan_2026_06_29.md"
RESULT_JSON = RUN / "d153_b16_official_mask_obc_flag_localization_result.json"
SUMMARY_TSV = RUN / "d153_obc_flag_localization_summary.tsv"
EVENTS_TSV = RUN / "d153_obc_flag_events.tsv"
HORIZON_TSV = RUN / "d153_horizon_sensitivity.tsv"
MANIFEST_JSON = RUN / "d153_run_manifest.json"
PHASE_RESULT = PKG / "d153_phase_result.md"
GAP_LEDGER = PKG / "d153_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d153.md"
NODE_CARD = PKG / "node_cards/d153_node_001_official_mask_obc_flag_localization.md"


CONSTRAINT_FAMILIES = {
    0: "l_positive_entry_condition",
    1: "l_gt_one_entry_condition",
    2: "notional_rate_above_bound_or_relax_condition",
    3: "k_gt_one_exit_condition",
    4: "binding_condition",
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


def file_line_contains(path: Path, needle: str) -> list[int]:
    if not path.exists():
        return []
    lines: list[int] = []
    for i, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
        if needle in line:
            lines.append(i)
    return lines


def load_epsd(rank: int) -> dict[str, np.ndarray]:
    path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
    z = np.load(path)
    return {key: np.asarray(z[key]) for key in z.files}


def official_masks(mod: Any, shock_names: list[str]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = [{"name": "baseline", "mask": None, "missing": "none", "start": "none", "masked_shocks": "none"}]
    data_index = getattr(mod, "data").index
    try:
        start_2007q4 = int(data_index[:-1].slice_indexer("2007Q4", None).start or 0)
    except Exception:
        start_2007q4 = 140
    shock_to_idx = {name: idx for idx, name in enumerate(shock_names)}

    def make_mask(changes: list[tuple[str, int]]) -> tuple[np.ndarray, str]:
        mask = np.full((len(data_index) - 1, len(shock_names)), np.nan)
        missing = []
        for shock, start in changes:
            idx = shock_to_idx.get(shock)
            if idx is None:
                missing.append(shock)
            else:
                mask[start:, idx] = 0.0
        return mask, ",".join(missing)

    specs = [
        ("official_no_e_r_from_2007q4", [("e_r", start_2007q4)]),
        ("official_no_cbl", [("e_cbl", 0)]),
        ("official_no_cbl_no_qe_b", [("e_cbl", 0), ("e_qe_b", 0)]),
        ("official_no_cbl_no_qe_b_no_qe_k", [("e_cbl", 0), ("e_qe_b", 0), ("e_qe_k", 0)]),
    ]
    for name, changes in specs:
        mask, missing = make_mask(changes)
        out.append(
            {
                "name": name,
                "mask": mask,
                "missing": missing,
                "start": ",".join(f"{shock}:{start}" for shock, start in changes),
                "masked_shocks": ",".join(shock for shock, _start in changes),
            }
        )
    return out


def apply_mask(resid: np.ndarray, mask: np.ndarray | None) -> np.ndarray:
    if mask is None:
        return np.asarray(resid, dtype=float).copy()
    return np.where(np.isnan(mask), np.asarray(resid, dtype=float), np.asarray(mask, dtype=float)).reshape(resid.shape)


def raw_constraint_value(bmat: np.ndarray, bterm: np.ndarray, family: int, l_val: int, k_val: int, q: np.ndarray) -> float:
    return float(np.asarray(bmat[family, l_val, k_val]) @ np.asarray(q) + float(bterm[family, l_val, k_val]))


def constraint_margin(bmat: np.ndarray, bterm: np.ndarray, x_bar: float, family: int, l_val: int, k_val: int, q: np.ndarray) -> float:
    return raw_constraint_value(bmat, bterm, family, l_val, k_val, q) - float(x_bar)


def candidate_is_exact_solution(bmat: np.ndarray, bterm: np.ndarray, x_bar: float, l_val: int, k_val: int, q: np.ndarray) -> bool:
    # Mirrors pydsge.engine.bruite_wrapper lines 316-327.
    if l_val and constraint_margin(bmat, bterm, x_bar, 0, l_val, k_val, q) < 0:
        return False
    if l_val > 1 and constraint_margin(bmat, bterm, x_bar, 1, l_val, k_val, q) < 0:
        return False
    if constraint_margin(bmat, bterm, x_bar, 4, l_val, k_val, q) < 0:
        return False
    if constraint_margin(bmat, bterm, x_bar, 2, l_val, k_val, q) > 0:
        return False
    if k_val > 1 and constraint_margin(bmat, bterm, x_bar, 3, l_val, k_val, q) > 0:
        return False
    return True


def exact_candidate_count_and_best(
    bmat: np.ndarray,
    bterm: np.ndarray,
    x_bar: float,
    q: np.ndarray,
) -> tuple[int, str, float | str, dict[int, float | str]]:
    _families, l_max, k_max = bterm.shape
    exact_count = 0
    best_pair = ""
    best_score = math.inf
    best_margins: dict[int, float | str] = {family: "" for family in CONSTRAINT_FAMILIES}
    for l_val in range(l_max):
        for k_val in range(1, k_max):
            margins = {family: constraint_margin(bmat, bterm, x_bar, family, l_val, k_val, q) for family in CONSTRAINT_FAMILIES}
            violations = [
                max(0.0, -margins[0]) if l_val else 0.0,
                max(0.0, -margins[1]) if l_val > 1 else 0.0,
                max(0.0, -margins[4]),
                max(0.0, margins[2]),
                max(0.0, margins[3]) if k_val > 1 else 0.0,
            ]
            score = float(max(violations))
            if score < best_score:
                best_score = score
                best_pair = f"{l_val},{k_val}"
                best_margins = {family: finite_float(value) for family, value in margins.items()}
            if candidate_is_exact_solution(bmat, bterm, x_bar, l_val, k_val, q):
                exact_count += 1
    return exact_count, best_pair, finite_float(best_score), best_margins


def context_value(names: list[str], values: np.ndarray, name: str) -> float | str:
    try:
        idx = names.index(name)
    except ValueError:
        return ""
    if idx >= len(values):
        return ""
    return finite_float(values[idx])


def state_context(state_names: list[str], shock_names: list[str], state: np.ndarray, eps: np.ndarray) -> dict[str, Any]:
    return {
        "state_r": context_value(state_names, state, "r"),
        "state_rn": context_value(state_names, state, "rn"),
        "state_y": context_value(state_names, state, "y"),
        "state_pi": context_value(state_names, state, "Pi"),
        "state_excess_return_b": context_value(state_names, state, "excess_return_b"),
        "shock_e_r": context_value(shock_names, eps, "e_r"),
        "shock_e_cbl": context_value(shock_names, eps, "e_cbl"),
        "shock_e_qe_b": context_value(shock_names, eps, "e_qe_b"),
        "shock_e_qe_k": context_value(shock_names, eps, "e_qe_k"),
    }


def run_path(
    mod: Any,
    init: np.ndarray,
    resid: np.ndarray,
    par: np.ndarray,
    state_names: list[str],
    shock_names: list[str],
    rank: int,
    mask_name: str,
    horizon_label: str,
    l_max: int,
    k_max: int,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    set_ok, set_message = d149_mod.simulate_manual.__globals__["set_par_for_transition"](mod, par)
    if not set_ok:
        return (
            {
                "rank": rank,
                "mask": mask_name,
                "horizon": horizon_label,
                "l_max_arg": l_max,
                "k_max_arg": k_max,
                "set_par_ok": set_ok,
                "set_par_message": set_message,
                "path_all_finite": "",
                "flag_event_count": "",
                "flag1_count": "",
                "flag2_count": "",
                "first_flag_time_index": "",
                "first_flag_date": "",
                "first_flag_code": "",
                "first_flag_l": "",
                "first_flag_k": "",
                "max_abs_finite": "",
            },
            [],
        )
    mod.set_par(np.asarray(par, dtype=float), l_max=l_max, k_max=k_max)
    _omg, _lam, x_bar = mod.sys
    _pmat, _qmat, _pterm, _qterm, bmat, bterm = mod.precalc_mat
    data_index = getattr(mod, "data").index
    states = [np.asarray(init[0], dtype=float).copy()]
    events: list[dict[str, Any]] = []
    first_flag: dict[str, Any] | None = None
    all_finite = True
    with np.errstate(all="ignore"):
        for time_idx, eps_t in enumerate(np.asarray(resid[0], dtype=float)):
            pre_state = states[-1]
            next_state, (l_val, k_val), flag = mod.t_func(pre_state, eps_t, return_k=True, linear=False)
            next_state = np.asarray(next_state, dtype=float)
            flag_int = int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag))
            if not np.isfinite(next_state).all():
                all_finite = False
            if flag_int:
                q = np.hstack((pre_state[-(mod.dimq - mod.dimeps) :], eps_t))
                exact_count, best_pair, best_score, best_margins = exact_candidate_count_and_best(bmat, bterm, float(x_bar), q)
                returned_margins = {
                    family: finite_float(constraint_margin(bmat, bterm, float(x_bar), family, int(l_val), int(k_val), q))
                    for family in CONSTRAINT_FAMILIES
                }
                date = str(data_index[time_idx + 1]) if time_idx + 1 < len(data_index) else f"t+{time_idx + 1}"
                event = {
                    "rank": rank,
                    "mask": mask_name,
                    "horizon": horizon_label,
                    "l_max_arg": l_max,
                    "k_max_arg": k_max,
                    "time_index": int(time_idx + 1),
                    "date": date,
                    "flag_code": flag_int,
                    "returned_l": int(l_val),
                    "returned_k": int(k_val),
                    "exact_candidate_count": exact_count,
                    "best_pair": best_pair,
                    "best_violation_score": best_score,
                    "x_bar": finite_float(x_bar),
                    "path_finite_after_step": bool(np.isfinite(next_state).all()),
                    "max_abs_state_after_step": finite_float(np.max(np.abs(next_state[np.isfinite(next_state)]))) if np.isfinite(next_state).any() else "",
                    **state_context(state_names, shock_names, pre_state, eps_t),
                }
                for family, name in CONSTRAINT_FAMILIES.items():
                    event[f"returned_margin_f{family}_{name}"] = returned_margins[family]
                    event[f"best_margin_f{family}_{name}"] = best_margins[family]
                events.append(event)
                if first_flag is None:
                    first_flag = event
            states.append(next_state)
    sim = np.asarray(states, dtype=float).reshape(1, len(states), -1)
    finite_vals = sim[np.isfinite(sim)]
    summary = {
        "rank": rank,
        "mask": mask_name,
        "horizon": horizon_label,
        "l_max_arg": l_max,
        "k_max_arg": k_max,
        "effective_lks": json.dumps([int(x) for x in np.asarray(mod.lks).tolist()]),
        "set_par_ok": set_ok,
        "set_par_message": set_message,
        "path_all_finite": bool(all_finite and np.isfinite(sim).all()),
        "flag_event_count": len(events),
        "flag1_count": sum(1 for event in events if int(event["flag_code"]) == 1),
        "flag2_count": sum(1 for event in events if int(event["flag_code"]) == 2),
        "first_flag_time_index": first_flag["time_index"] if first_flag else -1,
        "first_flag_date": first_flag["date"] if first_flag else "",
        "first_flag_code": first_flag["flag_code"] if first_flag else 0,
        "first_flag_l": first_flag["returned_l"] if first_flag else "",
        "first_flag_k": first_flag["returned_k"] if first_flag else "",
        "first_exact_candidate_count": first_flag["exact_candidate_count"] if first_flag else "",
        "first_best_pair": first_flag["best_pair"] if first_flag else "",
        "first_best_violation_score": first_flag["best_violation_score"] if first_flag else "",
        "max_abs_finite": finite_float(np.max(np.abs(finite_vals))) if finite_vals.size else "",
    }
    return summary, events


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D153 Phase Result: Official Mask OBC Flag Localization",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Evidence:",
                f"- Summary table: `{rel(SUMMARY_TSV)}`.",
                f"- Flag events: `{rel(EVENTS_TSV)}`.",
                f"- Horizon sensitivity: `{rel(HORIZON_TSV)}`.",
                f"- Run manifest: `{rel(MANIFEST_JSON)}`.",
                "",
                "Nonclaims:",
                "- no final counterfactual replication",
                "- no economic effect-size interpretation",
                "- no posterior validity claim",
                "- no committee readiness",
                "- no paper-error claim",
                "- no package or source-model fix has been promoted",
                "",
                "Next nodes:",
                *(f"- {item}" for item in result.get("next_nodes", [])),
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D153 Gap Ledger Update",
                "",
                "| gap | D153 status | next action |",
                "| --- | --- | --- |",
                f"| official cumulative mask OBC flags | `{result.get('verdict')}` | see summary and event tables |",
                "| author-style finite arrays | still runtime evidence only if flags remain | do not publish effect sizes until flags are defended or repaired |",
                "| horizon/search sensitivity | diagnostic only | source-back any permanent horizon or solver interpretation before promotion |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D153",
                "",
                result.get("interpretation", ""),
                "",
                "The important distinction remains: author-style `simulate` can return finite arrays while pydsge also reports OBC no-solution flags. D153 localizes those flags; it does not convert flagged arrays into publication-grade counterfactuals.",
                "",
                "Immediate next work:",
                *(f"- {item}" for item in result.get("next_nodes", [])),
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D153 Node 001: Official Mask OBC Flag Localization",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Evidence contract boundary:",
                "- This node localizes OBC flags under source-default and bounded diagnostic horizons.",
                "- It does not authorize final counterfactual effect-size claims.",
                "",
            ]
        ),
        encoding="utf-8",
    )


d149_mod: Any


def main() -> int:
    global d149_mod
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=4)
    parser.add_argument("--diagnostic-horizons", action="store_true", default=True)
    args = parser.parse_args()
    started = time.time()
    for path in (OUTPUT,):
        path.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D153",
        "objective": "official cumulative mask OBC flag localization",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_final_counterfactual_replication",
            "no_economic_effect_size_interpretation",
            "no_posterior_validity_claim",
            "no_committee_readiness",
            "no_paper_error_claim",
            "no_package_or_source_model_fix_promoted",
        ],
    }
    try:
        required = [PLAN, D149_RUNNER, D152_SEMANTICS, AUTHOR_COUNTERFACTUALS, AUTHOR_ESTIMATION]
        missing = [rel(path) for path in required if not path.exists()]
        for rank in range(args.draws):
            epsd_path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
            if not epsd_path.exists():
                missing.append(rel(epsd_path))
        if missing:
            result["verdict"] = "D153_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            result["next_nodes"] = ["restore missing D151/D152/source artifacts before OBC flag localization"]
            write_records(result)
            return 1

        d149_mod = load_module(D149_RUNNER, "d153_d149")
        _wrapper, mod, _param_names, loaded = d149_mod.setup_wrapper(linear=False)
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        masks = official_masks(mod, shock_names)
        horizons = [("source_default_l3_k16", 3, 16), ("diagnostic_l3_k24", 3, 24), ("diagnostic_l4_k32", 4, 32)]

        manifest = {
            "phase": "D153",
            "git_commit": result["git_commit"],
            "plan": rel(PLAN),
            "python_executable": sys.executable,
            "python_prefix": sys.prefix,
            "loaded_data_shape": list(getattr(loaded, "shape", [])),
            "state_count": len(state_names),
            "shock_names": shock_names,
            "source_witnesses": {
                "author_counterfactuals": rel(AUTHOR_COUNTERFACTUALS),
                "author_counterfactuals_simulate_lines": file_line_contains(AUTHOR_COUNTERFACTUALS, ".simulate"),
                "author_counterfactuals_flag_capture_lines": file_line_contains(AUTHOR_COUNTERFACTUALS, "sim0, (l0,k0), _"),
                "author_estimation": rel(AUTHOR_ESTIMATION),
                "author_estimation_prep_estim_lines": file_line_contains(AUTHOR_ESTIMATION, "prep_estim"),
                "pydsge_engine": rel(PYDSGE_ENGINE),
                "pydsge_engine_find_lk_lines": file_line_contains(PYDSGE_ENGINE, "def find_lk"),
                "pydsge_engine_flag2_lines": file_line_contains(PYDSGE_ENGINE, "k_max reached"),
                "pydsge_tools": rel(PYDSGE_TOOLS),
                "pydsge_tools_simulate_return_lines": file_line_contains(PYDSGE_TOOLS, "return X, (LK"),
                "pydsge_estimation": rel(PYDSGE_ESTIMATION),
                "pydsge_estimation_default_lmax_lines": file_line_contains(PYDSGE_ESTIMATION, "l_max=3"),
                "pydsge_estimation_default_kmax_lines": file_line_contains(PYDSGE_ESTIMATION, "k_max=16"),
            },
            "horizons": [{"label": label, "l_max": l_max, "k_max": k_max} for label, l_max, k_max in horizons],
            "masks": [
                {
                    "name": mask_spec["name"],
                    "start": mask_spec["start"],
                    "masked_shocks": mask_spec["masked_shocks"],
                    "missing": mask_spec["missing"],
                }
                for mask_spec in masks
            ],
        }
        MANIFEST_JSON.write_text(json.dumps(manifest, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")

        summary_rows: list[dict[str, Any]] = []
        event_rows: list[dict[str, Any]] = []
        for rank in range(args.draws):
            epsd = load_epsd(rank)
            pars = np.asarray(epsd["pars"], dtype=float)
            init = np.asarray(epsd["init"], dtype=float)
            resid = np.asarray(epsd["resid"], dtype=float)
            for mask_spec in masks:
                mask_name = str(mask_spec["name"])
                masked_resid = apply_mask(resid, mask_spec["mask"])
                source_summary, source_events = run_path(
                    mod,
                    init,
                    masked_resid,
                    pars[0],
                    state_names,
                    shock_names,
                    rank,
                    mask_name,
                    horizons[0][0],
                    horizons[0][1],
                    horizons[0][2],
                )
                source_summary["mask_start"] = mask_spec["start"]
                source_summary["masked_shocks"] = mask_spec["masked_shocks"]
                summary_rows.append(source_summary)
                event_rows.extend(source_events)
                if int(source_summary["flag_event_count"] or 0) and args.diagnostic_horizons:
                    for label, l_max, k_max in horizons[1:]:
                        diag_summary, diag_events = run_path(
                            mod,
                            init,
                            masked_resid,
                            pars[0],
                            state_names,
                            shock_names,
                            rank,
                            mask_name,
                            label,
                            l_max,
                            k_max,
                        )
                        diag_summary["mask_start"] = mask_spec["start"]
                        diag_summary["masked_shocks"] = mask_spec["masked_shocks"]
                        summary_rows.append(diag_summary)
                        event_rows.extend(diag_events)
                write_tsv(
                    SUMMARY_TSV,
                    summary_rows,
                    [
                        "rank",
                        "mask",
                        "mask_start",
                        "masked_shocks",
                        "horizon",
                        "l_max_arg",
                        "k_max_arg",
                        "effective_lks",
                        "set_par_ok",
                        "set_par_message",
                        "path_all_finite",
                        "flag_event_count",
                        "flag1_count",
                        "flag2_count",
                        "first_flag_time_index",
                        "first_flag_date",
                        "first_flag_code",
                        "first_flag_l",
                        "first_flag_k",
                        "first_exact_candidate_count",
                        "first_best_pair",
                        "first_best_violation_score",
                        "max_abs_finite",
                    ],
                )
                write_tsv(
                    EVENTS_TSV,
                    event_rows,
                    [
                        "rank",
                        "mask",
                        "horizon",
                        "l_max_arg",
                        "k_max_arg",
                        "time_index",
                        "date",
                        "flag_code",
                        "returned_l",
                        "returned_k",
                        "exact_candidate_count",
                        "best_pair",
                        "best_violation_score",
                        "x_bar",
                        "path_finite_after_step",
                        "max_abs_state_after_step",
                        "state_r",
                        "state_rn",
                        "state_y",
                        "state_pi",
                        "state_excess_return_b",
                        "shock_e_r",
                        "shock_e_cbl",
                        "shock_e_qe_b",
                        "shock_e_qe_k",
                        *[f"returned_margin_f{family}_{name}" for family, name in CONSTRAINT_FAMILIES.items()],
                        *[f"best_margin_f{family}_{name}" for family, name in CONSTRAINT_FAMILIES.items()],
                    ],
                )

        horizon_rows: list[dict[str, Any]] = []
        source_keyed = {
            (row["rank"], row["mask"]): row
            for row in summary_rows
            if row["horizon"] == "source_default_l3_k16"
        }
        for (rank, mask_name), source_row in sorted(source_keyed.items()):
            for row in summary_rows:
                if row["rank"] == rank and row["mask"] == mask_name and row["horizon"] != "source_default_l3_k16":
                    horizon_rows.append(
                        {
                            "rank": rank,
                            "mask": mask_name,
                            "source_default_flag_event_count": source_row["flag_event_count"],
                            "source_default_flag2_count": source_row["flag2_count"],
                            "diagnostic_horizon": row["horizon"],
                            "diagnostic_flag_event_count": row["flag_event_count"],
                            "diagnostic_flag2_count": row["flag2_count"],
                            "diagnostic_path_all_finite": row["path_all_finite"],
                            "diagnostic_first_flag_date": row["first_flag_date"],
                            "diagnostic_first_flag_code": row["first_flag_code"],
                        }
                    )
        write_tsv(
            HORIZON_TSV,
            horizon_rows,
            [
                "rank",
                "mask",
                "source_default_flag_event_count",
                "source_default_flag2_count",
                "diagnostic_horizon",
                "diagnostic_flag_event_count",
                "diagnostic_flag2_count",
                "diagnostic_path_all_finite",
                "diagnostic_first_flag_date",
                "diagnostic_first_flag_code",
            ],
        )

        source_default_rows = [row for row in summary_rows if row["horizon"] == "source_default_l3_k16"]
        source_default_flagged = [row for row in source_default_rows if int(row["flag_event_count"] or 0) > 0]
        source_default_flag2 = [row for row in source_default_rows if int(row["flag2_count"] or 0) > 0]
        source_default_nonfinite = [row for row in source_default_rows if row["path_all_finite"] is not True]
        diagnostic_clean = [
            row
            for row in summary_rows
            if row["horizon"] != "source_default_l3_k16" and int(row["flag_event_count"] or 0) == 0 and row["path_all_finite"] is True
        ]

        if not source_default_flagged and not source_default_nonfinite:
            verdict = "D153_SOURCE_DEFAULT_OFFICIAL_MASKS_OBC_FLAG_PREFLIGHT_PASS"
            interpretation = (
                "D153 found no source-default OBC flags in the official cumulative masks. "
                "This would nominate a larger counterfactual validation node, still without final economic claims."
            )
            next_nodes = [
                "expand official-mask sample size beyond ranks 0-3",
                "compute preliminary paper-target counterfactual summaries with nonclaims",
                "prepare human-readable code/evidence chapter",
            ]
        elif source_default_flagged and diagnostic_clean and not source_default_flag2:
            verdict = "D153_DIAGNOSTIC_HORIZON_REDUCES_FLAGS_BUT_NEEDS_SOURCE_BACKING"
            interpretation = (
                "D153 localized source-default OBC approximation flags and found at least one bounded diagnostic horizon that removes flags for some rows. "
                "This is not yet a model fix: any permanent horizon change needs source or method backing before counterfactual claims."
            )
            next_nodes = [
                "audit Boehl/OBC and pydsge guidance for horizon selection in long ZLB episodes",
                "test whether a single source-defensible horizon clears all official cumulative masks",
                "document why author code ignored flags before reporting any effect sizes",
            ]
        elif source_default_flag2 or source_default_nonfinite:
            verdict = "D153_OBC_FLAGS_LOCALIZED_BUT_COUNTERFACTUAL_CLAIMS_STILL_BLOCKED"
            interpretation = (
                "D153 localized hard or persistent OBC flag behavior under source-default official cumulative masks. "
                "Because pydsge flag code 2 means no solution with k_max reached, or because finite-status fails, final counterfactual claims remain blocked."
            )
            next_nodes = [
                "inspect first flag event rows for common date/state/shock pattern",
                "audit OBC horizon and constraint formulation against Boehl/OBC references",
                "build a source-backed repair or defense node before any effect-size reporting",
            ]
        else:
            verdict = "D153_OBC_FLAGS_LOCALIZED_BUT_COUNTERFACTUAL_CLAIMS_STILL_BLOCKED"
            interpretation = (
                "D153 localized source-default OBC flags in official cumulative masks. "
                "The paths remain mechanically finite but scientifically blocked for final counterfactual claims until the approximation/no-solution flags are defended or repaired."
            )
            next_nodes = [
                "summarize first flag event rows into a human-readable OBC problem statement",
                "audit Boehl/OBC horizon guidance and pydsge examples for closest source-backed repair",
                "run one bounded repair/defense node only after the source rationale is written",
            ]

        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "source_default_rows": len(source_default_rows),
                "source_default_flagged_count": len(source_default_flagged),
                "source_default_flag2_count": len(source_default_flag2),
                "source_default_nonfinite_count": len(source_default_nonfinite),
                "event_count": len(event_rows),
                "diagnostic_clean_count": len(diagnostic_clean),
                "summary_tsv": rel(SUMMARY_TSV),
                "events_tsv": rel(EVENTS_TSV),
                "horizon_tsv": rel(HORIZON_TSV),
                "manifest_json": rel(MANIFEST_JSON),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger_update": rel(GAP_LEDGER),
                "senior_pi_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
                "next_nodes": next_nodes,
            }
        )
        write_records(result)
        return 0 if verdict != "D153_OBC_FLAG_LOCALIZATION_BLOCKED_WITH_EXACT_NEXT_NODES" else 2
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D153_OBC_FLAG_LOCALIZATION_BLOCKED_WITH_EXACT_NEXT_NODES"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_nodes"] = ["repair D153 runner before interpreting OBC flag localization"]
        write_records(result)
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
