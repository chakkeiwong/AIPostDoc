#!/usr/bin/env python3
"""D350 constrained Appendix I/J/K continuation extension.

This imports D349's constrained evaluator and reruns it from D349 candidates
with a larger bounded budget. It remains pre-sampler evidence only.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d350_appendix_ijk_constrained_continuation_extension_plan_2026_07_02.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D349_SUMMARY = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_constrained_continuation_summary.tsv"

RESULT_JSON = RUN / "d350_constrained_continuation_extension_result.json"
SUMMARY_TSV = RUN / "d350_constrained_extension_summary.tsv"
TRACE_TSV = RUN / "d350_constrained_extension_trace.tsv"
ROUND_TSV = RUN / "d350_constrained_extension_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d350_constrained_extension_final_cloud.tsv"
ROUTE_TSV = RUN / "d350_route_matrix.tsv"
MANIFEST_TSV = RUN / "d350_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d350_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d350.md"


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def safe_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def load_d349() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for row in read_tsv(D349_SUMMARY):
        out[row["seed"]] = row
    return out


def copy_candidate_to_local(source: Path, seed: str) -> Path:
    data = json.loads(source.read_text(encoding="utf-8"))
    data.setdefault("lineage", {})["d350_source_candidate"] = rel(source)
    data.setdefault("lineage", {})["d350_note"] = "D350 starts from D349 constrained candidate."
    stem = f"{seed}_d349_start_for_d350.json"
    dest = LOCAL / stem
    dest.write_text(json.dumps(data, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    return dest


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D350",
        "objective": "Appendix I/J/K constrained continuation extension from D349",
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_appendix_replication", "no_paper_error"],
    }
    required = [PLAN, D349_SCRIPT, D349_SUMMARY]
    missing = [p for p in required if not p.exists()]
    if missing:
        result.update({"verdict": "D350_CONSTRAINED_EXTENSION_BLOCKED", "missing": [rel(p) for p in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    d349 = load_module(D349_SCRIPT, "d350_d349")
    d349.PKG = PKG
    d349.RUN = RUN
    d349.LOCAL = LOCAL
    d349.NODE_DIR = NODE_DIR
    d349.PLAN = PLAN
    d349.RESULT_JSON = RESULT_JSON
    d349.MAX_ROUNDS = 36
    d349.TOP_DIRECTIONS_PER_ROUND = 24
    d349.MAX_TOTAL_EVALS_PER_SEED = 7600
    d349.STEP_MULTIPLIERS = [1.0, 0.5, 0.25, 0.125, 0.0625]
    d349.D309 = d349.load_module(d349.D309_SCRIPT, "d350_d349_d309")
    d349.D341 = d349.load_module(d349.D341_SCRIPT, "d350_d349_d341")
    d349.D341.D309 = d349.D309

    d349_rows = load_d349()
    summaries: list[dict[str, Any]] = []
    warm_rows: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    rounds: list[dict[str, Any]] = []
    clouds: list[dict[str, Any]] = []
    for seed, row in sorted(d349_rows.items()):
        source = ROOT / row["candidate_json"]
        if not source.exists():
            summaries.append({"seed": seed, "continuation_status": "blocked_missing_d349_candidate", "error": rel(source)})
            continue
        local_start = copy_candidate_to_local(source, seed)
        summary, warm, trace, round_rows, cloud_rows = d349.run_seed(
            seed,
            local_start,
            safe_float(row.get("final_lprob")),
            "d349_constrained_extension",
        )
        summary["d349_final_lprob"] = safe_float(row.get("final_lprob"))
        summary["d349_best_cloud_gain"] = safe_float(row.get("final_best_cloud_gain"))
        summary["d349_improving_cloud_rate"] = safe_float(row.get("final_improving_cloud_rate"))
        summary["d350_best_gain_delta_vs_d349"] = (
            safe_float(row.get("final_best_cloud_gain")) - safe_float(summary.get("final_best_cloud_gain"))
            if math.isfinite(safe_float(row.get("final_best_cloud_gain"))) and math.isfinite(safe_float(summary.get("final_best_cloud_gain")))
            else math.nan
        )
        summary["d350_improve_rate_delta_vs_d349"] = (
            safe_float(row.get("final_improving_cloud_rate")) - safe_float(summary.get("final_improving_cloud_rate"))
            if math.isfinite(safe_float(row.get("final_improving_cloud_rate"))) and math.isfinite(safe_float(summary.get("final_improving_cloud_rate")))
            else math.nan
        )
        summaries.append(summary)
        warm_rows.extend(warm)
        traces.extend(trace)
        rounds.extend(round_rows)
        clouds.extend(cloud_rows)

    routes = d349.build_routes(summaries)
    if summaries and all(s.get("continuation_status") == "constrained_continuation_pass" for s in summaries):
        verdict = "D350_CONSTRAINED_EXTENSION_PASS"
    elif any(s.get("continuation_status") in {"constrained_continuation_pass", "constrained_continuation_partial_warning"} for s in summaries):
        verdict = "D350_CONSTRAINED_EXTENSION_PARTIAL"
    else:
        verdict = "D350_CONSTRAINED_EXTENSION_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "restart",
            "d348_route",
            "appendix",
            "setup_status",
            "continuation_status",
            "loaded_rows",
            "d347_lprob",
            "d349_final_lprob",
            "warm_start_variant",
            "warm_start_lprob",
            "warm_start_gain_vs_d347",
            "final_constraint_ok",
            "final_constraint_issues",
            "final_lprob",
            "final_lprob_gain_vs_warm",
            "final_lprob_gain_vs_d347",
            "accepted_move_count",
            "round_count",
            "stop_reason",
            "eval_total",
            "eval_warm",
            "eval_cloud",
            "eval_trial",
            "constraint_rejected_count",
            "final_cloud_complete",
            "final_cloud_point_count",
            "final_evaluated_cloud_count",
            "final_rejected_cloud_count",
            "final_finite_cloud_count",
            "final_finite_cloud_rate",
            "final_improving_cloud_count",
            "final_improving_cloud_rate",
            "final_best_cloud_gain",
            "d349_best_cloud_gain",
            "d350_best_gain_delta_vs_d349",
            "d349_improving_cloud_rate",
            "d350_improve_rate_delta_vs_d349",
            "final_worst_cloud_gain",
            "final_top_improving_cloud_parameters",
            "final_top_families",
            "sig_l",
            "rootb1",
            "rootb2",
            "rootk1",
            "rootk2",
            "root_gap_min",
            "candidate_json",
            "candidate_npz",
            "candidate_json_sha256",
            "candidate_npz_sha256",
            "error",
            "traceback_tail",
        ],
    )
    write_tsv(
        TRACE_TSV,
        traces,
        ["seed", "restart", "round", "parameter_index", "parameter", "family", "direction", "multiplier", "step", "trial_value", "previous_lprob", "trial_lprob", "gain_vs_previous", "accepted", "move_status", "error"],
    )
    write_tsv(
        ROUND_TSV,
        rounds,
        ["seed", "restart", "round", "pre_round_lprob", "pre_improving_cloud_rate", "pre_best_cloud_gain", "pre_rejected_cloud_count", "pre_top_improving_cloud_parameters", "pre_top_families", "accepted_this_round", "round_lprob_gain", "round_stop_reason"],
    )
    write_tsv(
        FINAL_CLOUD_TSV,
        clouds,
        ["seed", "restart", "family", "parameter_index", "parameter", "direction", "sign", "center_value", "proposal_scale", "scale_source", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "move_status", "error"],
    )
    write_tsv(ROUTE_TSV, routes, ["seed", "status", "evidence", "committee_effect", "nonclaim", "next_action"])

    result.update(
        {
            "verdict": verdict,
            "elapsed_seconds": time.time() - started,
            "max_rounds": d349.MAX_ROUNDS,
            "max_total_evals_per_seed": d349.MAX_TOTAL_EVALS_PER_SEED,
            "summaries": summaries,
            "artifacts": {
                "summary": rel(SUMMARY_TSV),
                "trace": rel(TRACE_TSV),
                "rounds": rel(ROUND_TSV),
                "final_cloud": rel(FINAL_CLOUD_TSV),
                "route": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
            },
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    MANIFEST_TSV.write_text(
        "artifact\tpath\tsha256\n"
        + "\n".join(
            f"{name}\t{rel(path)}\t{sha256(path) if path.exists() else ''}"
            for name, path in [
                ("plan", PLAN),
                ("script", Path(__file__).resolve()),
                ("result_json", RESULT_JSON),
                ("summary", SUMMARY_TSV),
                ("trace", TRACE_TSV),
                ("rounds", ROUND_TSV),
                ("cloud", FINAL_CLOUD_TSV),
                ("route", ROUTE_TSV),
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    route_lines = "\n".join(
        f"| {s.get('seed')} | {s.get('continuation_status')} | final gain vs D349 `{safe_float(s.get('final_lprob')) - safe_float(s.get('d349_final_lprob')) if math.isfinite(safe_float(s.get('final_lprob'))) and math.isfinite(safe_float(s.get('d349_final_lprob'))) else math.nan}`; best gain `{s.get('final_best_cloud_gain')}` vs D349 `{s.get('d349_best_cloud_gain')}`; improve rate `{s.get('final_improving_cloud_rate')}` | `{s.get('final_top_improving_cloud_parameters')}` |"
        for s in summaries
    )
    PHASE_RESULT.write_text(
        f"""# D350 Phase Result: Appendix I/J/K Constrained Continuation Extension

Date: 2026-07-02

Verdict: `{verdict}`

D350 continued from D349 constrained candidates with the same source-consistency
guards. It did not edit source YAML/data/model files and did not run covariance,
posterior sampling, MCMC, counterfactuals, or Appendix output replication.

## Route Matrix

| seed | status | evidence | remaining top directions |
| --- | --- | --- | --- |
{route_lines}

## Artifacts

- Summary: `run/d350_constrained_extension_summary.tsv`
- Trace: `run/d350_constrained_extension_trace.tsv`
- Round summary: `run/d350_constrained_extension_round_summary.tsv`
- Final cloud: `run/d350_constrained_extension_final_cloud.tsv`
- Route matrix: `run/d350_route_matrix.tsv`

## Nonclaims

- No Appendix I/J/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, or paper-error claim is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D350 Constrained Continuation Extension

D350 verdict: `{verdict}`.

D350 tests whether D349 stopped because of budget rather than a true local
blocker. Any candidate remains pre-sampler until a separate covariance/mode
certificate passes.
""",
        encoding="utf-8",
    )
    for s in summaries:
        (NODE_DIR / f"d350_node_{s.get('seed')}.md").write_text(
            f"""# D350 Node: {s.get('seed')}

- Status: `{s.get('continuation_status')}`.
- Final gain vs D349: `{safe_float(s.get('final_lprob')) - safe_float(s.get('d349_final_lprob')) if math.isfinite(safe_float(s.get('final_lprob'))) and math.isfinite(safe_float(s.get('d349_final_lprob'))) else math.nan}`.
- Final constraints: `{s.get('final_constraint_ok')}` / `{s.get('final_constraint_issues')}`.
- Final cloud: finite `{s.get('final_finite_cloud_count')}/{s.get('final_evaluated_cloud_count')}`, improve rate `{s.get('final_improving_cloud_rate')}`, best gain `{s.get('final_best_cloud_gain')}`.
- Nonclaim: no posterior/covariance/sampler/Appendix replication/final BGS claim.
""",
            encoding="utf-8",
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if verdict != "D350_CONSTRAINED_EXTENSION_BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
