#!/usr/bin/env python3
import csv
import difflib
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
PKG = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d245_paper_shadow_omission_code_paper_reconciliation_preflight_2026_06_30"
LOCAL = PKG / "local_inputs"
RUN = PKG / "run"
D139A = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"

SRC_YAML = D139A / "local_inputs/bgs_rnk_exo_l68a_d139a_b16_copy.yaml"
SRC_MOD = D139A / "local_inputs/d139a_m.mod"
SRC_DATA = D139A / "local_inputs/BGS_est_data_d139a_b16.csv"
SRC_MODE = D139A / "local_inputs/d139a_b16_dynare_mode.mat"

BASE_YAML = LOCAL / "bgs_rnk_exo_l68a_d245_b16_base_copy.yaml"
BASE_MOD = LOCAL / "d245_b16_base_copy.mod"
DATA_COPY = LOCAL / "BGS_est_data_d245_b16.csv"
MODE_COPY = LOCAL / "d245_b16_dynare_mode.mat"
CAND_YAML = LOCAL / "bgs_rnk_exo_l68a_d245_paper_shadow_omission.yaml"
CAND_MOD = LOCAL / "d245_paper_shadow_omission.mod"

YAML_DIFF = RUN / "d245_yaml_shadow_omission_delta.diff"
MOD_DIFF = RUN / "d245_mod_shadow_omission_delta.diff"
LEDGER = RUN / "d245_five_object_delta_ledger.tsv"
MANIFEST = RUN / "d245_artifact_manifest.tsv"
RESULT = RUN / "d245_preflight_result.json"

YAML_INCENTIVE_OLD = "(lamb_cbl+NU_CBL)*cbl"
YAML_INCENTIVE_NEW = "lamb_cbl*cbl"
YAML_NUCBL_OLD = "NU_CBL  : betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU)) #shadow value of central bank liquidities"
YAML_NUCBL_NEW = "NU_CBL  : 0 # D245 paper-shadow-omission preflight: CBL shadow non-propagating"
MOD_NUCBL_OLD = "DYN_NU_CBL = DYN_betabar*theta*rho_cbl*(DYN_MU*lamb_cbl+DYN_OM*DYN_R)/(1-DYN_betabar*theta*rho_cbl*(1+DYN_MU));"
MOD_NUCBL_NEW = "DYN_NU_CBL = 0; // D245 paper-shadow-omission preflight: CBL shadow non-propagating"
MOD_GLOBAL_NUCBL_OLD = "NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU));"
MOD_GLOBAL_NUCBL_NEW = "NU_CBL = 0; // D245 paper-shadow-omission preflight: CBL shadow non-propagating"
MOD_INCENTIVE_OLD = "+ (lamb_cbl+DYN_NU_CBL)*cbl;"
MOD_INCENTIVE_NEW = "+ lamb_cbl*cbl;"
D245_MOD_HEADER = """// D245 package-local no-runtime preflight MOD surface.
// Built from the D139A limited-B16 MOD copy for code-paper reconciliation.
// Purpose: inspect the paper-shadow-omission CBL design hypothesis.
// This file deliberately omits the inherited Dynare estimation command.
// No runtime, posterior, optimizer, MCMC, final-BGS, or paper-error claim.
"""


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def write_tsv(path: Path, rows, fields):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, delimiter="\t", fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def replace_exact(text: str, old: str, new: str, label: str) -> tuple[str, int]:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected exactly 1 occurrence, found {count}")
    return text.replace(old, new), count


def write_diff(old_path: Path, new_path: Path, out: Path):
    old_lines = old_path.read_text().splitlines(keepends=True)
    new_lines = new_path.read_text().splitlines(keepends=True)
    diff = difflib.unified_diff(
        old_lines,
        new_lines,
        fromfile=rel(old_path),
        tofile=rel(new_path),
    )
    out.write_text("".join(diff))


def sanitize_mod_for_no_runtime_preflight(text: str) -> str:
    """Remove inherited runtime-authority residue while preserving model content."""
    var_index = text.find("var\n")
    if var_index == -1:
        raise RuntimeError("could not find Dynare var block while sanitizing MOD")
    text = D245_MOD_HEADER + "\n" + text[var_index:]
    text = text.replace(
        "// These assignments are not a steady-state or runtime certificate.",
        "// These assignments are inherited for no-runtime preflight inspection only.",
    )
    text = text.replace(
        "// Derived calibration. Order is chosen for a future parser/runtime gate, but not tested here.",
        "// Derived calibration inherited from D139A. D245 does not run this file.",
    )
    text = text.replace(
        "  // D56F dynamic parafunc bridge: model-local derived quantities.",
        "  // D245 no-runtime preflight: model-local derived quantities inherited from D139A.",
    )
    text = text.replace(
        "  // D56-A package-local measurement equations from pydsge YAML observables.",
        "  // D245 no-runtime preflight: measurement equations inherited from pydsge YAML observables.",
    )
    text = text.replace(
        "// Residual-only runtime entry block. This is a mechanical diagnostic start only,\n"
        "// not a steady-state, branch-truth, runtime-readiness, or BGS-correctness claim.",
        "// D245 no-runtime preflight initvals. They are copied for inspection only.",
    )
    text = text.replace(
        "// D56-DYN_C package-local estimation bridge. Not source BGS/Dynare code.",
        "// D245 no-runtime preflight keeps estimated_params as inherited metadata only.",
    )
    lines = []
    removed_estimation = 0
    for line in text.splitlines():
        if line.strip().startswith("estimation("):
            removed_estimation += 1
            continue
        lines.append(line)
    if removed_estimation != 1:
        raise RuntimeError(f"expected to remove one inherited estimation command, removed {removed_estimation}")
    return "\n".join(lines) + "\n"


def main():
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_YAML, BASE_YAML)
    base_mod_text = sanitize_mod_for_no_runtime_preflight(SRC_MOD.read_text())
    BASE_MOD.write_text(base_mod_text)
    shutil.copy2(SRC_DATA, DATA_COPY)
    shutil.copy2(SRC_MODE, MODE_COPY)

    yaml_text = BASE_YAML.read_text()
    yaml_text, yaml_incentive_count = replace_exact(
        yaml_text, YAML_INCENTIVE_OLD, YAML_INCENTIVE_NEW, "yaml incentive"
    )
    yaml_text, yaml_nucbl_count = replace_exact(
        yaml_text, YAML_NUCBL_OLD, YAML_NUCBL_NEW, "yaml NU_CBL"
    )
    CAND_YAML.write_text(yaml_text)

    mod_text = BASE_MOD.read_text()
    mod_text, mod_global_nucbl_count = replace_exact(
        mod_text, MOD_GLOBAL_NUCBL_OLD, MOD_GLOBAL_NUCBL_NEW, "mod global NU_CBL"
    )
    mod_text, mod_nucbl_count = replace_exact(
        mod_text, MOD_NUCBL_OLD, MOD_NUCBL_NEW, "mod DYN_NU_CBL"
    )
    mod_text, mod_incentive_count = replace_exact(
        mod_text, MOD_INCENTIVE_OLD, MOD_INCENTIVE_NEW, "mod incentive"
    )
    CAND_MOD.write_text(mod_text)

    write_diff(BASE_YAML, CAND_YAML, YAML_DIFF)
    write_diff(BASE_MOD, CAND_MOD, MOD_DIFF)

    ledger_rows = [
        {
            "object_id": "CBL_OBJECT_1",
            "object": "direct incentive effect",
            "base": "(lamb_cbl+NU_CBL)*cbl",
            "candidate": "lamb_cbl*cbl with NU_CBL non-propagating",
            "status": "CHANGED_BY_D245",
        },
        {
            "object_id": "CBL_OBJECT_2",
            "object": "lagged old-bank CBL cashflow",
            "base": "(R-RCBL)/Y*cbl(-1)",
            "candidate": "unchanged",
            "status": "PRESERVED",
        },
        {
            "object_id": "CBL_OBJECT_3",
            "object": "CBL AR(1) state process",
            "base": "cbl = rho_cbl*cbl(-1) + e_cbl",
            "candidate": "unchanged",
            "status": "PRESERVED",
        },
        {
            "object_id": "CBL_OBJECT_4",
            "object": "CBL observable",
            "base": "CBL = cbl",
            "candidate": "unchanged",
            "status": "PRESERVED",
        },
        {
            "object_id": "CBL_OBJECT_5",
            "object": "NU_CBL and lamb_cbl prior/support",
            "base": "NU_CBL recursive; D139A/D245 limited-B16 surface keeps lamb_cbl fixed at 0.149",
            "candidate": "NU_CBL set to 0/non-propagating; lamb_cbl fixed value preserved; active lamb_cbl prior remains absent",
            "status": "NUCBL_CHANGED_LAMBCBL_FIXED_VALUE_PRESERVED",
        },
    ]
    write_tsv(LEDGER, ledger_rows, ["object_id", "object", "base", "candidate", "status"])

    artifacts = [BASE_YAML, CAND_YAML, BASE_MOD, CAND_MOD, DATA_COPY, MODE_COPY, YAML_DIFF, MOD_DIFF, LEDGER]
    manifest_rows = [
        {
            "artifact": path.name,
            "path": rel(path),
            "sha256": sha256(path),
            "bytes": path.stat().st_size,
        }
        for path in artifacts
    ]
    write_tsv(MANIFEST, manifest_rows, ["artifact", "path", "sha256", "bytes"])

    payload = {
        "verdict": "D245_PREFLIGHT_FILES_BUILT",
        "yaml_incentive_replacements": yaml_incentive_count,
        "yaml_nucbl_replacements": yaml_nucbl_count,
        "mod_global_nucbl_replacements": mod_global_nucbl_count,
        "mod_nucbl_replacements": mod_nucbl_count,
        "mod_incentive_replacements": mod_incentive_count,
        "candidate_yaml": rel(CAND_YAML),
        "candidate_mod": rel(CAND_MOD),
        "nonclaims": [
            "no runtime",
            "no active-CBL repair",
            "no source YAML/data/model edit",
            "no final-BGS code",
        ],
    }
    RESULT.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
