#!/usr/bin/env python3
"""Generate finite BGS executable convergence-ladder candidate .mod files."""

from __future__ import annotations

import hashlib
from itertools import product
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


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def replace_once(text: str, old: str, new: str, context: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{context}: expected one occurrence of {old!r}, found {count}")
    return text.replace(old, new, 1)


def apply_l64(text: str, branch: str) -> str:
    if branch == "a":
        return text
    text = replace_once(
        text,
        "NRP-015A L64-A_CODE_EULER_NEGATIVE_RD_LAG banker SDF YAML-L64",
        "NRP-015B L64-B_PRINTED_C75_POSITIVE_RD_LAG banker SDF executable-candidate",
        "L64B tag",
    )
    text = replace_once(
        text,
        "omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu);",
        "omeg*OM = rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu);",
        "L64B equation",
    )
    return replace_once(
        text,
        "//   L64-A_CODE_EULER_NEGATIVE_RD_LAG",
        "//   L64-B_PRINTED_C75_POSITIVE_RD_LAG",
        "L64B header",
    )


def apply_l68(text: str, branch: str) -> str:
    if branch == "a":
        return text
    text = replace_once(
        text,
        "NRP-017A L68-A_BANK_HELD_KB_BB new-bankers net worth source-favored",
        "NRP-017B L68-B_YAML_TOTAL_K_B new-bankers net worth executable-candidate",
        "L68B tag",
    )
    text = replace_once(
        text,
        "nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)));",
        "nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)));",
        "L68B equation",
    )
    return replace_once(
        text,
        "//   L68-A_BANK_HELD_KB_BB",
        "//   L68-B_YAML_TOTAL_K_B",
        "L68B header",
    )


def apply_eq8(text: str, branch: str) -> str:
    if branch == "a":
        return text
    text = replace_once(
        text,
        "NRP-009 EQ8-A_BGS_SOURCE_YAML_FACTOR capital accumulation YAML-L45",
        "NRP-009 EQ8-B_SW_PFEIFER_NO_FACTOR capital accumulation executable-candidate",
        "EQ8B sticky tag",
    )
    text = replace_once(
        text,
        "k = (1-k_1)*k(-1)+k_1*i + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i;",
        "k = (1-k_1)*k(-1)+k_1*i + k_1*gamma^2*phiss*eps_i;",
        "EQ8B sticky equation",
    )
    text = replace_once(
        text,
        "NRP-009 EQ8-A_BGS_SOURCE_YAML_FACTOR flex capital accumulation YAML-L104",
        "NRP-009 EQ8-B_SW_PFEIFER_NO_FACTOR flex capital accumulation executable-candidate",
        "EQ8B flex tag",
    )
    text = replace_once(
        text,
        "kf = (1-k_1)*kf(-1)+k_1*i_f + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i;",
        "kf = (1-k_1)*kf(-1)+k_1*i_f + k_1*gamma^2*phiss*eps_i;",
        "EQ8B flex equation",
    )
    return replace_once(
        text,
        "//   EQ8-A_BGS_SOURCE_YAML_FACTOR",
        "//   EQ8-B_SW_PFEIFER_NO_FACTOR",
        "EQ8B header",
    )


def add_ladder_commands(text: str, candidate_id: str, branch_vector: str) -> str:
    header = (
        f"// Executable convergence-ladder candidate generated from BASE-A.\n"
        f"// candidate_id = {candidate_id}\n"
        f"// branch_vector = {branch_vector}\n"
        f"// ALLOWED_COMMANDS_IN_THIS_FILE: resid(1), steady, check, model_diagnostics.\n"
        f"// FORBIDDEN: simulation, estimation, likelihood/posterior, MCMC/HMC, YAML edit.\n"
    )
    text = text.replace("// BGS first branch-preserving .mod draft, isolated residual-only runtime copy.\n", header, 1)
    return replace_once(
        text,
        "resid(1);",
        "resid(1);\nsteady;\ncheck;\nmodel_diagnostics;",
        "ladder commands",
    )


def main() -> None:
    source = SOURCE_MOD.read_text(encoding="utf-8")
    rows = [["candidate_id", "L64", "L68", "EQ8", "file_name", "source_sha256", "file_sha256"]]
    for l64, l68, eq8 in product(["a", "b"], repeat=3):
        candidate_id = f"cand_l64{l64}_l68{l68}_eq8{eq8}"
        branch_vector = f"L64-{l64.upper()},L68-{l68.upper()},EQ8-{eq8.upper()}"
        text = source
        text = apply_l64(text, l64)
        text = apply_l68(text, l68)
        text = apply_eq8(text, eq8)
        text = add_ladder_commands(text, candidate_id, branch_vector)
        file_name = f"{candidate_id}.mod"
        (RUN_DIR / file_name).write_text(text, encoding="utf-8")
        rows.append([candidate_id, l64.upper(), l68.upper(), eq8.upper(), file_name, sha256_text(source), sha256_text(text)])
    (RUN_DIR / "candidate_generation_manifest.tsv").write_text(
        "\n".join("\t".join(row) for row in rows) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
