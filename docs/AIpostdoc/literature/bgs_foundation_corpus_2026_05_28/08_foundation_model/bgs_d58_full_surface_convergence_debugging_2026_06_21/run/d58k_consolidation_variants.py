#!/usr/bin/env python3
"""Build D58-K package-local consolidation and active retest variants."""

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


RESTORE_ROWS = {
    "lamb_cbl": "lamb_cbl,3.0,0.1,20,GAMMA_PDF,3.0,3.0;",
    "pac": "pac,2.0,0.1,20,GAMMA_PDF,2.0,4.0;",
}

INSERT_AFTER = {
    "lamb_cbl": "LEV",
    "pac": "kap_tau",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replace_one(text: str, pattern: str, repl: str, *, flags: int = 0) -> str:
    text, count = re.subn(pattern, repl, text, count=1, flags=flags)
    if count != 1:
        raise RuntimeError(f"expected one replacement for pattern {pattern!r}; got {count}")
    return text


def set_assignment(text: str, name: str, value: float, note: str) -> str:
    return replace_one(
        text,
        rf"{name}[ \t]*=[ \t]*[-+0-9.eE]+;[ \t]*(?://[^\n]*)?",
        f"{name} = {value:.16g}; // {note}",
    )


def restore_estimated_row(text: str, name: str) -> str:
    row = RESTORE_ROWS[name]
    pattern = rf"// [^\n]*removed from estimated_params[^\n]*: {name},[^\n]*"
    text_new, count = re.subn(pattern, row, text, count=1)
    if count == 1:
        return text_new
    if count > 1:
        raise RuntimeError(f"expected at most one commented restore row for {name}; got {count}")

    lines = text.splitlines()
    in_block = False
    for idx, raw in enumerate(lines):
        line = raw.strip()
        if line == "estimated_params;":
            in_block = True
            continue
        if in_block and line == "end;":
            break
        if not in_block:
            continue
        if line.startswith(f"{name},"):
            raise RuntimeError(f"{name} already appears active in estimated_params")
        anchor = INSERT_AFTER[name]
        if line.startswith(f"{anchor},") or line.startswith(f"stderr {anchor},"):
            lines.insert(idx + 1, row)
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"could not restore or insert estimated_params row for {name}")


def with_estimation(text: str, variant_id: str) -> str:
    return replace_one(
        text,
        r"estimation\(.*?\);",
        (
            f"estimation(mode_file='{variant_id}_start_mode', datafile='BGS_est_data_d58.csv', "
            "first_obs=1, nobs=187, mode_compute=4, mh_replic=0, mh_nblocks=1, "
            "mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, "
            "sub_draws=0, nodisplay, nograph, nodiagnostic);"
        ),
        flags=re.S,
    )


def write_manifest(variant_id: str, manifest: dict[str, Any]) -> None:
    (RUN / f"{variant_id}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


def build_variant(
    *,
    source_id: str,
    variant_id: str,
    assignment_changes: dict[str, tuple[float, str]],
    restore_active: list[str] | None = None,
    rationale: str,
) -> dict[str, Any]:
    source_mod = LOCAL / f"{source_id}.mod"
    source_mode = LOCAL / f"{source_id}_start_mode.mat"
    variant_mod = LOCAL / f"{variant_id}.mod"
    variant_mode = LOCAL / f"{variant_id}_start_mode.mat"

    text = source_mod.read_text(encoding="utf-8").replace(source_id, variant_id)
    for name, (value, note) in assignment_changes.items():
        text = set_assignment(text, name, value, note)
    for name in restore_active or []:
        text = restore_estimated_row(text, name)
    text = with_estimation(text, variant_id)

    variant_mod.write_text(text, encoding="utf-8")
    shutil.copy2(source_mode, variant_mode)
    manifest = {
        "variant_id": variant_id,
        "source_id": source_id,
        "assignment_changes": {
            name: {"value": value, "note": note}
            for name, (value, note) in assignment_changes.items()
        },
        "restore_active": restore_active or [],
        "scientific_rationale": rationale,
        "source_mod": str(source_mod.relative_to(ROOT)),
        "variant_mod": str(variant_mod.relative_to(ROOT)),
        "source_mode": str(source_mode.relative_to(ROOT)),
        "variant_start_mode": str(variant_mode.relative_to(ROOT)),
        "source_mod_sha256": sha256(source_mod),
        "variant_mod_sha256": sha256(variant_mod),
        "variant_start_mode_sha256": sha256(variant_mode),
        "non_claim": "D58-K consolidation diagnostic only; no posterior/convergence/final BGS claim.",
    }
    write_manifest(variant_id, manifest)
    return manifest


def write_result_stub(manifests: list[dict[str, Any]]) -> None:
    text = """# D58-K Consolidation Variant Manifest

Date: 2026-06-21

## Purpose

D58-K tests whether the two independently passing reduced financial repairs
are compatible on one W48 surface and whether that consolidated surface unlocks
active restoration of either financial missing dimension.

## Variants

| variant | source | assignment changes | active restoration | rationale |
| --- | --- | --- | --- | --- |
"""
    for item in manifests:
        text += (
            f"| `{item['variant_id']}` | `{item['source_id']}` | "
            f"{item['assignment_changes']} | {item['restore_active']} | "
            f"{item['scientific_rationale']} |\n"
        )
    text += """
## Non-Claims

These are package-local diagnostics only. They do not certify posterior
validity, convergence, final BGS truth, pydsge-Dynare equivalence, shock
extraction, or counterfactual readiness.
"""
    (PACKAGE / "d58k_consolidation_variant_manifest.md").write_text(text, encoding="utf-8")


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    manifests = [
        build_variant(
            source_id="d58i_w48_pac_fixed050_m4cov",
            variant_id="d58k_w48_lcbl_low_pac050_m4cov",
            assignment_changes={
                "lamb_cbl": (
                    0.10000000471505609,
                    "D58-K consolidation: lamb_cbl low fixed value from D58 finite/PD ablation",
                )
            },
            rationale=(
                "Combines the two independently passing reduced financial repairs: "
                "fixed pac=0.50 and fixed low lamb_cbl."
            ),
        ),
        build_variant(
            source_id="d58k_w48_lcbl_low_pac050_m4cov",
            variant_id="d58k_w49_lcbl_active_pac050_m4cov",
            assignment_changes={},
            restore_active=["lamb_cbl"],
            rationale=(
                "Retests active lamb_cbl on the consolidated fixed-pac surface to see "
                "whether the reduced repairs unlock this missing dimension."
            ),
        ),
        build_variant(
            source_id="d58k_w48_lcbl_low_pac050_m4cov",
            variant_id="d58k_w49_lcbl_low_pac_active_m4cov",
            assignment_changes={},
            restore_active=["pac"],
            rationale=(
                "Retests active pac on the consolidated low-lamb_cbl surface to see "
                "whether the reduced repairs unlock this missing dimension."
            ),
        ),
    ]
    write_result_stub(manifests)
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D58-K consolidation and active-financial retest variants. | `d58k_consolidation_variant_manifest.md`, `run/d58k_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps({"variants": [item["variant_id"] for item in manifests]}, indent=2))


if __name__ == "__main__":
    main()
