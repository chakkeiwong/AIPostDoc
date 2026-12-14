#!/usr/bin/env python3
"""Generate D56F package-local dynamic derived-parameter bridge variants."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
D56C_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56c_dynare_mode_covariance_protocol_2026_06_20"
)
SRC_MOD = D56C_PACKAGE / "local_inputs/d56c_mode.mod"
SRC_DATA = D56C_PACKAGE / "local_inputs/BGS_est_data_d56c.csv"
LOCAL = PACKAGE / "local_inputs"
OUT_MOD = LOCAL / "d56f_dynamic_parafunc_full.mod"
OUT_DATA = LOCAL / "BGS_est_data_d56f.csv"
DEPENDENCY_JSON = PACKAGE / "run/d56f_dynamic_dependency_map.json"
DEPENDENCY_TSV = PACKAGE / "run/d56f_dynamic_dependency_map.tsv"
MANIFEST = PACKAGE / "run/d56f_variant_manifest.tsv"


DERIVED_START = "// Derived calibration. Order is chosen for a future parser/runtime gate, but not tested here."
MODEL_START = "model(linear);"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def assignment_rows(block: str) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for line in block.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("//"):
            continue
        match = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*);", stripped)
        if match:
            rows.append((match.group(1), match.group(2)))
    return rows


def replace_tokens(text: str, mapping: dict[str, str]) -> str:
    if not mapping:
        return text
    pattern = re.compile(r"\b(" + "|".join(re.escape(key) for key in sorted(mapping, key=len, reverse=True)) + r")\b")
    return pattern.sub(lambda match: mapping[match.group(1)], text)


def dependency_names(expr: str, candidates: set[str]) -> list[str]:
    tokens = set(re.findall(r"\b[A-Za-z_][A-Za-z0-9_]*\b", expr))
    return sorted(tokens & candidates)


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    text = SRC_MOD.read_text(encoding="utf-8")
    OUT_DATA.write_bytes(SRC_DATA.read_bytes())

    derived_start_idx = text.index(DERIVED_START)
    model_start_idx = text.index(MODEL_START)
    prefix = text[:derived_start_idx]
    derived_block = text[derived_start_idx:model_start_idx]
    model_and_suffix = text[model_start_idx:]
    assignments = assignment_rows(derived_block)
    derived_names = [name for name, _ in assignments]
    derived_set = set(derived_names)
    dyn_name = {name: f"DYN_{name}" for name in derived_names}

    dynamic_defs: list[str] = []
    dependency_rows: list[dict[str, object]] = []
    for name, expr in assignments:
        dynamic_expr = replace_tokens(expr, dyn_name)
        dynamic_defs.append(f"  #{dyn_name[name]} = {dynamic_expr};")
        dependency_rows.append(
            {
                "derived_name": name,
                "dynamic_name": dyn_name[name],
                "expression": expr,
                "dynamic_expression": dynamic_expr,
                "derived_dependencies": dependency_names(expr, derived_set - {name}),
            }
        )

    rewritten_model_and_suffix = replace_tokens(model_and_suffix, dyn_name)
    rewritten_model_and_suffix = rewritten_model_and_suffix.replace(
        MODEL_START.replace("model", "DYN_model") if False else MODEL_START,
        MODEL_START + "\n\n  // D56F dynamic parafunc bridge: model-local derived quantities.\n"
        + "\n".join(dynamic_defs)
        + "\n",
        1,
    )

    variant_text = (
        prefix
        + "// D56F package-local dynamic-parafunc bridge.\n"
        + "// Derived calibration assignments below are retained only as initial/display values.\n"
        + "// Model equations use DYN_* model-local expressions so derived quantities update with estimated primitives.\n"
        + derived_block
        + rewritten_model_and_suffix
    )
    variant_text = variant_text.replace("d56c_mode", "d56f_dynamic_parafunc_full")
    variant_text = variant_text.replace("BGS_est_data_d56c.csv", "BGS_est_data_d56f.csv")
    variant_text = variant_text.replace(
        "// D56-C PACKAGE-LOCAL BRIDGE: real Dynare mode/covariance protocol after D56-B mechanics.",
        "// D56F PACKAGE-LOCAL BRIDGE: dynamic parafunc recomputation diagnostic after D56E.",
    )
    OUT_MOD.write_text(variant_text, encoding="utf-8")

    DEPENDENCY_JSON.write_text(json.dumps(dependency_rows, indent=2) + "\n", encoding="utf-8")
    tsv_rows = ["derived_name\tdynamic_name\tderived_dependencies\texpression\tdynamic_expression"]
    for row in dependency_rows:
        tsv_rows.append(
            "\t".join(
                [
                    str(row["derived_name"]),
                    str(row["dynamic_name"]),
                    ",".join(row["derived_dependencies"]),
                    str(row["expression"]),
                    str(row["dynamic_expression"]),
                ]
            )
        )
    DEPENDENCY_TSV.write_text("\n".join(tsv_rows) + "\n", encoding="utf-8")

    MANIFEST.write_text(
        "\n".join(
            [
                "variant_id\tpath\tsource_mod_sha256\tvariant_sha256\tdata_sha256\tmaterial_change",
                "\t".join(
                    [
                        "d56f_dynamic_parafunc_full",
                        str(OUT_MOD.relative_to(ROOT)),
                        sha256(SRC_MOD),
                        sha256(OUT_MOD),
                        sha256(OUT_DATA),
                        "model-local DYN_* derived calibration expressions plus package-local names/data",
                    ]
                ),
            ]
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
