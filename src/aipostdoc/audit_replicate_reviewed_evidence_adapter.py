from __future__ import annotations

import argparse
import json
from pathlib import Path


ADAPTER_ID = "reviewed_package_reader_v1"


def observe_reviewed_package(request: dict[str, object]) -> dict[str, object]:
    manifest = json.loads(
        Path(str(request["package_manifest"])).read_text(encoding="utf-8")
    )
    validation = json.loads(
        Path(str(request["package_validation"])).read_text(encoding="utf-8")
    )
    files = manifest.get("files", [])
    roles = sorted(
        {
            str(row.get("role"))
            for row in files
            if isinstance(row, dict) and isinstance(row.get("role"), str)
        }
    )
    return {
        "schema_version": "audit_replicate_reviewed_package_observation.v1",
        "adapter_id": ADAPTER_ID,
        "evidence_class": "preexisting_reviewed_evidence_replay",
        "package_id": manifest.get("package_id"),
        "package_schema_version": manifest.get("schema_version"),
        "package_scientific_status": manifest.get("scientific_status"),
        "package_nonclaims": manifest.get("nonclaims"),
        "package_file_count": len(files) if isinstance(files, list) else 0,
        "package_roles": roles,
        "validation_schema_version": validation.get("schema_version"),
        "validation_accepted_observation": validation.get("accepted"),
        "validation_scientific_status": validation.get("scientific_status"),
        "non_authoritative": True,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--adapter-id", required=True)
    parser.add_argument("--request", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    if args.adapter_id != ADAPTER_ID:
        return 2
    request = json.loads(Path(args.request).read_text(encoding="utf-8"))
    output = observe_reviewed_package(request)
    Path(args.output).write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
