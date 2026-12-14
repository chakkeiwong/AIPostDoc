#!/usr/bin/env python3
"""Create short D56F MH mechanics confirmation variants from accepted mode files."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"


SPECS = [
    {
        "variant_id": "d56f_dynamic_freeze_both_warm50_mh40",
        "base": LOCAL / "d56f_dynamic_freeze_both_warm50_mode5.mod",
        "mode_file": "d56f_dynamic_freeze_both_warm50_mode5/Output/d56f_dynamic_freeze_both_warm50_mode5_mode",
        "role": "short mechanics confirmation for accepted reduced dynamic mode",
    },
    {
        "variant_id": "d56f_dynamic_parafunc_warm52_mh40",
        "base": LOCAL / "d56f_dynamic_parafunc_warm52_mode5.mod",
        "mode_file": "d56f_dynamic_parafunc_warm52_mode5/Output/d56f_dynamic_parafunc_warm52_mode5_mode",
        "role": "short mechanics confirmation for accepted full dynamic mode",
    },
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def make_variant(spec: dict[str, str | Path]) -> dict[str, str]:
    variant_id = str(spec["variant_id"])
    base = Path(spec["base"])
    mode_file = str(spec["mode_file"])
    out_path = LOCAL / f"{variant_id}.mod"
    text = base.read_text(encoding="utf-8")
    text = text.replace(base.stem, variant_id)
    text = text.replace("mode_compute=5", "mode_compute=0")
    text = text.replace("mh_replic=0", "mh_replic=40")
    text = text.replace("cova_compute=1", "cova_compute=1")
    text = reinsert_mode_file(text, mode_file)
    out_path.write_text(text, encoding="utf-8")
    return {
        "variant_id": variant_id,
        "path": str(out_path.relative_to(ROOT)),
        "base": str(base.relative_to(ROOT)),
        "mode_file": mode_file,
        "base_sha256": sha256(base),
        "variant_sha256": sha256(out_path),
        "role": str(spec["role"]),
    }


def reinsert_mode_file(text: str, mode_file: str) -> str:
    # Warm-start mode5 files already contain a mode_file option for the start
    # scaffold. For confirmation, replace it with the completed Dynare mode.
    marker = "estimation(mode_file='"
    if marker not in text:
        return text.replace("estimation(datafile=", f"estimation(mode_file='{mode_file}', datafile=")
    before, rest = text.split(marker, 1)
    _old_mode, after = rest.split("', datafile=", 1)
    return before + marker + mode_file + "', datafile=" + after


def main() -> None:
    rows = [make_variant(spec) for spec in SPECS]
    (PACKAGE / "run/d56f_mechanics_confirmation_manifest.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    header = ["variant_id", "path", "base", "mode_file", "variant_sha256", "role"]
    lines = ["\t".join(header)]
    for row in rows:
        lines.append("\t".join(row[key] for key in header))
    (PACKAGE / "run/d56f_mechanics_confirmation_manifest.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
