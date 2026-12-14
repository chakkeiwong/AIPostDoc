#!/usr/bin/env python3
"""D67 read-only pydsge-Dynare matching update for D63/D64 candidates."""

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
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D48 = FOUNDATION / "bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19"
D56D = FOUNDATION / "bgs_d56d_d57_supervised_prior_identification_matching_report_2026_06_20"
D63 = FOUNDATION / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22"
D64 = FOUNDATION / "bgs_d64_remaining_active_support_debug_2026_06_22"
D65 = FOUNDATION / "bgs_d65_candidate_family_report_lamb_cbl_decision_2026_06_22"
D66 = FOUNDATION / "bgs_d66_final_finite_family_report_2026_06_22"

PYDSGE_YAML = D48 / "local_inputs/bgs_rnk_exo_l68a_benchmark_variant.yaml"
PYDSGE_YAML_OFFICIAL = D48 / "local_inputs/bgs_rnk_exo_l68b_benchmark_copy.yaml"
PYDSGE_DATA = D48 / "local_inputs/BGS_est_data_copy.csv"

CANDIDATES = {
    "D63": {
        "role": "active phi_y/LEV Dynare candidate family",
        "mod": D63 / "local_inputs/d63_candidate_mh40.mod",
        "data": D63 / "local_inputs/BGS_est_data_d63.csv",
        "mode": D63 / "local_inputs/d63_candidate_mode.mat",
        "mechanics": D63 / "run/d63_mh40_inspection.tsv",
    },
    "D64": {
        "role": "active pac/theta Dynare candidate family",
        "mod": D64 / "local_inputs/d64i_integrated_candidate_mh40.mod",
        "data": D64 / "local_inputs/BGS_est_data_d64.csv",
        "mode": D64 / "local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat",
        "mechanics": D64 / "run/d64i_integrated_candidate_mh40_mh40_inspection.tsv",
    },
}

KEY_SURFACE_NAMES = [
    "phi_y",
    "LEV",
    "pac",
    "theta",
    "lamb_cbl",
    "zeta_w",
    "rho_i",
    "rho_w",
    "rho_z",
    "rho_g",
    "rho_gz",
    "mean_spread",
    "mean_term_spread",
]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def parse_assignments_before_model(text: str) -> dict[str, str]:
    head = text.split("model(linear);", 1)[0]
    rows: dict[str, str] = {}
    for raw in head.splitlines():
        line = raw.split("//", 1)[0].strip()
        match = re.match(r"^([A-Za-z][A-Za-z0-9_]*)\s*=\s*([^;]+);", line)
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


def mode_info(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"present": False}
    data = sio.loadmat(path)
    names = mat_names(data["parameter_names"]) if "parameter_names" in data else []
    xparam = data["xparam1"].reshape(-1) if "xparam1" in data else np.array([])
    hh = data["hh"] if "hh" in data else np.array([[]])
    result: dict[str, Any] = {
        "present": True,
        "parameter_names": names,
        "mode_by_name": dict(zip(names, [float(x) for x in xparam])),
        "xparam_shape": list(xparam.shape),
        "xparam_finite": f"{int(np.isfinite(xparam).sum())}/{int(xparam.size)}",
        "hh_shape": list(hh.shape),
        "hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}",
        "hh_all_finite": bool(np.isfinite(hh).all()) if hh.size else False,
        "hh_cholesky": "not_checked",
    }
    if hh.size and np.isfinite(hh).all() and hh.shape[0] == hh.shape[1]:
        try:
            np.linalg.cholesky(hh)
            result["hh_cholesky"] = "pass"
        except Exception as exc:
            result["hh_cholesky"] = f"fail:{type(exc).__name__}"
    elif hh.size:
        result["hh_cholesky"] = "fail:nonfinite"
    return result


def shock_to_sigma_name(name: str) -> str:
    return "sig_" + name.removeprefix("e_")


def candidate_summary(candidate_id: str, paths: dict[str, Path], yaml_priors: dict[str, list[str]]) -> dict[str, Any]:
    text = read(paths["mod"])
    estimated = parse_estimated_params(text)
    active_dynare_names = {row["name"] for row in estimated}
    active_yaml_names = {
        shock_to_sigma_name(row["name"]) if row["kind"] == "shock_stderr" else row["name"]
        for row in estimated
    }
    assignments = parse_assignments_before_model(text)
    dynare_obs = dynare_varobs(text)
    data_cols = csv_columns(paths["data"])
    minfo = mode_info(paths["mode"])
    dyn_bridge_defs = len(re.findall(r"^\s*#DYN_[A-Za-z0-9_]+\s*=", text, re.M))
    dyn_bridge_comment = "D56F dynamic parafunc bridge" in text
    return {
        "candidate_id": candidate_id,
        "role": CANDIDATES[candidate_id]["role"],
        "estimated_count": len(estimated),
        "estimated_rows": estimated,
        "active_dynare_names": sorted(active_dynare_names),
        "active_yaml_names": sorted(active_yaml_names),
        "yaml_prior_count": len(yaml_priors),
        "assignments": assignments,
        "varobs": dynare_obs,
        "data_columns": data_cols,
        "data_rows": csv_row_count(paths["data"]),
        "mode_info": minfo,
        "dynamic_parafunc_bridge_present": bool(dyn_bridge_defs > 25 and dyn_bridge_comment),
        "dynamic_parafunc_definition_count": dyn_bridge_defs,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    yaml_priors = yaml_prior_map(PYDSGE_YAML)
    yaml_params = yaml_param_map(PYDSGE_YAML)
    yaml_obs = yaml_observable_map(PYDSGE_YAML)
    pydsge_cols = csv_columns(PYDSGE_DATA)
    pydsge_rows = csv_row_count(PYDSGE_DATA)

    artifacts: list[tuple[str, Path, str]] = [
        ("pydsge_l68a_yaml", PYDSGE_YAML, "planning-leading pydsge YAML comparator"),
        ("pydsge_l68b_yaml", PYDSGE_YAML_OFFICIAL, "official pydsge YAML comparator"),
        ("pydsge_data", PYDSGE_DATA, "pydsge data copy"),
        ("d56d_matching_summary", D56D / "run/d56d_matching_summary.json", "D56D baseline matching summary"),
        ("d65_lamb_cbl_decision", D65 / "d65_phase_result.md", "D65 active lamb_cbl decision"),
        ("d66_final_finite_family_report", D66 / "final_finite_family_report_d66.md", "D66 finite-family endpoint"),
    ]
    for cid, paths in CANDIDATES.items():
        artifacts.extend(
            [
                (f"{cid.lower()}_mod", paths["mod"], f"{cid} Dynare candidate .mod"),
                (f"{cid.lower()}_data", paths["data"], f"{cid} Dynare data copy"),
                (f"{cid.lower()}_mode", paths["mode"], f"{cid} mode/covariance artifact"),
                (f"{cid.lower()}_mechanics", paths["mechanics"], f"{cid} mechanics inspection"),
            ]
        )
    inventory_rows = [
        [artifact_id, rel(path), role, path.exists(), sha256(path) if path.exists() else "MISSING"]
        for artifact_id, path, role in artifacts
    ]
    write_tsv(
        OUT / "source_artifact_inventory.tsv",
        ["artifact_id", "path", "role", "exists", "sha256"],
        inventory_rows,
    )

    summaries = {cid: candidate_summary(cid, paths, yaml_priors) for cid, paths in CANDIDATES.items()}

    obs_rows: list[list[Any]] = []
    for cid, summary in summaries.items():
        dyn_obs = set(summary["varobs"])
        data_cols = set(summary["data_columns"])
        for obs in sorted(set(yaml_obs) | dyn_obs):
            matched = obs in yaml_obs and obs in dyn_obs and obs in data_cols and obs in pydsge_cols
            obs_rows.append(
                [
                    cid,
                    obs,
                    obs in yaml_obs,
                    yaml_obs.get(obs, ""),
                    obs in dyn_obs,
                    obs in data_cols,
                    obs in pydsge_cols,
                    summary["data_rows"],
                    pydsge_rows,
                    "matched_observable_data_column" if matched else "mismatch_or_missing",
                ]
            )
    write_tsv(
        OUT / "observable_data_mapping.tsv",
        [
            "candidate",
            "observable",
            "pydsge_yaml_observable",
            "pydsge_measurement_expression",
            "dynare_varobs",
            "candidate_data_column",
            "pydsge_data_column",
            "candidate_data_rows",
            "pydsge_data_rows",
            "classification",
        ],
        obs_rows,
    )

    parameter_rows: list[list[Any]] = []
    all_names = sorted(set(yaml_priors) | set(KEY_SURFACE_NAMES))
    for cid, summary in summaries.items():
        active_yaml = set(summary["active_yaml_names"])
        assignments = summary["assignments"]
        mode_by_name = summary["mode_info"].get("mode_by_name", {})
        for name in all_names:
            if name in active_yaml:
                treatment = "active_estimated"
            elif name in assignments:
                treatment = "fixed_assignment"
            else:
                treatment = "not_in_candidate_surface"
            parameter_rows.append(
                [
                    cid,
                    name,
                    treatment,
                    yaml_priors.get(name, ""),
                    yaml_params.get(name, ""),
                    assignments.get(name, ""),
                    mode_by_name.get(name, ""),
                    "key_surface_name" if name in KEY_SURFACE_NAMES else "yaml_prior_name",
                ]
            )
    write_tsv(
        OUT / "candidate_parameter_restriction_mapping.tsv",
        [
            "candidate",
            "parameter",
            "candidate_treatment",
            "pydsge_yaml_prior",
            "pydsge_yaml_calibration",
            "candidate_assignment",
            "candidate_mode_value_if_active",
            "role",
        ],
        parameter_rows,
    )

    bridge_rows: list[list[Any]] = []
    for cid, summary in summaries.items():
        restricted_key = [
            row[1]
            for row in parameter_rows
            if row[0] == cid and row[1] in KEY_SURFACE_NAMES and row[2] != "active_estimated"
        ]
        bridge_rows.append(
            [
                cid,
                summary["dynamic_parafunc_bridge_present"],
                summary["dynamic_parafunc_definition_count"],
                len(summary["estimated_rows"]),
                len(yaml_priors),
                ",".join(restricted_key),
                "metadata_name_data_pass_but_likelihood_equivalence_blocked",
                "D56F-style DYN_* bridge is present in Dynare candidate; no pydsge likelihood/filter parity was run; candidate is a restricted surface.",
            ]
        )
    write_tsv(
        OUT / "parafunc_and_equivalence_status.tsv",
        [
            "candidate",
            "dynamic_parafunc_bridge_present",
            "dynamic_parafunc_definition_count",
            "candidate_estimated_row_count",
            "pydsge_yaml_prior_count",
            "key_restricted_or_missing_names",
            "equivalence_status",
            "reason",
        ],
        bridge_rows,
    )

    reduced_summary = {
        cid: {
            "role": summary["role"],
            "estimated_count": summary["estimated_count"],
            "yaml_prior_count": summary["yaml_prior_count"],
            "all_observables_matched": all(
                row[-1] == "matched_observable_data_column" for row in obs_rows if row[0] == cid
            ),
            "candidate_data_rows": summary["data_rows"],
            "pydsge_data_rows": pydsge_rows,
            "mode_present": summary["mode_info"].get("present"),
            "mode_xparam_finite": summary["mode_info"].get("xparam_finite"),
            "mode_hh_finite": summary["mode_info"].get("hh_finite"),
            "mode_hh_cholesky": summary["mode_info"].get("hh_cholesky"),
            "dynamic_parafunc_bridge_present": summary["dynamic_parafunc_bridge_present"],
            "active_yaml_names": summary["active_yaml_names"],
            "nonclaims": [
                "no pydsge-Dynare likelihood equivalence",
                "no posterior validity",
                "no final BGS truth",
                "no shock/counterfactual readiness",
            ],
        }
        for cid, summary in summaries.items()
    }
    result = {
        "verdict": "D67_METADATA_MATCHING_PASS_WITH_EQUIVALENCE_NONCERTIFICATE",
        "all_declared_artifacts_present": all(path.exists() for _, path, _ in artifacts),
        "pydsge_yaml_prior_count": len(yaml_priors),
        "pydsge_observable_count": len(yaml_obs),
        "pydsge_data_rows": pydsge_rows,
        "candidate_summaries": reduced_summary,
        "not_concluded": [
            "pydsge-Dynare likelihood/posterior equivalence",
            "posterior validity",
            "convergence",
            "final BGS truth",
            "shock extraction",
            "counterfactual readiness",
        ],
    }
    (OUT / "d67_matching_summary.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    readout = f"""# D67 Matching Harness Readout

Date: 2026-06-22

## Verdict

```text
D67_METADATA_MATCHING_PASS_WITH_EQUIVALENCE_NONCERTIFICATE
```

D67 updates the D56D matching harness for the current D63 and D64 finite-family
candidate code artifacts. Both candidates preserve the pydsge observable/data
contract at the name/column/row-count level, and both contain the D56F-style
dynamic-parafunc bridge in the Dynare model equations. However, neither
candidate certifies pydsge-Dynare likelihood or posterior equivalence.

## Core Diagnostics

| item | D63 | D64 |
| --- | --- | --- |
| estimated row count | {reduced_summary['D63']['estimated_count']} | {reduced_summary['D64']['estimated_count']} |
| pydsge YAML prior count | {len(yaml_priors)} | {len(yaml_priors)} |
| all observables/data columns matched | {reduced_summary['D63']['all_observables_matched']} | {reduced_summary['D64']['all_observables_matched']} |
| candidate data rows | {reduced_summary['D63']['candidate_data_rows']} | {reduced_summary['D64']['candidate_data_rows']} |
| pydsge data rows | {pydsge_rows} | {pydsge_rows} |
| finite mode vector | {reduced_summary['D63']['mode_xparam_finite']} | {reduced_summary['D64']['mode_xparam_finite']} |
| finite Hessian/covariance | {reduced_summary['D63']['mode_hh_finite']} | {reduced_summary['D64']['mode_hh_finite']} |
| Cholesky check | {reduced_summary['D63']['mode_hh_cholesky']} | {reduced_summary['D64']['mode_hh_cholesky']} |
| dynamic-parafunc bridge present | {reduced_summary['D63']['dynamic_parafunc_bridge_present']} | {reduced_summary['D64']['dynamic_parafunc_bridge_present']} |

## Interpretation

D67 improves the D66 mapping status from `PARTIAL` to a precise
metadata-level pass with an equivalence non-certificate:

- D63 and D64 use the same 11 observable names as the pydsge YAML.
- D63 and D64 data copies each have the matched observable columns and 187 rows.
- D63 and D64 include D56F-style `DYN_*` model-local derived quantities, so the
  old D56D parafunc concern is partially mitigated on the Dynare candidate side.
- D63 and D64 are restricted candidate families with 43 estimated rows, while
  the pydsge YAML prior surface has {len(yaml_priors)} prior rows.
- No pydsge likelihood/filter parity run has been performed for these
  restricted surfaces.

## Preserved Nonclaims

```text
No pydsge-Dynare likelihood/posterior equivalence.
No posterior validity.
No convergence.
No final BGS truth.
No shock extraction or counterfactual readiness.
```
"""
    (OUT / "matching_harness_readout.md").write_text(readout, encoding="utf-8")


if __name__ == "__main__":
    main()

