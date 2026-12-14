#!/usr/bin/env python3
"""D192 corrected synthetic DGP regeneration and first recovery preflight."""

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

D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D191 = BASE / "bgs_d191_synthetic_dgp_shock_sigma_mapping_repair_2026_06_29"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D191_RESULT = D191 / "run/d191_synthetic_dgp_shock_sigma_mapping_repair_result.json"
PROBE = RUN / "d192_corrected_simulate_probe.py"

RESULT_JSON = RUN / "d192_corrected_synthetic_dgp_regeneration_result.json"
ATTEMPTS_TSV = RUN / "d192_corrected_generation_attempts.tsv"
MAPPING_TSV = RUN / "d192_corrected_mapping.tsv"
RECOVERY_TSV = RUN / "d192_corrected_recovery_summary.tsv"
POINTS_TSV = RUN / "d192_corrected_recovery_points.tsv"
PHASE_RESULT = PKG / "d192_phase_result.md"
READOUT = PKG / "senior_pi_readout_d192.md"
GAP_LEDGER = PKG / "d192_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d192_node_001_corrected_synthetic_dgp_regeneration.md"

SCALES = [0.15, 0.2, 0.25, 0.5, 1.0]
SEEDS = [19201, 19202, 19203]
NOBS = 186
PROFILE_PARAMS = ["sig_z", "sig_i", "sig_r", "phi_pi"]
SEARCH_STEPS = [0.02, 0.01]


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
        writer = csv.DictWriter(
            handle, delimiter="\t", fieldnames=fields, extrasaction="ignore"
        )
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
        cwd=str(ROOT),
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def run_logged(cmd: list[str], label: str, timeout_seconds: int) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            check=False,
        )
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


def perturb(raw: np.ndarray, names: list[str], param: str, frac: float) -> np.ndarray:
    out = raw.copy()
    idx = names.index(param)
    base = float(raw[idx])
    out[idx] = base + frac * base
    if param.startswith("sig"):
        out[idx] = max(out[idx], 1e-8)
    if param == "phi_pi":
        out[idx] = min(max(out[idx], 1.0), 3.0)
    return out


def small_coordinate_search(d183: Any, mod: Any, names: list[str], raw_true: np.ndarray) -> dict[str, Any]:
    true_eval = d183.evaluate(mod, raw_true)
    current = raw_true.copy()
    current_eval = dict(true_eval)
    accepted = 0
    evaluations = 0
    for step in SEARCH_STEPS:
        improved = False
        for param in PROFILE_PARAMS:
            if param not in names:
                continue
            for sign in [-1.0, 1.0]:
                cand = perturb(current, names, param, sign * step)
                ev = d183.evaluate(mod, cand)
                evaluations += 1
                if ev["finite"] and ev["lprob"] > current_eval["lprob"] + 1e-8:
                    current = cand
                    current_eval = ev
                    accepted += 1
                    improved = True
        if not improved:
            break
    displacement = {}
    for param in PROFILE_PARAMS:
        if param in names:
            idx = names.index(param)
            displacement[param] = {
                "true_value": float(raw_true[idx]),
                "best_value": float(current[idx]),
                "relative_change": float((current[idx] - raw_true[idx]) / raw_true[idx])
                if abs(raw_true[idx]) > 1e-12
                else math.nan,
            }
    return {
        "true_eval": true_eval,
        "best_eval": current_eval,
        "accepted_move_count": accepted,
        "evaluations": evaluations,
        "displacement": displacement,
    }


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D192 Corrected Synthetic DGP Regeneration Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D192 is a bounded corrected-DGP diagnostic. It does not close publication-grade synthetic recovery, posterior validity, committee submission readiness, final BGS truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D192\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"{explanation}\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D192 Gap Ledger Update\n\n"
        f"Independent synthetic-data blocker status: still open.\n\nD192 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D192 Node 001: Corrected Synthetic DGP Regeneration\n\n"
        "Hypothesis: correcting the D182 shock-sigma mapping changes the known-truth recovery diagnosis.\n\n"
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
        "phase": "D192",
        "objective": "corrected synthetic DGP generation and first recovery preflight",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_validity",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_claim",
        ],
        "evidence_contract": {
            "question": "Does corrected shock-sigma generation still show the same recovery failure?",
            "baseline_or_comparator": "D191 mapping bug and D183 nominal recovery protocol",
            "primary_diagnostic": "corrected generation plus small fixed-R local recovery search",
            "promotion_criterion": "diagnostic classification only",
        },
    }
    attempts: list[dict[str, Any]] = []
    mapping_rows: list[dict[str, Any]] = []
    recovery_rows: list[dict[str, Any]] = []
    point_rows: list[dict[str, Any]] = []
    try:
        missing = [path for path in [D183_SCRIPT, D191_RESULT, PROBE] if not path.exists()]
        if missing:
            result["verdict"] = "D192_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        accepted_samples: list[dict[str, Any]] = []
        for scale in SCALES:
            accepted_this_scale = []
            for seed in SEEDS:
                label = f"d192_seed{seed}_n{NOBS}_scale{scale:g}".replace(".", "p")
                out_npz = LOCAL / f"{label}_corrected_arrays.npz"
                out_json = LOCAL / f"{label}_corrected_result.json"
                rc, seconds = run_logged(
                    [sys.executable, str(PROBE), str(seed), str(NOBS), str(scale), str(out_npz), str(out_json)],
                    f"{label}_corrected_probe",
                    240,
                )
                probe = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else {
                    "status": "REJECT_NO_JSON",
                    "finite": False,
                    "flag_any": "UNKNOWN",
                    "error": f"returncode={rc}",
                }
                row = {
                    "seed": seed,
                    "nobs": NOBS,
                    "scale": scale,
                    "status": probe.get("status", "UNKNOWN"),
                    "finite": probe.get("finite", False),
                    "flag_any": probe.get("flag_any", "UNKNOWN"),
                    "returncode": rc,
                    "seconds": round(seconds, 3),
                    "max_abs_resid": probe.get("max_abs_resid", math.nan),
                    "max_abs_obs": probe.get("max_abs_obs", math.nan),
                    "error_type": probe.get("error_type", ""),
                    "error": probe.get("error", ""),
                    "npz_path": rel(out_npz),
                    "json_path": rel(out_json),
                }
                attempts.append(row)
                if probe.get("mapping_rows") and not mapping_rows:
                    for mrow in probe["mapping_rows"]:
                        mapping_rows.append(mrow)
                if row["status"] == "ACCEPT_FINITE_NONZERO" and rc == 0:
                    accepted_this_scale.append(row)
            if len(accepted_this_scale) >= 2:
                accepted_samples = accepted_this_scale
                break

        write_tsv(
            ATTEMPTS_TSV,
            attempts,
            ["seed", "nobs", "scale", "status", "finite", "flag_any", "returncode", "seconds", "max_abs_resid", "max_abs_obs", "error_type", "error", "npz_path", "json_path"],
        )
        write_tsv(MAPPING_TSV, mapping_rows, ["shock", "sigma_parameter", "sigma_value"])

        if not accepted_samples:
            result["verdict"] = "corrected_generation_blocked_all_tested_scales"
            result["verdict_explanation"] = "No tested corrected-DGP scale produced at least two finite no-flag samples."
            return 1

        d183 = load_module(D183_SCRIPT, "d192_d183_bridge")
        d139a = d183.load_module(d183.D139A_SCRIPT, "d192_d139a_bridge")
        for sample in accepted_samples:
            npz_path = ROOT / sample["npz_path"]
            mod, _loaded, prior_names, raw_true = d183.setup_model_for_sample(d139a, npz_path)
            search = small_coordinate_search(d183, mod, prior_names, raw_true)
            true_eval = search["true_eval"]
            best_eval = search["best_eval"]
            gap = best_eval["lprob"] - true_eval["lprob"]
            row = {
                "seed": int(sample["seed"]),
                "nobs": int(sample["nobs"]),
                "scale": float(sample["scale"]),
                "npz_path": sample["npz_path"],
                "evaluations": search["evaluations"],
                "accepted_move_count": search["accepted_move_count"],
                "true_lprior": true_eval["lprior"],
                "true_llike": true_eval["llike"],
                "true_lprob": true_eval["lprob"],
                "best_lprior": best_eval["lprior"],
                "best_llike": best_eval["llike"],
                "best_lprob": best_eval["lprob"],
                "best_minus_true_lprob": gap,
                "best_minus_true_lprob_per_obs": gap / int(sample["nobs"]),
                "displacement_json": json.dumps(search["displacement"], sort_keys=True),
            }
            recovery_rows.append(row)
            point_rows.append({"seed": sample["seed"], "point": "true", **true_eval})
            point_rows.append({"seed": sample["seed"], "point": "local_best", **best_eval})
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass
        write_tsv(
            RECOVERY_TSV,
            recovery_rows,
            [
                "seed",
                "nobs",
                "scale",
                "npz_path",
                "evaluations",
                "accepted_move_count",
                "true_lprior",
                "true_llike",
                "true_lprob",
                "best_lprior",
                "best_llike",
                "best_lprob",
                "best_minus_true_lprob",
                "best_minus_true_lprob_per_obs",
                "displacement_json",
            ],
        )
        write_tsv(POINTS_TSV, point_rows, ["seed", "point", "lprior", "llike", "lprob", "finite", "error"])
        max_gap = max(float(row["best_minus_true_lprob_per_obs"]) for row in recovery_rows)
        if max_gap < 0.02:
            verdict = "corrected_dgp_recovery_preflight_promising"
            explanation = (
                "The corrected generator produced finite no-flag paths and the small recovery search found only small per-observation gains over the declared truth. "
                "This suggests the D183-D190 recovery crisis was largely caused by the D182 shock-sigma mapping bug, though publication-grade recovery remains open."
            )
        else:
            verdict = "corrected_dgp_recovery_gap_persists"
            explanation = (
                "The corrected generator produced finite no-flag paths, but even the small recovery search still found material gains away from the declared truth. "
                "The synthetic blocker remains open under a corrected DGP."
            )
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "accepted_scale": float(accepted_samples[0]["scale"]),
                "accepted_sample_count": len(accepted_samples),
                "recovery_rows": recovery_rows,
                "artifacts": {
                    "attempts": rel(ATTEMPTS_TSV),
                    "mapping": rel(MAPPING_TSV),
                    "recovery_summary": rel(RECOVERY_TSV),
                    "recovery_points": rel(POINTS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "probe_sha256": sha256(PROBE),
                    "d183_script_sha256": sha256(D183_SCRIPT),
                    "d191_result_sha256": sha256(D191_RESULT),
                },
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D192_BLOCKED_WITH_EXCEPTION"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
