#!/usr/bin/env python3
"""D56D read-only Dynare-pydsge matching and boundary diagnostic harness."""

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
D56C_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56c_dynare_mode_covariance_protocol_2026_06_20"
)

PYDSGE_L68A = D48_PACKAGE / "local_inputs/bgs_rnk_exo_l68a_benchmark_variant.yaml"
PYDSGE_L68B = D48_PACKAGE / "local_inputs/bgs_rnk_exo_l68b_benchmark_copy.yaml"
PYDSGE_DATA = D48_PACKAGE / "local_inputs/BGS_est_data_copy.csv"
D54A_RESULT = D48_PACKAGE / "run/d54a_dual_output_100step_result.json"
D55_SUMMARY = D55_PACKAGE / "run/d55_alignment_summary.json"
D55_COMPONENTS = D55_PACKAGE / "run/d55_component_coverage.tsv"
D56C_MOD = D56C_PACKAGE / "local_inputs/d56c_mode.mod"
D56C_DATA = D56C_PACKAGE / "local_inputs/BGS_est_data_d56c.csv"
D56C_MODE = D56C_PACKAGE / "local_inputs/d56c_mode/Output/d56c_mode_mode.mat"
D56C_RESULT = D56C_PACKAGE / "dynare_mode_covariance_result.md"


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
        reader = csv.reader(handle, delimiter=delimiter)
        return next(reader)


def csv_row_count(path: Path) -> int:
    first = path.read_text(encoding="utf-8").splitlines()[0]
    delimiter = ";" if first.count(";") > first.count(",") else ","
    with path.open(newline="", encoding="utf-8") as handle:
        return sum(1 for _ in csv.reader(handle, delimiter=delimiter)) - 1


def dynare_block(text: str, name: str) -> str:
    match = re.search(rf"{name}\s*;(.*?)end\s*;", text, re.S)
    return match.group(1) if match else ""


def dynare_varobs(text: str) -> list[str]:
    match = re.search(r"varobs\s+(.*?);", text, re.S)
    if not match:
        return []
    return [token for token in re.split(r"\s+", match.group(1).strip()) if token]


def parse_estimated_params(text: str) -> list[dict[str, Any]]:
    block = dynare_block(text, "estimated_params")
    rows: list[dict[str, Any]] = []
    for raw in block.splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        parts = [part.strip() for part in line.split(",")]
        if not parts:
            continue
        if parts[0].startswith("stderr "):
            name = parts[0].split(None, 1)[1].strip()
            values = parts[1:]
            kind = "shock_stderr"
        else:
            name = parts[0]
            values = parts[1:]
            kind = "parameter"
        if len(values) != 6:
            continue
        rows.append(
            {
                "name": name,
                "kind": kind,
                "init": values[0],
                "lb": values[1],
                "ub": values[2],
                "dynare_prior": values[3],
                "prior_p1": values[4],
                "prior_p2": values[5],
            }
        )
    return rows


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


def yaml_prior_map(path: Path) -> dict[str, list[str]]:
    text = read(path)
    section = yaml_like_section(text, r"^\s{2}prior:\s*$", [r"^\s{2}[A-Za-z_].*:\s*$"])
    rows: dict[str, list[str]] = {}
    for line in section.splitlines():
        line = line.split("#", 1)[0].rstrip()
        match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*(\[.*\])\s*$", line)
        if match:
            rows[match.group(1)] = split_bracket_list(match.group(2))
    return rows


def yaml_param_map(path: Path) -> dict[str, str]:
    text = read(path)
    section = yaml_like_section(
        text,
        r"^\s{2}parameters:\s*$",
        [r"^\s{2}covariances:\s*$", r"^estimation:\s*$"],
    )
    rows: dict[str, str] = {}
    for line in section.splitlines():
        line = line.split("#", 1)[0].rstrip()
        match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*(.*?)\s*$", line)
        if match:
            rows[match.group(1)] = match.group(2).strip()
    return rows


def yaml_observable_map(path: Path) -> dict[str, str]:
    text = read(path)
    section = yaml_like_section(text, r"^\s{2}observables:\s*$", [r"^calibration:\s*$"])
    rows: dict[str, str] = {}
    for line in section.splitlines():
        line = line.split("#", 1)[0].rstrip()
        match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*(.*?)\s*$", line)
        if match:
            rows[match.group(1)] = match.group(2).strip()
    return rows


def mat_names(values: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def to_float(value: Any) -> float:
    try:
        return float(value)
    except Exception:
        return float("nan")


def support_position(mode: float, lb: float, ub: float) -> tuple[str, float, float]:
    if not np.isfinite(mode) or not np.isfinite(lb) or not np.isfinite(ub):
        return ("unknown", float("nan"), float("nan"))
    lower_gap = mode - lb
    upper_gap = ub - mode
    width = ub - lb
    if width <= 0:
        return ("invalid_support", lower_gap, upper_gap)
    relative_lower = lower_gap / width
    relative_upper = upper_gap / width
    if lower_gap <= max(1e-6, 0.005 * width):
        status = "near_or_at_lower_bound"
    elif upper_gap <= max(1e-6, 0.005 * width):
        status = "near_or_at_upper_bound"
    else:
        status = "interior"
    return (status, relative_lower, relative_upper)


def shock_to_sigma_name(name: str) -> str:
    return "sig_" + name.removeprefix("e_")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    artifacts = [
        ("pydsge_l68a_yaml", PYDSGE_L68A, "planning-leading pydsge L68-A benchmark YAML"),
        ("pydsge_l68b_yaml", PYDSGE_L68B, "official pydsge L68-B comparator YAML"),
        ("pydsge_data", PYDSGE_DATA, "pydsge benchmark data copy"),
        ("d54a_result", D54A_RESULT, "D54-A two-lane 100-step pydsge mechanics result"),
        ("d55_summary", D55_SUMMARY, "D55 pydsge-Dynare component alignment summary"),
        ("d55_components", D55_COMPONENTS, "D55 component coverage table"),
        ("d56c_mod", D56C_MOD, "D56-C Dynare real-mode bridge"),
        ("d56c_data", D56C_DATA, "D56-C Dynare data copy"),
        ("d56c_mode", D56C_MODE, "D56-C real Dynare mode artifact"),
        ("d56c_result", D56C_RESULT, "D56-C mode/covariance result note"),
    ]
    inventory_rows = []
    for artifact_id, path, role in artifacts:
        inventory_rows.append([artifact_id, rel(path), role, path.exists(), sha256(path) if path.exists() else "MISSING"])
    write_tsv(
        OUT / "source_artifact_inventory.tsv",
        ["artifact_id", "path", "role", "exists", "sha256"],
        inventory_rows,
    )

    dynare_text = read(D56C_MOD)
    dynare_estimated = parse_estimated_params(dynare_text)
    yaml_priors = yaml_prior_map(PYDSGE_L68A)
    yaml_params = yaml_param_map(PYDSGE_L68A)

    mode_data = sio.loadmat(D56C_MODE)
    mode_names = mat_names(mode_data["parameter_names"])
    xparam = mode_data["xparam1"].reshape(-1)
    hh = mode_data["hh"]
    fval = float(np.asarray(mode_data["fval"]).reshape(-1)[0])
    mode_by_name = dict(zip(mode_names, xparam))
    finite_hh_by_name: dict[str, tuple[int, int, int]] = {}
    for idx, name in enumerate(mode_names):
        row_finite = int(np.isfinite(hh[idx, :]).sum())
        col_finite = int(np.isfinite(hh[:, idx]).sum())
        total = int(hh.shape[0])
        finite_hh_by_name[name] = (row_finite, col_finite, total)

    mapping_rows = []
    for row in dynare_estimated:
        dynare_name = row["name"]
        yaml_name = shock_to_sigma_name(dynare_name) if row["kind"] == "shock_stderr" else dynare_name
        yaml_prior = yaml_priors.get(yaml_name, "")
        yaml_calib = yaml_params.get(yaml_name, "")
        mode_name = dynare_name
        mode_value = mode_by_name.get(mode_name, np.nan)
        lb = to_float(row["lb"])
        ub = to_float(row["ub"])
        bound_status, rel_lower, rel_upper = support_position(float(mode_value), lb, ub)
        row_finite, col_finite, total = finite_hh_by_name.get(mode_name, (0, 0, int(hh.shape[0])))
        mapping_rows.append(
            [
                dynare_name,
                row["kind"],
                yaml_name,
                yaml_name in yaml_priors,
                yaml_prior,
                yaml_calib,
                row["init"],
                row["lb"],
                row["ub"],
                row["dynare_prior"],
                row["prior_p1"],
                row["prior_p2"],
                f"{float(mode_value):.10g}" if np.isfinite(mode_value) else "NaN",
                bound_status,
                f"{rel_lower:.6g}" if np.isfinite(rel_lower) else "NaN",
                f"{rel_upper:.6g}" if np.isfinite(rel_upper) else "NaN",
                f"{row_finite}/{total}",
                f"{col_finite}/{total}",
                "yes" if row_finite < total or col_finite < total else "no",
            ]
        )
    write_tsv(
        OUT / "parameter_mapping_dynare_pydsge.tsv",
        [
            "dynare_name",
            "kind",
            "yaml_name",
            "yaml_prior_present",
            "yaml_prior",
            "yaml_calibration",
            "dynare_init",
            "dynare_lb",
            "dynare_ub",
            "dynare_prior",
            "dynare_prior_p1",
            "dynare_prior_p2",
            "d56c_mode_value",
            "mode_bound_status",
            "relative_lower_gap",
            "relative_upper_gap",
            "hh_row_finite",
            "hh_col_finite",
            "hh_nonfinite_in_row_or_col",
        ],
        mapping_rows,
    )

    data_cols_d56c = csv_columns(D56C_DATA)
    data_cols_pydsge = csv_columns(PYDSGE_DATA)
    nobs_d56c = csv_row_count(D56C_DATA)
    nobs_pydsge = csv_row_count(PYDSGE_DATA)
    yaml_obs = yaml_observable_map(PYDSGE_L68A)
    dynare_obs = dynare_varobs(dynare_text)
    obs_rows = []
    for obs in sorted(set(yaml_obs) | set(dynare_obs)):
        obs_rows.append(
            [
                obs,
                obs in yaml_obs,
                yaml_obs.get(obs, ""),
                obs in dynare_obs,
                obs in data_cols_d56c,
                obs in data_cols_pydsge,
                "matched_observable_data_column"
                if obs in yaml_obs and obs in dynare_obs and obs in data_cols_d56c
                else "mismatch_or_non_used_column",
            ]
        )
    write_tsv(
        OUT / "observable_data_mapping.tsv",
        [
            "observable",
            "pydsge_yaml_observable",
            "pydsge_measurement_expression",
            "dynare_varobs",
            "d56c_data_column",
            "pydsge_data_column",
            "classification",
        ],
        obs_rows,
    )

    boundary_names = {"rho_g", "lamb_cbl", "theta", "pac"}
    ledger_rows = []
    dynare_names = {row["name"] for row in dynare_estimated}
    for name in sorted(boundary_names):
        dynare_row = next((row for row in dynare_estimated if row["name"] == name), None)
        yaml_prior = yaml_priors.get(name, "")
        yaml_calib = yaml_params.get(name, "")
        if dynare_row is None:
            ledger_rows.append(
                [
                    name,
                    "not_estimated_in_d56c",
                    yaml_prior,
                    yaml_calib,
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "quarantined_or_calibrated; cannot be current Hessian row but may affect surface",
                ]
            )
            continue
        mode_value = float(mode_by_name.get(name, np.nan))
        lb = to_float(dynare_row["lb"])
        ub = to_float(dynare_row["ub"])
        bound_status, rel_lower, rel_upper = support_position(mode_value, lb, ub)
        row_finite, col_finite, total = finite_hh_by_name.get(name, (0, 0, int(hh.shape[0])))
        ledger_rows.append(
            [
                name,
                "estimated_in_d56c" if name in dynare_names else "not_estimated",
                yaml_prior,
                yaml_calib,
                dynare_row["lb"],
                dynare_row["ub"],
                dynare_row["dynare_prior"],
                f"{mode_value:.10g}" if np.isfinite(mode_value) else "NaN",
                bound_status,
                f"row {row_finite}/{total}; col {col_finite}/{total}",
                "D56-C direct boundary/Hessian suspect" if name in {"rho_g", "lamb_cbl"} else "D56-B quarantine/background surface parameter",
            ]
        )
    write_tsv(
        OUT / "prior_boundary_issue_ledger.tsv",
        [
            "name",
            "d56c_status",
            "yaml_prior",
            "yaml_calibration",
            "dynare_lb",
            "dynare_ub",
            "dynare_prior",
            "d56c_mode_value",
            "mode_bound_status",
            "hh_finiteness",
            "diagnostic_disposition",
        ],
        ledger_rows,
    )

    all_hh_finite = bool(np.isfinite(hh).all())
    nonfinite_positions = np.argwhere(~np.isfinite(hh))
    nonfinite_pairs = [
        [mode_names[i], mode_names[j], int(i), int(j)]
        for i, j in nonfinite_positions[:1000]
    ]
    write_tsv(
        OUT / "hessian_nonfinite_pairs.tsv",
        ["row_parameter", "column_parameter", "row_index", "column_index"],
        nonfinite_pairs,
    )

    d55_summary = json.loads(read(D55_SUMMARY))
    d54a_summary = json.loads(read(D54A_RESULT))
    summary = {
        "d56d_harness_verdict": "D56D_A_MATCHING_HARNESS_BUILT",
        "artifact_count": len(artifacts),
        "all_artifacts_present": all(path.exists() for _, path, _ in artifacts),
        "d56c_fval": fval,
        "d56c_xparam_finite": f"{int(np.isfinite(xparam).sum())}/{int(xparam.size)}",
        "d56c_hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}",
        "d56c_hh_all_finite": all_hh_finite,
        "d56c_hh_nonfinite_entries": int((~np.isfinite(hh)).sum()),
        "d56c_mode_parameter_count": int(xparam.size),
        "dynare_estimated_count": len(dynare_estimated),
        "dynare_varobs_count": len(dynare_obs),
        "d56c_data_rows": nobs_d56c,
        "pydsge_data_rows": nobs_pydsge,
        "observable_match_count": sum(
            1 for row in obs_rows if row[-1] == "matched_observable_data_column"
        ),
        "d55_full_certificate_pass": d55_summary.get("full_certificate_pass"),
        "d54a_l68a_backend_present": "l68a_benchmark" in json.dumps(d54a_summary),
        "primary_boundary_suspects": ["rho_g", "lamb_cbl"],
        "not_concluded": [
            "final BGS model",
            "posterior validity",
            "convergence",
            "parameter estimates",
            "pydsge-Dynare equivalence",
            "shock extraction",
            "counterfactual",
        ],
    }
    (OUT / "d56d_matching_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    readout = f"""# D56D-A Matching Harness Readout

Date: 2026-06-20

## Verdict

```text
D56D_A_MATCHING_HARNESS_BUILT_WITH_BOUNDARY_BLOCKER_VISIBLE
```

The harness resolved all declared D55/D54/D56-C source artifacts and built
parameter, observable/data, and prior-boundary tables for the planning-leading
Dynare-pydsge comparison.

## Core Diagnostics

| item | value |
| --- | --- |
| source artifacts present | {summary['all_artifacts_present']} |
| Dynare active estimated entries | {summary['dynare_estimated_count']} |
| D56-C mode parameter count | {summary['d56c_mode_parameter_count']} |
| D56-C finite `xparam1` | {summary['d56c_xparam_finite']} |
| D56-C finite `hh` | {summary['d56c_hh_finite']} |
| D56-C nonfinite `hh` entries | {summary['d56c_hh_nonfinite_entries']} |
| Dynare observables | {summary['dynare_varobs_count']} |
| matched observable/data columns | {summary['observable_match_count']} |
| D56-C data rows | {summary['d56c_data_rows']} |
| pydsge data rows | {summary['pydsge_data_rows']} |

## Boundary Interpretation

`rho_g` and `lamb_cbl` remain the direct D56-C boundary/Hessian suspects.
`theta` and `pac` are not active estimated rows in D56-C because they are under
the inherited D56-B prior-warning quarantine; they may still shape the surface
through calibration but are not the immediate nonfinite-Hessian row names.

The next safe frontier is to create explicit package-local repair variants for
the direct suspects and run bounded parser/mode diagnostics. These variants are
diagnostic hypotheses only, not production prior-policy changes.

## Preserved Non-Claims

This harness does not certify posterior validity, convergence, parameter
estimates, branch truth, final BGS model correctness, shock extraction,
counterfactual replication, QE/CBL headline validity, or pydsge-Dynare
equivalence.
"""
    (OUT / "matching_harness_readout.md").write_text(readout, encoding="utf-8")


if __name__ == "__main__":
    main()
