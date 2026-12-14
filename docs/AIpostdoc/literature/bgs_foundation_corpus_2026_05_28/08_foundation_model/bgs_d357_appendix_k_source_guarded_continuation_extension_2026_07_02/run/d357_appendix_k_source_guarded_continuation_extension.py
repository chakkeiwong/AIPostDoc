#!/usr/bin/env python3
"""D357 Appendix K source-guarded continuation extension.

This imports D356's source-guarded continuation machinery, starts from D356's
final candidates, and adds a slope-decay comparison against D356.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import os
import platform
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d357_appendix_k_source_guarded_continuation_extension_plan_2026_07_02.md"
D356_SCRIPT = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_appendix_k_source_guarded_continuation.py"
D356_SUMMARY = BASE / "bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/run/d356_summary.tsv"

RESULT_JSON = RUN / "d357_appendix_k_source_guarded_extension_result.json"
START_TSV = RUN / "d357_start_screen.tsv"
TRACE_TSV = RUN / "d357_source_guarded_trace.tsv"
ROUND_TSV = RUN / "d357_round_summary.tsv"
FINAL_CLOUD_TSV = RUN / "d357_final_cloud.tsv"
SUMMARY_TSV = RUN / "d357_summary.tsv"
ROUTE_TSV = RUN / "d357_route_matrix.tsv"
SLOPE_TSV = RUN / "d357_slope_decay.tsv"
MANIFEST_TSV = RUN / "d357_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d357_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d357.md"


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


def safe_float(value: Any) -> float:
    try:
        if value is None or value == "":
            return float("nan")
        return float(value)
    except (TypeError, ValueError):
        return float("nan")


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def json_default(obj: Any) -> Any:
    try:
        import numpy as np

        if isinstance(obj, np.integer):
            return int(obj)
        if isinstance(obj, np.floating):
            return float(obj)
        if isinstance(obj, np.bool_):
            return bool(obj)
        if isinstance(obj, np.ndarray):
            return obj.tolist()
    except Exception:
        pass
    return str(obj)


def parse_top_gain(top: str, parameter: str) -> float:
    for item in [x for x in str(top).split(";") if x]:
        parts = item.split(":")
        if len(parts) >= 4 and parts[1] == parameter:
            return safe_float(parts[3])
    return float("nan")


def slope_decay_rows(d356_rows: list[dict[str, str]], d357_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    old_by_start = {row["start_variant"]: row for row in d356_rows}
    rows: list[dict[str, Any]] = []
    for row in d357_rows:
        start = str(row["start_variant"]).replace("_d356", "")
        old = old_by_start.get(start, {})
        old_best = safe_float(old.get("final_best_cloud_gain"))
        new_best = safe_float(row.get("final_best_cloud_gain"))
        old_rate = safe_float(old.get("final_improving_cloud_rate"))
        new_rate = safe_float(row.get("final_improving_cloud_rate"))
        old_sig_cbl = parse_top_gain(old.get("final_top_improving_cloud_parameters", ""), "sig_cbl")
        new_sig_cbl = parse_top_gain(row.get("final_top_improving_cloud_parameters", ""), "sig_cbl")
        rows.append(
            {
                "start_variant": row["start_variant"],
                "d356_final_lprob": old.get("final_lprob", ""),
                "d357_final_lprob": row.get("final_lprob"),
                "lprob_gain_vs_d356": safe_float(row.get("final_lprob")) - safe_float(old.get("final_lprob")),
                "d356_best_gain": old_best,
                "d357_best_gain": new_best,
                "best_gain_delta": old_best - new_best,
                "d356_improve_rate": old_rate,
                "d357_improve_rate": new_rate,
                "improve_rate_delta": old_rate - new_rate,
                "d356_sig_cbl_gain": old_sig_cbl,
                "d357_sig_cbl_gain": new_sig_cbl,
                "sig_cbl_gain_delta": old_sig_cbl - new_sig_cbl,
                "d357_top": row.get("final_top_improving_cloud_parameters", ""),
                "d357_guard": f"{row.get('final_guard_ok')}:{row.get('final_guard_issues')}",
            }
        )
    return rows


def route_from_decay(d356: Any, summaries: list[dict[str, Any]], decay: list[dict[str, Any]]) -> dict[str, Any]:
    base_route = d356.build_route(summaries)
    if base_route["status"] == "pass":
        route = "appendix_k_source_guarded_extension_pass"
        status = "pass"
        next_action = "plan covariance/mode-certificate preflight for the package-local K candidate"
    else:
        best = sorted(decay, key=lambda row: safe_float(row.get("d357_best_gain")))[0] if decay else {}
        new_best = safe_float(best.get("d357_best_gain"))
        new_rate = safe_float(best.get("d357_improve_rate"))
        sig_cbl = safe_float(best.get("d357_sig_cbl_gain"))
        best_delta = safe_float(best.get("best_gain_delta"))
        if new_best > 1.0 and new_rate > 0.35 and sig_cbl > 1.0 and best_delta < 0.5:
            route = "appendix_k_persistent_cbl_persistence_blocker"
            status = "persistent_blocker"
            next_action = "integrate Appendix K as source-guarded pre-sampler blocker and document that CBL/persistence slopes persist under source-root guards"
        else:
            route = "appendix_k_source_guarded_extension_partial"
            status = "partial"
            next_action = "one more narrowly planned continuation is possible only if slope decay remains material"
    return {
        "route": route,
        "status": status,
        "evidence": base_route["evidence"],
        "next_action": next_action,
        "nonclaim": "pre-sampler source-guarded extension only; not posterior mode, covariance, MCMC, Appendix replication, final BGS truth, paper-error proof, or committee submission",
    }


def write_markdown(verdict: str, summaries: list[dict[str, Any]], route: dict[str, Any], decay: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"| {row['start_variant']} | {row['status']} | {row['final_lprob']} | {row['final_improving_cloud_rate']} | {row['final_best_cloud_gain']} | {row['final_guard_ok']} | {row['final_top_improving_cloud_parameters']} |"
        for row in summaries
    )
    decay_lines = "\n".join(
        f"| {row['start_variant']} | {row['best_gain_delta']} | {row['improve_rate_delta']} | {row['sig_cbl_gain_delta']} | {row['d357_sig_cbl_gain']} |"
        for row in decay
    )
    PHASE_RESULT.write_text(
        f"""# D357 Phase Result: Appendix K Source-Guarded Continuation Extension

Date: 2026-07-02

Verdict: `{verdict}`

D357 continued from the D356 source-guarded candidates under the same source
root and positivity guards. It did not edit source YAML/data/model files and
did not run covariance, posterior sampling, MCMC, counterfactuals, or Appendix
output replication.

## Candidate Summary

| start | status | final lprob | improve rate | best gain | guard ok | top remaining directions |
| --- | --- | --- | --- | --- | --- | --- |
{summary_lines}

## Slope Decay

| start | best-gain reduction vs D356 | improve-rate reduction vs D356 | sig-cbl-gain reduction vs D356 | D357 sig-cbl gain |
| --- | --- | --- | --- | --- |
{decay_lines}

## Route Decision

- Route: `{route['route']}`
- Status: `{route['status']}`
- Evidence: {route['evidence']}
- Next action: {route['next_action']}

## Artifacts

- Summary: `run/d357_summary.tsv`
- Slope decay: `run/d357_slope_decay.tsv`
- Start screen: `run/d357_start_screen.tsv`
- Trace: `run/d357_source_guarded_trace.tsv`
- Round summary: `run/d357_round_summary.tsv`
- Final cloud: `run/d357_final_cloud.tsv`
- Route matrix: `run/d357_route_matrix.tsv`
- JSON result: `run/d357_appendix_k_source_guarded_extension_result.json`

## Nonclaims

- No Appendix K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D357 Appendix K Source-Guarded Extension

D357 verdict: `{verdict}`.

Route: `{route['route']}`. Evidence: {route['evidence']}

This phase is still pre-sampler evidence. Use it to decide whether Appendix K
remains an active debug lane or should be integrated as a source-guarded
pre-sampler blocker.
""",
        encoding="utf-8",
    )
    node = NODE_DIR / f"d357_node_k_{route['route']}.md"
    node.write_text(
        f"""# D357 Node: Appendix K {route['route']}

- Route: `{route['route']}`
- Status: `{route['status']}`
- Evidence: {route['evidence']}
- Next action: {route['next_action']}
- Nonclaim: {route['nonclaim']}
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D357",
        "objective": "Appendix K source-guarded continuation extension",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance",
            "no_mcmc",
            "no_appendix_replication",
            "no_final_bgs_truth",
            "no_paper_error_proof",
        ],
    }
    required = [PLAN, D356_SCRIPT, D356_SUMMARY]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    try:
        d356 = load_module(D356_SCRIPT, "d357_d356")
        d356.PKG = PKG
        d356.RUN = RUN
        d356.LOCAL = LOCAL
        d356.NODE_DIR = NODE_DIR
        d356.PLAN = PLAN
        d356.RESULT_JSON = RESULT_JSON
        d356.START_TSV = START_TSV
        d356.TRACE_TSV = TRACE_TSV
        d356.ROUND_TSV = ROUND_TSV
        d356.FINAL_CLOUD_TSV = FINAL_CLOUD_TSV
        d356.SUMMARY_TSV = SUMMARY_TSV
        d356.ROUTE_TSV = ROUTE_TSV
        d356.MANIFEST_TSV = MANIFEST_TSV
        d356.PHASE_RESULT = PHASE_RESULT
        d356.SENIOR_READOUT = SENIOR_READOUT

        d349 = d356.load_module(d356.D349_SCRIPT, "d357_d356_d349")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d357_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d357_d349_d341")
        d349.D341.D309 = d349.D309
        seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == d356.SEED)
        mod, loaded = d349.D309.setup_model(seed_info)

        d356_rows = read_tsv(D356_SUMMARY)
        start_rows = [
            {
                "variant": f"{row['start_variant']}_d356",
                "candidate_json": row["candidate_json"],
            }
            for row in d356_rows
            if row.get("candidate_json")
        ]
        summaries: list[dict[str, Any]] = []
        starts: list[dict[str, Any]] = []
        traces: list[dict[str, Any]] = []
        rounds: list[dict[str, Any]] = []
        final_clouds: list[dict[str, Any]] = []
        for row in start_rows:
            summary, start_screen, trace, round_rows, cloud_rows = d356.run_start(d349, mod, loaded, row)
            summaries.append(summary)
            starts.extend(start_screen)
            traces.extend(trace)
            rounds.extend(round_rows)
            final_clouds.extend(cloud_rows)
        decay = slope_decay_rows(d356_rows, summaries)
        route = route_from_decay(d356, summaries, decay)
        if route["status"] == "pass":
            verdict = "D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_PASS"
        elif route["status"] == "persistent_blocker":
            verdict = "D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_PERSISTENT_BLOCKER"
        elif summaries:
            verdict = "D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_PARTIAL"
        else:
            verdict = "D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_BLOCKED"

        write_tsv(
            START_TSV,
            starts,
            ["start_variant", "constraint_ok", "constraint_issues", "loaded_rows", "lprior", "llike", "lprob", "all_finite", "sig_l", "rootb1", "rootb2", "rootk1", "rootk2", "root_gap_min", "error", "source_candidate_json"],
        )
        write_tsv(
            SUMMARY_TSV,
            summaries,
            [
                "seed",
                "appendix",
                "start_variant",
                "status",
                "loaded_rows",
                "start_lprob",
                "stop_reason",
                "final_guard_ok",
                "final_guard_issues",
                "final_lprob",
                "final_lprob_gain_vs_start",
                "accepted_move_count",
                "eval_total",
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
            ],
        )
        write_tsv(
            TRACE_TSV,
            traces,
            ["start_variant", "round", "parameter_index", "parameter", "family", "direction", "multiplier", "step", "trial_value", "previous_lprob", "trial_lprob", "gain_vs_previous", "accepted", "move_status", "error"],
        )
        write_tsv(
            ROUND_TSV,
            rounds,
            ["start_variant", "round", "pre_round_lprob", "pre_improving_cloud_rate", "pre_best_cloud_gain", "pre_rejected_cloud_count", "pre_top_improving_cloud_parameters", "pre_top_families", "accepted_this_round", "round_lprob_gain", "round_stop_reason"],
        )
        write_tsv(
            FINAL_CLOUD_TSV,
            final_clouds,
            ["start_variant", "parameter_index", "parameter", "family", "direction", "sign", "center_value", "proposal_scale", "scale_source", "trial_value", "lprior", "llike", "lprob", "gain_vs_center", "all_finite", "move_status", "error"],
        )
        write_tsv(
            ROUTE_TSV,
            [{**route, "phase": "D357", "seed": d356.SEED}],
            ["phase", "seed", "route", "status", "evidence", "next_action", "nonclaim"],
        )
        write_tsv(
            SLOPE_TSV,
            decay,
            ["start_variant", "d356_final_lprob", "d357_final_lprob", "lprob_gain_vs_d356", "d356_best_gain", "d357_best_gain", "best_gain_delta", "d356_improve_rate", "d357_improve_rate", "improve_rate_delta", "d356_sig_cbl_gain", "d357_sig_cbl_gain", "sig_cbl_gain_delta", "d357_top", "d357_guard"],
        )
        write_markdown(verdict, summaries, route, decay)
        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "summary": rel(SUMMARY_TSV),
                "slope_decay": rel(SLOPE_TSV),
                "route_matrix": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
                "route": route,
                "summaries": summaries,
                "slope_decay_rows": decay,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_BLOCKED",
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-12:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("summary", SUMMARY_TSV),
        ("slope_decay", SLOPE_TSV),
        ("start_screen", START_TSV),
        ("trace", TRACE_TSV),
        ("round_summary", ROUND_TSV),
        ("final_cloud", FINAL_CLOUD_TSV),
        ("route_matrix", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("json_result", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
