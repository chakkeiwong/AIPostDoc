#!/usr/bin/env python3
"""D347 family-directed Appendix I/J/K bounded continuation.

This is a thin orchestrator around the D346 bounded evaluator. It changes the
input candidates and comparator/cloud sources; it does not edit source models
or launch covariance/MCMC/sampler work.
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

PLAN = ROOT / "docs/plans/bgs_d347_appendix_ijk_family_directed_continuation_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D341_SCRIPT = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_appendix_i_j_k_honest_budget_mode_continuation.py"
D346_SCRIPT = BASE / "bgs_d346_appendix_ik_root_repaired_continuation_2026_07_02/run/d346_appendix_ik_root_repaired_continuation.py"

D341_SUMMARY = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_mode_continuation_seed_summary.tsv"
D341_CLOUD = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_final_cloud_table.tsv"
D341_LOCAL = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/local_outputs"
D346_SUMMARY = BASE / "bgs_d346_appendix_ik_root_repaired_continuation_2026_07_02/run/d346_root_repaired_continuation_summary.tsv"
D346_CLOUD = BASE / "bgs_d346_appendix_ik_root_repaired_continuation_2026_07_02/run/d346_root_repaired_final_cloud.tsv"

RESULT_JSON = RUN / "d347_appendix_ijk_family_directed_continuation_result.json"
SUMMARY_TSV = RUN / "d347_family_directed_continuation_summary.tsv"
TRACE_TSV = RUN / "d347_family_directed_continuation_trace.tsv"
ROUND_TSV = RUN / "d347_family_directed_continuation_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d347_family_directed_final_cloud.tsv"
ROUTE_TSV = RUN / "d347_family_directed_route_matrix.tsv"
MANIFEST_TSV = RUN / "d347_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d347_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d347.md"
NODE_CARD = NODE_DIR / "d347_node_001_family_directed_continuation.md"

MAX_ROUNDS = 16
TOP_DIRECTIONS_PER_ROUND = 24
MAX_TOTAL_EVALS_PER_SEED = 4000
ROOT_NAMES = ["rootb1", "rootb2", "rootk1", "rootk2"]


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


def rows_by_seed(path: Path) -> dict[str, list[dict[str, str]]]:
    out: dict[str, list[dict[str, str]]] = {}
    for row in read_tsv(path):
        out.setdefault(row["seed"], []).append(row)
    return out


def comparator_from_summary(path: Path, seeds: set[str]) -> dict[str, dict[str, float]]:
    out = {}
    for row in read_tsv(path):
        if row["seed"] in seeds:
            out[row["seed"]] = {
                "final_lprob": safe_float(row.get("final_lprob")),
                "final_best_cloud_gain": safe_float(row.get("final_best_cloud_gain")),
                "final_improving_cloud_rate": safe_float(row.get("final_improving_cloud_rate")),
            }
    return out


def candidate_from_summary(path: Path, seed: str) -> Path:
    rows = [row for row in read_tsv(path) if row["seed"] == seed]
    if not rows:
        raise RuntimeError(f"missing summary row for {seed}")
    candidate = ROOT / rows[0]["candidate_json"]
    if not candidate.exists():
        raise RuntimeError(f"missing candidate for {seed}: {candidate}")
    return candidate


def d341_candidate(seed: str) -> Path:
    mapping = {
        "appendix_j_strict_1983q1_2008q2": D341_LOCAL / "appendix_j_strict_1983q1_2008q2_honest_budget_mode_continuation_candidate.json",
        "appendix_j_strict_1983q1_2008q3": D341_LOCAL / "appendix_j_strict_1983q1_2008q3_honest_budget_mode_continuation_candidate.json",
    }
    return mapping[seed]


def family_counts(top_families: str) -> str:
    counts: dict[str, int] = {}
    for item in [x for x in str(top_families).split(";") if x]:
        if "=" in item:
            family = item.split("=", 1)[1]
            counts[family] = counts.get(family, 0) + 1
    return ";".join(f"{k}:{v}" for k, v in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))


def safe_candidate_roots(names: list[str], vector: np.ndarray) -> dict[str, float]:
    idx = {name: i for i, name in enumerate(names)}
    return {name: float(vector[idx[name]]) if name in idx else math.nan for name in ROOT_NAMES}


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for s in summaries:
        status = str(s.get("continuation_status", "unknown"))
        cleared = status == "root_repaired_continuation_pass"
        if cleared:
            effect = "cloud screen cleared; separate covariance/mode-certificate preflight is justified"
            next_action = "patch bounded covariance/mode-certificate preflight"
        elif status == "root_repaired_continuation_partial_warning":
            effect = "candidate improved but remains pre-sampler"
            next_action = "continue only if family ledger shows finite source-backed slope; otherwise preserve blocker"
        else:
            effect = "continuation blocked"
            next_action = "inspect setup/evaluation blocker before further runtime"
        rows.append(
            {
                "seed": s.get("seed"),
                "restart": s.get("restart"),
                "status": status,
                "evidence": (
                    f"gain_vs_base={s.get('final_lprob_gain_vs_base')} gain_vs_comparator={s.get('final_lprob_gain_vs_d341')} "
                    f"accepted={s.get('accepted_move_count')} evals={s.get('eval_total')} "
                    f"final_finite={s.get('final_finite_cloud_count')}/{s.get('final_cloud_point_count')} "
                    f"improve_rate={s.get('final_improving_cloud_rate')} best_gain={s.get('final_best_cloud_gain')} "
                    f"family_counts={family_counts(str(s.get('final_top_families', '')))}"
                ),
                "committee_effect": effect,
                "nonclaim": "bounded deterministic local continuation only; not posterior/covariance/MCMC/Appendix replication",
                "next_action": next_action,
            }
        )
    return rows


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D347",
        "objective": "Appendix I/J/K family-directed bounded continuation",
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "max_rounds": MAX_ROUNDS,
        "max_total_evals_per_seed": MAX_TOTAL_EVALS_PER_SEED,
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_appendix_replication", "no_paper_error"],
    }
    missing = [p for p in [PLAN, D309_SCRIPT, D341_SCRIPT, D346_SCRIPT, D341_SUMMARY, D341_CLOUD, D346_SUMMARY, D346_CLOUD] if not p.exists()]
    if missing:
        result.update({"verdict": "D347_APPENDIX_IJK_FAMILY_CONTINUATION_BLOCKED", "missing": [rel(p) for p in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    D309 = load_module(D309_SCRIPT, "d347_d309")
    D341 = load_module(D341_SCRIPT, "d347_d341")
    D346 = load_module(D346_SCRIPT, "d347_d346")

    D341.D309 = D309
    D346.D309 = D309
    D346.D341 = D341
    D346.LOCAL = LOCAL
    D346.candidate_roots = safe_candidate_roots
    D346.MAX_ROUNDS = MAX_ROUNDS
    D346.TOP_DIRECTIONS_PER_ROUND = TOP_DIRECTIONS_PER_ROUND
    D346.MAX_TOTAL_EVALS_PER_SEED = MAX_TOTAL_EVALS_PER_SEED

    ik_seeds = {"appendix_i_endogenous_qe_source_seed", "appendix_k_extended_1983q1_2019q4"}
    j_seeds = {"appendix_j_strict_1983q1_2008q2", "appendix_j_strict_1983q1_2008q3"}
    d346_comp = comparator_from_summary(D346_SUMMARY, ik_seeds)
    d341_comp = comparator_from_summary(D341_SUMMARY, j_seeds)
    d346_cloud = rows_by_seed(D346_CLOUD)
    d341_cloud = rows_by_seed(D341_CLOUD)

    def comparators() -> dict[str, dict[str, float]]:
        return {**d346_comp, **d341_comp}

    def cloud_rows(seed: str, restart: str) -> list[dict[str, str]]:
        if seed in ik_seeds:
            return d346_cloud.get(seed, [])
        return d341_cloud.get(seed, [])

    D346.d341_comparators = comparators
    D346.d345_cloud_rows = cloud_rows

    tasks = [
        ("appendix_i_endogenous_qe_source_seed", "d346_best", candidate_from_summary(D346_SUMMARY, "appendix_i_endogenous_qe_source_seed"), None),
        ("appendix_k_extended_1983q1_2019q4", "d346_best", candidate_from_summary(D346_SUMMARY, "appendix_k_extended_1983q1_2019q4"), None),
        ("appendix_j_strict_1983q1_2008q2", "d341_best", d341_candidate("appendix_j_strict_1983q1_2008q2"), None),
        ("appendix_j_strict_1983q1_2008q3", "d341_best", d341_candidate("appendix_j_strict_1983q1_2008q3"), None),
    ]

    summaries: list[dict[str, Any]] = []
    traces: list[dict[str, Any]] = []
    rounds: list[dict[str, Any]] = []
    clouds: list[dict[str, Any]] = []
    for task in tasks:
        summary, trace, round_rows, cloud_rows_out = D346.run_seed(*task)
        summary["comparator_source"] = "D346" if task[0] in ik_seeds else "D341"
        summaries.append(summary)
        traces.extend(trace)
        rounds.extend(round_rows)
        clouds.extend(cloud_rows_out)

    routes = build_route_rows(summaries)
    pass_count = sum(1 for s in summaries if s.get("continuation_status") == "root_repaired_continuation_pass")
    partial_count = sum(1 for s in summaries if s.get("continuation_status") == "root_repaired_continuation_partial_warning")
    if summaries and pass_count == len(summaries):
        verdict = "D347_APPENDIX_IJK_FAMILY_CONTINUATION_PASS"
    elif pass_count or partial_count:
        verdict = "D347_APPENDIX_IJK_FAMILY_CONTINUATION_PARTIAL"
    else:
        verdict = "D347_APPENDIX_IJK_FAMILY_CONTINUATION_BLOCKED"

    write_tsv(
        SUMMARY_TSV,
        summaries,
        [
            "seed",
            "restart",
            "appendix",
            "comparator_source",
            "setup_status",
            "continuation_status",
            "loaded_rows",
            "base_lprob",
            "base_lprob_gain_vs_d341",
            "final_lprob",
            "final_lprob_gain_vs_base",
            "final_lprob_gain_vs_d341",
            "accepted_move_count",
            "round_count",
            "stop_reason",
            "eval_total",
            "eval_base",
            "eval_cloud",
            "eval_trial",
            "final_cloud_complete",
            "final_finite_cloud_count",
            "final_cloud_point_count",
            "final_finite_cloud_rate",
            "final_improving_cloud_count",
            "final_improving_cloud_rate",
            "final_best_cloud_gain",
            "final_worst_cloud_gain",
            "final_top_improving_cloud_parameters",
            "final_top_families",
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
        [
            "seed",
            "restart",
            "round",
            "parameter_index",
            "parameter",
            "family",
            "direction",
            "multiplier",
            "step",
            "trial_value",
            "previous_lprob",
            "trial_lprob",
            "gain_vs_previous",
            "accepted",
            "move_status",
            "error",
        ],
    )
    write_tsv(
        ROUND_TSV,
        rounds,
        [
            "seed",
            "restart",
            "round",
            "pre_round_lprob",
            "pre_improving_cloud_rate",
            "pre_best_cloud_gain",
            "pre_top_improving_cloud_parameters",
            "pre_top_families",
            "accepted_this_round",
            "round_lprob_gain",
            "round_stop_reason",
        ],
    )
    write_tsv(
        FINAL_CLOUD_TSV,
        clouds,
        [
            "seed",
            "restart",
            "family",
            "parameter_index",
            "parameter",
            "direction",
            "sign",
            "center_value",
            "proposal_scale",
            "scale_source",
            "trial_value",
            "lprior",
            "llike",
            "lprob",
            "gain_vs_center",
            "all_finite",
            "move_status",
            "error",
        ],
    )
    write_tsv(ROUTE_TSV, routes, ["seed", "restart", "status", "evidence", "committee_effect", "nonclaim", "next_action"])

    result.update(
        {
            "verdict": verdict,
            "elapsed_seconds": time.time() - started,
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
        f"| {r['seed']} | {r['restart']} | {r['status']} | {r['evidence']} | {r['committee_effect']} | {r['nonclaim']} | {r['next_action']} |"
        for r in routes
    )
    PHASE_RESULT.write_text(
        f"""# D347 Phase Result: Appendix I/J/K Family-Directed Continuation

Date: 2026-07-02

Verdict: `{verdict}`

D347 ran a bounded family-directed deterministic continuation from the current
best Appendix I/J/K candidates. It did not edit source YAML/data/model files
and did not run covariance construction, MCMC, posterior sampling,
counterfactuals, or Appendix replication commands.

## Route Matrix

| seed | restart | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- | --- |
{route_lines}

## Artifacts

- Summary: `run/d347_family_directed_continuation_summary.tsv`
- Trace: `run/d347_family_directed_continuation_trace.tsv`
- Round summary: `run/d347_family_directed_continuation_round_summary.tsv`
- Final cloud: `run/d347_family_directed_final_cloud.tsv`
- Route matrix: `run/d347_family_directed_route_matrix.tsv`

## Nonclaims

- No Appendix I/J/K posterior mode, covariance, or sampler readiness is
  certified.
- No Appendix I/J/K table/figure replication is certified.
- No source YAML edit or published-paper error claim is made.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D347 Family-Directed Continuation

D347 verdict: `{verdict}`.

This phase continues the current best I/J/K candidates under a bounded
ordinary-family mode-readiness contract. It remains pre-sampler evidence only.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D347 Node 001: Family-Directed I/J/K Continuation

- Node type: bounded deterministic Appendix I/J/K mode-continuation diagnostic.
- Verdict: `{verdict}`.
- Inputs: D346 I/K candidates and D341 J candidates.
- Nonclaim: no posterior mode, covariance, MCMC, appendix replication, OBC
  validation, structural effect-size, paper-error, or final full-BGS claim.
""",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if verdict != "D347_APPENDIX_IJK_FAMILY_CONTINUATION_BLOCKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
