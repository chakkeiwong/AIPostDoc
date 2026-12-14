#!/usr/bin/env python3
"""D317 OBC independent Dynare/OccBin comparator reopening audit.

This script is an evidence aggregator plus a bounded current-surface adapter
probe. A successful adapter smoke is tooling/constructibility evidence only; it
does not validate official BGS counterfactual masks or headline effects.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
LOGS = RUN / "logs"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

PLAN = ROOT / "docs/plans/bgs_d317_obc_independent_occbin_comparator_reopening_audit_plan_2026_07_02.md"

D285 = FOUNDATION / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"
D285_MOD = D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"
D285_RESULT = D285 / "run/d285_active_lambda_multipoint_bridge_result.json"

D8 = FOUNDATION / "bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_2026_06_18"
D9 = FOUNDATION / "bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18"
D10 = FOUNDATION / "bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18"
D8_RESULT = D8 / "d8_solver_smoke_result.md"
D9_RESULT = D9 / "d9_shock_sequence_repair_result.md"
D10_RESULT = D10 / "d10_shock_size_regime_sanity_result.md"
D10_MOD = D10 / "run/cand_l64a_l68a_eq8_occbin_d10_m150.mod"
D10_TABLE = D10 / "run/ladder_results.tsv"

AUTHOR_CFS = SRC / "projectlib_counterfactuals_raw.py"
GENERIC_OCCBIN_MOD = SRC / "dynare_occbin_example.mod"

ADAPTER_MOD = RUN / "d317_active_lambda_occbin_smoke.mod"
RESULT_JSON = RUN / "d317_obc_independent_occbin_comparator_reopening_audit_result.json"
MANIFEST_JSON = RUN / "d317_run_manifest.json"
ASSET_TSV = RUN / "d317_comparator_asset_audit.tsv"
ROUTE_TSV = RUN / "d317_comparator_route_matrix.tsv"
SMOKE_TSV = RUN / "d317_current_surface_occbin_smoke_summary.tsv"
CERTIFICATE = PKG / "committee_obc_occbin_reopening_certificate_d317.md"
PHASE_RESULT = PKG / "d317_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d317.md"
NODE_CARD = PKG / "node_cards/d317_node_001_occbin_comparator_reopening.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def command_result(
    command_id: str,
    args: list[str],
    cwd: Path,
    timeout_seconds: int,
) -> dict[str, Any]:
    LOGS.mkdir(parents=True, exist_ok=True)
    stdout_path = LOGS / f"{command_id}_stdout.log"
    stderr_path = LOGS / f"{command_id}_stderr.log"
    started = time.time()
    try:
        proc = subprocess.run(
            args,
            cwd=str(cwd),
            timeout=timeout_seconds,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        exit_code = proc.returncode
        stdout = proc.stdout
        stderr = proc.stderr
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        exit_code = 124
        stdout = exc.stdout or ""
        stderr = (exc.stderr or "") + f"\nTIMEOUT after {timeout_seconds} seconds\n"
        timed_out = True
    stdout_path.write_text(stdout, encoding="utf-8", errors="replace")
    stderr_path.write_text(stderr, encoding="utf-8", errors="replace")
    return {
        "command_id": command_id,
        "args": " ".join(args),
        "cwd": rel(cwd),
        "exit_code": exit_code,
        "timed_out": timed_out,
        "seconds": round(time.time() - started, 3),
        "stdout": rel(stdout_path),
        "stderr": rel(stderr_path),
    }


def text_has_all(text: str, needles: list[str]) -> bool:
    return all(needle in text for needle in needles)


def extract_param_assignment(text: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}\s*=\s*([^;]+);", text, flags=re.MULTILINE)
    return match.group(1).strip() if match else ""


def audit_assets() -> list[dict[str, Any]]:
    current = read(D285_MOD)
    old = read(D10_MOD)
    author = read(AUTHOR_CFS)
    generic = read(GENERIC_OCCBIN_MOD)
    d10_result = read(D10_RESULT)
    d9_result = read(D9_RESULT)
    d8_result = read(D8_RESULT)

    rows: list[dict[str, Any]] = [
        {
            "asset_id": "dynare_preprocessor",
            "path": shutil.which("dynare-preprocessor") or "",
            "exists": bool(shutil.which("dynare-preprocessor")),
            "has_occbin_constraints": "",
            "has_bgs_qe_shocks": "",
            "same_selected_surface": "",
            "official_mask_support": "",
            "headline_quantity_support": "",
            "runnable_evidence": "tooling_probe",
            "promotion_status": "environment_tool",
            "notes": "Dynare preprocessor is needed for any package-local OccBin comparator.",
        },
        {
            "asset_id": "octave",
            "path": shutil.which("octave") or "",
            "exists": bool(shutil.which("octave")),
            "has_occbin_constraints": "",
            "has_bgs_qe_shocks": "",
            "same_selected_surface": "",
            "official_mask_support": "",
            "headline_quantity_support": "",
            "runnable_evidence": "tooling_probe",
            "promotion_status": "environment_tool",
            "notes": "Octave is available for Dynare runtime calls.",
        },
        {
            "asset_id": "dynare_matlab_path",
            "path": "/usr/lib/dynare/matlab",
            "exists": Path("/usr/lib/dynare/matlab").exists(),
            "has_occbin_constraints": "",
            "has_bgs_qe_shocks": "",
            "same_selected_surface": "",
            "official_mask_support": "",
            "headline_quantity_support": "",
            "runnable_evidence": "tooling_probe",
            "promotion_status": "environment_tool",
            "notes": "Dynare MATLAB/Octave path is present even though no shell dynare wrapper is on PATH.",
        },
        {
            "asset_id": "generic_dynare_occbin_example",
            "path": rel(GENERIC_OCCBIN_MOD),
            "exists": GENERIC_OCCBIN_MOD.exists(),
            "has_occbin_constraints": "occbin_constraints" in generic,
            "has_bgs_qe_shocks": text_has_all(generic, ["e_qe_b", "e_qe_k", "e_cbl"]),
            "same_selected_surface": False,
            "official_mask_support": False,
            "headline_quantity_support": False,
            "runnable_evidence": "existing_preprocessed_example",
            "promotion_status": "generic_syntax_witness_only",
            "notes": "Useful for syntax and Dynare OccBin conventions, not a BGS comparator.",
        },
        {
            "asset_id": "d8_d10_historical_occbin_candidate",
            "path": rel(D10_MOD),
            "exists": D10_MOD.exists(),
            "has_occbin_constraints": "occbin_constraints" in old,
            "has_bgs_qe_shocks": text_has_all(old, ["e_qe_b", "e_qe_k", "e_cbl"]),
            "same_selected_surface": False,
            "official_mask_support": False,
            "headline_quantity_support": text_has_all(old, ["y", "c", "i", "excess_return_b", "Pi", "excessreturnkb"]),
            "runnable_evidence": "D8/D9/D10 exit-zero OccBin smoke and shock-size ladder",
            "promotion_status": "historical_candidate_tooling_evidence_not_current_comparator",
            "notes": (
                "D8-D10 show a Dynare OccBin adapter can bind and clamp r at x_bar, "
                "but they use the older cand_l64a_l68a_eq8a calibration, not the D283/D285 selected active-lambda surface."
            ),
        },
        {
            "asset_id": "d8_result",
            "path": rel(D8_RESULT),
            "exists": D8_RESULT.exists(),
            "has_occbin_constraints": "D8_OCCBIN_DIFFERENCE_FILE_GENERATED" in d8_result,
            "has_bgs_qe_shocks": "",
            "same_selected_surface": False,
            "official_mask_support": False,
            "headline_quantity_support": False,
            "runnable_evidence": "D8 solver call exited 0 with zero shock path",
            "promotion_status": "tooling_evidence_only",
            "notes": "D8 established adapter syntax and same-name regime-row repair.",
        },
        {
            "asset_id": "d9_result",
            "path": rel(D9_RESULT),
            "exists": D9_RESULT.exists(),
            "has_occbin_constraints": "D9_OCCBIN_ADAPTER_CLAMPS_R_AT_X_BAR" in d9_result,
            "has_bgs_qe_shocks": "",
            "same_selected_surface": False,
            "official_mask_support": False,
            "headline_quantity_support": False,
            "runnable_evidence": "D9 injected e_r and demonstrated a binding spell",
            "promotion_status": "tooling_evidence_only",
            "notes": "D9 proves shock injection, not official-mask validation.",
        },
        {
            "asset_id": "d10_result",
            "path": rel(D10_RESULT),
            "exists": D10_RESULT.exists(),
            "has_occbin_constraints": "D10_CLAMP_ERROR_NUMERICALLY_ZERO_WHEN_BINDING" in d10_result,
            "has_bgs_qe_shocks": "",
            "same_selected_surface": False,
            "official_mask_support": False,
            "headline_quantity_support": False,
            "runnable_evidence": "D10 nine-run ladder",
            "promotion_status": "tooling_evidence_only",
            "notes": "D10 brackets the binding threshold for a diagnostic e_r shock on the old candidate.",
        },
        {
            "asset_id": "current_active_lambda_runtime_mod",
            "path": rel(D285_MOD),
            "exists": D285_MOD.exists(),
            "has_occbin_constraints": "occbin_constraints" in current,
            "has_bgs_qe_shocks": text_has_all(current, ["e_qe_b", "e_qe_k", "e_cbl"]),
            "same_selected_surface": True,
            "official_mask_support": False,
            "headline_quantity_support": text_has_all(current, ["GDP", "Cons", "Inv", "Infl", "GZSpread", "CBL"]),
            "runnable_evidence": "D285 same-surface likelihood bridge, not OccBin counterfactual",
            "promotion_status": "selected_surface_but_not_occbin_comparator",
            "notes": "The selected surface has a Dynare likelihood object, but no OccBin constraints or official-mask counterfactual route.",
        },
        {
            "asset_id": "author_counterfactual_mask_script",
            "path": rel(AUTHOR_CFS),
            "exists": AUTHOR_CFS.exists(),
            "has_occbin_constraints": "",
            "has_bgs_qe_shocks": text_has_all(author, ["e_r", "e_cbl", "e_qe_b", "e_qe_k"]),
            "same_selected_surface": False,
            "official_mask_support": text_has_all(author, ["msk['e_r']['2007Q4':] = 0", "msk['e_cbl'][:] = 0", "msk['e_qe_b'][:] = 0", "msk['e_qe_k'][:] = 0"]),
            "headline_quantity_support": text_has_all(author, ["mean max net cum", "Output", "Consumption", "Investment", "Inflation", "Credit spread"]),
            "runnable_evidence": "author pydsge stored-shock script witness",
            "promotion_status": "mask_witness_not_independent_occbin_comparator",
            "notes": "This gives the official pydsge mask sequence but is not an independent Dynare/OccBin comparator.",
        },
    ]
    return rows


def build_current_adapter() -> tuple[bool, str]:
    text = read(D285_MOD)
    if not text:
        return False, "current active-lambda mod missing"
    if "occbin_constraints" in text:
        return False, "current active-lambda mod already contains occbin_constraints; refusing blind rewrite"

    pattern = (
        r"\s+\[name='NRP-028 constrained rate placeholder OBC_ZLB_NO_RUN_GUARD YAML-L143-L144'\]\n"
        r"\s+r = rn;\n"
    )
    replacement = """
  [name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D317 YAML-L143-L144 BGS-C80', relax = 'ZLB']
  r = rn;

  [name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D317 YAML-L143-L144 BGS-C80', bind = 'ZLB']
  r = x_bar;
"""
    new_text, count = re.subn(pattern, replacement, text, count=1)
    if count != 1:
        return False, "could not locate the unique constrained-rate placeholder row"

    marker = "\n\n// D56-DYN_C package-local estimation bridge."
    if marker not in new_text:
        return False, "could not locate estimation bridge marker for bounded simulation truncation"
    new_text = new_text.split(marker)[0].rstrip()
    new_text += """

occbin_constraints;
  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;
end;

// D317 current-surface OccBin adapter smoke.
// This is a package-local diagnostic of constructibility only.
// It is not official-mask validation, not an accepted OBC comparator,
// and not a structural QE/CBL effect-size claim.
steady;

shocks(surprise);
  var e_r;
  periods 1, 2;
  values -1.5, 0;
end;

occbin_setup;
occbin_solver(simul_periods=8, simul_check_ahead_periods=8);
"""
    write_text(ADAPTER_MOD, new_text)
    return True, "adapter written"


def run_current_adapter_probe() -> dict[str, Any]:
    ok, message = build_current_adapter()
    commands: list[dict[str, Any]] = []
    if not ok:
        return {
            "adapter_written": False,
            "adapter_message": message,
            "parser_exit": "",
            "preprocessor_exit": "",
            "dynare_exit": "",
            "extract_exit": "",
            "extract_summary": "",
            "commands": commands,
        }

    commands.append(
        command_result(
            "d317_parser",
            ["timeout", "60", "dynare-preprocessor", ADAPTER_MOD.name, "onlyjson", "json=parse", "notime"],
            RUN,
            70,
        )
    )
    commands.append(
        command_result(
            "d317_preprocessor",
            ["timeout", "60", "dynare-preprocessor", ADAPTER_MOD.name, "notime"],
            RUN,
            70,
        )
    )
    dynare_eval = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"dynare {ADAPTER_MOD.name} noclearall nograph nointeractive;"
    )
    commands.append(
        command_result(
            "d317_dynare_occbin",
            ["timeout", "180", "octave", "--no-gui", "--quiet", "--eval", dynare_eval],
            RUN,
            190,
        )
    )

    extract_code = r"""
try
  load('d317_active_lambda_occbin_smoke/Output/d317_active_lambda_occbin_smoke_results.mat');
  endo_names = cellstr(M_.endo_names);
  param_names = cellstr(M_.param_names);
  r_idx = find(strcmp(endo_names,'r'));
  rn_idx = find(strcmp(endo_names,'rn'));
  x_idx = find(strcmp(param_names,'x_bar'));
  piecewise = oo_.occbin.simul.piecewise;
  linear = oo_.occbin.simul.linear;
  xbar = M_.params(x_idx);
  r_path = piecewise(:, r_idx);
  rn_path = piecewise(:, rn_idx);
  binding_count = sum((rn_path < xbar) & (abs(r_path - xbar) < 1e-8));
  max_clamp_error = 0;
  if binding_count > 0
    max_clamp_error = max(abs(r_path((rn_path < xbar)) - xbar));
  endif
  printf('piecewise_rows=%d\n', rows(piecewise));
  printf('piecewise_cols=%d\n', columns(piecewise));
  printf('max_abs_piecewise=%.12g\n', max(abs(piecewise(:))));
  printf('max_abs_linear=%.12g\n', max(abs(linear(:))));
  printf('x_bar=%.12g\n', xbar);
  printf('min_rn_minus_xbar=%.12g\n', min(rn_path - xbar));
  printf('binding_count=%d\n', binding_count);
  printf('max_clamp_error=%.12g\n', max_clamp_error);
  if isfield(oo_.occbin.simul,'regime_history')
    disp('regime_history_present=1');
    try
      reg = oo_.occbin.simul.regime_history.regime;
      printf('regime_history_numel=%d\n', numel(reg));
    catch inner_err
      printf('regime_history_print_error=%s\n', inner_err.message);
    end_try_catch
  else
    disp('regime_history_present=0');
  endif
catch err
  disp(err.message);
  exit(1);
end_try_catch
"""
    commands.append(
        command_result(
            "d317_extract_occbin_results",
            ["timeout", "60", "octave", "--no-gui", "--quiet", "--eval", extract_code],
            RUN,
            70,
        )
    )

    extract_stdout = LOGS / "d317_extract_occbin_results_stdout.log"
    return {
        "adapter_written": True,
        "adapter_message": message,
        "adapter_path": rel(ADAPTER_MOD),
        "adapter_sha256": sha256(ADAPTER_MOD),
        "parser_exit": commands[0]["exit_code"] if len(commands) > 0 else "",
        "preprocessor_exit": commands[1]["exit_code"] if len(commands) > 1 else "",
        "dynare_exit": commands[2]["exit_code"] if len(commands) > 2 else "",
        "extract_exit": commands[3]["exit_code"] if len(commands) > 3 else "",
        "extract_summary": extract_stdout.read_text(encoding="utf-8", errors="replace") if extract_stdout.exists() else "",
        "commands": commands,
    }


def route_rows(asset_rows: list[dict[str, Any]], smoke: dict[str, Any]) -> list[dict[str, Any]]:
    smoke_pass = smoke.get("dynare_exit") == 0 and smoke.get("extract_exit") == 0
    old_candidate_notes = (
        "D8-D10 demonstrate Dynare OccBin semantics and shock injection on an older candidate, "
        "but D10 has lamb_cbl="
        + extract_param_assignment(read(D10_MOD), "lamb_cbl")
        + " while the selected active-lambda runtime has lamb_cbl="
        + extract_param_assignment(read(D285_MOD), "lamb_cbl")
        + "; D10 also uses NU_CBL formula while D285 sets NU_CBL=0."
    )
    return [
        {
            "route": "R1 pydsge-internal exact replay",
            "status": "unchanged_blocked",
            "evidence": "D290/D294/D303 already show official-mask no-exact-candidate events remain.",
            "gate_effect": "does_not_reopen",
            "next_action": "requires zero official no-exact events or source-backed corrected mask object",
        },
        {
            "route": "R2 generic Dynare/OccBin availability",
            "status": "available",
            "evidence": "dynare-preprocessor, Octave, and /usr/lib/dynare/matlab are present; generic OccBin example exists.",
            "gate_effect": "tooling_only",
            "next_action": "tooling availability is necessary but not a BGS comparator",
        },
        {
            "route": "R3 old D8-D10 Dynare OccBin candidate promotion",
            "status": "not_promotable_same_object_veto",
            "evidence": old_candidate_notes,
            "gate_effect": "does_not_reopen",
            "next_action": "use as syntax/semantics witness only",
        },
        {
            "route": "R4 current active-lambda Dynare OccBin smoke adapter",
            "status": "adapter_smoke_pass" if smoke_pass else "adapter_smoke_blocked",
            "evidence": (
                f"parser_exit={smoke.get('parser_exit')}; preprocessor_exit={smoke.get('preprocessor_exit')}; "
                f"dynare_exit={smoke.get('dynare_exit')}; extract_exit={smoke.get('extract_exit')}"
            ),
            "gate_effect": "constructibility_only_not_official_mask_validation" if smoke_pass else "does_not_reopen",
            "next_action": "would need official-mask injection, same-object shock extraction, headline quantities, and exactness/error-bound tests",
        },
        {
            "route": "R5 author official-mask witness",
            "status": "available_pydsge_witness_not_independent_comparator",
            "evidence": "author script zeros e_r from 2007Q4 and cumulatively zeros e_cbl, e_qe_b, e_qe_k.",
            "gate_effect": "mask_semantics_witness_only",
            "next_action": "translate masks into a same-object Dynare/OccBin comparator before structural promotion",
        },
        {
            "route": "R6 same-object quantitative approximation bound",
            "status": "absent",
            "evidence": "D317 finds no same-object exact-vs-approximation error object for headline effects.",
            "gate_effect": "does_not_reopen",
            "next_action": "build exact comparator first or state unresolved approximation boundary",
        },
    ]


def write_markdown_outputs(result: dict[str, Any], routes: list[dict[str, Any]], smoke: dict[str, Any]) -> None:
    route_md = "\n".join(
        f"| {r['route']} | {r['status']} | {r['gate_effect']} | {r['next_action']} |" for r in routes
    )
    certificate = f"""# D317 OBC OccBin Reopening Certificate

Date: 2026-07-02

Verdict:

```text
{result['verdict']}
```

D317 does not reopen the D293 exact-OBC or accepted-approximation gate. It
does sharpen the blocker. Dynare/OccBin tooling is available, and the
historical D8-D10 chain shows that a BGS-like OccBin adapter can bind and clamp
the policy-rate object under a diagnostic monetary shock. D317 also attempts a
package-local adapter smoke on the current active-lambda runtime object.

The committee gate still fails because none of the available objects is yet a
same-object independent comparator for the official BGS counterfactual masks
and headline quantities.

## Route Matrix

| route | status | gate effect | next action |
| --- | --- | --- | --- |
{route_md}

## Current-Surface Adapter Probe

| field | value |
| --- | --- |
| adapter written | {smoke.get('adapter_written')} |
| parser exit | {smoke.get('parser_exit')} |
| preprocessor exit | {smoke.get('preprocessor_exit')} |
| Dynare/OccBin exit | {smoke.get('dynare_exit')} |
| extraction exit | {smoke.get('extract_exit')} |
| adapter path | {smoke.get('adapter_path', '')} |

This probe is not official-mask validation. It uses a diagnostic `e_r` shock,
not the author stored-shock object or the official counterfactual masks.

## Nonclaims

- no final BGS truth;
- no paper-error claim;
- no accepted OBC approximation;
- no independently validated structural QE/CBL effect sizes;
- no publication-grade posterior or MCMC claim;
- no claim that private or corrected official materials do not exist.
"""
    write_text(CERTIFICATE, certificate)

    phase = f"""# D317 Phase Result

Verdict: `{result['verdict']}`

D317 was launched under the D293 final committee closure goal to test whether a
new independent Dynare/OccBin route can reopen the OBC gate. The answer is no
for the committee claim class. The environment and old D8-D10 artifacts support
Dynare/OccBin tooling and semantics. The current selected surface still lacks
official-mask same-object comparator machinery.

Artifacts:

- route matrix: `{rel(ROUTE_TSV)}`
- asset audit: `{rel(ASSET_TSV)}`
- current-surface smoke table: `{rel(SMOKE_TSV)}`
- certificate: `{rel(CERTIFICATE)}`
- result JSON: `{rel(RESULT_JSON)}`

Next justified action: either build the missing same-object official-mask
Dynare/OccBin comparator explicitly, or keep the D293/D176 final report as a
resolved-or-blocked committee report with structural QE/CBL effect-size
nonclaims.
"""
    write_text(PHASE_RESULT, phase)

    readout = f"""# Senior-PI Readout: D317

D317 closes a tempting but dangerous shortcut. We do have Dynare/OccBin tooling
and old candidate evidence that the lower-bound adapter can bind correctly.
That does not validate the BGS official masks on the current active-lambda
surface.

The missing object is precise: a same-object Dynare/OccBin comparator that
loads the selected active-lambda surface, translates the author counterfactual
masks, extracts the same headline quantities, and supplies either exact
official-mask replay or a quantitative approximation-error bound.

Until that object exists, D293 remains a resolved-or-blocked final committee
report, not a final structural replication.
"""
    write_text(SENIOR_READOUT, readout)

    node = f"""# D317 Node 001: OccBin Comparator Reopening

Hypothesis: existing Dynare/OccBin assets might reopen the OBC gate after D303.

Verdict: `{result['verdict']}`

Evidence:

- D8-D10 historical OccBin chain is real tooling evidence.
- D8-D10 are not the selected active-lambda surface.
- The selected active-lambda runtime object has no official-mask OccBin route.
- D317 current-surface adapter smoke is constructibility evidence only.

Branch action: do not launch structural effect-size validation or MCMC from
D317. A future branch must first construct the official-mask same-object
comparator.
"""
    write_text(NODE_CARD, node)


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)

    env_commands = [
        command_result(
            "d317_dynare_config_probe",
            [
                "timeout",
                "60",
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                "addpath('/usr/lib/dynare/matlab'); dynare_config; disp('DYNARE_CONFIG_OK');",
            ],
            RUN,
            70,
        )
    ]

    asset_rows = audit_assets()
    smoke = run_current_adapter_probe()
    route_matrix = route_rows(asset_rows, smoke)
    smoke_pass = smoke.get("dynare_exit") == 0 and smoke.get("extract_exit") == 0
    env_ok = bool(shutil.which("dynare-preprocessor")) and bool(shutil.which("octave")) and Path("/usr/lib/dynare/matlab").exists()

    if not env_ok:
        verdict = "D317_BLOCKED_BY_RUNTIME_ENVIRONMENT"
    elif smoke_pass:
        verdict = "D317_OCCBIN_COMPARATOR_NOT_CONSTRUCTIBLE_FROM_CURRENT_ARTIFACTS_CURRENT_ADAPTER_SMOKE_PASS"
    else:
        verdict = "D317_OCCBIN_COMPARATOR_NOT_CONSTRUCTIBLE_FROM_CURRENT_ARTIFACTS"

    write_tsv(
        ASSET_TSV,
        asset_rows,
        [
            "asset_id",
            "path",
            "exists",
            "has_occbin_constraints",
            "has_bgs_qe_shocks",
            "same_selected_surface",
            "official_mask_support",
            "headline_quantity_support",
            "runnable_evidence",
            "promotion_status",
            "notes",
        ],
    )
    write_tsv(ROUTE_TSV, route_matrix, ["route", "status", "evidence", "gate_effect", "next_action"])
    write_tsv(
        SMOKE_TSV,
        [
            {
                "adapter_written": smoke.get("adapter_written"),
                "adapter_path": smoke.get("adapter_path", ""),
                "adapter_sha256": smoke.get("adapter_sha256", ""),
                "parser_exit": smoke.get("parser_exit"),
                "preprocessor_exit": smoke.get("preprocessor_exit"),
                "dynare_exit": smoke.get("dynare_exit"),
                "extract_exit": smoke.get("extract_exit"),
                "extract_summary_path": rel(LOGS / "d317_extract_occbin_results_stdout.log"),
                "nonclaim": "constructibility_only_not_official_mask_validation",
            }
        ],
        [
            "adapter_written",
            "adapter_path",
            "adapter_sha256",
            "parser_exit",
            "preprocessor_exit",
            "dynare_exit",
            "extract_exit",
            "extract_summary_path",
            "nonclaim",
        ],
    )

    manifest = {
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "python": sys.executable,
        "plan": rel(PLAN),
        "commands": env_commands + smoke.get("commands", []),
        "inputs": {
            "current_active_lambda_mod": rel(D285_MOD),
            "d285_result": rel(D285_RESULT),
            "d8_result": rel(D8_RESULT),
            "d9_result": rel(D9_RESULT),
            "d10_result": rel(D10_RESULT),
            "d10_ladder": rel(D10_TABLE),
            "author_counterfactual_script": rel(AUTHOR_CFS),
        },
    }
    MANIFEST_JSON.write_text(json.dumps(manifest, indent=2, sort_keys=True, default=json_default), encoding="utf-8")

    result = {
        "phase": "D317",
        "objective": "OBC independent Dynare/OccBin comparator reopening audit",
        "verdict": verdict,
        "all_final_gates_pass": False,
        "reopens_d293_obc_gate": False,
        "current_surface_adapter_smoke_pass": smoke_pass,
        "official_mask_same_object_comparator_available": False,
        "accepted_approximation_error_bound_available": False,
        "elapsed_seconds": round(time.time() - started, 3),
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "python_executable": sys.executable,
        "artifacts": {
            "asset_audit": rel(ASSET_TSV),
            "route_matrix": rel(ROUTE_TSV),
            "smoke_summary": rel(SMOKE_TSV),
            "certificate": rel(CERTIFICATE),
            "phase_result": rel(PHASE_RESULT),
            "senior_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
            "manifest": rel(MANIFEST_JSON),
        },
        "nonclaims": [
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_accepted_obc_approximation",
            "no_structural_qe_cbl_effect_size_validation",
            "no_publication_grade_posterior",
            "no_private_material_absence_claim",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default), encoding="utf-8")
    write_markdown_outputs(result, route_matrix, smoke)
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
