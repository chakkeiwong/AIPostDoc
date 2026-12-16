"""Create a provenance-linked evidence envelope from saved tool outputs."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE_REF = re.compile(r"\[([^:\]]+):(\d+)-(\d+)\s+\|\s+([^\]]+)\]")
ROLE_BY_KEY = {
    "status": "status",
    "judgment": "status",
    "logical_verdict": "status",
    "algebraic_verdict": "status",
    "translation_status": "status",
    "support_level": "scope_limits",
    "scope": "scope_limits",
    "limitations": "scope_limits",
    "nonclaims": "scope_limits",
    "possible_qualification": "scope_limits",
    "gaps": "scope_limits",
    "uncertainties": "uncertainty",
    "assumption_check": "uncertainty",
    "source_wording": "uncertainty",
    "next_action": "next_action",
    "suggested_next_tools": "next_action",
    "passages": "tool_evidence",
    "equations": "tool_evidence",
    "steps": "tool_evidence",
    "conditions": "tool_evidence",
    "state_check": "tool_evidence",
    "selected_ids": "tool_evidence",
    "papers": "tool_evidence",
    "summary": "tool_evidence",
    "result": "tool_evidence",
    "evidence_sources": "source_provenance",
}
RESTORED_DYNARE_FIELDS = ("support_level", "evidence_sources", "suggested_next_tools")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def digest_bytes(value):
    return sha256(value).hexdigest()


def object_digest(value):
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True,
                         separators=(",", ":")).encode("utf-8")
    return digest_bytes(encoded)


def stable_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, default=str)


def require_subset(expected, observed, path="tool_result"):
    if isinstance(expected, dict):
        if not isinstance(observed, dict):
            raise ValueError(f"Expected an object at {path}")
        for key, value in expected.items():
            if key not in observed:
                raise ValueError(f"Original result field was lost at {path}/{key}")
            require_subset(value, observed[key], f"{path}/{key}")
    elif isinstance(expected, list):
        if not isinstance(observed, list) or len(expected) != len(observed):
            raise ValueError(f"Original result list changed at {path}")
        for position, (value, full_value) in enumerate(zip(expected, observed)):
            require_subset(value, full_value, f"{path}/{position}")
    elif expected != observed:
        raise ValueError(f"Original result value changed at {path}")


def require_under_runs(path, label):
    resolved = path.resolve()
    try:
        resolved.relative_to(ROOT / "runs")
    except ValueError as exc:
        raise ValueError(f"{label} must stay under this repository's ignored runs/ directory") from exc
    return resolved


def source_refs(prompt):
    found = []
    seen = set()
    for source_id, start, end, path in SOURCE_REF.findall(prompt):
        row = {"source_id": source_id, "line_range": f"{start}-{end}", "path": path.strip()}
        key = (source_id, row["line_range"], row["path"])
        if key not in seen:
            found.append(row)
            seen.add(key)
    return found


def pointer_escape(value):
    return str(value).replace("~", "~0").replace("/", "~1")


def field_index(value, path=""):
    index = {role: [] for role in sorted(set(ROLE_BY_KEY.values()))}
    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}/{pointer_escape(key)}"
            role = ROLE_BY_KEY.get(key)
            if role:
                index[role].append(child_path)
            nested = field_index(child, child_path)
            for nested_role, paths in nested.items():
                index[nested_role].extend(paths)
    elif isinstance(value, list):
        for position, child in enumerate(value):
            nested = field_index(child, f"{path}/{position}")
            for nested_role, paths in nested.items():
                index[nested_role].extend(paths)
    return index


def normalized_row(row, task, source_rows):
    original_output = row["output"]
    original_output_bytes = original_output.encode("utf-8")
    if digest_bytes(original_output_bytes) != row.get("output_sha256"):
        raise ValueError(f"Original output hash mismatch for {row['id']}")
    if object_digest(row["request"]) != row.get("request_sha256"):
        raise ValueError(f"Original request hash mismatch for {row['id']}")
    if digest_bytes(stable_json(row["raw_result"]).encode("utf-8")) != row.get("raw_result_sha256"):
        raise ValueError(f"Original full-result hash mismatch for {row['id']}")
    payload = json.loads(original_output)
    if not isinstance(payload, dict):
        raise ValueError(f"Expected a JSON object in tool output for {row['id']}")

    source_ref_rows = source_refs(task["prompt"])
    if not source_ref_rows:
        raise ValueError(f"No source references found in the prompt for {row['id']}")
    if {item["source_id"] for item in source_ref_rows} != set(task["source_ids"]):
        raise ValueError(f"Prompt source IDs do not match the bank record for {row['id']}")
    expected_commits = {
        source_rows[source_id]["repository"]: source_rows[source_id]["commit"]
        for source_id in task["source_ids"]
    }
    if row.get("source_commits") != expected_commits:
        raise ValueError(f"Tool source commits do not match the task for {row['id']}")
    repository = row.get("tool_code", {}).get("repository")
    recorded_commit = row.get("tool_code", {}).get("commit")
    if repository in expected_commits and recorded_commit != expected_commits[repository]:
        raise ValueError(f"Tool code revision does not match the task source for {row['id']}")

    native_fields = {}
    if row["tool"] == "dynaremcp_translation_gaps":
        raw = row.get("raw_result")
        if not isinstance(raw, dict):
            raise ValueError(f"DynareMCP full result is missing for {row['id']}")
        require_subset(payload, raw)
        for key in RESTORED_DYNARE_FIELDS:
            if key not in raw or key in payload:
                raise ValueError(f"Expected omitted native Dynare field {key} for {row['id']}")
            native_fields[key] = raw[key]
    elif row["tool"] == "mathdevmcp":
        content = row.get("raw_result", {}).get("content", [])
        if not content or json.loads(content[0]["text"]) != payload:
            raise ValueError(f"MathDevMCP output differs from its saved tool result for {row['id']}")
    else:
        raw = row.get("raw_result")
        if not isinstance(raw, dict):
            raise ValueError(f"Full tool result is missing for {row['id']}")
        if raw != payload:
            raise ValueError(f"Full tool result differs from its visible output for {row['id']}")

    provenance = {
        "tool": row["tool"],
        "repository": row.get("tool_code", {}).get("repository"),
        "recorded_code_commit": row.get("tool_code", {}).get("commit"),
        "runtime_revision": row.get("tool_code", {}).get("runtime_revision"),
        "task_source_commits": expected_commits,
        "request_sha256": row["request_sha256"],
        "original_output_sha256": row["output_sha256"],
    }
    record = {
        "schema_version": "aipostdoc_tool_evidence_envelope.v1",
        "task_id": row["id"],
        "source_references": source_ref_rows,
        "tool_provenance": provenance,
        "tool_result": payload,
        "restored_native_fields": native_fields,
        "field_index": field_index({"tool_result": payload,
                                     "restored_native_fields": native_fields}),
    }
    output = json.dumps(record, ensure_ascii=False, sort_keys=True, indent=2)
    normalized = dict(row)
    normalized.update(
        output=output,
        output_sha256=digest_bytes(output.encode("utf-8")),
        baseline_output_sha256=row["output_sha256"],
        output_projection={
            "profile": "claim_linked_evidence_envelope_v1",
            "fields": ["source_references", "tool_provenance", "tool_result",
                       "restored_native_fields", "field_index"],
        },
    )
    return normalized


def build(source_work, output_path):
    source_work = require_under_runs(source_work, "--source-work")
    output_path = require_under_runs(output_path, "--output")
    if output_path.exists():
        raise FileExistsError(f"Preserving existing output file: {output_path}")
    inputs_path = source_work / "inputs.jsonl"
    manifest_path = source_work / "manifest.json"
    tool_path = source_work / "tool-outputs.jsonl"
    inputs_bytes = inputs_path.read_bytes()
    bank_manifest = read_json(manifest_path)
    if digest_bytes(inputs_bytes) != bank_manifest.get("inputs_sha256"):
        raise ValueError("Bank input bytes differ from the source-pinned manifest")
    inputs = read_jsonl(inputs_path)
    tool_rows = read_jsonl(tool_path)
    task_by_id = {row["id"]: row for row in inputs}
    expected_ids = {row["id"] for row in inputs if row.get("tool") is not None}
    rows_by_id = {row["id"]: row for row in tool_rows}
    if len(rows_by_id) != len(tool_rows) or set(rows_by_id) != expected_ids:
        raise ValueError("Tool records must match all fourteen tool-assigned tasks")
    source_by_id = {row["id"]: row for row in bank_manifest["source_rows"]}
    if len(source_by_id) != len(bank_manifest["source_rows"]):
        raise ValueError("Duplicate source ID in the bank manifest")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    normalized_rows = []
    for task in inputs:
        if task["id"] not in expected_ids:
            continue
        row = rows_by_id[task["id"]]
        if row.get("tool") != task["tool"]:
            raise ValueError(f"Tool route mismatch for {task['id']}")
        normalized_rows.append(normalized_row(row, task, source_by_id))

    with output_path.open("x", encoding="utf-8") as stream:
        for row in normalized_rows:
            stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    normalized_bytes = output_path.read_bytes()
    normalizer_sha = digest_bytes(Path(__file__).read_bytes())
    manifest = {
        "schema_version": "aipostdoc_structured_tool_outputs.v1",
        "status": "complete",
        "source_work": str(source_work),
        "inputs_sha256": digest_bytes(inputs_bytes),
        "source_tool_outputs_sha256": digest_bytes(tool_path.read_bytes()),
        "normalized_tool_outputs": str(output_path),
        "normalized_tool_outputs_sha256": digest_bytes(normalized_bytes),
        "normalizer": str(Path(__file__).relative_to(ROOT)),
        "normalizer_sha256": normalizer_sha,
        "task_count": len(normalized_rows),
        "task_ids": [row["id"] for row in normalized_rows],
        "visible_development_bank": bank_manifest.get("visible_development_bank"),
        "answer_key_materialized_in_run": False,
    }
    manifest_path = output_path.with_suffix(output_path.suffix + ".manifest.json")
    with manifest_path.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    print(json.dumps(manifest, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-work", type=Path, required=True,
                        help="Existing source-pinned run directory containing inputs and tool outputs")
    parser.add_argument("--output", type=Path, required=True,
                        help="New normalized JSONL path under runs/")
    args = parser.parse_args()
    try:
        build(args.source_work, args.output)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
