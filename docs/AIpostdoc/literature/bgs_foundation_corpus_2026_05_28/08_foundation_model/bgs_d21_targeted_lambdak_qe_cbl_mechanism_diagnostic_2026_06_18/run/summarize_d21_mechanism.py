#!/usr/bin/env python3
"""Summarize D21 mechanism-shock OccBin results."""

from __future__ import annotations

import csv
import math
import subprocess
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent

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
    "lk_p005": ("e_lk", 0.05, "lambda_k"),
    "lk_m005": ("e_lk", -0.05, "lambda_k"),
    "qeb_p025": ("e_qe_b", 0.25, "qe_bond"),
    "qeb_m025": ("e_qe_b", -0.25, "qe_bond"),
    "qek_p025": ("e_qe_k", 0.25, "qe_capital"),
    "qek_m025": ("e_qe_k", -0.25, "qe_capital"),
    "cbl_p025": ("e_cbl", 0.25, "cbl"),
    "cbl_m025": ("e_cbl", -0.25, "cbl"),
}

WATCH_GROUPS = {
    "lambda_k": ["lamb_k", "mu", "nu_k", "nu_b", "nu_n", "omeg"],
    "financial": ["mu", "nu_k", "nu_b", "nu_n", "n", "nn", "omeg", "lev", "kb", "bb"],
    "qe_cbl": ["eps_qe_b", "eps_qe_b_GDP", "eps_qe_k", "eps_qe_k_GDP", "cbl", "qe_all"],
    "macro": ["y", "c", "l", "Pi", "w", "r", "rn", "rd", "y_gap"],
    "capital_investment": ["k", "i", "q", "rk", "keff", "cap", "di"],
    "flex": ["kf", "i_f", "qf", "rkf", "yf", "cf", "lf", "rrf"],
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def branch_tuple(candidate: str) -> tuple[str, str, str]:
    parts = candidate.split("_")
    return parts[1].removeprefix("l64"), parts[2].removeprefix("l68"), parts[3].removeprefix("eq8")


def result_path(candidate: str, shock_label: str) -> Path:
    run_name = f"{candidate}_d21_{shock_label}"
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


def finite_fmt(value: float) -> str:
    return "NA" if math.isnan(value) else f"{value:.12g}"


def candidate_at(branch_values: dict[str, str]) -> str:
    return f"cand_l64{branch_values['l64']}_l68{branch_values['l68']}_eq8{branch_values['eq8']}"


def main() -> None:
    command_rows = {row["file"].removesuffix(".mod"): row for row in read_tsv(RUN_DIR / "command_results.tsv")}
    retry_path = RUN_DIR / "retry_results.tsv"
    retry_rows = {}
    if retry_path.exists():
        retry_rows = {row["file"].removesuffix(".mod"): row for row in read_tsv(retry_path)}
    rows: list[dict[str, str]] = []
    for candidate in CANDIDATES:
        l64, l68, eq8 = branch_tuple(candidate)
        for shock_label, (shock_var, shock, mechanism) in SHOCKS.items():
            run_name = f"{candidate}_d21_{shock_label}"
            extracted = octave_extract(candidate, shock_label)
            command = command_rows.get(run_name, {})
            retry = retry_rows.get(run_name, {})
            parser_exit = command.get("parser_exit", "NA")
            dynare_exit = command.get("dynare_exit", "NA")
            effective_dynare_exit = retry.get("retry_dynare_exit", dynare_exit)
            runtime_classification = retry.get("retry_classification", "FIRST_PASS")
            row = {
                "candidate": candidate,
                "l64": l64,
                "l68": l68,
                "eq8": eq8,
                "shock_label": shock_label,
                "shock_variable": shock_var,
                "mechanism": mechanism,
                "shock": f"{shock:.12g}",
                "parser_exit": parser_exit,
                "dynare_exit": dynare_exit,
                "retry_parser_exit": retry.get("retry_parser_exit", "NA"),
                "retry_dynare_exit": retry.get("retry_dynare_exit", "NA"),
                "effective_dynare_exit": effective_dynare_exit,
                "runtime_classification": runtime_classification,
                "extract_status": extracted.get("status", "NA"),
                "binding_count": extracted.get("binding_count", "NA"),
                "first_binding_period": extracted.get("first_binding_period", "NA"),
                "max_clamp_error": extracted.get("max_clamp_error", "NA"),
            }
            for group in WATCH_GROUPS:
                row[f"{group}_max_abs"] = finite_fmt(group_max(extracted, group))
            for var in ["lamb_k", "mu", "n", "lev", "eps_qe_b_GDP", "eps_qe_k_GDP", "cbl", "qe_all", "y", "y_gap", "r", "rn", "k", "i"]:
                row[f"{var}_max_abs"] = extracted.get(f"{var}_max_abs", "NA")
                row[f"{var}_p1"] = extracted.get(f"{var}_p1", "NA")
            rows.append(row)

    path_fields = [
        "candidate", "l64", "l68", "eq8", "shock_label", "shock_variable", "mechanism", "shock",
        "parser_exit", "dynare_exit", "retry_parser_exit", "retry_dynare_exit",
        "effective_dynare_exit", "runtime_classification", "extract_status",
        "binding_count", "first_binding_period",
        "max_clamp_error", "lambda_k_max_abs", "financial_max_abs", "qe_cbl_max_abs", "macro_max_abs",
        "capital_investment_max_abs", "flex_max_abs",
        "lamb_k_max_abs", "lamb_k_p1", "mu_max_abs", "mu_p1", "n_max_abs", "n_p1",
        "lev_max_abs", "lev_p1", "eps_qe_b_GDP_max_abs", "eps_qe_b_GDP_p1",
        "eps_qe_k_GDP_max_abs", "eps_qe_k_GDP_p1", "cbl_max_abs", "cbl_p1",
        "qe_all_max_abs", "qe_all_p1", "y_max_abs", "y_p1", "y_gap_max_abs",
        "y_gap_p1", "r_max_abs", "r_p1", "rn_max_abs", "rn_p1", "k_max_abs",
        "k_p1", "i_max_abs", "i_p1",
    ]
    with (RUN_DIR / "path_signature_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=path_fields)
        writer.writeheader()
        writer.writerows(rows)

    by_key = {(row["candidate"], row["shock_label"]): row for row in rows}
    delta_rows: list[dict[str, str]] = []
    branch_specs = {
        "l64": ("a", "b"),
        "l68": ("a", "b"),
        "eq8": ("a", "b"),
    }
    for shock_label, (_, _, mechanism) in SHOCKS.items():
        for branch, (base_value, alt_value) in branch_specs.items():
            other_branches = [name for name in ["l64", "l68", "eq8"] if name != branch]
            for x in ["a", "b"]:
                for y in ["a", "b"]:
                    values_base = {branch: base_value, other_branches[0]: x, other_branches[1]: y}
                    values_alt = {branch: alt_value, other_branches[0]: x, other_branches[1]: y}
                    a = by_key[(candidate_at(values_base), shock_label)]
                    b = by_key[(candidate_at(values_alt), shock_label)]
                    delta_rows.append({
                        "mechanism": mechanism,
                        "shock_label": shock_label,
                        "branch": branch,
                        "fixed_1": f"{other_branches[0]}={x}",
                        "fixed_2": f"{other_branches[1]}={y}",
                        "binding_count_delta": finite_fmt(f(b, "binding_count") - f(a, "binding_count")),
                        "lambda_k_max_delta": finite_fmt(f(b, "lambda_k_max_abs") - f(a, "lambda_k_max_abs")),
                        "financial_max_delta": finite_fmt(f(b, "financial_max_abs") - f(a, "financial_max_abs")),
                        "qe_cbl_max_delta": finite_fmt(f(b, "qe_cbl_max_abs") - f(a, "qe_cbl_max_abs")),
                        "macro_max_delta": finite_fmt(f(b, "macro_max_abs") - f(a, "macro_max_abs")),
                        "capital_investment_max_delta": finite_fmt(f(b, "capital_investment_max_abs") - f(a, "capital_investment_max_abs")),
                        "mu_p1_delta": finite_fmt(f(b, "mu_p1") - f(a, "mu_p1")),
                        "n_p1_delta": finite_fmt(f(b, "n_p1") - f(a, "n_p1")),
                        "qe_all_p1_delta": finite_fmt(f(b, "qe_all_p1") - f(a, "qe_all_p1")),
                    })
    with (RUN_DIR / "branch_delta_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=list(delta_rows[0].keys()))
        writer.writeheader()
        writer.writerows(delta_rows)

    group_rows: list[dict[str, str]] = []
    for shock_label, (_, _, mechanism) in SHOCKS.items():
        members = [row for row in rows if row["shock_label"] == shock_label]
        group_rows.append({
            "mechanism": mechanism,
            "shock_label": shock_label,
            "binding_counts": ",".join(sorted({row["binding_count"] for row in members})),
            "mean_lambda_k_max_abs": finite_fmt(sum(f(row, "lambda_k_max_abs") for row in members) / len(members)),
            "mean_financial_max_abs": finite_fmt(sum(f(row, "financial_max_abs") for row in members) / len(members)),
            "mean_qe_cbl_max_abs": finite_fmt(sum(f(row, "qe_cbl_max_abs") for row in members) / len(members)),
            "mean_macro_max_abs": finite_fmt(sum(f(row, "macro_max_abs") for row in members) / len(members)),
        })
    with (RUN_DIR / "mechanism_group_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=list(group_rows[0].keys()))
        writer.writeheader()
        writer.writerows(group_rows)


if __name__ == "__main__":
    main()
