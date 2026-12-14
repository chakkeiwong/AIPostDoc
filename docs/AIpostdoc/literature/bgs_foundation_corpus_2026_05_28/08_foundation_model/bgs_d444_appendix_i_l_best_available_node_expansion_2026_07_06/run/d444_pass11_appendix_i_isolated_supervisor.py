#!/usr/bin/env python3
"""Isolated supervisor for D444 pass 11 Appendix I routes.

The first corrected monolithic pass-11 run exposed a process crash in pydsge
simulation.  This supervisor keeps the same scientific contract but runs each
candidate/mask/mode in a subprocess so a segfault becomes an evidence row
instead of stopping the whole Appendix I node.
"""

from __future__ import annotations

import csv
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

import numpy as np


THIS = Path(__file__).resolve()
BASE_SCRIPT = THIS.with_name("d444_pass11_appendix_i_counterfactual_decomposition_probe.py")


def load_base():
    spec = importlib.util.spec_from_file_location("d444_pass11_base", BASE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load base pass11 module from {BASE_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d444_pass11_base"] = module
    spec.loader.exec_module(module)
    return module


p11 = load_base()

RUN = p11.RUN
WORKER_DIR = RUN / "d444_pass11_workers"
COUNTERFACTUAL_STATUS_TSV = p11.COUNTERFACTUAL_STATUS_TSV
COUNTERFACTUAL_EFFECTS_TSV = p11.COUNTERFACTUAL_EFFECTS_TSV
DECOMPOSITION_STATUS_TSV = p11.DECOMPOSITION_STATUS_TSV
DECOMPOSITION_EFFECTS_TSV = p11.DECOMPOSITION_EFFECTS_TSV
NODE_STATUS_TSV = p11.NODE_STATUS_TSV
RESULT_JSON = p11.RESULT_JSON
MANIFEST_TSV = p11.MANIFEST_TSV
NODE_CARD = p11.NODE_CARD
HEARTBEAT = p11.HEARTBEAT

MASK_IDS = [
    "baseline",
    "qe_shocks_only",
    "figure_i9_literal_no_qe_shocks_and_rules",
    "broad_no_qe_plus_cbl_sensitivity",
]
MODES = ["nonlinear", "linear_proxy"]


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=p11.json_default) + "\n", encoding="utf-8")


def worker_json(kind: str, candidate: str, target: str, mode: str) -> Path:
    safe = f"{kind}_{candidate}_{target}_{mode}".replace("/", "_")
    return WORKER_DIR / f"{safe}.json"


def setup_model(module_suffix: str):
    d309 = p11.load_module(p11.D309_SCRIPT, f"d444_p11_iso_d309_{module_suffix}")
    d309.RUN = RUN
    mod, loaded = d309.setup_model(p11.seed_for(d309))
    p11.disable_pool(mod)
    names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    return d309, mod, loaded, names


def candidate_by_name(names: list[str], candidate: str) -> dict[str, Any]:
    for row in p11.candidate_vectors(names):
        if row["candidate"] == candidate:
            return row
    raise KeyError(candidate)


def sim_worker(candidate: str, mask_id: str, mode: str) -> int:
    started = time.time()
    output = worker_json("sim", candidate, mask_id, mode)
    try:
        d309, mod, _loaded, names = setup_model(f"sim_{candidate}_{mask_id}_{mode}")
        cand = candidate_by_name(names, candidate)
        vec = np.asarray(cand["vector"], dtype=float)
        comp = d309.evaluate_components(mod, vec)
        spec = next(item for item in p11.counterfactual_specs(names, vec) if item["mask_id"] == mask_id)
        extract_started = time.time()
        epsd = mod.extract(sample=vec, nsamples=1, seed=44411, verbose=False, debug=True, accept_failure=True)
        p11.disable_pool(mod)
        resid = epsd.get("resid") if isinstance(epsd, dict) else None
        resid_shape = "x".join(str(x) for x in np.asarray(resid).shape) if resid is not None else ""
        sim_started = time.time()
        sim_pars = np.asarray(spec["pars"], dtype=float).reshape(1, -1)
        missing_mask_shocks: list[str] = []
        if spec["shocks_to_zero"]:
            mask, missing_mask_shocks = p11.make_mask(mod, spec["shocks_to_zero"])
            sim, _lk, flags = mod.simulate(
                source=epsd,
                mask=mask,
                pars=sim_pars,
                verbose=False,
                debug=True,
                linear=(mode == "linear_proxy"),
            )
        else:
            sim, _lk, flags = mod.simulate(
                source=epsd,
                pars=sim_pars,
                verbose=False,
                debug=True,
                linear=(mode == "linear_proxy"),
            )
        arr = np.asarray(sim, dtype=float)
        flags_arr = np.asarray(flags)
        finite = bool(np.isfinite(arr).all())
        array_path = RUN / f"d444_pass11_i_{candidate}_{mask_id}_{mode}.npz"
        p11.save_sim_array(array_path, arr, flags_arr, candidate, f"{mask_id}_{mode}", spec["shocks_to_zero"], spec["zeroed_params"])
        status_row = {
            "candidate": candidate,
            "candidate_source": cand["source"],
            "surface_note": cand["surface_note"],
            "simulation_mode": mode,
            "sig_qe_k": vec[names.index("sig_qe_k")] if "sig_qe_k" in names else "",
            "phi_qeb": vec[names.index("phi_qeb")] if "phi_qeb" in names else "",
            "phi_qek": vec[names.index("phi_qek")] if "phi_qek" in names else "",
            "lprob": comp.get("lprob"),
            "extract_status": "extract_ok",
            "extract_seconds": round(time.time() - extract_started, 6),
            "resid_shape": resid_shape,
            "mask_id": mask_id,
            "mask_role": spec["mask_role"],
            "literal_target": spec["literal_target"],
            "zeroed_shocks": ",".join(spec["shocks_to_zero"]),
            "zeroed_params": ",".join(spec["zeroed_params"]),
            "missing_zeroed_params": ",".join(spec["missing_zeroed_params"]),
            "missing_mask_shocks": ",".join(missing_mask_shocks),
            "simulate_status": "simulate_ok" if finite else "simulate_nonfinite",
            "simulate_seconds": round(time.time() - sim_started, 6),
            "sim_shape": "x".join(str(x) for x in arr.shape),
            "flags_sum": int(flags_arr.sum()) if flags_arr.size else 0,
            "finite": finite,
            "array_path": p11.rel(array_path),
            "error": "",
            "nonclaim": "candidate isolated one-draw extracted-shock counterfactual; not Figure I.9 posterior-draw replication",
        }
        payload = {"kind": "sim", "status": "worker_ok", "row": status_row, "elapsed_seconds": round(time.time() - started, 6)}
    except Exception as exc:  # noqa: BLE001
        payload = {
            "kind": "sim",
            "status": "worker_python_error",
            "row": {
                "candidate": candidate,
                "candidate_source": "",
                "surface_note": "",
                "simulation_mode": mode,
                "sig_qe_k": "",
                "phi_qeb": "",
                "phi_qek": "",
                "lprob": "",
                "extract_status": "extract_or_sim_python_error",
                "extract_seconds": "",
                "resid_shape": "",
                "mask_id": mask_id,
                "mask_role": "",
                "literal_target": "",
                "zeroed_shocks": "",
                "zeroed_params": "",
                "missing_zeroed_params": "",
                "missing_mask_shocks": "",
                "simulate_status": "simulate_python_error",
                "simulate_seconds": "",
                "sim_shape": "",
                "flags_sum": "",
                "finite": "",
                "array_path": "",
                "error": f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}",
                "nonclaim": "candidate isolated worker error; not scientific no-go by itself",
            },
            "elapsed_seconds": round(time.time() - started, 6),
        }
    write_json(output, payload)
    print(json.dumps({"worker": "sim", "candidate": candidate, "mask_id": mask_id, "mode": mode, "status": payload["status"]}, sort_keys=True))
    return 0


def decomp_worker(candidate: str, mode: str) -> int:
    started = time.time()
    output = worker_json("decomp", candidate, "nhd", mode)
    try:
        d309, mod, _loaded, names = setup_model(f"decomp_{candidate}_{mode}")
        cand = candidate_by_name(names, candidate)
        vec = np.asarray(cand["vector"], dtype=float)
        comp = d309.evaluate_components(mod, vec)
        epsd = mod.extract(sample=vec, nsamples=1, seed=44411, verbose=False, debug=True, accept_failure=True)
        p11.disable_pool(mod)
        resid = epsd.get("resid") if isinstance(epsd, dict) else None
        resid_shape = "x".join(str(x) for x in np.asarray(resid).shape) if resid is not None else ""
        nhd_started = time.time()
        hd, means = mod.nhd(epsd, linear=(mode == "linear_proxy"))
        shock_names = [str(x) for x in getattr(mod, "shocks", [])]
        array_path = RUN / f"d444_pass11_i_{candidate}_nhd_decomposition_{mode}.npz"
        arrays = {}
        for idx, frame in enumerate(hd):
            for var in p11.DECOMP_VARIABLES:
                if var in frame.columns:
                    arrays[f"hd_{idx}_{shock_names[idx]}_{var}"] = np.asarray(frame[var], dtype=float)
        for var in p11.DECOMP_VARIABLES:
            if var in means.columns:
                arrays[f"means_{var}"] = np.asarray(means[var], dtype=float)
        np.savez_compressed(
            array_path,
            shock_names=np.asarray(shock_names, dtype=object),
            candidate=np.asarray([candidate], dtype=object),
            nhd_method=np.asarray([mode], dtype=object),
            **arrays,
        )
        effect_rows = p11.decomposition_rows_for(mod, candidate, hd, means, array_path)
        for row in effect_rows:
            row["nhd_method"] = mode
        finite = bool(all(row.get("finite") in {True, "True"} for row in effect_rows if row.get("available") in {True, "True"}))
        status_row = {
            "candidate": candidate,
            "candidate_source": cand["source"],
            "surface_note": cand["surface_note"],
            "sig_qe_k": vec[names.index("sig_qe_k")] if "sig_qe_k" in names else "",
            "lprob": comp.get("lprob"),
            "extract_status": "extract_ok",
            "resid_shape": resid_shape,
            "nhd_status": f"nhd_{mode}_ok",
            "nhd_method": mode,
            "nhd_seconds": round(time.time() - nhd_started, 6),
            "n_shocks": len(shock_names),
            "shock_groups": "QE shocks;Taylor-rule shock;All other structural shocks",
            "variables": ",".join(p11.DECOMP_VARIABLES),
            "finite": finite,
            "array_path": p11.rel(array_path),
            "error": "",
            "nonclaim": "candidate isolated one-draw decomposition; not Figure I.10 posterior mean over 2000 simulations",
        }
        payload = {
            "kind": "decomp",
            "status": "worker_ok",
            "row": status_row,
            "effect_rows": effect_rows,
            "elapsed_seconds": round(time.time() - started, 6),
        }
    except Exception as exc:  # noqa: BLE001
        payload = {
            "kind": "decomp",
            "status": "worker_python_error",
            "row": {
                "candidate": candidate,
                "candidate_source": "",
                "surface_note": "",
                "sig_qe_k": "",
                "lprob": "",
                "extract_status": "extract_or_nhd_python_error",
                "resid_shape": "",
                "nhd_status": f"nhd_{mode}_python_error",
                "nhd_method": mode,
                "nhd_seconds": "",
                "n_shocks": "",
                "shock_groups": "QE shocks;Taylor-rule shock;All other structural shocks",
                "variables": ",".join(p11.DECOMP_VARIABLES),
                "finite": "",
                "array_path": "",
                "error": f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}",
                "nonclaim": "candidate isolated worker error; not scientific no-go by itself",
            },
            "effect_rows": [],
            "elapsed_seconds": round(time.time() - started, 6),
        }
    write_json(output, payload)
    print(json.dumps({"worker": "decomp", "candidate": candidate, "mode": mode, "status": payload["status"]}, sort_keys=True))
    return 0


def run_worker(args: list[str]) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env.setdefault("MPLCONFIGDIR", "/tmp/d444_p11_iso_mpl")
    env.setdefault("NUMBA_CACHE_DIR", "/tmp/d444_p11_iso_numba")
    Path(env["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(env["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    return subprocess.run(
        [sys.executable, str(THIS), *args],
        cwd=str(p11.ROOT),
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def crash_sim_row(candidate: str, mask_id: str, mode: str, proc: subprocess.CompletedProcess[str]) -> dict[str, Any]:
    return {
        "candidate": candidate,
        "candidate_source": "",
        "surface_note": "",
        "simulation_mode": mode,
        "sig_qe_k": "",
        "phi_qeb": "",
        "phi_qek": "",
        "lprob": "",
        "extract_status": f"worker_exit_{proc.returncode}",
        "extract_seconds": "",
        "resid_shape": "",
        "mask_id": mask_id,
        "mask_role": "",
        "literal_target": mask_id == "figure_i9_literal_no_qe_shocks_and_rules",
        "zeroed_shocks": "",
        "zeroed_params": "",
        "missing_zeroed_params": "",
        "missing_mask_shocks": "",
        "simulate_status": f"simulate_worker_exit_{proc.returncode}",
        "simulate_seconds": "",
        "sim_shape": "",
        "flags_sum": "",
        "finite": "",
        "array_path": "",
        "error": "stdout_tail=" + proc.stdout[-1000:] + " stderr_tail=" + proc.stderr[-2000:],
        "nonclaim": "isolated worker process crash; not Figure I.9 replication and not paper-error evidence",
    }


def crash_decomp_row(candidate: str, mode: str, proc: subprocess.CompletedProcess[str]) -> dict[str, Any]:
    return {
        "candidate": candidate,
        "candidate_source": "",
        "surface_note": "",
        "sig_qe_k": "",
        "lprob": "",
        "extract_status": f"worker_exit_{proc.returncode}",
        "resid_shape": "",
        "nhd_status": f"nhd_{mode}_worker_exit_{proc.returncode}",
        "nhd_method": mode,
        "nhd_seconds": "",
        "n_shocks": "",
        "shock_groups": "QE shocks;Taylor-rule shock;All other structural shocks",
        "variables": ",".join(p11.DECOMP_VARIABLES),
        "finite": "",
        "array_path": "",
        "error": "stdout_tail=" + proc.stdout[-1000:] + " stderr_tail=" + proc.stderr[-2000:],
        "nonclaim": "isolated worker process crash; not Figure I.10 replication and not paper-error evidence",
    }


def load_payload_or_crash(kind: str, candidate: str, target: str, mode: str, proc: subprocess.CompletedProcess[str]) -> dict[str, Any]:
    path = worker_json(kind, candidate, target, mode)
    if proc.returncode == 0 and path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    if kind == "sim":
        return {"kind": "sim", "status": f"worker_exit_{proc.returncode}", "row": crash_sim_row(candidate, target, mode, proc), "elapsed_seconds": ""}
    return {
        "kind": "decomp",
        "status": f"worker_exit_{proc.returncode}",
        "row": crash_decomp_row(candidate, mode, proc),
        "effect_rows": [],
        "elapsed_seconds": "",
    }


def path_from_rel(path_text: str) -> Path:
    path = Path(path_text)
    return path if path.is_absolute() else p11.ROOT / path


def compute_effect_rows(status_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    d309, mod, _loaded, _names = setup_model("effect_parent")
    rows: list[dict[str, Any]] = []
    candidates = sorted({row["candidate"] for row in status_rows if row.get("array_path")})
    for candidate in candidates:
        for mode in MODES:
            baseline_row = next(
                (
                    row
                    for row in status_rows
                    if row["candidate"] == candidate
                    and row["simulation_mode"] == mode
                    and row["mask_id"] == "baseline"
                    and row["simulate_status"] == "simulate_ok"
                    and row.get("finite") in {True, "True"}
                    and row.get("array_path")
                ),
                None,
            )
            if baseline_row is None:
                continue
            baseline = np.load(path_from_rel(str(baseline_row["array_path"])), allow_pickle=True)["sim"]
            for row in status_rows:
                if row["candidate"] != candidate or row["simulation_mode"] != mode:
                    continue
                if row["mask_id"] == "baseline" or row["simulate_status"] != "simulate_ok" or row.get("finite") not in {True, "True"}:
                    continue
                arr_path = path_from_rel(str(row["array_path"]))
                counterfactual = np.load(arr_path, allow_pickle=True)["sim"]
                for effect in p11.effect_rows_for(mod, candidate, row["mask_id"], baseline, counterfactual, arr_path):
                    effect["simulation_mode"] = mode
                    rows.append(effect)
    return rows


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="", errors="replace") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def supervisor() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    WORKER_DIR.mkdir(parents=True, exist_ok=True)
    p11.FIG.mkdir(parents=True, exist_ok=True)
    p11.NODE_DIR.mkdir(parents=True, exist_ok=True)
    names, _vec = p11.load_candidate(p11.D433_CANDIDATE)
    candidates = [row["candidate"] for row in p11.candidate_vectors(names)]

    sim_rows: list[dict[str, Any]] = []
    decomp_rows: list[dict[str, Any]] = []
    decomp_effect_rows: list[dict[str, Any]] = []
    worker_payloads: list[dict[str, Any]] = []

    for candidate in candidates:
        for mode in MODES:
            for mask_id in MASK_IDS:
                proc = run_worker(["--sim-worker", candidate, mask_id, mode])
                payload = load_payload_or_crash("sim", candidate, mask_id, mode, proc)
                sim_rows.append(payload["row"])
                worker_payloads.append(
                    {
                        "kind": "sim",
                        "candidate": candidate,
                        "target": mask_id,
                        "mode": mode,
                        "returncode": proc.returncode,
                        "status": payload.get("status"),
                        "stdout_tail": proc.stdout[-500:],
                        "stderr_tail": proc.stderr[-500:],
                    }
                )
        for mode in MODES:
            proc = run_worker(["--decomp-worker", candidate, mode])
            payload = load_payload_or_crash("decomp", candidate, "nhd", mode, proc)
            decomp_rows.append(payload["row"])
            decomp_effect_rows.extend(payload.get("effect_rows", []))
            worker_payloads.append(
                {
                    "kind": "decomp",
                    "candidate": candidate,
                    "target": "nhd",
                    "mode": mode,
                    "returncode": proc.returncode,
                    "status": payload.get("status"),
                    "stdout_tail": proc.stdout[-500:],
                    "stderr_tail": proc.stderr[-500:],
                }
            )

    effect_rows = compute_effect_rows(sim_rows)
    cf_fields = [
        "candidate",
        "candidate_source",
        "surface_note",
        "simulation_mode",
        "sig_qe_k",
        "phi_qeb",
        "phi_qek",
        "lprob",
        "extract_status",
        "extract_seconds",
        "resid_shape",
        "mask_id",
        "mask_role",
        "literal_target",
        "zeroed_shocks",
        "zeroed_params",
        "missing_zeroed_params",
        "missing_mask_shocks",
        "simulate_status",
        "simulate_seconds",
        "sim_shape",
        "flags_sum",
        "finite",
        "array_path",
        "error",
        "nonclaim",
    ]
    effect_fields = [
        "candidate",
        "simulation_mode",
        "mask_id",
        "window",
        "variable",
        "effect_definition",
        "available",
        "finite",
        "mean_effect",
        "min_effect",
        "max_effect",
        "last_effect",
        "cumulative_effect",
        "max_abs_effect",
        "array_path",
        "reason",
        "nonclaim",
    ]
    decomp_status_fields = [
        "candidate",
        "candidate_source",
        "surface_note",
        "sig_qe_k",
        "lprob",
        "extract_status",
        "resid_shape",
        "nhd_status",
        "nhd_method",
        "nhd_seconds",
        "n_shocks",
        "shock_groups",
        "variables",
        "finite",
        "array_path",
        "error",
        "nonclaim",
    ]
    decomp_effect_fields = [
        "candidate",
        "nhd_method",
        "asset_purchase_variable",
        "shock_group",
        "available",
        "finite",
        "mean_contribution",
        "min_contribution",
        "max_contribution",
        "last_contribution",
        "cumulative_contribution",
        "max_abs_contribution",
        "array_path",
        "reason",
        "nonclaim",
    ]
    write_tsv(COUNTERFACTUAL_STATUS_TSV, sim_rows, cf_fields)
    write_tsv(COUNTERFACTUAL_EFFECTS_TSV, effect_rows, effect_fields)
    write_tsv(DECOMPOSITION_STATUS_TSV, decomp_rows, decomp_status_fields)
    write_tsv(DECOMPOSITION_EFFECTS_TSV, decomp_effect_rows, decomp_effect_fields)

    cf_fig_ok = p11.make_counterfactual_figure(effect_rows)
    decomp_fig_ok = p11.make_decomposition_figure(decomp_effect_rows)

    nonlinear_literal_ok = [
        row
        for row in sim_rows
        if row.get("simulation_mode") == "nonlinear"
        and row.get("mask_id") == "figure_i9_literal_no_qe_shocks_and_rules"
        and row.get("simulate_status") == "simulate_ok"
        and row.get("finite") in {True, "True"}
    ]
    linear_literal_ok = [
        row
        for row in sim_rows
        if row.get("simulation_mode") == "linear_proxy"
        and row.get("mask_id") == "figure_i9_literal_no_qe_shocks_and_rules"
        and row.get("simulate_status") == "simulate_ok"
        and row.get("finite") in {True, "True"}
    ]
    nonlinear_decomp_ok = [row for row in decomp_rows if row.get("nhd_status") == "nhd_nonlinear_ok"]
    linear_decomp_ok = [row for row in decomp_rows if row.get("nhd_status") == "nhd_linear_proxy_ok"]

    if nonlinear_literal_ok and nonlinear_decomp_ok:
        node_status = "candidate_output"
        next_action = "Appendix I I6 has isolated nonlinear candidate no-QE paths and nonlinear decomposition groups; report as candidate evidence with posterior-draw nonclaims."
    elif nonlinear_literal_ok and linear_decomp_ok:
        node_status = "candidate_output"
        next_action = "Appendix I I6 has isolated nonlinear candidate no-QE paths and linear-proxy decomposition groups; nonlinear decomposition remains blocked."
    elif linear_literal_ok or linear_decomp_ok:
        node_status = "candidate_output"
        next_action = "Appendix I I6 has isolated linear-proxy no-QE/decomposition evidence, but nonlinear/published Figure I.9-I.10 same-object routes remain blocked by worker errors or runtime crashes."
    else:
        node_status = "concrete_no_go"
        next_action = "Appendix I I6 remains blocked under isolated workers; no finite nonlinear or linear proxy route was generated."

    node_rows = [
        {
            "node": "I6_appendix_i_no_qe_counterfactual_and_decomposition_route",
            "lane": "I",
            "status": node_status,
            "evidence": f"{p11.rel(COUNTERFACTUAL_STATUS_TSV)}; {p11.rel(DECOMPOSITION_STATUS_TSV)}",
            "next_action": next_action,
            "nonclaim": "not Appendix I posterior-draw Figure I.9/I.10 replication, not paper-error proof, not overall BGS completion",
        }
    ]
    write_tsv(NODE_STATUS_TSV, node_rows, ["node", "lane", "status", "evidence", "next_action", "nonclaim"])

    result = {
        "verdict": "D444_PASS11_APPENDIX_I_ISOLATED_COUNTERFACTUAL_DECOMPOSITION_PROBE",
        "node_status": node_status,
        "next_action": next_action,
        "git_commit": p11.git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "source_anchor_excerpt": p11.source_anchor_excerpt(),
        "nonlinear_literal_candidate_count": len(nonlinear_literal_ok),
        "linear_literal_candidate_count": len(linear_literal_ok),
        "nonlinear_decomposition_candidate_count": len(nonlinear_decomp_ok),
        "linear_decomposition_candidate_count": len(linear_decomp_ok),
        "counterfactual_status_rows": len(sim_rows),
        "counterfactual_effect_rows": len(effect_rows),
        "decomposition_status_rows": len(decomp_rows),
        "decomposition_effect_rows": len(decomp_effect_rows),
        "counterfactual_figure": p11.rel(p11.COUNTERFACTUAL_FIG) if cf_fig_ok else "",
        "decomposition_figure": p11.rel(p11.DECOMPOSITION_FIG) if decomp_fig_ok else "",
        "worker_payloads": worker_payloads,
        "node_status_rows": node_rows,
        "nonclaims": [
            "not_exact_appendix_i_replication",
            "not_posterior_draw_mean",
            "not_1978_of_2000_simulation_figure_i9",
            "not_2000_draw_figure_i10",
            "not_paper_error",
            "not_goal_complete",
        ],
    }
    write_json(RESULT_JSON, result)

    NODE_CARD.write_text(
        "\n".join(
            [
                "# D444 Node I6: Appendix I Counterfactual And Decomposition Route",
                "",
                f"Verdict: `{node_status}`",
                "",
                "The monolithic corrected pass-11 probe hit a process-level pydsge crash, so this",
                "isolated supervisor reran the same Figure I.9/Figure I.10 contract one worker",
                "at a time. A worker crash is evidence about runtime fragility; it is not a",
                "paper-error claim.",
                "",
                f"Interpretation: {next_action}",
                "",
                "Evidence:",
                f"- `{p11.rel(COUNTERFACTUAL_STATUS_TSV)}`",
                f"- `{p11.rel(COUNTERFACTUAL_EFFECTS_TSV)}`",
                f"- `{p11.rel(DECOMPOSITION_STATUS_TSV)}`",
                f"- `{p11.rel(DECOMPOSITION_EFFECTS_TSV)}`",
                f"- `{p11.rel(p11.COUNTERFACTUAL_FIG) if cf_fig_ok else 'no counterfactual figure generated'}`",
                f"- `{p11.rel(p11.DECOMPOSITION_FIG) if decomp_fig_ok else 'no decomposition figure generated'}`",
                "",
                "Nonclaims:",
                "- no exact Appendix I Figure I.9 or Figure I.10 replication",
                "- no posterior-draw mean or credible set",
                "- no paper-error accusation",
                "- no overall BGS completion claim",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_paths = [
        THIS,
        BASE_SCRIPT,
        RESULT_JSON,
        COUNTERFACTUAL_STATUS_TSV,
        COUNTERFACTUAL_EFFECTS_TSV,
        DECOMPOSITION_STATUS_TSV,
        DECOMPOSITION_EFFECTS_TSV,
        NODE_STATUS_TSV,
        NODE_CARD,
        p11.COUNTERFACTUAL_FIG,
        p11.DECOMPOSITION_FIG,
    ]
    manifest_paths.extend(path_from_rel(str(row["array_path"])) for row in sim_rows if row.get("array_path"))
    manifest_paths.extend(path_from_rel(str(row["array_path"])) for row in decomp_rows if row.get("array_path"))
    write_tsv(
        MANIFEST_TSV,
        [
            {"artifact": p11.rel(path), "sha256": p11.sha256(path), "bytes": path.stat().st_size}
            for path in manifest_paths
            if path.exists() and path.is_file()
        ],
        ["artifact", "sha256", "bytes"],
    )
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 11 Isolated Supervisor

- Reran Appendix I no-QE counterfactual and endogenous-purchase decomposition probe in isolated workers after the monolithic corrected run crashed.
- Node I6 status: `{node_status}`.
- Nonlinear literal Figure I.9-style finite candidate count: `{len(nonlinear_literal_ok)}`.
- Linear literal Figure I.9-style finite candidate count: `{len(linear_literal_ok)}`.
- Nonlinear Figure I.10-style decomposition candidate count: `{len(nonlinear_decomp_ok)}`.
- Linear Figure I.10-style decomposition candidate count: `{len(linear_decomp_ok)}`.
- Evidence: `{p11.rel(COUNTERFACTUAL_STATUS_TSV)}`, `{p11.rel(COUNTERFACTUAL_EFFECTS_TSV)}`,
  `{p11.rel(DECOMPOSITION_STATUS_TSV)}`, and `{p11.rel(DECOMPOSITION_EFFECTS_TSV)}`.
- Goal status: still active until frontier/report/PDF/no-overclaim audit are refreshed.
"""
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=p11.json_default))
    return 0


def main() -> int:
    if len(sys.argv) == 5 and sys.argv[1] == "--sim-worker":
        return sim_worker(sys.argv[2], sys.argv[3], sys.argv[4])
    if len(sys.argv) == 4 and sys.argv[1] == "--decomp-worker":
        return decomp_worker(sys.argv[2], sys.argv[3])
    return supervisor()


if __name__ == "__main__":
    raise SystemExit(main())
