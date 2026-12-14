#!/usr/bin/env python3
"""D122 supervised long-runtime worker.

This worker runs the D122 report-bearing restricted posterior protocol outside
the interactive stream. It writes heartbeat state, command logs, partial-backend
status, and a close record when it exits.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
PYTHON = Path(sys.executable)
RUNNER = RUN / "d122_long_restricted_replicate.py"
INSPECTOR = RUN / "d122_partial_backend_inspector.py"
STATE_JSON = RUN / "d122_supervised_long_runtime_state.json"
COMMAND_LOG = RUN / "d122_supervised_long_runtime_command.log"
CLOSE_RECORD = PKG / "d122_supervised_long_runtime_close_record.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d122.md"

MAX_SECONDS = 8 * 60 * 60
HEARTBEAT_SECONDS = 300
FIRST_LABEL = "d122_clean_a1_first_8192"
SECOND_LABEL = "d122_clean_a2_second_8192"
BGS_ENV_BIN = "/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def now() -> float:
    return time.time()


def write_state(payload: dict[str, Any]) -> None:
    STATE_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run_inspector() -> None:
    subprocess.run([str(PYTHON), str(INSPECTOR)], cwd=str(ROOT), env=clean_env(), check=False)


def clean_env() -> dict[str, str]:
    return {
        "HOME": os.environ.get("HOME", "/home/chakwong"),
        "USER": os.environ.get("USER", "chakwong"),
        "PATH": f"{BGS_ENV_BIN}:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
        "MPLCONFIGDIR": "/tmp/bgs_mpl",
        "XDG_CACHE_HOME": "/tmp/bgs_xdg_cache",
        "PYTHONUNBUFFERED": "1",
    }


def load_result(label: str) -> dict[str, Any] | None:
    path = RUN / f"{label}_result.json"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def result_passes_first_gate(result: dict[str, Any] | None) -> bool:
    if not result:
        return False
    return result.get("verdict") in {
        "D122_FIRST_LONG_REPLICATE_STRONG_PASS_SECOND_REPLICATE_REQUIRED",
        "D122_FIRST_LONG_REPLICATE_REPORTABLE_PASS_SECOND_REPLICATE_REQUIRED",
    }


def run_replicate(label: str, seed: str, deadline: float) -> dict[str, Any]:
    remaining = max(1, int(deadline - now()))
    cmd = [
        "timeout",
        str(remaining),
        str(PYTHON),
        str(RUNNER),
        "--walkers",
        "64",
        "--steps",
        "8192",
        "--seeds",
        seed,
        "--label",
        label,
    ]
    started = now()
    with COMMAND_LOG.open("ab") as log:
        log.write(("\n\n## " + label + "\n").encode("utf-8"))
        log.write(("command: " + " ".join(cmd) + "\n").encode("utf-8"))
        log.flush()
        proc = subprocess.Popen(cmd, cwd=str(ROOT), env=clean_env(), stdout=log, stderr=subprocess.STDOUT)
        while proc.poll() is None:
            write_state(
                {
                    "status": "running",
                    "label": label,
                    "seed": seed,
                    "pid": proc.pid,
                    "elapsed_seconds": round(now() - started, 3),
                    "overall_elapsed_seconds": round(now() - (deadline - MAX_SECONDS), 3),
                    "deadline_epoch": deadline,
                    "command_log": rel(COMMAND_LOG),
                    "partial_status": rel(RUN / "d122_partial_backend_status.tsv"),
                    "nonclaim": "running state does not establish posterior validity or D122 pass/fail",
                }
            )
            time.sleep(HEARTBEAT_SECONDS)
        rc = int(proc.returncode)
        log.write((f"\nexit_code: {rc}\n").encode("utf-8"))
        log.flush()
    run_inspector()
    result = load_result(label)
    return {
        "label": label,
        "seed": seed,
        "exit_code": rc,
        "elapsed_seconds": round(now() - started, 3),
        "result_path": rel(RUN / f"{label}_result.json") if (RUN / f"{label}_result.json").exists() else None,
        "verdict": result.get("verdict") if result else None,
        "next_frontier": result.get("next_frontier") if result else None,
    }


def write_close(payload: dict[str, Any]) -> None:
    first = payload.get("first", {})
    second = payload.get("second", {})
    CLOSE_RECORD.write_text(
        "# D122 Supervised Long-Runtime Close Record\n\n"
        "Date: 2026-06-27\n\n"
        f"Verdict: `{payload.get('verdict')}`.\n\n"
        "This close record is produced by the detached D122 worker. It does not "
        "claim posterior validity, active `lamb_cbl` repair, full-54 BGS truth, "
        "shock/counterfactual readiness, or overall project completion.\n\n"
        "## Runtime Summary\n\n"
        "| replicate | seed | exit code | elapsed seconds | verdict |\n"
        "| --- | ---: | ---: | ---: | --- |\n"
        f"| first | {first.get('seed')} | {first.get('exit_code')} | {first.get('elapsed_seconds')} | `{first.get('verdict')}` |\n"
        f"| second | {second.get('seed', 'N/A')} | {second.get('exit_code', 'N/A')} | {second.get('elapsed_seconds', 'N/A')} | `{second.get('verdict', 'N/A')}` |\n\n"
        "## Artifacts\n\n"
        f"- State JSON: `{rel(STATE_JSON)}`\n"
        f"- Command log: `{rel(COMMAND_LOG)}`\n"
        f"- Partial backend status: `{rel(RUN / 'd122_partial_backend_status.tsv')}`\n"
        f"- First result: `{first.get('result_path')}`\n"
        f"- Second result: `{second.get('result_path', 'N/A')}`\n\n"
        "## Next Frontier\n\n"
        f"`{payload.get('next_frontier')}`\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# D122 Senior PI Readout\n\n"
        "Date: 2026-06-27\n\n"
        f"D122 detached worker verdict: `{payload.get('verdict')}`.\n\n"
        "The worker ran under the D119/D121 restricted fixed-low-`lamb_cbl` "
        "posterior evidence contract. See the close record and command log for "
        "exact runtime status. No final BGS truth, active `lamb_cbl`, full-54, "
        "shock/counterfactual, or overall project-completion claim follows from "
        "this worker unless the recorded gates pass.\n\n"
        f"Next frontier: `{payload.get('next_frontier')}`.\n",
        encoding="utf-8",
    )


def main() -> None:
    started = now()
    deadline = started + MAX_SECONDS
    RUN.mkdir(parents=True, exist_ok=True)
    payload: dict[str, Any] = {
        "status": "started",
        "started_epoch": started,
        "deadline_epoch": deadline,
        "max_seconds": MAX_SECONDS,
        "nonclaim": "detached worker state does not establish posterior validity or D122 pass/fail",
    }
    write_state(payload)

    first = run_replicate(FIRST_LABEL, "12221", deadline)
    payload["first"] = first
    if now() < deadline and result_passes_first_gate(load_result(FIRST_LABEL)):
        second = run_replicate(SECOND_LABEL, "12222", deadline)
        payload["second"] = second
    else:
        payload["second"] = {}

    first_result = load_result(FIRST_LABEL)
    second_result = load_result(SECOND_LABEL)
    if second_result and second_result.get("verdict", "").startswith("D122_TWO_REPLICATE"):
        payload["verdict"] = second_result["verdict"]
        payload["next_frontier"] = second_result.get("next_frontier")
    elif first_result and result_passes_first_gate(first_result):
        payload["verdict"] = "D122_FIRST_LONG_REPLICATE_PASSED_SECOND_NOT_COMPLETED_IN_WORKER_WINDOW"
        payload["next_frontier"] = "D122_SECOND_LONG_REPLICATE"
    elif first.get("exit_code") == 124:
        payload["verdict"] = "D122_FIRST_LONG_REPLICATE_TIMED_OUT_WITH_PARTIAL_BACKEND"
        payload["next_frontier"] = "D122_PARTIAL_BACKEND_REVIEW_AND_RUNTIME_BUDGET_REPAIR"
    elif first_result:
        payload["verdict"] = first_result.get("verdict", "D122_FIRST_LONG_REPLICATE_CLASSIFIED")
        payload["next_frontier"] = first_result.get("next_frontier", "D122_LOCALIZE_FIRST_REPLICATE")
    else:
        payload["verdict"] = "D122_FIRST_LONG_REPLICATE_NO_RESULT_JSON"
        payload["next_frontier"] = "D122_RUNTIME_FAILURE_REPAIR"
    payload["status"] = "closed"
    payload["elapsed_seconds"] = round(now() - started, 3)
    write_state(payload)
    write_close(payload)


if __name__ == "__main__":
    main()
