#!/usr/bin/env python3
"""D345 Appendix I/K ordered-root restart screen.

Runs bounded package-local local-cloud diagnostics for source-backed
asymmetric QE root restarts. This is not a posterior mode, covariance, MCMC, or
Appendix replication run.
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
import traceback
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

PLAN = ROOT / "docs/plans/bgs_d345_appendix_ik_ordered_root_restart_screen_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D341_SCRIPT = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_appendix_i_j_k_honest_budget_mode_continuation.py"
D341_SUMMARY = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_mode_continuation_seed_summary.tsv"
D341_FINAL_CLOUD = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_final_cloud_table.tsv"
D341_LOCAL = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/local_outputs"
D344_ROUTE = BASE / "bgs_d344_appendix_ik_qe_root_parameterization_audit_2026_07_02/run/d344_route_recommendation.tsv"

RESULT_JSON = RUN / "d345_appendix_ik_ordered_root_restart_result.json"
SCREEN_TSV = RUN / "d345_ordered_root_restart_screen.tsv"
CLOUD_TSV = RUN / "d345_ordered_root_restart_cloud.tsv"
ROUTE_TSV = RUN / "d345_ordered_root_restart_route_matrix.tsv"
MANIFEST_TSV = RUN / "d345_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d345_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d345.md"
NODE_CARD = NODE_DIR / "d345_node_001_ordered_root_restart.md"

IK_SEEDS = {
    "appendix_i_endogenous_qe_source_seed": {
        "appendix": "I",
        "candidate": D341_LOCAL / "appendix_i_endogenous_qe_source_seed_honest_budget_mode_continuation_candidate.json",
        "published": {"rootb1": 0.883, "rootb2": 0.899, "rootk1": 0.891, "rootk2": 0.872},
        "yaml_calibration": {"rootb1": 0.95, "rootb2": 0.55, "rootk1": 0.95, "rootk2": 0.55},
    },
    "appendix_k_extended_1983q1_2019q4": {
        "appendix": "K",
        "candidate": D341_LOCAL / "appendix_k_extended_1983q1_2019q4_honest_budget_mode_continuation_candidate.json",
        "published": {"rootb1": 0.896, "rootb2": 0.892, "rootk1": 0.899, "rootk2": 0.886},
        "yaml_calibration": {"rootb1": 0.95, "rootb2": 0.55, "rootk1": 0.95, "rootk2": 0.55},
    },
}

ROOT_NAMES = ["rootb1", "rootb2", "rootk1", "rootk2"]
FINITE_RATE_PASS = 0.95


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


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), dict(payload.get("summary", {}))


def candidate_dict(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


def set_values(names: list[str], vector: np.ndarray, values: dict[str, float]) -> np.ndarray:
    out = vector.copy()
    idx = {name: i for i, name in enumerate(names)}
    for name, value in values.items():
        out[idx[name]] = float(value)
    return out


def swap_values(values: dict[str, float]) -> dict[str, float]:
    return {
        "rootb1": values["rootb2"],
        "rootb2": values["rootb1"],
        "rootk1": values["rootk2"],
        "rootk2": values["rootk1"],
    }


def midpoint(a: dict[str, float], b: dict[str, float]) -> dict[str, float]:
    return {name: 0.5 * (a[name] + b[name]) for name in ROOT_NAMES}


def root_gap(values: dict[str, float]) -> float:
    return min(abs(values["rootb1"] - values["rootb2"]), abs(values["rootk1"] - values["rootk2"]))


def ar_summary(values: dict[str, float]) -> str:
    return (
        f"bond_rho1={values['rootb1'] + values['rootb2']:.6g},"
        f"bond_rho2={-values['rootb1'] * values['rootb2']:.6g},"
        f"capital_rho1={values['rootk1'] + values['rootk2']:.6g},"
        f"capital_rho2={-values['rootk1'] * values['rootk2']:.6g}"
    )


def safe_float(x: Any) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return math.nan


def d341_comparators() -> dict[str, dict[str, float]]:
    out: dict[str, dict[str, float]] = {}
    for row in read_tsv(D341_SUMMARY):
        if row["seed"] in IK_SEEDS:
            out[row["seed"]] = {
                "final_lprob": safe_float(row.get("final_lprob")),
                "final_improving_cloud_rate": safe_float(row.get("final_improving_cloud_rate")),
                "final_best_cloud_gain": safe_float(row.get("final_best_cloud_gain")),
                "final_finite_cloud_rate": safe_float(row.get("final_finite_cloud_rate")),
            }
    return out


def route_gate_passed() -> bool:
    if not D344_ROUTE.exists():
        return False
    rows = read_tsv(D344_ROUTE)
    needed = {(seed, family) for seed in IK_SEEDS for family in ["bond", "capital"]}
    found = {
        (row.get("seed", ""), row.get("root_family", ""))
        for row in rows
        if row.get("route") == "authorize_next_ordered_or_asymmetric_root_initialization_test"
    }
    return needed.issubset(found)


def save_candidate(seed: str, restart: str, names: list[str], vector: np.ndarray, summary: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    stem = f"{seed}_{restart}_ordered_root_restart_candidate"
    json_path = LOCAL / f"{stem}.json"
    npz_path = LOCAL / f"{stem}.npz"
    payload = {
        "seed": seed,
        "restart": restart,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "summary": summary,
        "nonclaims": [
            "not_certified_posterior_mode",
            "not_covariance_matrix",
            "not_mcmc",
            "not_appendix_i_k_table_or_figure_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D345",
        "objective": "Appendix I/K ordered/asymmetric QE root restart screen",
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance_certificate",
            "no_mcmc",
            "no_appendix_i_k_replication",
            "no_paper_error_claim",
        ],
    }
    missing = [path for path in [PLAN, D309_SCRIPT, D341_SCRIPT, D341_SUMMARY, D341_FINAL_CLOUD, D344_ROUTE] if not path.exists()]
    if missing:
        result.update({"verdict": "D345_ORDERED_ROOT_RESTART_BLOCKED", "missing": [rel(p) for p in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    if not route_gate_passed():
        result.update({"verdict": "D345_ORDERED_ROOT_RESTART_BLOCKED", "blocker": "D344 route gate not passed"})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1

    global D309, D341
    D309 = load_module(D309_SCRIPT, "d345_d309")
    D341 = load_module(D341_SCRIPT, "d345_d341")
    D341.D309 = D309
    cloud_by_seed = D341.d316_cloud_rows_by_seed()
    comparators = d341_comparators()

    screen_rows: list[dict[str, Any]] = []
    cloud_rows_out: list[dict[str, Any]] = []
    routes: list[dict[str, Any]] = []
    nominated: list[dict[str, Any]] = []

    for seed_name, cfg in IK_SEEDS.items():
        try:
            names, base_vector, _summary = load_candidate(cfg["candidate"])
            base_values = candidate_dict(names, base_vector)
            root_base = {name: base_values[name] for name in ROOT_NAMES}
            restart_values = {
                "published_mean": cfg["published"],
                "published_swapped": swap_values(cfg["published"]),
                "yaml_calibration": cfg["yaml_calibration"],
                "hybrid_mid_high": midpoint(root_base, cfg["published"]),
            }
            seed = D341.find_seed(seed_name)
            mod, loaded = D309.setup_model(seed)
            prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
            if prior_names != names:
                raise RuntimeError("parameter names mismatch with D341 candidate")
            comp = comparators[seed_name]
            seed_cloud_rows = cloud_by_seed.get(seed_name, [])
            for restart, values in restart_values.items():
                vector = set_values(names, base_vector, values)
                counter = D341.new_counter()
                base_eval = D341.counted_evaluate(mod, vector, "base", counter)
                if base_eval["all_finite"]:
                    cloud_summary, cloud_rows = D341.deterministic_cloud(
                        mod, vector, names, seed_cloud_rows, float(base_eval["lprob"]), counter
                    )
                else:
                    cloud_summary, cloud_rows = (
                        {
                            "cloud_complete": False,
                            "cloud_point_count": 0,
                            "finite_cloud_count": 0,
                            "finite_cloud_rate": 0.0,
                            "improving_cloud_count": 0,
                            "improving_cloud_rate": 1.0,
                            "best_cloud_gain": math.nan,
                            "worst_cloud_gain": math.nan,
                            "top_improving_cloud_parameters": "",
                        },
                        [],
                    )
                for row in cloud_rows:
                    row["seed"] = seed_name
                    row["appendix"] = cfg["appendix"]
                    row["restart"] = restart
                cloud_rows_out.extend(cloud_rows)
                improves_rate = (
                    math.isfinite(comp["final_improving_cloud_rate"])
                    and cloud_summary["improving_cloud_rate"] < comp["final_improving_cloud_rate"]
                )
                improves_best = (
                    math.isfinite(comp["final_best_cloud_gain"])
                    and math.isfinite(cloud_summary["best_cloud_gain"])
                    and cloud_summary["best_cloud_gain"] < comp["final_best_cloud_gain"]
                )
                finite_ok = bool(base_eval["all_finite"] and cloud_summary["cloud_complete"] and cloud_summary["finite_cloud_rate"] >= FINITE_RATE_PASS)
                asym_ok = root_gap(values) > 1e-6
                pass_screen = bool(finite_ok and improves_rate and improves_best and asym_ok)
                root_fields = {f"{name}_value": values[name] for name in ROOT_NAMES}
                row = {
                    "seed": seed_name,
                    "appendix": cfg["appendix"],
                    "restart": restart,
                    **root_fields,
                    "root_gap_min": root_gap(values),
                    "ar_summary": ar_summary(values),
                    "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
                    "base_lprior": base_eval["lprior"],
                    "base_llike": base_eval["llike"],
                    "base_lprob": base_eval["lprob"],
                    "base_all_finite": base_eval["all_finite"],
                    "base_error": base_eval["error"],
                    "d341_lprob": comp["final_lprob"],
                    "lprob_gain_vs_d341": float(base_eval["lprob"] - comp["final_lprob"]) if base_eval["all_finite"] else math.nan,
                    "cloud_complete": cloud_summary["cloud_complete"],
                    "finite_cloud_count": cloud_summary["finite_cloud_count"],
                    "cloud_point_count": cloud_summary["cloud_point_count"],
                    "finite_cloud_rate": cloud_summary["finite_cloud_rate"],
                    "improving_cloud_count": cloud_summary["improving_cloud_count"],
                    "improving_cloud_rate": cloud_summary["improving_cloud_rate"],
                    "best_cloud_gain": cloud_summary["best_cloud_gain"],
                    "worst_cloud_gain": cloud_summary["worst_cloud_gain"],
                    "top_improving_cloud_parameters": cloud_summary["top_improving_cloud_parameters"],
                    "d341_improving_cloud_rate": comp["final_improving_cloud_rate"],
                    "d341_best_cloud_gain": comp["final_best_cloud_gain"],
                    "finite_ok": finite_ok,
                    "improves_rate": improves_rate,
                    "improves_best": improves_best,
                    "asym_ok": asym_ok,
                    "pass_screen": pass_screen,
                    "eval_total": counter["total"],
                    "nonclaim": "local restart screen only; not posterior mode/covariance/MCMC/Appendix replication",
                }
                screen_rows.append(row)
                if pass_screen:
                    json_path, npz_path = save_candidate(seed_name, restart, names, vector, row)
                    row["candidate_json"] = rel(json_path)
                    row["candidate_npz"] = rel(npz_path)
                    row["candidate_json_sha256"] = sha256(json_path)
                    row["candidate_npz_sha256"] = sha256(npz_path)
                    nominated.append(row)
        except Exception as exc:  # noqa: BLE001
            screen_rows.append(
                {
                    "seed": seed_name,
                    "appendix": cfg["appendix"],
                    "restart": "setup_exception",
                    "base_all_finite": False,
                    "base_error": f"{type(exc).__name__}: {exc}",
                    "traceback_tail": "\n".join(traceback.format_exc().splitlines()[-40:]),
                    "pass_screen": False,
                    "nonclaim": "setup exception only",
                }
            )

    by_seed: dict[str, list[dict[str, Any]]] = {}
    for row in screen_rows:
        by_seed.setdefault(str(row["seed"]), []).append(row)
    for seed_name, rows in by_seed.items():
        valid = [row for row in rows if row.get("pass_screen")]
        if valid:
            best = max(valid, key=lambda r: safe_float(r.get("lprob_gain_vs_d341")))
            status = "ordered_root_restart_nominates_candidate"
            effect = (
                f"best={best['restart']} finite={best.get('finite_cloud_count')}/{best.get('cloud_point_count')} "
                f"improve_rate={best.get('improving_cloud_rate')} best_gain={best.get('best_cloud_gain')} "
                f"lprob_gain_vs_d341={best.get('lprob_gain_vs_d341')}"
            )
            next_action = "successor bounded continuation/covariance-preflight plan may use nominated candidate"
        else:
            best = min(rows, key=lambda r: safe_float(r.get("best_cloud_gain", math.inf)))
            status = "ordered_root_restart_preserves_blocker"
            effect = (
                f"no restart passed; best_observed={best.get('restart')} finite={best.get('finite_cloud_count')}/{best.get('cloud_point_count')} "
                f"improve_rate={best.get('improving_cloud_rate')} best_gain={best.get('best_cloud_gain')} "
                f"base_error={best.get('base_error', '')}"
            )
            next_action = "preserve Appendix I/K root-geometry blocker or plan deeper method escalation"
        routes.append(
            {
                "seed": seed_name,
                "status": status,
                "evidence": effect,
                "committee_effect": "Appendix I/K remain pre-sampler; restart can nominate only a next diagnostic candidate" if valid else "Appendix I/K remain pre-sampler with root blocker",
                "nonclaim": "not posterior mode, covariance, sampler, appendix replication, or paper-error evidence",
                "next_action": next_action,
            }
        )

    verdict = "D345_ORDERED_ROOT_RESTART_NOMINATES_CANDIDATE" if nominated else "D345_ORDERED_ROOT_RESTART_BLOCKED"
    result.update(
        {
            "verdict": verdict,
            "started": started,
            "ended": time.time(),
            "elapsed_seconds": time.time() - started,
            "nominated_count": len(nominated),
            "nominated": nominated,
            "artifacts": {
                "screen": rel(SCREEN_TSV),
                "cloud": rel(CLOUD_TSV),
                "route": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
            },
        }
    )

    write_tsv(
        SCREEN_TSV,
        screen_rows,
        [
            "seed",
            "appendix",
            "restart",
            "rootb1_value",
            "rootb2_value",
            "rootk1_value",
            "rootk2_value",
            "root_gap_min",
            "ar_summary",
            "loaded_rows",
            "base_lprior",
            "base_llike",
            "base_lprob",
            "base_all_finite",
            "base_error",
            "d341_lprob",
            "lprob_gain_vs_d341",
            "cloud_complete",
            "finite_cloud_count",
            "cloud_point_count",
            "finite_cloud_rate",
            "improving_cloud_count",
            "improving_cloud_rate",
            "best_cloud_gain",
            "worst_cloud_gain",
            "top_improving_cloud_parameters",
            "d341_improving_cloud_rate",
            "d341_best_cloud_gain",
            "finite_ok",
            "improves_rate",
            "improves_best",
            "asym_ok",
            "pass_screen",
            "eval_total",
            "candidate_json",
            "candidate_npz",
            "candidate_json_sha256",
            "candidate_npz_sha256",
            "nonclaim",
            "traceback_tail",
        ],
    )
    write_tsv(
        CLOUD_TSV,
        cloud_rows_out,
        [
            "seed",
            "appendix",
            "restart",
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
    write_tsv(ROUTE_TSV, routes, ["seed", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    MANIFEST_TSV.write_text(
        "artifact\tpath\tsha256\n"
        + "\n".join(
            f"{name}\t{rel(path)}\t{sha256(path) if path.exists() else ''}"
            for name, path in [
                ("plan", PLAN),
                ("script", Path(__file__).resolve()),
                ("result_json", RESULT_JSON),
                ("screen_tsv", SCREEN_TSV),
                ("cloud_tsv", CLOUD_TSV),
                ("route_tsv", ROUTE_TSV),
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    route_lines = "\n".join(
        f"| {r['seed']} | {r['status']} | {r['evidence']} | {r['committee_effect']} | {r['nonclaim']} | {r['next_action']} |"
        for r in routes
    )
    PHASE_RESULT.write_text(
        f"""# D345 Phase Result: Appendix I/K Ordered-Root Restart Screen

Date: 2026-07-02

Verdict: `{verdict}`

D345 tested bounded, source-backed asymmetric QE root restarts after D344. It
did not edit source YAML/data/model files and did not run covariance
construction, MCMC, posterior sampling, counterfactuals, or Appendix I/K
replication commands.

## Route Matrix

| seed | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- |
{route_lines}

## Artifacts

- Screen table: `run/d345_ordered_root_restart_screen.tsv`
- Cloud table: `run/d345_ordered_root_restart_cloud.tsv`
- Route table: `run/d345_ordered_root_restart_route_matrix.tsv`
- JSON result: `run/d345_appendix_ik_ordered_root_restart_result.json`

## Nonclaims

- No Appendix I/K posterior mode, covariance, or sampler readiness is
  certified.
- No Appendix I/K table/figure replication is certified.
- No source YAML edit or published-paper error claim is made.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D345 Ordered-Root Restart Screen

D345 verdict: `{verdict}`.

The run tests whether D344's repeated-root geometry finding can be handled by
source-backed asymmetric root restarts. It is a pre-sampler diagnostic only.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D345 Node 001: Ordered-Root Restart Screen

- Node type: bounded package-local Appendix I/K restart diagnostic.
- Verdict: `{verdict}`.
- Source basis: D344 found repeated-root search geometry, not a source formula
  error or paper-implied root tie.
- Nonclaim: no posterior mode, covariance, MCMC, appendix replication, OBC
  validation, structural effect-size, paper-error, or final full-BGS claim.
""",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if nominated else 2


if __name__ == "__main__":
    raise SystemExit(main())
