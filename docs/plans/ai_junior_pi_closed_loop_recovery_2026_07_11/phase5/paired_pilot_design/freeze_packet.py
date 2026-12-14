#!/usr/bin/env python3
"""Generate an unreviewed Phase 5A candidate manifest; never accept it."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path


def _load_validator(script_path: Path):
    spec = importlib.util.spec_from_file_location("phase5a_packet_validator", script_path)
    if spec is None or spec.loader is None:
        raise SystemExit("could_not_load_phase5a_packet_validator")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[5])
    parser.add_argument("--write-candidate", action="store_true")
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    validator = _load_validator(Path(__file__).with_name("validate_packet.py"))
    manifest = validator.build_manifest(repo_root)
    encoded = (
        json.dumps(manifest, ensure_ascii=True, allow_nan=False, indent=2) + "\n"
    ).encode("ascii")
    freeze_record = None
    freeze_record_encoded = None
    if args.write_candidate:
        path = repo_root / validator.PACKET_ROOT / "packet_manifest.json"
        path.write_bytes(encoded)
        freeze_record = validator.build_freeze_record(repo_root)
        freeze_record_encoded = (
            json.dumps(freeze_record, ensure_ascii=True, allow_nan=False, indent=2) + "\n"
        ).encode("ascii")
        freeze_path = repo_root / validator.FREEZE_RECORD_PATH
        freeze_path.parent.mkdir(parents=True, exist_ok=True)
        freeze_path.write_bytes(freeze_record_encoded)
    print(
        json.dumps(
            {
                "status": "candidate_manifest_generated_not_reviewed_not_accepted",
                "wrote_candidate_manifest_and_freeze_record": args.write_candidate,
                "manifest_file_sha256": hashlib.sha256(encoded).hexdigest(),
                "manifest_payload_sha256": manifest["manifest_payload_sha256"],
                "freeze_record_path": validator.FREEZE_RECORD_PATH.as_posix(),
                "freeze_record_file_sha256": (
                    hashlib.sha256(freeze_record_encoded).hexdigest()
                    if freeze_record_encoded is not None
                    else None
                ),
                "review_target_sha256": (
                    freeze_record["review_target_sha256"]
                    if freeze_record is not None
                    else None
                ),
                "authorization_status": "none",
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
