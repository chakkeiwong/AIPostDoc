#!/usr/bin/env python3
"""D85 replay-save repair probes for D84 paper-zero CBL variants."""

from __future__ import annotations

import csv
import difflib
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D76_DIR = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D84_DIR = FOUNDATION / "bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24"

D76_REPLAY_MOD = D76_DIR / "local_inputs/d76_d75d_matchedH_replay.mod"
D76_RESULTS = D76_DIR / "local_inputs/d76_d75d_matchedH_replay/Output/d76_d75d_matchedH_replay_results.mat"
D76_DATA = D76_DIR / "local_inputs/BGS_est_data_d76_copy.csv"
D76_MODE = D76_DIR / "local_inputs/d76_d75d_mode.mat"

SUMMARY_TSV = RUN / "d85_replay_save_repair_summary.tsv"
RESULT_JSON = RUN / "d85_replay_save_repair_result.json"
SOURCE_AUDIT_TSV = RUN / "d85_source_artifact_audit.tsv"
NORMALIZED_DIFF_MD = RUN / "d85_normalized_replay_diff.md"


@dataclass(frozen=True)
class Candidate:
    candidate_id: str
    short: str
    source_replay_mod: Path
    source_mode: Path
    source_data: Path
    interpretation: str
    zero_lagged_networth_cbl: bool


@dataclass(frozen=True)
class Probe:
    probe_id: str
    candidate: Candidate
    source_style: str
    cova_compute: int
    lik_init: int
    add_markers: bool
    purpose: str

    @property
    def name(self) -> str:
        return f"d85{self.candidate.short}{self.probe_id}"


CANDIDATES = [
    Candidate(
        candidate_id="H2_total_incentive_zero",
        short="h2",
        source_replay_mod=D84_DIR / "local_inputs/d84h2zincentr.mod",
        source_mode=D84_DIR / "local_inputs/d84h2zincentm/Output/d84h2zincentm_mode.mat",
        source_data=D84_DIR / "local_inputs/BGS_est_data_d84h2zincent.csv",
        interpretation="lamb_cbl=0 and NU_CBL=0, retaining lagged CBL bank net-worth cashflow",
        zero_lagged_networth_cbl=False,
    ),
    Candidate(
        candidate_id="H3_full_bank_dynamics_zero",
        short="h3",
        source_replay_mod=D84_DIR / "local_inputs/d84h3zfullr.mod",
        source_mode=D84_DIR / "local_inputs/d84h3zfullm/Output/d84h3zfullm_mode.mat",
        source_data=D84_DIR / "local_inputs/BGS_est_data_d84h3zfull.csv",
        interpretation="lamb_cbl=0 and NU_CBL=0, removing lagged CBL bank net-worth cashflow",
        zero_lagged_networth_cbl=True,
    ),
]

PROBES = [
    Probe("exact", CANDIDATES[0], "d84_exact", 1, 1, False, "rerun D84 H2 replay under D85 process ledger"),
    Probe("exact", CANDIDATES[1], "d84_exact", 1, 1, False, "rerun D84 H3 replay under D85 process ledger"),
    Probe("d76style", CANDIDATES[0], "d76_rebuild", 1, 1, False, "rebuild H2 from D76 replay convention"),
    Probe("d76style", CANDIDATES[1], "d76_rebuild", 1, 1, False, "rebuild H3 from D76 replay convention"),
    Probe("cova0", CANDIDATES[0], "d76_rebuild", 0, 1, False, "test whether cova/Laplace finalization triggers the crash"),
    Probe("cova0", CANDIDATES[1], "d76_rebuild", 0, 1, False, "test whether cova/Laplace finalization triggers the crash"),
    Probe("cova0m", CANDIDATES[0], "d76_rebuild", 0, 1, True, "cova0 with pre/post markers and manual state saves"),
    Probe("cova0m", CANDIDATES[1], "d76_rebuild", 0, 1, True, "cova0 with pre/post markers and manual state saves"),
]


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")


def rel(path: Path) -> str:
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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def run_logged_process_group(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> dict[str, Any]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    timed_out = False
    killed_group = False
    try:
        stdout, stderr = proc.communicate(timeout=timeout_seconds)
    except subprocess.TimeoutExpired:
        timed_out = True
        try:
            os.killpg(proc.pid, signal.SIGTERM)
            killed_group = True
        except ProcessLookupError:
            killed_group = False
        try:
            stdout, stderr = proc.communicate(timeout=20)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
                killed_group = True
            except ProcessLookupError:
                pass
            stdout, stderr = proc.communicate()
    seconds = time.time() - start
    rc = proc.returncode
    if timed_out and (rc is None or rc == 0):
        rc = 124
    stdout_path = LOGS / f"{label}_stdout.log"
    stderr_path = LOGS / f"{label}_stderr.log"
    stdout_path.write_text(stdout or "", encoding="utf-8")
    stderr_path.write_text((stderr or "") + ("\nD85_PROCESS_GROUP_TIMEOUT\n" if timed_out else ""), encoding="utf-8")
    return {
        "returncode": rc,
        "seconds": round(seconds, 3),
        "timed_out": timed_out,
        "killed_process_group": killed_group,
        "stdout_log": rel(stdout_path),
        "stderr_log": rel(stderr_path),
        "command": cmd,
    }


def patch_lamb_cbl_assignment(text: str, candidate: Candidate, context: str) -> str:
    replacement = f"lamb_cbl = 0; // D85 {context}: {candidate.candidate_id}"
    text, count = re.subn(
        r"^lamb_cbl\s*=\s*[-+0-9.eE]+;[^\S\n]*(?://[^\n]*)?$",
        replacement,
        text,
        count=1,
        flags=re.M,
    )
    if count != 1:
        raise RuntimeError(f"expected one lamb_cbl assignment, found {count}")
    return text


def patch_nu_cbl(text: str) -> str:
    text, count1 = re.subn(
        r"^NU_CBL\s*=\s*betabar\*theta\*rho_cbl\*\(MU\*lamb_cbl\+OM\*R\)/\(1-betabar\*theta\*rho_cbl\*\(1\+MU\)\);[^\S\n]*(?://[^\n]*)?$",
        "NU_CBL = 0; // D85 paper-zero-effect hypothesis: zero liquidity shadow value parameter",
        text,
        count=1,
        flags=re.M,
    )
    text, count2 = re.subn(
        r"^([^\S\n]*)#DYN_NU_CBL\s*=\s*DYN_betabar\*theta\*rho_cbl\*\(DYN_MU\*lamb_cbl\+DYN_OM\*DYN_R\)/\(1-DYN_betabar\*theta\*rho_cbl\*\(1\+DYN_MU\)\);[^\S\n]*(?://[^\n]*)?$",
        r"\1#DYN_NU_CBL = 0; // D85 paper-zero-effect hypothesis: zero model-local CBL shadow value",
        text,
        count=1,
        flags=re.M,
    )
    if count1 != 1 or count2 != 1:
        raise RuntimeError(f"expected one NU_CBL assignment and one macro, found {count1} and {count2}")
    return text


def patch_lagged_networth_cbl(text: str, candidate: Candidate) -> str:
    if not candidate.zero_lagged_networth_cbl:
        return text
    text, count = re.subn(r"\+ \(DYN_R-DYN_RCBL\)/DYN_Y\*cbl\(-1\)", "+ 0*cbl(-1)", text, count=1)
    if count != 1:
        raise RuntimeError(f"expected one lagged CBL net-worth term, found {count}")
    return text


def patch_estimation(
    text: str,
    *,
    mode_file_stem: str,
    datafile: str,
    cova_compute: int,
    lik_init: int,
    add_markers: bool,
    probe_name: str,
) -> str:
    command = (
        f"estimation(mode_file='{mode_file_stem}', datafile='{datafile}', "
        f"first_obs=1, nobs=187, mode_compute=0, mh_replic=0, mh_nblocks=1, "
        f"mh_drop=0, mh_jscale=0.05, cova_compute={cova_compute}, lik_init={lik_init}, "
        "prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);"
    )
    if add_markers:
        command = (
            f"disp('D85_PRE_ESTIMATION_MARKER_REACHED {probe_name}');\n"
            f"save('{probe_name}_pre_state.mat', 'M_', 'oo_', 'estim_params_', 'options_');\n"
            f"disp('D85_PRE_SAVE_MARKER_REACHED {probe_name}');\n"
            + command
            + f"\ndisp('D85_POST_ESTIMATION_MARKER_REACHED {probe_name}');\n"
            f"save('{probe_name}_post_state.mat', 'M_', 'oo_', 'estim_params_', 'options_');\n"
            f"disp('D85_POST_SAVE_MARKER_REACHED {probe_name}');"
        )
    text, count = re.subn(r"estimation\s*\(.*?\)\s*;", command, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation command, found {count}")
    return text


def normalize_mod_text(text: str) -> list[str]:
    replacements = {
        "d76_d75d_matchedH_replay": "REPLAY_NAME",
        "d76_d75d_mode": "MODE_STEM",
        "BGS_est_data_d76_copy.csv": "DATA_FILE",
        "d84h2zincentr": "REPLAY_NAME",
        "d84h3zfullr": "REPLAY_NAME",
        "d84h2zincentr_mode": "MODE_STEM",
        "d84h3zfullr_mode": "MODE_STEM",
        "BGS_est_data_d84h2zincent.csv": "DATA_FILE",
        "BGS_est_data_d84h3zfull.csv": "DATA_FILE",
    }
    lines: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        for old, new in replacements.items():
            line = line.replace(old, new)
        line = re.sub(r"D8[456][A-Za-z0-9_ -]*:", "DXX:", line)
        lines.append(line)
    return lines


def write_normalized_diff() -> None:
    base = normalize_mod_text(D76_REPLAY_MOD.read_text(encoding="utf-8", errors="replace"))
    chunks = ["# D85 Normalized Replay Diff\n"]
    for cand in CANDIDATES:
        candidate_lines = normalize_mod_text(cand.source_replay_mod.read_text(encoding="utf-8", errors="replace"))
        diff = list(
            difflib.unified_diff(
                base,
                candidate_lines,
                fromfile="D76 positive replay normalized",
                tofile=f"D84 {cand.candidate_id} replay normalized",
                lineterm="",
            )
        )
        chunks.append(f"\n## {cand.candidate_id}\n")
        chunks.append("```diff\n")
        chunks.extend(line + "\n" for line in diff[:260])
        if len(diff) > 260:
            chunks.append(f"... truncated {len(diff) - 260} additional diff lines ...\n")
        chunks.append("```\n")
    NORMALIZED_DIFF_MD.write_text("".join(chunks), encoding="utf-8")


def source_audit_rows() -> list[dict[str, Any]]:
    paths = [
        ("d76_replay_mod", D76_REPLAY_MOD),
        ("d76_results_mat", D76_RESULTS),
        ("d76_mode", D76_MODE),
        ("d76_data", D76_DATA),
    ]
    for cand in CANDIDATES:
        paths.extend(
            [
                (f"{cand.short}_source_replay_mod", cand.source_replay_mod),
                (f"{cand.short}_source_mode", cand.source_mode),
                (f"{cand.short}_source_data", cand.source_data),
            ]
        )
    return [
        {"role": role, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
        for role, path in paths
    ]


def build_probe_mod(probe: Probe) -> dict[str, Any]:
    target_data = LOCAL / f"BGS_est_data_d85{probe.candidate.short}.csv"
    target_mode = LOCAL / f"{probe.name}_mode.mat"
    shutil.copy2(probe.candidate.source_data, target_data)
    shutil.copy2(probe.candidate.source_mode, target_mode)

    if probe.source_style == "d84_exact":
        text = probe.candidate.source_replay_mod.read_text(encoding="utf-8")
        source_mod = probe.candidate.source_replay_mod
    elif probe.source_style == "d76_rebuild":
        text = D76_REPLAY_MOD.read_text(encoding="utf-8")
        text = patch_lamb_cbl_assignment(text, probe.candidate, probe.purpose)
        text = patch_nu_cbl(text)
        text = patch_lagged_networth_cbl(text, probe.candidate)
        source_mod = D76_REPLAY_MOD
    else:
        raise ValueError(probe.source_style)

    text = patch_estimation(
        text,
        mode_file_stem=f"{probe.name}_mode",
        datafile=target_data.name,
        cova_compute=probe.cova_compute,
        lik_init=probe.lik_init,
        add_markers=probe.add_markers,
        probe_name=probe.name,
    )
    header = (
        f"// D85 replay-save repair probe.\n"
        f"// probe = {probe.name}\n"
        f"// candidate_id = {probe.candidate.candidate_id}\n"
        f"// source_style = {probe.source_style}\n"
        f"// cova_compute = {probe.cova_compute}\n"
        f"// lik_init = {probe.lik_init}\n"
        f"// add_markers = {probe.add_markers}\n"
        f"// purpose = {probe.purpose}\n"
        "// Source YAML/data/model files are not edited. No final BGS truth claim.\n"
    )
    target_mod = LOCAL / f"{probe.name}.mod"
    target_mod.write_text(header + text, encoding="utf-8")

    manifest = {
        "probe": probe.name,
        "candidate_id": probe.candidate.candidate_id,
        "interpretation": probe.candidate.interpretation,
        "source_style": probe.source_style,
        "source_mod": rel(source_mod),
        "source_mode": rel(probe.candidate.source_mode),
        "source_data": rel(probe.candidate.source_data),
        "target_mod": rel(target_mod),
        "target_mode": rel(target_mode),
        "target_data": rel(target_data),
        "target_mod_sha256": sha256(target_mod),
        "target_mode_sha256": sha256(target_mode),
        "target_data_sha256": sha256(target_data),
        "cova_compute": probe.cova_compute,
        "lik_init": probe.lik_init,
        "add_markers": probe.add_markers,
        "zero_lagged_networth_cbl": probe.candidate.zero_lagged_networth_cbl,
    }
    (RUN / f"{probe.name}_manifest.json").write_text(
        json.dumps(manifest, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    write_node_card(probe, manifest)
    return manifest


def preflight_mod(path: Path, probe: Probe) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    out: dict[str, Any] = {
        "lamb_zero_count": len(re.findall(r"^lamb_cbl\s*=\s*0;", text, flags=re.M)),
        "nu_cbl_zero_count": len(re.findall(r"^NU_CBL\s*=\s*0;", text, flags=re.M)),
        "dyn_nu_cbl_zero_count": len(re.findall(r"^\s*#DYN_NU_CBL\s*=\s*0;", text, flags=re.M)),
        "x_bar_assignment_count": len([line for line in lines if re.match(r"\s*x_bar\s*=", line)]),
        "dyn_x_bar_assignment_count": len([line for line in lines if re.match(r"\s*#DYN_x_bar\s*=", line)]),
        "contains_collapsed_nu_xbar": "hypothesisx_bar" in text or "parameterx_bar" in text,
        "lagged_cbl_removed": "+ 0*cbl(-1)" in text,
        "lagged_cbl_active": "(DYN_R-DYN_RCBL)/DYN_Y*cbl(-1)" in text,
    }
    checks = [
        out["lamb_zero_count"] >= 1,
        out["nu_cbl_zero_count"] == 1,
        out["dyn_nu_cbl_zero_count"] == 1,
        out["x_bar_assignment_count"] == 1,
        out["dyn_x_bar_assignment_count"] == 1,
        not out["contains_collapsed_nu_xbar"],
    ]
    if probe.candidate.zero_lagged_networth_cbl:
        checks.append(out["lagged_cbl_removed"] and not out["lagged_cbl_active"])
    else:
        checks.append(out["lagged_cbl_active"] and not out["lagged_cbl_removed"])
    out["preflight_pass"] = bool(all(checks))
    return out


def parse_text_value(text: str, pattern: str) -> float | str:
    match = re.search(pattern, text)
    return float(match.group(1)) if match else "MISSING_VALUE"


def inspect_results_mat(mat_path: Path, label: str) -> dict[str, Any]:
    out: dict[str, Any] = {"results_mat": rel(mat_path), "results_mat_exists": mat_path.exists()}
    if not mat_path.exists():
        return out
    code = (
        f"load('{mat_path}'); "
        "printf('HAS_M %d\\n', exist('M_','var')); "
        "printf('HAS_OO %d\\n', exist('oo_','var')); "
        "printf('HAS_ESTIM_PARAMS %d\\n', exist('estim_params_','var')); "
        "if exist('M_','var') && isfield(M_, 'H'); printf('H_DIM %dx%d\\n', rows(M_.H), columns(M_.H)); printf('H_FINITE %d/%d\\n', sum(isfinite(M_.H(:))), numel(M_.H)); printf('H_DIAG_SUM %.17g\\n', sum(diag(M_.H))); end; "
        "if exist('estim_params_','var'); printf('EST_NVX %d\\n', estim_params_.nvx); printf('EST_NVN %d\\n', estim_params_.nvn); printf('EST_NP %d\\n', estim_params_.np); end; "
        "if exist('M_','var'); names=cellstr(M_.param_names); "
        "for nm={'lamb_cbl','NU_CBL','R','RCBL','Y'}; idx=find(strcmp(names,nm{1})); if ~isempty(idx); printf('PARAM_%s %.17g\\n', nm{1}, M_.params(idx(1))); end; end; "
        "idx1=find(strcmp(names,'lamb_cbl')); idx2=find(strcmp(names,'NU_CBL')); if ~isempty(idx1) && ~isempty(idx2); printf('PARAM_lamb_plus_NU_CBL %.17g\\n', M_.params(idx1(1))+M_.params(idx2(1))); end; "
        "idxr=find(strcmp(names,'R')); idxrc=find(strcmp(names,'RCBL')); idxy=find(strcmp(names,'Y')); if ~isempty(idxr) && ~isempty(idxrc) && ~isempty(idxy); printf('PARAM_lagged_cbl_networth_coeff %.17g\\n', (M_.params(idxr(1))-M_.params(idxrc(1)))/M_.params(idxy(1))); end; end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"{label}_inspect_results", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    out["inspect_returncode"] = run["returncode"]
    out["inspect_seconds"] = run["seconds"]
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    h_ok = out.get("H_DIM") == "11x11" and out.get("H_FINITE") == "121/121"
    dim_ok = out.get("EST_NVX") == "11" and out.get("EST_NVN") == "0" and out.get("EST_NP") == "34"
    cbl_ok = out.get("PARAM_lamb_cbl") in {"0", "0.0", "0."} and out.get("PARAM_NU_CBL") in {"0", "0.0", "0."}
    out["standard_results_gate"] = "PASS" if h_ok and dim_ok and cbl_ok else "BLOCK"
    return out


def inspect_state_mat(mat_path: Path, label: str) -> dict[str, Any]:
    out: dict[str, Any] = {"state_mat": rel(mat_path), "state_mat_exists": mat_path.exists()}
    if not mat_path.exists():
        return out
    code = (
        f"load('{mat_path}'); "
        "printf('HAS_M %d\\n', exist('M_','var')); "
        "printf('HAS_OO %d\\n', exist('oo_','var')); "
        "printf('HAS_ESTIM_PARAMS %d\\n', exist('estim_params_','var')); "
        "printf('HAS_OPTIONS %d\\n', exist('options_','var')); "
        "if exist('M_','var'); names=cellstr(M_.param_names); "
        "for nm={'lamb_cbl','NU_CBL'}; idx=find(strcmp(names,nm{1})); if ~isempty(idx); printf('PARAM_%s %.17g\\n', nm{1}, M_.params(idx(1))); end; end; end;"
    )
    run = run_logged_process_group(["/usr/bin/octave", "--no-gui", "--quiet", "--eval", code], f"{label}_inspect_state", 120, ROOT)
    stdout_path = ROOT / run["stdout_log"]
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    out["inspect_returncode"] = run["returncode"]
    for line in stdout.splitlines():
        parts = line.strip().split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    return out


def run_dynare_mod(name: str, timeout_seconds: int) -> dict[str, Any]:
    parser = run_logged_process_group(
        ["/usr/bin/dynare-preprocessor", f"{name}.mod", "onlyjson", "json=parse", "notime"],
        f"{name}_parser",
        90,
        LOCAL,
    )
    dynare: dict[str, Any] = {"returncode": "SKIPPED_PARSER_FAILED", "seconds": "SKIPPED"}
    if parser["returncode"] == 0:
        dynare = run_logged_process_group(
            [
                "/usr/bin/octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{name}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {name}.mod noclearall nograph nointeractive"
                ),
            ],
            f"{name}_dynare",
            timeout_seconds,
            LOCAL,
        )
    return {
        "parser_returncode": parser["returncode"],
        "parser_seconds": parser["seconds"],
        "parser_timed_out": parser["timed_out"],
        "parser_stdout_log": parser["stdout_log"],
        "parser_stderr_log": parser["stderr_log"],
        "dynare_returncode": dynare["returncode"],
        "dynare_seconds": dynare["seconds"],
        "dynare_timed_out": dynare.get("timed_out", False),
        "dynare_killed_process_group": dynare.get("killed_process_group", False),
        "dynare_stdout_log": dynare.get("stdout_log", ""),
        "dynare_stderr_log": dynare.get("stderr_log", ""),
    }


def write_node_card(probe: Probe, manifest: dict[str, Any]) -> None:
    text = f"""# D85 Node: {probe.name}

Candidate: `{probe.candidate.candidate_id}`

Purpose: {probe.purpose}

Replay-save hypothesis:

- source style: `{probe.source_style}`
- `cova_compute={probe.cova_compute}`
- `lik_init={probe.lik_init}`
- marker/manual saves enabled: `{probe.add_markers}`

CBL boundary:

- {probe.candidate.interpretation}
- Source YAML/data/model files are not edited.
- This node can only certify replay artifact mechanics, not posterior validity or final BGS truth.

Generated artifacts:

- `.mod`: `{manifest['target_mod']}`
- mode file: `{manifest['target_mode']}`
- data file: `{manifest['target_data']}`
"""
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    (NODE_CARDS / f"d85_node_{probe.name}.md").write_text(text, encoding="utf-8")


def run_probe(probe: Probe) -> dict[str, Any]:
    manifest = build_probe_mod(probe)
    target_mod = ROOT / manifest["target_mod"]
    preflight = preflight_mod(target_mod, probe)
    run = {"parser_returncode": "SKIPPED_PREFLIGHT_FAILED", "dynare_returncode": "SKIPPED_PREFLIGHT_FAILED"}
    if preflight["preflight_pass"]:
        run = run_dynare_mod(probe.name, 900)

    stdout_path = ROOT / run.get("dynare_stdout_log", "")
    stdout = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    stderr_path = ROOT / run.get("dynare_stderr_log", "")
    stderr = stderr_path.read_text(encoding="utf-8", errors="replace") if stderr_path.exists() else ""

    standard_results = LOCAL / probe.name / "Output" / f"{probe.name}_results.mat"
    results = inspect_results_mat(standard_results, probe.name)
    pre_state = inspect_state_mat(LOCAL / f"{probe.name}_pre_state.mat", f"{probe.name}_pre")
    post_state = inspect_state_mat(LOCAL / f"{probe.name}_post_state.mat", f"{probe.name}_post")

    output_dir = LOCAL / probe.name / "Output"
    output_files = sorted(path.name for path in output_dir.glob("*")) if output_dir.exists() else []
    row = {
        "probe": probe.name,
        "candidate_id": probe.candidate.candidate_id,
        "source_style": probe.source_style,
        "cova_compute": probe.cova_compute,
        "lik_init": probe.lik_init,
        "add_markers": probe.add_markers,
        "preflight_pass": preflight["preflight_pass"],
        "parser_returncode": run.get("parser_returncode"),
        "dynare_returncode": run.get("dynare_returncode"),
        "dynare_seconds": run.get("dynare_seconds"),
        "dynare_timed_out": run.get("dynare_timed_out"),
        "initial_log_posterior": parse_text_value(stdout, r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)"),
        "laplace_log_data_density": parse_text_value(stdout, r"Log data density \[Laplace approximation\]\s*(?:is|=)\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)"),
        "total_computing_time_seen": "Total computing time" in stdout,
        "pre_estimation_marker": "D85_PRE_ESTIMATION_MARKER_REACHED" in stdout,
        "pre_save_marker": "D85_PRE_SAVE_MARKER_REACHED" in stdout,
        "post_estimation_marker": "D85_POST_ESTIMATION_MARKER_REACHED" in stdout,
        "post_save_marker": "D85_POST_SAVE_MARKER_REACHED" in stdout,
        "standard_results_exists": results.get("results_mat_exists"),
        "standard_results_gate": results.get("standard_results_gate", "NO_RESULTS"),
        "H_DIM": results.get("H_DIM"),
        "H_FINITE": results.get("H_FINITE"),
        "EST_NVX": results.get("EST_NVX"),
        "EST_NVN": results.get("EST_NVN"),
        "EST_NP": results.get("EST_NP"),
        "PARAM_lamb_cbl": results.get("PARAM_lamb_cbl"),
        "PARAM_NU_CBL": results.get("PARAM_NU_CBL"),
        "PARAM_lamb_plus_NU_CBL": results.get("PARAM_lamb_plus_NU_CBL"),
        "PARAM_lagged_cbl_networth_coeff": results.get("PARAM_lagged_cbl_networth_coeff"),
        "pre_state_exists": pre_state.get("state_mat_exists"),
        "post_state_exists": post_state.get("state_mat_exists"),
        "output_files": ",".join(output_files),
        "stdout_log": run.get("dynare_stdout_log", ""),
        "stderr_log": run.get("dynare_stderr_log", ""),
        "stderr_has_signal": "fatal: caught signal" in stderr or "segmentation" in stderr.lower(),
    }
    detail = {
        "row": row,
        "manifest": manifest,
        "preflight": preflight,
        "run": run,
        "results": results,
        "pre_state": pre_state,
        "post_state": post_state,
    }
    (RUN / f"{probe.name}_detail.json").write_text(
        json.dumps(detail, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    return detail


def classify(rows: list[dict[str, Any]]) -> str:
    if any(row.get("standard_results_gate") == "PASS" for row in rows):
        return "D85_REPLAY_RESULTS_MAT_GATE_PASS_MH_MECHANICS_READY"
    if any(row.get("post_state_exists") for row in rows):
        return "D85_REPLAY_STANDARD_SAVE_BLOCKED_SUBSTITUTE_ARTIFACT_PASS_WITH_LIMITS"
    return "D85_REPLAY_SAVE_EXIT_MINUS_11_EXACTLY_CLASSIFIED_REMAINING_BLOCKER"


def main() -> None:
    started = time.time()
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    audit_rows = source_audit_rows()
    write_tsv(SOURCE_AUDIT_TSV, audit_rows, ["role", "path", "exists", "sha256"])
    write_normalized_diff()

    details = [run_probe(probe) for probe in PROBES]
    rows = [detail["row"] for detail in details]
    write_tsv(SUMMARY_TSV, rows, list(rows[0].keys()))

    result = {
        "phase": "D85",
        "verdict": classify(rows),
        "elapsed_seconds": round(time.time() - started, 3),
        "source_audit": audit_rows,
        "normalized_diff": rel(NORMALIZED_DIFF_MD),
        "summary_tsv": rel(SUMMARY_TSV),
        "details": details,
        "nonclaims": [
            "no posterior convergence",
            "no economic comparison",
            "no final BGS truth",
            "no full 54-row model",
            "no shock or counterfactual readiness",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, default=json_default) + "\n", encoding="utf-8")
    print(json.dumps({"verdict": result["verdict"], "elapsed_seconds": result["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
