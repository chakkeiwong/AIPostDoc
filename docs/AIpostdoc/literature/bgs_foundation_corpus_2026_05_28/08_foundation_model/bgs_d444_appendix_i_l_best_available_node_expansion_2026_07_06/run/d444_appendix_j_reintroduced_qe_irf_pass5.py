#!/usr/bin/env python3
"""D444 pass 5: Appendix J reintroduced-QE IRF-only node.

Appendix J has a split contract in the published text: the pre-crisis
estimation removes Fed balance-sheet shocks and observables, but Figures
J.11--J.12 are impulse responses to private-security and Treasury purchase
shocks. This pass tests the natural almost-replication node:

strict-J table parameters + pre-crisis no-QE-observable likelihood object
+ reintroduced fixed-root QE purchase processes only for deterministic IRFs.

This is not a posterior/table/figure replication claim.
"""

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
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
LOCAL_INPUTS = PKG / "local_inputs"
NODE_DIR = PKG / "node_cards"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"

D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D438_SCRIPT = BASE / "bgs_d438_appendix_j_official_table_mode_replay_2026_07_05/run/d438_appendix_j_official_table_mode_replay.py"
J_Q2_STRICT_YAML = BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q2_d308.yaml"
J_Q3_STRICT_YAML = BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q3_d308.yaml"

RESULT_JSON = RUN / "d444_pass5_appendix_j_reintroduced_qe_irf_result.json"
PATCH_TSV = RUN / "d444_pass5_appendix_j_reintroduced_qe_yaml_patch.tsv"
IRF_TSV = RUN / "d444_pass5_appendix_j_reintroduced_qe_irf.tsv"
SUMMARY_TSV = RUN / "d444_pass5_appendix_j_reintroduced_qe_summary.tsv"
NODE_STATUS_TSV = RUN / "d444_pass5_node_status.tsv"
MANIFEST_TSV = RUN / "d444_pass5_artifact_manifest.tsv"
NODE_CARD = NODE_DIR / "d444_node_j5_precrisis_reintroduced_qe_irf.md"

SHOCKS = ["e_qe_k", "e_qe_b"]
ENDPOINTS = {
    "appendix_j_1983q1_2008q2_j5_reintroduced_qe_irf": {
        "seed": "appendix_j_strict_1983q1_2008q2",
        "strict_yaml": J_Q2_STRICT_YAML,
        "strict_start": "1983-01-01",
        "strict_end": "2008-04-01",
    },
    "appendix_j_1983q1_2008q3_j5_reintroduced_qe_irf": {
        "seed": "appendix_j_strict_1983q1_2008q3",
        "strict_yaml": J_Q3_STRICT_YAML,
        "strict_start": "1983-01-01",
        "strict_end": "2008-07-01",
    },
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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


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


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def replace_exact(text: str, old: str, new: str, rows: list[dict[str, Any]], endpoint: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{endpoint}: {label}: expected exactly one occurrence, found {count}")
    rows.append({"endpoint": endpoint, "label": label, "action": "replace", "old": old.strip(), "new": new.strip(), "status": "patched"})
    return text.replace(old, new)


def insert_after_exact(text: str, anchor: str, insert: str, rows: list[dict[str, Any]], endpoint: str, label: str) -> str:
    count = text.count(anchor)
    if count != 1:
        raise RuntimeError(f"{endpoint}: {label}: expected exactly one anchor, found {count}")
    rows.append({"endpoint": endpoint, "label": label, "action": "insert_after", "old": anchor.strip(), "new": insert.strip(), "status": "patched"})
    return text.replace(anchor, anchor + "\n" + insert)


def set_parameter(text: str, name: str, value: str, rows: list[dict[str, Any]], endpoint: str, label: str) -> str:
    lines = text.splitlines()
    out = []
    changed = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith(f"{name} ") or stripped.startswith(f"{name}:"):
            prefix = line.split(":", 1)[0]
            comment = ""
            if "#" in line:
                comment = " #" + line.split("#", 1)[1]
            new = f"{prefix}: {value}{comment}"
            rows.append({"endpoint": endpoint, "label": label, "action": "set_parameter", "old": line.strip(), "new": new.strip(), "status": "patched"})
            out.append(new)
            changed = True
        else:
            out.append(line)
    if not changed:
        raise RuntimeError(f"{endpoint}: parameter {name} not found")
    return "\n".join(out) + "\n"


def patch_j5_yaml(endpoint: str, strict_yaml: Path) -> Path:
    rows: list[dict[str, Any]] = []
    text = strict_yaml.read_text(encoding="utf-8")
    text = replace_exact(
        text,
        "    ~ qe_all    = 0 # D308 Appendix J strict: no balance-sheet shock observables in estimation",
        "    ~ qe_all    = eps_qe_b_GDP + eps_qe_k_GDP # D444 J5 IRF-only: reintroduce purchase processes outside estimation observables",
        rows,
        endpoint,
        "qe_all_reintroduced_for_irf",
    )
    text = replace_exact(
        text,
        "    ~ eps_qe_b_GDP = 0 # D308 Appendix J strict: Fed balance-sheet bond-purchase process removed",
        "    ~ eps_qe_b_GDP = rho_qe_b1*eps_qe_b_GDP(-1) + rho_qe_b2*eps_qe_b_GDP(-2) + e_qe_b # D444 J5 IRF-only: fixed-root bond purchase shock",
        rows,
        endpoint,
        "bond_purchase_process_reintroduced",
    )
    text = replace_exact(
        text,
        "    ~ eps_qe_k_GDP = 0 # D308 Appendix J strict: Fed balance-sheet private-security process removed",
        "    ~ eps_qe_k_GDP = rho_qe_k1*eps_qe_k_GDP(-1) + rho_qe_k2*eps_qe_k_GDP(-2) + e_qe_k # D444 J5 IRF-only: fixed-root private-security purchase shock",
        rows,
        endpoint,
        "private_security_purchase_process_reintroduced",
    )
    text = insert_after_exact(
        text,
        "    e_lk   : sig_lk",
        "    e_qe_b : sig_qe_b # D444 J5 IRF-only covariance, not estimated prior\n    e_qe_k : sig_qe_k # D444 J5 IRF-only covariance, not estimated prior",
        rows,
        endpoint,
        "qe_covariances_reintroduced",
    )
    text = set_parameter(text, "sig_qe_b", "10 # D444 J5 IRF-only shock scale", rows, endpoint, "sig_qe_b_irf_scale")
    text = set_parameter(text, "sig_qe_k", "10 # D444 J5 IRF-only shock scale", rows, endpoint, "sig_qe_k_irf_scale")
    out = LOCAL_INPUTS / f"{endpoint}.yaml"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    existing = []
    if PATCH_TSV.exists():
        with PATCH_TSV.open(newline="", encoding="utf-8") as handle:
            existing = list(csv.DictReader(handle, delimiter="\t"))
    write_tsv(PATCH_TSV, existing + rows, ["endpoint", "label", "action", "old", "new", "status"])
    return out


def candidate_for_seed(d438: Any, seed_name: str) -> tuple[list[str], np.ndarray]:
    base_names, base_vec, _ = d438.load_candidate(d438.J_CANDIDATES[seed_name])
    selected = d438.selected_mode_names(base_names, "all_printed_modes_without_constants")
    return base_names, d438.vector_with_modes(base_names, base_vec, selected)


def seed_template(d309: Any, seed_name: str) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == seed_name:
            return dict(seed)
    raise KeyError(seed_name)


def summarize_irf_array(path: Path, lane_object: str, shock: str) -> dict[str, Any]:
    data = np.load(path, allow_pickle=True)
    arr = np.asarray(data["irf"], dtype=float)
    cols = [str(x) for x in data.get("columns", np.asarray([], dtype=object))]
    peaks = []
    for idx, name in enumerate(cols[:12]):
        series = arr[:, idx]
        peak_idx = int(np.nanargmax(np.abs(series)))
        peak = float(series[peak_idx])
        final = float(series[-1])
        peaks.append(f"{name}:peak_t{peak_idx}={peak:.6g},final={final:.6g}")
    return {
        "endpoint": lane_object,
        "shock": shock,
        "array_path": rel(path),
        "finite": bool(np.isfinite(arr).all()),
        "shape": "x".join(str(x) for x in arr.shape),
        "max_abs_irf": float(np.nanmax(np.abs(arr))) if arr.size else math.nan,
        "columns": ",".join(cols),
        "column_peak_summary": " | ".join(peaks),
        "nonclaim": "J5 deterministic IRF-only conjecture; not Figures J.11-J.12 posterior-band replication",
    }


def run_endpoint(endpoint: str, meta: dict[str, Any], d309: Any, d438: Any) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    started = time.time()
    summary: dict[str, Any] = {
        "endpoint": endpoint,
        "seed": meta["seed"],
        "status": "not_run",
        "yaml": "",
        "loaded_rows": "",
        "lprob": "",
        "all_finite": "",
        "error": "",
        "nonclaim": "J5 IRF-only conjecture; not posterior/table/figure replication",
    }
    irf_rows: list[dict[str, Any]] = []
    try:
        yaml_path = patch_j5_yaml(endpoint, meta["strict_yaml"])
        seed = seed_template(d309, meta["seed"])
        seed["yaml"] = yaml_path
        mod, loaded = d309.setup_model(seed)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        names, vec = candidate_for_seed(d438, meta["seed"])
        if prior_names != names:
            raise RuntimeError(f"name mismatch: model={len(prior_names)} candidate={len(names)}")
        comp = d309.evaluate_components(mod, vec)
        summary.update(
            {
                "status": "setup_finite" if comp["all_finite"] else "setup_nonfinite",
                "yaml": rel(yaml_path),
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else "",
                "lprob": comp["lprob"],
                "all_finite": comp["all_finite"],
                "seconds": round(time.time() - started, 3),
            }
        )
        for shock in SHOCKS:
            try:
                if not comp["all_finite"]:
                    raise RuntimeError(f"kernel not finite: {comp.get('error')}")
                irf = mod.irfs((shock, 0.01, 0), vec, T=16, linear=True, verbose=False)[0]
                arr = np.asarray(irf.to_numpy(), dtype=float)
                out = RUN / f"d444_j5_irf_{endpoint}_{shock}.npz"
                np.savez_compressed(
                    out,
                    irf=arr,
                    columns=np.asarray([str(col) for col in getattr(irf, "columns", [])], dtype=object),
                    endpoint=np.asarray([endpoint], dtype=object),
                    shock=np.asarray([shock], dtype=object),
                )
                irf_rows.append(summarize_irf_array(out, endpoint, shock))
            except Exception as exc:  # noqa: BLE001
                irf_rows.append(
                    {
                        "endpoint": endpoint,
                        "shock": shock,
                        "array_path": "",
                        "finite": "",
                        "shape": "",
                        "max_abs_irf": "",
                        "columns": "",
                        "column_peak_summary": f"{type(exc).__name__}: {exc}",
                        "nonclaim": "blocked J5 IRF-only conjecture",
                    }
                )
    except Exception as exc:  # noqa: BLE001
        summary.update(
            {
                "status": "blocked",
                "error": f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-12:])}",
                "seconds": round(time.time() - started, 3),
            }
        )
    return summary, irf_rows


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOCAL_INPUTS.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    if PATCH_TSV.exists():
        PATCH_TSV.unlink()
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/d444_j5_mpl")
    os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/d444_j5_numba")
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)

    d309 = load_module(D309_SCRIPT, "d444_j5_d309")
    d309.RUN = RUN
    d438 = load_module(D438_SCRIPT, "d444_j5_d438")
    summaries: list[dict[str, Any]] = []
    irfs: list[dict[str, Any]] = []
    for endpoint, meta in ENDPOINTS.items():
        summary, rows = run_endpoint(endpoint, meta, d309, d438)
        summaries.append(summary)
        irfs.extend(rows)
    generated = [row for row in irfs if row.get("array_path") and row.get("finite") is True]
    blocked = [row for row in irfs if not row.get("array_path")]
    verdict = "D444_PASS5_J5_REINTRODUCED_QE_IRF_GENERATED" if generated else "D444_PASS5_J5_REINTRODUCED_QE_IRF_BLOCKED"
    status_rows = [
        {
            "node": "J5_precrisis_reintroduced_qe_irf_object",
            "lane": "J",
            "status": "candidate_irf_output" if generated else "still_live_blocked_runtime",
            "evidence": rel(IRF_TSV),
            "next_action": (
                f"{len(generated)} J5 QE-purchase IRF arrays generated; compare endpoint and shock responses against Appendix J figure language, "
                "or if blocked inspect YAML equation collision."
            ),
            "nonclaim": "J5 is an almost-replication IRF-only conjecture, not same-object posterior replication",
        }
    ]
    write_tsv(SUMMARY_TSV, summaries, ["endpoint", "seed", "status", "yaml", "loaded_rows", "lprob", "all_finite", "seconds", "error", "nonclaim"])
    write_tsv(IRF_TSV, irfs, ["endpoint", "shock", "array_path", "finite", "shape", "max_abs_irf", "columns", "column_peak_summary", "nonclaim"])
    write_tsv(NODE_STATUS_TSV, status_rows, ["node", "lane", "status", "evidence", "next_action", "nonclaim"])
    NODE_CARD.write_text(
        f"""# D444 Node J5: Pre-Crisis Reintroduced-QE IRF Object

Verdict: `{verdict}`

Scientific role: best-available Appendix J figure-route conjecture. The
strict Appendix J estimation object removes QE shocks and observables, matching
the published estimation description. Figures J.11--J.12 nevertheless require
purchase shocks. J5 therefore reintroduces fixed-root QE purchase processes for
deterministic IRF simulation only.

Evidence:

- summary: `{rel(SUMMARY_TSV)}`
- IRFs: `{rel(IRF_TSV)}`
- YAML patches: `{rel(PATCH_TSV)}`

Nonclaims: no posterior convergence, no Tables J.4--J.5 replication, no
Figures J.11--J.12 posterior-band replication, no paper-error claim.
""",
        encoding="utf-8",
    )
    artifact_paths = [Path(__file__), SUMMARY_TSV, IRF_TSV, NODE_STATUS_TSV, PATCH_TSV, NODE_CARD, RESULT_JSON]
    manifest_rows = []
    for path in artifact_paths:
        if path.exists():
            manifest_rows.append({"artifact": rel(path), "sha256": sha256(path), "bytes": path.stat().st_size})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "sha256", "bytes"])
    result = {
        "verdict": verdict,
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "summary_rows": len(summaries),
        "irf_rows": len(irfs),
        "generated_count": len(generated),
        "blocked_count": len(blocked),
        "node_status": status_rows,
        "artifacts": {row["artifact"]: row["sha256"] for row in manifest_rows},
        "nonclaims": [
            "not_exact_appendix_j_replication",
            "not_appendix_j_posterior",
            "not_figures_j11_j12_posterior_bands",
            "not_paper_error",
            "not_goal_complete",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 5

- Tested J5 pre-crisis reintroduced-QE IRF-only node.
- Verdict: `{verdict}`.
- Generated J5 IRF arrays: {len(generated)}; blocked rows: {len(blocked)}.
- Result JSON: `{rel(RESULT_JSON)}`.
- Goal status: still active; J5 output is not same-object posterior replication.
"""
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if generated else 1


if __name__ == "__main__":
    raise SystemExit(main())
