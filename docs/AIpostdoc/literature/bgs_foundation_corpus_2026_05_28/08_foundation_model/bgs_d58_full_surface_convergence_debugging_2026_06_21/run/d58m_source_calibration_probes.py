#!/usr/bin/env python3
"""Build D58-M fixed source-calibration replacement probes."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
RUN = PACKAGE / "run"
YAML = ROOT / (
    "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/"
    "03_code_and_replication_sources/bgs_rnk_exo.yaml"
)

BASE_ID = "d58k_w48_lcbl_low_pac050_m4cov"

PROBES = {
    "phi_y_source0125": {
        "assignments": {"phi_y": 0.125},
        "source_lines": ["phi_y   : 0.125", "phi_y   : [normal,0.125,0.05]"],
        "rationale": "Replace D56H boundary/mode phi_y freeze with source calibration while keeping phi_y fixed.",
    },
    "lev_source2": {
        "assignments": {"LEV": 2.0},
        "source_lines": ["LEV : 2.00", "LEV     : [normal,3.0,1.]"],
        "rationale": "Replace D56H mode LEV freeze with source calibration while keeping LEV fixed.",
    },
    "lcbl_source2": {
        "assignments": {"lamb_cbl": 2.0},
        "source_lines": ["lamb_cbl  : 2", "lamb_cbl: [gamma,3.0,3.0]"],
        "rationale": "Replace D58 lower-bound lamb_cbl diagnostic fixed value with source calibration.",
    },
    "pac_source1": {
        "assignments": {"pac": 1.0},
        "source_lines": ["pac     : 1", "pac     : [gamma,2.0,4.0]"],
        "rationale": "Replace D58 fixed pac=0.50 diagnostic value with source GK calibration pac=1.",
    },
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replace_assignment(text: str, name: str, value: float, note: str) -> str:
    pattern = rf"{name}[ \t]*=[ \t]*[-+0-9.eE]+;[ \t]*(?://[^\n]*)?"
    repl = f"{name} = {value:.16g}; // {note}"
    text, count = re.subn(pattern, repl, text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one assignment replacement for {name}; got {count}")
    return text


def replace_estimation(text: str, variant_id: str) -> str:
    new_estimation = (
        f"estimation(mode_file='{variant_id}_start_mode', datafile='BGS_est_data_d58.csv', "
        "first_obs=1, nobs=187, mode_compute=4, mh_replic=0, mh_nblocks=1, "
        "mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, "
        "sub_draws=0, nodisplay, nograph, nodiagnostic);"
    )
    text, count = re.subn(r"estimation\(.*?\);", new_estimation, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation replacement; got {count}")
    return text


def source_witness(lines: list[str]) -> list[str]:
    yaml_lines = YAML.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    for needle in lines:
        for lineno, line in enumerate(yaml_lines, start=1):
            if needle in line:
                out.append(f"{lineno}: {line}")
                break
        else:
            out.append(f"MISSING: {needle}")
    return out


def write_manifest(variant_id: str, manifest: dict[str, Any]) -> None:
    (RUN / f"{variant_id}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


def build_probe(probe_id: str, spec: dict[str, Any]) -> dict[str, Any]:
    variant_id = f"d58m_w48_{probe_id}_m4cov"
    source_mod = LOCAL / f"{BASE_ID}.mod"
    source_mode = LOCAL / f"{BASE_ID}_start_mode.mat"
    variant_mod = LOCAL / f"{variant_id}.mod"
    variant_mode = LOCAL / f"{variant_id}_start_mode.mat"
    text = source_mod.read_text(encoding="utf-8").replace(BASE_ID, variant_id)
    for name, value in spec["assignments"].items():
        text = replace_assignment(
            text,
            name,
            float(value),
            f"D58-M fixed source-calibration probe from {BASE_ID}",
        )
    text = replace_estimation(text, variant_id)
    variant_mod.write_text(text, encoding="utf-8")
    shutil.copy2(source_mode, variant_mode)
    manifest = {
        "variant_id": variant_id,
        "source_id": BASE_ID,
        "probe_id": probe_id,
        "assignment_changes": spec["assignments"],
        "source_witness": source_witness(spec["source_lines"]),
        "scientific_rationale": spec["rationale"],
        "source_mod": str(source_mod.relative_to(ROOT)),
        "variant_mod": str(variant_mod.relative_to(ROOT)),
        "source_mode": str(source_mode.relative_to(ROOT)),
        "variant_start_mode": str(variant_mode.relative_to(ROOT)),
        "source_mod_sha256": sha256(source_mod),
        "variant_mod_sha256": sha256(variant_mod),
        "variant_start_mode_sha256": sha256(variant_mode),
        "non_claim": "D58-M fixed-calibration bridge probe only; no posterior/convergence/final BGS claim.",
    }
    write_manifest(variant_id, manifest)
    return manifest


def write_witness(manifests: list[dict[str, Any]]) -> None:
    text = """# D58-M Source-Calibration Probe Witness

Date: 2026-06-21

## Purpose

D58-M asks whether the reduced D58-K bridge can replace diagnostic fixed values
with source calibrations while preserving finite/PD mode/covariance.

## Probes

| variant | assignment changes | source witness | rationale |
| --- | --- | --- | --- |
"""
    for item in manifests:
        text += (
            f"| `{item['variant_id']}` | {item['assignment_changes']} | "
            f"{item['source_witness']} | {item['scientific_rationale']} |\n"
        )
    text += """
## Non-Claims

These probes keep the active parameter count at 48. A passing probe would only
improve the source-grounding of the reduced diagnostic bridge. It would not
restore the full 54-dimensional pydsge surface or certify posterior validity.
"""
    (PACKAGE / "d58m_source_calibration_probe_witness.md").write_text(text, encoding="utf-8")


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    manifests = [build_probe(probe_id, spec) for probe_id, spec in PROBES.items()]
    write_witness(manifests)
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D58-M fixed source-calibration replacement probes. | `d58m_source_calibration_probe_witness.md`, `run/d58m_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps({"variants": [item["variant_id"] for item in manifests]}, indent=2))


if __name__ == "__main__":
    main()
