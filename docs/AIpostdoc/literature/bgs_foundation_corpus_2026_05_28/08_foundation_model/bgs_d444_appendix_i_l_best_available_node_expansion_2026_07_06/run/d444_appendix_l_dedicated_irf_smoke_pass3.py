#!/usr/bin/env python3
"""D444 pass 3: Appendix L dedicated IRF/model-load smoke.

This reuses the D419/D404 Appendix L setup path instead of the D309 I/J/K
loader. It tests whether the best finite Appendix L conjectural variants can
produce deterministic small-shock IRFs.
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
OUT = PKG / "local_outputs"

D404_SCRIPT = BASE / "bgs_d404_appendix_l_source_preferred_mode_readiness_2026_07_04/run/d404_appendix_l_source_preferred_mode_readiness.py"
D419_YAML_DIR = BASE / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/local_inputs"
D419_DATA = D419_YAML_DIR / "BGS_est_data_d419.csv"
D415_CANDIDATE = BASE / "bgs_d415_appendix_l_boundary_plateau_classifier_2026_07_04/local_outputs/d415_appendix_l_candidate.json"
D419_RANKING = PKG / "run/d444_appendix_l_contract_variant_ranking.tsv"

RESULT_JSON = RUN / "d444_pass3_appendix_l_irf_smoke_result.json"
L_SMOKE = RUN / "d444_appendix_l_irf_smoke.tsv"
NODE_STATUS = RUN / "d444_pass3_node_status.tsv"
MANIFEST = RUN / "d444_pass3_artifact_manifest.tsv"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"

SHOCKS = ["e_qe_k", "e_qe_b", "e_cbl", "e_r"]
VARIANTS = ["scale_0050", "scale_0150", "scale0050_stab_t05_g05"]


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


def setup_variant(d404: Any, variant: str):
    yaml_path = D419_YAML_DIR / f"d419_{variant}.yaml"
    if not yaml_path.exists():
        raise FileNotFoundError(yaml_path)
    return d404.setup_model(yaml_path, D419_DATA)


def smoke_variant(d404: Any, variant: str, names: list[str], vector: np.ndarray) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    started = time.time()
    try:
        mod, _loaded, _obs_cov = setup_variant(d404, variant)
        prior_names = [str(x) for x in getattr(mod, "prior_names", [])]
        if prior_names and prior_names != names:
            rows.append(
                {
                    "variant": variant,
                    "shock": "",
                    "status": "prior_name_order_mismatch",
                    "details": f"prior_names={len(prior_names)} candidate_names={len(names)}",
                    "lprob": "",
                    "max_abs_irf": "",
                    "finite": "",
                    "array_path": "",
                    "seconds": round(time.time() - started, 3),
                    "nonclaim": "Appendix L setup smoke only",
                }
            )
            return rows
        comp = d404.evaluate_components(mod, vector)
        for shock in SHOCKS:
            try:
                if not comp["all_finite"]:
                    raise RuntimeError(f"candidate kernel not finite: {comp.get('error')}")
                irf = mod.irfs((shock, 0.01, 0), vector, T=16, linear=True, verbose=False)[0]
                arr = np.asarray(irf.to_numpy(), dtype=float)
                finite = bool(np.isfinite(arr).all())
                max_abs = float(np.nanmax(np.abs(arr))) if arr.size else math.nan
                array_path = RUN / f"d444_l_irf_smoke_{variant}_{shock}.npz"
                np.savez_compressed(
                    array_path,
                    irf=arr,
                    columns=np.asarray([str(col) for col in getattr(irf, "columns", [])], dtype=object),
                    variant=np.asarray([variant], dtype=object),
                    shock=np.asarray([shock], dtype=object),
                )
                rows.append(
                    {
                        "variant": variant,
                        "shock": shock,
                        "status": "appendix_l_candidate_irf_smoke_generated" if finite else "appendix_l_candidate_irf_nonfinite",
                        "details": f"lprob={comp['lprob']}; cols={','.join(str(c) for c in list(getattr(irf, 'columns', []))[:8])}",
                        "lprob": comp["lprob"],
                        "max_abs_irf": max_abs,
                        "finite": finite,
                        "array_path": rel(array_path),
                        "seconds": round(time.time() - started, 3),
                        "nonclaim": "deterministic small-shock Appendix L IRF smoke only; not Figures L.16-L.17 or posterior band",
                    }
                )
            except Exception as exc:  # noqa: BLE001
                rows.append(
                    {
                        "variant": variant,
                        "shock": shock,
                        "status": "appendix_l_candidate_irf_smoke_blocked",
                        "details": f"{type(exc).__name__}: {exc}",
                        "lprob": comp.get("lprob", ""),
                        "max_abs_irf": "",
                        "finite": "",
                        "array_path": "",
                        "seconds": round(time.time() - started, 3),
                        "nonclaim": "Appendix L IRF smoke only",
                    }
                )
    except Exception as exc:  # noqa: BLE001
        rows.append(
            {
                "variant": variant,
                "shock": "",
                "status": "appendix_l_model_setup_blocked",
                "details": f"{type(exc).__name__}: {exc} | {' | '.join(traceback.format_exc().splitlines()[-8:])}",
                "lprob": "",
                "max_abs_irf": "",
                "finite": "",
                "array_path": "",
                "seconds": round(time.time() - started, 3),
                "nonclaim": "Appendix L setup smoke only",
            }
        )
    return rows


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig_l"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache_l"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)

    d404 = load_module(D404_SCRIPT, "d444_d404_l")
    names, vector = load_candidate(D415_CANDIDATE)

    rows: list[dict[str, Any]] = []
    for variant in VARIANTS:
        rows.extend(smoke_variant(d404, variant, names, vector))

    write_tsv(
        L_SMOKE,
        rows,
        ["variant", "shock", "status", "details", "lprob", "max_abs_irf", "finite", "array_path", "seconds", "nonclaim"],
    )
    generated = [row for row in rows if row["status"] == "appendix_l_candidate_irf_smoke_generated"]
    blocked = [row for row in rows if "blocked" in row["status"]]
    status_rows = [
        {
            "node": "L3_borrower_counterfactual_template_adaptation",
            "lane": "L",
            "status": "candidate_output" if generated else "still_live_after_pass3",
            "evidence": rel(L_SMOKE),
            "next_action": f"{len(generated)} Appendix L deterministic IRF smokes generated; {len(blocked)} blocked shocks/variants remain for targeted repair or no-go classification",
        }
    ]
    write_tsv(NODE_STATUS, status_rows, ["node", "lane", "status", "evidence", "next_action"])

    result = {
        "verdict": "D444_PASS3_APPENDIX_L_IRF_SMOKE_GENERATED" if generated else "D444_PASS3_APPENDIX_L_IRF_SMOKE_BLOCKED",
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "rows": len(rows),
        "generated_count": len(generated),
        "blocked_count": len(blocked),
        "status_counts": {status: sum(1 for row in rows if row["status"] == status) for status in sorted({row["status"] for row in rows})},
        "node_status": status_rows,
        "nonclaims": [
            "not_exact_appendix_l_replication",
            "not_posterior_convergence",
            "not_figures_l16_l17_replication",
            "not_paper_error",
            "not_scientific_exhaustion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 3

- Ran dedicated Appendix L D419/D404 loader IRF smoke.
- Generated count: {len(generated)}; blocked count: {len(blocked)}.
- Result JSON: `{rel(RESULT_JSON)}`.
"""
        )
    write_tsv(
        MANIFEST,
        [
            {"path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() and path.is_file() else "", "size": path.stat().st_size if path.exists() and path.is_file() else ""}
            for path in [Path(__file__), RESULT_JSON, L_SMOKE, NODE_STATUS, D404_SCRIPT, D415_CANDIDATE, D419_RANKING]
        ],
        ["path", "exists", "sha256", "size"],
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
