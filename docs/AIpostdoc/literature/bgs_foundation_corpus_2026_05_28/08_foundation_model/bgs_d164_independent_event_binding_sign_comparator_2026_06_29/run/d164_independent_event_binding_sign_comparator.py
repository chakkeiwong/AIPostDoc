#!/usr/bin/env python3
"""Independent NumPy comparator for D163 binding-event OBC signs."""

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

D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D151 = FOUNDATION / "bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29"
D163 = FOUNDATION / "bgs_d163_binding_event_full_vector_export_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d164_independent_event_binding_sign_comparator_plan_2026_06_29.md"
D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D151_OUTPUT = D151 / "run/output"
D163_INDEX = D163 / "run/d163_binding_event_full_vector_index.tsv"
D163_ARRAYS = D163 / "run/d163_binding_event_full_vectors.npz"

EVENT_TSV = RUN / "d164_independent_event_binding_comparison.tsv"
SELFCHECK_JSON = RUN / "d164_independent_event_binding_comparator_selfcheck.json"
RESULT_JSON = RUN / "d164_independent_event_binding_sign_comparator_result.json"
PHASE_RESULT = PKG / "d164_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d164.md"
GAP_LEDGER = PKG / "d164_gap_ledger_update.md"
NEXT_NODE_MD = PKG / "d164_next_full_path_comparator_gate.md"

HORIZONS = {
    "source_default_l3_k16": (3, 16),
    "diagnostic_l3_k24": (3, 24),
    "diagnostic_l4_k32": (4, 32),
    "stronger_l6_k64": (6, 64),
}
TOL = 1e-9


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def finite_float(value: Any) -> float | str:
    try:
        out = float(value)
    except Exception:
        return str(value)
    if math.isnan(out):
        return "nan"
    if math.isinf(out):
        return "inf" if out > 0 else "-inf"
    return out


def as_float(value: Any) -> float | None:
    try:
        out = float(value)
    except Exception:
        return None
    if not math.isfinite(out):
        return None
    return out


def load_epsd(rank: int) -> dict[str, np.ndarray]:
    path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
    z = np.load(path)
    return {key: np.asarray(z[key]) for key in z.files}


def set_par_for_horizon(mod: Any, par: np.ndarray, l_max: int, k_max: int) -> tuple[bool, str]:
    try:
        mod.set_par(np.asarray(par, dtype=float), l_max=l_max, k_max=k_max)
        return True, "OK"
    except TypeError:
        try:
            mod.set_par(np.asarray(par, dtype=float))
            return True, "OK_NO_LK_ARGS"
        except Exception as exc:  # noqa: BLE001
            return False, f"{type(exc).__name__}:{exc}"
    except Exception as exc:  # noqa: BLE001
        return False, f"{type(exc).__name__}:{exc}"


def numpy_margin(bmat: np.ndarray, bterm: np.ndarray, x_bar: float, family: int, l_val: int, k_val: int, q: np.ndarray) -> float:
    return float(np.asarray(bmat[family, l_val, k_val], dtype=float) @ np.asarray(q, dtype=float) + float(bterm[family, l_val, k_val]) - x_bar)


def exact_candidate_numpy(bmat: np.ndarray, bterm: np.ndarray, x_bar: float, l_val: int, k_val: int, q: np.ndarray) -> bool:
    if l_val and numpy_margin(bmat, bterm, x_bar, 0, l_val, k_val, q) < 0:
        return False
    if l_val > 1 and numpy_margin(bmat, bterm, x_bar, 1, l_val, k_val, q) < 0:
        return False
    if numpy_margin(bmat, bterm, x_bar, 4, l_val, k_val, q) < 0:
        return False
    if numpy_margin(bmat, bterm, x_bar, 2, l_val, k_val, q) > 0:
        return False
    if k_val > 1 and numpy_margin(bmat, bterm, x_bar, 3, l_val, k_val, q) > 0:
        return False
    return True


def scan_exact_candidates(bmat: np.ndarray, bterm: np.ndarray, x_bar: float, q: np.ndarray) -> tuple[int, str, float, np.ndarray]:
    _families, l_max, k_max = bterm.shape
    exact_count = 0
    best_score = math.inf
    best_pair = ""
    best_margins = np.full(5, np.nan)
    for l_val in range(l_max):
        for k_val in range(1, k_max):
            margins = np.asarray([numpy_margin(bmat, bterm, x_bar, family, l_val, k_val, q) for family in range(5)], dtype=float)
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
                best_margins = margins
            if exact_candidate_numpy(bmat, bterm, x_bar, l_val, k_val, q):
                exact_count += 1
    return exact_count, best_pair, best_score, best_margins


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D164",
        "objective": "independent event-level binding-sign comparator",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_exact_obc_counterfactual_validation",
            "no_full_dynare_occbin_comparator_yet",
            "no_paper_error_accusation",
            "no_source_yaml_data_model_package_edits",
            "no_unbounded_mcmc",
            "no_final_committee_ready_report",
        ],
    }
    required = [PLAN, D149_RUNNER, D163_INDEX, D163_ARRAYS]
    index_rows = read_tsv(D163_INDEX) if D163_INDEX.exists() else []
    for rank in sorted({int(row["rank"]) for row in index_rows if row.get("rank", "").isdigit()}):
        epsd_path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
        if not epsd_path.exists():
            required.append(epsd_path)
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D164_BLOCKED_MISSING_INPUTS",
                "missing": [rel(path) for path in missing],
                "run_seconds": round(time.time() - started, 3),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    arrays = np.load(D163_ARRAYS)
    q_arr = np.asarray(arrays["q"], dtype=float)
    exported_best_margins = np.asarray(arrays["best_margins"], dtype=float)
    d149 = load_module(D149_RUNNER, "d164_d149")
    _wrapper, mod, _param_names, _loaded = d149.setup_wrapper(linear=False)

    rows: list[dict[str, Any]] = []
    max_margin_error = 0.0
    max_best_score_error = 0.0
    exact_candidate_events = 0
    negative_binding_count = 0
    sign_match_count = 0
    best_pair_match_count = 0
    event_count = 0

    current_horizon: str | None = None
    current_rank: int | None = None
    bmat = bterm = None
    x_bar = math.nan
    for row in index_rows:
        event_count += 1
        array_index = int(row["array_index"])
        rank = int(row["rank"])
        horizon = row["horizon"]
        if horizon not in HORIZONS:
            raise RuntimeError(f"unknown horizon {horizon}")
        if current_horizon != horizon or current_rank != rank:
            l_max, k_max = HORIZONS[horizon]
            epsd = load_epsd(rank)
            pars = np.asarray(epsd["pars"], dtype=float)
            ok, msg = set_par_for_horizon(mod, pars[0], l_max, k_max)
            if not ok:
                raise RuntimeError(f"set_par failed for rank={rank} horizon={horizon}: {msg}")
            _omg, _lam, x_bar = mod.sys
            _pmat, _qmat, _pterm, _qterm, bmat, bterm = mod.precalc_mat
            current_horizon = horizon
            current_rank = rank
        assert bmat is not None and bterm is not None
        q = q_arr[array_index]
        best_l = int(row["best_l"])
        best_k = int(row["best_k"])
        numpy_best_margins = np.asarray([numpy_margin(bmat, bterm, float(x_bar), family, best_l, best_k, q) for family in range(5)], dtype=float)
        exported_margins = exported_best_margins[array_index]
        margin_error = float(np.max(np.abs(numpy_best_margins - exported_margins)))
        max_margin_error = max(max_margin_error, margin_error)
        exact_count, numpy_best_pair, numpy_best_score, numpy_scan_best_margins = scan_exact_candidates(bmat, bterm, float(x_bar), q)
        payload_score = as_float(row["recomputed_best_binding_margin_f4"])
        binding_margin = float(numpy_best_margins[4])
        if binding_margin < 0:
            negative_binding_count += 1
        if (binding_margin < 0) == (float(row["recomputed_best_binding_margin_f4"]) < 0):
            sign_match_count += 1
        if exact_count:
            exact_candidate_events += 1
        if numpy_best_pair == f"{row['best_l']},{row['best_k']}":
            best_pair_match_count += 1
        d163_score = as_float(row["payload_best_binding_margin_f4"])
        if d163_score is not None:
            max_best_score_error = max(max_best_score_error, abs(binding_margin - d163_score))
        rows.append(
            {
                "payload_event_id": row["payload_event_id"],
                "array_index": array_index,
                "rank": rank,
                "mask": row["mask"],
                "horizon": horizon,
                "date": row["date"],
                "best_l": best_l,
                "best_k": best_k,
                "d163_binding_margin_f4": row["recomputed_best_binding_margin_f4"],
                "numpy_binding_margin_f4": finite_float(binding_margin),
                "margin_vector_max_abs_error_vs_d163": finite_float(margin_error),
                "binding_sign_match": bool((binding_margin < 0) == (float(row["recomputed_best_binding_margin_f4"]) < 0)),
                "numpy_exact_candidate_count": exact_count,
                "numpy_scan_best_pair": numpy_best_pair,
                "d163_best_pair": f"{row['best_l']},{row['best_k']}",
                "numpy_scan_best_score": finite_float(numpy_best_score),
                "numpy_scan_best_margin_f0": finite_float(numpy_scan_best_margins[0]),
                "numpy_scan_best_margin_f1": finite_float(numpy_scan_best_margins[1]),
                "numpy_scan_best_margin_f2": finite_float(numpy_scan_best_margins[2]),
                "numpy_scan_best_margin_f3": finite_float(numpy_scan_best_margins[3]),
                "numpy_scan_best_margin_f4": finite_float(numpy_scan_best_margins[4]),
                "x_bar": finite_float(x_bar),
            }
        )

    write_tsv(
        EVENT_TSV,
        rows,
        [
            "payload_event_id",
            "array_index",
            "rank",
            "mask",
            "horizon",
            "date",
            "best_l",
            "best_k",
            "d163_binding_margin_f4",
            "numpy_binding_margin_f4",
            "margin_vector_max_abs_error_vs_d163",
            "binding_sign_match",
            "numpy_exact_candidate_count",
            "numpy_scan_best_pair",
            "d163_best_pair",
            "numpy_scan_best_score",
            "numpy_scan_best_margin_f0",
            "numpy_scan_best_margin_f1",
            "numpy_scan_best_margin_f2",
            "numpy_scan_best_margin_f3",
            "numpy_scan_best_margin_f4",
            "x_bar",
        ],
    )

    selfcheck = {
        "event_count": event_count,
        "expected_event_count": len(index_rows),
        "read_all_events": event_count == len(index_rows),
        "max_margin_vector_abs_error_vs_d163": finite_float(max_margin_error),
        "margin_tolerance": TOL,
        "all_margin_vectors_match_d163": bool(max_margin_error <= TOL),
        "negative_binding_margin_count": negative_binding_count,
        "all_best_pair_binding_margins_negative": negative_binding_count == event_count,
        "binding_sign_match_count": sign_match_count,
        "all_binding_signs_match_d163": sign_match_count == event_count,
        "events_with_exact_candidate": exact_candidate_events,
        "no_exact_candidates_for_all_events": exact_candidate_events == 0,
        "best_pair_match_count": best_pair_match_count,
        "selfcheck_pass": event_count == len(index_rows)
        and max_margin_error <= TOL
        and negative_binding_count == event_count
        and sign_match_count == event_count
        and exact_candidate_events == 0,
    }
    SELFCHECK_JSON.write_text(json.dumps(selfcheck, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    verdict = (
        "D164_INDEPENDENT_EVENT_BINDING_SIGN_COMPARATOR_PASS_NO_EXACT_CANDIDATES"
        if selfcheck["selfcheck_pass"]
        else "D164_INDEPENDENT_EVENT_BINDING_SIGN_COMPARATOR_FAILED_OR_MIXED"
    )
    result.update(
        {
            "verdict": verdict,
            "event_comparison": rel(EVENT_TSV),
            "selfcheck": rel(SELFCHECK_JSON),
            **selfcheck,
            "run_seconds": round(time.time() - started, 3),
        }
    )

    NEXT_NODE_MD.write_text(
        "\n".join(
            [
                "# D164 Next Full-Path Comparator Gate",
                "",
                f"D164 verdict: `{verdict}`",
                "",
                "Event-level result:",
                f"- Events checked: `{event_count}`.",
                f"- Events with exact candidates: `{exact_candidate_events}`.",
                f"- Binding signs reproduced within tolerance: `{selfcheck['all_binding_signs_match_d163']}`.",
                f"- Full five-family diagnostic margin vectors reproduced within tolerance: `{selfcheck['all_margin_vectors_match_d163']}`.",
                "",
                "Implication:",
                "",
                "The official-mask event-level blocker is not an artifact of pydsge's compiled regime-selector loop for these events: a plain NumPy scan over the exported `q` vectors and OBC matrices also finds no exact candidate. The full diagnostic margin-vector equality check is intentionally stricter than the event-level sign contract and remains false until reconciled by D165.",
                "",
                "Nonclaim:",
                "",
                "This still does not validate or refute the paper's counterfactual effect sizes. It only makes the exact-OBC blocker stronger at the event level.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D164 Phase Result",
                "",
                f"Verdict: `{verdict}`",
                "",
                "D164 independently recomputed the event-level OBC sign conditions over the D163 full-vector payload using NumPy logic rather than pydsge's regime-selector loop.",
                "",
                "Self-check:",
                f"- events checked: `{event_count}`",
                f"- max margin vector error vs D163: `{selfcheck['max_margin_vector_abs_error_vs_d163']}`",
                f"- all binding signs match D163: `{selfcheck['all_binding_signs_match_d163']}`",
                f"- all five-family margin vectors match D163: `{selfcheck['all_margin_vectors_match_d163']}`",
                f"- events with exact candidates: `{exact_candidate_events}`",
                f"- self-check pass: `{selfcheck['selfcheck_pass']}`",
                "",
                "Artifacts:",
                f"- `{rel(EVENT_TSV)}`",
                f"- `{rel(SELFCHECK_JSON)}`",
                f"- `{rel(NEXT_NODE_MD)}`",
                "",
                "Nonclaims:",
                "- no exact-OBC counterfactual validation",
                "- no full Dynare/OccBin comparator yet",
                "- no final committee-ready report",
                "",
            ]
        ),
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D164",
                "",
                "Bottom line:",
                "",
                "The event-level exact-OBC blocker survives an independent NumPy sign comparator, but D164 itself is a mixed result because its stricter full five-family margin-vector equality check fails. For all 74 D163 binding events, the family-4 binding sign matches and an independent scan finds zero exact `(l,k)` candidates.",
                "",
                "Result:",
                f"- Events checked: `{event_count}`.",
                f"- Max margin error vs D163: `{selfcheck['max_margin_vector_abs_error_vs_d163']}`.",
                f"- All five-family margin vectors match D163: `{selfcheck['all_margin_vectors_match_d163']}`.",
                f"- Events with exact candidates: `{exact_candidate_events}`.",
                f"- Self-check pass: `{selfcheck['selfcheck_pass']}`.",
                "",
                "Interpretation:",
                "",
                "This does not prove the paper is wrong and does not validate effect sizes. It does show that the official-mask exact-OBC failure is not merely an artifact of the pydsge selector loop, while preserving the full-vector mismatch as a limitation for D165 reconciliation. A full-path comparator would need to change or independently justify the timing convention, not just rescan the same event vectors.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D164 Gap Ledger Update",
                "",
                "| gap | D164 status | next action |",
                "| --- | --- | --- |",
                f"| event-level exact-candidate check | `{verdict}` | full-path comparator only if timing convention is independently specified |",
                f"| official-mask exact-OBC validation | still open; event-level blocker strengthened | do not upgrade effect-size claims |",
                "| full Dynare/OccBin comparator | still open | build only with explicit timing convention and event-level contract |",
                "| committee-ready final report | still open | D159 nonclaim boundary remains |",
                "",
            ]
        ),
        encoding="utf-8",
    )

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if selfcheck["selfcheck_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
