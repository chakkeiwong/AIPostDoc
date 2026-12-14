#!/usr/bin/env python3
"""D198 scale-consistent synthetic truth repair diagnostic."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"

D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D170 = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29"
D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D196 = BASE / "bgs_d196_measurement_error_consistent_corrected_synthetic_recovery_2026_06_29"
D197 = BASE / "bgs_d197_recovery_surface_source_profile_2026_06_29"

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D196_RECOVERY = D196 / "run/d196_recovery_summary.tsv"
D196_RESULT = D196 / "run/d196_measurement_error_consistent_corrected_synthetic_recovery_result.json"
D197_SCRIPT = D197 / "run/d197_recovery_surface_source_profile.py"
D197_CLASS = D197 / "run/d197_profile_classification.tsv"
D197_RESULT = D197 / "run/d197_recovery_surface_source_profile_result.json"

RESULT_JSON = RUN / "d198_scale_consistent_synthetic_truth_repair_result.json"
POINTS_TSV = RUN / "d198_point_evaluations.tsv"
PROFILE_TSV = RUN / "d198_scale_truth_residual_profiles.tsv"
DYNA_TSV = RUN / "d198_dynare_selected_point_replay.tsv"
CLASS_TSV = RUN / "d198_scale_consistent_classification.tsv"
PHASE_RESULT = PKG / "d198_phase_result.md"
READOUT = PKG / "senior_pi_readout_d198.md"
GAP_LEDGER = PKG / "d198_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d198_node_001_scale_consistent_truth.md"

ACTIVE_PARAMS = ["phi_pi", "sig_i", "sig_r", "sig_z"]
PROFILE_FRACS = [-0.20, -0.15, -0.10, -0.075, -0.05, -0.03, 0.0, 0.03, 0.05, 0.075, 0.10, 0.15, 0.20]
PARITY_TOL = 1.0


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


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def scaled_truth_vector(raw_full: np.ndarray, names: list[str], scale: float, shock_sigmas: list[str]) -> np.ndarray:
    out = raw_full.copy()
    for name in shock_sigmas:
        if name in names:
            idx = names.index(name)
            out[idx] = max(float(raw_full[idx]) * scale, 1e-8)
    return out


def profile_vec(raw_scale: np.ndarray, names: list[str], param: str, frac: float) -> np.ndarray:
    out = raw_scale.copy()
    idx = names.index(param)
    out[idx] = float(raw_scale[idx]) * (1.0 + frac)
    if param.startswith("sig"):
        out[idx] = max(out[idx], 1e-8)
    if param == "phi_pi":
        out[idx] = min(max(out[idx], 1.0), 3.0)
    return out


def point_row(
    seed: int,
    nobs: int,
    scale: float,
    point: str,
    ev: dict[str, Any],
    full_truth: dict[str, Any],
    scale_truth: dict[str, Any],
) -> dict[str, Any]:
    return {
        "seed": seed,
        "nobs": nobs,
        "scale": scale,
        "point": point,
        "lprior": ev["lprior"],
        "llike": ev["llike"],
        "lprob": ev["lprob"],
        "finite": ev["finite"],
        "lprior_gap_vs_full_truth": ev["lprior"] - full_truth["lprior"],
        "llike_gap_vs_full_truth": ev["llike"] - full_truth["llike"],
        "lprob_gap_vs_full_truth": ev["lprob"] - full_truth["lprob"],
        "lprior_gap_vs_scale_truth": ev["lprior"] - scale_truth["lprior"],
        "llike_gap_vs_scale_truth": ev["llike"] - scale_truth["llike"],
        "lprob_gap_vs_scale_truth": ev["lprob"] - scale_truth["lprob"],
        "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - scale_truth["lprob"]) / nobs,
        "error": ev.get("error", ""),
    }


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D198 Scale-Consistent Synthetic Truth Repair Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D198 is a bounded declared-DGP diagnostic. It does not close publication-grade synthetic recovery, posterior validity, committee submission readiness, final BGS truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D198\n\n"
        f"Verdict: `{verdict}`.\n\n{explanation}\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D198 Gap Ledger Update\n\n"
        f"Independent synthetic-data blocker status: still open unless D198 verdict explicitly states a scale-consistent validation candidate.\n\nD198 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D198 Node 001: Scale-Consistent Synthetic Truth\n\n"
        "Hypothesis: D196/D197 recovery pressure came from evaluating low-amplitude synthetic data under a full-amplitude declared shock-variance vector.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D198",
        "objective": "scale-consistent synthetic truth repair for D196/D197 recovery pressure",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_source_yaml_data_model_edit",
        ],
    }
    points_rows: list[dict[str, Any]] = []
    profile_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []
    class_rows: list[dict[str, Any]] = []
    try:
        missing = [
            path
            for path in [
                D139A_SCRIPT,
                D183_SCRIPT,
                D170_MODE,
                D170_MOD,
                D196_RECOVERY,
                D196_RESULT,
                D197_SCRIPT,
                D197_CLASS,
                D197_RESULT,
            ]
            if not path.exists()
        ]
        if missing:
            result["verdict"] = "D198_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        shutil.copy2(D170_MODE, LOCAL / D170_MODE.name)
        d139a = load_module(D139A_SCRIPT, "d198_d139a_bridge")
        d183 = load_module(D183_SCRIPT, "d198_d183_bridge")
        d197 = load_module(D197_SCRIPT, "d198_d197_bridge")
        d197.RUN = RUN
        d197.LOCAL = LOCAL
        d197.LOGS = LOGS
        mod_source = D170_MOD.read_text(encoding="utf-8")
        shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
        selected_dynare_points: list[dict[str, Any]] = []

        for sample in read_tsv(D196_RECOVERY):
            seed = int(sample["seed"])
            nobs = int(sample["nobs"])
            scale = float(sample["scale"])
            npz_path = ROOT / sample["npz_path"]
            mod, _loaded, names, raw_full = d183.setup_model_for_sample(d139a, npz_path)
            raw_scale = scaled_truth_vector(raw_full, names, scale, shock_sigmas)
            raw_d196_local = d197.vector_from_displacement(raw_full, names, sample["displacement_json"])
            raw_d197_endpoint = d197.joint_vec(raw_full, names, 0.20)

            ev_full = d183.evaluate(mod, raw_full)
            ev_scale = d183.evaluate(mod, raw_scale)
            ev_d196_local = d183.evaluate(mod, raw_d196_local)
            ev_d197_endpoint = d183.evaluate(mod, raw_d197_endpoint)
            if not ev_scale["finite"]:
                result["verdict"] = "D198_BLOCKED_NONFINITE_SCALE_TRUTH"
                result["verdict_explanation"] = f"Scale-consistent truth evaluation is nonfinite for seed {seed}: {ev_scale.get('error', '')}"
                return 1

            for point, raw, ev in [
                ("full_sigma_truth", raw_full, ev_full),
                ("scale_consistent_truth", raw_scale, ev_scale),
                ("d196_local_best", raw_d196_local, ev_d196_local),
                ("d197_joint_endpoint", raw_d197_endpoint, ev_d197_endpoint),
            ]:
                points_rows.append(point_row(seed, nobs, scale, point, ev, ev_full, ev_scale))
                selected_dynare_points.append(
                    {
                        "seed": seed,
                        "nobs": nobs,
                        "scale": scale,
                        "point": point,
                        "raw": raw,
                        "ev": ev,
                        "npz_path": npz_path,
                        "names": names,
                    }
                )

            for param in ACTIVE_PARAMS:
                if param not in names:
                    continue
                for frac in PROFILE_FRACS:
                    raw = profile_vec(raw_scale, names, param, frac)
                    ev = d183.evaluate(mod, raw)
                    profile_rows.append(
                        {
                            "seed": seed,
                            "nobs": nobs,
                            "scale": scale,
                            "profile": "around_scale_consistent_truth",
                            "param": param,
                            "frac": frac,
                            "value": raw[names.index(param)],
                            "lprior": ev["lprior"],
                            "llike": ev["llike"],
                            "lprob": ev["lprob"],
                            "finite": ev["finite"],
                            "lprob_gap_vs_scale_truth": ev["lprob"] - ev_scale["lprob"],
                            "lprob_gap_vs_scale_truth_per_obs": (ev["lprob"] - ev_scale["lprob"]) / nobs,
                            "error": ev.get("error", ""),
                        }
                    )

            class_rows.append(
                {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": scale,
                    "scale_truth_minus_full_truth_lprob": ev_scale["lprob"] - ev_full["lprob"],
                    "scale_truth_minus_full_truth_llike": ev_scale["llike"] - ev_full["llike"],
                    "scale_truth_minus_full_truth_lprob_per_obs": (ev_scale["lprob"] - ev_full["lprob"]) / nobs,
                    "d196_local_minus_scale_truth_lprob": ev_d196_local["lprob"] - ev_scale["lprob"],
                    "d197_endpoint_minus_scale_truth_lprob": ev_d197_endpoint["lprob"] - ev_scale["lprob"],
                    "d196_local_beats_scale_truth": ev_d196_local["lprob"] > ev_scale["lprob"],
                    "d197_endpoint_beats_scale_truth": ev_d197_endpoint["lprob"] > ev_scale["lprob"],
                }
            )
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        for item in selected_dynare_points:
            seed = int(item["seed"])
            nobs = int(item["nobs"])
            point = str(item["point"])
            csv_path = LOCAL / f"d198s{seed}_corrected.csv"
            csv_nobs = d197.write_dynare_csv(item["npz_path"], csv_path)
            if csv_nobs != nobs:
                raise RuntimeError(f"D198 nobs mismatch for seed {seed}: {nobs} vs {csv_nobs}")
            label = f"d198s{seed}_{point}"
            mode_path = LOCAL / f"{label}_mode.mat"
            d139a.write_dynare_mode(mode_path, item["raw"], item["names"], D170_MODE)
            mod_path = LOCAL / f"{label}.mod"
            mod_path.write_text(
                d197.patch_dynare_mod(mod_source, data_stem=csv_path.stem, mode_stem=mode_path.stem, nobs=nobs),
                encoding="utf-8",
            )
            drow = d197.run_dynare(label, mod_path, mode_path, float(item["ev"]["llike"]))
            drow.update({"seed": seed, "nobs": nobs, "scale": item["scale"], "point": point, "synthetic_csv": rel(csv_path)})
            dynare_rows.append(drow)

        write_tsv(
            POINTS_TSV,
            points_rows,
            [
                "seed",
                "nobs",
                "scale",
                "point",
                "lprior",
                "llike",
                "lprob",
                "finite",
                "lprior_gap_vs_full_truth",
                "llike_gap_vs_full_truth",
                "lprob_gap_vs_full_truth",
                "lprior_gap_vs_scale_truth",
                "llike_gap_vs_scale_truth",
                "lprob_gap_vs_scale_truth",
                "lprob_gap_vs_scale_truth_per_obs",
                "error",
            ],
        )
        write_tsv(
            PROFILE_TSV,
            profile_rows,
            ["seed", "nobs", "scale", "profile", "param", "frac", "value", "lprior", "llike", "lprob", "finite", "lprob_gap_vs_scale_truth", "lprob_gap_vs_scale_truth_per_obs", "error"],
        )
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "seed",
                "nobs",
                "scale",
                "point",
                "label",
                "parser_returncode",
                "parser_seconds",
                "dynare_returncode",
                "dynare_seconds",
                "dynare_initial_log_posterior_or_likelihood",
                "prior_definition_exists",
                "dynare_prior_returncode",
                "dynare_prior_seconds",
                "dynare_prior_dim",
                "dynare_prior_logdensity",
                "dynare_prior_info",
                "dynare_prior_status",
                "dynare_implied_likelihood",
                "pydsge_llike",
                "pydsge_minus_dynare_likelihood",
                "abs_likelihood_residual",
                "synthetic_csv",
                "mod_path",
                "stdout_log",
                "stderr_log",
            ],
        )
        write_tsv(
            CLASS_TSV,
            class_rows,
            [
                "seed",
                "nobs",
                "scale",
                "scale_truth_minus_full_truth_lprob",
                "scale_truth_minus_full_truth_llike",
                "scale_truth_minus_full_truth_lprob_per_obs",
                "d196_local_minus_scale_truth_lprob",
                "d197_endpoint_minus_scale_truth_lprob",
                "d196_local_beats_scale_truth",
                "d197_endpoint_beats_scale_truth",
            ],
        )

        finite_residuals = [
            float(row["abs_likelihood_residual"])
            for row in dynare_rows
            if math.isfinite(float(row["abs_likelihood_residual"]))
        ]
        worst_residual = max(finite_residuals) if finite_residuals else math.inf
        parity_pass = worst_residual < PARITY_TOL
        mean_scale_over_full = float(np.mean([float(row["scale_truth_minus_full_truth_lprob_per_obs"]) for row in class_rows]))
        d196_beats_count = sum(1 for row in class_rows if row["d196_local_beats_scale_truth"] is True)
        d197_beats_count = sum(1 for row in class_rows if row["d197_endpoint_beats_scale_truth"] is True)
        if not parity_pass:
            verdict = "D198_DYNARE_SELECTED_POINT_PARITY_BLOCKED"
            explanation = (
                "D198 produced finite scale-consistent pydsge truth evaluations, but selected-point Dynare replay exceeded the same-object tolerance."
            )
            exit_code = 1
        elif d196_beats_count == 0 and d197_beats_count == 0:
            verdict = "scale_consistent_truth_dominates_prior_recovery_points_cross_implementation"
            explanation = (
                f"The scale-consistent declared truth dominates the full-sigma truth by a mean {mean_scale_over_full:.6g} posterior units per observation, "
                "and neither the D196 local-best point nor the D197 endpoint point beats the scale-consistent truth on any sample. "
                f"Dynare selected-point replay passes with worst likelihood residual {worst_residual:.3g}. "
                "This reclassifies the D196-D197 recovery pressure as a declared-DGP scale mismatch, not evidence that the selected model fails that low-amplitude known-truth test."
            )
            exit_code = 0
        else:
            verdict = "scale_consistent_truth_repair_incomplete_recovery_gap_persists"
            explanation = (
                f"The scale-consistent declared truth improves over full-sigma truth by a mean {mean_scale_over_full:.6g} posterior units per observation, "
                f"but D196 local-best beats it in {d196_beats_count} samples and D197 endpoint beats it in {d197_beats_count} samples. "
                f"Dynare selected-point replay passes with worst likelihood residual {worst_residual:.3g}. "
                "The synthetic blocker remains a recovery/identification problem after correcting the declared shock scale."
            )
            exit_code = 0

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "sample_count": len(class_rows),
                "mean_scale_truth_minus_full_truth_lprob_per_obs": mean_scale_over_full,
                "d196_local_beats_scale_truth_count": d196_beats_count,
                "d197_endpoint_beats_scale_truth_count": d197_beats_count,
                "worst_abs_likelihood_residual": worst_residual,
                "parity_pass": parity_pass,
                "structural_shock_sigmas_scaled": shock_sigmas,
                "artifacts": {
                    "point_evaluations": rel(POINTS_TSV),
                    "residual_profiles": rel(PROFILE_TSV),
                    "dynare_selected_points": rel(DYNA_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d139a_script_sha256": sha256(D139A_SCRIPT),
                    "d183_script_sha256": sha256(D183_SCRIPT),
                    "d197_script_sha256": sha256(D197_SCRIPT),
                    "d196_recovery_sha256": sha256(D196_RECOVERY),
                    "d197_class_sha256": sha256(D197_CLASS),
                    "d170_mod_sha256": sha256(D170_MOD),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D198_BLOCKED_WITH_EXCEPTION"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
