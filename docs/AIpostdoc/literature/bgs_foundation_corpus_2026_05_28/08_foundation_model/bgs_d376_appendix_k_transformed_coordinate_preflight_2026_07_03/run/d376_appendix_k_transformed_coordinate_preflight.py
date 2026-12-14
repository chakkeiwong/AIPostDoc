#!/usr/bin/env python3
"""D376 Appendix K transformed-coordinate preflight."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import subprocess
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

PLAN = ROOT / "docs/plans/bgs_d376_appendix_k_transformed_coordinate_preflight_plan_2026_07_03.md"
D372_SCRIPT = BASE / "bgs_d372_appendix_k_source_model_identification_replay_2026_07_03/run/d372_appendix_k_source_model_identification_replay.py"
D375_RESULT = BASE / "bgs_d375_appendix_k_flat_block_source_contract_audit_2026_07_03/run/d375_appendix_k_flat_block_source_contract_audit_result.json"
D375_BLOCKS = BASE / "bgs_d375_appendix_k_flat_block_source_contract_audit_2026_07_03/run/d375_block_source_contract.tsv"

RESULT_JSON = RUN / "d376_appendix_k_transformed_coordinate_preflight_result.json"
BASELINE_TSV = RUN / "d376_baseline.tsv"
ROOT_PROFILE_TSV = RUN / "d376_root_transformed_profile.tsv"
SUPPORT_PROFILE_TSV = RUN / "d376_theta_rhoz_support_profile.tsv"
COMBINED_TSV = RUN / "d376_combined_candidate_comparison.tsv"
ROUTE_TSV = RUN / "d376_route_matrix.tsv"
MANIFEST_TSV = RUN / "d376_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d376_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d376.md"
NODE_CARD = NODE_DIR / "d376_node_appendix_k_transformed_coordinate_preflight.md"

PROMOTION_GAIN = 0.5
ROOT_STEPS = [0.00002, 0.00005, 0.00010, 0.00020, 0.00040, 0.00080, 0.00120]
SUPPORT_STEPS = {
    "theta": [-0.004, -0.002, -0.001, 0.001, 0.002, 0.004],
    "rho_z": [-0.04, -0.02, -0.01, 0.01, 0.02, 0.04],
}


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def safe_float(value: Any, default: float = math.nan) -> float:
    try:
        if value in {None, "", "nan"}:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[idx]) for idx, name in enumerate(names)}


def eval_vector(d372: Any, mod: Any, names: list[str], vector: np.ndarray, base: dict[str, Any]) -> dict[str, Any]:
    guard_ok, guard_issues = d372.source_guard(names, vector)
    if guard_ok:
        comp = d372.evaluate(mod, vector)
    else:
        comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"source_guard:{guard_issues}"}
    vals = values(names, vector)
    return {
        "source_guard_ok": guard_ok,
        "source_guard_issues": guard_issues,
        "lprior": comp["lprior"],
        "llike": comp["llike"],
        "lprob": comp["lprob"],
        "gain_vs_d361_lprior": comp["lprior"] - base["lprior"] if comp["all_finite"] else math.nan,
        "gain_vs_d361_llike": comp["llike"] - base["llike"] if comp["all_finite"] else math.nan,
        "gain_vs_d361_lprob": comp["lprob"] - base["lprob"] if comp["all_finite"] else math.nan,
        "all_finite": comp["all_finite"],
        "rootb1": vals.get("rootb1", math.nan),
        "rootb2": vals.get("rootb2", math.nan),
        "rootk1": vals.get("rootk1", math.nan),
        "rootk2": vals.get("rootk2", math.nan),
        "rootb_sum": vals.get("rootb1", math.nan) + vals.get("rootb2", math.nan),
        "rootk_sum": vals.get("rootk1", math.nan) + vals.get("rootk2", math.nan),
        "rootb_gap": abs(vals.get("rootb1", math.nan) - vals.get("rootb2", math.nan)),
        "rootk_gap": abs(vals.get("rootk1", math.nan) - vals.get("rootk2", math.nan)),
        "theta": vals.get("theta", math.nan),
        "rho_z": vals.get("rho_z", math.nan),
        "error": comp.get("error", ""),
    }


def root_profile(d372: Any, mod: Any, names: list[str], center: np.ndarray, base: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    specs = [
        ("bond_qe_roots", "rootb1", "rootb2"),
        ("capital_qe_roots", "rootk1", "rootk2"),
    ]
    coordinates = ["sum_up", "sum_down", "gap_widen", "gap_narrow", "root1_only_guarded", "root2_only_guarded"]
    for block, a, b in specs:
        ia = names.index(a)
        ib = names.index(b)
        for coordinate in coordinates:
            for step in ROOT_STEPS:
                vector = center.copy()
                if coordinate == "sum_up":
                    vector[ia] += step
                    vector[ib] += step
                elif coordinate == "sum_down":
                    vector[ia] -= step
                    vector[ib] -= step
                elif coordinate == "gap_widen":
                    vector[ia] += step / 2.0
                    vector[ib] -= step / 2.0
                elif coordinate == "gap_narrow":
                    vector[ia] -= step / 2.0
                    vector[ib] += step / 2.0
                elif coordinate == "root1_only_guarded":
                    vector[ia] += step
                elif coordinate == "root2_only_guarded":
                    vector[ib] += step
                comp = eval_vector(d372, mod, names, vector, base)
                rows.append(
                    {
                        "block": block,
                        "coordinate": coordinate,
                        "step": step,
                        "parameter_a": a,
                        "parameter_b": b,
                        **comp,
                    }
                )
    return rows


def support_profile(d372: Any, mod: Any, names: list[str], center: np.ndarray, base: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    idx_theta = names.index("theta")
    idx_rhoz = names.index("rho_z")
    for parameter, steps in SUPPORT_STEPS.items():
        idx = names.index(parameter)
        for step in steps:
            vector = center.copy()
            vector[idx] += step
            comp = eval_vector(d372, mod, names, vector, base)
            rows.append({"move_type": "single", "parameter": parameter, "theta_step": step if parameter == "theta" else 0.0, "rho_z_step": step if parameter == "rho_z" else 0.0, **comp})
    for theta_step in SUPPORT_STEPS["theta"]:
        for rhoz_step in SUPPORT_STEPS["rho_z"]:
            vector = center.copy()
            vector[idx_theta] += theta_step
            vector[idx_rhoz] += rhoz_step
            comp = eval_vector(d372, mod, names, vector, base)
            rows.append({"move_type": "joint", "parameter": "theta;rho_z", "theta_step": theta_step, "rho_z_step": rhoz_step, **comp})
    return rows


def combined_candidates(d372: Any, mod: Any, names: list[str], center: np.ndarray, base: dict[str, Any], root_rows: list[dict[str, Any]], support_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    finite_root = [r for r in root_rows if bool(r["all_finite"])]
    finite_support = [r for r in support_rows if bool(r["all_finite"])]
    finite_root.sort(key=lambda r: safe_float(r["gain_vs_d361_lprob"]), reverse=True)
    finite_support.sort(key=lambda r: safe_float(r["gain_vs_d361_lprob"]), reverse=True)
    idx = {name: names.index(name) for name in names}
    for root in finite_root[:6]:
        for support in finite_support[:6]:
            vector = center.copy()
            for name in ["rootb1", "rootb2", "rootk1", "rootk2"]:
                if name in root:
                    vector[idx[name]] = safe_float(root[name])
            vector[idx["theta"]] = safe_float(support["theta"])
            vector[idx["rho_z"]] = safe_float(support["rho_z"])
            comp = eval_vector(d372, mod, names, vector, base)
            rows.append(
                {
                    "root_block": root["block"],
                    "root_coordinate": root["coordinate"],
                    "root_step": root["step"],
                    "support_move_type": support["move_type"],
                    "support_parameter": support["parameter"],
                    "theta_step": support["theta_step"],
                    "rho_z_step": support["rho_z_step"],
                    "root_gain_alone": root["gain_vs_d361_lprob"],
                    "support_gain_alone": support["gain_vs_d361_lprob"],
                    **comp,
                }
            )
    rows.sort(key=lambda r: safe_float(r["gain_vs_d361_lprob"]), reverse=True)
    return rows


def best_row(rows: list[dict[str, Any]]) -> dict[str, Any] | None:
    finite = [row for row in rows if bool(row.get("all_finite"))]
    if not finite:
        return None
    finite.sort(key=lambda row: safe_float(row.get("gain_vs_d361_lprob")), reverse=True)
    return finite[0]


def route_decision(root_rows: list[dict[str, Any]], support_rows: list[dict[str, Any]], combined_rows: list[dict[str, Any]]) -> dict[str, str]:
    best_root = best_row(root_rows)
    best_support = best_row(support_rows)
    best_combined = best_row(combined_rows)
    best_gain = max(
        [safe_float(row.get("gain_vs_d361_lprob")) for row in [best_root, best_support, best_combined] if row is not None] or [math.nan]
    )
    evidence = (
        f"best_root_gain={safe_float(best_root.get('gain_vs_d361_lprob')) if best_root else math.nan:.6g}; "
        f"best_support_gain={safe_float(best_support.get('gain_vs_d361_lprob')) if best_support else math.nan:.6g}; "
        f"best_combined_gain={safe_float(best_combined.get('gain_vs_d361_lprob')) if best_combined else math.nan:.6g}; "
        f"promotion_threshold={PROMOTION_GAIN}"
    )
    if math.isfinite(best_gain) and best_gain >= PROMOTION_GAIN:
        return {
            "route": "appendix_k_transformed_candidate_promoted_for_sampler_preflight",
            "status": "d377_sampler_preflight_authorized_by_d376",
            "evidence": evidence,
            "next_action": "Patch D377 bounded sampler/covariance preflight around the promoted transformed candidate.",
            "nonclaim": "Promotion is not posterior convergence or Appendix K replication.",
        }
    return {
        "route": "appendix_k_transformed_coordinates_no_material_breakthrough",
        "status": "d377_blocker_certificate_and_report_integration_next",
        "evidence": evidence,
        "next_action": "Patch D377 Appendix K posterior-geometry blocker certificate and report integration unless a new source-backed node appears.",
        "nonclaim": "No material transformed-coordinate improvement; posterior remains runnable but not same-object replicated.",
    }


def save_candidate_if_promoted(route: dict[str, str], names: list[str], center: np.ndarray, rows: list[dict[str, Any]]) -> dict[str, str]:
    if route["status"] != "d377_sampler_preflight_authorized_by_d376":
        return {}
    best = best_row(rows)
    if not best:
        return {}
    vector = center.copy()
    index = {name: names.index(name) for name in names}
    for name in ["rootb1", "rootb2", "rootk1", "rootk2", "theta", "rho_z"]:
        vector[index[name]] = safe_float(best[name])
    json_path = LOCAL / "appendix_k_d376_transformed_candidate.json"
    npz_path = LOCAL / "appendix_k_d376_transformed_candidate.npz"
    payload = {
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "source": "D376 transformed-coordinate preflight",
        "best_row": best,
        "nonclaims": ["not_posterior_mode", "not_mcmc", "not_appendix_k_replication", "not_final_truth"],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return {"candidate_json": rel(json_path), "candidate_npz": rel(npz_path)}


def write_markdown(route: dict[str, str], artifacts: dict[str, str]) -> None:
    PHASE_RESULT.write_text(
        "# D376 Phase Result: Appendix K Transformed-Coordinate Preflight\n\n"
        "Date: 2026-07-03 HKT\n\n"
        f"Verdict: `{route['route']}`\n\n"
        "D376 tested source-guarded transformed root coordinates and support-aware "
        "theta/rho_z moves around the D361 Appendix K candidate. It is a bounded "
        "diagnostic, not MCMC.\n\n"
        "## Evidence\n\n"
        f"{route['evidence']}\n\n"
        "## Route Decision\n\n"
        f"- Status: `{route['status']}`\n"
        f"- Next action: {route['next_action']}\n\n"
        "## Artifacts\n\n"
        + "\n".join(f"- {k}: `{v}`" for k, v in artifacts.items())
        + "\n\n## Nonclaims\n\n"
        "No posterior convergence, Appendix K same-object replication, final BGS "
        "truth, or paper-error claim.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout: D376 Appendix K Transformed-Coordinate Preflight\n\n"
        f"Verdict: `{route['route']}`.\n\n"
        f"{route['evidence']}\n\n"
        f"Next: {route['next_action']}\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D376 Node: Appendix K Transformed-Coordinate Preflight\n\n"
        f"- Verdict: `{route['route']}`\n"
        f"- Status: `{route['status']}`\n"
        f"- Result: `{rel(RESULT_JSON)}`\n"
        "- Nonclaim: bounded coordinate diagnostic only.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D376",
        "objective": "Appendix K transformed-coordinate preflight",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": ["no_mcmc", "no_posterior_convergence", "no_appendix_k_replication", "no_final_bgs_truth"],
    }
    try:
        required = [PLAN, D372_SCRIPT, D375_RESULT, D375_BLOCKS]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required artifacts: {missing}")
        d375 = json.loads(D375_RESULT.read_text(encoding="utf-8"))
        if d375.get("route") != "d376_root_support_transform_or_nonclaim_certificate":
            raise RuntimeError(f"unexpected D375 route: {d375.get('route')}")
        d372 = load_module(D372_SCRIPT, "d376_d372")
        d372.RUN = RUN
        names, center = d372.load_candidate()
        mod, loaded = d372.setup_appendix_k_model()
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        if prior_names != names:
            raise RuntimeError("model/candidate parameter names mismatch")
        base = eval_vector(d372, mod, names, center, {"lprior": 0.0, "llike": 0.0, "lprob": 0.0})
        baseline = {
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            **base,
        }
        write_tsv(BASELINE_TSV, [baseline], list(baseline.keys()))
        if not base["all_finite"]:
            raise RuntimeError(f"D361 baseline is not finite: {base.get('error', '')}")
        root_rows = root_profile(d372, mod, names, center, base)
        support_rows = support_profile(d372, mod, names, center, base)
        combined_rows = combined_candidates(d372, mod, names, center, base, root_rows, support_rows)
        write_tsv(ROOT_PROFILE_TSV, root_rows, list(root_rows[0].keys()))
        write_tsv(SUPPORT_PROFILE_TSV, support_rows, list(support_rows[0].keys()))
        write_tsv(COMBINED_TSV, combined_rows, list(combined_rows[0].keys()) if combined_rows else ["empty"])
        route = route_decision(root_rows, support_rows, combined_rows)
        promoted = save_candidate_if_promoted(route, names, center, combined_rows)
        route_row = {**route, **promoted, "phase": "D376"}
        write_tsv(ROUTE_TSV, [route_row], ["phase", "route", "status", "evidence", "next_action", "nonclaim", "candidate_json", "candidate_npz"])
        artifacts = {
            "baseline": rel(BASELINE_TSV),
            "root_profile": rel(ROOT_PROFILE_TSV),
            "support_profile": rel(SUPPORT_PROFILE_TSV),
            "combined_candidates": rel(COMBINED_TSV),
            "route": rel(ROUTE_TSV),
            **promoted,
        }
        write_markdown(route, artifacts)
        result.update(
            {
                "verdict": route["route"],
                "status": route["status"],
                "elapsed_seconds": time.time() - started,
                "route": route,
                "promoted_candidate": promoted,
                "artifacts": artifacts,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D376_APPENDIX_K_TRANSFORMED_COORDINATE_PREFLIGHT_BLOCKED",
                "elapsed_seconds": time.time() - started,
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-24:],
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2
    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("d375_result", D375_RESULT),
        ("d375_blocks", D375_BLOCKS),
        ("baseline", BASELINE_TSV),
        ("root_profile", ROOT_PROFILE_TSV),
        ("support_profile", SUPPORT_PROFILE_TSV),
        ("combined", COMBINED_TSV),
        ("route", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("node_card", NODE_CARD),
        ("result_json", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    result["artifact_manifest"] = rel(MANIFEST_TSV)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
