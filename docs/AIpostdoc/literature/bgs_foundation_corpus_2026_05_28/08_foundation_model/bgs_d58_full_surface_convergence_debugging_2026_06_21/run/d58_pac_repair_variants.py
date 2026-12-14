#!/usr/bin/env python3
"""Build D58-I package-local pac repair/discriminator variants."""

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


def write_manifest(variant_id: str, manifest: dict[str, Any]) -> None:
    (RUN / f"{variant_id}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


def replace_one(text: str, pattern: str, repl: str, *, flags: int = 0) -> str:
    text, count = re.subn(pattern, repl, text, count=1, flags=flags)
    if count != 1:
        raise RuntimeError(f"expected one replacement for pattern: {pattern!r}; got {count}")
    return text


def build_fixed_variant(source_id: str, variant_id: str, pac_value: float) -> dict[str, Any]:
    source_mod = LOCAL / f"{source_id}.mod"
    source_mode = LOCAL / f"{source_id}_start_mode.mat"
    variant_mod = LOCAL / f"{variant_id}.mod"
    variant_mode = LOCAL / f"{variant_id}_start_mode.mat"
    text = source_mod.read_text(encoding="utf-8")
    text = text.replace(source_id, variant_id)
    text = replace_one(
        text,
        r"pac\s*=\s*[-+0-9.eE]+;\s*(?://[^\n]*)?",
        f"pac = {pac_value:.16g}; // D58-I fixed-pac source-calibration discriminator",
    )
    text = replace_one(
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
    variant_mod.write_text(text, encoding="utf-8")
    shutil.copy2(source_mode, variant_mode)
    return {
        "variant_id": variant_id,
        "variant_kind": "fixed_pac_discriminator",
        "source_id": source_id,
        "pac_fixed_value": pac_value,
        "scientific_rationale": (
            "YAML calibrates pac=1 with note 'calibration by GK=1', while D58 active pac "
            "is driven to a low boundary and low fixed pac breaks covariance. Fixed "
            "interior values test whether the failure is low-boundary scale behavior."
        ),
        "source_mod": str(source_mod.relative_to(ROOT)),
        "variant_mod": str(variant_mod.relative_to(ROOT)),
        "source_mode": str(source_mode.relative_to(ROOT)),
        "variant_start_mode": str(variant_mode.relative_to(ROOT)),
        "source_mod_sha256": sha256(source_mod),
        "variant_mod_sha256": sha256(variant_mod),
        "variant_start_mode_sha256": sha256(variant_mode),
        "non_claim": "Fixed-pac discriminator only; no posterior/convergence/final BGS claim.",
    }


def build_active_support_variant(
    source_id: str,
    variant_id: str,
    *,
    init: float,
    lower: float,
    upper: float,
    mean: float,
    std: float,
) -> dict[str, Any]:
    source_mod = LOCAL / f"{source_id}.mod"
    source_mode = LOCAL / f"{source_id}_start_mode.mat"
    variant_mod = LOCAL / f"{variant_id}.mod"
    variant_mode = LOCAL / f"{variant_id}_start_mode.mat"
    text = source_mod.read_text(encoding="utf-8")
    text = text.replace(source_id, variant_id)
    text = replace_one(
        text,
        r"pac,[-+0-9.eE]+,[-+0-9.eE]+,[-+0-9.eE]+,GAMMA_PDF,[-+0-9.eE]+,[-+0-9.eE]+;",
        f"pac,{init:.16g},{lower:.16g},{upper:.16g},GAMMA_PDF,{mean:.16g},{std:.16g};",
    )
    text = replace_one(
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
    variant_mod.write_text(text, encoding="utf-8")
    shutil.copy2(source_mode, variant_mode)
    return {
        "variant_id": variant_id,
        "variant_kind": "active_pac_support_floor_repair",
        "source_id": source_id,
        "pac_estimated_params_row": f"pac,{init},{lower},{upper},GAMMA_PDF,{mean},{std}",
        "scientific_rationale": (
            "Source YAML prior is gamma mean 2/std 4 but calibration is pac=1. "
            "D58 active pac snaps to the 0.1 lower bound and creates nonfinite Hessian. "
            "This variant preserves the source prior moments while testing whether the "
            "package-local Dynare support floor, not the equation block, causes the failure."
        ),
        "source_mod": str(source_mod.relative_to(ROOT)),
        "variant_mod": str(variant_mod.relative_to(ROOT)),
        "source_mode": str(source_mode.relative_to(ROOT)),
        "variant_start_mode": str(variant_mode.relative_to(ROOT)),
        "source_mod_sha256": sha256(source_mod),
        "variant_mod_sha256": sha256(variant_mod),
        "variant_start_mode_sha256": sha256(variant_mode),
        "non_claim": "Active-pac support diagnostic only; no posterior/convergence/final BGS claim.",
    }


def write_witness(manifests: list[dict[str, Any]]) -> None:
    yaml_text = YAML.read_text(encoding="utf-8")
    source_lines = []
    for lineno, line in enumerate(yaml_text.splitlines(), start=1):
        if "pac" in line or "KH*kh" in line or "BH*bh" in line:
            source_lines.append(f"{lineno}: {line}")
    witness = f"""# D58-I pac Source And Repair Witness

Date: 2026-06-21

## Verdict

```text
PAC_REPAIR_NODE_LEGITIMATE_SOURCE_BACKED_BOUNDED
```

Claude read-only review returned:

```text
PASS_TO_CONTINUE
```

## Source Facts

Source file:

```text
{YAML.relative_to(ROOT)}
```

Relevant source lines:

```text
{chr(10).join(source_lines)}
```

The model equations and package-local Dynare bridge agree at the visible
equation level:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

The source calibration says `pac : 1` and comments that this is the GK
calibration. The source prior says `pac : [gamma,2.0,4.0]`. The D58 Dynare
bridge translated this as:

```text
pac,2.0,0.1,20,GAMMA_PDF,2.0,4.0
```

## D58 Failure Evidence

| surface | evidence | interpretation |
| --- | --- | --- |
| active `pac` W49 | optimizer returns `pac=0.1000000597`; Hessian has 97 nonfinite entries | active prior/support path is boundary-seeking |
| fixed low `pac=0.1000000597` W48 | Hessian has 625 nonfinite entries | low `pac` value alone breaks W48 covariance |
| fixed source-calibration `pac=1` W48 | inherited W48 surface is finite/PD | source calibration is not obviously broken |

## Authorized Variants

| variant | kind | rationale |
| --- | --- | --- |
"""
    for item in manifests:
        witness += f"| `{item['variant_id']}` | {item['variant_kind']} | {item['scientific_rationale']} |\n"
    witness += """
## Non-Claims

These variants are diagnostics only. A pass would not prove posterior validity,
full 54-parameter recovery, final BGS truth, pydsge-Dynare equivalence, shock
extraction readiness, or counterfactual readiness.
"""
    (PACKAGE / "d58_pac_source_repair_ledger.md").write_text(witness, encoding="utf-8")


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    manifests = [
        build_fixed_variant("d58_w48_ablate_pac_m4cov", "d58i_w48_pac_fixed025_m4cov", 0.25),
        build_fixed_variant("d58_w48_ablate_pac_m4cov", "d58i_w48_pac_fixed050_m4cov", 0.50),
        build_fixed_variant("d58_w48_ablate_pac_m4cov", "d58i_w48_pac_fixed200_m4cov", 2.00),
        build_active_support_variant(
            "d58_w49_unfreeze_pac_m4cov",
            "d58i_w49_pac_lb050_m4cov",
            init=2.0,
            lower=0.5,
            upper=20.0,
            mean=2.0,
            std=4.0,
        ),
        build_active_support_variant(
            "d58_w49_unfreeze_pac_m4cov",
            "d58i_w49_pac_lb075_m4cov",
            init=2.0,
            lower=0.75,
            upper=20.0,
            mean=2.0,
            std=4.0,
        ),
    ]
    for manifest in manifests:
        write_manifest(manifest["variant_id"], manifest)
    write_witness(manifests)
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D58-I pac source-backed repair/discriminator variants. | `d58_pac_source_repair_ledger.md`, `run/d58i_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps({"variants": [item["variant_id"] for item in manifests]}, indent=2))


if __name__ == "__main__":
    main()
