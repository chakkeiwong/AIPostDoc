#!/usr/bin/env python3
"""D208 localizer for recurring Dynare -11 return code after objective print."""

from __future__ import annotations

import csv
import json
import math
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"

D198 = BASE / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29"
BASE_MOD = D198 / "local_inputs/d198s19603_scale_consistent_truth.mod"
BASE_CSV = D198 / "local_inputs/d198s19603_corrected.csv"
BASE_MODE = D198 / "local_inputs/d198s19603_scale_consistent_truth_mode.mat"
BASE_STDOUT = D198 / "run/logs/d198s19603_scale_consistent_truth_dynare_stdout.log"
BASE_STDRR = D198 / "run/logs/d198s19603_scale_consistent_truth_dynare_stderr.log"
BASE_TSV = D198 / "run/d198_dynare_selected_point_replay.tsv"

RESULT_JSON = RUN / "d208_dynare_teardown_returncode_localizer_result.json"
MATRIX_TSV = RUN / "d208_dynare_teardown_variant_matrix.tsv"
PHASE_RESULT = PKG / "d208_phase_result.md"
GAP_LEDGER = PKG / "d208_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d208.md"
NODE_CARD = PKG / "node_cards/d208_node_001_dynare_teardown_returncode.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def parse_initial_value(*paths: Path) -> float:
    pattern = re.compile(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)")
    for path in paths:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        match = pattern.search(text)
        if match:
            return float(match.group(1))
    return math.nan


def stderr_fingerprint(path: Path) -> str:
    if not path.exists():
        return "missing"
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return " | ".join(lines[:4]) if lines else "empty"


def copy_inputs() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BASE_CSV, LOCAL / BASE_CSV.name)
    shutil.copy2(BASE_MODE, LOCAL / BASE_MODE.name)


def make_variant_mod(label: str, source: str, variant: str) -> Path:
    mod_path = LOCAL / f"{label}.mod"
    text = source
    if variant == "base_copy":
        pass
    elif variant == "no_nodiagnostic":
        text = text.replace(", nodisplay, nograph, nodiagnostic", ", nodisplay, nograph")
    elif variant == "no_nodisplay":
        text = text.replace(", nodisplay, nograph, nodiagnostic", ", nograph, nodiagnostic")
    elif variant == "no_sub_draws":
        text = text.replace(", sub_draws=0, nodisplay, nograph, nodiagnostic", ", nodisplay, nograph, nodiagnostic")
    else:
        raise ValueError(f"unknown variant {variant}")
    mod_path.write_text(text, encoding="utf-8")
    return mod_path


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            check=False,
        )
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


def post_marker_seen(path: Path) -> bool:
    if not path.exists():
        return False
    return "D208_AFTER_DYNARE_MARKER" in path.read_text(encoding="utf-8", errors="replace")


def write_markdown(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    row_lines = [
        "| variant | return code | objective | marker after Dynare | interpretation |",
        "| --- | ---: | ---: | --- | --- |",
    ]
    for row in rows:
        row_lines.append(
            f"| {row['variant']} | {row['dynare_returncode']} | {row['initial_objective']} | {row['post_marker_seen']} | {row['classification']} |"
        )
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D208 Phase Result: Dynare Teardown Return-Code Localizer",
                "",
                f"Verdict: `{result['verdict']}`",
                "",
                result["interpretation"],
                "",
                "Variant matrix:",
                "",
                *row_lines,
                "",
                "Nonclaims: no posterior validity, no final BGS truth, no committee readiness, no publication-grade synthetic recovery.",
                "",
                f"Matrix: `{rel(MATRIX_TSV)}`.",
                f"Result JSON: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D208 Gap Ledger Update",
                "",
                f"Decision: `{result['decision']}`.",
                "",
                "The D207 Dynare row remains a committee blocker unless a clean-exit objective",
                "path is found or a committee-acceptable explanation is written.",
                "",
                "Next evidence needed: either repair the Dynare objective-extraction path so",
                "that it exits cleanly with the same objective, or classify the dirty teardown",
                "as a documented runtime limitation and avoid using it as independent-pipeline",
                "closure evidence.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior PI Readout D208",
                "",
                result["interpretation"],
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D208 Node 001: Dynare Teardown Return Code",
                "",
                "Hypothesis: the Dynare `-11` return code is a post-objective teardown artifact",
                "that can be bypassed by a small package-local command or option change.",
                "",
                f"Verdict: `{result['verdict']}`.",
                "",
                f"Evidence: `{rel(RESULT_JSON)}` and `{rel(MATRIX_TSV)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D208",
        "objective": "Dynare teardown return-code localizer",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_mcmc_validity",
            "no_final_bgs_truth",
            "no_committee_submission_readiness",
            "no_publication_grade_synthetic_recovery",
        ],
    }
    required = [BASE_MOD, BASE_CSV, BASE_MODE, BASE_STDOUT, BASE_TSV]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D208_BLOCKED_MISSING_BASELINE_ARTIFACTS",
                "decision": "missing_baseline_artifacts",
                "missing_inputs": missing,
                "interpretation": "D208 cannot run because required D198 baseline artifacts are missing.",
                "elapsed_seconds": time.time() - started,
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_markdown(result, [])
        return 1

    base_rows = read_tsv(BASE_TSV)
    base_row = next(
        row for row in base_rows
        if row["seed"] == "19603" and row["point"] == "scale_consistent_truth"
    )
    baseline_objective = float(base_row["dynare_initial_log_posterior_or_likelihood"])
    baseline_returncode = int(base_row["dynare_returncode"])
    copy_inputs()
    source = BASE_MOD.read_text(encoding="utf-8", errors="replace")
    variants = ["base_copy", "no_nodiagnostic", "no_nodisplay", "no_sub_draws"]
    rows: list[dict[str, Any]] = []
    for variant in variants:
        label = f"d208_{variant}"
        mod_path = make_variant_mod(label, source, variant)
        parser_rc, parser_seconds = run_logged(
            ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
            f"{label}_parser",
            90,
            LOCAL,
        )
        dynare_rc: int | str = "SKIPPED"
        dynare_seconds: float | str = "SKIPPED"
        if parser_rc == 0:
            code = (
                f"setenv('XDG_RUNTIME_DIR','/tmp/d208-{variant}'); "
                "addpath('/usr/lib/dynare/matlab'); "
                f"dynare {mod_path.name} noclearall nograph nointeractive; "
                "disp('D208_AFTER_DYNARE_MARKER');"
            )
            dynare_rc, dynare_seconds = run_logged(
                ["octave", "--no-gui", "--quiet", "--eval", code],
                f"{label}_dynare",
                900,
                LOCAL,
            )
        stdout = LOGS / f"{label}_dynare_stdout.log"
        stderr = LOGS / f"{label}_dynare_stderr.log"
        log_path = LOCAL / f"{label}.log"
        initial = parse_initial_value(log_path, stdout, stderr)
        residual = initial - baseline_objective if math.isfinite(initial) else math.nan
        marker = post_marker_seen(stdout)
        if parser_rc != 0:
            classification = "parser_failed"
        elif not math.isfinite(initial):
            classification = "no_objective_printed"
        elif dynare_rc == 0 and abs(residual) <= 1e-6:
            classification = "clean_exit_same_objective"
        elif dynare_rc == -11 and abs(residual) <= 1e-6 and not marker:
            classification = "objective_printed_then_dynare_call_aborted_before_octave_marker"
        elif dynare_rc == -11 and abs(residual) <= 1e-6 and marker:
            classification = "objective_printed_and_octave_marker_seen_but_process_dirty"
        else:
            classification = "unexpected_runtime_signature"
        rows.append(
            {
                "variant": variant,
                "parser_returncode": parser_rc,
                "parser_seconds": round(parser_seconds, 3),
                "dynare_returncode": dynare_rc,
                "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
                "initial_objective": initial,
                "baseline_objective": baseline_objective,
                "objective_minus_baseline": residual,
                "post_marker_seen": marker,
                "classification": classification,
                "stderr_fingerprint": stderr_fingerprint(stderr),
                "mod_path": rel(mod_path),
                "stdout_log": rel(stdout),
                "stderr_log": rel(stderr),
            }
        )

    clean = [row for row in rows if row["classification"] == "clean_exit_same_objective"]
    objective_then_abort = [
        row for row in rows
        if row["classification"] == "objective_printed_then_dynare_call_aborted_before_octave_marker"
    ]
    if clean:
        verdict = "D208_DYNARE_TEARDOWN_REPAIRED_BY_PACKAGE_LOCAL_VARIANT"
        decision = "clean_exit_variant_found"
        interpretation = (
            "D208 found a package-local Dynare command variant that preserves the D198 "
            "scale-consistent objective and exits cleanly. This repairs the selected-point "
            "automation issue for the tested sample, but it does not prove posterior validity."
        )
    elif objective_then_abort:
        verdict = "D208_DYNARE_OBJECTIVE_USABLE_BUT_TEARDOWN_ABORT_PERSISTS"
        decision = "selected_point_objective_extractable_dirty_teardown_unrepaired"
        interpretation = (
            "D208 reproduced the D198 objective exactly in package-local variants, but every "
            "tested Dynare call returned -11 before the post-Dynare Octave marker. The objective "
            "is extractable and numerically stable, but the selected-point Dynare path is not a "
            "clean independent automation pipeline. This keeps the D207 Dynare row partial."
        )
    else:
        verdict = "D208_DYNARE_TEARDOWN_SIGNATURE_UNRESOLVED"
        decision = "runtime_signature_unresolved"
        interpretation = (
            "D208 did not find a clean-exit variant and did not obtain a simple repeated "
            "objective-then-abort signature. The Dynare return-code issue remains unresolved."
        )

    result.update(
        {
            "verdict": verdict,
            "decision": decision,
            "baseline_objective": baseline_objective,
            "baseline_returncode": baseline_returncode,
            "variant_count": len(rows),
            "clean_exit_variant_count": len(clean),
            "objective_then_abort_count": len(objective_then_abort),
            "interpretation": interpretation,
            "artifacts": {
                "matrix": rel(MATRIX_TSV),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
            },
            "elapsed_seconds": time.time() - started,
        }
    )
    fields = [
        "variant",
        "parser_returncode",
        "parser_seconds",
        "dynare_returncode",
        "dynare_seconds",
        "initial_objective",
        "baseline_objective",
        "objective_minus_baseline",
        "post_marker_seen",
        "classification",
        "stderr_fingerprint",
        "mod_path",
        "stdout_log",
        "stderr_log",
    ]
    write_tsv(MATRIX_TSV, rows, fields)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(result, rows)
    return 0 if clean else 2


if __name__ == "__main__":
    raise SystemExit(main())
