#!/usr/bin/env python3
"""D339 same-object OBC approximation-error bound after D338."""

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
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d339_same_object_obc_approximation_error_bound_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D333 = BASE / "bgs_d333_true_prefix_boundary_regime_diagnostic_2026_07_02"
D333_BOUNDARY = D333 / "run/d333_prefix_boundary_summary.tsv"
D333_PATH = D333 / "run/d333_path_summary.tsv"
D333_H101 = D333 / "run/generated_mods/d333_lag_aware_base_h101/Output/d333_active_lambda_same_parameter_results.mat"
D333_H102_PERIODIC = D333 / "run/generated_mods/d333_lag_aware_periodic_true_h102/Output/d333_active_lambda_same_parameter_results.mat"
D333_H185_PERIODIC = D333 / "run/generated_mods/d333_lag_aware_periodic_true_h185/Output/d333_active_lambda_same_parameter_results.mat"
D336 = BASE / "bgs_d336_full_path_obc_semantic_boundary_audit_2026_07_02"
D336_GATE = D336 / "run/d336_gate_classification.tsv"
D336_TIMELINE = D336 / "run/d336_obc_boundary_timeline.tsv"
D338 = BASE / "bgs_d338_same_object_obc_initial_state_and_shock_unit_audit_2026_07_02"
D338_GATE = D338 / "run/d338_gate_classification.tsv"

RESULT_JSON = RUN / "d339_same_object_obc_approximation_error_bound_result.json"
MANIFEST_JSON = RUN / "d339_run_manifest.json"
VARIABLE_TSV = RUN / "d339_variable_error_bound.tsv"
HEADLINE_TSV = RUN / "d339_headline_error_ratios.tsv"
BOUNDARY_TSV = RUN / "d339_boundary_timeline.tsv"
GATE_TSV = RUN / "d339_gate_classification.tsv"
GAP_LEDGER = PKG / "d339_gap_ledger_update.md"
PHASE_RESULT = PKG / "d339_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d339.md"
NODE_CARD = NODE_DIR / "d339_node_001_same_object_obc_approximation_error_bound.md"

STRICT_TOL = 1e-6
COMMON_TOL = 1e-2
HEADLINE_TOL = 1e-3
RATIO_TOL = 0.05
HEADLINES = {"y", "c", "i", "Pi", "rn", "r", "GDP", "Cons", "Inv", "Infl", "GZSpread", "CBL", "w", "c_r", "i_f", "cf_r"}


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    if isinstance(obj, Path):
        return rel(obj)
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


def fnum(value: Any, default: float = math.nan) -> float:
    try:
        v = float(value)
    except Exception:
        return default
    return v if math.isfinite(v) else default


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


def setup_pydsge() -> tuple[Any, np.ndarray]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d339_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    state = np.asarray(init[0], dtype=float).copy()
    path = []
    for eps_t in np.asarray(resid[0], dtype=float):
        out = mod.t_func(state, eps_t, return_k=False, linear=False)
        if isinstance(out, tuple):
            out = out[0]
        state = np.asarray(out, dtype=float)
        path.append(state.copy())
    return mod, np.asarray(path, dtype=float)


def mat_names(value: Any) -> list[str]:
    arr = np.asarray(value)
    if arr.ndim == 0:
        return [str(arr.item())]
    return [str(x.item() if hasattr(x, "item") else x) for x in arr.reshape(-1)]


def normalize_path_array(value: Any, n_endo: int) -> np.ndarray:
    arr = np.asarray(value, dtype=float)
    if arr.ndim == 1:
        if arr.size == n_endo:
            return arr.reshape(1, n_endo)
        if n_endo and arr.size % n_endo == 0:
            return arr.reshape(-1, n_endo)
        return np.atleast_2d(arr)
    return arr


def load_dynare(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    data = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
    m = data["M_"]
    oo = data["oo_"]
    names = mat_names(m.endo_names)
    piecewise = normalize_path_array(oo.occbin.simul.piecewise, len(names))
    return names, piecewise, {"mat_path": rel(path), "sha256": sha256(path), "rows": int(piecewise.shape[0]), "cols": int(piecewise.shape[1]), "finite": bool(np.isfinite(piecewise).all())}


def compare_paths(pyd_names: list[str], pyd_path: np.ndarray, dyn_names: list[str], dyn_path: np.ndarray, label: str) -> list[dict[str, Any]]:
    dyn_pos = {name: idx for idx, name in enumerate(dyn_names)}
    rows: list[dict[str, Any]] = []
    horizon = min(pyd_path.shape[0], dyn_path.shape[0])
    for p_idx, name in enumerate(pyd_names):
        if name.endswith("_lag") or name not in dyn_pos:
            continue
        p = np.asarray(pyd_path[:horizon, p_idx], dtype=float)
        d = np.asarray(dyn_path[:horizon, dyn_pos[name]], dtype=float)
        diff = p - d
        absdiff = np.abs(diff)
        max_idx = int(np.nanargmax(absdiff)) if absdiff.size else -1
        max_abs = float(np.nanmax(absdiff)) if absdiff.size else math.nan
        pyd_scale = float(np.nanmax(np.abs(p))) if p.size else math.nan
        dyn_scale = float(np.nanmax(np.abs(d))) if d.size else math.nan
        denom = max(1e-12, pyd_scale)
        ratio = max_abs / denom if math.isfinite(max_abs) and math.isfinite(denom) else math.nan
        rows.append(
            {
                "comparison_label": label,
                "variable": name,
                "headline": name in HEADLINES,
                "horizon": horizon,
                "max_abs_diff": finite_float(max_abs),
                "max_abs_diff_period": max_idx + 1 if max_idx >= 0 else "",
                "rms_diff": finite_float(np.sqrt(np.nanmean(diff * diff))),
                "last_diff": finite_float(diff[-1]),
                "pydsge_max_abs_scale": finite_float(pyd_scale),
                "dynare_max_abs_scale": finite_float(dyn_scale),
                "error_to_pydsge_scale_ratio": finite_float(ratio),
                "strict_match_1e_6": bool(math.isfinite(max_abs) and max_abs <= STRICT_TOL),
                "common_match_1e_2": bool(math.isfinite(max_abs) and max_abs <= COMMON_TOL),
                "headline_match_1e_3": bool(math.isfinite(max_abs) and max_abs <= HEADLINE_TOL) if name in HEADLINES else "",
                "ratio_pass_5pct": bool(math.isfinite(ratio) and ratio <= RATIO_TOL),
            }
        )
    rows.sort(key=lambda row: fnum(row["max_abs_diff"], -1.0), reverse=True)
    return rows


def headline_ratio_rows(variable_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out = []
    for row in variable_rows:
        if row["headline"]:
            out.append(row)
    out.sort(key=lambda row: fnum(row["error_to_pydsge_scale_ratio"], -1.0), reverse=True)
    return out


def first_row(rows: list[dict[str, str]], key: str, value: str) -> dict[str, str]:
    return next((row for row in rows if row.get(key) == value), {})


def gate_status(rows: list[dict[str, str]], check: str) -> str:
    row = first_row(rows, "check", check)
    return row.get("status", "")


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D339_FULL_PATH_APPROXIMATION_ACCEPTED":
        bottom = (
            "D339 accepts a bounded full-path approximation under the declared "
            "same-object contract. This still does not claim strict exactness."
        )
    elif verdict == "D339_PREFIX_AND_H102_BOUNDARY_ONLY_FULL_PATH_BLOCKED":
        bottom = (
            "D339 rejects full-path approximation promotion. The same-object "
            "contract is now accepted, so the remaining blocker is substantive: "
            "h101/h102 boundary-local agreement is small, but h185 diverges "
            "materially and overlaps a stronger pydsge exactness-failure window."
        )
    else:
        bottom = f"D339 ended with `{verdict}`; see result JSON."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D339 Phase Result: Same-Object OBC Approximation-Error Bound",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"Variable error table: `{rel(VARIABLE_TSV)}`.",
                f"Headline error ratios: `{rel(HEADLINE_TSV)}`.",
                f"Boundary timeline: `{rel(BOUNDARY_TSV)}`.",
                f"Gate classification: `{rel(GATE_TSV)}`.",
                "",
                "Committee wording: cite h101 prefix and h102 boundary-local agreement only as limited numerical-alignment evidence. Do not promote the h185 periodic-true full path to accepted exact-OBC or accepted-approximation evidence unless a later phase repairs the full-path gate.",
                "",
                "Nonclaims: no final BGS replication, no exact full-path OBC validation, no promotion of periodic-solution paths, no structural QE/CBL effect-size validation, no posterior/convergence claim, and no published-paper error accusation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D339 Gap Ledger Update",
                "",
                "| gap | D339 status | next action |",
                "| --- | --- | --- |",
                f"| exact OBC or accepted approximation | `{verdict}` | retain prefix-only/h102-boundary wording unless a new source-backed OBC route repairs h185 |",
                "| same-object input contract | accepted by D338 and consumed by D339 | no longer cite initial-state or shock-unit ambiguity as the main full-path blocker |",
                "| committee OBC wording | sharpened | state that full-path approximation is rejected by quantitative same-object error bounds |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D339\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text("# D339 Node 001: Same-Object OBC Approximation-Error Bound\n\n" f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n", encoding="utf-8")


def main() -> int:
    started = time.time()
    for path in [RUN / "mplconfig", RUN / "numba_cache", NODE_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D339",
        "objective": "same-object OBC approximation-error bound",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_replication",
            "no_exact_full_path_obc_validation",
            "no_periodic_solution_promotion",
            "no_structural_effect_size_validation",
            "no_posterior_convergence_claim",
            "no_paper_error_accusation",
        ],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D333_BOUNDARY, D333_PATH, D333_H101, D333_H102_PERIODIC, D333_H185_PERIODIC, D336_GATE, D336_TIMELINE, D338_GATE]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result.update({"verdict": "D339_BLOCKED_MISSING_INPUTS", "missing_inputs": missing, "blocker": "missing required inputs"})
            return 1

        d338_gate = read_tsv(D338_GATE)
        d338_authorized = gate_status(d338_gate, "same_object_error_bound_next_run_authorized") == "PASS"
        if not d338_authorized:
            result.update({"verdict": "D339_BLOCKED_D338_NOT_AUTHORIZED", "blocker": "D338 did not authorize same-object error-bound run"})
            return 1

        mod, pyd_path = setup_pydsge()
        pyd_names = [str(x) for x in mod.vv]
        h101_names, h101_path, h101_meta = load_dynare(D333_H101)
        h102_names, h102_path, h102_meta = load_dynare(D333_H102_PERIODIC)
        h185_names, h185_path, h185_meta = load_dynare(D333_H185_PERIODIC)

        h101_rows = compare_paths(pyd_names, pyd_path, h101_names, h101_path, "h101_standard_lag_aware_vs_pydsge")
        h102_rows = compare_paths(pyd_names, pyd_path, h102_names, h102_path, "h102_periodic_true_lag_aware_vs_pydsge")
        h185_rows = compare_paths(pyd_names, pyd_path, h185_names, h185_path, "h185_periodic_true_lag_aware_vs_pydsge")
        variable_rows = h101_rows + h102_rows + h185_rows
        write_tsv(VARIABLE_TSV, variable_rows, ["comparison_label", "variable", "headline", "horizon", "max_abs_diff", "max_abs_diff_period", "rms_diff", "last_diff", "pydsge_max_abs_scale", "dynare_max_abs_scale", "error_to_pydsge_scale_ratio", "strict_match_1e_6", "common_match_1e_2", "headline_match_1e_3", "ratio_pass_5pct"])
        headline_rows = headline_ratio_rows(variable_rows)
        write_tsv(HEADLINE_TSV, headline_rows, ["comparison_label", "variable", "headline", "horizon", "max_abs_diff", "max_abs_diff_period", "rms_diff", "last_diff", "pydsge_max_abs_scale", "dynare_max_abs_scale", "error_to_pydsge_scale_ratio", "strict_match_1e_6", "common_match_1e_2", "headline_match_1e_3", "ratio_pass_5pct"])

        d333_boundary = read_tsv(D333_BOUNDARY)
        d333_path = read_tsv(D333_PATH)
        d336_gate = read_tsv(D336_GATE)
        d336_timeline = read_tsv(D336_TIMELINE)
        lag_boundary = first_row(d333_boundary, "branch", "lag_aware")
        h102_path_row = next((row for row in d333_path if row.get("branch") == "lag_aware" and row.get("horizon") == "102" and row.get("tag") == "periodic_true"), {})
        h185_path_row = next((row for row in d333_path if row.get("branch") == "lag_aware" and row.get("horizon") == "185" and row.get("tag") == "periodic_true"), {})
        timeline_rows = [
            {"event": "d338_same_object_input_contract", "period": "", "status": "PASS", "evidence": rel(D338_GATE)},
            {"event": "dynare_standard_lag_aware_last_pass", "period": lag_boundary.get("last_passing_horizon", ""), "status": "PASS", "evidence": rel(D333_BOUNDARY)},
            {"event": "dynare_standard_lag_aware_first_fail", "period": lag_boundary.get("first_failing_horizon", ""), "status": "FAIL", "evidence": rel(D333_BOUNDARY)},
            {"event": "h102_periodic_true_binding_count", "period": h102_path_row.get("first_binding_period", ""), "status": "nonbinding" if h102_path_row.get("binding_count", "") in {"", "0"} else "binding", "evidence": f"binding_count={h102_path_row.get('binding_count', '')}"},
            {"event": "h185_periodic_true_binding_start", "period": h185_path_row.get("first_binding_period", ""), "status": "binding", "evidence": f"binding_count={h185_path_row.get('binding_count', '')}; last={h185_path_row.get('last_binding_period', '')}"},
        ]
        for row in d336_timeline:
            if row.get("event", "").startswith("pydsge_stronger"):
                timeline_rows.append({"event": row.get("event", ""), "period": row.get("period", ""), "status": "D336_STRONGER_EXACTNESS_DIAGNOSTIC", "evidence": row.get("interpretation", "")})
        write_tsv(BOUNDARY_TSV, timeline_rows, ["event", "period", "status", "evidence"])

        def max_abs(rows: list[dict[str, Any]], headline_only: bool = False) -> float:
            return max([fnum(row["max_abs_diff"], -math.inf) for row in rows if (not headline_only or row["headline"])] or [math.inf])

        def max_ratio(rows: list[dict[str, Any]], headline_only: bool = False) -> float:
            return max([fnum(row["error_to_pydsge_scale_ratio"], -math.inf) for row in rows if (not headline_only or row["headline"])] or [math.inf])

        h101_common = max_abs(h101_rows)
        h101_headline = max_abs(h101_rows, True)
        h102_common = max_abs(h102_rows)
        h102_headline = max_abs(h102_rows, True)
        h185_common = max_abs(h185_rows)
        h185_headline = max_abs(h185_rows, True)
        h185_headline_ratio = max_ratio(h185_rows, True)
        h185_binding_count = int(float(h185_path_row.get("binding_count", "0") or 0))
        h185_binding_start = int(float(h185_path_row.get("first_binding_period", "0") or 0))
        standard_first_fail = int(float(lag_boundary.get("first_failing_horizon", "0") or 0))
        stronger_veto = gate_status(d336_gate, "pydsge_stronger_exactness_no_material_veto") == "FAIL"
        source_semantics_veto = gate_status(d336_gate, "source_semantics_same_object_authority") == "FAIL"

        h101_accept = h101_common <= COMMON_TOL and h101_headline <= HEADLINE_TOL
        h102_boundary_accept = h102_common <= COMMON_TOL and h102_headline <= HEADLINE_TOL and h102_path_row.get("binding_count", "") in {"", "0"}
        h185_error_accept = h185_common <= COMMON_TOL and h185_headline <= HEADLINE_TOL and h185_headline_ratio <= RATIO_TOL
        h185_boundary_accept = not (standard_first_fail and h185_binding_count > 0 and h185_binding_start > standard_first_fail)
        h185_exactness_accept = not stronger_veto and not source_semantics_veto
        full_accept = h185_error_accept and h185_boundary_accept and h185_exactness_accept

        gate_rows = [
            {"check": "d338_same_object_contract_authorized", "status": "PASS" if d338_authorized else "FAIL", "evidence": rel(D338_GATE)},
            {"check": "h101_prefix_common_error", "status": "PASS" if h101_common <= COMMON_TOL else "FAIL", "evidence": f"max_common={h101_common}; tol={COMMON_TOL}"},
            {"check": "h101_prefix_headline_error", "status": "PASS" if h101_headline <= HEADLINE_TOL else "FAIL", "evidence": f"headline_max={h101_headline}; tol={HEADLINE_TOL}"},
            {"check": "h102_boundary_common_error", "status": "PASS" if h102_common <= COMMON_TOL else "FAIL", "evidence": f"max_common={h102_common}; tol={COMMON_TOL}"},
            {"check": "h102_boundary_headline_error", "status": "PASS" if h102_headline <= HEADLINE_TOL else "FAIL", "evidence": f"headline_max={h102_headline}; tol={HEADLINE_TOL}"},
            {"check": "h102_boundary_nonbinding", "status": "PASS" if h102_path_row.get("binding_count", "") in {"", "0"} else "FAIL", "evidence": f"binding_count={h102_path_row.get('binding_count', '')}"},
            {"check": "h185_full_common_error", "status": "PASS" if h185_common <= COMMON_TOL else "FAIL", "evidence": f"max_common={h185_common}; tol={COMMON_TOL}"},
            {"check": "h185_full_headline_error", "status": "PASS" if h185_headline <= HEADLINE_TOL else "FAIL", "evidence": f"headline_max={h185_headline}; tol={HEADLINE_TOL}"},
            {"check": "h185_full_headline_ratio", "status": "PASS" if h185_headline_ratio <= RATIO_TOL else "FAIL", "evidence": f"max_headline_ratio={h185_headline_ratio}; tol={RATIO_TOL}"},
            {"check": "h185_no_new_binding_spell_after_standard_failure", "status": "PASS" if h185_boundary_accept else "FAIL", "evidence": f"standard_first_fail={standard_first_fail}; h185_binding_start={h185_binding_start}; binding_count={h185_binding_count}"},
            {"check": "d336_stronger_exactness_no_material_veto", "status": "PASS" if not stronger_veto else "FAIL", "evidence": gate_status(d336_gate, "pydsge_stronger_exactness_no_material_veto")},
            {"check": "source_semantics_no_periodic_solution_veto", "status": "PASS" if not source_semantics_veto else "FAIL", "evidence": gate_status(d336_gate, "source_semantics_same_object_authority")},
            {"check": "full_path_accepted_approximation", "status": "PASS" if full_accept else "FAIL", "evidence": "requires h185 error, ratio, binding-spell, stronger-exactness, and source-semantics gates to pass"},
        ]
        write_tsv(GATE_TSV, gate_rows, ["check", "status", "evidence"])

        if full_accept:
            verdict = "D339_FULL_PATH_APPROXIMATION_ACCEPTED"
            blocker = "strict exactness remains nonclaim"
            next_action = "patch committee report to state bounded full-path approximation, retaining strict-exactness nonclaim"
        else:
            verdict = "D339_PREFIX_AND_H102_BOUNDARY_ONLY_FULL_PATH_BLOCKED"
            blocker = "h185 periodic-true full path fails same-object approximation gates"
            next_action = "patch committee report to say D338 removes input-object ambiguity but D339 rejects full-path approximation promotion"

        result.update(
            {
                "verdict": verdict,
                "blocker": blocker,
                "next_action": next_action,
                "h101_meta": h101_meta,
                "h102_meta": h102_meta,
                "h185_meta": h185_meta,
                "h101_max_common": finite_float(h101_common),
                "h101_max_headline": finite_float(h101_headline),
                "h102_max_common": finite_float(h102_common),
                "h102_max_headline": finite_float(h102_headline),
                "h185_max_common": finite_float(h185_common),
                "h185_max_headline": finite_float(h185_headline),
                "h185_max_headline_ratio": finite_float(h185_headline_ratio),
                "standard_first_fail": standard_first_fail,
                "h185_binding_start": h185_binding_start,
                "h185_binding_count": h185_binding_count,
                "h101_prefix_accepted": h101_accept,
                "h102_boundary_accepted": h102_boundary_accept,
                "h185_error_accepted": h185_error_accept,
                "h185_boundary_accepted": h185_boundary_accept,
                "h185_exactness_accepted": h185_exactness_accept,
                "variable_tsv": rel(VARIABLE_TSV),
                "headline_tsv": rel(HEADLINE_TSV),
                "boundary_tsv": rel(BOUNDARY_TSV),
                "gate_tsv": rel(GATE_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D339_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(json.dumps({"phase": "D339", "git_commit": result.get("git_commit"), "plan": rel(PLAN), "python_executable": sys.executable, "python_prefix": sys.prefix, "platform": platform.platform()}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())
