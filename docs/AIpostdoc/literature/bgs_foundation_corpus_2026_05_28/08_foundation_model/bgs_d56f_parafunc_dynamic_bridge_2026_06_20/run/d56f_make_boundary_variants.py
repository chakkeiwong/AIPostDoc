#!/usr/bin/env python3
"""Create D56F dynamic-parafunc boundary-freeze variants."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
BASE = LOCAL / "d56f_dynamic_parafunc_mode5.mod"
DATA = LOCAL / "BGS_est_data_d56f.csv"


FREEZE_ROWS = {
    "rho_g": "rho_g,0.5,0.01,0.999,BETA_PDF,0.5,0.20;",
    "lamb_cbl": "lamb_cbl,3.0,0.1,20,GAMMA_PDF,3.0,3.0;",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def make_variant(variant_id: str, frozen: set[str]) -> Path:
    out_path = LOCAL / f"{variant_id}.mod"
    text = BASE.read_text(encoding="utf-8")
    text = text.replace("d56f_dynamic_parafunc_mode5", variant_id)
    text = text.replace(
        "// D56F PACKAGE-LOCAL BRIDGE: dynamic parafunc recomputation full-surface mode/covariance diagnostic after D56E.",
        f"// D56F PACKAGE-LOCAL BRIDGE: dynamic parafunc boundary diagnostic; frozen={','.join(sorted(frozen))}.",
    )
    for name in sorted(frozen):
        row = FREEZE_ROWS[name]
        text = text.replace(row, f"// D56F diagnostic freeze: removed from estimated_params: {row}")
    out_path.write_text(text, encoding="utf-8")
    return out_path


def main() -> None:
    variants = [
        ("d56f_dynamic_freeze_both_mode5", {"rho_g", "lamb_cbl"}),
        ("d56f_dynamic_freeze_rho_g_mode5", {"rho_g"}),
        ("d56f_dynamic_freeze_lamb_cbl_mode5", {"lamb_cbl"}),
    ]
    rows = ["variant_id\tpath\tbase_sha256\tvariant_sha256\tdata_sha256\tfrozen\trole"]
    for variant_id, frozen in variants:
        out_path = make_variant(variant_id, frozen)
        rows.append(
            "\t".join(
                [
                    variant_id,
                    str(out_path.relative_to(ROOT)),
                    sha256(BASE),
                    sha256(out_path),
                    sha256(DATA),
                    ",".join(sorted(frozen)),
                    "dynamic parafunc mode5 boundary-freeze diagnostic",
                ]
            )
        )
    (PACKAGE / "run/d56f_boundary_variant_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
