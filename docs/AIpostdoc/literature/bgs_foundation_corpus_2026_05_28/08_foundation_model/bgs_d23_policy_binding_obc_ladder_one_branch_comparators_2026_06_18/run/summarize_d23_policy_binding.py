#!/usr/bin/env python3
"""Summarize D23 policy-binding OccBin results."""

from __future__ import annotations

import csv
import math
import subprocess
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent

CANDIDATES = [
    "cand_l64a_l68a_eq8a",
    "cand_l64b_l68a_eq8a",
    "cand_l64a_l68b_eq8a",
    "cand_l64a_l68a_eq8b",
]

SHOCKS = {
    "m130": ("e_r", -1.30),
    "m140": ("e_r", -1.40),
    "m145": ("e_r", -1.45),
    "m150": ("e_r", -1.50),
    "m175": ("e_r", -1.75),
    "m200": ("e_r", -2.00),
}

WATCH_GROUPS = {
    "policy": ["r", "rn", "rd", "rr"],
    "financial": ["mu", "nu_k", "nu_b", "nu_n", "n", "nn", "omeg", "lev", "kb", "bb"],
    "qe_cbl": ["eps_qe_b", "eps_qe_b_GDP", "eps_qe_k", "eps_qe_k_GDP", "cbl", "qe_all"],
    "macro": ["y", "c", "l", "Pi", "w", "rn", "r", "rd", "y_gap"],
    "capital_investment": ["k", "i", "q", "rk", "keff", "cap", "di"],
    "growth_helper": ["dy", "dc", "di", "dw"],
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def branch_tuple(candidate: str) -> tuple[str, str, str]:
    parts = candidate.split("_")
    return parts[1].removeprefix("l64"), parts[2].removeprefix("l68"), parts[3].removeprefix("eq8")


def result_path(candidate: str, shock_label: str) -> Path:
    run_name = f"{candidate}_d23_{shock_label}"
    return RUN_DIR / run_name / "Output" / f"{run_name}_results.mat"


def octave_extract(candidate: str, shock_label: str) -> dict[str, str]:
    mat_path = result_path(candidate, shock_label)
    if not mat_path.exists():
        return {"candidate": candidate, "shock_label": shock_label, "status": "MISSING_RESULTS"}
    var_list = sorted({v for values in WATCH_GROUPS.values() for v in values} | {"rn", "r"})
    script = f"""
load('{mat_path}');
vars = cellstr(M_.endo_names);
vals = oo_.occbin.simul.piecewise;
pnames = cellstr(M_.param_names);
pidx = find(strcmp(pnames, 'x_bar'));
if isempty(pidx)
  xbar_value = NaN;
else
  xbar_value = M_.params(pidx);
endif
labels = {{{','.join("'" + item + "'" for item in var_list)}}};
for j=1:numel(labels)
  idx = find(strcmp(vars, labels{{j}}));
  if isempty(idx)
    printf('%s=NA\\n', labels{{j}});
  else
    if columns(vals) == numel(vars)
      series = vals(:, idx)';
    else
      series = vals(idx,:);
    endif
    printf('%s_max_abs=%.15g\\n', labels{{j}}, max(abs(series)));
    printf('%s_p1=%.15g\\n', labels{{j}}, series(1));
  endif
endfor
idx_rn = find(strcmp(vars, 'rn'));
idx_r = find(strcmp(vars, 'r'));
if isempty(idx_rn) || isempty(idx_r) || isnan(xbar_value)
  printf('binding_count=NA\\n');
  printf('first_binding_period=NA\\n');
  printf('max_clamp_error=NA\\n');
  printf('min_rn_minus_xbar=NA\\n');
else
  if columns(vals) == numel(vars)
    rn_series = vals(:, idx_rn)';
    r_series = vals(:, idx_r)';
  else
    rn_series = vals(idx_rn,:);
    r_series = vals(idx_r,:);
  endif
  bind = abs(r_series - xbar_value) < 1e-8;
  printf('binding_count=%d\\n', sum(bind));
  first = find(bind, 1);
  if isempty(first)
    printf('first_binding_period=NA\\n');
  else
    printf('first_binding_period=%d\\n', first);
  endif
  if any(bind)
    printf('max_clamp_error=%.15g\\n', max(abs(r_series(bind)-xbar_value)));
  else
    printf('max_clamp_error=0\\n');
  endif
  printf('min_rn_minus_xbar=%.15g\\n', min(rn_series - xbar_value));
endif
"""
    proc = subprocess.run(
        ["octave", "--no-gui", "--quiet", "--eval", script],
        cwd=RUN_DIR,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    row = {
        "candidate": candidate,
        "shock_label": shock_label,
        "status": "EXTRACT_OK" if proc.returncode == 0 else f"EXTRACT_EXIT_{proc.returncode}",
    }
    for line in proc.stdout.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            row[key.strip()] = value.strip()
    return row


def f(row: dict[str, str], key: str) -> float:
    value = row.get(key, "NA")
    if value == "NA" or value == "":
        return float("nan")
    return float(value)


def group_max(row: dict[str, str], group: str) -> float:
    return max(f(row, f"{var}_max_abs") for var in WATCH_GROUPS[group])


def finite_fmt(value: float) -> str:
    return "NA" if math.isnan(value) else f"{value:.12g}"


def main() -> None:
    command_rows = {row["file"].removesuffix(".mod"): row for row in read_tsv(RUN_DIR / "command_results.tsv")}
    rows: list[dict[str, str]] = []
    for candidate in CANDIDATES:
        l64, l68, eq8 = branch_tuple(candidate)
        for shock_label, (shock_var, shock) in SHOCKS.items():
            run_name = f"{candidate}_d23_{shock_label}"
            extracted = octave_extract(candidate, shock_label)
            command = command_rows.get(run_name, {})
            row = {
                "candidate": candidate,
                "l64": l64,
                "l68": l68,
                "eq8": eq8,
                "shock_label": shock_label,
                "shock_variable": shock_var,
                "shock": f"{shock:.12g}",
                "parser_exit": command.get("parser_exit", "NA"),
                "dynare_exit": command.get("dynare_exit", "NA"),
                "extract_status": extracted.get("status", "NA"),
                "binding_count": extracted.get("binding_count", "NA"),
                "first_binding_period": extracted.get("first_binding_period", "NA"),
                "max_clamp_error": extracted.get("max_clamp_error", "NA"),
                "min_rn_minus_xbar": extracted.get("min_rn_minus_xbar", "NA"),
            }
            for group in WATCH_GROUPS:
                row[f"{group}_max_abs"] = finite_fmt(group_max(extracted, group))
            for var in ["r", "rn", "rd", "mu", "n", "lev", "eps_qe_b_GDP", "eps_qe_k_GDP", "cbl", "qe_all", "y", "y_gap", "k", "i"]:
                row[f"{var}_max_abs"] = extracted.get(f"{var}_max_abs", "NA")
                row[f"{var}_p1"] = extracted.get(f"{var}_p1", "NA")
            rows.append(row)

    path_fields = [
        "candidate", "l64", "l68", "eq8", "shock_label", "shock_variable", "shock",
        "parser_exit", "dynare_exit", "extract_status", "binding_count", "first_binding_period",
        "max_clamp_error", "min_rn_minus_xbar", "policy_max_abs", "macro_max_abs",
        "financial_max_abs", "qe_cbl_max_abs", "capital_investment_max_abs", "growth_helper_max_abs",
        "r_max_abs", "r_p1", "rn_max_abs", "rn_p1", "rd_max_abs", "rd_p1",
        "mu_max_abs", "mu_p1", "n_max_abs", "n_p1", "lev_max_abs", "lev_p1",
        "eps_qe_b_GDP_max_abs", "eps_qe_b_GDP_p1", "eps_qe_k_GDP_max_abs", "eps_qe_k_GDP_p1",
        "cbl_max_abs", "cbl_p1", "qe_all_max_abs", "qe_all_p1", "y_max_abs", "y_p1",
        "y_gap_max_abs", "y_gap_p1", "k_max_abs", "k_p1", "i_max_abs", "i_p1",
    ]
    with (RUN_DIR / "path_signature_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=path_fields)
        writer.writeheader()
        writer.writerows(rows)

    lead = "cand_l64a_l68a_eq8a"
    by_key = {(row["candidate"], row["shock_label"]): row for row in rows}
    delta_rows: list[dict[str, str]] = []
    for candidate in CANDIDATES:
        if candidate == lead:
            continue
        for shock_label in SHOCKS:
            base = by_key[(lead, shock_label)]
            comp = by_key[(candidate, shock_label)]
            delta_rows.append({
                "candidate": candidate,
                "shock_label": shock_label,
                "binding_count_delta_vs_lead": finite_fmt(f(comp, "binding_count") - f(base, "binding_count")),
                "first_binding_period_lead": base["first_binding_period"],
                "first_binding_period_candidate": comp["first_binding_period"],
                "financial_max_delta_vs_lead": finite_fmt(f(comp, "financial_max_abs") - f(base, "financial_max_abs")),
                "macro_max_delta_vs_lead": finite_fmt(f(comp, "macro_max_abs") - f(base, "macro_max_abs")),
                "qe_cbl_max_delta_vs_lead": finite_fmt(f(comp, "qe_cbl_max_abs") - f(base, "qe_cbl_max_abs")),
                "capital_investment_max_delta_vs_lead": finite_fmt(f(comp, "capital_investment_max_abs") - f(base, "capital_investment_max_abs")),
                "mu_p1_delta_vs_lead": finite_fmt(f(comp, "mu_p1") - f(base, "mu_p1")),
                "n_p1_delta_vs_lead": finite_fmt(f(comp, "n_p1") - f(base, "n_p1")),
                "rn_p1_delta_vs_lead": finite_fmt(f(comp, "rn_p1") - f(base, "rn_p1")),
                "r_p1_delta_vs_lead": finite_fmt(f(comp, "r_p1") - f(base, "r_p1")),
            })
    with (RUN_DIR / "lead_relative_branch_deltas.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=list(delta_rows[0].keys()))
        writer.writeheader()
        writer.writerows(delta_rows)

    bind_rows: list[dict[str, str]] = []
    for shock_label in SHOCKS:
        members = [row for row in rows if row["shock_label"] == shock_label]
        bind_rows.append({
            "shock_label": shock_label,
            "binding_counts": ",".join(row["candidate"] + ":" + row["binding_count"] for row in members),
            "first_binding_periods": ",".join(row["candidate"] + ":" + row["first_binding_period"] for row in members),
            "max_clamp_error": finite_fmt(max(f(row, "max_clamp_error") for row in members)),
            "min_rn_minus_xbar_range": finite_fmt(min(f(row, "min_rn_minus_xbar") for row in members)) + ".." + finite_fmt(max(f(row, "min_rn_minus_xbar") for row in members)),
            "mean_financial_max_abs": finite_fmt(sum(f(row, "financial_max_abs") for row in members) / len(members)),
            "mean_macro_max_abs": finite_fmt(sum(f(row, "macro_max_abs") for row in members) / len(members)),
        })
    with (RUN_DIR / "binding_transition_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=list(bind_rows[0].keys()))
        writer.writeheader()
        writer.writerows(bind_rows)


if __name__ == "__main__":
    main()
