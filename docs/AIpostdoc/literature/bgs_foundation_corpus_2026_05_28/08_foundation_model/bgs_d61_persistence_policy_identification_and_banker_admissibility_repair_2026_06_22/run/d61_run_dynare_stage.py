#!/usr/bin/env python3
"""Run bounded parser/Dynare stages for D61 variants."""

from __future__ import annotations

import argparse
import json
import subprocess
import time
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
LOGS = PACKAGE / "run" / "logs"


def run_logged(cmd: list[str], label: str, timeout_seconds: int) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    start = time.time()
    try:
        completed = subprocess.run(
            cmd,
            cwd=LOCAL,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )
        (LOGS / f"{label}_stdout.log").write_text(completed.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(completed.stderr, encoding="utf-8")
        return completed.returncode, time.time() - start
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - start


def append_progress(row: str) -> None:
    path = PACKAGE / "progress_ledger.md"
    path.write_text(path.read_text(encoding="utf-8") + row, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("mod_name")
    parser.add_argument("--label", required=True)
    parser.add_argument("--parser-timeout", type=int, default=60)
    parser.add_argument("--dynare-timeout", type=int, default=1800)
    parser.add_argument("--dynare", action="store_true")
    args = parser.parse_args()

    summary: dict[str, object] = {"mod_name": args.mod_name, "label": args.label}
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", args.mod_name, "onlyjson", "json=parse", "notime"],
        f"{args.label}_parser",
        args.parser_timeout,
    )
    summary["parser_returncode"] = parser_rc
    summary["parser_seconds"] = round(parser_seconds, 3)
    if args.dynare and parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "/usr/bin/octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/{args.label}-runtime'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {args.mod_name} noclearall nograph nointeractive"
                ),
            ],
            f"{args.label}_dynare",
            args.dynare_timeout,
        )
        summary["dynare_returncode"] = dynare_rc
        summary["dynare_seconds"] = round(dynare_seconds, 3)

    (PACKAGE / f"run/{args.label}_stage_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    lines = ["field\tvalue"] + [f"{key}\t{value}" for key, value in summary.items()]
    (PACKAGE / f"run/{args.label}_stage_summary.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    append_progress(
        f"| 2026-06-22 runtime | Ran D61 stage `{args.label}` for `{args.mod_name}`. | `run/{args.label}_stage_summary.*` | rc={int(summary.get('dynare_returncode', parser_rc))} |\n"
    )
    raise SystemExit(int(summary.get("dynare_returncode", parser_rc)))


if __name__ == "__main__":
    main()
