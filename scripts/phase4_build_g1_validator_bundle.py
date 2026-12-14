#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

from dynaremcp.ai_junior_pi_g1_bundle import (
    G1_ARCHIVE_PATH,
    G1_CANDIDATE_BINDING_PATH,
    G1_EXPECTED_REPORT,
    G1_MANIFEST_PATH,
    build_candidate_binding,
    build_g1_validator_bundle,
    run_g1_validator,
    validate_candidate_binding,
    validate_g1_validator_bundle,
)

PREFLIGHT_RECORD = (
    REPO_ROOT
    / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase4/"
    "phase_04a_04_model_free_sealed_g1_record.json"
)
PREFLIGHT_STDOUT = PREFLIGHT_RECORD.with_name("phase_04a_04_sealed_g1_stdout.raw")
PREFLIGHT_STDERR = PREFLIGHT_RECORD.with_name("phase_04a_04_sealed_g1_stderr.raw")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--record-model-free-preflight", action="store_true")
    args = parser.parse_args(argv)
    archive_path = REPO_ROOT / G1_ARCHIVE_PATH
    manifest_path = REPO_ROOT / G1_MANIFEST_PATH
    manifest = build_g1_validator_bundle(REPO_ROOT, archive_path, manifest_path)
    validate_g1_validator_bundle(archive_path, manifest)
    candidate = build_candidate_binding(
        archive_path=archive_path,
        manifest_path=manifest_path,
        manifest=manifest,
        python_executable=Path(sys.executable).resolve(),
        expected_report=json.loads((REPO_ROOT / G1_EXPECTED_REPORT).read_text()),
    )
    validate_candidate_binding(candidate)
    candidate_path = REPO_ROOT / G1_CANDIDATE_BINDING_PATH
    candidate_path.write_text(json.dumps(candidate, indent=2, sort_keys=True) + "\n")
    result: dict[str, object] = {
        "archive": manifest["archive"],
        "candidate": candidate_path.as_posix(),
    }
    if args.record_model_free_preflight:
        record, stdout, stderr = run_g1_validator(
            repo_root=REPO_ROOT,
            archive_path=archive_path,
            manifest_path=manifest_path,
            manifest=manifest,
            candidate=candidate,
            packet_sha256=None,
            supervisor_pid=None,
            mode="model_free_synthetic",
        )
        if record["status"] != "PASS" or stderr:
            raise RuntimeError("model-free sealed G1 preflight failed")
        PREFLIGHT_RECORD.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
        PREFLIGHT_STDOUT.write_bytes(stdout)
        PREFLIGHT_STDERR.write_bytes(stderr)
        result["model_free_preflight"] = {
            "record": PREFLIGHT_RECORD.as_posix(),
            "stdout": PREFLIGHT_STDOUT.as_posix(),
            "stderr": PREFLIGHT_STDERR.as_posix(),
            "status": record["status"],
        }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
