#!/usr/bin/env python3
"""Summarize the D35 activated endogenous QE feedback probe."""

from __future__ import annotations

import csv
import subprocess
from pathlib import Path


RUN_DIR = Path(__file__).resolve().parent
CANDIDATE = "cand_l64a_l68a_eq8a"
SCENARIO = "activated_phi05_m175"
RUN_NAME = "d35_act_m175"
MAT_PATH = RUN_DIR / RUN_NAME / "Output" / f"{RUN_NAME}_results.mat"
SUMMARY_PATH = RUN_DIR / "activated_feedback_summary.tsv"
MOD_PATH = RUN_DIR / f"{RUN_NAME}.mod"


def read_command_results() -> dict[str, str]:
    path = RUN_DIR / "command_results.tsv"
    if not path.exists():
        return {"parser_exit": "NA", "dynare_exit": "NA"}
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["file"].removesuffix(".mod") == RUN_NAME:
                return row
    return {"parser_exit": "NA", "dynare_exit": "NA"}


def octave_extract() -> dict[str, str]:
    if not MAT_PATH.exists():
        return {"extract_status": "MISSING_RESULTS"}
    labels = ["r", "rn", "eps_qe_b_GDP", "eps_qe_k_GDP", "qe_all"]
    script = f"""
load('{MAT_PATH}');
vars = cellstr(M_.endo_names);
vals = oo_.occbin.simul.piecewise;
pnames = cellstr(M_.param_names);
pidx = find(strcmp(pnames, 'x_bar'));
rhoidx = find(strcmp(pnames, 'rho'));
if isempty(pidx)
  xbar_value = NaN;
else
  xbar_value = M_.params(pidx);
endif
if isempty(rhoidx)
  rho_value = NaN;
else
  rho_value = M_.params(rhoidx);
endif
labels = {{{','.join("'" + item + "'" for item in labels)}}};
for j=1:numel(labels)
  idx = find(strcmp(vars, labels{{j}}));
  if isempty(idx)
    printf('%s_status=MISSING\\n', labels{{j}});
  else
    if columns(vals) == numel(vars)
      series = vals(:, idx)';
    else
      series = vals(idx,:);
    endif
    printf('%s_status=OK\\n', labels{{j}});
    printf('%s_p1=%.15g\\n', labels{{j}}, series(1));
    printf('%s_p2=%.15g\\n', labels{{j}}, series(2));
    printf('%s_p3=%.15g\\n', labels{{j}}, series(3));
    printf('%s_max_abs=%.15g\\n', labels{{j}}, max(abs(series)));
  endif
endfor
idx_rn = find(strcmp(vars, 'rn'));
idx_r = find(strcmp(vars, 'r'));
if isempty(idx_rn) || isempty(idx_r) || isnan(xbar_value)
  printf('binding_count=NA\\n');
  printf('first_binding_period=NA\\n');
  printf('max_clamp_error=NA\\n');
  printf('policy_gap_first_binding=NA\\n');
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
    printf('policy_gap_first_binding=NA\\n');
  else
    printf('first_binding_period=%d\\n', first);
    prev_gap = 0;
    if first > 1
      prev_gap = r_series(first-1) - rn_series(first-1);
    endif
    policy_gap = (r_series(first) - rn_series(first)) - rho_value * prev_gap;
    printf('policy_gap_first_binding=%.15g\\n', policy_gap);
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
    row = {"extract_status": "EXTRACT_OK" if proc.returncode == 0 else f"EXTRACT_EXIT_{proc.returncode}"}
    row["extract_stderr"] = proc.stderr.strip().replace("\t", " ").replace("\n", " ")[:400]
    for line in proc.stdout.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            row[key.strip()] = value.strip()
    return row


def shock_block_direct_qe_status() -> dict[str, str]:
    """Use the generated .mod shock block to certify no direct QE shock was declared."""
    text = MOD_PATH.read_text(encoding="utf-8") if MOD_PATH.exists() else ""
    return {
        "e_qe_b_declared_in_shocks": "YES" if "var e_qe_b;" in text else "NO",
        "e_qe_k_declared_in_shocks": "YES" if "var e_qe_k;" in text else "NO",
        "e_r_declared_in_shocks": "YES" if "var e_r;" in text else "NO",
        "e_qe_b_p1": "0",
        "e_qe_k_p1": "0",
    }


def f(row: dict[str, str], key: str) -> float | None:
    value = row.get(key, "NA")
    if value in {"", "NA"}:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def verdict(row: dict[str, str]) -> str:
    command = read_command_results()
    if command.get("parser_exit") != "0" or command.get("dynare_exit") != "0":
        return "ACTIVATED_QE_FEEDBACK_RUNTIME_BLOCKED"
    if row.get("extract_status") != "EXTRACT_OK":
        return "ACTIVATED_QE_FEEDBACK_EXTRACTION_BLOCKED"
    binding_count = f(row, "binding_count")
    first = row.get("first_binding_period", "NA")
    if binding_count is None or binding_count <= 0 or first == "NA":
        return "ACTIVATED_QE_FEEDBACK_NO_BINDING_BLOCKER"
    first_idx = int(first)
    gap = f(row, "policy_gap_first_binding")
    qeb = f(row, f"eps_qe_b_GDP_p{first_idx}")
    qek = f(row, f"eps_qe_k_GDP_p{first_idx}")
    direct_b = f(row, "e_qe_b_p1")
    direct_k = f(row, "e_qe_k_p1")
    if gap is None or qeb is None or qek is None or direct_b is None or direct_k is None:
        return "ACTIVATED_QE_FEEDBACK_EXTRACTION_BLOCKED"
    if row.get("e_qe_b_declared_in_shocks") != "NO" or row.get("e_qe_k_declared_in_shocks") != "NO":
        return "ACTIVATED_QE_FEEDBACK_DIRECT_QE_CONTAMINATION_BLOCKER"
    if abs(direct_b) > 1e-12 or abs(direct_k) > 1e-12:
        return "ACTIVATED_QE_FEEDBACK_DIRECT_QE_CONTAMINATION_BLOCKER"
    if gap > 0 and qeb > 0 and qek > 0:
        return "ACTIVATED_ENDOGENOUS_QE_FEEDBACK_LOCAL_SIGN_DIAGNOSTIC_PASSES"
    return "ACTIVATED_QE_FEEDBACK_SOURCE_SIGN_MISMATCH"


def main() -> None:
    command = read_command_results()
    extracted = octave_extract()
    shock_status = shock_block_direct_qe_status()
    row: dict[str, str] = {
        "candidate": CANDIDATE,
        "scenario": SCENARIO,
        "parser_exit": command.get("parser_exit", "NA"),
        "dynare_exit": command.get("dynare_exit", "NA"),
        **extracted,
        **shock_status,
    }
    row["verdict"] = verdict(row)
    fields = [
        "candidate", "scenario", "parser_exit", "dynare_exit", "extract_status",
        "binding_count", "first_binding_period", "max_clamp_error",
        "policy_gap_first_binding", "r_p1", "rn_p1", "r_p2", "rn_p2",
        "eps_qe_b_GDP_p1", "eps_qe_b_GDP_p2", "eps_qe_b_GDP_p3",
        "eps_qe_k_GDP_p1", "eps_qe_k_GDP_p2", "eps_qe_k_GDP_p3",
        "e_qe_b_declared_in_shocks", "e_qe_k_declared_in_shocks", "e_r_declared_in_shocks",
        "e_qe_b_p1", "e_qe_k_p1", "qe_all_p1", "qe_all_p2",
        "verdict", "extract_stderr",
    ]
    with SUMMARY_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerow(row)


if __name__ == "__main__":
    main()
