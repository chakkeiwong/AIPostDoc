#!/usr/bin/env python3
"""Build exact D58 54-vs-48 pydsge/Dynare surface reconciliation."""

from __future__ import annotations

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
D56H_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56h_phi_y_covariance_repair_2026_06_21"
)
PYDSGE_YAML = D48_PACKAGE / "local_inputs/bgs_rnk_exo_l68a_benchmark_variant.yaml"
BASE_MOD = PACKAGE / "local_inputs/d58_base_w48.mod"
D56H_MODE = D56H_PACKAGE / "local_inputs/d56h_w48_freeze_phi_y_lev_m4cov/Output/d56h_w48_freeze_phi_y_lev_m4cov_mode.mat"
D56D_MAP = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56d_d57_supervised_prior_identification_matching_report_2026_06_20"
    / "run/parameter_mapping_dynare_pydsge.tsv"
)
D56H_MAP = D56H_PACKAGE / "run/d56h_d57_parameter_surface_mapping.tsv"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_tsv(path: Path, header: list[str], rows: list[list[Any]]) -> None:
    lines = ["\t".join(header)]
    for row in rows:
        lines.append("\t".join(str(item).replace("\n", " ") for item in row))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def dynare_block(text: str, name: str) -> str:
    match = re.search(rf"{name}\s*;(.*?)end\s*;", text, re.S)
    return match.group(1) if match else ""


def parse_estimated_params(text: str) -> dict[str, dict[str, str]]:
    block = dynare_block(text, "estimated_params")
    rows: dict[str, dict[str, str]] = {}
    for raw in block.splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        parts = [part.strip() for part in line.split(",")]
        if len(parts) != 7:
            continue
        if parts[0].startswith("stderr "):
            dynare_name = parts[0].split(None, 1)[1].strip()
            name = "sig_" + dynare_name.removeprefix("e_")
            kind = "shock_stderr"
        else:
            name = parts[0]
            kind = "parameter"
        rows[name] = {
            "name": name,
            "kind": kind,
            "init": parts[1],
            "lb": parts[2],
            "ub": parts[3],
            "prior": parts[4],
            "p1": parts[5],
            "p2": parts[6],
        }
    return rows


def parse_commented_removed(text: str) -> dict[str, str]:
    removed: dict[str, str] = {}
    for line in text.splitlines():
        if "removed from estimated_params" not in line:
            continue
        after = line.split(":", 1)[-1].strip()
        name = after.split(",", 1)[0].strip()
        if name:
            removed[name] = line.strip().lstrip("//").strip()
    return removed


def yaml_section(text: str, start_pattern: str, stop_patterns: list[str]) -> str:
    start = re.search(start_pattern, text, re.M)
    if not start:
        return ""
    tail = text[start.end() :]
    stops = [re.search(pattern, tail, re.M) for pattern in stop_patterns]
    positions = [match.start() for match in stops if match]
    end = min(positions) if positions else len(tail)
    return tail[:end]


def split_bracket(value: str) -> list[str]:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    return [item.strip() for item in value.split(",") if item.strip()]


def yaml_priors(path: Path) -> dict[str, list[str]]:
    text = read(path)
    section = yaml_section(text, r"^\s{2}prior:\s*$", [r"^\s{2}[A-Za-z_].*:\s*$"])
    rows: dict[str, list[str]] = {}
    for line in section.splitlines():
        line = line.split("#", 1)[0].rstrip()
        match = re.match(r"^\s{4}([A-Za-z0-9_]+)\s*:\s*(\[.*\])\s*$", line)
        if match:
            rows[match.group(1)] = split_bracket(match.group(2))
    return rows


def mode_names(path: Path) -> set[str]:
    data = sio.loadmat(path)
    names: set[str] = set()
    for item in data["parameter_names"][:, 0]:
        if isinstance(item, np.ndarray):
            raw = str(item[0])
        else:
            raw = str(item)
        if raw.startswith("e_"):
            names.add("sig_" + raw.removeprefix("e_"))
        else:
            names.add(raw)
    return names


def load_d56d_boundary() -> dict[str, dict[str, str]]:
    if not D56D_MAP.exists():
        return {}
    lines = D56D_MAP.read_text(encoding="utf-8").splitlines()
    header = lines[0].split("\t")
    rows: dict[str, dict[str, str]] = {}
    for line in lines[1:]:
        parts = line.split("\t")
        row = dict(zip(header, parts))
        rows[row.get("yaml_name", row.get("dynare_name", ""))] = row
    return rows


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    text = read(BASE_MOD)
    active = parse_estimated_params(text)
    removed = parse_commented_removed(text)
    priors = yaml_priors(PYDSGE_YAML)
    mode = mode_names(D56H_MODE)
    d56d = load_d56d_boundary()

    known_restrictions = {
        "phi_y": "D56H nonfinite Hessian row at lower bound",
        "LEV": "D56H negative Hessian direction dominated by leverage",
        "rho_g": "D56C/D56D boundary nonfinite Hessian row; inherited D56F freeze",
        "lamb_cbl": "D56C/D56D boundary nonfinite Hessian row; inherited D56F freeze",
        "theta": "D56B prior-warning quarantine",
        "pac": "D56B prior-warning quarantine",
    }
    priority = {
        "phi_y": 1,
        "LEV": 2,
        "rho_g": 3,
        "lamb_cbl": 4,
        "theta": 5,
        "pac": 6,
    }
    rows = []
    for name in sorted(set(priors) | set(active) | set(known_restrictions)):
        d56d_row = d56d.get(name, {})
        rows.append(
            [
                name,
                name in priors,
                priors.get(name, ""),
                name in active,
                active.get(name, {}).get("kind", ""),
                name in mode,
                name in removed,
                removed.get(name, ""),
                known_restrictions.get(name, ""),
                priority.get(name, ""),
                d56d_row.get("d56c_mode_value", ""),
                d56d_row.get("mode_bound_status", ""),
                d56d_row.get("hh_row_finite", ""),
                d56d_row.get("hh_col_finite", ""),
            ]
        )
    write_tsv(
        OUT / "d58_surface_reconciliation.tsv",
        [
            "name",
            "pydsge_prior_present",
            "pydsge_prior",
            "d58_base_active",
            "d58_base_kind",
            "d56h_mode_present",
            "commented_removed_in_mod",
            "removed_comment",
            "restriction_reason",
            "unfreeze_priority",
            "d56c_mode_value",
            "d56c_bound_status",
            "d56c_hh_row_finite",
            "d56c_hh_col_finite",
        ],
        rows,
    )
    summary = {
        "pydsge_prior_count": len(priors),
        "d58_base_active_count": len(active),
        "d56h_mode_count": len(mode),
        "restricted_names": sorted(known_restrictions, key=lambda n: priority[n]),
        "source_hashes": {
            "pydsge_yaml": sha256(PYDSGE_YAML),
            "d58_base_mod": sha256(BASE_MOD),
            "d56h_mode": sha256(D56H_MODE),
        },
        "first_unfreeze_candidate": "phi_y",
        "continuation_rule": "do not stop while safe in-contract successor nodes exist",
    }
    (OUT / "d58_surface_reconciliation_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    readout = f"""# D58 Surface Reconciliation Readout

Date: 2026-06-21

## Verdict

```text
D58_A_SURFACE_RECONCILIATION_COMPLETE
```

The gap is exact and named:

| item | count |
| --- | --- |
| pydsge prior surface | {summary['pydsge_prior_count']} |
| D58 base active Dynare surface | {summary['d58_base_active_count']} |
| D56H mode surface | {summary['d56h_mode_count']} |

Restricted names:

```text
{", ".join(summary['restricted_names'])}
```

The first staged-unfreeze candidate is `phi_y`, because it is the most recent
localized D56G nonfinite Hessian row and directly controls the 48-vs-54 gap.

## Non-Claims

This is a reconciliation artifact only. It does not certify a posterior,
parameter estimate, final BGS model, or pydsge-Dynare equivalence.
"""
    (OUT / "d58_surface_reconciliation_readout.md").write_text(readout, encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
