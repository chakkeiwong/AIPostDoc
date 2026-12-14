#!/usr/bin/env python3
"""D270 exact sampler-backed table route for BGS.

This script is deliberately package-local. It copies the already captured
author meta/res objects into the D270 output directory, inspects the
author-listed sampler HDF file, and then attempts the author
`DSGE.load(...).mcmc_summary()` route used by `estimation_summary.py`.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import time
import traceback
import types
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUT = PKG / "output"

D140_OUT = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/output"
META_SRC = D140_OUT / "bgs_final0_meta.npz"
RES_SRC = D140_OUT / "bgs_final0_res.npz"

META = OUT / "bgs_final0_meta.npz"
RES = OUT / "bgs_final0_res.npz"
SAMPLER = OUT / "bgs_final0_sampler.h5"

RESULT_JSON = RUN / "d270_sampler_table_route_result.json"
HDF_TSV = RUN / "d270_sampler_hdf_inventory.tsv"
SUMMARY_TSV = RUN / "d270_mcmc_summary.tsv"
SUMMARY_TXT = RUN / "d270_mcmc_summary_stdout.txt"
MANIFEST_TSV = RUN / "d270_sampler_manifest.tsv"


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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or f"UNKNOWN:{proc.stderr.strip()}"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def copy_inputs() -> list[dict[str, Any]]:
    OUT.mkdir(parents=True, exist_ok=True)
    copied: list[dict[str, Any]] = []
    for src, dst, role in [(META_SRC, META, "author_meta"), (RES_SRC, RES, "author_res")]:
        if not src.exists():
            copied.append({"role": role, "src": rel(src), "dst": rel(dst), "status": "MISSING_SOURCE"})
            continue
        if not dst.exists() or sha256(src) != sha256(dst):
            shutil.copy2(src, dst)
        copied.append(
            {
                "role": role,
                "src": rel(src),
                "dst": rel(dst),
                "status": "OK",
                "size_bytes": dst.stat().st_size,
                "sha256": sha256(dst),
            }
        )
    return copied


def inspect_hdf() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if not SAMPLER.exists():
        rows.append({"path": rel(SAMPLER), "object_type": "missing", "shape": "", "dtype": "", "size": ""})
        return rows

    with h5py.File(SAMPLER, "r") as handle:
        def visitor(name: str, obj: Any) -> None:
            if isinstance(obj, h5py.Dataset):
                shape = "x".join(str(v) for v in obj.shape)
                size = int(np.prod(obj.shape)) if obj.shape else 1
                rows.append(
                    {
                        "path": name,
                        "object_type": "dataset",
                        "shape": shape,
                        "dtype": str(obj.dtype),
                        "size": size,
                    }
                )
            else:
                rows.append({"path": name, "object_type": "group", "shape": "", "dtype": "", "size": ""})

        handle.visititems(visitor)

    return rows


def attempt_author_summary() -> dict[str, Any]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)

    # Historical pydsge 0.1.0 imports grgrlib.core, while the installed
    # grgrlib 0.1.3 exposes the same helpers from grgrlib.generic.
    import grgrlib
    from grgrlib.generic import map2arr, timeprint

    core = types.ModuleType("grgrlib.core")
    core.map2arr = map2arr
    core.timeprint = timeprint
    sys.modules.setdefault("grgrlib.core", core)
    setattr(grgrlib, "core", core)

    from pydsge import DSGE

    mod0 = DSGE.load(META, force_parse=False)
    mod0.path = str(OUT)
    mod0.name = "bgs_final0"

    captured: list[str] = []

    def capture(obj: Any) -> None:
        captured.append(str(obj))

    result: dict[str, Any] = {}
    started = time.time()
    summary_df = mod0.mcmc_summary(out=capture, verbose=True)
    result["summary_status"] = "OK"
    result["elapsed_seconds"] = time.time() - started
    result["summary_shape"] = list(summary_df.shape)
    result["summary_columns"] = [str(c) for c in summary_df.columns]
    result["summary_index"] = [str(i) for i in summary_df.index]
    SUMMARY_TXT.write_text("\n".join(captured) + "\n", encoding="utf-8")
    summary_df.to_csv(SUMMARY_TSV, sep="\t")
    result["summary_tsv"] = rel(SUMMARY_TSV)
    result["summary_stdout"] = rel(SUMMARY_TXT)
    return result


def main() -> None:
    result: dict[str, Any] = {
        "git_commit": git_commit(),
        "python": sys.version,
        "platform": platform.platform(),
        "script": rel(Path(__file__)),
        "package": rel(PKG),
        "sampler_path": rel(SAMPLER),
        "expected_sampler_size_bytes": 445401808,
    }
    try:
        manifest = copy_inputs()
        if SAMPLER.exists():
            manifest.append(
                {
                    "role": "author_sampler",
                    "src": "http://gregorboehl.com/data/bgs_final0_sampler.h5",
                    "dst": rel(SAMPLER),
                    "status": "OK",
                    "size_bytes": SAMPLER.stat().st_size,
                    "sha256": sha256(SAMPLER),
                }
            )
        else:
            manifest.append(
                {
                    "role": "author_sampler",
                    "src": "http://gregorboehl.com/data/bgs_final0_sampler.h5",
                    "dst": rel(SAMPLER),
                    "status": "MISSING_LOCAL",
                }
            )
        write_tsv(MANIFEST_TSV, manifest, ["role", "src", "dst", "status", "size_bytes", "sha256"])
        result["manifest_tsv"] = rel(MANIFEST_TSV)
        result["manifest"] = manifest

        if not SAMPLER.exists():
            result["overall"] = "BLOCKED_MISSING_SAMPLER"
            RESULT_JSON.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
            print(json.dumps(result, indent=2, default=str))
            return
        if SAMPLER.stat().st_size != 445401808:
            result["overall"] = "BLOCKED_INCOMPLETE_SAMPLER"
            RESULT_JSON.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
            print(json.dumps(result, indent=2, default=str))
            return

        hdf_rows = inspect_hdf()
        write_tsv(HDF_TSV, hdf_rows, ["path", "object_type", "shape", "dtype", "size"])
        result["hdf_inventory_tsv"] = rel(HDF_TSV)
        result["hdf_dataset_count"] = sum(1 for row in hdf_rows if row["object_type"] == "dataset")
        result["hdf_group_count"] = sum(1 for row in hdf_rows if row["object_type"] == "group")

        summary_result = attempt_author_summary()
        result.update(summary_result)
        result["overall"] = "PASS_EXACT_AUTHOR_MCMC_SUMMARY_ROUTE"
    except Exception as exc:
        result["overall"] = "BLOCKED_AUTHOR_MCMC_SUMMARY_EXCEPTION"
        result["exception_type"] = type(exc).__name__
        result["exception"] = str(exc)
        result["traceback"] = traceback.format_exc()

    RESULT_JSON.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
