#!/usr/bin/env python3
"""Create D56F mode-5 variants initialized from package-local warm-start files."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"


SPECS = [
    {
        "variant_id": "d56f_dynamic_parafunc_warm52_mode5",
        "base": LOCAL / "d56f_dynamic_parafunc_mode5.mod",
        "start_mode": "d56f_dynamic_parafunc_warm52_start_mode",
        "role": "full 52-parameter dynamic bridge mode5 initialized from partial optimizer log",
    },
    {
        "variant_id": "d56f_dynamic_freeze_both_warm50_mode5",
        "base": LOCAL / "d56f_dynamic_freeze_both_mode5.mod",
        "start_mode": "d56f_dynamic_freeze_both_warm50_start_mode",
        "role": "reduced 50-parameter dynamic freeze-both mode5 initialized from partial optimizer log",
    },
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def make_variant(spec: dict[str, str | Path]) -> dict[str, str]:
    variant_id = str(spec["variant_id"])
    base = Path(spec["base"])
    start_mode = str(spec["start_mode"])
    out_path = LOCAL / f"{variant_id}.mod"
    text = base.read_text(encoding="utf-8")
    old_name = base.stem
    text = text.replace(old_name, variant_id)
    text = text.replace(
        "estimation(datafile=",
        f"estimation(mode_file='{start_mode}', datafile=",
    )
    text = text.replace(
        "// Real mode/covariance protocol only; this does not certify a production Dynare posterior surface.",
        (
            "// Real mode/covariance protocol only; this does not certify a production Dynare posterior surface.\n"
            f"// D56F warm-start diagnostic: initialized from {start_mode}.mat; start Hessian is not covariance evidence."
        ),
    )
    out_path.write_text(text, encoding="utf-8")
    return {
        "variant_id": variant_id,
        "path": str(out_path.relative_to(ROOT)),
        "base": str(base.relative_to(ROOT)),
        "start_mode": start_mode,
        "base_sha256": sha256(base),
        "variant_sha256": sha256(out_path),
        "start_mode_sha256": sha256(LOCAL / f"{start_mode}.mat"),
        "role": str(spec["role"]),
    }


def main() -> None:
    rows = [make_variant(spec) for spec in SPECS]
    (PACKAGE / "run/d56f_warm_start_variant_manifest.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    header = ["variant_id", "path", "base", "start_mode", "variant_sha256", "start_mode_sha256", "role"]
    lines = ["\t".join(header)]
    for row in rows:
        lines.append("\t".join(row[key] for key in header))
    (PACKAGE / "run/d56f_warm_start_variant_manifest.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
