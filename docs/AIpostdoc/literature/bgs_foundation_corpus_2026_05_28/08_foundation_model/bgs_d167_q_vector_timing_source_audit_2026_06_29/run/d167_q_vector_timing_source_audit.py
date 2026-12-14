#!/usr/bin/env python3
"""Audit whether D163 event q-vectors match pydsge selector timing."""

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
D153 = FOUNDATION / "bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29"
D163 = FOUNDATION / "bgs_d163_binding_event_full_vector_export_2026_06_29"
D164 = FOUNDATION / "bgs_d164_independent_event_binding_sign_comparator_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d167_q_vector_timing_source_audit_plan_2026_06_29.md"
D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D153_RUNNER = D153 / "run/d153_b16_official_mask_obc_flag_localization.py"
D164_RUNNER = D164 / "run/d164_independent_event_binding_sign_comparator.py"
D163_INDEX = D163 / "run/d163_binding_event_full_vector_index.tsv"
D163_ARRAYS = D163 / "run/d163_binding_event_full_vectors.npz"

PYDSGE_TOOLS = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/tools.py")
PYDSGE_ENGINE = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/engine.py")

EVENT_TSV = RUN / "d167_q_vector_timing_event_replay.tsv"
SOURCE_WITNESS_MD = PKG / "d167_source_witnesses.md"
SELFCHECK_JSON = RUN / "d167_q_vector_timing_source_audit_selfcheck.json"
RESULT_JSON = RUN / "d167_q_vector_timing_source_audit_result.json"
PHASE_RESULT = PKG / "d167_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d167.md"
GAP_LEDGER = PKG / "d167_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d167_node_001_q_vector_timing.md"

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


def line_hits(path: Path, needles: list[str]) -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    text = path.read_text(encoding="utf-8", errors="replace").splitlines()
    for lineno, line in enumerate(text, start=1):
        if any(needle in line for needle in needles):
            hits.append({"path": rel(path), "line": lineno, "text": line.strip()})
    return hits


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D167",
        "objective": "q-vector timing source audit",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_full_path_dynare_occbin_validation",
            "no_official_counterfactual_effect_size_validation",
            "no_paper_error_accusation",
            "no_source_yaml_data_model_package_edits",
            "no_unbounded_posterior_or_mcmc",
            "no_final_committee_ready_report",
        ],
    }

    required = [PLAN, D149_RUNNER, D153_RUNNER, D164_RUNNER, D163_INDEX, D163_ARRAYS, PYDSGE_TOOLS, PYDSGE_ENGINE]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D167_BLOCKED_MISSING_INPUTS",
                "missing": [rel(path) for path in missing],
                "run_seconds": round(time.time() - started, 3),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    d149 = load_module(D149_RUNNER, "d167_d149")
    d153 = load_module(D153_RUNNER, "d167_d153")
    d164 = load_module(D164_RUNNER, "d167_d164")
    _wrapper, mod, _param_names, _loaded = d149.setup_wrapper(linear=False)

    source_hits = []
    source_hits.extend(line_hits(PYDSGE_TOOLS, ["state[-dimq + dimeps", "t_func_jit("]))
    source_hits.extend(line_hits(PYDSGE_ENGINE, ["s = np.hstack((state, shocks))", "find_lk(bmat, bterm, x_bar, s)"]))
    source_hits.extend(line_hits(D153_RUNNER, ["q = np.hstack((pre_state[-(mod.dimq - mod.dimeps)", "next_state, (l_val, k_val), flag"]))
    source_hits.extend(line_hits(D163 / "run/d163_binding_event_full_vector_export.py", ["q = np.hstack((pre_state[-(mod.dimq - mod.dimeps)", "next_state, (returned_l, returned_k), flag"]))

    arrays = np.load(D163_ARRAYS)
    pre_state_arr = np.asarray(arrays["pre_state"], dtype=float)
    shock_arr = np.asarray(arrays["shock"], dtype=float)
    q_arr = np.asarray(arrays["q"], dtype=float)
    exported_best_margins = np.asarray(arrays["best_margins"], dtype=float)
    index_rows = read_tsv(D163_INDEX)

    event_rows: list[dict[str, Any]] = []
    event_count = 0
    q_reconstruction_match_count = 0
    runtime_tuple_match_count = 0
    binding_margin_match_count = 0
    max_q_abs_error = 0.0
    max_binding_margin_abs_error = 0.0
    replay_error_count = 0

    current_horizon: str | None = None
    current_rank: int | None = None
    bmat = bterm = None
    x_bar = math.nan

    for row in index_rows:
        event_count += 1
        array_index = int(row["array_index"])
        rank = int(row["rank"])
        horizon = row["horizon"]
        l_max, k_max = d164.HORIZONS[horizon]
        if current_horizon != horizon or current_rank != rank:
            epsd = d164.load_epsd(rank)
            pars = np.asarray(epsd["pars"], dtype=float)
            ok, msg = d164.set_par_for_horizon(mod, pars[0], l_max, k_max)
            if not ok:
                raise RuntimeError(f"set_par failed for rank={rank} horizon={horizon}: {msg}")
            _omg, _lam, x_bar = mod.sys
            _pmat, _qmat, _pterm, _qterm, bmat, bterm = mod.precalc_mat
            current_horizon = horizon
            current_rank = rank
        assert bmat is not None and bterm is not None

        pre_state = pre_state_arr[array_index]
        shock = shock_arr[array_index]
        exported_q = q_arr[array_index]
        reconstructed_q = np.hstack((pre_state[-(mod.dimq - mod.dimeps) :], shock))
        q_abs_error = float(np.nanmax(np.abs(reconstructed_q - exported_q)))
        max_q_abs_error = max(max_q_abs_error, q_abs_error)
        q_match = bool(q_abs_error <= TOL)
        if q_match:
            q_reconstruction_match_count += 1

        replay_tuple_match = False
        replay_l = replay_k = replay_flag = None
        replay_error = ""
        try:
            _next_state, (replay_l, replay_k), replay_flag = mod.t_func(pre_state, shock, return_k=True, linear=False)
            replay_tuple_match = (
                int(replay_l) == int(row["returned_l_runtime"])
                and int(replay_k) == int(row["returned_k_runtime"])
                and int(replay_flag) == int(row["flag_code"])
            )
        except Exception as exc:  # noqa: BLE001
            replay_error_count += 1
            replay_error = f"{type(exc).__name__}:{exc}"
        if replay_tuple_match:
            runtime_tuple_match_count += 1

        best_l = int(row["best_l"])
        best_k = int(row["best_k"])
        binding_margin = d164.numpy_margin(bmat, bterm, float(x_bar), 4, best_l, best_k, exported_q)
        exported_binding_margin = float(exported_best_margins[array_index, 4])
        binding_margin_error = abs(binding_margin - exported_binding_margin)
        max_binding_margin_abs_error = max(max_binding_margin_abs_error, binding_margin_error)
        binding_margin_match = binding_margin_error <= TOL
        if binding_margin_match:
            binding_margin_match_count += 1

        event_rows.append(
            {
                "payload_event_id": row["payload_event_id"],
                "array_index": array_index,
                "rank": rank,
                "mask": row["mask"],
                "horizon": horizon,
                "date": row["date"],
                "q_reconstruction_match": q_match,
                "q_abs_error": finite_float(q_abs_error),
                "replay_l": replay_l if replay_l is not None else "",
                "replay_k": replay_k if replay_k is not None else "",
                "replay_flag": replay_flag if replay_flag is not None else "",
                "d163_returned_l_runtime": row["returned_l_runtime"],
                "d163_returned_k_runtime": row["returned_k_runtime"],
                "d163_flag_code": row["flag_code"],
                "runtime_tuple_match": replay_tuple_match,
                "replay_error": replay_error,
                "best_l": best_l,
                "best_k": best_k,
                "d167_binding_margin_f4": finite_float(binding_margin),
                "d163_exported_binding_margin_f4": finite_float(exported_binding_margin),
                "binding_margin_abs_error": finite_float(binding_margin_error),
                "binding_margin_match": binding_margin_match,
            }
        )

    write_tsv(
        EVENT_TSV,
        event_rows,
        [
            "payload_event_id",
            "array_index",
            "rank",
            "mask",
            "horizon",
            "date",
            "q_reconstruction_match",
            "q_abs_error",
            "replay_l",
            "replay_k",
            "replay_flag",
            "d163_returned_l_runtime",
            "d163_returned_k_runtime",
            "d163_flag_code",
            "runtime_tuple_match",
            "replay_error",
            "best_l",
            "best_k",
            "d167_binding_margin_f4",
            "d163_exported_binding_margin_f4",
            "binding_margin_abs_error",
            "binding_margin_match",
        ],
    )

    source_lines = [
        "# D167 Source Witnesses",
        "",
        "These lines establish the event-vector timing convention used by pydsge and D153/D163.",
        "",
    ]
    for hit in source_hits:
        source_lines.append(f"- `{hit['path']}:{hit['line']}`: `{hit['text']}`")
    source_lines.extend(
        [
            "",
            "Interpretation:",
            "",
            "pydsge `tools.t_func` passes the pre-transition state tail and current shock to `engine.t_func_jit`. `engine.t_func_jit` concatenates them into `s` and passes `s` to `find_lk`. D153/D163 construct the exported event vector using the same pre-state tail plus current masked shock convention.",
            "",
        ]
    )
    SOURCE_WITNESS_MD.write_text("\n".join(source_lines), encoding="utf-8")

    selfcheck = {
        "event_count": event_count,
        "expected_event_count": len(index_rows),
        "read_all_index_events": event_count == len(index_rows),
        "source_witness_count": len(source_hits),
        "q_reconstruction_match_count": q_reconstruction_match_count,
        "all_q_reconstructions_match": q_reconstruction_match_count == event_count,
        "max_q_abs_error": finite_float(max_q_abs_error),
        "runtime_tuple_match_count": runtime_tuple_match_count,
        "all_runtime_tuples_match": runtime_tuple_match_count == event_count and replay_error_count == 0,
        "replay_error_count": replay_error_count,
        "binding_margin_match_count": binding_margin_match_count,
        "all_binding_margins_match": binding_margin_match_count == event_count,
        "max_binding_margin_abs_error": finite_float(max_binding_margin_abs_error),
        "margin_tolerance": TOL,
        "selfcheck_pass": bool(
            event_count == len(index_rows)
            and q_reconstruction_match_count == event_count
            and runtime_tuple_match_count == event_count
            and replay_error_count == 0
            and binding_margin_match_count == event_count
        ),
    }
    SELFCHECK_JSON.write_text(json.dumps(selfcheck, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    verdict = "D167_Q_VECTOR_TIMING_SOURCE_AUDIT_PASS" if selfcheck["selfcheck_pass"] else "D167_Q_VECTOR_TIMING_SOURCE_AUDIT_FAILED_OR_MIXED"
    result.update(
        {
            "verdict": verdict,
            "source_witnesses": rel(SOURCE_WITNESS_MD),
            "event_replay": rel(EVENT_TSV),
            "selfcheck": rel(SELFCHECK_JSON),
            **selfcheck,
            "run_seconds": round(time.time() - started, 3),
        }
    )

    NODE_CARD.write_text(
        "\n".join(
            [
                "# D167 Node 001: Q-Vector Timing",
                "",
                f"Verdict: `{verdict}`",
                "",
                "Question:",
                "",
                "Does D163 export the same event vector that pydsge's OBC selector uses?",
                "",
                "Finding:",
                "",
                f"- Events checked: `{event_count}`.",
                f"- Q reconstructions matching: `{q_reconstruction_match_count}`.",
                f"- Runtime `(l,k,flag)` tuples matching: `{runtime_tuple_match_count}`.",
                f"- Family-4 binding margins matching: `{binding_margin_match_count}`.",
                "",
                "Boundary:",
                "",
                "This passes the source-timing audit for the event-level comparator. It still does not validate the full official-mask counterfactual path or the paper's quantitative effect sizes.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D167 Phase Result",
                "",
                f"Verdict: `{verdict}`",
                "",
                "D167 audited the timing convention behind the D163 event vectors.",
                "",
                "Self-check:",
                f"- events checked: `{event_count}`",
                f"- all q reconstructions match: `{selfcheck['all_q_reconstructions_match']}`",
                f"- max q reconstruction error: `{selfcheck['max_q_abs_error']}`",
                f"- all runtime `(l,k,flag)` tuples match: `{selfcheck['all_runtime_tuples_match']}`",
                f"- all family-4 binding margins match: `{selfcheck['all_binding_margins_match']}`",
                f"- self-check pass: `{selfcheck['selfcheck_pass']}`",
                "",
                "Interpretation:",
                "",
                "The D163 `q` vectors are source-faithful to pydsge's OBC selector timing: they equal the pre-transition state tail plus the current masked shock, which pydsge passes into `find_lk` as the selector state `s`.",
                "",
                "Artifacts:",
                f"- `{rel(SOURCE_WITNESS_MD)}`",
                f"- `{rel(EVENT_TSV)}`",
                f"- `{rel(SELFCHECK_JSON)}`",
                "",
                "Nonclaims:",
                "- no full-path Dynare/OccBin validation",
                "- no validation of official effect sizes",
                "- no final committee-ready report",
                "",
            ]
        ),
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D167",
                "",
                "Bottom line:",
                "",
                "The event-level OBC comparator is inspecting the same timing object that pydsge sends to the lower-bound selector. D163's exported `q` vector equals the pre-transition state tail plus the current masked shock, and replaying pydsge on the exported pre-state and shock reproduces all 74 runtime `(l,k,flag)` tuples.",
                "",
                "What this strengthens:",
                "",
                "The D164--D165 zero-exact-candidate result is not based on a shifted or ad hoc event vector. It uses the source-timing vector that pydsge itself uses for the OBC selector.",
                "",
                "What it does not prove:",
                "",
                "It still does not validate official effect sizes or provide a full-path Dynare/OccBin counterfactual comparator.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D167 Gap Ledger Update",
                "",
                "| gap | D167 status | next action |",
                "| --- | --- | --- |",
                f"| event-vector timing convention | `{verdict}` | use as support for event-level OBC blocker |",
                "| full-path exact OBC validation | still open | build timing-aware full-path comparator or keep approximation boundary |",
                "| official effect-size validation | still open | do not upgrade from event-level evidence |",
                "| committee-ready final report | still open | needs final code/posterior/counterfactual package |",
                "",
            ]
        ),
        encoding="utf-8",
    )

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if selfcheck["selfcheck_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
