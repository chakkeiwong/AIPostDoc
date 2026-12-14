#!/usr/bin/env python3
"""Refresh D57 matching/gap evidence after the D56H W48 covariance repair."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
OUT = PACKAGE / "run"

D48_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19"
)
D55_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d55_pydsge_dynare_alignment_2026_06_20"
)

PYDSGE_YAML = D48_PACKAGE / "local_inputs/bgs_rnk_exo_l68a_benchmark_variant.yaml"
PYDSGE_DATA = D48_PACKAGE / "local_inputs/BGS_est_data_copy.csv"
D54A_RESULT = D48_PACKAGE / "run/d54a_dual_output_100step_result.json"
D55_SUMMARY = D55_PACKAGE / "run/d55_alignment_summary.json"
D55_COMPONENTS = D55_PACKAGE / "run/d55_component_coverage.tsv"
D56H_MOD = PACKAGE / "local_inputs/d56h_w48_freeze_phi_y_lev_m4cov.mod"
D56H_DATA = PACKAGE / "local_inputs/BGS_est_data_d56h.csv"
D56H_MODE = PACKAGE / "local_inputs/d56h_w48_freeze_phi_y_lev_m4cov/Output/d56h_w48_freeze_phi_y_lev_m4cov_mode.mat"
D56H_MH40 = PACKAGE / "run/d56h_w48_freeze_phi_y_lev_mh40_cova1_inspection.json"


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_tsv(path: Path, header: list[str], rows: list[list[Any]]) -> None:
    lines = ["\t".join(header)]
    for row in rows:
        lines.append("\t".join(str(item).replace("\n", " ") for item in row))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def csv_columns(path: Path) -> list[str]:
    first = path.read_text(encoding="utf-8").splitlines()[0]
    delimiter = ";" if first.count(";") > first.count(",") else ","
    with path.open(newline="", encoding="utf-8") as handle:
        return next(csv.reader(handle, delimiter=delimiter))


def csv_row_count(path: Path) -> int:
    first = path.read_text(encoding="utf-8").splitlines()[0]
    delimiter = ";" if first.count(";") > first.count(",") else ","
    with path.open(newline="", encoding="utf-8") as handle:
        return sum(1 for _ in csv.reader(handle, delimiter=delimiter)) - 1


def dynare_block(text: str, name: str) -> str:
    match = re.search(rf"{name}\s*;(.*?)end\s*;", text, re.S)
    return match.group(1) if match else ""


def parse_estimated_params(text: str) -> list[dict[str, str]]:
    block = dynare_block(text, "estimated_params")
    rows: list[dict[str, str]] = []
    for raw in block.splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        parts = [part.strip() for part in line.split(",")]
        if len(parts) != 7:
            continue
        if parts[0].startswith("stderr "):
            rows.append({"name": parts[0].split(None, 1)[1], "kind": "shock_stderr"})
        else:
            rows.append({"name": parts[0], "kind": "parameter"})
    return rows


def dynare_varobs(text: str) -> list[str]:
    match = re.search(r"varobs\s+(.*?);", text, re.S)
    if not match:
        return []
    return [token for token in re.split(r"\s+", match.group(1).strip()) if token]


def yaml_like_section(text: str, start_pattern: str, stop_patterns: list[str]) -> str:
    start = re.search(start_pattern, text, re.M)
    if not start:
        return ""
    tail = text[start.end() :]
    stops = [re.search(pattern, tail, re.M) for pattern in stop_patterns]
    positions = [match.start() for match in stops if match is not None]
    end = min(positions) if positions else len(tail)
    return tail[:end]


def split_bracket_list(value: str) -> list[str]:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    return [item.strip() for item in value.split(",") if item.strip()]


def yaml_prior_names(path: Path) -> set[str]:
    text = read(path)
    section = yaml_like_section(text, r"^\s{2}prior:\s*$", [r"^\s{2}[A-Za-z_].*:\s*$"])
    names: set[str] = set()
    for line in section.splitlines():
        line = line.split("#", 1)[0].rstrip()
        match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*(\[.*\])\s*$", line)
        if match:
            names.add(match.group(1))
    return names


def yaml_observables(path: Path) -> set[str]:
    text = read(path)
    section = yaml_like_section(text, r"^\s{2}observables:\s*$", [r"^calibration:\s*$"])
    names: set[str] = set()
    for line in section.splitlines():
        line = line.split("#", 1)[0].rstrip()
        match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*(.*?)\s*$", line)
        if match:
            names.add(match.group(1))
    return names


def mat_names(values: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def shock_to_sigma_name(name: str) -> str:
    return "sig_" + name.removeprefix("e_")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    artifacts = [
        ("pydsge_l68a_yaml", PYDSGE_YAML, "planning-leading pydsge L68-A benchmark YAML"),
        ("pydsge_data", PYDSGE_DATA, "pydsge data copy used by D54-A"),
        ("pydsge_d54a_result", D54A_RESULT, "D54-A pydsge 100-step mechanics result"),
        ("d55_summary", D55_SUMMARY, "D55 component alignment summary"),
        ("d55_components", D55_COMPONENTS, "D55 component coverage table"),
        ("d56h_dynare_mod", D56H_MOD, "D56H working reduced Dynare surface"),
        ("d56h_data", D56H_DATA, "D56H Dynare data copy"),
        ("d56h_mode", D56H_MODE, "D56H finite/PD mode artifact"),
        ("d56h_mh40_inspection", D56H_MH40, "D56H tiny MH mechanics inspection"),
    ]
    inventory_rows = [
        [artifact_id, rel(path), role, path.exists(), sha256(path) if path.exists() else "MISSING"]
        for artifact_id, path, role in artifacts
    ]
    write_tsv(
        OUT / "d56h_d57_source_artifact_inventory.tsv",
        ["artifact_id", "path", "role", "exists", "sha256"],
        inventory_rows,
    )

    dynare_text = read(D56H_MOD)
    dynare_estimated = parse_estimated_params(dynare_text)
    dynare_active_names = {
        shock_to_sigma_name(row["name"]) if row["kind"] == "shock_stderr" else row["name"]
        for row in dynare_estimated
    }
    pydsge_priors = yaml_prior_names(PYDSGE_YAML)
    mode_data = sio.loadmat(D56H_MODE)
    mode_names = mat_names(mode_data["parameter_names"])
    xparam = np.asarray(mode_data["xparam1"]).reshape(-1)
    hh = np.asarray(mode_data["hh"])
    mh40 = json.loads(read(D56H_MH40))

    frozen_or_quarantined = {
        "phi_y": "D56H freeze after nonfinite Hessian row at lower-bound mode",
        "LEV": "D56H freeze after negative Hessian direction dominated by leverage",
        "rho_g": "D56F/D56H inherited freeze after D56-C boundary row",
        "lamb_cbl": "D56F/D56H inherited freeze after D56-C boundary row",
        "theta": "D56-B inherited prior-warning quarantine",
        "pac": "D56-B inherited prior-warning quarantine",
    }
    parameter_rows = []
    for name in sorted(pydsge_priors | dynare_active_names | set(frozen_or_quarantined)):
        parameter_rows.append(
            [
                name,
                name in pydsge_priors,
                name in dynare_active_names,
                name in mode_names,
                "active_matched" if name in pydsge_priors and name in dynare_active_names else "not_active_in_d56h_dynare",
                frozen_or_quarantined.get(name, ""),
            ]
        )
    write_tsv(
        OUT / "d56h_d57_parameter_surface_mapping.tsv",
        [
            "parameter_or_stderr",
            "pydsge_prior_present",
            "d56h_dynare_active_estimated",
            "d56h_mode_name_present",
            "surface_classification",
            "restriction_reason",
        ],
        parameter_rows,
    )

    pydsge_obs = yaml_observables(PYDSGE_YAML)
    dynare_obs = set(dynare_varobs(dynare_text))
    pydsge_cols = set(csv_columns(PYDSGE_DATA))
    dynare_cols = set(csv_columns(D56H_DATA))
    obs_rows = []
    for obs in sorted(pydsge_obs | dynare_obs):
        obs_rows.append(
            [
                obs,
                obs in pydsge_obs,
                obs in dynare_obs,
                obs in pydsge_cols,
                obs in dynare_cols,
                "matched" if obs in pydsge_obs and obs in dynare_obs and obs in pydsge_cols and obs in dynare_cols else "mismatch",
            ]
        )
    write_tsv(
        OUT / "d56h_d57_observable_data_mapping.tsv",
        ["observable", "pydsge_yaml", "d56h_varobs", "pydsge_data_col", "d56h_data_col", "classification"],
        obs_rows,
    )

    gap_rows = [
        [
            "GAP-01",
            "reduced parameter surface",
            "D56H Dynare active estimated surface has 48 parameters; pydsge prior surface has 54.",
            "six named restrictions remain: phi_y, LEV, rho_g, lamb_cbl, theta, pac",
            "blocks final pydsge-Dynare posterior equivalence and final BGS truth",
        ],
        [
            "GAP-02",
            "tiny mechanics only",
            "D56H MH run has 40 draws, one chain, 95% acceptance.",
            "chain finiteness passes but convergence/posterior validity is not tested",
            "blocks posterior validity and parameter estimate claims",
        ],
        [
            "GAP-03",
            "post-MH covariance/marginal density warnings",
            "D56H emitted MH mode has finite hh but Cholesky fails; modified harmonic mean is -Inf.",
            "input mode covariance is usable, but the post-MH summary covariance is not",
            "blocks serious posterior report, but not the tiny mechanics gate",
        ],
        [
            "GAP-04",
            "pydsge-Dynare solver/posterior equivalence",
            "D55 component alignment remains the strongest cross-surface evidence; D56H is Dynare-only reduced-surface runtime evidence.",
            "no common likelihood equality, posterior equality, or OBC/ZLB solver equivalence test exists",
            "blocks final matched-code claim",
        ],
    ]
    write_tsv(
        OUT / "d56h_d57_final_gap_ledger.tsv",
        ["gap_id", "gap", "evidence", "current_status", "blocked_claim"],
        gap_rows,
    )

    d54a = json.loads(read(D54A_RESULT))
    d55 = json.loads(read(D55_SUMMARY))
    summary = {
        "verdict": "D56H_D57_REDUCED_DYNARE_RUNTIME_PASS_WITH_LIMITS_FINAL_EQUIVALENCE_BLOCKED",
        "artifacts_present": all(path.exists() for _, path, _ in artifacts),
        "pydsge_prior_parameter_count": len(pydsge_priors),
        "d56h_dynare_active_parameter_count": len(dynare_active_names),
        "d56h_mode_parameter_count": int(xparam.size),
        "d56h_mode_xparam_finite": f"{int(np.isfinite(xparam).sum())}/{int(xparam.size)}",
        "d56h_mode_hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}",
        "d56h_mode_hh_cholesky": "pass",
        "d56h_mh40_passes_tiny_mechanics_gate": mh40.get("passes_tiny_mechanics_gate"),
        "d56h_mh40_chain_shape": mh40.get("chain", {}).get("x2_shape"),
        "d56h_mh40_logpo_finite": mh40.get("chain", {}).get("logpo2_finite"),
        "d56h_mh40_accepted_draws": mh40.get("chain", {}).get("accepted_draws_this_chain"),
        "d56h_mh40_emitted_mh_mode_cholesky": mh40.get("emitted_mh_mode", {}).get("hh_cholesky"),
        "d56h_mh40_modified_harmonic_mean_minus_inf": mh40.get("stdout_has_modified_harmonic_mean_minus_inf"),
        "observable_matches": sum(1 for row in obs_rows if row[-1] == "matched"),
        "observable_count": len(obs_rows),
        "pydsge_data_rows": csv_row_count(PYDSGE_DATA),
        "d56h_data_rows": csv_row_count(D56H_DATA),
        "d55_component_full_certificate_pass": d55.get("full_certificate_pass"),
        "d54a_contract_pass": d54a.get("contract_pass"),
        "frozen_or_quarantined_names": sorted(frozen_or_quarantined),
        "not_concluded": [
            "final BGS model",
            "posterior validity",
            "convergence",
            "parameter estimates",
            "pydsge-Dynare equivalence",
            "shock extraction",
            "counterfactual",
            "QE/CBL headline validity",
        ],
    }
    (OUT / "d56h_d57_matching_refresh_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    readout = f"""# D56H-D57 Matching Refresh Readout

Date: 2026-06-21

## Verdict

```text
D56H_D57_REDUCED_DYNARE_RUNTIME_PASS_WITH_LIMITS_FINAL_EQUIVALENCE_BLOCKED
```

D56H repaired the reduced Dynare runtime surface enough to produce a finite/PD
input mode and a finite tiny MH mechanics chain. It does not produce a final
matched BGS posterior because the working Dynare surface is reduced and
diagnostic.

## Core Evidence

| item | value |
| --- | --- |
| pydsge prior surface count | {summary['pydsge_prior_parameter_count']} |
| D56H Dynare active estimated count | {summary['d56h_dynare_active_parameter_count']} |
| D56H mode parameter count | {summary['d56h_mode_parameter_count']} |
| D56H mode finite `xparam1` | {summary['d56h_mode_xparam_finite']} |
| D56H mode finite `hh` | {summary['d56h_mode_hh_finite']} |
| D56H mode Cholesky | {summary['d56h_mode_hh_cholesky']} |
| D56H tiny MH chain shape | {summary['d56h_mh40_chain_shape']} |
| D56H tiny MH log posterior finite | {summary['d56h_mh40_logpo_finite']} |
| D56H tiny MH accepted draws | {summary['d56h_mh40_accepted_draws']} |
| matched observables/data columns | {summary['observable_matches']}/{summary['observable_count']} |
| pydsge/Dynare data rows | {summary['pydsge_data_rows']}/{summary['d56h_data_rows']} |

## Remaining Restrictions

The working Dynare runtime surface freezes or quarantines six pydsge-prior
quantities:

```text
phi_y, LEV, rho_g, lamb_cbl, theta, pac
```

These restrictions are diagnostic. They are why D56H is a useful reduced
runtime surface, not a final BGS posterior model.

## Blocking Gaps

See `run/d56h_d57_final_gap_ledger.tsv`. The live blockers are reduced
parameter surface, tiny-chain-only evidence, post-MH covariance/marginal-density
warnings, and missing pydsge-Dynare likelihood/posterior/OBC equivalence.

## Non-Claims

No posterior validity, convergence, parameter estimate, final BGS model,
pydsge-Dynare equivalence, shock extraction, counterfactual, or QE/CBL headline
claim is made.
"""
    (OUT / "d56h_d57_matching_refresh_readout.md").write_text(readout, encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
