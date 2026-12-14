#!/usr/bin/env python3
"""Create D58 tiny mechanics variants from a finite/PD mode artifact."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-id", required=True)
    parser.add_argument("--variant-id", required=True)
    parser.add_argument("--cova-compute", default="1")
    args = parser.parse_args()

    source_mod = LOCAL / f"{args.source_id}.mod"
    variant_mod = LOCAL / f"{args.variant_id}.mod"
    if not source_mod.exists():
        raise SystemExit(f"source mod not found: {source_mod}")
    text = source_mod.read_text(encoding="utf-8")
    text = text.replace(args.source_id, args.variant_id)
    text = text.replace(
        "D58 reduced-retune fixed from one-by-one diagnostic",
        "D58 reduced-retune fixed from one-by-one diagnostic; MH40 mechanics confirmation",
    )
    mode_file_stem = f"{args.source_id}/Output/{args.source_id}_mode"
    new_estimation = (
        f"estimation(mode_file='{mode_file_stem}', datafile='BGS_est_data_d58.csv', "
        "first_obs=1, nobs=187, mode_compute=0, mh_replic=40, mh_nblocks=1, "
        "mh_drop=0, mh_jscale=0.05, "
        f"cova_compute={args.cova_compute}, lik_init=2, prefilter=0, sub_draws=0, "
        "nodisplay, nograph, nodiagnostic);"
    )
    text, replacements = re.subn(r"estimation\(.*?\);", new_estimation, text, count=1, flags=re.S)
    if replacements != 1:
        raise SystemExit(f"expected one estimation replacement, found {replacements}")
    variant_mod.write_text(text, encoding="utf-8")

    manifest = {
        "variant_id": args.variant_id,
        "source_id": args.source_id,
        "source_mod": str(source_mod.relative_to(ROOT)),
        "variant_mod": str(variant_mod.relative_to(ROOT)),
        "mode_file_stem": mode_file_stem,
        "mh_replic": 40,
        "cova_compute": args.cova_compute,
        "source_mod_sha256": sha256(source_mod),
        "variant_mod_sha256": sha256(variant_mod),
        "non_claim": "Tiny mechanics variant only; no posterior validity/convergence/final BGS claim.",
    }
    (PACKAGE / "run" / f"{args.variant_id}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (PACKAGE / "run" / f"{args.variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + f"| 2026-06-21 build | Built MH40 mechanics variant `{args.variant_id}` from `{args.source_id}`. | `run/{args.variant_id}_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
