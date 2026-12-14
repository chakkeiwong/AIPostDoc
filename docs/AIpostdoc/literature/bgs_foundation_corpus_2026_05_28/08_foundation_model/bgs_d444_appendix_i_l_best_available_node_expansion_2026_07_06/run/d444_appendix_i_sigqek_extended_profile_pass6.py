#!/usr/bin/env python3
"""D444 pass 6: Appendix I sigma_qe_k extended profile.

The old D434 profile only showed that the package-local objective improves
beyond the printed Table I.3 interval. This pass widens the profile and
separates likelihood from prior contribution to determine whether the live
tension is mainly a transform/prior-bound issue or a likelihood/surface issue.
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
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"

D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D433_CANDIDATE = BASE / "bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05/local_outputs/appendix_i_qe_anchor_d433_candidate.json"
D434_CANDIDATE = BASE / "bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05/local_outputs/appendix_i_sigqek_d434_candidate.json"

PROFILE_TSV = RUN / "d444_pass6_appendix_i_sigqek_extended_profile.tsv"
SUMMARY_TSV = RUN / "d444_pass6_appendix_i_sigqek_summary.tsv"
NODE_STATUS_TSV = RUN / "d444_pass6_node_status.tsv"
RESULT_JSON = RUN / "d444_pass6_appendix_i_sigqek_extended_profile_result.json"
MANIFEST_TSV = RUN / "d444_pass6_artifact_manifest.tsv"
NODE_CARD = NODE_DIR / "d444_node_i1_sigqek_extended_profile.md"

APPENDIX_I_SEED = "appendix_i_endogenous_qe_source_seed"
SIGQEK = "sig_qe_k"
VALUES = [
    ("official_5pct", 0.089),
    ("official_mode", 0.125),
    ("official_mean", 0.128),
    ("d433_current", 0.15936270591999993),
    ("official_95pct", 0.162),
    ("outside_0p175", 0.175),
    ("outside_0p190", 0.190),
    ("outside_0p220", 0.220),
    ("outside_0p260", 0.260),
    ("outside_0p320", 0.320),
    ("outside_0p400", 0.400),
    ("outside_0p550", 0.550),
    ("outside_0p750", 0.750),
    ("outside_0p950", 0.950),
]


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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def load_candidate(path: Path) -> tuple[list[str], np.ndarray]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def seed_for(d309: Any) -> dict[str, Any]:
    for seed in d309.SEEDS:
        if seed["seed"] == APPENDIX_I_SEED:
            return seed
    raise KeyError(APPENDIX_I_SEED)


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/d444_i6_mpl")
    os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/d444_i6_numba")
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d309 = load_module(D309_SCRIPT, "d444_i6_d309")
    d309.RUN = RUN
    mod, loaded = d309.setup_model(seed_for(d309))
    names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    cand_names, base_vec = load_candidate(D433_CANDIDATE)
    if names != cand_names:
        raise RuntimeError("D433 candidate name order mismatch")
    idx = names.index(SIGQEK)
    bounds = d309.bounds_for(mod, len(names))
    lower, upper = bounds[idx]
    rows: list[dict[str, Any]] = []
    for tag, value in VALUES:
        vec = base_vec.copy()
        vec[idx] = value
        bound_ok = (not math.isfinite(lower) or value > lower) and (not math.isfinite(upper) or value < upper)
        if bound_ok:
            comp = d309.evaluate_components(mod, vec)
        else:
            comp = {"lprior": math.nan, "llike": math.nan, "lprob": math.nan, "all_finite": False, "error": "bound_rejected"}
        region = "inside_printed_interval" if 0.089 <= value <= 0.162 else "outside_printed_interval"
        rows.append(
            {
                "tag": tag,
                "sig_qe_k": value,
                "region": region,
                "bound_ok": bound_ok,
                "loaded_rows": int(loaded.shape[0]) if hasattr(loaded, "shape") else "",
                "lprior": comp["lprior"],
                "llike": comp["llike"],
                "lprob": comp["lprob"],
                "all_finite": comp["all_finite"],
                "error": comp["error"],
            }
        )
    finite = [row for row in rows if row["all_finite"]]
    inside = [row for row in finite if row["region"] == "inside_printed_interval"]
    outside = [row for row in finite if row["region"] == "outside_printed_interval"]
    best_inside = max(inside, key=lambda row: float(row["lprob"])) if inside else None
    best_outside = max(outside, key=lambda row: float(row["lprob"])) if outside else None
    best_overall = max(finite, key=lambda row: float(row["lprob"])) if finite else None
    for row in rows:
        if best_inside and row["all_finite"]:
            row["gain_vs_best_inside_lprob"] = float(row["lprob"]) - float(best_inside["lprob"])
            row["gain_vs_best_inside_llike"] = float(row["llike"]) - float(best_inside["llike"])
            row["gain_vs_best_inside_lprior"] = float(row["lprior"]) - float(best_inside["lprior"])
        else:
            row["gain_vs_best_inside_lprob"] = ""
            row["gain_vs_best_inside_llike"] = ""
            row["gain_vs_best_inside_lprior"] = ""
    if best_inside and best_outside:
        lprob_gap = float(best_outside["lprob"]) - float(best_inside["lprob"])
        llike_gap = float(best_outside["llike"]) - float(best_inside["llike"])
        lprior_gap = float(best_outside["lprior"]) - float(best_inside["lprior"])
    else:
        lprob_gap = llike_gap = lprior_gap = math.nan
    if math.isfinite(lprob_gap) and lprob_gap > 2.0 and math.isfinite(llike_gap) and llike_gap > abs(lprior_gap):
        classification = "likelihood_driven_source_interval_tension"
        next_action = "Profile gain outside Table I.3 interval is mainly likelihood-driven; inspect shock-unit/posterior-output route and keep best-outside candidate as a conjectural alternative."
    elif math.isfinite(lprob_gap) and lprob_gap > 2.0:
        classification = "prior_or_transform_sensitive_source_interval_tension"
        next_action = "Profile gain outside Table I.3 interval is material but prior/transform contribution is important; inspect parameter transform and table reporting."
    else:
        classification = "source_interval_candidate_sufficient_under_profile"
        next_action = "Printed interval is not dominated by extended profile; source-interval candidate can be used."
    summary_rows = [
        {
            "classification": classification,
            "best_inside_tag": best_inside.get("tag") if best_inside else "",
            "best_inside_sig_qe_k": best_inside.get("sig_qe_k") if best_inside else "",
            "best_inside_lprob": best_inside.get("lprob") if best_inside else "",
            "best_outside_tag": best_outside.get("tag") if best_outside else "",
            "best_outside_sig_qe_k": best_outside.get("sig_qe_k") if best_outside else "",
            "best_outside_lprob": best_outside.get("lprob") if best_outside else "",
            "outside_minus_inside_lprob": lprob_gap,
            "outside_minus_inside_llike": llike_gap,
            "outside_minus_inside_lprior": lprior_gap,
            "best_overall_tag": best_overall.get("tag") if best_overall else "",
            "best_overall_sig_qe_k": best_overall.get("sig_qe_k") if best_overall else "",
            "next_action": next_action,
            "nonclaim": "extended one-dimensional profile only; not posterior/table/figure replication or paper-error claim",
        }
    ]
    status_rows = [
        {
            "node": "I1_sig_qe_k_transform_constraint",
            "lane": "I",
            "status": classification,
            "evidence": rel(PROFILE_TSV),
            "next_action": next_action,
            "nonclaim": "not a paper-error claim; not Appendix I posterior replication",
        }
    ]
    write_tsv(
        PROFILE_TSV,
        rows,
        [
            "tag",
            "sig_qe_k",
            "region",
            "bound_ok",
            "loaded_rows",
            "lprior",
            "llike",
            "lprob",
            "all_finite",
            "gain_vs_best_inside_lprob",
            "gain_vs_best_inside_llike",
            "gain_vs_best_inside_lprior",
            "error",
        ],
    )
    write_tsv(SUMMARY_TSV, summary_rows, ["classification", "best_inside_tag", "best_inside_sig_qe_k", "best_inside_lprob", "best_outside_tag", "best_outside_sig_qe_k", "best_outside_lprob", "outside_minus_inside_lprob", "outside_minus_inside_llike", "outside_minus_inside_lprior", "best_overall_tag", "best_overall_sig_qe_k", "next_action", "nonclaim"])
    write_tsv(NODE_STATUS_TSV, status_rows, ["node", "lane", "status", "evidence", "next_action", "nonclaim"])
    NODE_CARD.write_text(
        f"""# D444 Node I1: Sigma-QE-K Extended Profile

Classification: `{classification}`

The extended one-dimensional profile uses the D433 Appendix I candidate vector
and varies only `sig_qe_k`. It separates prior and likelihood contributions.

Best inside printed Table I.3 interval: `{best_inside}`.

Best outside printed interval: `{best_outside}`.

Next action: {next_action}

Nonclaim: no Appendix I posterior/table/figure replication and no paper-error
claim.
""",
        encoding="utf-8",
    )
    result = {
        "verdict": "D444_PASS6_APPENDIX_I_SIGQEK_EXTENDED_PROFILE",
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "classification": classification,
        "summary": summary_rows[0],
        "profile_rows": len(rows),
        "node_status": status_rows,
        "nonclaims": ["not_exact_appendix_i_replication", "not_posterior", "not_table_or_figure_replication", "not_paper_error", "not_goal_complete"],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    manifest_rows = []
    for path in [Path(__file__), PROFILE_TSV, SUMMARY_TSV, NODE_STATUS_TSV, NODE_CARD, RESULT_JSON, D309_SCRIPT, D433_CANDIDATE, D434_CANDIDATE]:
        if path.exists():
            manifest_rows.append({"artifact": rel(path), "sha256": sha256(path), "bytes": path.stat().st_size})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "sha256", "bytes"])
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 6

- Ran Appendix I `sig_qe_k` extended profile from 0.089 to 0.95.
- Classification: `{classification}`.
- Evidence: `{rel(PROFILE_TSV)}` and `{rel(SUMMARY_TSV)}`.
- Goal status: still active; this is profile evidence, not Appendix I posterior/output replication.
"""
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
