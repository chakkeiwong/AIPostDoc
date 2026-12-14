#!/usr/bin/env python3
"""D372 Appendix K source/model identification replay diagnostic."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d372_appendix_k_source_model_identification_replay_plan_2026_07_03.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D361_CANDIDATE = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json"
D368_DRAWS = BASE / "bgs_d368_appendix_k_full54_posterior_mechanics_dossier_2026_07_03/local_outputs/appendix_k_d368_full54_mechanics_draws.npz"
D370_DRAWS = BASE / "bgs_d370_appendix_k_block_sampler_preflight_2026_07_03/local_outputs/appendix_k_d370_block_sampler_draws.npz"
D371_PARAMETER = BASE / "bgs_d371_appendix_k_same_start_scale_geometry_classifier_2026_07_03/run/d371_parameter_geometry_comparison.tsv"
K_YAML = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml"
K_DATA = BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/BGS_est_data_appendix_k_1983q1_2019q4_d306.csv"
SOURCE_YAML = SRC / "bgs_rnk_exo.yaml"
AUTHOR_SCRIPT = SRC / "projectlib_bgs_estimation_script_raw.py"

RESULT_JSON = RUN / "d372_appendix_k_source_model_identification_replay_result.json"
BASELINE_TSV = RUN / "d372_baseline_replay.tsv"
STATE_TSV = RUN / "d372_representative_state_replay.tsv"
PROFILE_TSV = RUN / "d372_parameter_profile.tsv"
PROFILE_SUMMARY_TSV = RUN / "d372_parameter_profile_summary.tsv"
SOURCE_ANCHOR_TSV = RUN / "d372_source_anchor_map.tsv"
FAMILY_TSV = RUN / "d372_family_replay_summary.tsv"
ROUTE_TSV = RUN / "d372_route_matrix.tsv"
MANIFEST_TSV = RUN / "d372_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d372_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d372.md"
NODE_CARD = NODE_DIR / "d372_node_appendix_k_source_model_identification_replay.md"

SEED_NAME = "appendix_k_extended_1983q1_2019q4"
START = "1983-01-01"
END = "2019-10-01"
PROFILE_STEPS = [-2.0, -1.0, -0.5, 0.5, 1.0, 2.0]
SUPPORT_EPS = 1e-9
TOP_PERSISTENT_N = 16
MANDATORY_PROFILE = [
    "lamb_cbl",
    "LEV",
    "theta",
    "pac",
    "rho_cbl",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
    "sig_c",
    "sig_l",
    "rho_z",
]

ROLE_HINTS = {
    "sig_c": ("consumption_or_preference_shock_scale", ["sig_c", "eps_c", "Cons"]),
    "sig_l": ("labor_supply_shock_scale", ["sig_l", "eps_l", "Lab"]),
    "tpr_beta": ("steady_state_discount_or_growth_transform", ["tpr_beta", "beta", "trend"]),
    "phiss": ("investment_adjustment_or_physical_capital_scale", ["phiss", "phi", "Inv", "q"]),
    "i_p": ("price_indexation", ["i_p", "Infl", "Pi"]),
    "i_w": ("wage_indexation", ["i_w", "Wage", "w"]),
    "zeta_p": ("price_calvo_stickiness", ["zeta_p", "Infl", "Pi"]),
    "psi": ("investment_or_utilization_elasticity", ["psi", "Inv", "q"]),
    "phi_pi": ("monetary_policy_inflation_response", ["phi_pi", "FFR", "Infl"]),
    "rho_gz": ("technology_growth_persistence", ["rho_gz", "trend", "GDP"]),
    "rootb1": ("qe_bond_root_persistence", ["rootb1", "rho_qe_b1", "CB_Bonds_10Y"]),
    "rootb2": ("qe_bond_root_persistence", ["rootb2", "rho_qe_b2", "CB_Bonds_10Y"]),
    "rootk1": ("qe_loan_root_persistence", ["rootk1", "rho_qe_k1", "CB_Loans"]),
    "rootk2": ("qe_loan_root_persistence", ["rootk2", "rho_qe_k2", "CB_Loans"]),
    "mu_w": ("wage_markup_ma_component", ["mu_w", "Wage"]),
    "theta": ("banker_survival_admissibility", ["theta", "NU_CBL", "LEV"]),
    "lamb_cbl": ("central_bank_liquidity_effect", ["lamb_cbl", "CBL", "NU_CBL"]),
    "LEV": ("bank_leverage_steady_state", ["LEV", "GZSpread", "N_Y", "D_Y"]),
    "pac": ("investment_adjustment_boundary", ["pac", "Inv", "q"]),
    "rho_cbl": ("cbl_process_persistence", ["rho_cbl", "CBL", "NU_CBL"]),
    "rho_z": ("technology_persistence_near_unit_root", ["rho_z", "GDP", "trend"]),
}


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def safe_float(value: Any, default: float = math.nan) -> float:
    try:
        if value in {None, ""}:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def load_candidate() -> tuple[list[str], np.ndarray]:
    payload = json.loads(D361_CANDIDATE.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def load_draws(path: Path) -> tuple[list[str], np.ndarray, np.ndarray, np.ndarray]:
    npz = np.load(path, allow_pickle=True)
    return (
        [str(x) for x in npz["parameter_names"].tolist()],
        np.asarray(npz["draws"], dtype=float),
        np.asarray(npz["lprobs"], dtype=float),
        np.asarray(npz["chain_seeds"], dtype=int),
    )


def setup_appendix_k_model() -> tuple[Any, pd.DataFrame]:
    d309 = load_module(D309_SCRIPT, "d372_d309")
    d309.RUN = RUN
    d309.install_pydsge_shims()
    from pydsge import DSGE

    mod = DSGE.read(str(K_YAML))
    data = d309.read_bgs_data(K_DATA)
    zlb = float(mod.get_par("elb_level"))
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start=START, end=END)
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        if obs in mod.observables:
            idx = mod.observables.index(obs)
            obs_cov[idx, idx] /= 1e1
    mod.filter.R = obs_cov
    return mod, loaded


def evaluate(mod: Any, vector: np.ndarray) -> dict[str, Any]:
    out: dict[str, Any] = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": ""}
    try:
        out["lprior"] = float(mod.lprior(vector))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"lprior {type(exc).__name__}: {exc}; "
    try:
        out["llike"] = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"llike {type(exc).__name__}: {exc}; "
    try:
        out["lprob"] = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"lprob {type(exc).__name__}: {exc}; "
    out["all_finite"] = bool(np.isfinite([out["lprior"], out["llike"], out["lprob"]]).all())
    return out


def bounds_for(mod: Any, ndim: int) -> list[tuple[float, float]]:
    raw = getattr(mod, "fdict", {}).get("prior_bounds", None)
    if raw is None:
        return [(-math.inf, math.inf)] * ndim
    arr = np.asarray(raw, dtype=float)
    if arr.shape == (2, ndim):
        return [(float(arr[0, i]), float(arr[1, i])) for i in range(ndim)]
    if arr.shape == (ndim, 2):
        return [(float(arr[i, 0]), float(arr[i, 1])) for i in range(ndim)]
    return [(-math.inf, math.inf)] * ndim


def clip_to_bounds(value: float, lower: float, upper: float) -> float:
    out = value
    if math.isfinite(lower):
        out = max(out, lower + SUPPORT_EPS)
    if math.isfinite(upper):
        out = min(out, upper - SUPPORT_EPS)
    return out


def vector_values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


def source_guard(names: list[str], vector: np.ndarray) -> tuple[bool, str]:
    d356 = load_module(D356_SCRIPT, "d372_d356")
    return d356.source_guard(names, vector)


def select_representative_states(
    diagnostic: str,
    names: list[str],
    chains: np.ndarray,
    lprobs: np.ndarray,
    seeds: np.ndarray,
    center: np.ndarray,
    families: dict[str, str],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    family_names = sorted(set(families.values()))
    for chain_idx, seed in enumerate(seeds.tolist()):
        lp = lprobs[chain_idx]
        choices = [
            ("high_lprob", int(np.argmax(lp))),
            ("median_lprob", int(np.argsort(lp)[len(lp) // 2])),
            ("low_lprob", int(np.argmin(lp))),
        ]
        for label, draw_idx in choices:
            vector = chains[chain_idx, draw_idx].copy()
            diff = vector - center
            family_norms = {}
            for family in family_names:
                idxs = [idx for idx, name in enumerate(names) if families.get(name) == family]
                if idxs:
                    family_norms[family] = float(np.linalg.norm(diff[idxs]))
            rows.append(
                {
                    "diagnostic": diagnostic,
                    "chain_seed": int(seed),
                    "draw_index": draw_idx,
                    "selection": label,
                    "vector": vector,
                    "stored_lprob": float(lp[draw_idx]),
                    "max_family_norm": max(family_norms.values()) if family_norms else math.nan,
                    "max_family": max(family_norms, key=family_norms.get) if family_norms else "none",
                    "family_norms": family_norms,
                }
            )
    return rows


def replay_states(mod: Any, names: list[str], center: np.ndarray, base: dict[str, Any], selected: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for item in selected:
        vector = item["vector"]
        guard_ok, guard_issues = source_guard(names, vector)
        comp = evaluate(mod, vector) if guard_ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
        vals = vector_values(names, vector)
        rows.append(
            {
                "diagnostic": item["diagnostic"],
                "chain_seed": item["chain_seed"],
                "draw_index": item["draw_index"],
                "selection": item["selection"],
                "source_guard_ok": guard_ok,
                "source_guard_issues": guard_issues,
                "stored_lprob": item["stored_lprob"],
                "replayed_lprior": comp["lprior"],
                "replayed_llike": comp["llike"],
                "replayed_lprob": comp["lprob"],
                "replayed_all_finite": comp["all_finite"],
                "gain_vs_d361_lprior": comp["lprior"] - base["lprior"] if comp["all_finite"] else math.nan,
                "gain_vs_d361_llike": comp["llike"] - base["llike"] if comp["all_finite"] else math.nan,
                "gain_vs_d361_lprob": comp["lprob"] - base["lprob"] if comp["all_finite"] else math.nan,
                "rootb_gap": abs(vals["rootb1"] - vals["rootb2"]),
                "rootk_gap": abs(vals["rootk1"] - vals["rootk2"]),
                "max_family_norm": item["max_family_norm"],
                "max_family": item["max_family"],
                "family_norms_json": json.dumps(item["family_norms"], sort_keys=True),
                "error": comp.get("error", ""),
            }
        )
    return rows


def profile_targets(d371_rows: list[dict[str, str]]) -> list[str]:
    persistent = [
        row
        for row in d371_rows
        if row.get("classification_hint") == "persistent_chain_separation"
    ]
    persistent.sort(key=lambda row: safe_float(row.get("d370_rhat")), reverse=True)
    out: list[str] = []
    for row in persistent:
        name = row["parameter"]
        if name not in out:
            out.append(name)
        if len(out) >= TOP_PERSISTENT_N:
            break
    for name in MANDATORY_PROFILE:
        if name not in out:
            out.append(name)
    return out


def profile_parameters(mod: Any, names: list[str], center: np.ndarray, base: dict[str, Any], targets: list[str]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    bounds = bounds_for(mod, len(names))
    rows: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    for name in targets:
        if name not in names:
            continue
        idx = names.index(name)
        lower, upper = bounds[idx]
        center_value = float(center[idx])
        if math.isfinite(lower) and math.isfinite(upper) and upper > lower:
            step = min(0.03 * (upper - lower), 0.35 * max(abs(center_value), 0.05))
        else:
            step = 0.08 * max(abs(center_value), 0.05)
        step = max(step, 1e-5)
        finite_gains: list[float] = []
        finite_llike_gains: list[float] = []
        finite_lprior_gains: list[float] = []
        for multiplier in PROFILE_STEPS:
            vector = center.copy()
            proposed = clip_to_bounds(center_value + multiplier * step, lower, upper)
            vector[idx] = proposed
            guard_ok, guard_issues = source_guard(names, vector)
            comp = evaluate(mod, vector) if guard_ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
            gain = comp["lprob"] - base["lprob"] if comp["all_finite"] else math.nan
            llike_gain = comp["llike"] - base["llike"] if comp["all_finite"] else math.nan
            lprior_gain = comp["lprior"] - base["lprior"] if comp["all_finite"] else math.nan
            if math.isfinite(gain):
                finite_gains.append(gain)
                finite_llike_gains.append(llike_gain)
                finite_lprior_gains.append(lprior_gain)
            rows.append(
                {
                    "parameter": name,
                    "parameter_index": idx,
                    "multiplier": multiplier,
                    "center_value": center_value,
                    "trial_value": proposed,
                    "step": step,
                    "lower_bound": lower,
                    "upper_bound": upper,
                    "source_guard_ok": guard_ok,
                    "source_guard_issues": guard_issues,
                    "lprior": comp["lprior"],
                    "llike": comp["llike"],
                    "lprob": comp["lprob"],
                    "gain_vs_d361_lprior": lprior_gain,
                    "gain_vs_d361_llike": llike_gain,
                    "gain_vs_d361_lprob": gain,
                    "all_finite": comp["all_finite"],
                    "error": comp.get("error", ""),
                }
            )
        max_gain = max(finite_gains) if finite_gains else math.nan
        min_gain = min(finite_gains) if finite_gains else math.nan
        span = max_gain - min_gain if finite_gains else math.nan
        comparable_count = sum(1 for gain in finite_gains if gain >= -1.0)
        flat_count = sum(1 for gain in finite_gains if abs(gain) <= 0.5)
        summary_rows.append(
            {
                "parameter": name,
                "parameter_index": idx,
                "finite_points": len(finite_gains),
                "max_gain_vs_d361_lprob": max_gain,
                "min_gain_vs_d361_lprob": min_gain,
                "gain_span": span,
                "comparable_points_gain_ge_minus1": comparable_count,
                "flat_points_abs_gain_le_0_5": flat_count,
                "max_gain_vs_d361_llike": max(finite_llike_gains) if finite_llike_gains else math.nan,
                "min_gain_vs_d361_llike": min(finite_llike_gains) if finite_llike_gains else math.nan,
                "max_gain_vs_d361_lprior": max(finite_lprior_gains) if finite_lprior_gains else math.nan,
                "min_gain_vs_d361_lprior": min(finite_lprior_gains) if finite_lprior_gains else math.nan,
                "profile_class": classify_profile(finite_gains),
            }
        )
    return rows, summary_rows


def classify_profile(gains: list[float]) -> str:
    if not gains:
        return "nonfinite_profile"
    comparable = sum(1 for gain in gains if gain >= -1.0)
    flat = sum(1 for gain in gains if abs(gain) <= 0.5)
    max_gain = max(gains)
    min_gain = min(gains)
    if comparable >= 3 or flat >= 2:
        return "locally_flat_or_comparable"
    if max_gain > 0.5:
        return "d361_not_local_peak"
    if min_gain < -5.0 and comparable == 0:
        return "locally_sharp"
    return "moderate_curvature"


def source_anchor_rows(targets: list[str]) -> list[dict[str, Any]]:
    paths = [("appendix_k_yaml", K_YAML), ("source_yaml", SOURCE_YAML), ("author_script", AUTHOR_SCRIPT)]
    lines_by_path = {
        label: path.read_text(encoding="utf-8", errors="ignore").splitlines()
        for label, path in paths
        if path.exists()
    }
    rows: list[dict[str, Any]] = []
    for name in targets:
        role, hints = ROLE_HINTS.get(name, ("unknown_role", [name]))
        patterns = [name] + [hint for hint in hints if hint != name]
        hit_count = 0
        for label, lines in lines_by_path.items():
            for line_no, line in enumerate(lines, start=1):
                stripped = line.strip()
                for pattern in patterns:
                    if re.search(rf"(?<![A-Za-z0-9_]){re.escape(pattern)}(?![A-Za-z0-9_])", stripped):
                        hit_count += 1
                        rows.append(
                            {
                                "parameter": name,
                                "role_hint": role,
                                "source": label,
                                "line": line_no,
                                "matched_token": pattern,
                                "text": stripped[:240],
                            }
                        )
                        break
                if hit_count >= 12:
                    break
        if hit_count == 0:
            rows.append(
                {
                    "parameter": name,
                    "role_hint": role,
                    "source": "none",
                    "line": "",
                    "matched_token": "",
                    "text": "no local source/YAML anchor found by token search",
                }
            )
    return rows


def family_replay_rows(state_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = {}
    for row in state_rows:
        grouped.setdefault(row["max_family"], []).append(row)
    out: list[dict[str, Any]] = []
    for family, rows in sorted(grouped.items()):
        gains = [safe_float(row["gain_vs_d361_lprob"]) for row in rows if safe_float(row["gain_vs_d361_lprob"]) == safe_float(row["gain_vs_d361_lprob"])]
        out.append(
            {
                "max_family": family,
                "state_count": len(rows),
                "finite_state_count": len(gains),
                "best_gain_vs_d361_lprob": max(gains) if gains else math.nan,
                "median_gain_vs_d361_lprob": float(np.median(gains)) if gains else math.nan,
                "worst_gain_vs_d361_lprob": min(gains) if gains else math.nan,
                "near_comparable_state_count_gain_ge_minus1": sum(1 for gain in gains if gain >= -1.0),
            }
        )
    return out


def classify_route(state_rows: list[dict[str, Any]], profile_summary: list[dict[str, Any]], family_rows: list[dict[str, Any]]) -> dict[str, str]:
    finite_states = [row for row in state_rows if str(row.get("replayed_all_finite")).lower() == "true" or row.get("replayed_all_finite") is True]
    gains = [safe_float(row.get("gain_vs_d361_lprob")) for row in finite_states]
    near_comparable_states = sum(1 for gain in gains if gain >= -1.0)
    uniformly_worse = bool(gains) and max(gains) < -3.0
    profile_flat = sum(1 for row in profile_summary if row["profile_class"] == "locally_flat_or_comparable")
    profile_better = sum(1 for row in profile_summary if row["profile_class"] == "d361_not_local_peak")
    profile_sharp = sum(1 for row in profile_summary if row["profile_class"] == "locally_sharp")
    families_with_comparable = sum(1 for row in family_rows if safe_float(row.get("near_comparable_state_count_gain_ge_minus1")) > 0)
    evidence = (
        f"finite_states={len(finite_states)}/{len(state_rows)}; "
        f"best_state_gain={max(gains) if gains else math.nan:.6g}; "
        f"median_state_gain={float(np.median(gains)) if gains else math.nan:.6g}; "
        f"near_comparable_states={near_comparable_states}; "
        f"profile_flat={profile_flat}; profile_better={profile_better}; profile_sharp={profile_sharp}; "
        f"families_with_comparable_states={families_with_comparable}"
    )
    if profile_better >= 2:
        return {
            "route": "local_mode_candidate_before_sampler",
            "status": "bounded_mode_refinement_next",
            "evidence": evidence,
            "next_action": "Patch D373 bounded mode/profile refinement around D361 before any posterior sampler claim.",
            "nonclaim": "D372 found better profile directions but not a mode or posterior.",
        }
    if uniformly_worse and profile_sharp >= max(4, len(profile_summary) // 3):
        return {
            "route": "sampler_drift_from_sharp_d361_next",
            "status": "local_mode_centered_sampler_next",
            "evidence": evidence,
            "next_action": "Patch D373 local-mode-centered sampler with tighter transformed starts; do not report ridge yet.",
            "nonclaim": "D372 rejects ridge report as premature; no posterior validity.",
        }
    if near_comparable_states >= 3 or profile_flat >= max(5, len(profile_summary) // 4) or families_with_comparable >= 3:
        return {
            "route": "ridge_supported_source_model_audit_next",
            "status": "ridge_supported_report_and_source_audit_next",
            "evidence": evidence,
            "next_action": "Patch D373 source/model identification report insert and, if needed, a focused source-anchor repair node.",
            "nonclaim": "ridge support is diagnostic, not proof of non-identification or paper error.",
        }
    return {
        "route": "mixed_replay_profile_evidence_next",
        "status": "targeted_debug_next",
        "evidence": evidence,
        "next_action": "Patch D373 targeted debug for the sharpest and flattest families separately.",
        "nonclaim": "mixed replay/profile evidence only; no final Appendix K claim.",
    }


def write_markdown(route: dict[str, str], state_rows: list[dict[str, Any]], profile_summary: list[dict[str, Any]]) -> None:
    best_states = sorted(
        [row for row in state_rows if math.isfinite(safe_float(row.get("gain_vs_d361_lprob")))],
        key=lambda row: safe_float(row.get("gain_vs_d361_lprob")),
        reverse=True,
    )[:8]
    profile_top = sorted(profile_summary, key=lambda row: safe_float(row.get("max_gain_vs_d361_lprob")), reverse=True)[:12]
    PHASE_RESULT.write_text(
        "# D372 Phase Result: Appendix K Source/Model Identification Replay\n\n"
        "Date: 2026-07-03 HKT\n\n"
        "Verdict: `D372_APPENDIX_K_REPLAY_PROFILE_ROUTE_READY`\n\n"
        "D372 replayed representative D368/D370 states and profiled selected "
        "D371 blocker parameters around the D361 Appendix K candidate. It is a "
        "bounded diagnostic, not a posterior run.\n\n"
        "## Route Decision\n\n"
        f"- Route: `{route['route']}`\n"
        f"- Status: `{route['status']}`\n"
        f"- Evidence: {route['evidence']}\n"
        f"- Next action: {route['next_action']}\n\n"
        "## Best Replayed States\n\n"
        + "\n".join(
            f"- `{row['diagnostic']}` seed `{row['chain_seed']}` `{row['selection']}`: "
            f"gain `{row['gain_vs_d361_lprob']}`, likelihood gain `{row['gain_vs_d361_llike']}`, "
            f"largest family move `{row['max_family']}`"
            for row in best_states
        )
        + "\n\n## Profile Summary\n\n"
        + "\n".join(
            f"- `{row['parameter']}`: class `{row['profile_class']}`, "
            f"max gain `{row['max_gain_vs_d361_lprob']}`, comparable points `{row['comparable_points_gain_ge_minus1']}`"
            for row in profile_top
        )
        + "\n\n## Nonclaims\n\n"
        "D372 does not certify posterior convergence, Appendix K replication, "
        "Dynare agreement, final BGS truth, paper-error proof, or committee "
        "readiness. Replayed states are diagnostic states, not posterior "
        "samples.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D372\n\n"
        "Verdict: `D372_APPENDIX_K_REPLAY_PROFILE_ROUTE_READY`.\n\n"
        f"{route['evidence']}\n\n"
        f"Route: `{route['route']}`.\n\n"
        f"Next: {route['next_action']}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D372 Node: Appendix K Source/Model Identification Replay\n\n"
        f"Route: `{route['route']}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])):
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D372",
        "objective": "Appendix K source/model identification replay",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": ["no_mcmc", "no_posterior_convergence", "no_appendix_k_replication", "no_final_bgs_truth"],
    }
    try:
        required = [PLAN, D309_SCRIPT, D356_SCRIPT, D361_CANDIDATE, D368_DRAWS, D370_DRAWS, D371_PARAMETER, K_YAML, K_DATA]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        names, center = load_candidate()
        names368, chains368, lprobs368, seeds368 = load_draws(D368_DRAWS)
        names370, chains370, lprobs370, seeds370 = load_draws(D370_DRAWS)
        if names != names368 or names != names370:
            raise RuntimeError("candidate/draw parameter ordering mismatch")
        d371_rows = read_tsv(D371_PARAMETER)
        families = {row["parameter"]: row.get("family", "other") for row in d371_rows}
        mod, loaded = setup_appendix_k_model()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("model prior_names do not match D361 candidate names")
        base_guard_ok, base_guard_issues = source_guard(names, center)
        base = evaluate(mod, center) if base_guard_ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{base_guard_issues}"}
        vals = vector_values(names, center)
        baseline = {
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "source_guard_ok": base_guard_ok,
            "source_guard_issues": base_guard_issues,
            "lprior": base["lprior"],
            "llike": base["llike"],
            "lprob": base["lprob"],
            "all_finite": base["all_finite"],
            "rootb_gap": abs(vals["rootb1"] - vals["rootb2"]),
            "rootk_gap": abs(vals["rootk1"] - vals["rootk2"]),
        }
        write_tsv(BASELINE_TSV, [baseline], list(baseline.keys()))
        if not base["all_finite"]:
            raise RuntimeError(f"D361 baseline not finite: {base.get('error', '')}")
        selected = []
        selected.extend(select_representative_states("D368", names, chains368, lprobs368, seeds368, center, families))
        selected.extend(select_representative_states("D370", names, chains370, lprobs370, seeds370, center, families))
        state_rows = replay_states(mod, names, center, base, selected)
        targets = profile_targets(d371_rows)
        profile_rows, profile_summary = profile_parameters(mod, names, center, base, targets)
        anchor_rows = source_anchor_rows(targets)
        family_rows = family_replay_rows(state_rows)
        route = classify_route(state_rows, profile_summary, family_rows)
        write_tsv(STATE_TSV, state_rows, list(state_rows[0].keys()))
        write_tsv(PROFILE_TSV, profile_rows, list(profile_rows[0].keys()))
        write_tsv(PROFILE_SUMMARY_TSV, profile_summary, list(profile_summary[0].keys()))
        write_tsv(SOURCE_ANCHOR_TSV, anchor_rows, list(anchor_rows[0].keys()))
        write_tsv(FAMILY_TSV, family_rows, list(family_rows[0].keys()) if family_rows else ["max_family"])
        write_tsv(ROUTE_TSV, [{**route, "phase": "D372"}], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
        write_markdown(route, state_rows, profile_summary)
        result.update(
            {
                "verdict": "D372_APPENDIX_K_REPLAY_PROFILE_ROUTE_READY",
                "elapsed_seconds": time.time() - started,
                "baseline": baseline,
                "profile_target_count": len(targets),
                "profile_targets": targets,
                "route": route,
                "artifacts": {
                    "baseline": rel(BASELINE_TSV),
                    "state_replay": rel(STATE_TSV),
                    "profile": rel(PROFILE_TSV),
                    "profile_summary": rel(PROFILE_SUMMARY_TSV),
                    "source_anchors": rel(SOURCE_ANCHOR_TSV),
                    "family_replay": rel(FAMILY_TSV),
                    "route": rel(ROUTE_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_readout": rel(SENIOR_READOUT),
                },
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D372_APPENDIX_K_SOURCE_MODEL_IDENTIFICATION_REPLAY_BLOCKED",
                "elapsed_seconds": time.time() - started,
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-24:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("baseline", BASELINE_TSV),
        ("state_replay", STATE_TSV),
        ("profile", PROFILE_TSV),
        ("profile_summary", PROFILE_SUMMARY_TSV),
        ("source_anchor", SOURCE_ANCHOR_TSV),
        ("family_replay", FAMILY_TSV),
        ("route", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("node_card", NODE_CARD),
        ("result_json", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    result["artifact_manifest"] = rel(MANIFEST_TSV)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

