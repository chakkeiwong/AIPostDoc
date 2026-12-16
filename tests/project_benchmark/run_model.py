"""Run a local CPU model on the bank without opening the answer key."""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

QWEN_SHA256 = "6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e"
ROOT = Path(__file__).resolve().parents[2]


def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def digest(path):
    value = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def cpu_model_name():
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.is_file():
        for line in cpuinfo.read_text(encoding="utf-8", errors="replace").splitlines():
            key, separator, value = line.partition(":")
            if separator and key.strip().lower() == "model name" and value.strip():
                return value.strip()
    return platform.processor() or platform.uname().machine


def object_sha256(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":")).encode("utf-8")
    return sha256(data).hexdigest()


def require_under_runs(path, label):
    resolved = path.resolve()
    try:
        resolved.relative_to(ROOT / "runs")
    except ValueError as exc:
        raise ValueError(f"{label} must stay under the repository's ignored runs/ directory") from exc
    return resolved


def index_tools(records, expected_ids):
    tools = {row["id"]: row for row in records}
    if len(tools) != len(records) or tools.keys() != expected_ids:
        raise ValueError("Expected exactly one result per tool-assigned task")
    return tools


def render_prompt(task, tool, case_ids):
    """Keep case identifiers in the saved records and out of the model input."""
    prompt = task["prompt"]
    visible = None
    if tool is not None:
        if tool["id"] != task["id"] or tool["tool"] != task["tool"]:
            raise ValueError(f"Tool route mismatch for {task['id']}")
        visible = tool["output"]
        data = json.loads(visible)
        if not isinstance(data, dict):
            raise ValueError(f"Tool result must be an object for {task['id']}")
        envelope = data.get("schema_version") == "aipostdoc_tool_evidence_envelope.v1"
        if envelope and data.pop("task_id", None) != task["id"]:
            raise ValueError(f"Envelope task mismatch for {task['id']}")
        result = data["tool_result"] if envelope else data
        # ResearchAssistant returns a fixture directory ending in the case ID,
        # once per lookup, including both lookups on the edition task.
        is_lookup = tool["tool"].startswith("researchassistant_")
        if is_lookup:
            for lookup in (result, result.get("base_identifier", {}), result.get("explicit_v2", {})):
                lookup.pop("library_root", None)
        if envelope or is_lookup:
            visible = json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2)
        prompt += "\n\nPreassigned tool output\n" + visible
    if any(case_id in prompt for case_id in case_ids):
        raise ValueError(f"Case ID in rendered prompt for {task['id']}")
    return prompt, visible


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--model-name", required=True)
    parser.add_argument("--model-sha256", required=True)
    parser.add_argument("--source-shard", nargs=2, action="append", default=[],
                        metavar=("PATH", "SHA256"),
                        help="Source GGUF shard to verify and record after merging")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--until", required=True, help="Timezone-aware absolute deadline")
    parser.add_argument("--condition", choices=("model_only", "model_plus_tool"), required=True)
    parser.add_argument("--tool-outputs", type=Path)
    parser.add_argument("--task-id", action="append", default=[],
                        help="Optional task subset for the declared compatibility probe")
    parser.add_argument("--context", type=int, default=4096)
    parser.add_argument("--tokens", type=int, default=512)
    parser.add_argument("--threads", type=int, default=6)
    parser.add_argument("--preflight-only", action="store_true",
                        help="Load the model and check task inputs without generating answers")
    args = parser.parse_args()
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        parser.error("Set CUDA_VISIBLE_DEVICES=-1 before loading the model")
    deadline = datetime.fromisoformat(args.until.replace("Z", "+00:00"))
    if deadline.tzinfo is None or not 0 < deadline.timestamp() - time.time() <= 22 * 3600:
        parser.error("Set a timezone-aware deadline in the next 22 hours")
    args.work = require_under_runs(args.work, "--work")
    args.output = require_under_runs(args.output, "--output")
    model_path = args.model.resolve()
    if not model_path.is_file():
        parser.error(f"Model file is missing: {model_path}")
    actual_digest = digest(model_path)
    if actual_digest != args.model_sha256:
        parser.error(f"Model digest mismatch: expected {args.model_sha256}, got {actual_digest}")
    source_specs = [(Path(path).resolve(), expected) for path, expected in args.source_shard]
    if len({path for path, _ in source_specs}) != len(source_specs):
        parser.error("Each source shard must be listed exactly once")
    source_shards = []
    for path, expected in source_specs:
        if not path.is_file():
            parser.error(f"Source shard is missing: {path}")
        actual = digest(path)
        if actual != expected:
            parser.error(f"Source shard digest mismatch for {path.name}: expected {expected}, got {actual}")
        source_shards.append({"name": path.name, "path": str(path),
                              "sha256": actual, "size_bytes": path.stat().st_size})
    model_file = {"name": model_path.name, "path": str(model_path),
                  "sha256": actual_digest, "size_bytes": model_path.stat().st_size}
    model_bundle_sha256 = object_sha256([{
        "name": model_file["name"], "sha256": model_file["sha256"],
        "size_bytes": model_file["size_bytes"]
    }])
    source_shards_bundle_sha256 = object_sha256([
        {"name": row["name"], "sha256": row["sha256"], "size_bytes": row["size_bytes"]}
        for row in source_shards
    ])
    if args.model_name == "qwen2.5-1.5b-instruct-q4_k_m" and actual_digest != QWEN_SHA256:
        parser.error("The recorded Qwen baseline digest changed")
    input_path = args.work / "inputs.jsonl"
    bank_manifest = json.loads((args.work / "manifest.json").read_text(encoding="utf-8"))
    input_digest = digest(input_path)
    if input_digest != bank_manifest.get("inputs_sha256"):
        parser.error("Bank inputs do not match the source-pinned build manifest")
    input_rows = rows(input_path)
    if len(input_rows) != 16 or len({row["id"] for row in input_rows}) != 16:
        parser.error("Expected the audited sixteen-task bank")
    if any(sha256(row["prompt"].encode("utf-8")).hexdigest() != row.get("prompt_sha256")
           for row in input_rows):
        parser.error("A bank prompt does not match its recorded hash")
    known_ids = {row["id"] for row in input_rows}
    tool_task_ids = {row["id"] for row in input_rows if row.get("tool") is not None}
    tools = {}
    if args.condition == "model_plus_tool":
        if args.tool_outputs is None:
            parser.error("--tool-outputs is required for model_plus_tool")
        args.tool_outputs = require_under_runs(args.tool_outputs, "--tool-outputs")
        try:
            tools = index_tools(rows(args.tool_outputs), tool_task_ids)
        except ValueError as exc:
            parser.error(str(exc))
        source_by_id = {row["id"]: row for row in bank_manifest["source_rows"]}
        for task in input_rows:
            if task.get("tool") is None:
                continue
            tool = tools[task["id"]]
            if tool.get("tool") != task["tool"] or not isinstance(tool.get("output"), str):
                parser.error(f"Tool output contract mismatch at {task['id']}")
            if not isinstance(tool.get("request"), dict):
                parser.error(f"Tool request missing at {task['id']}")
            if object_sha256(tool["request"]) != tool.get("request_sha256"):
                parser.error(f"Tool request hash mismatch at {task['id']}")
            expected_commits = {
                source_by_id[source_id]["repository"]: source_by_id[source_id]["commit"]
                for source_id in task["source_ids"]
            }
            if tool.get("source_commits") != expected_commits:
                parser.error(f"Tool source snapshot mismatch at {task['id']}")
            if sha256(tool["output"].encode("utf-8")).hexdigest() != tool.get("output_sha256"):
                parser.error(f"Tool output hash mismatch at {task['id']}")
    elif args.tool_outputs is not None:
        parser.error("Do not pass tool outputs to the model_only condition")
    if bank_manifest.get("input_variant") == "tool_pointer_citation_instruction_v1":
        if not tools or any(
            t.get("output_projection", {}).get("profile") != "claim_linked_evidence_envelope_v1"
            for t in tools.values()
        ):
            parser.error("The citation instruction requires the structured evidence envelopes")
    manifest_path = args.output.with_suffix(args.output.suffix + ".manifest.json")
    if not args.preflight_only and (args.output.exists() or manifest_path.exists()):
        parser.error(f"Preserving existing output: {args.output}")

    from llama_cpp import Llama

    model = Llama(model_path=str(model_path), chat_format="chatml", n_gpu_layers=0,
                  n_ctx=args.context, n_threads=args.threads,
                  n_threads_batch=args.threads, seed=0, verbose=False)
    schema = {"type": "json_object", "schema": {
        "type": "object",
        "properties": {
            "decision": {"type": "string"},
            "evidence_refs": {"type": "array", "items": {"type": "string"}},
            "uncertainties": {"type": "array", "items": {"type": "string"}},
            "next_check": {"type": "string"},
        },
        "required": ["decision", "evidence_refs", "uncertainties", "next_check"],
        "additionalProperties": False,
    }}
    selected_rows = [row for row in input_rows
                     if args.condition == "model_only" or row.get("tool") is not None]
    if args.task_id:
        if len(set(args.task_id)) != len(args.task_id):
            parser.error("Do not repeat a --task-id")
        unknown_ids = set(args.task_id) - known_ids
        if unknown_ids:
            parser.error(f"Unknown task IDs: {sorted(unknown_ids)}")
        selected_by_id = {row["id"]: row for row in selected_rows}
        missing_ids = set(args.task_id) - set(selected_by_id)
        if missing_ids:
            parser.error(f"Task IDs are not assigned to {args.condition}: {sorted(missing_ids)}")
        selected_rows = [selected_by_id[task_id] for task_id in args.task_id]

    prompts = {}
    prompt_sizes = []
    for row in selected_rows:
        try:
            prompt, visible = render_prompt(row, tools.get(row["id"]), known_ids)
        except (KeyError, TypeError, ValueError) as exc:
            parser.error(str(exc))
        prompts[row["id"]] = (prompt, visible)
        prompt_tokens = len(model.tokenize(prompt.encode("utf-8"), add_bos=False))
        if prompt_tokens + args.tokens + 128 >= args.context:
            parser.error(f"Prompt plus 128-token context margin exceeds context for {row['id']}")
        prompt_sizes.append({"id": row["id"], "tokens": prompt_tokens})
    if args.preflight_only:
        worst = max(prompt_sizes, key=lambda row: row["tokens"])
        print(json.dumps({"status": "preflight_passed", "condition": args.condition,
                          "task_count": len(prompt_sizes), "context": args.context,
                          "output_tokens": args.tokens, "context_margin_tokens": 128,
                          "task_ids": [row["id"] for row in selected_rows],
                          "model_file": model_file,
                          "source_shards": source_shards,
                          "model_bundle_sha256": model_bundle_sha256,
                          "source_shards_bundle_sha256": source_shards_bundle_sha256,
                          "largest_prompt": worst, "prompt_sizes": prompt_sizes}, indent=2))
        return

    manifest = {
        "schema_version": "aipostdoc_project_benchmark_model_run.v1",
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "campaign_deadline": deadline.isoformat(),
        "aipostdoc_commit": subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True
        ).strip(),
        "bank_aipostdoc_commit": bank_manifest["aipostdoc_commit"],
        "inputs_sha256": input_digest,
        "model_runner_sha256": digest(Path(__file__).resolve()),
        "model_name": args.model_name,
        "model_path": str(model_path),
        "model_sha256": actual_digest,
        "model_file": model_file,
        "source_shards": source_shards,
        "model_bundle_sha256": model_bundle_sha256,
        "source_shards_bundle_sha256": source_shards_bundle_sha256,
        "llama_cpp_version": importlib.metadata.version("llama-cpp-python"),
        "condition": args.condition,
        "context": args.context,
        "output_tokens": args.tokens,
        "context_margin_tokens": 128,
        "threads": args.threads,
        "cpu_count": os.cpu_count(),
        "cpu_model": cpu_model_name(),
        "cpu_status": "CPU-only; CUDA hidden before model import",
        "temperature": 0,
        "top_k": 1,
        "top_p": 1.0,
        "seed": 0,
        "gpu_hidden": True,
        "cuda_visible_devices": os.environ["CUDA_VISIBLE_DEVICES"],
        "python": subprocess.check_output([sys.executable, "--version"], text=True).strip(),
        "platform": platform.platform(),
        "working_directory": str(Path.cwd()),
        "input_task_count": len(input_rows),
        "task_count": len(selected_rows),
        "task_ids": [row["id"] for row in selected_rows],
        "prompt_token_counts": prompt_sizes,
        "commands": [{
            "executable": sys.executable,
            "arguments": sys.argv,
            "environment": {"CUDA_VISIBLE_DEVICES": os.environ["CUDA_VISIBLE_DEVICES"]},
            "working_directory": str(Path.cwd()),
        }],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    start_all = time.monotonic()
    manifest["status"] = "running"
    manifest["completed_tasks"] = 0

    def save_manifest():
        with manifest_path.open("w", encoding="utf-8") as stream:
            json.dump(manifest, stream, indent=2, ensure_ascii=False)
            stream.write("\n")

    save_manifest()
    try:
        with args.output.open("x", encoding="utf-8") as output:
            for index, row in enumerate(selected_rows, 1):
                if time.time() >= deadline.timestamp():
                    raise TimeoutError("Campaign deadline reached")
                prompt, visible = prompts[row["id"]]
                tool = tools.get(row["id"])
                prompt_tokens = len(model.tokenize(prompt.encode("utf-8"), add_bos=False))
                prompt_sha = sha256(prompt.encode()).hexdigest()
                model.reset()
                start = time.monotonic()
                response = model.create_chat_completion(
                    messages=[{"role": "user", "content": prompt}],
                    response_format=schema, temperature=0, top_k=1, top_p=1.0,
                    max_tokens=args.tokens, seed=0,
                )
                choice = response["choices"][0]
                record = {
                    "id": row["id"], "pair": row["pair"], "project": row["project"],
                    "condition": args.condition, "prompt_sha256": prompt_sha,
                    "base_prompt_sha256": row["prompt_sha256"],
                    "tool_name": tool["tool"] if tool else None,
                    "tool_request_sha256": tool["request_sha256"] if tool else None,
                    "tool_output_sha256": tool["output_sha256"] if tool else None,
                    "rendered_tool_output_sha256": sha256(visible.encode()).hexdigest() if tool else None,
                    "prompt_tokens_estimate": prompt_tokens,
                    "answer": choice["message"]["content"],
                    "finish_reason": choice["finish_reason"],
                    "usage": response["usage"],
                    "seconds": round(time.monotonic() - start, 3),
                }
                output.write(json.dumps(record, ensure_ascii=False) + "\n")
                output.flush()
                manifest["completed_tasks"] = index
                manifest["latest_finish_reason"] = choice["finish_reason"]
                save_manifest()
                print(index, row["id"], choice["finish_reason"], record["seconds"], flush=True)
        manifest.update(status="complete", elapsed_seconds=round(time.monotonic() - start_all, 3),
                        finished_utc=datetime.now(timezone.utc).isoformat(), output=str(args.output),
                        output_sha256=digest(args.output))
    except BaseException as exc:
        manifest.update(status="partial", elapsed_seconds=round(time.monotonic() - start_all, 3),
                        stopped_utc=datetime.now(timezone.utc).isoformat(), error=repr(exc),
                        output=str(args.output))
        save_manifest()
        raise
    save_manifest()


if __name__ == "__main__":
    main()
