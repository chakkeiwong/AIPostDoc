"""Add a tool-field citation instruction to a fresh copy of the task bank."""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess

from build_bank import ROOT, verified_parent

OLD_INSTRUCTION = "Cite source IDs and line numbers for each material claim."
NEW_INSTRUCTION = (
    "Cite source IDs and line numbers for each material claim. For every "
    "material claim that relies on a tool result, also cite an exact JSON "
    "Pointer from the appended evidence envelope's field_index in evidence_refs. "
    "Use only pointers listed for that task."
)


def require_under_runs(path, label):
    resolved = path.resolve()
    try:
        resolved.relative_to(ROOT / "runs")
    except ValueError as exc:
        raise ValueError(f"{label} must stay under this repository's ignored runs/ directory") from exc
    return resolved


def prepare(source_work, output_work):
    source_work = require_under_runs(source_work, "--source-work")
    output_work = require_under_runs(output_work, "--output-work")
    if output_work.exists():
        raise FileExistsError(f"Preserving existing run directory: {output_work}")
    manifest, rows = verified_parent(source_work)
    changed = []
    for row in rows:
        if row.get("tool") is None:
            continue
        if row["prompt"].split("\n", 1)[0].count(OLD_INSTRUCTION) != 1:
            raise ValueError(f"Expected task instruction is missing for {row['id']}")
        row["prompt"] = row["prompt"].replace(OLD_INSTRUCTION, NEW_INSTRUCTION, 1)
        row["prompt_sha256"] = sha256(row["prompt"].encode("utf-8")).hexdigest()
        changed.append(row["id"])
    if len(changed) != 14:
        raise ValueError(f"Expected fourteen tool prompts, found {len(changed)}")

    for source in manifest["source_rows"]:
        excerpt = source_work / source["materialized_excerpt"]
        source["materialized_excerpt"] = os.path.relpath(excerpt, output_work)
    output_work.mkdir(parents=True)
    new_input = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows).encode("utf-8")
    with (output_work / "inputs.jsonl").open("xb") as stream:
        stream.write(new_input)
    manifest.update(
        parent_created_utc=manifest["created_utc"],
        created_utc=datetime.now(timezone.utc).isoformat(),
        variant_builder_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        parent_run=str(source_work),
        parent_inputs_sha256=manifest["inputs_sha256"],
        input_variant="tool_pointer_citation_instruction_v1",
        prompt_variant_changed_task_ids=changed,
        inputs_sha256=sha256(new_input).hexdigest(),
    )
    with (output_work / "manifest.json").open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    summary = {
        "status": "complete",
        "source_work": str(source_work),
        "output_work": str(output_work),
        "parent_inputs_sha256": manifest["parent_inputs_sha256"],
        "inputs_sha256": manifest["inputs_sha256"],
        "changed_task_ids": changed,
        "task_count": len(rows),
        "answer_key_materialized": False,
    }
    with (output_work / "prompt_variant_manifest.json").open("x", encoding="utf-8") as stream:
        json.dump(summary, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-work", type=Path, required=True)
    parser.add_argument("--output-work", type=Path, required=True)
    args = parser.parse_args()
    try:
        prepare(args.source_work, args.output_work)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
