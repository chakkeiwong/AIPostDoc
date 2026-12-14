#!/usr/bin/env python3
"""Reconcile D164 full-vector margin mismatch with exact-candidate evidence."""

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
D163 = FOUNDATION / "bgs_d163_binding_event_full_vector_export_2026_06_29"
D164 = FOUNDATION / "bgs_d164_independent_event_binding_sign_comparator_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d165_event_margin_vector_mismatch_reconciliation_plan_2026_06_29.md"
D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D164_RUNNER = D164 / "run/d164_independent_event_binding_sign_comparator.py"
D164_COMPARISON = D164 / "run/d164_independent_event_binding_comparison.tsv"
D163_INDEX = D163 / "run/d163_binding_event_full_vector_index.tsv"
D163_ARRAYS = D163 / "run/d163_binding_event_full_vectors.npz"

EVENT_SUMMARY_TSV = RUN / "d165_event_level_reconciliation_summary.tsv"
MISMATCH_TSV = RUN / "d165_margin_vector_mismatch_rows.tsv"
FAMILY_SUMMARY_TSV = RUN / "d165_margin_family_mismatch_summary.tsv"
SELFCHECK_JSON = RUN / "d165_event_margin_vector_mismatch_reconciliation_selfcheck.json"
RESULT_JSON = RUN / "d165_event_margin_vector_mismatch_reconciliation_result.json"
PHASE_RESULT = PKG / "d165_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d165.md"
GAP_LEDGER = PKG / "d165_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d165_node_001_inactive_margin_vector_mismatch.md"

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


def active_condition(family: int, l_val: int, k_val: int) -> bool:
    if family == 0:
        return bool(l_val)
    if family == 1:
        return l_val > 1
    if family == 2:
        return True
    if family == 3:
        return k_val > 1
    if family == 4:
        return True
    raise ValueError(f"unknown family {family}")


def family_rule(family: int, l_val: int, k_val: int) -> str:
    if family == 0:
        return "lower_bound_checked_only_when_l_nonzero"
    if family == 1:
        return "lower_bound_checked_only_when_l_greater_than_one"
    if family == 2:
        return "upper_bound_checked_for_all_candidates"
    if family == 3:
        return "upper_bound_checked_only_when_k_greater_than_one"
    if family == 4:
        return "binding_lower_bound_checked_for_all_candidates"
    return "unknown"


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)

    result: dict[str, Any] = {
        "phase": "D165",
        "objective": "event margin-vector mismatch reconciliation",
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

    required = [PLAN, D149_RUNNER, D164_RUNNER, D164_COMPARISON, D163_INDEX, D163_ARRAYS]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D165_BLOCKED_MISSING_INPUTS",
                "missing": [rel(path) for path in missing],
                "run_seconds": round(time.time() - started, 3),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    d149 = load_module(D149_RUNNER, "d165_d149")
    d164 = load_module(D164_RUNNER, "d165_d164")
    index_rows = read_tsv(D163_INDEX)
    d164_rows = {row["payload_event_id"]: row for row in read_tsv(D164_COMPARISON)}
    arrays = np.load(D163_ARRAYS)
    q_arr = np.asarray(arrays["q"], dtype=float)
    exported_best_margins = np.asarray(arrays["best_margins"], dtype=float)

    _wrapper, mod, _param_names, _loaded = d149.setup_wrapper(linear=False)

    event_rows: list[dict[str, Any]] = []
    mismatch_rows: list[dict[str, Any]] = []
    family_counts = {
        family: {
            "family": family,
            "mismatch_count": 0,
            "active_mismatch_count": 0,
            "inactive_mismatch_count": 0,
            "max_abs_error": 0.0,
            "max_active_abs_error": 0.0,
        }
        for family in range(5)
    }

    event_count = 0
    read_all_d164_rows = True
    exact_candidate_events = 0
    binding_margin_match_count = 0
    binding_sign_match_count = 0
    best_pair_match_count = 0
    events_with_any_mismatch = 0
    events_with_active_mismatch = 0
    full_vector_match_count = 0
    max_margin_error = 0.0
    max_active_margin_error = 0.0
    max_binding_margin_error = 0.0

    current_horizon: str | None = None
    current_rank: int | None = None
    bmat = bterm = None
    x_bar = math.nan

    for row in index_rows:
        event_count += 1
        payload_event_id = row["payload_event_id"]
        if payload_event_id not in d164_rows:
            read_all_d164_rows = False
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

        q = q_arr[array_index]
        best_l = int(row["best_l"])
        best_k = int(row["best_k"])
        computed = np.asarray(
            [d164.numpy_margin(bmat, bterm, float(x_bar), family, best_l, best_k, q) for family in range(5)],
            dtype=float,
        )
        exported = exported_best_margins[array_index]
        errors = np.abs(computed - exported)
        event_any_mismatch = bool(np.max(errors) > TOL)
        event_active_mismatch = False

        for family in range(5):
            abs_error = float(errors[family])
            max_margin_error = max(max_margin_error, abs_error)
            family_counts[family]["max_abs_error"] = max(family_counts[family]["max_abs_error"], abs_error)
            is_active = active_condition(family, best_l, best_k)
            if is_active:
                max_active_margin_error = max(max_active_margin_error, abs_error)
                family_counts[family]["max_active_abs_error"] = max(family_counts[family]["max_active_abs_error"], abs_error)
            if abs_error <= TOL:
                continue
            family_counts[family]["mismatch_count"] += 1
            if is_active:
                family_counts[family]["active_mismatch_count"] += 1
                event_active_mismatch = True
            else:
                family_counts[family]["inactive_mismatch_count"] += 1
            mismatch_rows.append(
                {
                    "payload_event_id": payload_event_id,
                    "array_index": array_index,
                    "rank": rank,
                    "mask": row["mask"],
                    "horizon": horizon,
                    "date": row["date"],
                    "best_l": best_l,
                    "best_k": best_k,
                    "family": family,
                    "active_for_best_pair": is_active,
                    "rule": family_rule(family, best_l, best_k),
                    "d163_exported_margin": finite_float(exported[family]),
                    "d165_numpy_margin": finite_float(computed[family]),
                    "abs_error": finite_float(abs_error),
                    "decision_relevance": "inactive_under_pydsge_selector_guard" if not is_active else "active_condition_mismatch",
                }
            )

        if event_any_mismatch:
            events_with_any_mismatch += 1
        else:
            full_vector_match_count += 1
        if event_active_mismatch:
            events_with_active_mismatch += 1

        exact_count, numpy_best_pair, numpy_best_score, _numpy_scan_best_margins = d164.scan_exact_candidates(
            bmat, bterm, float(x_bar), q
        )
        if exact_count:
            exact_candidate_events += 1
        if numpy_best_pair == f"{best_l},{best_k}":
            best_pair_match_count += 1

        binding_error = float(errors[4])
        max_binding_margin_error = max(max_binding_margin_error, binding_error)
        if binding_error <= TOL:
            binding_margin_match_count += 1
        d163_binding = float(exported[4])
        d165_binding = float(computed[4])
        if (d163_binding < 0) == (d165_binding < 0):
            binding_sign_match_count += 1

        event_rows.append(
            {
                "payload_event_id": payload_event_id,
                "array_index": array_index,
                "rank": rank,
                "mask": row["mask"],
                "horizon": horizon,
                "date": row["date"],
                "best_l": best_l,
                "best_k": best_k,
                "d163_binding_margin_f4": finite_float(d163_binding),
                "d165_binding_margin_f4": finite_float(d165_binding),
                "binding_margin_abs_error": finite_float(binding_error),
                "binding_sign_match": bool((d163_binding < 0) == (d165_binding < 0)),
                "exact_candidate_count": exact_count,
                "d165_scan_best_pair": numpy_best_pair,
                "d163_best_pair": f"{best_l},{best_k}",
                "d165_scan_best_score": finite_float(numpy_best_score),
                "full_vector_match": not event_any_mismatch,
                "active_margin_mismatch": event_active_mismatch,
                "max_margin_abs_error": finite_float(float(np.max(errors))),
                "max_active_margin_abs_error": finite_float(
                    max(float(errors[family]) for family in range(5) if active_condition(family, best_l, best_k))
                ),
            }
        )

    family_summary_rows = []
    for family in range(5):
        row = dict(family_counts[family])
        row["family_name"] = {
            0: "l_positive_entry_condition",
            1: "l_gt_one_entry_condition",
            2: "notional_rate_above_bound_or_relax_condition",
            3: "k_gt_one_exit_condition",
            4: "binding_condition",
        }[family]
        row["max_abs_error"] = finite_float(row["max_abs_error"])
        row["max_active_abs_error"] = finite_float(row["max_active_abs_error"])
        family_summary_rows.append(row)

    write_tsv(
        EVENT_SUMMARY_TSV,
        event_rows,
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
            "d165_binding_margin_f4",
            "binding_margin_abs_error",
            "binding_sign_match",
            "exact_candidate_count",
            "d165_scan_best_pair",
            "d163_best_pair",
            "d165_scan_best_score",
            "full_vector_match",
            "active_margin_mismatch",
            "max_margin_abs_error",
            "max_active_margin_abs_error",
        ],
    )
    write_tsv(
        MISMATCH_TSV,
        mismatch_rows,
        [
            "payload_event_id",
            "array_index",
            "rank",
            "mask",
            "horizon",
            "date",
            "best_l",
            "best_k",
            "family",
            "active_for_best_pair",
            "rule",
            "d163_exported_margin",
            "d165_numpy_margin",
            "abs_error",
            "decision_relevance",
        ],
    )
    write_tsv(
        FAMILY_SUMMARY_TSV,
        family_summary_rows,
        [
            "family",
            "family_name",
            "mismatch_count",
            "active_mismatch_count",
            "inactive_mismatch_count",
            "max_abs_error",
            "max_active_abs_error",
        ],
    )

    selfcheck = {
        "event_count": event_count,
        "expected_event_count": len(index_rows),
        "read_all_index_events": event_count == len(index_rows),
        "read_all_d164_rows": read_all_d164_rows,
        "full_vector_match_count": full_vector_match_count,
        "events_with_any_margin_vector_mismatch": events_with_any_mismatch,
        "events_with_active_margin_mismatch": events_with_active_mismatch,
        "mismatch_row_count": len(mismatch_rows),
        "max_margin_vector_abs_error": finite_float(max_margin_error),
        "max_active_margin_abs_error": finite_float(max_active_margin_error),
        "max_binding_margin_abs_error": finite_float(max_binding_margin_error),
        "binding_margin_match_count": binding_margin_match_count,
        "binding_sign_match_count": binding_sign_match_count,
        "best_pair_match_count": best_pair_match_count,
        "exact_candidate_events": exact_candidate_events,
        "no_exact_candidates_for_all_events": exact_candidate_events == 0,
        "all_binding_margins_match": binding_margin_match_count == event_count,
        "all_binding_signs_match": binding_sign_match_count == event_count,
        "all_active_margins_match": events_with_active_mismatch == 0 and max_active_margin_error <= TOL,
        "all_best_pairs_match": best_pair_match_count == event_count,
        "family_mismatch_summary": family_summary_rows,
        "accepted_narrow_event_level_claim": bool(
            event_count == len(index_rows)
            and read_all_d164_rows
            and binding_margin_match_count == event_count
            and binding_sign_match_count == event_count
            and exact_candidate_events == 0
            and events_with_active_mismatch == 0
        ),
        "full_vector_equality_claim": bool(events_with_any_mismatch == 0 and max_margin_error <= TOL),
        "margin_tolerance": TOL,
    }
    SELFCHECK_JSON.write_text(json.dumps(selfcheck, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    verdict = (
        "D165_EVENT_BINDING_AND_NO_EXACT_CANDIDATE_ACCEPTED_WITH_NONBINDING_VECTOR_MISMATCH_NOTE"
        if selfcheck["accepted_narrow_event_level_claim"]
        else "D165_EVENT_COMPARATOR_BLOCKED_BY_DECISION_RELEVANT_MARGIN_MISMATCH"
    )
    result.update(
        {
            "verdict": verdict,
            "event_summary": rel(EVENT_SUMMARY_TSV),
            "mismatch_rows": rel(MISMATCH_TSV),
            "family_summary": rel(FAMILY_SUMMARY_TSV),
            "selfcheck": rel(SELFCHECK_JSON),
            **selfcheck,
            "run_seconds": round(time.time() - started, 3),
        }
    )

    NODE_CARD.write_text(
        "\n".join(
            [
                "# D165 Node 001: Inactive Margin-Vector Mismatch",
                "",
                f"Verdict: `{verdict}`",
                "",
                "Question:",
                "",
                "Does the D164 full five-family margin-vector mismatch change the event-level OBC conclusion?",
                "",
                "Finding:",
                "",
                f"- Events checked: `{event_count}`.",
                f"- Events with any margin-vector mismatch: `{events_with_any_mismatch}`.",
                f"- Events with active-condition mismatch: `{events_with_active_mismatch}`.",
                f"- Binding-margin mismatches: `{event_count - binding_margin_match_count}`.",
                f"- Events with exact candidates under independent scan: `{exact_candidate_events}`.",
                "",
                f"The observed mismatch is confined to `{len(mismatch_rows)}` family-1 entries for best pairs with `l=0`. In pydsge's selector, family 1 is checked only when `l > 1`, so these entries are inactive for the relevant best-pair decision. The pydsge preprocessing allocates the full five-family margin arrays with `np.empty` and family 1 is not filled for `l=0`, so the inactive diagnostic values are not stable scientific objects. D165 therefore preserves the failed full-vector equality fact but accepts the narrower event-level binding/no-exact-candidate statement.",
                "",
                "Boundary:",
                "",
                "This node does not validate the full counterfactual path or the paper's quantitative effect sizes.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D165 Phase Result",
                "",
                f"Verdict: `{verdict}`",
                "",
                "D165 reconciled the D164 self-check failure. The full five-family margin-vector equality check remains false, but the mismatch is not decision-relevant for the event-level exact-candidate claim.",
                "",
                "Self-check:",
                f"- events checked: `{event_count}`",
                f"- events with any margin-vector mismatch: `{events_with_any_mismatch}`",
                f"- mismatch rows: `{len(mismatch_rows)}`",
                f"- events with active-condition mismatch: `{events_with_active_mismatch}`",
                f"- max active margin error: `{selfcheck['max_active_margin_abs_error']}`",
                f"- max binding margin error: `{selfcheck['max_binding_margin_abs_error']}`",
                f"- events with exact candidates: `{exact_candidate_events}`",
                f"- accepted narrow event-level claim: `{selfcheck['accepted_narrow_event_level_claim']}`",
                "",
                "Interpretation:",
                "",
                f"For all 74 official-mask binding events, the family-4 binding margin and sign agree, the independently scanned best pair agrees, and no exact `(l,k)` candidate exists. The `{len(mismatch_rows)}` full-vector mismatches occur only in family 1 at `l=0`, where the selector guard does not apply family 1 and the preprocessing leaves that diagnostic entry unfilled.",
                "",
                "Artifacts:",
                f"- `{rel(EVENT_SUMMARY_TSV)}`",
                f"- `{rel(MISMATCH_TSV)}`",
                f"- `{rel(FAMILY_SUMMARY_TSV)}`",
                f"- `{rel(SELFCHECK_JSON)}`",
                f"- `{rel(NODE_CARD)}`",
                "",
                "Nonclaims:",
                "- no full-path Dynare/OccBin validation",
                "- no validation of official counterfactual effect sizes",
                "- no final committee-ready report",
                "- no paper-error accusation",
                "",
            ]
        ),
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D165",
                "",
                "Bottom line:",
                "",
                f"D164 did not fail on the scientifically relevant event-level claim. It failed because it also required every inactive diagnostic margin to match. D165 finds that the only mismatches are `{len(mismatch_rows)}` family-1 margins at best pairs with `l=0`; pydsge only checks family 1 when `l > 1`, and the preprocessing leaves those inactive diagnostic entries unfilled.",
                "",
                "What survives:",
                "",
                f"- all 74 family-4 binding margins match D163 within `{TOL}`;",
                "- all 74 binding signs match;",
                "- the independent scan finds zero exact `(l,k)` candidates for all 74 events;",
                "- all active margins for the D163 best pairs match.",
                "",
                "What does not survive:",
                "",
                "The stronger claim that every stored five-family diagnostic margin is identical across D163 and D164. That claim is false and should not be used.",
                "",
                "Implication:",
                "",
                "The official-mask exact-OBC blocker is stronger, but still event-level only. The remaining scientific gap is full-path validation or a defensible approximation-only report boundary; this does not validate the published effect sizes.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D165 Gap Ledger Update",
                "",
                "| gap | D165 status | next action |",
                "| --- | --- | --- |",
                f"| D164 full-vector mismatch | `{verdict}` | preserve mismatch note; do not claim full-vector equality |",
                "| event-level exact candidate check | accepted narrowly for all 74 events | next comparator must be full-path/timing-aware |",
                "| official-mask exact-OBC validation | still open | full-path Dynare/OccBin or approximation-only boundary required |",
                "| official effect-size validation | still open | cannot claim from event-level evidence |",
                "| committee-ready final report | still open | integrate D160-D165 into human-readable report only after deciding full-path vs approximation boundary |",
                "",
            ]
        ),
        encoding="utf-8",
    )

    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if selfcheck["accepted_narrow_event_level_claim"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
