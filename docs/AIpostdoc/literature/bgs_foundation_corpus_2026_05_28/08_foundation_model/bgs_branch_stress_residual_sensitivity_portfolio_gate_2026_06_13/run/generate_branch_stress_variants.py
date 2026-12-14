#!/usr/bin/env python3
"""Generate isolated BGS branch-stress residual-only comparator .mod files."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = RUN_DIR.parent
FOUNDATION_DIR = PACKAGE_DIR.parent
SOURCE_MOD = (
    FOUNDATION_DIR
    / "bgs_first_residual_only_runtime_entry_2026_06_13"
    / "run"
    / "bgs_resid.mod"
)

BRANCHES = {
    "basea": {
        "branch_id": "BASE-A_L64A_L68A_EQ8A",
        "description": "baseline active planning branch vector",
        "replacements": [],
    },
    "l64b": {
        "branch_id": "L64-B_PRINTED_C75_POSITIVE_RD_LAG",
        "description": "printed-positive line-64 stress branch; L68-A/EQ8-A retained",
        "replacements": [
            (
                "NRP-015A L64-A_CODE_EULER_NEGATIVE_RD_LAG banker SDF YAML-L64",
                "NRP-015B L64-B_PRINTED_C75_POSITIVE_RD_LAG banker SDF branch-stress",
            ),
            (
                "omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu);",
                "omeg*OM = rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu);",
            ),
            (
                "//   L64-A_CODE_EULER_NEGATIVE_RD_LAG",
                "//   L64-B_PRINTED_C75_POSITIVE_RD_LAG",
            ),
        ],
    },
    "l68b": {
        "branch_id": "L68-B_YAML_TOTAL_K_B",
        "description": "YAML total-asset line-68 comparator; L64-A/EQ8-A retained",
        "replacements": [
            (
                "NRP-017A L68-A_BANK_HELD_KB_BB new-bankers net worth source-favored",
                "NRP-017B L68-B_YAML_TOTAL_K_B new-bankers net worth branch-stress",
            ),
            (
                "nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)));",
                "nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)));",
            ),
            (
                "//   L68-A_BANK_HELD_KB_BB",
                "//   L68-B_YAML_TOTAL_K_B",
            ),
        ],
    },
    "eq8b": {
        "branch_id": "EQ8-B_SW_PFEIFER_NO_FACTOR",
        "description": "SW/Pfeifer no-extra-factor capital-law comparator; L64-A/L68-A retained",
        "replacements": [
            (
                "NRP-009 EQ8-A_BGS_SOURCE_YAML_FACTOR capital accumulation YAML-L45",
                "NRP-009 EQ8-B_SW_PFEIFER_NO_FACTOR capital accumulation branch-stress",
            ),
            (
                "k = (1-k_1)*k(-1)+k_1*i + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i;",
                "k = (1-k_1)*k(-1)+k_1*i + k_1*gamma^2*phiss*eps_i;",
            ),
            (
                "NRP-009 EQ8-A_BGS_SOURCE_YAML_FACTOR flex capital accumulation YAML-L104",
                "NRP-009 EQ8-B_SW_PFEIFER_NO_FACTOR flex capital accumulation branch-stress",
            ),
            (
                "kf = (1-k_1)*kf(-1)+k_1*i_f + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i;",
                "kf = (1-k_1)*kf(-1)+k_1*i_f + k_1*gamma^2*phiss*eps_i;",
            ),
            (
                "//   EQ8-A_BGS_SOURCE_YAML_FACTOR",
                "//   EQ8-B_SW_PFEIFER_NO_FACTOR",
            ),
        ],
    },
}

PROBES = {
    "zero": {
        "description": "all-zero initval baseline",
        "values": {},
    },
    "l64": {
        "description": "deposit-rate timing/sign stress probe",
        "values": {
            "rd": "0.01",
            "rr": "0.01",
            "r": "0.01",
            "rn": "0.01",
            "eps_r": "0.002",
            "e_r": "0.001",
        },
    },
    "l68": {
        "description": "total-versus-bank-held asset-base stress probe",
        "values": {
            "k": "0.01",
            "b": "0.02",
            "kb": "0",
            "bb": "0",
        },
    },
    "eq8": {
        "description": "capital-law investment-shock coefficient stress probe",
        "values": {
            "eps_i": "0.01",
            "e_i": "0.005",
        },
    },
    "guard": {
        "description": "QE/CBL guard sensitivity probe",
        "values": {
            "eps_qe_b": "0.01",
            "eps_qe_k": "0.02",
            "cbl": "0.03",
        },
    },
}


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def replace_once(text: str, old: str, new: str, context: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{context}: expected one occurrence of {old!r}, found {count}")
    return text.replace(old, new, 1)


def set_initval(text: str, var: str, value: str) -> str:
    pattern = re.compile(rf"(^\s*{re.escape(var)}\s*=\s*)[-+0-9.eE]+(\s*;)", re.MULTILINE)
    text2, count = pattern.subn(rf"\g<1>{value}\2", text)
    if count != 1:
        raise RuntimeError(f"initval assignment for {var!r}: expected one replacement, found {count}")
    return text2


def build_branch_text(source: str, branch_key: str) -> str:
    branch = BRANCHES[branch_key]
    text = source
    for old, new in branch["replacements"]:
        text = replace_once(text, old, new, f"branch {branch_key}")
    marker = (
        f"// Branch-stress comparator generated from BASE-A.\n"
        f"// comparator_branch_id = {branch['branch_id']}\n"
        f"// comparator_description = {branch['description']}\n"
        f"// ONLY_RESID_1_ALLOWED; NO_STEADY; NO_CHECK; NO_SOLVER; NO_SIMULATION.\n"
    )
    return text.replace("// BGS first branch-preserving .mod draft, isolated residual-only runtime copy.\n", marker, 1)


def build_probe_text(branch_text: str, probe_key: str) -> str:
    probe = PROBES[probe_key]
    text = branch_text
    for var, value in probe["values"].items():
        text = set_initval(text, var, value)
    marker = (
        f"// probe_id = {probe_key}\n"
        f"// probe_description = {probe['description']}\n"
    )
    return text.replace("// Residual-only runtime entry block.", marker + "// Residual-only runtime entry block.", 1)


def main() -> None:
    source = SOURCE_MOD.read_text(encoding="utf-8")
    rows = [
        [
            "branch_key",
            "branch_id",
            "probe_key",
            "probe_description",
            "file_name",
            "source_sha256",
            "file_sha256",
        ]
    ]
    for branch_key, branch in BRANCHES.items():
        branch_text = build_branch_text(source, branch_key)
        for probe_key, probe in PROBES.items():
            text = build_probe_text(branch_text, probe_key)
            file_name = f"{branch_key}_{probe_key}.mod"
            (RUN_DIR / file_name).write_text(text, encoding="utf-8")
            rows.append(
                [
                    branch_key,
                    branch["branch_id"],
                    probe_key,
                    probe["description"],
                    file_name,
                    sha256_text(source),
                    sha256_text(text),
                ]
            )
    manifest = "\n".join("\t".join(row) for row in rows) + "\n"
    (RUN_DIR / "generated_branch_stress_files.tsv").write_text(manifest, encoding="utf-8")


if __name__ == "__main__":
    main()
