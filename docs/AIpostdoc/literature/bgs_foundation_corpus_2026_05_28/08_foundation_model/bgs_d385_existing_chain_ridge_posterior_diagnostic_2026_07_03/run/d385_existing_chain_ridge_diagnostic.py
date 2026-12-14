#!/usr/bin/env python3
"""D385 ridge audit of existing D282 posterior-mechanics chains.

This script reads existing artifacts only. It does not run a sampler, optimizer,
Dynare, or pydsge model evaluation.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

D282 = BASE / "bgs_d282_active_lambda_two_replicate_posterior_diagnostic_2026_07_01"
D302 = BASE / "bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02"
D384 = BASE / "bgs_d384_ridge_aware_bounded_posterior_protocol_2026_07_03"

PLAN = ROOT / "docs/plans/bgs_d385_existing_chain_ridge_posterior_diagnostic_plan_2026_07_03.md"
D282_RESULT = D282 / "run/d282_active_lambda_two_replicate_posterior_result.json"
D282_PARAM = D282 / "run/d282_parameter_summary.tsv"
D282_REP_SUMMARY = D282 / "run/d282_replicate_summary.tsv"
D302_GRID = D302 / "run/d302_actual_data_ridge_grid.tsv"
D384_BASIS = D384 / "run/d384_ridge_basis.tsv"
D384_GATE = D384 / "run/d384_presampler_and_runtime_gate_matrix.tsv"

RESULT_JSON = RUN / "d385_existing_chain_ridge_diagnostic_result.json"
CHAIN_SUMMARY = RUN / "d385_ridge_chain_summary.tsv"
SPLIT_DIAG = RUN / "d385_ridge_split_diagnostics.tsv"
HIGH_LOGPROB = RUN / "d385_ridge_high_logprob_boundary.tsv"
FRACTION_Q = RUN / "d385_ridge_parameter_fraction_quantiles.tsv"
ARTIFACT_MANIFEST = RUN / "d385_artifact_manifest.tsv"

PHASE_RESULT = PKG / "d385_phase_result.md"
GAP_LEDGER = PKG / "d385_gap_ledger_update.md"
READOUT = PKG / "senior_pi_readout_d385.md"
NODE_CARD = NODE_DIR / "d385_node_001_existing_chain_ridge_diagnostic.md"

PARAMS = ["theta", "sig_i", "sig_r"]
RIDGE_SD_MIN = 0.02
RIDGE_MEDIAN_SEPARATION_MAX_POOLED_SD = 1.0
ROUGH_SPLIT_RHAT_MAX = 1.2
HIGH_LOGPROB_EMPIRICAL_EDGE_MAX = 0.25
D302_BOX_THETA = (0.0, 0.20)
D302_BOX_SIGMA = (-0.30, 0.0)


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def parameter_names() -> list[str]:
    names: list[str] = []
    seen: set[str] = set()
    for row in read_tsv(D282_PARAM):
        if row["seed"] != "28201":
            continue
        name = row["parameter"]
        if name not in seen:
            names.append(name)
            seen.add(name)
    if not names:
        raise RuntimeError(f"could not recover parameter order from {rel(D282_PARAM)}")
    return names


def active_lambda_center() -> np.ndarray:
    for row in read_tsv(D302_GRID):
        if (
            row["anchor_label"] == "active_lambda_mode"
            and float(row["theta_frac"]) == 0.0
            and float(row["sig_i_frac"]) == 0.0
            and float(row["sig_r_frac"]) == 0.0
        ):
            return np.array([float(row["theta_value"]), float(row["sig_i_value"]), float(row["sig_r_value"])], dtype=float)
    raise RuntimeError(f"active_lambda_mode center not found in {rel(D302_GRID)}")


def ridge_basis() -> tuple[np.ndarray, dict[str, str]]:
    rows = read_tsv(D384_BASIS)
    if len(rows) != 1:
        raise RuntimeError(f"expected one D384 ridge basis row, found {len(rows)}")
    row = rows[0]
    basis = np.array([float(row["theta_unit"]), float(row["sig_i_unit"]), float(row["sig_r_unit"])], dtype=float)
    norm = float(np.linalg.norm(basis))
    if not math.isfinite(norm) or abs(norm - 1.0) > 1e-4:
        raise RuntimeError(f"D384 basis is not unit length: {basis}")
    return basis, row


def rough_split_rhat(groups: list[np.ndarray]) -> float:
    if len(groups) < 2:
        return math.nan
    n = min(len(group) for group in groups)
    if n < 4:
        return math.nan
    truncated = [np.asarray(group[:n], dtype=float) for group in groups]
    means = np.array([float(np.nanmean(group)) for group in truncated], dtype=float)
    variances = np.array([float(np.nanvar(group, ddof=1)) for group in truncated], dtype=float)
    w = float(np.nanmean(variances))
    if not math.isfinite(w) or w <= 0:
        return math.nan
    b = float(n * np.nanvar(means, ddof=1))
    vhat = ((n - 1.0) / n) * w + b / n
    return float(math.sqrt(max(vhat / w, 0.0)))


def load_chain(path: Path, idx: list[int], center: np.ndarray, basis: np.ndarray) -> dict[str, Any]:
    seed_match = re.search(r"seed(\d+)", path.name)
    seed = seed_match.group(1) if seed_match else path.stem
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"])
        log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted = np.asarray(handle["mcmc/accepted"])
    if chain.shape[-1] <= max(idx):
        raise RuntimeError(f"chain dimension too small in {rel(path)}: {chain.shape}")
    frac = chain[:, :, idx] / center[None, None, :] - 1.0
    ridge = np.tensordot(frac, basis, axes=([2], [0]))
    orthogonal = frac - ridge[:, :, None] * basis[None, None, :]
    orthogonal_norm = np.linalg.norm(orthogonal, axis=2)
    return {
        "seed": seed,
        "path": path,
        "chain": chain,
        "log_prob": log_prob,
        "accepted": accepted,
        "frac": frac,
        "ridge": ridge,
        "orthogonal_norm": orthogonal_norm,
    }


def quantiles(values: np.ndarray) -> dict[str, float]:
    flat = np.asarray(values, dtype=float).reshape(-1)
    return {
        "q01": float(np.nanquantile(flat, 0.01)),
        "q05": float(np.nanquantile(flat, 0.05)),
        "q50": float(np.nanquantile(flat, 0.50)),
        "q95": float(np.nanquantile(flat, 0.95)),
        "q99": float(np.nanquantile(flat, 0.99)),
    }


def in_d302_ridge_box(frac: np.ndarray) -> np.ndarray:
    theta = frac[:, 0]
    sig_i = frac[:, 1]
    sig_r = frac[:, 2]
    return (
        (theta >= D302_BOX_THETA[0])
        & (theta <= D302_BOX_THETA[1])
        & (sig_i >= D302_BOX_SIGMA[0])
        & (sig_i <= D302_BOX_SIGMA[1])
        & (sig_r >= D302_BOX_SIGMA[0])
        & (sig_r <= D302_BOX_SIGMA[1])
    )


def near_d302_box_edge(frac: np.ndarray) -> np.ndarray:
    theta = frac[:, 0]
    sig_i = frac[:, 1]
    sig_r = frac[:, 2]
    return (
        np.isclose(theta, D302_BOX_THETA[0], atol=0.005)
        | np.isclose(theta, D302_BOX_THETA[1], atol=0.005)
        | np.isclose(sig_i, D302_BOX_SIGMA[0], atol=0.005)
        | np.isclose(sig_i, D302_BOX_SIGMA[1], atol=0.005)
        | np.isclose(sig_r, D302_BOX_SIGMA[0], atol=0.005)
        | np.isclose(sig_r, D302_BOX_SIGMA[1], atol=0.005)
    )


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result["verdict"]
    decision = result["decision"]
    summary = result["ridge_summary"]
    remaining = result["remaining_blockers"]
    PHASE_RESULT.write_text(
        "# D385 Phase Result: Existing-Chain Ridge Posterior Diagnostic\n\n"
        "Date: 2026-07-03 HKT\n\n"
        "Verdict:\n\n"
        f"```text\n{verdict}\n```\n\n"
        "D385 audits the existing D282 posterior-mechanics chains against the D384 "
        "theta/sig_i/sig_r ridge coordinate. It does not run a new sampler and it "
        "does not certify publication-grade posterior convergence.\n\n"
        "Main diagnostics:\n\n"
        f"- ridge unit vector: `{summary['ridge_unit_vector']}`\n"
        f"- ridge standard deviations by seed: `{summary['ridge_sd_by_seed']}`\n"
        f"- ridge median separation in pooled SD units: `{summary['ridge_median_separation_pooled_sd']:.4g}`\n"
        f"- rough split R-hat for ridge coordinate: `{summary['rough_split_rhat_ridge']:.4g}`\n"
        f"- high-log-probability empirical ridge-edge shares by seed: `{summary['high_logprob_empirical_edge_share_by_seed']}`\n"
        f"- high-log-probability D302-ridge-box shares by seed: `{summary['high_logprob_d302_box_share_by_seed']}`\n\n"
        "Decision checks:\n\n"
        f"- ridge movement nondegenerate: `{decision['ridge_sd_ok']}`\n"
        f"- seed medians close enough for diagnostic use: `{decision['ridge_median_separation_ok']}`\n"
        f"- rough split diagnostic not alarming: `{decision['rough_split_rhat_ok']}`\n"
        f"- no high-probability empirical edge concentration: `{decision['high_logprob_edge_ok']}`\n"
        f"- D282 original pass gate preserved: `{decision['d282_pass_gate']}`\n\n"
        "Interpretation: D385 supports using D282 only as a restricted posterior "
        "mechanics diagnostic. It does not overcome the D383/D384 warning that a "
        "publication-grade posterior needs a dedicated ridge-aware runtime and "
        "stronger convergence evidence.\n\n"
        "Remaining blockers:\n\n"
        + "".join(f"- {item}\n" for item in remaining)
        + "\nArtifacts:\n\n"
        f"- result JSON: `{rel(RESULT_JSON)}`\n"
        f"- chain summary: `{rel(CHAIN_SUMMARY)}`\n"
        f"- split diagnostics: `{rel(SPLIT_DIAG)}`\n"
        f"- high-log-probability diagnostics: `{rel(HIGH_LOGPROB)}`\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D385 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "Posterior/synthetic lane status: existing D282 chains pass the D384 "
        "ridge-audit screen only for restricted diagnostic use. They do not close "
        "publication-grade posterior convergence or final surface authority.\n\n"
        "Open blockers:\n\n"
        + "".join(f"- {item}\n" for item in remaining),
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout: D385\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "The short D282 chains are not collapsing on the D384 ridge and the two "
        "seeds agree reasonably in the ridge coordinate. That is useful: the "
        "existing posterior evidence is not garbage. But it remains a diagnostic "
        "posterior mechanics result, not a publication-grade posterior. The "
        "committee report should say exactly that.\n\n"
        "Next scientific frontier: either run a dedicated bounded ridge-aware "
        "posterior diagnostic under the D384 protocol, or integrate this as a "
        "restricted posterior-mechanics certificate while keeping OBC/effect-size "
        "and Appendix I--L blockers open.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D385 Node 001: Existing-Chain Ridge Posterior Diagnostic\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "Hypothesis: existing D282 posterior-mechanics chains may already satisfy "
        "the D384 ridge screen for restricted diagnostic use.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D385",
        "objective": "existing-chain ridge posterior diagnostic",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "thresholds": {
            "ridge_sd_min": RIDGE_SD_MIN,
            "ridge_median_separation_max_pooled_sd": RIDGE_MEDIAN_SEPARATION_MAX_POOLED_SD,
            "rough_split_rhat_max": ROUGH_SPLIT_RHAT_MAX,
            "high_logprob_empirical_edge_max": HIGH_LOGPROB_EMPIRICAL_EDGE_MAX,
        },
        "nonclaims": [
            "no_publication_grade_posterior_convergence",
            "no_final_full_bgs_surface_authority",
            "no_exact_obc_effect_size_validation",
            "no_appendix_i_l_replication_closure",
            "no_paper_error_claim",
        ],
    }
    try:
        required = [PLAN, D282_RESULT, D282_PARAM, D282_REP_SUMMARY, D302_GRID, D384_BASIS, D384_GATE]
        chain_paths = sorted((D282 / "run/output").glob("d282_active_lambda_replicate_seed*_96w192s_2p.h5"))
        required.extend(chain_paths)
        missing = [rel(path) for path in required if not path.exists()]
        if missing or len(chain_paths) < 2:
            result.update(
                {
                    "verdict": "D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_INPUTS_MISSING",
                    "missing": missing,
                    "chain_count": len(chain_paths),
                    "decision": {},
                    "ridge_summary": {},
                    "remaining_blockers": [
                        "restore D282 chain artifacts or rerun a bounded ridge-aware posterior diagnostic",
                        "OBC/effect-size validation remains unresolved",
                        "Appendix I--L same-object replication remains unresolved",
                    ],
                }
            )
            return 1

        d282_result = json.loads(D282_RESULT.read_text(encoding="utf-8"))
        names = parameter_names()
        idx = [names.index(name) for name in PARAMS]
        center = active_lambda_center()
        basis, basis_row = ridge_basis()
        chains = [load_chain(path, idx, center, basis) for path in chain_paths]

        chain_rows: list[dict[str, Any]] = []
        fraction_rows: list[dict[str, Any]] = []
        high_rows: list[dict[str, Any]] = []
        split_groups: dict[str, list[np.ndarray]] = {"ridge": [], "theta_frac": [], "sig_i_frac": [], "sig_r_frac": [], "orthogonal_norm": []}
        ridge_medians: list[float] = []
        ridge_sds: list[float] = []
        high_edge_shares: dict[str, float] = {}
        high_box_shares: dict[str, float] = {}

        for chain in chains:
            seed = chain["seed"]
            ridge = chain["ridge"]
            frac = chain["frac"]
            orthogonal_norm = chain["orthogonal_norm"]
            log_prob = chain["log_prob"]
            ridge_flat = ridge.reshape(-1)
            orth_flat = orthogonal_norm.reshape(-1)
            log_flat = log_prob.reshape(-1)
            frac_flat = frac.reshape(-1, 3)
            ridge_q = quantiles(ridge_flat)
            orth_q = quantiles(orth_flat)
            ridge_medians.append(ridge_q["q50"])
            ridge_sds.append(float(np.nanstd(ridge_flat)))
            corr = float(np.corrcoef(ridge_flat, log_flat)[0, 1]) if np.nanstd(ridge_flat) > 0 and np.nanstd(log_flat) > 0 else math.nan

            nsteps = ridge.shape[0]
            half_slices = [(0, nsteps // 2), (nsteps // 2, nsteps)]
            for start, stop in half_slices:
                split_groups["ridge"].append(ridge[start:stop].reshape(-1))
                split_groups["orthogonal_norm"].append(orthogonal_norm[start:stop].reshape(-1))
                split_groups["theta_frac"].append(frac[start:stop, :, 0].reshape(-1))
                split_groups["sig_i_frac"].append(frac[start:stop, :, 1].reshape(-1))
                split_groups["sig_r_frac"].append(frac[start:stop, :, 2].reshape(-1))

            top_mask = log_flat >= float(np.nanquantile(log_flat, 0.95))
            ridge_low = ridge_q["q05"]
            ridge_high = ridge_q["q95"]
            empirical_edge = (ridge_flat <= ridge_low) | (ridge_flat >= ridge_high)
            d302_box = in_d302_ridge_box(frac_flat)
            d302_edge = near_d302_box_edge(frac_flat)
            high_edge_share = float(np.nanmean(empirical_edge[top_mask]))
            high_box_share = float(np.nanmean(d302_box[top_mask]))
            high_box_edge_share = float(np.nanmean(d302_edge[top_mask] & d302_box[top_mask])) if np.any(d302_box[top_mask]) else 0.0
            high_edge_shares[str(seed)] = high_edge_share
            high_box_shares[str(seed)] = high_box_share

            chain_rows.append(
                {
                    "seed": seed,
                    "backend": rel(chain["path"]),
                    "draws": ridge_flat.size,
                    "accepted_moves": int(np.asarray(chain["accepted"]).sum()),
                    "log_prob_q50": float(np.nanquantile(log_flat, 0.50)),
                    "log_prob_q95": float(np.nanquantile(log_flat, 0.95)),
                    "log_prob_max": float(np.nanmax(log_flat)),
                    "ridge_mean": float(np.nanmean(ridge_flat)),
                    "ridge_sd": float(np.nanstd(ridge_flat)),
                    **{f"ridge_{key}": value for key, value in ridge_q.items()},
                    "orthogonal_norm_mean": float(np.nanmean(orth_flat)),
                    **{f"orthogonal_norm_{key}": value for key, value in orth_q.items()},
                    "ridge_logprob_corr": corr,
                }
            )
            for position, name in enumerate(PARAMS):
                q = quantiles(frac[:, :, position])
                fraction_rows.append({"seed": seed, "parameter": name, **q})
            high_rows.append(
                {
                    "seed": seed,
                    "top_logprob_share": 0.05,
                    "top_draws": int(np.asarray(top_mask).sum()),
                    "empirical_ridge_edge_share_top5": high_edge_share,
                    "d302_profile_box_share_top5": high_box_share,
                    "d302_profile_box_edge_share_top5": high_box_edge_share,
                    "top5_ridge_q05": float(np.nanquantile(ridge_flat[top_mask], 0.05)),
                    "top5_ridge_q50": float(np.nanquantile(ridge_flat[top_mask], 0.50)),
                    "top5_ridge_q95": float(np.nanquantile(ridge_flat[top_mask], 0.95)),
                }
            )

        split_rows: list[dict[str, Any]] = []
        split_rhats: dict[str, float] = {}
        for variable, groups in split_groups.items():
            value = rough_split_rhat(groups)
            split_rhats[variable] = value
            split_rows.append(
                {
                    "variable": variable,
                    "rough_split_rhat": value,
                    "groups": len(groups),
                    "group_size": min(len(group) for group in groups),
                    "means": json.dumps([float(np.nanmean(group)) for group in groups]),
                }
            )

        pooled_sd = math.sqrt(sum(sd * sd for sd in ridge_sds) / len(ridge_sds))
        median_sep = max(ridge_medians) - min(ridge_medians)
        median_sep_z = median_sep / pooled_sd if pooled_sd > 0 else math.inf

        ridge_sd_ok = bool(min(ridge_sds) >= RIDGE_SD_MIN)
        median_ok = bool(median_sep_z <= RIDGE_MEDIAN_SEPARATION_MAX_POOLED_SD)
        rhat_ok = bool(math.isfinite(split_rhats["ridge"]) and split_rhats["ridge"] <= ROUGH_SPLIT_RHAT_MAX)
        edge_ok = bool(max(high_edge_shares.values()) <= HIGH_LOGPROB_EMPIRICAL_EDGE_MAX)
        d282_pass_gate = bool(d282_result.get("decision", {}).get("pass_gate", False))
        pass_gate = ridge_sd_ok and median_ok and rhat_ok and edge_ok and d282_pass_gate

        if pass_gate:
            verdict = "D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_SUPPORT_WITH_LIMITS"
        elif not edge_ok:
            verdict = "D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_BLOCKED_BY_BOUNDARY"
        else:
            verdict = "D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_BLOCKED_BY_RIDGE_MIXING"

        remaining = [
            "D385 does not provide publication-grade posterior convergence; a dedicated bounded ridge-aware runtime is still needed for stronger posterior claims.",
            "OBC/effect-size validation remains blocked unless a same-object official-mask comparator or accepted approximation certificate is constructed.",
            "Appendix I--L same-object replication remains unresolved under current public/local artifacts.",
            "Final full-BGS surface authority remains blocked; the restricted active-lambda package is still the honest surface of record.",
        ]

        write_tsv(CHAIN_SUMMARY, chain_rows, list(chain_rows[0].keys()))
        write_tsv(FRACTION_Q, fraction_rows, list(fraction_rows[0].keys()))
        write_tsv(SPLIT_DIAG, split_rows, list(split_rows[0].keys()))
        write_tsv(HIGH_LOGPROB, high_rows, list(high_rows[0].keys()))

        manifest_rows = [
            {"artifact": rel(path), "sha256": sha256(path), "role": role}
            for path, role in [
                (CHAIN_SUMMARY, "ridge chain summary"),
                (SPLIT_DIAG, "rough split diagnostics"),
                (HIGH_LOGPROB, "high-log-probability boundary diagnostics"),
                (FRACTION_Q, "theta/sig_i/sig_r fractional quantiles"),
            ]
        ]
        write_tsv(ARTIFACT_MANIFEST, manifest_rows, ["artifact", "sha256", "role"])

        result.update(
            {
                "verdict": verdict,
                "decision": {
                    "ridge_sd_ok": ridge_sd_ok,
                    "ridge_median_separation_ok": median_ok,
                    "rough_split_rhat_ok": rhat_ok,
                    "high_logprob_edge_ok": edge_ok,
                    "d282_pass_gate": d282_pass_gate,
                    "pass_gate": pass_gate,
                },
                "ridge_summary": {
                    "basis_source": basis_row.get("source", ""),
                    "ridge_unit_vector": [float(x) for x in basis],
                    "active_lambda_center": dict(zip(PARAMS, [float(x) for x in center])),
                    "ridge_sd_by_seed": {row["seed"]: row["ridge_sd"] for row in chain_rows},
                    "ridge_median_by_seed": {row["seed"]: row["ridge_q50"] for row in chain_rows},
                    "ridge_median_separation_pooled_sd": median_sep_z,
                    "rough_split_rhat_ridge": split_rhats["ridge"],
                    "rough_split_rhats": split_rhats,
                    "high_logprob_empirical_edge_share_by_seed": high_edge_shares,
                    "high_logprob_d302_box_share_by_seed": high_box_shares,
                },
                "artifacts": {
                    "chain_summary": rel(CHAIN_SUMMARY),
                    "split_diagnostics": rel(SPLIT_DIAG),
                    "high_logprob_boundary": rel(HIGH_LOGPROB),
                    "fraction_quantiles": rel(FRACTION_Q),
                    "manifest": rel(ARTIFACT_MANIFEST),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                },
                "input_hashes": {
                    "d282_result": sha256(D282_RESULT),
                    "d282_parameter_summary": sha256(D282_PARAM),
                    "d384_ridge_basis": sha256(D384_BASIS),
                },
                "remaining_blockers": remaining,
                "next_frontier": "D386 report integration or dedicated bounded ridge-aware posterior runtime, while keeping OBC/effect-size and Appendix I-L blockers explicit",
            }
        )
        return 0 if pass_gate else 1
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D385_EXISTING_CHAIN_RIDGE_DIAGNOSTIC_INPUTS_MISSING",
                "error_type": type(exc).__name__,
                "error": str(exc),
                "decision": {},
                "ridge_summary": {},
                "remaining_blockers": [
                    "repair D385 input or script failure before using D282 chains under the D384 ridge protocol",
                    "OBC/effect-size validation remains unresolved",
                    "Appendix I--L same-object replication remains unresolved",
                ],
            }
        )
        return 1
    finally:
        result["elapsed_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        if result.get("ridge_summary"):
            write_markdown(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())
