#!/usr/bin/env python3
"""D444 Appendix I-L node expansion pass 2.

This pass corrects the J table proxy, ranks K ridge functionals, ranks L
contract variants, and attempts bounded model-load/IRF feasibility tests for
the live output-adaptation nodes.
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
OUT = PKG / "local_outputs"
FIGDIR = PKG / "generated_figures"

D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D438_SCRIPT = BASE / "bgs_d438_appendix_j_official_table_mode_replay_2026_07_05/run/d438_appendix_j_official_table_mode_replay.py"
D438_REPLAY = BASE / "bgs_d438_appendix_j_official_table_mode_replay_2026_07_05/run/d438_appendix_j_vector_replay.tsv"
D439_REPAIR = BASE / "bgs_d439_appendix_j_official_interval_blocker_profile_2026_07_05/run/d439_appendix_j_repair_replay.tsv"
D439_RESULT = BASE / "bgs_d439_appendix_j_official_interval_blocker_profile_2026_07_05/run/d439_appendix_j_official_interval_blocker_profile_result.json"
D370_DRAWS = BASE / "bgs_d370_appendix_k_block_sampler_preflight_2026_07_03/local_outputs/appendix_k_d370_block_sampler_draws.npz"
D419_SUMMARY = BASE / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/run/d419_contract_followup_summary.tsv"
D419_CERT = BASE / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/run/d419_appendix_l_blocker_certificate.tsv"
D434_CANDIDATE = BASE / "bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05/local_outputs/appendix_i_sigqek_d434_candidate.json"
D415_CANDIDATE = BASE / "bgs_d415_appendix_l_boundary_plateau_classifier_2026_07_04/local_outputs/d415_appendix_l_candidate.json"

RESULT_JSON = RUN / "d444_pass2_result.json"
J_TABLE = RUN / "d444_appendix_j_corrected_table_proxy.tsv"
K_STABILITY = RUN / "d444_appendix_k_ridge_functional_stability.tsv"
L_CONTRACT = RUN / "d444_appendix_l_contract_variant_ranking.tsv"
IRF_SMOKE = RUN / "d444_irf_model_load_smoke.tsv"
NODE_STATUS = RUN / "d444_pass2_node_status.tsv"
MANIFEST = RUN / "d444_pass2_artifact_manifest.tsv"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"

IRF_VARIABLES = ["y", "c", "i", "Pi", "excessreturnkb", "lev"]
IRF_SHOCKS = {
    "I": ["e_qe_k", "e_qe_b", "e_cbl"],
    "J": ["e_qe_k", "e_qe_b", "e_r"],
    "K": ["e_qe_k", "e_qe_b", "e_cbl"],
    "L": ["e_qe_k", "e_qe_b", "e_cbl"],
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
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def load_candidate(path: Path) -> tuple[list[str], np.ndarray]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def corrected_j_table_proxy() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    replay = read_tsv(D438_REPLAY) if D438_REPLAY.exists() else []
    repair = read_tsv(D439_REPAIR) if D439_REPAIR.exists() else []
    result = json.loads(D439_RESULT.read_text(encoding="utf-8")) if D439_RESULT.exists() else {}
    endpoint_meta = {row.get("endpoint"): row for row in result.get("endpoint_results", [])}
    for row in replay:
        if row.get("vector_label") != "d438_all_printed_modes_without_mean_l":
            continue
        endpoint = row["endpoint"]
        meta = endpoint_meta.get(endpoint, {})
        rows.append(
            {
                "endpoint": endpoint,
                "object": "D438 printed-mode replay excluding labor mean",
                "loaded_rows": row.get("loaded_rows"),
                "lprob": row.get("lprob"),
                "gain_vs_d351": row.get("gain_vs_d351"),
                "gain_vs_d437": row.get("gain_vs_d437"),
                "all_finite": row.get("all_finite"),
                "post_interval_repair_lprob": meta.get("repair_lprob", ""),
                "post_interval_repair_gain": meta.get("repair_gain", ""),
                "post_repair_proposal_best_gain": meta.get("proposal_best_gain", ""),
                "post_repair_classification": meta.get("classification", ""),
                "endpoint_rank_signal": "stronger_covariance_frontier" if endpoint.endswith("2008q3") else "legitimate_table_label_endpoint_but_partial",
                "nonclaim": "corrected table-style proxy; not posterior table or exact Appendix J replication",
            }
        )
    for row in repair:
        rows.append(
            {
                "endpoint": row.get("endpoint"),
                "object": "D439 official-interval repair",
                "loaded_rows": row.get("loaded_rows"),
                "lprob": row.get("repair_lprob"),
                "gain_vs_d351": "",
                "gain_vs_d437": "",
                "all_finite": row.get("all_finite"),
                "post_interval_repair_lprob": row.get("repair_lprob"),
                "post_interval_repair_gain": row.get("repair_gain"),
                "post_repair_proposal_best_gain": endpoint_meta.get(row.get("endpoint"), {}).get("proposal_best_gain", ""),
                "post_repair_classification": endpoint_meta.get(row.get("endpoint"), {}).get("classification", ""),
                "endpoint_rank_signal": "stronger_covariance_frontier" if str(row.get("endpoint", "")).endswith("2008q3") else "legitimate_table_label_endpoint_but_partial",
                "nonclaim": "interval-repaired candidate proxy; not posterior table or exact Appendix J replication",
            }
        )
    return rows


def k_functional_stability() -> list[dict[str, Any]]:
    if not D370_DRAWS.exists():
        return [{"parameter": "", "status": "missing_d370_draws", "nonclaim": "no K functional screen"}]
    data = np.load(D370_DRAWS, allow_pickle=True)
    names = [str(x) for x in data["parameter_names"]]
    draws = np.asarray(data["draws"], dtype=float)
    flat = draws.reshape(-1, draws.shape[-1])
    chain_means = draws.mean(axis=1)
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(names):
        vals = flat[:, idx]
        mean = float(np.mean(vals))
        sd = float(np.std(vals, ddof=1))
        q05, q50, q95 = [float(np.quantile(vals, q)) for q in [0.05, 0.5, 0.95]]
        cm_range = float(np.max(chain_means[:, idx]) - np.min(chain_means[:, idx]))
        rel_chain_range = cm_range / max(abs(mean), sd, 1e-8)
        rel_interval_width = (q95 - q05) / max(abs(q50), sd, 1e-8)
        if rel_chain_range < 0.05 and rel_interval_width < 0.25:
            status = "stable_mechanics_functional"
        elif rel_chain_range < 0.15:
            status = "moderately_stable_mechanics_functional"
        else:
            status = "unstable_or_ridge_sensitive_functional"
        rows.append(
            {
                "parameter": name,
                "mean": mean,
                "sd": sd,
                "p5": q05,
                "p50": q50,
                "p95": q95,
                "chain_mean_range": cm_range,
                "relative_chain_range": rel_chain_range,
                "relative_interval_width": rel_interval_width,
                "status": status,
                "nonclaim": "D370 mechanics functional screen only; not posterior convergence or Table K replication",
            }
        )
    return rows


def l_contract_ranking() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in read_tsv(D419_SUMMARY) if D419_SUMMARY.exists() else []:
        try:
            center_lprob = float(row["center_lprob"])
        except Exception:
            center_lprob = math.nan
        try:
            max_gain = float(row["max_profile_gain"])
        except Exception:
            max_gain = math.nan
        try:
            pos_count = int(row["positive_profile_count"])
        except Exception:
            pos_count = 0
        if row.get("setup_status") != "pass":
            rank = "setup_no_go"
        elif math.isfinite(max_gain) and max_gain <= 9.480010140842447:
            rank = "geometry_repair_candidate"
        elif math.isfinite(center_lprob):
            rank = "finite_conjectural_surface"
        else:
            rank = "nonfinite_no_go"
        rows.append(
            {
                "variant": row.get("variant"),
                "source_role": row.get("source_role"),
                "bbp_factor": row.get("bbp_factor"),
                "theta_debt": row.get("theta_debt"),
                "gamma_debt": row.get("gamma_debt"),
                "setup_status": row.get("setup_status"),
                "center_lprob": row.get("center_lprob"),
                "max_profile_gain": row.get("max_profile_gain"),
                "positive_profile_count": row.get("positive_profile_count"),
                "rank_status": rank,
                "scientific_interpretation": (
                    "best finite conjectural approximation but monotone geometry persists"
                    if rank == "finite_conjectural_surface"
                    else "not a defensible exact Appendix L route"
                    if "no_go" in rank
                    else "potential repair candidate"
                ),
                "nonclaim": "contract-grid ranking only; not Table L.8 or Figure L.16-L.17 replication",
            }
        )
    return rows


def setup_seed_model(seed_name: str):
    d309 = load_module(D309_SCRIPT, f"d444_d309_{seed_name}")
    d309.RUN = RUN
    seed = next(seed for seed in d309.SEEDS if seed["seed"] == seed_name)
    mod, loaded = d309.setup_model(seed)
    return d309, mod, loaded


def candidate_for_seed(seed_name: str) -> tuple[list[str], np.ndarray]:
    if seed_name == "appendix_i_endogenous_qe_source_seed":
        return load_candidate(D434_CANDIDATE)
    if seed_name == "appendix_j_strict_1983q1_2008q2":
        # Deterministic printed-mode proxy is better than stale D438 candidate JSON.
        d438 = load_module(D438_SCRIPT, "d444_d438_q2")
        base_names, base_vec, _ = d438.load_candidate(d438.J_CANDIDATES[seed_name])
        return base_names, d438.vector_with_modes(base_names, base_vec, d438.selected_mode_names(base_names, "all_printed_modes_without_constants"))
    if seed_name == "appendix_j_strict_1983q1_2008q3":
        d438 = load_module(D438_SCRIPT, "d444_d438_q3")
        base_names, base_vec, _ = d438.load_candidate(d438.J_CANDIDATES[seed_name])
        return base_names, d438.vector_with_modes(base_names, base_vec, d438.selected_mode_names(base_names, "all_printed_modes_without_constants"))
    if seed_name == "appendix_k_extended_1983q1_2019q4":
        data = np.load(D370_DRAWS, allow_pickle=True)
        names = [str(x) for x in data["parameter_names"]]
        draws = np.asarray(data["draws"], dtype=float)
        # Median mechanics vector: not posterior truth, but a stable deterministic
        # representative for bounded IRF smoke.
        vec = np.median(draws.reshape(-1, draws.shape[-1]), axis=0)
        return names, vec
    raise KeyError(seed_name)


def irf_smoke_for_seed(seed_name: str, lane: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    started = time.time()
    try:
        d309, mod, _loaded = setup_seed_model(seed_name)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        cand_names, vec = candidate_for_seed(seed_name)
        if cand_names != prior_names:
            rows.append(
                {
                    "lane": lane,
                    "seed": seed_name,
                    "shock": "",
                    "status": "name_order_mismatch_no_irf",
                    "details": f"candidate names {len(cand_names)} vs prior names {len(prior_names)}",
                    "max_abs_irf": "",
                    "finite": "",
                    "seconds": round(time.time() - started, 3),
                    "nonclaim": "model-load smoke only",
                }
            )
            return rows
        comp = d309.evaluate_components(mod, vec)
        for shock in IRF_SHOCKS[lane]:
            try:
                if not comp["all_finite"]:
                    raise RuntimeError(f"candidate kernel not finite: {comp.get('error')}")
                irf = mod.irfs((shock, 0.01, 0), vec, T=16, linear=True)[0]
                arr = np.asarray(irf.to_numpy(), dtype=float)
                finite = bool(np.isfinite(arr).all())
                max_abs = float(np.nanmax(np.abs(arr))) if arr.size else math.nan
                array_path = RUN / f"d444_irf_smoke_{lane}_{seed_name}_{shock}.npz"
                np.savez_compressed(
                    array_path,
                    irf=arr,
                    columns=np.asarray([str(col) for col in getattr(irf, "columns", [])], dtype=object),
                    shock=np.asarray([shock], dtype=object),
                    seed=np.asarray([seed_name], dtype=object),
                )
                variable_preview = ",".join(str(v) for v in list(getattr(mod, "variables", []))[:8])
                rows.append(
                    {
                        "lane": lane,
                        "seed": seed_name,
                        "shock": shock,
                        "status": "candidate_irf_smoke_generated" if finite else "candidate_irf_nonfinite",
                        "details": f"lprob={comp['lprob']}; variables={variable_preview}; array={rel(array_path)}",
                        "max_abs_irf": max_abs,
                        "finite": finite,
                        "seconds": round(time.time() - started, 3),
                        "nonclaim": "deterministic small-shock IRF smoke only; not published figure replication or posterior band",
                    }
                )
            except Exception as exc:  # noqa: BLE001
                rows.append(
                    {
                        "lane": lane,
                        "seed": seed_name,
                        "shock": shock,
                        "status": "candidate_irf_smoke_blocked",
                        "details": f"{type(exc).__name__}: {exc}",
                        "max_abs_irf": "",
                        "finite": "",
                        "seconds": round(time.time() - started, 3),
                        "nonclaim": "model-load/vector-injection smoke only",
                    }
                )
    except Exception as exc:  # noqa: BLE001
        rows.append(
            {
                "lane": lane,
                "seed": seed_name,
                "shock": "",
                "status": "model_setup_blocked",
                "details": f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}",
                "max_abs_irf": "",
                "finite": "",
                "seconds": round(time.time() - started, 3),
                "nonclaim": "setup smoke only",
            }
        )
    return rows


def irf_smokes() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for seed_name, lane in [
        ("appendix_i_endogenous_qe_source_seed", "I"),
        ("appendix_j_strict_1983q1_2008q2", "J"),
        ("appendix_j_strict_1983q1_2008q3", "J"),
        ("appendix_k_extended_1983q1_2019q4", "K"),
    ]:
        rows.extend(irf_smoke_for_seed(seed_name, lane))
    # Appendix L uses a different D394/D419 setup path, so mark it for the next
    # dedicated pass instead of pretending the I/J/K loader applies.
    rows.append(
        {
            "lane": "L",
            "seed": "appendix_l_borrower_household",
            "shock": "",
            "status": "requires_dedicated_l_loader_next",
            "details": "D309 only covers I/J/K; L must reuse D419/D394 setup path in next pass",
            "max_abs_irf": "",
            "finite": "",
            "seconds": 0,
            "nonclaim": "no Appendix L figure claim",
        }
    )
    return rows


def node_status(j_rows: list[dict[str, Any]], k_rows: list[dict[str, Any]], l_rows: list[dict[str, Any]], smoke_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    j_q3 = [r for r in j_rows if str(r.get("endpoint", "")).endswith("2008q3") and r.get("object") == "D439 official-interval repair"]
    k_stable = sum(1 for r in k_rows if r.get("status") == "stable_mechanics_functional")
    k_unstable = sum(1 for r in k_rows if r.get("status") == "unstable_or_ridge_sensitive_functional")
    l_finite = sum(1 for r in l_rows if r.get("rank_status") == "finite_conjectural_surface")
    l_nogo = sum(1 for r in l_rows if "no_go" in str(r.get("rank_status")))
    generated = [r for r in smoke_rows if r.get("status") == "candidate_irf_smoke_generated"]
    blocked = [r for r in smoke_rows if "blocked" in str(r.get("status"))]
    return [
        {
            "node": "J1_endpoint_dual_table_comparison",
            "lane": "J",
            "status": "candidate_output_corrected",
            "evidence": rel(J_TABLE),
            "next_action": "keep 2008Q3 strongest but not settled; use D438/D439 table proxy not stale candidate JSON",
        },
        {
            "node": "K1_K2_ridge_aware_functionals",
            "lane": "K",
            "status": "candidate_output_ranked",
            "evidence": rel(K_STABILITY),
            "next_action": f"{k_stable} stable, {k_unstable} unstable/ridge-sensitive functionals; map stable functionals to Appendix K table language",
        },
        {
            "node": "L1_contract_grid_expansion",
            "lane": "L",
            "status": "candidate_output_ranked",
            "evidence": rel(L_CONTRACT),
            "next_action": f"{l_finite} finite conjectural surfaces and {l_nogo} no-go variants; expand dedicated L loader next",
        },
        {
            "node": "I3_J2_K3_irf_smoke",
            "lane": "I/J/K",
            "status": "candidate_output_or_blocker_mixed",
            "evidence": rel(IRF_SMOKE),
            "next_action": f"{len(generated)} deterministic IRF smokes generated; {len(blocked)} blocks require targeted repair",
        },
        {
            "node": "L3_borrower_counterfactual_template_adaptation",
            "lane": "L",
            "status": "still_live_after_pass2",
            "evidence": rel(IRF_SMOKE),
            "next_action": "write D444 pass3 using D419/D394 loader for Appendix L simulation smoke",
        },
    ]


def write_manifest(paths: list[Path]) -> None:
    rows = []
    for path in paths:
        rows.append(
            {
                "path": rel(path),
                "exists": path.exists(),
                "sha256": sha256(path) if path.exists() and path.is_file() else "",
                "size": path.stat().st_size if path.exists() and path.is_file() else "",
            }
        )
    write_tsv(MANIFEST, rows, ["path", "exists", "sha256", "size"])


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    FIGDIR.mkdir(parents=True, exist_ok=True)

    j_rows = corrected_j_table_proxy()
    k_rows = k_functional_stability()
    l_rows = l_contract_ranking()
    smoke_rows = irf_smokes()
    status_rows = node_status(j_rows, k_rows, l_rows, smoke_rows)

    write_tsv(
        J_TABLE,
        j_rows,
        [
            "endpoint",
            "object",
            "loaded_rows",
            "lprob",
            "gain_vs_d351",
            "gain_vs_d437",
            "all_finite",
            "post_interval_repair_lprob",
            "post_interval_repair_gain",
            "post_repair_proposal_best_gain",
            "post_repair_classification",
            "endpoint_rank_signal",
            "nonclaim",
        ],
    )
    write_tsv(
        K_STABILITY,
        k_rows,
        [
            "parameter",
            "mean",
            "sd",
            "p5",
            "p50",
            "p95",
            "chain_mean_range",
            "relative_chain_range",
            "relative_interval_width",
            "status",
            "nonclaim",
        ],
    )
    write_tsv(
        L_CONTRACT,
        l_rows,
        [
            "variant",
            "source_role",
            "bbp_factor",
            "theta_debt",
            "gamma_debt",
            "setup_status",
            "center_lprob",
            "max_profile_gain",
            "positive_profile_count",
            "rank_status",
            "scientific_interpretation",
            "nonclaim",
        ],
    )
    write_tsv(IRF_SMOKE, smoke_rows, ["lane", "seed", "shock", "status", "details", "max_abs_irf", "finite", "seconds", "nonclaim"])
    write_tsv(NODE_STATUS, status_rows, ["node", "lane", "status", "evidence", "next_action"])

    result = {
        "verdict": "D444_PASS2_NODE_EXPANSION_CONTINUED",
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "j_corrected_rows": len(j_rows),
        "k_functional_rows": len(k_rows),
        "l_contract_rows": len(l_rows),
        "irf_smoke_rows": len(smoke_rows),
        "irf_status_counts": {status: sum(1 for row in smoke_rows if row["status"] == status) for status in sorted({row["status"] for row in smoke_rows})},
        "node_status": status_rows,
        "next_required_nodes": [row for row in status_rows if "still_live" in row["status"] or "blocker" in row["status"] or "mixed" in row["status"]],
        "nonclaims": [
            "not_exact_appendix_i_l_replication",
            "not_posterior_convergence",
            "not_paper_error",
            "not_scientific_exhaustion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 2

- Corrected Appendix J table proxy to use D438 printed-mode and D439 interval-repair outputs.
- Ranked Appendix K D370 ridge/mechanics functionals by chain stability.
- Ranked Appendix L D419 contract-grid variants as finite conjectural surfaces or setup no-go variants.
- Ran bounded I/J/K deterministic IRF/model-load smokes; Appendix L requires a dedicated D419/D394 loader.
- Result JSON: `{rel(RESULT_JSON)}`.
"""
        )
    write_manifest(
        [
            Path(__file__),
            RESULT_JSON,
            J_TABLE,
            K_STABILITY,
            L_CONTRACT,
            IRF_SMOKE,
            NODE_STATUS,
            D309_SCRIPT,
            D438_SCRIPT,
            D438_REPLAY,
            D439_REPAIR,
            D439_RESULT,
            D370_DRAWS,
            D419_SUMMARY,
            D419_CERT,
            D434_CANDIDATE,
            D415_CANDIDATE,
        ]
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
