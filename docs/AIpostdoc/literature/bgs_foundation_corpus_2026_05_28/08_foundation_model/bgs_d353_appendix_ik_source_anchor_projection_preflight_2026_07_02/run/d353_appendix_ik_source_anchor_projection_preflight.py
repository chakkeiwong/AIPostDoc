#!/usr/bin/env python3
"""D353 Appendix I/K source-anchor projection preflight.

This phase tests source-anchored package-local variants derived from D350
candidates. It is bounded pre-sampler evidence only.
"""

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

PLAN = ROOT / "docs/plans/bgs_d353_appendix_ik_source_anchor_projection_preflight_plan_2026_07_02.md"
D349_SCRIPT = BASE / "bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/run/d349_appendix_ijk_constrained_source_continuation.py"
D350_SUMMARY = BASE / "bgs_d350_appendix_ijk_constrained_continuation_extension_2026_07_02/run/d350_constrained_extension_summary.tsv"
D350_CLOUD = BASE / "bgs_d350_appendix_ijk_constrained_continuation_extension_2026_07_02/run/d350_constrained_extension_final_cloud.tsv"
D352_ROUTES = BASE / "bgs_d352_appendix_ik_source_plausibility_classifier_2026_07_02/run/d352_route_matrix.tsv"
D344_ROOTS = BASE / "bgs_d344_appendix_ik_qe_root_parameterization_audit_2026_07_02/run/d344_root_geometry_audit.tsv"

RESULT_JSON = RUN / "d353_appendix_ik_source_anchor_projection_result.json"
VARIANT_TSV = RUN / "d353_projection_variant_screen.tsv"
CLOUD_TSV = RUN / "d353_projection_cloud.tsv"
CLOUD_SUMMARY_TSV = RUN / "d353_projection_cloud_summary.tsv"
ROUTE_TSV = RUN / "d353_route_matrix.tsv"
MANIFEST_TSV = RUN / "d353_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d353_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d353.md"

SEEDS = ["appendix_i_endogenous_qe_source_seed", "appendix_k_extended_1983q1_2019q4"]
ROOT_NAMES = ["rootb1", "rootb2", "rootk1", "rootk2"]
MIN_SIG_L = 0.05
MIN_POSITIVE_SCALE = 1e-8
ROOT_LOWER = 1e-6
ROOT_UPPER = 0.995
MIN_ROOT_GAP = 0.01
FINITE_RATE_PASS = 0.95
BEST_GAIN_PASS = 1.0
IMPROVING_RATE_PASS = 0.20
MAX_TOTAL_EVALS_PER_SEED = 2600
MAX_CLOUD_VARIANTS_PER_SEED = 5


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def safe_float(value: Any) -> float:
    try:
        if value is None or value == "":
            return math.nan
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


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
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), dict(payload.get("summary", {}))


def values(names: list[str], vector: np.ndarray) -> dict[str, float]:
    return {name: float(vector[i]) for i, name in enumerate(names)}


def set_values(names: list[str], vector: np.ndarray, updates: dict[str, float]) -> np.ndarray:
    out = vector.copy()
    for name, value in updates.items():
        if name in names:
            out[names.index(name)] = value
    return out


def root_gap(vals: dict[str, float]) -> float:
    gaps = []
    for a, b in [("rootb1", "rootb2"), ("rootk1", "rootk2")]:
        if math.isfinite(vals.get(a, math.nan)) and math.isfinite(vals.get(b, math.nan)):
            gaps.append(abs(vals[a] - vals[b]))
    return min(gaps) if gaps else math.nan


def constraint_status(names: list[str], vector: np.ndarray, strict_gap: float = MIN_ROOT_GAP) -> tuple[bool, str]:
    vals = values(names, vector)
    issues: list[str] = []
    for name, value in vals.items():
        if name == "sig_l" and value < MIN_SIG_L:
            issues.append(f"sig_l_below_{MIN_SIG_L:g}")
        elif name.startswith("sig_") and value <= MIN_POSITIVE_SCALE:
            issues.append(f"{name}_nonpositive")
    for name in ROOT_NAMES:
        if name in vals and not (ROOT_LOWER < vals[name] < ROOT_UPPER):
            issues.append(f"{name}_outside_stationary_guard")
    for a, b in [("rootb1", "rootb2"), ("rootk1", "rootk2")]:
        if a in vals and b in vals and abs(vals[a] - vals[b]) < strict_gap - 1e-12:
            issues.append(f"{a}_{b}_gap_below_{strict_gap:g}")
    return not issues, ";".join(issues) if issues else "ok"


def anchor_updates() -> dict[str, dict[str, dict[str, float]]]:
    out: dict[str, dict[str, dict[str, float]]] = {seed: {} for seed in SEEDS}
    for row in read_tsv(D344_ROOTS):
        seed = row["seed"]
        if seed not in out:
            continue
        fam = row["root_family"]
        r1_name = row["r1_name"]
        r2_name = row["r2_name"]
        r1 = safe_float(row["official_r1_mean"])
        r2 = safe_float(row["official_r2_mean"])
        out[seed][f"{fam}_named"] = {r1_name: r1, r2_name: r2}
        out[seed][f"{fam}_swapped"] = {r1_name: r2, r2_name: r1}
    return out


def merged_root_update(seed_updates: dict[str, dict[str, float]], bond_key: str, capital_key: str) -> dict[str, float]:
    out = {}
    out.update(seed_updates[bond_key])
    out.update(seed_updates[capital_key])
    return out


def make_variants(seed: str, names: list[str], vector: np.ndarray) -> list[tuple[str, np.ndarray, str]]:
    vals = values(names, vector)
    updates = anchor_updates()[seed]
    variants: list[tuple[str, np.ndarray, str]] = [("d350_current", vector.copy(), "original D350 candidate")]
    root_combos = [
        ("published_named_roots", merged_root_update(updates, "bond_named", "capital_named"), "published root labels as named in source table"),
        ("published_swapped_roots", merged_root_update(updates, "bond_swapped", "capital_swapped"), "published root labels swapped within each AR2 pair"),
        ("published_ordered_high_low", {
            "rootb1": max(updates["bond_named"].values()),
            "rootb2": min(updates["bond_named"].values()),
            "rootk1": max(updates["capital_named"].values()),
            "rootk2": min(updates["capital_named"].values()),
        }, "published roots ordered high-low to avoid label ambiguity"),
    ]
    if seed.endswith("source_seed"):
        sig_l_grid = [0.05, 0.075, 0.1, 0.25, 0.5, 1.0, 1.5]
    else:
        sig_l_grid = [max(vals.get("sig_l", MIN_SIG_L), MIN_SIG_L), 0.1, 0.25, 0.5, 1.0]
    seen: set[tuple[float, ...]] = set()
    for root_label, root_update, reason in root_combos:
        for sig_l in sig_l_grid:
            update = dict(root_update)
            if "sig_l" in names:
                update["sig_l"] = sig_l
            label = f"{root_label}_sigl_{sig_l:g}"
            candidate = set_values(names, vector, update)
            key = tuple(round(float(x), 12) for x in candidate)
            if key not in seen:
                seen.add(key)
                variants.append((label, candidate, reason))
    return variants


def cloud_size(names: list[str]) -> int:
    return 2 * len(names)


def family(name: str) -> str:
    if name in ROOT_NAMES:
        return "qe_ar2_root"
    if name in {"sig_cbl", "rho_cbl", "lamb_cbl", "sig_qe_b", "sig_qe_k"}:
        return "cbl_qe_source_sensitive"
    if name in {"rho_i", "rho_u", "rho_z", "rho_g", "rho_w", "rho_p", "rho"}:
        return "persistence"
    if name.startswith("sig_"):
        return "shock_scale_or_preference"
    if name in {"LEV", "theta", "mean_term_spread"}:
        return "financial_or_measurement"
    return "other"


def top_family_string(top: str) -> str:
    out = []
    for item in [x for x in str(top).split(";") if x]:
        parts = item.split(":")
        if len(parts) >= 2:
            out.append(f"{parts[1]}={family(parts[1])}")
    return ";".join(out[:12])


def save_candidate(seed: str, variant: str, names: list[str], vector: np.ndarray, screen_row: dict[str, Any]) -> tuple[Path, Path]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    safe_variant = variant.replace(".", "p").replace("-", "m")
    stem = f"{seed}_{safe_variant}_d353_source_anchor_candidate"
    json_path = LOCAL / f"{stem}.json"
    npz_path = LOCAL / f"{stem}.npz"
    payload = {
        "seed": seed,
        "variant": variant,
        "parameter_names": names,
        "candidate_vector": [float(x) for x in vector],
        "screen": screen_row,
        "constraints": {
            "min_sig_l": MIN_SIG_L,
            "root_lower": ROOT_LOWER,
            "root_upper": ROOT_UPPER,
            "min_root_gap": MIN_ROOT_GAP,
        },
        "nonclaims": [
            "not_posterior_mode",
            "not_covariance",
            "not_mcmc",
            "not_appendix_replication",
        ],
    }
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    np.savez(npz_path, parameter_names=np.asarray(names, dtype=object), candidate_vector=vector)
    return json_path, npz_path


def evaluate_seed(seed: str, d349: Any, summary: dict[str, str], route: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    seed_info = next(item for item in d349.D309.SEEDS if item["seed"] == seed)
    names, base_vector, _candidate_summary = load_candidate(ROOT / summary["candidate_json"])
    mod, loaded = d349.D309.setup_model(seed_info)
    prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    if prior_names != names:
        raise RuntimeError(f"parameter-name mismatch for {seed}")

    base_comp = d349.D309.evaluate_components(mod, base_vector)
    base_lprob = float(base_comp["lprob"]) if base_comp["all_finite"] else math.nan
    variants = make_variants(seed, names, base_vector)
    variant_rows: list[dict[str, Any]] = []
    cloud_rows_all: list[dict[str, Any]] = []
    cloud_summary_rows: list[dict[str, Any]] = []
    finite_variants: list[tuple[float, str, np.ndarray, dict[str, Any]]] = []

    for label, vector, reason in variants:
        ok, issues = constraint_status(names, vector)
        vals = values(names, vector)
        comp = d349.D309.evaluate_components(mod, vector) if ok else {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": f"constraint_rejected:{issues}"}
        lprob = float(comp["lprob"]) if comp["all_finite"] else math.nan
        row = {
            "seed": seed,
            "appendix": seed_info["appendix"],
            "variant": label,
            "reason": reason,
            "route_from_d352": route,
            "constraint_ok": ok,
            "constraint_issues": issues,
            "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else 0,
            "lprior": comp["lprior"],
            "llike": comp["llike"],
            "lprob": comp["lprob"],
            "all_finite": comp["all_finite"],
            "lprob_delta_vs_d350": lprob - base_lprob if math.isfinite(lprob) and math.isfinite(base_lprob) else math.nan,
            "sig_l": vals.get("sig_l", math.nan),
            "rootb1": vals.get("rootb1", math.nan),
            "rootb2": vals.get("rootb2", math.nan),
            "rootk1": vals.get("rootk1", math.nan),
            "rootk2": vals.get("rootk2", math.nan),
            "root_gap_min": root_gap(vals),
            "rho_i": vals.get("rho_i", math.nan),
            "rho_u": vals.get("rho_u", math.nan),
            "sig_cbl": vals.get("sig_cbl", math.nan),
            "lamb_cbl": vals.get("lamb_cbl", math.nan),
            "error": comp.get("error", ""),
            "candidate_json": "",
            "candidate_npz": "",
            "candidate_json_sha256": "",
            "candidate_npz_sha256": "",
        }
        if comp["all_finite"]:
            finite_variants.append((lprob, label, vector.copy(), row))
        variant_rows.append(row)

    finite_variants.sort(key=lambda item: item[0], reverse=True)
    selected = finite_variants[:MAX_CLOUD_VARIANTS_PER_SEED]
    lookup = {}
    for row in read_tsv(D350_CLOUD):
        if row.get("seed") != seed:
            continue
        try:
            idx = int(row.get("parameter_index", "-1"))
        except ValueError:
            continue
        direction = row.get("direction", "")
        if idx >= 0 and direction in {"minus", "plus"}:
            lookup[(idx, direction)] = row

    counter = {"base": 0, "warm": 0, "cloud": 0, "trial": 0, "total": 0, "rejected": 0}
    best_cloud: dict[str, Any] | None = None
    for lprob, label, vector, screen_row in selected:
        if counter["total"] + cloud_size(names) > MAX_TOTAL_EVALS_PER_SEED:
            break
        cloud_summary, cloud_rows = d349.deterministic_cloud(mod, vector, names, lookup, lprob, counter)
        for row in cloud_rows:
            row.update({"seed": seed, "appendix": seed_info["appendix"], "variant": label, "family": family(row["parameter"])})
        cloud_rows_all.extend(cloud_rows)
        summary_row = {
            "seed": seed,
            "appendix": seed_info["appendix"],
            "variant": label,
            "route_from_d352": route,
            "base_lprob": lprob,
            "lprob_delta_vs_d350": screen_row["lprob_delta_vs_d350"],
            "cloud_complete": cloud_summary["cloud_complete"],
            "cloud_point_count": cloud_summary["cloud_point_count"],
            "evaluated_cloud_count": cloud_summary["evaluated_cloud_count"],
            "rejected_cloud_count": cloud_summary["rejected_cloud_count"],
            "finite_cloud_count": cloud_summary["finite_cloud_count"],
            "finite_cloud_rate": cloud_summary["finite_cloud_rate"],
            "improving_cloud_count": cloud_summary["improving_cloud_count"],
            "improving_cloud_rate": cloud_summary["improving_cloud_rate"],
            "best_cloud_gain": cloud_summary["best_cloud_gain"],
            "worst_cloud_gain": cloud_summary["worst_cloud_gain"],
            "top_improving_cloud_parameters": cloud_summary["top_improving_cloud_parameters"],
            "top_families": top_family_string(cloud_summary["top_improving_cloud_parameters"]),
            "sig_l": screen_row["sig_l"],
            "root_gap_min": screen_row["root_gap_min"],
            "candidate_json": "",
            "candidate_npz": "",
            "candidate_json_sha256": "",
            "candidate_npz_sha256": "",
        }
        json_path, npz_path = save_candidate(seed, label, names, vector, {**screen_row, **summary_row})
        summary_row["candidate_json"] = rel(json_path)
        summary_row["candidate_npz"] = rel(npz_path)
        summary_row["candidate_json_sha256"] = sha256(json_path)
        summary_row["candidate_npz_sha256"] = sha256(npz_path)
        for vrow in variant_rows:
            if vrow["variant"] == label:
                vrow["candidate_json"] = summary_row["candidate_json"]
                vrow["candidate_npz"] = summary_row["candidate_npz"]
                vrow["candidate_json_sha256"] = summary_row["candidate_json_sha256"]
                vrow["candidate_npz_sha256"] = summary_row["candidate_npz_sha256"]
        cloud_summary_rows.append(summary_row)
        if best_cloud is None or safe_float(summary_row["best_cloud_gain"]) < safe_float(best_cloud["best_cloud_gain"]):
            best_cloud = summary_row

    route_row = build_route(seed, seed_info["appendix"], route, variant_rows, cloud_summary_rows)
    return variant_rows, cloud_rows_all, cloud_summary_rows, route_row


def build_route(seed: str, appendix: str, d352_route: str, variants: list[dict[str, Any]], clouds: list[dict[str, Any]]) -> dict[str, Any]:
    finite_variants = [row for row in variants if bool(row.get("all_finite"))]
    if not finite_variants:
        route = "source_anchor_projection_blocked_no_finite_variant"
        next_action = "preserve source/model blocker and integrate into committee report"
        evidence = "no finite source-guard variant"
        status = "blocked"
    else:
        complete_clouds = [row for row in clouds if bool(row.get("cloud_complete"))]
        pass_clouds = [
            row for row in complete_clouds
            if safe_float(row.get("finite_cloud_rate")) >= FINITE_RATE_PASS
            and safe_float(row.get("improving_cloud_rate")) < IMPROVING_RATE_PASS
            and safe_float(row.get("best_cloud_gain")) < BEST_GAIN_PASS
        ]
        if pass_clouds:
            best = sorted(pass_clouds, key=lambda row: safe_float(row.get("base_lprob")), reverse=True)[0]
            route = "source_anchor_candidate_passes_cloud_gate"
            next_action = "separate covariance/mode-certificate preflight may be planned for this package-local candidate"
            evidence = f"candidate={best['variant']} finite_cloud={best['finite_cloud_count']}/{best['evaluated_cloud_count']} improve_rate={best['improving_cloud_rate']} best_gain={best['best_cloud_gain']}"
            status = "pass"
        elif complete_clouds:
            best = sorted(complete_clouds, key=lambda row: safe_float(row.get("best_cloud_gain")))[0]
            source_sensitive_top = "cbl_qe_source_sensitive" in str(best.get("top_families", ""))
            if appendix == "K" and not source_sensitive_top and safe_float(best.get("finite_cloud_rate")) >= FINITE_RATE_PASS:
                route = "targeted_guarded_continuation_nominated"
                next_action = "plan D354 targeted Appendix K source-guarded continuation from best projected candidate"
                status = "partial_continue"
            else:
                route = "source_anchor_projection_partial_but_still_blocked"
                next_action = "preserve blocker unless a narrower source-backed repair is planned"
                status = "partial_blocked"
            evidence = f"best_candidate={best['variant']} finite_cloud={best['finite_cloud_count']}/{best['evaluated_cloud_count']} improve_rate={best['improving_cloud_rate']} best_gain={best['best_cloud_gain']} top={best['top_improving_cloud_parameters']}"
        else:
            route = "source_anchor_projection_blocked_no_cloud"
            next_action = "inspect projection/cloud setup before any runtime continuation"
            evidence = f"finite_variants={len(finite_variants)} but no complete cloud"
            status = "blocked"
    return {
        "seed": seed,
        "appendix": appendix,
        "d352_route": d352_route,
        "d353_route": route,
        "status": status,
        "finite_variant_count": len(finite_variants),
        "cloud_count": len(clouds),
        "evidence": evidence,
        "next_action": next_action,
        "nonclaim": "pre-sampler projection only; not posterior mode, covariance, MCMC, Appendix replication, final BGS truth, paper-error proof, or committee-submission certification",
    }


def write_markdown(verdict: str, routes: list[dict[str, Any]], clouds: list[dict[str, Any]]) -> None:
    route_lines = "\n".join(
        f"| {row['seed']} | {row['d353_route']} | {row['status']} | {row['evidence']} | {row['next_action']} |"
        for row in routes
    )
    cloud_lines = "\n".join(
        f"- `{row['seed']}` `{row['variant']}`: finite cloud `{row['finite_cloud_count']}/{row['evaluated_cloud_count']}`, improve rate `{row['improving_cloud_rate']}`, best gain `{row['best_cloud_gain']}`, top `{row['top_improving_cloud_parameters']}`."
        for row in clouds
    )
    if not cloud_lines:
        cloud_lines = "- No complete cloud diagnostics were produced."
    PHASE_RESULT.write_text(
        f"""# D353 Phase Result: Appendix I/K Source-Anchor Projection Preflight

Date: 2026-07-02

Verdict: `{verdict}`

D353 tested package-local source-anchored variants for Appendix I and Appendix
K using the same D309 pydsge setup and D349 deterministic-cloud machinery. It
did not edit source YAML/data/model files and did not run covariance, posterior
sampling, MCMC, counterfactuals, or Appendix-output replication.

## Route Matrix

| seed | route | status | evidence | next action |
| --- | --- | --- | --- | --- |
{route_lines}

## Cloud Diagnostics

{cloud_lines}

## Artifacts

- Variant screen: `run/d353_projection_variant_screen.tsv`
- Cloud summary: `run/d353_projection_cloud_summary.tsv`
- Cloud rows: `run/d353_projection_cloud.tsv`
- Route matrix: `run/d353_route_matrix.tsv`
- JSON result: `run/d353_appendix_ik_source_anchor_projection_result.json`

## Nonclaims

- No Appendix I/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D353 Appendix I/K Source-Anchor Projection

D353 verdict: `{verdict}`.

The route matrix is the decision artifact. If Appendix K receives a guarded
continuation nomination, the next legitimate debugging step is a K-only
source-guarded continuation from the best projected candidate. If Appendix I
remains partial-blocked, it should be documented as a source/model blocker
unless a narrower source-backed repair is found.
""",
        encoding="utf-8",
    )
    for row in routes:
        node = NODE_DIR / f"d353_node_{row['appendix'].lower()}_{row['d353_route']}.md"
        node.write_text(
            f"""# D353 Node: Appendix {row['appendix']} {row['d353_route']}

- Seed: `{row['seed']}`
- D352 route: `{row['d352_route']}`
- D353 route: `{row['d353_route']}`
- Evidence: {row['evidence']}
- Next action: {row['next_action']}
- Nonclaim: {row['nonclaim']}
""",
            encoding="utf-8",
        )


def main() -> int:
    started = time.time()
    for path in [RUN, LOCAL, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D353",
        "objective": "Appendix I/K source-anchor projection preflight",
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
    required = [PLAN, D349_SCRIPT, D350_SUMMARY, D350_CLOUD, D352_ROUTES, D344_ROOTS]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D353_SOURCE_ANCHOR_PREFLIGHT_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    try:
        d349 = load_module(D349_SCRIPT, "d353_d349")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.MAX_TOTAL_EVALS_PER_SEED = MAX_TOTAL_EVALS_PER_SEED
        d349.MIN_ROOT_GAP = MIN_ROOT_GAP
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d353_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d353_d349_d341")
        d349.D341.D309 = d349.D309

        summaries = {row["seed"]: row for row in read_tsv(D350_SUMMARY) if row.get("seed") in SEEDS}
        routes = {row["seed"]: row.get("route", "") for row in read_tsv(D352_ROUTES)}
        variant_rows: list[dict[str, Any]] = []
        cloud_rows: list[dict[str, Any]] = []
        cloud_summary_rows: list[dict[str, Any]] = []
        route_rows: list[dict[str, Any]] = []
        for seed in SEEDS:
            vrows, crows, csrows, rrow = evaluate_seed(seed, d349, summaries[seed], routes.get(seed, "unknown"))
            variant_rows.extend(vrows)
            cloud_rows.extend(crows)
            cloud_summary_rows.extend(csrows)
            route_rows.append(rrow)

        verdict = "D353_SOURCE_ANCHOR_PREFLIGHT_ACCEPTED" if route_rows else "D353_SOURCE_ANCHOR_PREFLIGHT_BLOCKED"
        write_tsv(
            VARIANT_TSV,
            variant_rows,
            [
                "seed",
                "appendix",
                "variant",
                "reason",
                "route_from_d352",
                "constraint_ok",
                "constraint_issues",
                "loaded_rows",
                "lprior",
                "llike",
                "lprob",
                "all_finite",
                "lprob_delta_vs_d350",
                "sig_l",
                "rootb1",
                "rootb2",
                "rootk1",
                "rootk2",
                "root_gap_min",
                "rho_i",
                "rho_u",
                "sig_cbl",
                "lamb_cbl",
                "error",
                "candidate_json",
                "candidate_npz",
                "candidate_json_sha256",
                "candidate_npz_sha256",
            ],
        )
        write_tsv(
            CLOUD_SUMMARY_TSV,
            cloud_summary_rows,
            [
                "seed",
                "appendix",
                "variant",
                "route_from_d352",
                "base_lprob",
                "lprob_delta_vs_d350",
                "cloud_complete",
                "cloud_point_count",
                "evaluated_cloud_count",
                "rejected_cloud_count",
                "finite_cloud_count",
                "finite_cloud_rate",
                "improving_cloud_count",
                "improving_cloud_rate",
                "best_cloud_gain",
                "worst_cloud_gain",
                "top_improving_cloud_parameters",
                "top_families",
                "sig_l",
                "root_gap_min",
                "candidate_json",
                "candidate_npz",
                "candidate_json_sha256",
                "candidate_npz_sha256",
            ],
        )
        write_tsv(
            CLOUD_TSV,
            cloud_rows,
            [
                "seed",
                "appendix",
                "variant",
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
        write_tsv(
            ROUTE_TSV,
            route_rows,
            [
                "seed",
                "appendix",
                "d352_route",
                "d353_route",
                "status",
                "finite_variant_count",
                "cloud_count",
                "evidence",
                "next_action",
                "nonclaim",
            ],
        )
        write_markdown(verdict, route_rows, cloud_summary_rows)

        result.update(
            {
                "verdict": verdict,
                "elapsed_seconds": time.time() - started,
                "variant_screen": rel(VARIANT_TSV),
                "cloud_summary": rel(CLOUD_SUMMARY_TSV),
                "cloud_rows": rel(CLOUD_TSV),
                "route_matrix": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
                "routes": route_rows,
            }
        )
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D353_SOURCE_ANCHOR_PREFLIGHT_BLOCKED",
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
        ("variant_screen", VARIANT_TSV),
        ("cloud_summary", CLOUD_SUMMARY_TSV),
        ("cloud_rows", CLOUD_TSV),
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
