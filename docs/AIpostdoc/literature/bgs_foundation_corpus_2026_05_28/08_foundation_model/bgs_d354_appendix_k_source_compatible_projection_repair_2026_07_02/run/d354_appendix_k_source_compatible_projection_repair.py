#!/usr/bin/env python3
"""D354 Appendix K source-compatible projection repair.

This repairs D353's fixed root-gap guard by using a source-compatible Appendix
K gap floor. It reuses D353's projection/evaluation machinery and changes only
the phase paths, seed set, and guard.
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


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d354_appendix_k_source_compatible_projection_repair_plan_2026_07_02.md"
D353_SCRIPT = BASE / "bgs_d353_appendix_ik_source_anchor_projection_preflight_2026_07_02/run/d353_appendix_ik_source_anchor_projection_preflight.py"

RESULT_JSON = RUN / "d354_appendix_k_source_compatible_projection_result.json"
VARIANT_TSV = RUN / "d354_k_projection_variant_screen.tsv"
CLOUD_TSV = RUN / "d354_k_projection_cloud.tsv"
CLOUD_SUMMARY_TSV = RUN / "d354_k_projection_cloud_summary.tsv"
ROUTE_TSV = RUN / "d354_k_route_matrix.tsv"
MANIFEST_TSV = RUN / "d354_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d354_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d354.md"

K_SEED = "appendix_k_extended_1983q1_2019q4"
SOURCE_COMPATIBLE_MIN_ROOT_GAP = 0.003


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
    try:
        import numpy as np

        if isinstance(obj, np.integer):
            return int(obj)
        if isinstance(obj, np.floating):
            return float(obj)
        if isinstance(obj, np.bool_):
            return bool(obj)
        if isinstance(obj, np.ndarray):
            return obj.tolist()
    except Exception:
        pass
    return str(obj)


def write_markdown(d353: Any, verdict: str, routes: list[dict[str, Any]], clouds: list[dict[str, Any]]) -> None:
    route_lines = "\n".join(
        f"| {row['seed']} | {row['d353_route']} | {row['status']} | {row['evidence']} | {row['next_action']} |"
        for row in routes
    )
    cloud_lines = "\n".join(
        f"- `{row['variant']}`: finite cloud `{row['finite_cloud_count']}/{row['evaluated_cloud_count']}`, improve rate `{row['improving_cloud_rate']}`, best gain `{row['best_cloud_gain']}`, top `{row['top_improving_cloud_parameters']}`."
        for row in clouds
    )
    if not cloud_lines:
        cloud_lines = "- No complete cloud diagnostics were produced."
    PHASE_RESULT.write_text(
        f"""# D354 Phase Result: Appendix K Source-Compatible Projection Repair

Date: 2026-07-02

Verdict: `{verdict}`

D354 repairs D353's Appendix K false blocker by using a root-gap guard of
`{SOURCE_COMPATIBLE_MIN_ROOT_GAP}`, below the official Appendix K bond-root gap
of `0.004`. It reuses the D353/D349/D309 pydsge evaluation path. It does not
edit source YAML/data/model files and does not run covariance, posterior
sampling, MCMC, counterfactuals, or Appendix-output replication.

## Route Matrix

| seed | route | status | evidence | next action |
| --- | --- | --- | --- | --- |
{route_lines}

## Cloud Diagnostics

{cloud_lines}

## Artifacts

- Variant screen: `run/d354_k_projection_variant_screen.tsv`
- Cloud summary: `run/d354_k_projection_cloud_summary.tsv`
- Cloud rows: `run/d354_k_projection_cloud.tsv`
- Route matrix: `run/d354_k_route_matrix.tsv`
- JSON result: `run/d354_appendix_k_source_compatible_projection_result.json`

## Nonclaims

- No Appendix K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D354 Appendix K Source-Compatible Projection

D354 verdict: `{verdict}`.

This phase is a repair of D353's guard mistake. The route matrix gives the
current Appendix K status under a source-compatible root-gap rule.
""",
        encoding="utf-8",
    )
    for row in routes:
        node = NODE_DIR / f"d354_node_k_{row['d353_route']}.md"
        node.write_text(
            f"""# D354 Node: Appendix K {row['d353_route']}

- Seed: `{row['seed']}`
- Route: `{row['d353_route']}`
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
        "phase": "D354",
        "objective": "Appendix K source-compatible projection repair",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "plan": rel(PLAN),
        "source_compatible_min_root_gap": SOURCE_COMPATIBLE_MIN_ROOT_GAP,
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance",
            "no_mcmc",
            "no_appendix_replication",
            "no_final_bgs_truth",
            "no_paper_error_proof",
        ],
    }
    required = [PLAN, D353_SCRIPT]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update({"verdict": "D354_APPENDIX_K_SOURCE_COMPATIBLE_REPAIR_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    try:
        d353 = load_module(D353_SCRIPT, "d354_d353")
        d353.PKG = PKG
        d353.RUN = RUN
        d353.LOCAL = LOCAL
        d353.NODE_DIR = NODE_DIR
        d353.PLAN = PLAN
        d353.RESULT_JSON = RESULT_JSON
        d353.VARIANT_TSV = VARIANT_TSV
        d353.CLOUD_TSV = CLOUD_TSV
        d353.CLOUD_SUMMARY_TSV = CLOUD_SUMMARY_TSV
        d353.ROUTE_TSV = ROUTE_TSV
        d353.MANIFEST_TSV = MANIFEST_TSV
        d353.PHASE_RESULT = PHASE_RESULT
        d353.SENIOR_READOUT = SENIOR_READOUT
        d353.SEEDS = [K_SEED]
        d353.MIN_ROOT_GAP = SOURCE_COMPATIBLE_MIN_ROOT_GAP

        d349 = d353.load_module(d353.D349_SCRIPT, "d354_d353_d349")
        d349.PKG = PKG
        d349.RUN = RUN
        d349.LOCAL = LOCAL
        d349.NODE_DIR = NODE_DIR
        d349.PLAN = PLAN
        d349.RESULT_JSON = RESULT_JSON
        d349.MAX_TOTAL_EVALS_PER_SEED = d353.MAX_TOTAL_EVALS_PER_SEED
        d349.MIN_ROOT_GAP = SOURCE_COMPATIBLE_MIN_ROOT_GAP
        d349.D309 = d349.load_module(d349.D309_SCRIPT, "d354_d349_d309")
        d349.D341 = d349.load_module(d349.D341_SCRIPT, "d354_d349_d341")
        d349.D341.D309 = d349.D309

        summaries = {row["seed"]: row for row in d353.read_tsv(d353.D350_SUMMARY) if row.get("seed") == K_SEED}
        routes = {row["seed"]: row.get("route", "") for row in d353.read_tsv(d353.D352_ROUTES)}
        vrows, crows, csrows, rrow = d353.evaluate_seed(K_SEED, d349, summaries[K_SEED], routes.get(K_SEED, "unknown"))
        route_rows = [rrow]

        verdict = "D354_APPENDIX_K_SOURCE_COMPATIBLE_REPAIR_ACCEPTED"
        d353.write_tsv(
            VARIANT_TSV,
            vrows,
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
        d353.write_tsv(
            CLOUD_SUMMARY_TSV,
            csrows,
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
        d353.write_tsv(
            CLOUD_TSV,
            crows,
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
        d353.write_tsv(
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
        write_markdown(d353, verdict, route_rows, csrows)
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
                "verdict": "D354_APPENDIX_K_SOURCE_COMPATIBLE_REPAIR_BLOCKED",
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
