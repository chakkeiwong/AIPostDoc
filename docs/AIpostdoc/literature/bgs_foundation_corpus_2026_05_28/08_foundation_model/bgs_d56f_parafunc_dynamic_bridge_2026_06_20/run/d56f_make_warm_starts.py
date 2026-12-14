#!/usr/bin/env python3
"""Build package-local D56F warm-start mode files from timed-out optimizer logs.

The generated files are initialization scaffolds only. They are not covariance
or posterior evidence; Dynare must still recompute a completed mode file.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
LOGS = PACKAGE / "run/logs"


@dataclass(frozen=True)
class ParamRow:
    name: str
    initial: float
    lower: float
    upper: float
    prior_std: float


SPECS = [
    {
        "variant_id": "d56f_dynamic_parafunc_warm52",
        "mod": LOCAL / "d56f_dynamic_parafunc_mode5.mod",
        "log": LOGS / "d56f_dynamic_mode5_dynare_stdout.log",
        "out": LOCAL / "d56f_dynamic_parafunc_warm52_start_mode.mat",
    },
    {
        "variant_id": "d56f_dynamic_freeze_both_warm50",
        "mod": LOCAL / "d56f_dynamic_freeze_both_mode5.mod",
        "log": LOGS / "d56f_dynamic_freeze_both_mode5_dynare_stdout.log",
        "out": LOCAL / "d56f_dynamic_freeze_both_warm50_start_mode.mat",
    },
]


DONE_RE = re.compile(r"Done for param\s+([A-Za-z0-9_]+)\s*=\s*([-+0-9.eE]+)")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_float(text: str) -> float:
    return float(text.strip())


def parse_estimated_params(mod_path: Path) -> list[ParamRow]:
    text = mod_path.read_text(encoding="utf-8")
    start = text.index("estimated_params;")
    end = text.index("end;", start)
    rows: list[ParamRow] = []
    for raw in text[start:end].splitlines():
        line = raw.strip()
        if not line or line.startswith("//") or line == "estimated_params;":
            continue
        line = line.replace(";", "")
        if line.startswith("stderr "):
            line = line[len("stderr ") :].strip()
        if "," not in line:
            continue
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 7:
            continue
        rows.append(
            ParamRow(
                name=parts[0],
                initial=parse_float(parts[1]),
                lower=parse_float(parts[2]),
                upper=parse_float(parts[3]),
                prior_std=parse_float(parts[-1]),
            )
        )
    if not rows:
        raise RuntimeError(f"No estimated parameters parsed from {mod_path}")
    return rows


def parse_latest_log_values(log_path: Path) -> dict[str, float]:
    values: dict[str, float] = {}
    for name, value in DONE_RE.findall(log_path.read_text(encoding="utf-8", errors="replace")):
        values[name] = float(value)
    return values


def build_warm_start(spec: dict[str, Path | str]) -> dict[str, object]:
    variant_id = str(spec["variant_id"])
    mod_path = Path(spec["mod"])
    log_path = Path(spec["log"])
    out_path = Path(spec["out"])
    rows = parse_estimated_params(mod_path)
    log_values = parse_latest_log_values(log_path)

    xparam = []
    names = []
    source_rows = []
    fallback_count = 0
    clipped_count = 0
    for row in rows:
        source = "optimizer_log"
        value = log_values.get(row.name)
        if value is None:
            value = row.initial
            source = "estimated_params_initial"
            fallback_count += 1
        unclipped_value = value
        if value < row.lower:
            value = row.lower
            clipped_count += 1
        if value > row.upper:
            value = row.upper
            clipped_count += 1
        xparam.append(value)
        names.append(row.name)
        source_rows.append(
            {
                "name": row.name,
                "value": value,
                "unclipped_value": unclipped_value,
                "lower": row.lower,
                "upper": row.upper,
                "source": source,
            }
        )

    xparam1 = np.asarray(xparam, dtype=float).reshape(-1, 1)
    prior_std = np.asarray([row.prior_std for row in rows], dtype=float)
    if np.any(~np.isfinite(xparam1)):
        raise RuntimeError(f"{variant_id}: nonfinite xparam1")
    if np.any(~np.isfinite(prior_std)) or np.any(prior_std <= 0):
        raise RuntimeError(f"{variant_id}: nonpositive/nonfinite prior std")

    hh = np.diag(1.0 / np.square(prior_std))
    parameter_names = np.asarray([[name] for name in names], dtype=object)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sio.savemat(
        out_path,
        {
            "xparam1": xparam1,
            "hh": hh,
            "parameter_names": parameter_names,
            "warm_start_only": np.asarray(["initialization_only_not_covariance_evidence"], dtype=object),
        },
    )

    return {
        "variant_id": variant_id,
        "mod": str(mod_path.relative_to(ROOT)),
        "log": str(log_path.relative_to(ROOT)),
        "out": str(out_path.relative_to(ROOT)),
        "mod_sha256": sha256(mod_path),
        "log_sha256": sha256(log_path),
        "out_sha256": sha256(out_path),
        "parameter_count": len(rows),
        "log_values_used": len([row for row in source_rows if row["source"] == "optimizer_log"]),
        "initial_fallback_count": fallback_count,
        "clipped_count": clipped_count,
        "xparam1_finite": f"{int(np.isfinite(xparam1).sum())}/{int(xparam1.size)}",
        "hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}",
        "non_claim": "Warm-start initialization only; not a completed Dynare mode/covariance artifact.",
        "parameters": source_rows,
    }


def main() -> None:
    manifests = [build_warm_start(spec) for spec in SPECS]
    out_json = PACKAGE / "run/d56f_warm_start_manifest.json"
    out_json.write_text(json.dumps(manifests, indent=2) + "\n", encoding="utf-8")

    header = [
        "variant_id",
        "out",
        "parameter_count",
        "log_values_used",
        "initial_fallback_count",
        "clipped_count",
        "xparam1_finite",
        "hh_finite",
        "out_sha256",
        "non_claim",
    ]
    lines = ["\t".join(header)]
    for item in manifests:
        lines.append("\t".join(str(item[key]) for key in header))
    (PACKAGE / "run/d56f_warm_start_manifest.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
