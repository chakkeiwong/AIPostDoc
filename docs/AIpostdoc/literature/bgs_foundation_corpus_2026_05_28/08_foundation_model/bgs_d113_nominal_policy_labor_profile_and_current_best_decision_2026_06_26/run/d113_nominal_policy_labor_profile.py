#!/usr/bin/env python3
"""D113 deterministic profile for remaining nominal-policy/labor residuals."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
MODEL = FOUNDATION / "08_foundation_model"

D91 = MODEL / "bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26"
D110 = MODEL / "bgs_d110_d107_confirmatory_longer_protocol_2026_06_26"
D111 = MODEL / "bgs_d111_nominal_policy_labor_residual_source_audit_2026_06_26"
D112 = MODEL / "bgs_d112_current_best_consolidation_and_mean_l_normalization_preflight_2026_06_26"

D91_RUNNER = D91 / "run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
D110_RESULT = D110 / "run/d110_d107_confirmatory_longer_protocol_result.json"
D110_RHAT = D110 / "run/d110_smoke_rhat.tsv"
D110_WATCHED = D110 / "run/d110_watched_parameter_summary.tsv"
D112_RESULT = D112 / "run/d112_current_best_consolidation_mean_l_preflight_result.json"
D112_YAML = D112 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
D112_DATA = D112 / "local_inputs/BGS_est_data_d112_copy.csv"
D112_MODE = D112 / "local_inputs/d112_d75d_mode.mat"
BGS_YAML = FOUNDATION / "03_code_and_replication_sources/bgs_rnk_exo.yaml"
BGS_TEXT = FOUNDATION / "04_text_extracts/bgs_qe_primary_pdftotext.txt"
SW_MOD = FOUNDATION / "03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod"

LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d113_copy.csv"
LOCAL_MODE = LOCAL / "d113_d75d_mode.mat"

RESULT_JSON = RUN / "d113_nominal_policy_labor_profile_result.json"
SOURCE_AUDIT = RUN / "d113_source_artifact_audit.tsv"
COMPAT_PATH = RUN / "d113_compatibility_shim_report.tsv"
SETUP_TSV = RUN / "d113_setup_summary.tsv"
PROFILE_TSV = RUN / "d113_scalar_profiles.tsv"
ANCHOR_TSV = RUN / "d113_source_anchor_matrix.tsv"
DECISION_TSV = RUN / "d113_decision.tsv"
NODE_CARD = NODE_CARDS / "d113_node_001_nominal_policy_labor_scalar_profile.md"

EXPECTED_NDIM = 45
WATCH_PARAMS = ["rho_r", "rho_p", "rho", "phi_pi", "sig_l"]
ANCHOR_TERMS = [
    "rho_r", "rho_p", "rho", "phi_pi", "sig_l", "eps_r", "eps_p",
    "Taylor", "rn", "crhoms", "crhopinf", "crr", "crpi", "csigl",
    "Lab", "Labor hours", "mean_l",
]
SOURCE_VALUES = {
    "rho_r": [0.3, 0.5, 0.7, 0.9],
    "rho_p": [0.5, 0.7, 0.9, 0.95, 0.98],
    "rho": [0.5, 0.75, 0.8, 0.9],
    "phi_pi": [1.0, 1.5, 1.7, 2.0],
    "sig_l": [1.5, 2.0, 3.0, 3.341],
}


def rel(path: Path) -> str:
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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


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


def fail_result(result: dict[str, Any], step: str, exc: BaseException) -> None:
    result[f"{step}_status"] = "ERROR"
    result[f"{step}_error_type"] = type(exc).__name__
    result[f"{step}_error"] = str(exc)
    result[f"{step}_traceback_tail"] = traceback.format_exc().splitlines()[-50:]


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def source_artifact_audit() -> dict[str, Any]:
    artifacts = [
        ("d91_runner", D91_RUNNER),
        ("d110_result", D110_RESULT),
        ("d110_rhat", D110_RHAT),
        ("d110_watched", D110_WATCHED),
        ("d112_result", D112_RESULT),
        ("d112_yaml", D112_YAML),
        ("d112_data", D112_DATA),
        ("d112_mode", D112_MODE),
        ("bgs_yaml", BGS_YAML),
        ("bgs_text", BGS_TEXT),
        ("sw_pfeifer_mod", SW_MOD),
    ]
    rows = [
        {"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
        for role, path in artifacts
    ]
    write_tsv(SOURCE_AUDIT, rows, ["role", "path", "exists", "sha256"])
    missing = [row["role"] for row in rows if not row["exists"]]
    return {"status": "OK" if not missing else "MISSING", "missing": missing, "rows": rows}


def copy_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D112_YAML, LOCAL_YAML)
    shutil.copy2(D112_DATA, LOCAL_DATA)
    shutil.copy2(D112_MODE, LOCAL_MODE)
    return {
        "yaml": rel(LOCAL_YAML),
        "data": rel(LOCAL_DATA),
        "mode": rel(LOCAL_MODE),
        "yaml_sha256": sha256(LOCAL_YAML),
        "data_sha256": sha256(LOCAL_DATA),
        "mode_sha256": sha256(LOCAL_MODE),
    }


def components(mod, vector: np.ndarray) -> dict[str, Any]:
    lprob = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
    try:
        llike = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    except Exception:
        llike = math.nan
    try:
        lprior = float(mod.lprior(vector))
    except Exception:
        lprior = lprob - llike if math.isfinite(lprob) and math.isfinite(llike) else math.nan
    return {
        "lprob": lprob,
        "llike": llike,
        "lprior": lprior,
        "all_finite": math.isfinite(lprob) and math.isfinite(lprior) and (math.isfinite(llike) or math.isnan(llike)),
    }


def line_anchors(path: Path, source_label: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    for line_no, line in enumerate(lines, start=1):
        compact = line.replace(" ", "")
        matched = [term for term in ANCHOR_TERMS if term in line or term.replace(" ", "") in compact]
        if not matched:
            continue
        role = "other"
        if {"rho_r", "eps_r", "Taylor", "rn", "crhoms", "crr", "crpi"}.intersection(matched):
            role = "nominal_policy_rule_or_policy_shock"
        if {"rho_p", "eps_p", "crhopinf"}.intersection(matched):
            role = "price_markup_process"
        if {"sig_l", "csigl", "Lab", "Labor hours", "mean_l"}.intersection(matched):
            role = "labor_or_labor_measurement"
        rows.append({
            "source": source_label,
            "line": line_no,
            "role": role,
            "matched_terms": ",".join(matched),
            "text": line.strip(),
        })
    return rows


def d110_context() -> dict[str, Any]:
    rhats = {row["parameter"]: float(row["smoke_split_rhat"]) for row in read_tsv(D110_RHAT)}
    watched = {row["parameter"]: row for row in read_tsv(D110_WATCHED)}
    return {
        "rhats": {name: rhats.get(name) for name in WATCH_PARAMS},
        "watched": {name: watched.get(name, {}) for name in WATCH_PARAMS},
    }


def candidate_values(name: str, mode_value: float) -> list[tuple[str, float]]:
    values: list[tuple[str, float]] = [("mode", mode_value)]
    for value in SOURCE_VALUES[name]:
        values.append(("source_or_prior_anchor", value))
    if name in {"rho_r", "rho_p", "rho"}:
        for delta in [-0.05, 0.05]:
            v = min(max(mode_value + delta, 0.01), 0.999)
            values.append(("local_pm_0p05", v))
    elif name == "phi_pi":
        for delta in [-0.25, 0.25]:
            values.append(("local_pm_0p25", mode_value + delta))
    elif name == "sig_l":
        for delta in [-0.5, 0.5]:
            values.append(("local_pm_0p5", max(mode_value + delta, 0.25)))
    out: list[tuple[str, float]] = []
    seen: set[float] = set()
    for label, value in values:
        key = round(float(value), 10)
        if key in seen:
            continue
        seen.add(key)
        out.append((label, float(value)))
    return out


def main() -> None:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D113",
        "objective": "nominal-policy/labor scalar profile and current-best decision",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "non_claims": [
            "deterministic_profile_only",
            "no_sampler_runtime",
            "no_source_yaml_or_model_edit",
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_final_bgs_truth",
            "no_final_code_doc_gate_pass",
        ],
    }
    try:
        audit = source_artifact_audit()
        result["source_artifact_audit"] = audit
        if audit["missing"]:
            result["verdict"] = "D113_BLOCKED_SETUP_OR_NONFINITE_BASELINE"
            result["blocker"] = f"missing artifacts: {audit['missing']}"
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return
        d112 = read_json(D112_RESULT)
        result["d112_verdict"] = d112.get("verdict")
        if d112.get("verdict") != "D112_MEAN_L_ACTIVE_VALUE_SOURCE_REQUIRED_NO_FREEZE":
            raise RuntimeError(f"unexpected D112 verdict {d112.get('verdict')}")
        result["local_input_copy"] = copy_inputs()

        anchors: list[dict[str, Any]] = []
        for path, label in [(BGS_TEXT, "bgs_paper_text"), (BGS_YAML, "bgs_author_yaml"), (SW_MOD, "sw_pfeifer_mod")]:
            anchors.extend(line_anchors(path, label))
        write_tsv(ANCHOR_TSV, anchors, ["source", "line", "role", "matched_terms", "text"])

        d91 = load_module(D91_RUNNER, "d113_d91_runner")
        d91.LOCAL_YAML = LOCAL_YAML
        d91.LOCAL_DATA = LOCAL_DATA
        d91.LOCAL_MODE = LOCAL_MODE
        d91.COMPAT_PATH = COMPAT_PATH
        d91.install_numba_cache_shim()
        d91.install_compat_shims()
        d91.install_pydsge_symbol_shim()
        write_tsv(COMPAT_PATH, d91.COMPAT_ROWS, ["shim", "status", "reason"])

        from pydsge import DSGE

        mod, loaded = d91.setup_model(DSGE)
        names = d91.prior_names(mod)
        vector, _projection_rows, projection_complete, projection_missing = d91.mode_projection(mod, names)
        if not projection_complete:
            raise RuntimeError(f"missing projection values: {projection_missing}")
        if int(getattr(mod, "ndim")) != EXPECTED_NDIM or len(names) != EXPECTED_NDIM:
            raise RuntimeError(f"unexpected dimensions ndim={getattr(mod, 'ndim')} names={len(names)}")
        baseline = components(mod, vector)
        setup_row = {
            "loaded_rows": int(getattr(loaded, "shape", [0])[0]) if getattr(loaded, "shape", None) else 0,
            "ndim": int(getattr(mod, "ndim")),
            "n_priors": len(names),
            "projection_complete": projection_complete,
            "projection_missing": ",".join(projection_missing),
            "baseline_lprob": baseline["lprob"],
            "baseline_llike": baseline["llike"],
            "baseline_lprior": baseline["lprior"],
            "baseline_all_finite": baseline["all_finite"],
        }
        write_tsv(SETUP_TSV, [setup_row], list(setup_row.keys()))
        result["setup"] = setup_row
        if not baseline["all_finite"]:
            result["verdict"] = "D113_BLOCKED_SETUP_OR_NONFINITE_BASELINE"
            result["blocker"] = "baseline components nonfinite"
            result["wall_seconds"] = round(time.time() - started, 6)
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            return

        d110 = d110_context()
        profile_rows: list[dict[str, Any]] = []
        for name in WATCH_PARAMS:
            idx = names.index(name)
            mode_value = float(vector[idx])
            for anchor_type, value in candidate_values(name, mode_value):
                trial = vector.copy()
                trial[idx] = value
                comp = components(mod, trial)
                profile_rows.append({
                    "parameter": name,
                    "anchor_type": anchor_type,
                    "value": value,
                    "mode_value": mode_value,
                    "delta_from_mode_value": value - mode_value,
                    "lprob": comp["lprob"],
                    "llike": comp["llike"],
                    "lprior": comp["lprior"],
                    "delta_lprob_vs_mode": comp["lprob"] - baseline["lprob"],
                    "delta_llike_vs_mode": comp["llike"] - baseline["llike"] if math.isfinite(comp["llike"]) and math.isfinite(baseline["llike"]) else math.nan,
                    "delta_lprior_vs_mode": comp["lprior"] - baseline["lprior"],
                    "all_finite": comp["all_finite"],
                    "d110_smoke_rhat": d110["rhats"].get(name),
                    "d110_raw_mean": d110["watched"].get(name, {}).get("raw_mean", ""),
                    "d110_raw_min": d110["watched"].get(name, {}).get("raw_min", ""),
                    "d110_raw_max": d110["watched"].get(name, {}).get("raw_max", ""),
                })
        write_tsv(
            PROFILE_TSV,
            profile_rows,
            [
                "parameter", "anchor_type", "value", "mode_value", "delta_from_mode_value",
                "lprob", "llike", "lprior", "delta_lprob_vs_mode", "delta_llike_vs_mode",
                "delta_lprior_vs_mode", "all_finite", "d110_smoke_rhat", "d110_raw_mean",
                "d110_raw_min", "d110_raw_max",
            ],
        )

        best_by_param: dict[str, dict[str, Any]] = {}
        for name in WATCH_PARAMS:
            rows = [row for row in profile_rows if row["parameter"] == name and row["all_finite"]]
            best_by_param[name] = max(rows, key=lambda row: row["lprob"])
        nominated = [
            row for row in best_by_param.values()
            if row["anchor_type"] != "mode" and float(row["delta_lprob_vs_mode"]) > 1.0
        ]
        if nominated:
            verdict = "D113_SCALAR_REPAIR_NODE_NOMINATED"
            next_frontier = "D114_SOURCE_BACKED_RUNTIME_SENSITIVITY_FOR_NOMINATED_SCALAR"
            rationale = "At least one source/prior/local scalar anchor improves deterministic log probability by more than 1.0 versus the projected mode."
        else:
            verdict = "D113_NO_SINGLE_SCALAR_REPAIR_CURRENT_BEST_REPORT_GATE"
            next_frontier = "D114_CURRENT_BEST_CODE_DOC_CONSOLIDATION_WITH_BLOCKER_TABLE"
            rationale = "No remaining nominal-policy/labor scalar profile gives a strong source-backed one-dimensional repair signal; consolidate current-best code/report and preserve residuals as blockers."
        decision = {
            "verdict": verdict,
            "next_frontier": next_frontier,
            "rationale": rationale,
            "best_rho_r_delta": best_by_param["rho_r"]["delta_lprob_vs_mode"],
            "best_rho_p_delta": best_by_param["rho_p"]["delta_lprob_vs_mode"],
            "best_rho_delta": best_by_param["rho"]["delta_lprob_vs_mode"],
            "best_phi_pi_delta": best_by_param["phi_pi"]["delta_lprob_vs_mode"],
            "best_sig_l_delta": best_by_param["sig_l"]["delta_lprob_vs_mode"],
        }
        write_tsv(DECISION_TSV, [decision], list(decision.keys()))
        NODE_CARD.write_text(
            "# D113 Node 001: Nominal Policy/Labor Scalar Profile\n\n"
            f"Verdict: `{verdict}`.\n\n"
            "D113 profiled `rho_r`, `rho_p`, `rho`, `phi_pi`, and `sig_l` around "
            "the D76/D110 projected mode using source/prior/local anchors. This is "
            "a deterministic preflight only. It does not establish posterior "
            "convergence, final BGS truth, or final code/doc readiness.\n\n"
            f"Next frontier: `{next_frontier}`.\n",
            encoding="utf-8",
        )
        result["d110_context"] = d110
        result["best_by_parameter"] = best_by_param
        result["decision"] = decision
        result["verdict"] = verdict
        result["next_frontier"] = next_frontier
    except Exception as exc:  # noqa: BLE001
        fail_result(result, "d113", exc)
        result["verdict"] = "D113_BLOCKED_SETUP_OR_NONFINITE_BASELINE"
        result["next_frontier"] = "D113_REPAIR_BEFORE_NEXT_NODE"

    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
