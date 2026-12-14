#!/usr/bin/env python3
"""Create package-local D56D Dynare repair variants from D56-C baseline."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
D56C_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56c_dynare_mode_covariance_protocol_2026_06_20"
)
BASE_MOD = D56C_PACKAGE / "local_inputs/d56c_mode.mod"
BASE_DATA = D56C_PACKAGE / "local_inputs/BGS_est_data_d56c.csv"
LOCAL = PACKAGE / "local_inputs"


VARIANTS = {
    "freeze_rho_g": {
        "file": "d56d_freeze_rho_g.mod",
        "remove": ["rho_g,"],
        "comment": "D56D diagnostic variant: remove rho_g from estimated_params; keep inherited calibration rho_g=0.8.",
    },
    "freeze_lamb_cbl": {
        "file": "d56d_freeze_lamb_cbl.mod",
        "remove": ["lamb_cbl,"],
        "comment": "D56D diagnostic variant: remove lamb_cbl from estimated_params; keep inherited calibration lamb_cbl=2.",
    },
    "freeze_both": {
        "file": "d56d_freeze_both.mod",
        "remove": ["rho_g,", "lamb_cbl,"],
        "comment": "D56D diagnostic variant: remove rho_g and lamb_cbl from estimated_params; keep inherited calibrations.",
    },
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def transform(text: str, variant_id: str, spec: dict[str, object]) -> tuple[str, list[str]]:
    text = text.replace(
        "// D56-C PACKAGE-LOCAL BRIDGE: real Dynare mode/covariance protocol after D56-B mechanics.",
        "// D56D PACKAGE-LOCAL DIAGNOSTIC VARIANT: reviewed boundary repair after D56-C.\n"
        f"// {spec['comment']}\n"
        "// Diagnostic only: not a production prior, posterior, final model, or pydsge-Dynare equivalence claim.",
    )
    text = text.replace("d56c_mode", variant_id)
    text = text.replace("BGS_est_data_d56c.csv", "BGS_est_data_d56d.csv")
    removed: list[str] = []
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        should_remove = any(stripped.startswith(prefix) for prefix in spec["remove"])
        if should_remove:
            removed.append(stripped)
            lines.append(f"// D56D diagnostic freeze: removed from estimated_params: {stripped}")
        else:
            lines.append(line)
    return "\n".join(lines) + "\n", removed


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    (LOCAL / "BGS_est_data_d56d.csv").write_bytes(BASE_DATA.read_bytes())
    base_text = BASE_MOD.read_text(encoding="utf-8")
    rows = [
        "variant_id\tpath\tremoved_estimated_rows\tdata_path\tbase_mod_sha256\tvariant_sha256\tdata_sha256"
    ]
    for variant_id, spec in VARIANTS.items():
        out = LOCAL / str(spec["file"])
        new_text, removed = transform(base_text, variant_id, spec)
        out.write_text(new_text, encoding="utf-8")
        rows.append(
            "\t".join(
                [
                    variant_id,
                    str(out.relative_to(ROOT)),
                    " | ".join(removed),
                    str((LOCAL / "BGS_est_data_d56d.csv").relative_to(ROOT)),
                    sha256(BASE_MOD),
                    sha256(out),
                    sha256(LOCAL / "BGS_est_data_d56d.csv"),
                ]
            )
        )
    (PACKAGE / "run/d56d_variant_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
