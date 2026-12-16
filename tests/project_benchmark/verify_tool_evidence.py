"""Replay the December tool prompts and check saved responses without inference."""

import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import subprocess

from build_bank import HERE, ROOT, read_json, read_jsonl, verified_parent
from prepare_tool_pointer_prompts import NEW_INSTRUCTION, OLD_INSTRUCTION
from run_model import digest, index_tools, render_prompt
from structure_tool_outputs import RESTORED_DYNARE_FIELDS, source_refs


def check(condition, message):
    if not condition:
        raise ValueError(message)


def text_digest(value):
    return sha256(value.encode()).hexdigest()


def pointer_counts(answer, envelope):
    """Count whole JSON Pointer strings separately from free-form prose."""
    from jsonpointer import JsonPointerException, resolve_pointer

    indexed = {p for paths in envelope["field_index"].values() for p in paths}
    counts = {"evidence_refs": Counter(), "other": Counter()}
    for name, value in answer.items():
        for ref in value if isinstance(value, list) else [value]:
            if not ref.startswith("/"):
                continue
            try:
                resolve_pointer(envelope, ref)
                kind = "indexed" if ref in indexed else "unlisted"
            except JsonPointerException:
                kind = "missing"
            counts["evidence_refs" if name == "evidence_refs" else "other"][kind] += 1
    return counts


def checked_answers(path, manifest, ids, allow_partial=False, interrupted=False):
    records = read_jsonl(path)
    check(manifest["task_ids"] == ids and manifest["task_count"] == len(ids),
          f"Wrong task assignment in {path}")
    check([row["id"] for row in records] == ids[:len(records)]
          and manifest["completed_tasks"] == len(records), f"Wrong completion order or count in {path}")
    if manifest["status"] == "complete":
        check(len(records) == len(ids) and digest(path) == manifest["output_sha256"],
              f"Incomplete or changed output in {path}")
    else:
        check(allow_partial and interrupted
              and manifest["status"] in ("partial", "running"),
              f"Expected a completed run or a recorded interruption in {path}")
    for row in records:
        answer = json.loads(row["answer"])
        check(row["finish_reason"] == "stop"
              and set(answer) == {"decision", "next_check", "evidence_refs", "uncertainties"}
              and all(isinstance(answer[k], str) for k in ("decision", "next_check"))
              and all(isinstance(answer[k], list) and all(isinstance(x, str) for x in answer[k])
                      for k in ("evidence_refs", "uncertainties")), f"Invalid answer in {path} at {row['id']}")
    return records


def check_envelope_record(original, observed, task, sources):
    """Verify a saved envelope against its source row without rerunning its normalizer."""
    envelope = json.loads(observed["output"])
    check(observed["output_sha256"] == text_digest(observed["output"]),
          f"Normalized output digest mismatch at {task['id']}")
    check(observed["baseline_output_sha256"] == original["output_sha256"],
          f"Baseline output digest mismatch at {task['id']}")
    for key, value in original.items():
        if key not in {"output", "output_sha256", "output_projection"}:
            check(observed.get(key) == value, f"Original tool record changed at {task['id']}:{key}")
    check(envelope.get("schema_version") == "aipostdoc_tool_evidence_envelope.v1"
          and envelope.get("tool_result") == json.loads(original["output"]),
          f"Envelope changed the original tool result at {task['id']}")
    check(envelope.get("source_references") == source_refs(task["prompt"]),
          f"Envelope source references changed at {task['id']}")
    expected_commits = {
        sources[source_id]["repository"]: sources[source_id]["commit"]
        for source_id in task["source_ids"]
    }
    provenance = envelope.get("tool_provenance", {})
    check(provenance.get("task_source_commits") == expected_commits
          and provenance.get("tool") == original["tool"]
          and provenance.get("request_sha256") == original["request_sha256"]
          and provenance.get("original_output_sha256") == original["output_sha256"],
          f"Envelope provenance changed at {task['id']}")
    tool_code = original.get("tool_code", {})
    check(provenance.get("repository") == tool_code.get("repository")
          and provenance.get("recorded_code_commit") == tool_code.get("commit")
          and provenance.get("runtime_revision") == tool_code.get("runtime_revision"),
          f"Tool revision provenance changed at {task['id']}")
    full = original.get("raw_result")
    restored = ({key: full[key] for key in RESTORED_DYNARE_FIELDS}
                if original["tool"] == "dynaremcp_translation_gaps" else {})
    check(envelope.get("restored_native_fields") == restored,
          f"Restored native tool fields changed at {task['id']}")
    check(observed.get("output_projection", {}).get("profile") == "claim_linked_evidence_envelope_v1",
          f"Unexpected envelope profile at {task['id']}")
    return envelope


def verify(project, evidence, matched):
    from jsonpointer import resolve_pointer

    bank = project / "bank-05"
    parent, inputs = verified_parent(bank)
    check(digest(HERE / "answer_key.jsonl") == parent["answer_key_sha256"], "Scoring key changed")
    ids = {r["id"] for r in inputs}
    tasks = {r["id"]: r for r in inputs if r["tool"]}
    sources = {s["id"]: s for s in parent["source_rows"]}
    raw = index_tools(read_jsonl(bank / "tool-outputs.jsonl"), tasks.keys())
    structured = evidence / "envelope-01/structured-tool-outputs.jsonl"
    provenance = read_json(Path(str(structured) + ".manifest.json"))
    check(digest(bank / "tool-outputs.jsonl") == provenance["source_tool_outputs_sha256"]
          and digest(structured) == provenance["normalized_tool_outputs_sha256"]
          and provenance["inputs_sha256"] == parent["inputs_sha256"], "Tool input files changed")
    envelopes = index_tools(read_jsonl(structured), tasks.keys())
    pointer_file = evidence / "pointer-01/bank-07/inputs.jsonl"
    variant = read_jsonl(pointer_file)
    expected = []
    for row in inputs:
        if row["tool"]:
            prompt = row["prompt"].replace(OLD_INSTRUCTION, NEW_INSTRUCTION, 1)
            row = dict(row, prompt=prompt, prompt_sha256=text_digest(prompt))
        expected.append(row)
    check(variant == expected, "Citation variant changed beyond the instruction")
    citation = {r["id"]: r for r in variant if r["tool"]}

    fields = 0
    for key, task in tasks.items():
        original = check_envelope_record(raw[key], envelopes[key], task, sources)
        visible = json.loads(render_prompt(task, envelopes[key], ids)[1])
        check(visible["tool_result"] == json.loads(render_prompt(task, raw[key], ids)[1]),
              f"Different visible tool facts at {key}")
        for paths in original["field_index"].values():
            for pointer in paths:
                check(resolve_pointer(original, pointer) == resolve_pointer(visible, pointer),
                      f"Changed field at {key} {pointer}")
                fields += 1

    pair = read_json(matched / "paired-manifest.json") if matched else None
    if pair is not None:
        check(pair["status"] in ("complete", "partial"),
              "Paired run does not have a terminal outer status")
        if pair["status"] == "partial":
            started = datetime.fromisoformat(pair["started_utc"]).timestamp()
            deadline = datetime.fromisoformat(pair["deadline_utc"]).timestamp()
            elapsed = pair.get("elapsed_seconds")
            check(pair.get("error") == "KeyboardInterrupt()"
                  and isinstance(elapsed, (int, float))
                  and 0 < elapsed <= 2460
                  and started + elapsed <= deadline + 1,
                  "Partial paired run lacks interruption evidence")

    runs = {
        "original_raw": (project / "7b-full-01/qwen-model-plus-tool.jsonl", raw),
        "original_envelope": (evidence / "envelope-01/qwen-model-plus-envelope.jsonl", envelopes),
        "citation": (evidence / "pointer-01/qwen-model-plus-envelope-pointer.jsonl", envelopes),
    }
    if matched:
        runs.update(raw=(matched / "raw.jsonl", raw), envelope=(matched / "envelope.jsonl", envelopes))
        check([r["id"] for r in pair["pairs"]] == list(tasks)
              and sum(r["fields"] for r in pair["pairs"]) == fields
              and pair["tool_sha256"] == {"raw": provenance["source_tool_outputs_sha256"],
                                          "envelope": digest(structured)}, "Paired launch inputs changed")
        for task, entry in zip(tasks.values(), pair["pairs"]):
            for arm, records in (("raw", raw), ("envelope", envelopes)):
                prompt, _ = render_prompt(task, records[task["id"]], ids)
                check(text_digest(prompt) == entry[arm], f"Paired prompt changed for {task['id']}")
    result = {"indexed_fields_checked": fields, "runs": {}}
    settings = None
    for name, (path, tools) in runs.items():
        repaired = name in ("raw", "envelope")
        manifest = read_json(Path(str(path) + ".manifest.json"))
        config = {k: manifest[k] for k in (
            "model_sha256", "source_shards_bundle_sha256", "llama_cpp_version", "cpu_model",
            "context", "output_tokens", "temperature", "top_k", "top_p", "threads", "seed",
            "gpu_hidden", "cuda_visible_devices", "python", "condition")}
        settings = settings or config
        check(config == settings and config["gpu_hidden"] and config["cuda_visible_devices"] == "-1",
              f"Model or settings mismatch for {name}")
        expected_digest = digest(pointer_file) if name == "citation" else parent["inputs_sha256"]
        check(manifest["inputs_sha256"] == expected_digest, f"Different bank for {name}")
        if repaired:
            check(manifest["bank_aipostdoc_commit"] == parent["aipostdoc_commit"]
                  and manifest["aipostdoc_commit"] == pair["git"]
                  and manifest["campaign_deadline"] == pair["deadline_utc"],
                  f"Different execution, bank or deadline for {name}")
            runner = subprocess.check_output(
                ["git", "-C", str(ROOT), "show", f"{pair['git']}:tests/project_benchmark/run_model.py"])
            check(manifest["model_runner_sha256"] == sha256(runner).hexdigest(),
                  f"Runner differs from recorded commit for {name}")
        records = checked_answers(
            path, manifest, list(tasks), allow_partial=repaired,
            interrupted=bool(repaired and pair and pair["status"] == "partial"),
        )
        counts = {"evidence_refs": Counter(), "other": Counter()}
        labeled, cited = [], []
        for row in records:
            key = row["id"]
            task = citation[key] if name == "citation" else tasks[key]
            tool = tools[key]
            if repaired:
                prompt, visible = render_prompt(task, tool, ids)
                check(row["rendered_tool_output_sha256"] == text_digest(visible),
                      f"Rendered tool output mismatch at {name} {key}")
            else:
                visible = tool["output"]
                prompt = task["prompt"] + "\n\nPreassigned tool output\n" + visible
            check(row["base_prompt_sha256"] == task["prompt_sha256"]
                  and row["prompt_sha256"] == text_digest(prompt)
                  and row["tool_request_sha256"] == tool["request_sha256"]
                  and row["tool_output_sha256"] == tool["output_sha256"]
                  and row["tool_name"] == task["tool"], f"Input mismatch at {name} {key}")
            if any(case_id in prompt for case_id in ids):
                labeled.append(key)
            if tools is envelopes:
                pointers = pointer_counts(json.loads(row["answer"]), json.loads(visible))
                for group, counter in pointers.items():
                    counts[group].update(counter)
                if pointers["evidence_refs"]["indexed"]:
                    cited.append(key)
        result["runs"][name] = dict(
            status=manifest["status"], output_sha256=digest(path), completed=len(records),
            missing=list(tasks)[len(records):], labeled=labeled,
            tokens={k: sum(row["usage"][k] for row in records)
                    for k in ("prompt_tokens", "completion_tokens")},
            pointers=counts, cases_with_indexed_reference=cited,
        )
    if matched:
        missing = set(result["runs"]["raw"]["missing"] + result["runs"]["envelope"]["missing"])
        result["paired_cases"] = [key for key in tasks if key not in missing]
        check(pair["status"] == ("partial" if missing else "complete"),
              "Paired run status differs from completion records")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=ROOT / "runs/aipostdoc_real_project_benchmark_2026-12-16")
    parser.add_argument("--evidence", type=Path, default=ROOT / "runs/aipostdoc_claim_linked_tool_evidence_2026-12-16")
    parser.add_argument("--matched", type=Path, help="Include the repaired paired run")
    args = parser.parse_args()
    try:
        from jsonpointer import JsonPointerException
    except ImportError:
        parser.error("Use the cached Inspect environment with jsonpointer, as described in README.md")
    try:
        report = verify(args.project, args.evidence, args.matched)
    except (ValueError, KeyError, TypeError, OSError, JsonPointerException, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    return int(any(run["status"] != "complete" for run in report["runs"].values()))


if __name__ == "__main__":
    raise SystemExit(main())
