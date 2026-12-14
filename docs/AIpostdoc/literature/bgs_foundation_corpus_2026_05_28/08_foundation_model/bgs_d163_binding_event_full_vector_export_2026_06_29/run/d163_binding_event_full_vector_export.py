#!/usr/bin/env python3
"""Regenerate D162 binding events and export full vectors for comparators."""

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
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D151 = FOUNDATION / "bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29"
D153 = FOUNDATION / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D162 = FOUNDATION / "bgs_d162_event_level_binding_inequality_payload_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d163_binding_event_full_vector_export_plan_2026_06_29.md"
D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D153_RUNNER = D153 / "run/d153_b16_official_mask_obc_flag_localization.py"
D151_OUTPUT = D151 / "run/output"
D162_PAYLOAD = D162 / "run/d162_event_level_binding_payload.tsv"

INDEX_TSV = RUN / "d163_binding_event_full_vector_index.tsv"
ARRAYS_NPZ = RUN / "d163_binding_event_full_vectors.npz"
SELFCHECK_JSON = RUN / "d163_binding_event_full_vector_selfcheck.json"
MANIFEST_JSON = RUN / "d163_binding_event_full_vector_manifest.json"
RESULT_JSON = RUN / "d163_binding_event_full_vector_export_result.json"
PHASE_RESULT = PKG / "d163_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d163.md"
GAP_LEDGER = PKG / "d163_gap_ledger_update.md"
NEXT_NODE_MD = PKG / "d163_next_event_comparator_contract.md"

HORIZONS = {
    "source_default_l3_k16": (3, 16),
    "diagnostic_l3_k24": (3, 24),
    "diagnostic_l4_k32": (4, 32),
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


def event_key(row: dict[str, str]) -> tuple[int, str, str, int]:
    return (int(row["rank"]), row["mask"], row["horizon"], int(row["date"].split("-")[0] != "" and row["time_index"]) if "time_index" in row else -1)


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D163",
        "objective": "binding event full-vector export",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_exact_obc_validation_claim",
            "no_independent_comparator_result_yet",
            "no_paper_error_accusation",
            "no_source_yaml_data_model_package_edits",
            "no_unbounded_mcmc",
            "no_final_committee_ready_report",
        ],
    }
    required = [PLAN, D149_RUNNER, D153_RUNNER, D162_PAYLOAD]
    missing = [path for path in required if not path.exists()]
    payload = read_tsv(D162_PAYLOAD) if D162_PAYLOAD.exists() else []
    for rank in sorted({int(row["rank"]) for row in payload if row.get("rank", "").isdigit()}):
        epsd_path = D151_OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"
        if not epsd_path.exists():
            missing.append(epsd_path)
    if missing:
        result.update(
            {
                "verdict": "D163_BLOCKED_MISSING_INPUTS",
                "missing": [rel(path) for path in missing],
                "run_seconds": round(time.time() - started, 3),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    d149 = load_module(D149_RUNNER, "d163_d149")
    d153 = load_module(D153_RUNNER, "d163_d153")
    _wrapper, mod, _param_names, _loaded = d149.setup_wrapper(linear=False)
    shock_names = [str(x) for x in getattr(mod, "shocks", [])]
    masks = {str(item["name"]): item for item in d153.official_masks(mod, shock_names)}
    data_index = getattr(mod, "data").index

    payload_by_group: defaultdict[tuple[int, str, str], list[dict[str, str]]] = defaultdict(list)
    for row in payload:
        payload_by_group[(int(row["rank"]), row["mask"], row["horizon"])].append(row)

    pre_states: list[np.ndarray] = []
    shocks: list[np.ndarray] = []
    q_vectors: list[np.ndarray] = []
    best_margins: list[np.ndarray] = []
    returned_margins: list[np.ndarray] = []
    rows: list[dict[str, Any]] = []
    unmatched_payload_ids: list[str] = []
    margin_abs_errors: list[float] = []
    negative_margin_count = 0

    for (rank, mask_name, horizon), group_rows in sorted(payload_by_group.items()):
        if horizon not in HORIZONS:
            for row in group_rows:
                unmatched_payload_ids.append(row["payload_event_id"])
            continue
        if mask_name not in masks:
            for row in group_rows:
                unmatched_payload_ids.append(row["payload_event_id"])
            continue
        target_by_date = {row["date"]: row for row in group_rows}
        l_max, k_max = HORIZONS[horizon]
        epsd = load_epsd(rank)
        pars = np.asarray(epsd["pars"], dtype=float)
        init = np.asarray(epsd["init"], dtype=float)
        resid = np.asarray(epsd["resid"], dtype=float)
        masked_resid = d153.apply_mask(resid, masks[mask_name]["mask"])
        set_ok, set_msg = set_par_for_horizon(mod, pars[0], l_max, k_max)
        if not set_ok:
            for row in group_rows:
                unmatched_payload_ids.append(row["payload_event_id"])
            continue
        _omg, _lam, x_bar = mod.sys
        _pmat, _qmat, _pterm, _qterm, bmat, bterm = mod.precalc_mat
        states = [np.asarray(init[0], dtype=float).copy()]
        found: set[str] = set()
        with np.errstate(all="ignore"):
            for time_idx, eps_t in enumerate(np.asarray(masked_resid[0], dtype=float)):
                pre_state = states[-1]
                next_state, (returned_l, returned_k), flag = mod.t_func(pre_state, eps_t, return_k=True, linear=False)
                next_state = np.asarray(next_state, dtype=float)
                date = str(data_index[time_idx + 1]) if time_idx + 1 < len(data_index) else f"t+{time_idx + 1}"
                if date in target_by_date:
                    payload_row = target_by_date[date]
                    q = np.hstack((pre_state[-(mod.dimq - mod.dimeps) :], eps_t))
                    best_l = int(payload_row["best_l"])
                    best_k = int(payload_row["best_k"])
                    returned_l_i = int(returned_l)
                    returned_k_i = int(returned_k)
                    best_margin_vec = np.asarray(
                        [d153.constraint_margin(bmat, bterm, float(x_bar), family, best_l, best_k, q) for family in d153.CONSTRAINT_FAMILIES],
                        dtype=float,
                    )
                    returned_margin_vec = np.asarray(
                        [
                            d153.constraint_margin(bmat, bterm, float(x_bar), family, returned_l_i, returned_k_i, q)
                            for family in d153.CONSTRAINT_FAMILIES
                        ],
                        dtype=float,
                    )
                    payload_margin = as_float(payload_row["best_binding_margin_f4"])
                    recomputed_margin = float(best_margin_vec[4])
                    if payload_margin is not None:
                        margin_abs_errors.append(abs(recomputed_margin - payload_margin))
                    if recomputed_margin < 0:
                        negative_margin_count += 1
                    array_idx = len(pre_states)
                    pre_states.append(np.asarray(pre_state, dtype=float).copy())
                    shocks.append(np.asarray(eps_t, dtype=float).copy())
                    q_vectors.append(np.asarray(q, dtype=float).copy())
                    best_margins.append(best_margin_vec)
                    returned_margins.append(returned_margin_vec)
                    rows.append(
                        {
                            "payload_event_id": payload_row["payload_event_id"],
                            "array_index": array_idx,
                            "rank": rank,
                            "mask": mask_name,
                            "horizon": horizon,
                            "date": date,
                            "time_index": int(time_idx + 1),
                            "flag_code": int(flag),
                            "returned_l_runtime": returned_l_i,
                            "returned_k_runtime": returned_k_i,
                            "payload_returned_l": payload_row["returned_l"],
                            "payload_returned_k": payload_row["returned_k"],
                            "best_l": best_l,
                            "best_k": best_k,
                            "x_bar": finite_float(x_bar),
                            "q_dim": len(q),
                            "pre_state_dim": len(pre_state),
                            "shock_dim": len(eps_t),
                            "payload_best_binding_margin_f4": payload_row["best_binding_margin_f4"],
                            "recomputed_best_binding_margin_f4": finite_float(recomputed_margin),
                            "margin_abs_error": finite_float(abs(recomputed_margin - payload_margin)) if payload_margin is not None else "",
                            "binding_failure_recomputed": bool(recomputed_margin < 0),
                            "set_par_message": set_msg,
                        }
                    )
                    found.add(date)
                states.append(next_state)
        for row in group_rows:
            if row["date"] not in found:
                unmatched_payload_ids.append(row["payload_event_id"])

    if pre_states:
        np.savez_compressed(
            ARRAYS_NPZ,
            pre_state=np.asarray(pre_states, dtype=float),
            shock=np.asarray(shocks, dtype=float),
            q=np.asarray(q_vectors, dtype=float),
            best_margins=np.asarray(best_margins, dtype=float),
            returned_margins=np.asarray(returned_margins, dtype=float),
            payload_event_id=np.asarray([row["payload_event_id"] for row in rows]),
        )
    else:
        np.savez_compressed(
            ARRAYS_NPZ,
            pre_state=np.empty((0, 0)),
            shock=np.empty((0, 0)),
            q=np.empty((0, 0)),
            best_margins=np.empty((0, 5)),
            returned_margins=np.empty((0, 5)),
            payload_event_id=np.asarray([], dtype=str),
        )

    write_tsv(
        INDEX_TSV,
        rows,
        [
            "payload_event_id",
            "array_index",
            "rank",
            "mask",
            "horizon",
            "date",
            "time_index",
            "flag_code",
            "returned_l_runtime",
            "returned_k_runtime",
            "payload_returned_l",
            "payload_returned_k",
            "best_l",
            "best_k",
            "x_bar",
            "q_dim",
            "pre_state_dim",
            "shock_dim",
            "payload_best_binding_margin_f4",
            "recomputed_best_binding_margin_f4",
            "margin_abs_error",
            "binding_failure_recomputed",
            "set_par_message",
        ],
    )

    expected = len(payload)
    exported = len(rows)
    max_margin_abs_error = max(margin_abs_errors) if margin_abs_errors else math.inf
    selfcheck = {
        "expected_payload_events": expected,
        "exported_full_vector_events": exported,
        "event_count_match": exported == expected,
        "unmatched_payload_ids": unmatched_payload_ids,
        "unmatched_count": len(unmatched_payload_ids),
        "negative_binding_margin_count": negative_margin_count,
        "all_recomputed_binding_margins_negative": negative_margin_count == exported,
        "max_margin_abs_error": finite_float(max_margin_abs_error),
        "margin_tolerance": TOL,
        "all_margins_match_payload_within_tolerance": bool(max_margin_abs_error <= TOL),
        "selfcheck_pass": exported == expected and not unmatched_payload_ids and negative_margin_count == exported and max_margin_abs_error <= TOL,
    }
    SELFCHECK_JSON.write_text(json.dumps(selfcheck, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    manifest = {
        "phase": "D163",
        "git_commit": result["git_commit"],
        "plan": rel(PLAN),
        "inputs": {
            "d149_runner": rel(D149_RUNNER),
            "d153_runner": rel(D153_RUNNER),
            "d162_payload": rel(D162_PAYLOAD),
        },
        "outputs": {
            "index": rel(INDEX_TSV),
            "arrays": rel(ARRAYS_NPZ),
            "selfcheck": rel(SELFCHECK_JSON),
        },
        "array_schema": {
            "pre_state": "event x model_state_dimension",
            "shock": "event x shock_dimension",
            "q": "event x pydsge_q_dimension",
            "best_margins": "event x five_constraint_families_for_D162_best_pair",
            "returned_margins": "event x five_constraint_families_for_runtime_returned_pair",
            "payload_event_id": "event id aligned with index rows",
        },
        "nonclaims": result["non_claims"],
    }
    MANIFEST_JSON.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    verdict = (
        "D163_BINDING_EVENT_FULL_VECTOR_EXPORT_SELF_CHECK_PASS"
        if selfcheck["selfcheck_pass"]
        else "D163_BINDING_EVENT_FULL_VECTOR_EXPORT_SELF_CHECK_FAILED"
    )
    result.update(
        {
            "verdict": verdict,
            "index": rel(INDEX_TSV),
            "arrays": rel(ARRAYS_NPZ),
            "manifest": rel(MANIFEST_JSON),
            "selfcheck": rel(SELFCHECK_JSON),
            **selfcheck,
            "run_seconds": round(time.time() - started, 3),
        }
    )

    NEXT_NODE_MD.write_text(
        "\n".join(
            [
                "# D163 Next Event Comparator Contract",
                "",
                "The next comparator can now read the full vector payload:",
                "",
                f"- index: `{rel(INDEX_TSV)}`",
                f"- arrays: `{rel(ARRAYS_NPZ)}`",
                "",
                "Comparator requirement:",
                "",
                "For each `payload_event_id`, evaluate the same family-4 lower-bound binding inequality from the exported `q` vector, `x_bar`, and candidate `(best_l,best_k)` or an independent equivalent representation.",
                "",
                "Pass condition for the event-level comparator:",
                "",
                "1. It reads all exported events.",
                "2. It reproduces the sign of `recomputed_best_binding_margin_f4` for every event.",
                "3. It explains any difference in timing convention before a full-path Dynare/OccBin counterfactual is attempted.",
                "",
                "Nonclaim: a matching event-level sign check still would not by itself validate effect sizes; it would only make the full comparator well-posed.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D163 Phase Result",
                "",
                f"Verdict: `{verdict}`",
                "",
                "D163 regenerated the D162 binding events from the B16 wrapper and exported full pre-state, masked-shock, and `q` vectors.",
                "",
                "Self-check:",
                f"- expected payload events: `{expected}`",
                f"- exported full-vector events: `{exported}`",
                f"- unmatched payload ids: `{len(unmatched_payload_ids)}`",
                f"- all recomputed binding margins negative: `{selfcheck['all_recomputed_binding_margins_negative']}`",
                f"- max margin absolute error: `{selfcheck['max_margin_abs_error']}`",
                f"- self-check pass: `{selfcheck['selfcheck_pass']}`",
                "",
                "Artifacts:",
                f"- `{rel(INDEX_TSV)}`",
                f"- `{rel(ARRAYS_NPZ)}`",
                f"- `{rel(SELFCHECK_JSON)}`",
                f"- `{rel(NEXT_NODE_MD)}`",
                "",
                "Nonclaims:",
                "- no exact-OBC validation",
                "- no independent comparator result yet",
                "- no final committee-ready report",
                "",
            ]
        ),
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D163",
                "",
                "Bottom line:",
                "",
                "The event-level comparator lane now has full-vector inputs. D163 regenerated the D162 binding events from the B16 wrapper and exported pre-state, masked shock, and `q` arrays for every payload event.",
                "",
                "Result:",
                f"- Expected events: `{expected}`.",
                f"- Exported events: `{exported}`.",
                f"- Unmatched events: `{len(unmatched_payload_ids)}`.",
                f"- All recomputed binding margins are negative: `{selfcheck['all_recomputed_binding_margins_negative']}`.",
                f"- Max margin absolute error versus D162: `{selfcheck['max_margin_abs_error']}`.",
                f"- Self-check pass: `{selfcheck['selfcheck_pass']}`.",
                "",
                "Next work:",
                "",
                "Build an independent event-level binding-sign comparator using the D163 `q` arrays before attempting a full Dynare/OccBin counterfactual path.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D163 Gap Ledger Update",
                "",
                "| gap | D163 status | next action |",
                "| --- | --- | --- |",
                f"| full-vector event comparator input | `{verdict}` | build independent event-level binding-sign comparator |",
                "| exact-OBC validation | still open | event-level comparator then full-path comparator required |",
                "| committee-ready final report | still open | no change to D159 nonclaim boundary |",
                "",
            ]
        ),
        encoding="utf-8",
    )

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if selfcheck["selfcheck_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
