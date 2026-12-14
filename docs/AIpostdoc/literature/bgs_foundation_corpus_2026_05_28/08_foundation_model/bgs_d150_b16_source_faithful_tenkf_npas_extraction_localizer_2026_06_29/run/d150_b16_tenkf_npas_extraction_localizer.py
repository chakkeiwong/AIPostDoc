#!/usr/bin/env python3
"""D150 B16 source-faithful TEnKF/NPAS extraction localizer."""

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
OUTPUT = RUN / "output"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D149_RESULT = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight_result.json"

PLAN = ROOT / "docs/plans/bgs_d150_b16_source_faithful_tenkf_npas_extraction_localizer_plan_2026_06_29.md"
RESULT_JSON = RUN / "d150_b16_tenkf_npas_extraction_localizer_result.json"
LANE_TSV = RUN / "d150_tenkf_npas_lane_summary.tsv"
EXCEEDANCE_TSV = RUN / "d150_tenkf_npas_exceedances.tsv"
PHASE_RESULT = PKG / "d150_phase_result.md"
GAP_LEDGER = PKG / "d150_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d150.md"
NODE_CARD = PKG / "node_cards/d150_node_001_tenkf_npas_extraction_localizer.md"

BOUND_SIGMA = 6.0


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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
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


def exceedance_rows(resid: np.ndarray, shock_names: list[str], sigma_map: dict[str, float], lane: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    arr = np.asarray(resid, dtype=float)
    for sample in range(arr.shape[0]):
        for time_idx in range(arr.shape[1]):
            for shock_idx, shock in enumerate(shock_names):
                value = float(arr[sample, time_idx, shock_idx])
                sigma = sigma_map.get(shock, math.nan)
                units = value / sigma if math.isfinite(sigma) and sigma > 0 else math.nan
                if math.isfinite(units) and abs(units) > BOUND_SIGMA:
                    rows.append(
                        {
                            "lane": lane,
                            "sample": sample,
                            "time_index": time_idx,
                            "shock_index": shock_idx,
                            "shock": shock,
                            "value": value,
                            "used_sigma": finite_float(sigma),
                            "filter_sigma_units": finite_float(units),
                        }
                    )
    return sorted(rows, key=lambda row: abs(float(row["filter_sigma_units"])), reverse=True)


def run_lane(d149: Any, raw: np.ndarray, *, lane: str, npas_args: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    started = time.perf_counter()
    exc_rows: list[dict[str, Any]] = []
    try:
        _wrapper, mod, param_names, loaded = d149.setup_wrapper(linear=False)
        setup_seconds = time.perf_counter() - started
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        extract_started = time.perf_counter()
        epsd = mod.extract(
            raw.reshape(1, -1),
            nsamples=1,
            bound_sigma=BOUND_SIGMA,
            seed=150,
            nattemps=1,
            accept_failure=False,
            verbose=False,
            debug=True,
            **npas_args,
        )
        extract_seconds = time.perf_counter() - extract_started
        resid = np.asarray(epsd["resid"], dtype=float)
        init = np.asarray(epsd["init"], dtype=float)
        pars = np.asarray(epsd["pars"], dtype=float)
        sim_row = d149.simulate_manual(mod, init, resid, state_names, f"{lane}_explicit_set_par", par=pars[0])
        sigma = d149.used_sigma_map(mod, raw, param_names, shock_names)
        exc_rows = exceedance_rows(resid, shock_names, sigma, lane)
        row = {
            "lane": lane,
            "status": "OK",
            "npas_args": json.dumps(npas_args, sort_keys=True),
            "setup_seconds": round(setup_seconds, 6),
            "extract_seconds": round(extract_seconds, 6),
            "filter_name": getattr(getattr(mod, "filter", None), "name", ""),
            "filter_reduced_form": getattr(getattr(mod, "filter", None), "reduced_form", ""),
            "loaded_shape": json.dumps(list(getattr(loaded, "shape", []))),
            "extract_flag_sum": int(np.asarray(epsd.get("flags", [])).sum()),
            "resid_all_finite": bool(np.isfinite(resid).all()),
            "exceedance_count_gt6": len(exc_rows),
            "top_exceedance_shock": exc_rows[0]["shock"] if exc_rows else "",
            "top_exceedance_units": exc_rows[0]["filter_sigma_units"] if exc_rows else "",
            "manual_all_finite_explicit_set_par": sim_row["all_finite"],
            "manual_flag_sum_explicit_set_par": sim_row["simulate_flag_sum"],
            "manual_stopped_reason": sim_row["stopped_reason"],
            "manual_first_nonfinite_time": sim_row["first_nonfinite_time"],
            "manual_first_nonfinite_state": sim_row["first_nonfinite_state"],
        }
        if bool(row["resid_all_finite"]):
            np.savez_compressed(OUTPUT / f"d150_{lane}_epsd.npz", pars=pars, init=init, resid=resid, flags=np.asarray(epsd.get("flags", [])))
        return row, exc_rows
    except Exception as exc:  # noqa: BLE001
        return (
            {
                "lane": lane,
                "status": f"ERROR:{type(exc).__name__}:{exc}",
                "npas_args": json.dumps(npas_args, sort_keys=True),
                "setup_seconds": finite_float(time.perf_counter() - started),
                "extract_seconds": "",
                "filter_name": "",
                "filter_reduced_form": "",
                "loaded_shape": "",
                "extract_flag_sum": "",
                "resid_all_finite": "",
                "exceedance_count_gt6": "",
                "top_exceedance_shock": "",
                "top_exceedance_units": "",
                "manual_all_finite_explicit_set_par": "",
                "manual_flag_sum_explicit_set_par": "",
                "manual_stopped_reason": "",
                "manual_first_nonfinite_time": "",
                "manual_first_nonfinite_state": "",
            },
            exc_rows,
        )


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D150 Phase Result: TEnKF/NPAS Extraction Localizer",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Evidence:",
                f"- Lane summary: `{rel(LANE_TSV)}`.",
                f"- Exceedances: `{rel(EXCEEDANCE_TSV) if result.get('exceedance_rows_written') else 'not written'}`.",
                "",
                "Nonclaims:",
                "- no final shock-extraction policy",
                "- no independent counterfactual replication",
                "- no posterior validity claim",
                "- no committee readiness",
                "- no paper-error claim",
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
                "# D150 Gap Ledger Update",
                "",
                "| gap | D150 status | next action |",
                "| --- | --- | --- |",
                "| source-faithful TEnKF/NPAS extraction | see D150 lane summary | expand if nominated; localize optimizer/simulation blocker if not |",
                "| counterfactual replication | still blocked unless extraction and corrected simulation pass | no final mask claims |",
                "| D149 bad keyword | repaired by using valid `maxfev`/`frtol` arguments | do not use D149 TEnKF error as scientific blocker |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D150",
                "",
                result.get("interpretation", ""),
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D150 Node 001: TEnKF/NPAS Extraction Localizer",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Next nodes:",
                *(f"- {item}" for item in result.get("next_nodes", [])),
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D150",
        "objective": "valid-CMAES source-faithful TEnKF/NPAS extraction localizer",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_final_shock_extraction_policy",
            "no_independent_counterfactual_replication",
            "no_posterior_validity_claim",
            "no_committee_readiness",
            "no_paper_error_claim",
        ],
    }
    try:
        missing = [rel(path) for path in [PLAN, D149_RUNNER, D149_RESULT] if not path.exists()]
        if missing:
            result["verdict"] = "D150_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        d149 = load_module(D149_RUNNER, "d150_d149")
        raw, _pars, _init, _resid, _sim, _flags = d149.load_d144_arrays()
        lanes = [
            ("default_valid_maxfev", {"maxfev": 400, "frtol": 1e-4, "popsize": 8}),
            ("diagnostic_biject_valid_maxfev", {"maxfev": 400, "frtol": 1e-4, "popsize": 8, "biject": True}),
        ]
        lane_rows: list[dict[str, Any]] = []
        all_exc: list[dict[str, Any]] = []
        for lane, kwargs in lanes:
            row, exc = run_lane(d149, raw, lane=lane, npas_args=kwargs)
            lane_rows.append(row)
            all_exc.extend(exc)
        write_tsv(
            LANE_TSV,
            lane_rows,
            [
                "lane",
                "status",
                "npas_args",
                "setup_seconds",
                "extract_seconds",
                "filter_name",
                "filter_reduced_form",
                "loaded_shape",
                "extract_flag_sum",
                "resid_all_finite",
                "exceedance_count_gt6",
                "top_exceedance_shock",
                "top_exceedance_units",
                "manual_all_finite_explicit_set_par",
                "manual_flag_sum_explicit_set_par",
                "manual_stopped_reason",
                "manual_first_nonfinite_time",
                "manual_first_nonfinite_state",
            ],
        )
        if all_exc:
            write_tsv(EXCEEDANCE_TSV, all_exc, ["lane", "sample", "time_index", "shock_index", "shock", "value", "used_sigma", "filter_sigma_units"])

        source_ok = [
            row
            for row in lane_rows
            if row["lane"] == "default_valid_maxfev"
            and row["status"] == "OK"
            and row["manual_all_finite_explicit_set_par"] is True
            and int(row["manual_flag_sum_explicit_set_par"]) == 0
        ]
        diagnostic_ok = [
            row
            for row in lane_rows
            if row["lane"] != "default_valid_maxfev"
            and row["status"] == "OK"
            and row["manual_all_finite_explicit_set_par"] is True
            and int(row["manual_flag_sum_explicit_set_par"]) == 0
        ]
        if source_ok:
            verdict = "D150_TENKF_NPAS_EXTRACTION_PREFLIGHT_NOMINATED_WITH_NONCLAIMS"
            interpretation = (
                "The default nonlinear TEnKF/NPAS extraction lane completed with valid CMA-ES controls and survived corrected explicit-parameter simulation. "
                "This nominates a source-faithful extraction lane for broader testing, but it is not final counterfactual replication."
            )
            next_nodes = [
                "expand default TEnKF/NPAS extraction to a bounded ranked-draw sample",
                "compare source-faithful extracted shocks with Kalman residual domains",
                "run source-style mask preflights only after multi-draw extraction stability is documented",
            ]
        elif diagnostic_ok:
            verdict = "D150_TENKF_NPAS_EXTRACTION_LOCALIZED_BLOCKER_WITH_EXACT_NEXT_NODES"
            interpretation = (
                "The source-default TEnKF/NPAS lane did not pass, but a diagnostic optimizer variant passed. "
                "This localizes the blocker to extraction optimizer/domain policy rather than the B16 nonlinear transition alone."
            )
            next_nodes = [
                "inspect whether any source or package version justifies the diagnostic optimizer-domain variant",
                "if not justified, localize default NPAS optimizer failure period by period",
                "do not promote the diagnostic lane to final counterfactual evidence",
            ]
        else:
            verdict = "D150_TENKF_NPAS_EXTRACTION_LOCALIZED_BLOCKER_WITH_EXACT_NEXT_NODES"
            interpretation = (
                "With valid CMA-ES controls, D150 still did not establish a source-faithful TEnKF/NPAS extraction lane. "
                "The next node should localize whether NPAS fails at optimizer convergence, shock-domain size, or corrected nonlinear simulation."
            )
            next_nodes = [
                "localize default NPAS failure period-by-period using stored TEnKF smoother samples",
                "test lower-cost optimizer tolerances only as diagnostics",
                "keep counterfactual replication blocked until a source-faithful extraction lane passes",
            ]

        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "lane_summary_tsv": rel(LANE_TSV),
                "exceedance_tsv": rel(EXCEEDANCE_TSV) if all_exc else "not_written",
                "exceedance_rows_written": bool(all_exc),
                "source_ok_count": len(source_ok),
                "diagnostic_ok_count": len(diagnostic_ok),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger_update": rel(GAP_LEDGER),
                "senior_pi_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
                "next_nodes": next_nodes,
            }
        )
        write_records(result)
        return 0 if source_ok else 2
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D150_BLOCKED_BY_SCRIPT_ERROR"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_nodes"] = ["repair D150 script before interpreting extraction evidence"]
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
