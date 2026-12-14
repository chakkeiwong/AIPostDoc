#!/usr/bin/env python3
"""Summarize D20 EQ8 investment-shock OccBin results."""

from __future__ import annotations

import csv
import subprocess
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
PKG_DIR = RUN_DIR.parent

CANDIDATES = [
    "cand_l64a_l68a_eq8a",
    "cand_l64a_l68a_eq8b",
    "cand_l64a_l68b_eq8a",
    "cand_l64a_l68b_eq8b",
    "cand_l64b_l68a_eq8a",
    "cand_l64b_l68a_eq8b",
    "cand_l64b_l68b_eq8a",
    "cand_l64b_l68b_eq8b",
]

SHOCKS = {
    "p025": 0.25,
    "m025": -0.25,
}

WATCH_GROUPS = {
    "capital_investment": ["k", "i", "q", "rk", "keff", "cap", "di"],
    "macro": ["y", "c", "l", "Pi", "w", "r", "rn", "rd", "y_gap"],
    "flex": ["kf", "i_f", "qf", "rkf", "yf", "cf", "lf", "rrf"],
    "financial": ["mu", "nu_k", "nu_b", "nu_n", "n", "nn", "omeg", "lev", "kb", "bb"],
    "qe_cbl": ["eps_qe_b", "eps_qe_b_GDP", "eps_qe_k", "eps_qe_k_GDP", "cbl", "qe_all"],
}

PAIR_MAP = {
    ("a", "a"): ("cand_l64a_l68a_eq8a", "cand_l64a_l68a_eq8b"),
    ("a", "b"): ("cand_l64a_l68b_eq8a", "cand_l64a_l68b_eq8b"),
    ("b", "a"): ("cand_l64b_l68a_eq8a", "cand_l64b_l68a_eq8b"),
    ("b", "b"): ("cand_l64b_l68b_eq8a", "cand_l64b_l68b_eq8b"),
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def branch_tuple(candidate: str) -> tuple[str, str, str]:
    parts = candidate.split("_")
    return parts[1].removeprefix("l64"), parts[2].removeprefix("l68"), parts[3].removeprefix("eq8")


def result_path(candidate: str, shock_label: str) -> Path:
    run_name = f"{candidate}_d20_{shock_label}"
    return RUN_DIR / run_name / "Output" / f"{run_name}_results.mat"


def octave_extract(candidate: str, shock_label: str) -> dict[str, str]:
    mat_path = result_path(candidate, shock_label)
    if not mat_path.exists():
        return {
            "candidate": candidate,
            "shock_label": shock_label,
            "status": "MISSING_RESULTS",
        }
    var_list = sorted({v for values in WATCH_GROUPS.values() for v in values} | {"rn", "r", "x_bar"})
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


def main() -> None:
    command_rows = {row["file"].removesuffix(".mod"): row for row in read_tsv(RUN_DIR / "command_results.tsv")}
    rows: list[dict[str, str]] = []
    for candidate in CANDIDATES:
        l64, l68, eq8 = branch_tuple(candidate)
        for shock_label, shock in SHOCKS.items():
            run_name = f"{candidate}_d20_{shock_label}"
            extracted = octave_extract(candidate, shock_label)
            command = command_rows.get(run_name, {})
            row = {
                "candidate": candidate,
                "l64": l64,
                "l68": l68,
                "eq8": eq8,
                "shock_label": shock_label,
                "shock": f"{shock:.12g}",
                "parser_exit": command.get("parser_exit", "NA"),
                "dynare_exit": command.get("dynare_exit", "NA"),
                "extract_status": extracted.get("status", "NA"),
                "binding_count": extracted.get("binding_count", "NA"),
                "first_binding_period": extracted.get("first_binding_period", "NA"),
                "max_clamp_error": extracted.get("max_clamp_error", "NA"),
            }
            for group in WATCH_GROUPS:
                row[f"{group}_max_abs"] = f"{group_max(extracted, group):.12g}"
            for var in ["eps_i", "k", "i", "q", "rk", "kf", "i_f", "qf", "rkf", "mu", "n", "y", "y_gap", "r", "rn"]:
                row[f"{var}_max_abs"] = extracted.get(f"{var}_max_abs", "NA")
                row[f"{var}_p1"] = extracted.get(f"{var}_p1", "NA")
            rows.append(row)

    fieldnames = [
        "candidate", "l64", "l68", "eq8", "shock_label", "shock",
        "parser_exit", "dynare_exit", "extract_status", "binding_count",
        "first_binding_period", "max_clamp_error",
        "capital_investment_max_abs", "macro_max_abs", "flex_max_abs",
        "financial_max_abs", "qe_cbl_max_abs",
        "eps_i_max_abs", "eps_i_p1", "k_max_abs", "k_p1", "i_max_abs", "i_p1",
        "q_max_abs", "q_p1", "rk_max_abs", "rk_p1", "kf_max_abs", "kf_p1",
        "i_f_max_abs", "i_f_p1", "qf_max_abs", "qf_p1", "rkf_max_abs", "rkf_p1",
        "mu_max_abs", "mu_p1", "n_max_abs", "n_p1", "y_max_abs", "y_p1",
        "y_gap_max_abs", "y_gap_p1", "r_max_abs", "r_p1", "rn_max_abs", "rn_p1",
    ]
    with (RUN_DIR / "path_signature_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    pair_rows: list[dict[str, str]] = []
    by_key = {(row["candidate"], row["shock_label"]): row for row in rows}
    for (l64, l68), (cand_a, cand_b) in PAIR_MAP.items():
        for shock_label in SHOCKS:
            a = by_key[(cand_a, shock_label)]
            b = by_key[(cand_b, shock_label)]
            pair_rows.append({
                "l64": l64,
                "l68": l68,
                "shock_label": shock_label,
                "binding_count_delta_b_minus_a": f"{f(b, 'binding_count') - f(a, 'binding_count'):.12g}",
                "capital_investment_max_delta_b_minus_a": f"{f(b, 'capital_investment_max_abs') - f(a, 'capital_investment_max_abs'):.12g}",
                "flex_max_delta_b_minus_a": f"{f(b, 'flex_max_abs') - f(a, 'flex_max_abs'):.12g}",
                "financial_max_delta_b_minus_a": f"{f(b, 'financial_max_abs') - f(a, 'financial_max_abs'):.12g}",
                "k_p1_delta_b_minus_a": f"{f(b, 'k_p1') - f(a, 'k_p1'):.12g}",
                "kf_p1_delta_b_minus_a": f"{f(b, 'kf_p1') - f(a, 'kf_p1'):.12g}",
                "mu_p1_delta_b_minus_a": f"{f(b, 'mu_p1') - f(a, 'mu_p1'):.12g}",
                "n_p1_delta_b_minus_a": f"{f(b, 'n_p1') - f(a, 'n_p1'):.12g}",
                "summary": "EQ8-B differs from EQ8-A under e_i" if abs(f(b, "k_p1") - f(a, "k_p1")) > 1e-10 else "EQ8 still silent in k_p1",
            })
    pair_fields = list(pair_rows[0].keys())
    with (RUN_DIR / "eq8_pair_delta_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=pair_fields)
        writer.writeheader()
        writer.writerows(pair_rows)

    group_rows: list[dict[str, str]] = []
    for shock_label in SHOCKS:
        for eq8 in ["a", "b"]:
            members = [row for row in rows if row["shock_label"] == shock_label and row["eq8"] == eq8]
            group_rows.append({
                "shock_label": shock_label,
                "eq8": eq8,
                "mean_capital_investment_max_abs": f"{sum(f(row, 'capital_investment_max_abs') for row in members) / len(members):.12g}",
                "mean_flex_max_abs": f"{sum(f(row, 'flex_max_abs') for row in members) / len(members):.12g}",
                "mean_financial_max_abs": f"{sum(f(row, 'financial_max_abs') for row in members) / len(members):.12g}",
                "binding_counts": ",".join(sorted({row["binding_count"] for row in members})),
            })
    group_fields = list(group_rows[0].keys())
    with (RUN_DIR / "eq8_group_signature_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=group_fields)
        writer.writeheader()
        writer.writerows(group_rows)


if __name__ == "__main__":
    main()
