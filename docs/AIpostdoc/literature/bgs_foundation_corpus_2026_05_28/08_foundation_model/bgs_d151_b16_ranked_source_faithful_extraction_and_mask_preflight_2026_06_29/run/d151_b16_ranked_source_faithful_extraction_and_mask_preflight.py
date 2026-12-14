#!/usr/bin/env python3
"""D151 ranked B16 source-faithful extraction and mask preflight."""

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

D149 = FOUNDATION / "bgs_d149_b16_extraction_reproducibility_and_source_faithful_preflight_2026_06_29"
D150 = FOUNDATION / "bgs_d150_b16_source_faithful_tenkf_npas_extraction_localizer_2026_06_29"
D144 = FOUNDATION / "bgs_d144_b16_extracted_simulation_stability_gate_2026_06_29"

D149_RUNNER = D149 / "run/d149_b16_extraction_reproducibility_and_source_faithful_preflight.py"
D150_RESULT = D150 / "run/d150_b16_tenkf_npas_extraction_localizer_result.json"
D144_RUNNER = D144 / "run/d144_b16_extracted_simulation_localizer.py"

PLAN = ROOT / "docs/plans/bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_plan_2026_06_29.md"
RESULT_JSON = RUN / "d151_b16_ranked_source_faithful_extraction_and_mask_preflight_result.json"
EXTRACTION_TSV = RUN / "d151_ranked_extraction_summary.tsv"
MASK_TSV = RUN / "d151_ranked_mask_preflight.tsv"
EXCEEDANCE_TSV = RUN / "d151_ranked_exceedances.tsv"
PHASE_RESULT = PKG / "d151_phase_result.md"
GAP_LEDGER = PKG / "d151_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d151.md"
NODE_CARD = PKG / "node_cards/d151_node_001_ranked_source_faithful_extraction_and_mask.md"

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


def exceedance_rows(resid: np.ndarray, shock_names: list[str], sigma_map: dict[str, float], rank: int) -> list[dict[str, Any]]:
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
                            "rank": rank,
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


def mask_variants(resid: np.ndarray, shock_names: list[str]) -> list[tuple[str, np.ndarray, str]]:
    shock_to_idx = {name: idx for idx, name in enumerate(shock_names)}
    out: list[tuple[str, np.ndarray, str]] = []
    masks = [
        ("mask_e_r_after_2007q4_proxy_t140_forward", ["e_r"], 140, None),
        ("mask_e_cbl_all", ["e_cbl"], 0, None),
        ("mask_e_qe_b_all", ["e_qe_b"], 0, None),
        ("mask_e_qe_k_all", ["e_qe_k"], 0, None),
        ("mask_cbl_qeb_qek_all", ["e_cbl", "e_qe_b", "e_qe_k"], 0, None),
    ]
    for label, shocks, start, stop in masks:
        cand = np.asarray(resid, dtype=float).copy()
        missing = []
        for shock in shocks:
            idx = shock_to_idx.get(shock)
            if idx is None:
                missing.append(shock)
            else:
                cand[:, start:stop, idx] = 0.0
        out.append((label, cand, ",".join(missing)))
    return out


def write_records(result: dict[str, Any]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D151 Phase Result: Ranked Source-Faithful Extraction And Mask Preflight",
                "",
                f"Verdict: `{result.get('verdict')}`",
                "",
                result.get("interpretation", ""),
                "",
                "Evidence:",
                f"- Ranked extraction summary: `{rel(EXTRACTION_TSV)}`.",
                f"- Ranked mask preflight: `{rel(MASK_TSV)}`.",
                f"- Shock exceedances: `{rel(EXCEEDANCE_TSV) if result.get('exceedance_rows_written') else 'not written'}`.",
                "",
                "Nonclaims:",
                "- no final shock-extraction policy",
                "- no independent counterfactual replication",
                "- no posterior validity claim",
                "- no committee readiness",
                "- no paper-error claim",
                "- no economic effect-size interpretation",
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
                "# D151 Gap Ledger Update",
                "",
                "| gap | D151 status | next action |",
                "| --- | --- | --- |",
                "| multi-draw source-faithful extraction | see ranked extraction summary | expand sample or localize failures |",
                "| source-mask runtime stability | see mask preflight table | only runtime gate, not economic replication |",
                "| final committee report | needs human-readable integration of D149-D151 corrections | write code/evidence chapter after extraction lane accepted |",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout: D151",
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
                "# D151 Node 001: Ranked Source-Faithful Extraction And Mask",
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
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=4)
    args = parser.parse_args()

    started = time.time()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D151",
        "objective": "bounded ranked source-faithful TEnKF/NPAS extraction and mask preflight",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "runtime": vars(args),
        "non_claims": [
            "no_final_shock_extraction_policy",
            "no_independent_counterfactual_replication",
            "no_posterior_validity_claim",
            "no_committee_readiness",
            "no_paper_error_claim",
            "no_economic_effect_size_interpretation",
        ],
    }
    try:
        missing = [rel(path) for path in [PLAN, D149_RUNNER, D150_RESULT, D144_RUNNER] if not path.exists()]
        if missing:
            result["verdict"] = "D151_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        d149 = load_module(D149_RUNNER, "d151_d149")
        d144 = load_module(D144_RUNNER, "d151_d144")
        wrapper, mod, param_names, loaded = d149.setup_wrapper(linear=False)
        state_names = [str(x) for x in getattr(mod, "vv", [])]
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]

        extraction_rows: list[dict[str, Any]] = []
        mask_rows: list[dict[str, Any]] = []
        all_exc: list[dict[str, Any]] = []
        for rank in range(args.draws):
            row: dict[str, Any] = {"rank": rank}
            try:
                raw, selection = d144.selected_raw_draw(wrapper, d144.SOURCE_BACKEND, rank)
                row.update(
                    {
                        "backend_log_prob": selection.get("log_prob", ""),
                        "backend_step": selection.get("step", ""),
                        "backend_walker": selection.get("walker", ""),
                    }
                )
                extract_started = time.perf_counter()
                epsd = mod.extract(
                    raw.reshape(1, -1),
                    nsamples=1,
                    bound_sigma=BOUND_SIGMA,
                    seed=151 + rank,
                    nattemps=1,
                    accept_failure=False,
                    verbose=False,
                    debug=True,
                    maxfev=400,
                    frtol=1e-4,
                    popsize=8,
                )
                extract_seconds = time.perf_counter() - extract_started
                resid = np.asarray(epsd["resid"], dtype=float)
                init = np.asarray(epsd["init"], dtype=float)
                pars = np.asarray(epsd["pars"], dtype=float)
                sim = d149.simulate_manual(mod, init, resid, state_names, f"rank{rank}_baseline_explicit_set_par", par=pars[0])
                sigma = d149.used_sigma_map(mod, raw, param_names, shock_names)
                exc = exceedance_rows(resid, shock_names, sigma, rank)
                all_exc.extend(exc)
                row.update(
                    {
                        "status": "OK",
                        "extract_seconds": round(extract_seconds, 6),
                        "filter_name": getattr(getattr(mod, "filter", None), "name", ""),
                        "extract_flag_sum": int(np.asarray(epsd.get("flags", [])).sum()),
                        "resid_all_finite": bool(np.isfinite(resid).all()),
                        "exceedance_count_gt6": len(exc),
                        "top_exceedance_shock": exc[0]["shock"] if exc else "",
                        "top_exceedance_units": exc[0]["filter_sigma_units"] if exc else "",
                        "baseline_all_finite": sim["all_finite"],
                        "baseline_flag_sum": sim["simulate_flag_sum"],
                        "baseline_stopped_reason": sim["stopped_reason"],
                        "baseline_first_nonfinite_time": sim["first_nonfinite_time"],
                        "baseline_first_nonfinite_state": sim["first_nonfinite_state"],
                        "epsd_npz": rel(OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz"),
                    }
                )
                np.savez_compressed(OUTPUT / f"d151_rank{rank}_default_tenkf_npas_epsd.npz", pars=pars, init=init, resid=resid, flags=np.asarray(epsd.get("flags", [])), raw=raw)
                if row["baseline_all_finite"] and int(row["baseline_flag_sum"]) == 0:
                    for mask_label, masked_resid, missing in mask_variants(resid, shock_names):
                        mrow = d149.simulate_manual(mod, init, masked_resid, state_names, f"rank{rank}_{mask_label}_explicit_set_par", par=pars[0])
                        mrow.update(
                            {
                                "rank": rank,
                                "mask": mask_label,
                                "missing_shocks": missing,
                            }
                        )
                        mask_rows.append(mrow)
            except Exception as exc_obj:  # noqa: BLE001
                row.update(
                    {
                        "status": f"ERROR:{type(exc_obj).__name__}:{exc_obj}",
                        "extract_seconds": "",
                        "filter_name": getattr(getattr(mod, "filter", None), "name", ""),
                        "extract_flag_sum": "",
                        "resid_all_finite": "",
                        "exceedance_count_gt6": "",
                        "top_exceedance_shock": "",
                        "top_exceedance_units": "",
                        "baseline_all_finite": "",
                        "baseline_flag_sum": "",
                        "baseline_stopped_reason": "",
                        "baseline_first_nonfinite_time": "",
                        "baseline_first_nonfinite_state": "",
                        "epsd_npz": "",
                    }
                )
            extraction_rows.append(row)
            write_tsv(
                EXTRACTION_TSV,
                extraction_rows,
                [
                    "rank",
                    "backend_log_prob",
                    "backend_step",
                    "backend_walker",
                    "status",
                    "extract_seconds",
                    "filter_name",
                    "extract_flag_sum",
                    "resid_all_finite",
                    "exceedance_count_gt6",
                    "top_exceedance_shock",
                    "top_exceedance_units",
                    "baseline_all_finite",
                    "baseline_flag_sum",
                    "baseline_stopped_reason",
                    "baseline_first_nonfinite_time",
                    "baseline_first_nonfinite_state",
                    "epsd_npz",
                ],
            )
            if mask_rows:
                write_tsv(
                    MASK_TSV,
                    mask_rows,
                    [
                        "rank",
                        "mask",
                        "missing_shocks",
                        "variant",
                        "explicit_set_par",
                        "set_par_ok",
                        "set_par_message",
                        "all_finite",
                        "simulate_flag_sum",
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
                    ],
                )
            if all_exc:
                write_tsv(EXCEEDANCE_TSV, all_exc, ["rank", "sample", "time_index", "shock_index", "shock", "value", "used_sigma", "filter_sigma_units"])

        passed_extractions = [
            row
            for row in extraction_rows
            if row.get("status") == "OK"
            and row.get("resid_all_finite") is True
            and int(row.get("extract_flag_sum", 9999)) == 0
            and row.get("baseline_all_finite") is True
            and int(row.get("baseline_flag_sum", 9999)) == 0
        ]
        mask_failures = [
            row
            for row in mask_rows
            if not (row.get("all_finite") is True and int(row.get("simulate_flag_sum", 9999)) == 0)
        ]
        if len(passed_extractions) == args.draws and not mask_failures:
            verdict = "D151_RANKED_SOURCE_FAITHFUL_EXTRACTION_AND_MASK_PREFLIGHT_PASS_WITH_NONCLAIMS"
            interpretation = (
                f"D151 passed default source-faithful TEnKF/NPAS extraction and corrected simulation for all {args.draws} ranked draws, "
                "and the bounded source-style mask preflights were mechanically stable. This clears a runtime preflight gate only."
            )
            next_nodes = [
                "expand source-faithful extraction/mask sample size before economic counterfactual comparison",
                "compute human-readable counterfactual summaries against paper targets with explicit nonclaims",
                "integrate D149-D151 extraction correction into the final code/report chapter",
            ]
        else:
            verdict = "D151_RANKED_SOURCE_FAITHFUL_EXTRACTION_OR_MASK_PREFLIGHT_BLOCKED_WITH_EXACT_NEXT_NODES"
            interpretation = (
                "D151 did not pass the bounded ranked source-faithful extraction and mask gate for every requested draw. "
                "The failed rows define the next debugging node."
            )
            next_nodes = [
                "localize failed ranked extraction or mask row from D151 tables",
                "do not run full counterfactual comparison until all requested ranked rows pass",
                "if failures are optimizer budget only, test a larger bounded maxfev ladder",
            ]
        result.update(
            {
                "verdict": verdict,
                "interpretation": interpretation,
                "loaded_shape": list(getattr(loaded, "shape", [])),
                "requested_draws": args.draws,
                "passed_extraction_count": len(passed_extractions),
                "mask_failure_count": len(mask_failures),
                "ranked_extraction_tsv": rel(EXTRACTION_TSV),
                "mask_preflight_tsv": rel(MASK_TSV) if mask_rows else "not_written",
                "exceedance_tsv": rel(EXCEEDANCE_TSV) if all_exc else "not_written",
                "exceedance_rows_written": bool(all_exc),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger_update": rel(GAP_LEDGER),
                "senior_pi_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
                "next_nodes": next_nodes,
            }
        )
        write_records(result)
        return 0 if len(passed_extractions) == args.draws and not mask_failures else 2
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D151_BLOCKED_BY_SCRIPT_ERROR"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_nodes"] = ["repair D151 script before interpreting ranked extraction evidence"]
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
