#!/usr/bin/env python3
"""Build D58-J package-local LEV/spread diagnostics."""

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


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replace_one(text: str, pattern: str, repl: str, *, flags: int = 0) -> str:
    text, count = re.subn(pattern, repl, text, count=1, flags=flags)
    if count != 1:
        raise RuntimeError(f"expected one replacement for pattern: {pattern!r}; got {count}")
    return text


def write_manifest(variant_id: str, manifest: dict[str, Any]) -> None:
    (RUN / f"{variant_id}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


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


def build_variant(
    source_id: str,
    variant_id: str,
    *,
    assignment_changes: dict[str, float] | None = None,
    active_rows: list[str] | None = None,
    rationale: str,
) -> dict[str, Any]:
    source_mod = LOCAL / f"{source_id}.mod"
    source_mode = LOCAL / f"{source_id}_start_mode.mat"
    variant_mod = LOCAL / f"{variant_id}.mod"
    variant_mode = LOCAL / f"{variant_id}_start_mode.mat"
    text = source_mod.read_text(encoding="utf-8").replace(source_id, variant_id)
    for name, value in (assignment_changes or {}).items():
        text = replace_one(
            text,
            rf"{name}[ \t]*=[ \t]*[-+0-9.eE]+;[ \t]*(?://[^\n]*)?",
            f"{name} = {value:.16g}; // D58-J source-backed fixed diagnostic",
        )
    for row in active_rows or []:
        name = row.split(",", 1)[0]
        text = replace_one(
            text,
            rf"// [^\n]*removed from estimated_params[^\n]*: {name},[^\n]*",
            row,
        )
    text = with_estimation(text, variant_id)
    variant_mod.write_text(text, encoding="utf-8")
    shutil.copy2(source_mode, variant_mode)
    return {
        "variant_id": variant_id,
        "source_id": source_id,
        "assignment_changes": assignment_changes or {},
        "active_rows": active_rows or [],
        "scientific_rationale": rationale,
        "source_mod": str(source_mod.relative_to(ROOT)),
        "variant_mod": str(variant_mod.relative_to(ROOT)),
        "source_mode": str(source_mode.relative_to(ROOT)),
        "variant_start_mode": str(variant_mode.relative_to(ROOT)),
        "source_mod_sha256": sha256(source_mod),
        "variant_mod_sha256": sha256(variant_mod),
        "variant_start_mode_sha256": sha256(variant_mode),
        "non_claim": "LEV/spread diagnostic only; no posterior/convergence/final BGS claim.",
    }


def write_witness(manifests: list[dict[str, Any]]) -> None:
    yaml_text = YAML.read_text(encoding="utf-8")
    source_lines = []
    tokens = (
        "LEV",
        "mean_spread",
        "mean_term_spread",
        "RB",
        "RK",
        "N_Y",
        "D_Y",
        "GZSpread",
    )
    for lineno, line in enumerate(yaml_text.splitlines(), start=1):
        if any(token in line for token in tokens):
            source_lines.append(f"{lineno}: {line}")
    witness = f"""# D58-J LEV And Spread Source Witness

Date: 2026-06-21

## Source Facts

Source file:

```text
{YAML.relative_to(ROOT)}
```

Relevant source lines:

```text
{chr(10).join(source_lines)}
```

## D58-J Rationale

`LEV` enters both steady-state bank net worth and the leverage identity.
`mean_term_spread` and `mean_spread` enter steady returns:

```text
RB = R + mean_term_spread/100
RK = RB + mean_spread/100
```

D58 found:

| evidence | interpretation |
| --- | --- |
| active `LEV` W49 finite but non-PD, negative direction dominated by `LEV` | leverage curvature blocker |
| fixed `pac=2.0` W48 finite but non-PD, negative direction dominated by `mean_term_spread` and `mean_spread` | spread normalization/support interacts with the financial block |
| fixed `pac=0.50` W48 finite/PD | useful baseline for the LEV/spread node |

## Authorized Variants

| variant | changes | rationale |
| --- | --- | --- |
"""
    for item in manifests:
        witness += (
            f"| `{item['variant_id']}` | assignments={item['assignment_changes']}; "
            f"active_rows={item['active_rows']} | {item['scientific_rationale']} |\n"
        )
    witness += """
## Non-Claims

These variants are diagnostics only. They do not certify posterior validity,
convergence, final BGS truth, pydsge-Dynare equivalence, shock extraction, or
counterfactual readiness.
"""
    (PACKAGE / "d58j_lev_spread_source_witness.md").write_text(witness, encoding="utf-8")


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    source_id = "d58i_w48_pac_fixed050_m4cov"
    manifests = [
        build_variant(
            source_id,
            "d58j_w49_pac050_unfreeze_lev_m4cov",
            active_rows=["LEV,3.0,0.5,10,NORMAL_PDF,3.0,1.;"],
            rationale=(
                "Restores LEV on the best D58-I fixed-pac surface using the original "
                "D58/Dynare translated normal prior and source support."
            ),
        ),
        build_variant(
            source_id,
            "d58j_w48_pac050_lev_source2_m4cov",
            assignment_changes={"LEV": 2.0},
            rationale=(
                "YAML calibration says LEV=2.00 from 1998Q1-2007Q4 average leverage; "
                "tests whether D56H mode freeze LEV=3.603 is a curvature source."
            ),
        ),
        build_variant(
            source_id,
            "d58j_w48_pac050_term_source_m4cov",
            assignment_changes={"mean_term_spread": 0.1975},
            rationale=(
                "YAML calibration says mean_term_spread=0.1975. This preserves active "
                "surface count while checking source-calibration term-spread normalization."
            ),
        ),
        build_variant(
            source_id,
            "d58j_w48_pac050_spreads_source_m4cov",
            assignment_changes={"mean_term_spread": 0.1975, "mean_spread": 0.5739},
            rationale=(
                "YAML calibrates both spreads from pre-2008 averages. Fixed source spreads "
                "test whether spread estimation drives the pac=2/high-financial-block failure."
            ),
        ),
    ]
    for manifest in manifests:
        write_manifest(manifest["variant_id"], manifest)
    write_witness(manifests)
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D58-J LEV/spread source-backed variants. | `d58j_lev_spread_source_witness.md`, `run/d58j_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps({"variants": [item["variant_id"] for item in manifests]}, indent=2))


if __name__ == "__main__":
    main()
