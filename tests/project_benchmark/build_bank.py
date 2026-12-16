"""Build a source-pinned development bank from committed repository objects."""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def git_source(source):
    repo = (ROOT / source["root"]).resolve()
    kind = subprocess.check_output(
        ["git", "-C", str(repo), "cat-file", "-t", source["commit"]], text=True
    ).strip()
    if kind != "commit":
        raise ValueError(f"Pinned revision is not a commit: {source['id']}")
    result = subprocess.run(
        ["git", "-C", str(repo), "show", f"{source['commit']}:{source['path']}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    data = result.stdout
    digest = sha256(data).hexdigest()
    if digest != source["sha256"]:
        raise ValueError(f"Pinned file hash changed for {source['id']}: {digest}")
    current = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
    ).strip()
    dirty = bool(subprocess.check_output(
        ["git", "-C", str(repo), "status", "--porcelain"], text=True
    ).strip())
    return repo, data.decode("utf-8"), {"head": current, "dirty": dirty}


def numbered_excerpt(text, ranges):
    lines = text.splitlines()
    blocks = []
    for start, end in ranges:
        if start < 1 or end < start or end > len(lines):
            raise ValueError(f"Invalid source range {start}-{end} for {len(lines)} lines")
        block = "\n".join(f"{number:04d}: {lines[number - 1]}"
                           for number in range(start, end + 1))
        blocks.append((start, end, block))
    return blocks


def load_contract():
    sources = read_json(HERE / "sources.json")["sources"]
    tasks = read_jsonl(HERE / "tasks.jsonl")
    keys = read_jsonl(HERE / "answer_key.jsonl")
    source_by_id = {row["id"]: row for row in sources}
    task_by_id = {row["id"]: row for row in tasks}
    key_by_id = {row["id"]: row for row in keys}
    if len(source_by_id) != len(sources) or len(task_by_id) != len(tasks) or len(key_by_id) != len(keys):
        raise ValueError("Duplicate source, task, or key identifier")
    if set(task_by_id) != set(key_by_id):
        raise ValueError("Task and answer-key identifiers differ")
    if len(tasks) != 16 or len({row["pair"] for row in tasks}) != 8:
        raise ValueError("Expected eight pairs and sixteen cases")
    for task in tasks:
        forbidden = {"answer", "answer_key", "expected", "must_include", "must_not_claim"}
        if forbidden.intersection(task):
            raise ValueError(f"Evaluator material leaked into task {task['id']}")
        if not task["evidence"]:
            raise ValueError(f"Task has no source evidence: {task['id']}")
        for ref in task["evidence"]:
            if ref["source"] not in source_by_id:
                raise ValueError(f"Unknown source {ref['source']} in {task['id']}")
            if ref["range"] not in source_by_id[ref["source"]]["ranges"]:
                raise ValueError(f"Unknown range {ref['range']} in {task['id']}")
        for source_ref in key_by_id[task["id"]]["source_refs"]:
            source_id, range_id = source_ref.split(":", 1)
            if source_id not in source_by_id or range_id not in source_by_id[source_id]["ranges"]:
                raise ValueError(f"Invalid answer-key source reference {source_ref}")
    pair_sizes = {}
    for task in tasks:
        pair_sizes[task["pair"]] = pair_sizes.get(task["pair"], 0) + 1
    if set(pair_sizes.values()) != {2}:
        raise ValueError("Each task family must have exactly two cases")
    return sources, tasks, keys, source_by_id


def render_inputs(tasks, source_by_id, resolved):
    """Render the solver inputs from the numbered source blocks, without keys."""
    task_lines = []
    for task in tasks:
        blocks = []
        for ref in task["evidence"]:
            source = source_by_id[ref["source"]]
            ranges = source["ranges"][ref["range"]]
            for start, end, block in numbered_excerpt(resolved[ref["source"]], ranges):
                blocks.append(
                    f"[{ref['source']}:{start}-{end} | {source['path']}]\n{block}"
                )
        prompt = (
            "Answer from the evidence below. Do not infer missing results. "
            "Cite source IDs and line numbers for each material claim. "
            "Return a JSON object with decision, evidence_refs, uncertainties, and next_check.\n\n"
            f"Question\n{task['question']}\n\nEvidence\n" + "\n\n".join(blocks)
        )
        task_lines.append({
            "id": task["id"], "pair": task["pair"], "project": task["project"],
            "capabilities": task["capabilities"], "tool": task["tool"],
            "prompt": prompt, "prompt_sha256": sha256(prompt.encode()).hexdigest(),
            "source_ids": sorted({ref["source"] for ref in task["evidence"]}),
        })
    return task_lines


def verified_parent(work):
    """Check the exact parent before varying either tool evidence or instructions."""
    manifest = read_json(work / "manifest.json")
    data = (work / "inputs.jsonl").read_bytes()
    if sha256(data).hexdigest() != manifest.get("inputs_sha256"):
        raise ValueError("Bank input bytes differ from the source-pinned manifest")
    rows = [json.loads(line) for line in data.decode("utf-8").splitlines() if line]
    tasks = read_jsonl(HERE / "tasks.jsonl")
    if len(rows) != 16 or len({row["id"] for row in rows}) != 16:
        raise ValueError("Expected sixteen unique task IDs")
    if {row["id"] for row in rows} != {task["id"] for task in tasks}:
        raise ValueError("Bank task IDs differ from the source task contract")
    sources = read_json(HERE / "sources.json")["sources"]
    by_id = {s["id"]: s for s in sources}
    recorded = manifest["source_rows"]
    if len(recorded) != len(by_id) or {r["id"] for r in recorded} != by_id.keys():
        raise ValueError("Bank source IDs differ from the source contract")
    for row in recorded:
        if any(row[key] != by_id[row["id"]][key]
               for key in ("repository", "commit", "path", "sha256")):
            raise ValueError(f"Bank source mismatch for {row['id']}")
    resolved = {s["id"]: git_source(s)[1] for s in sources}
    if rows != render_inputs(tasks, by_id, resolved):
        raise ValueError("Bank tasks, prompts or source lines differ from the pinned inputs")
    return manifest, rows


def build(work):
    work = work.resolve()
    try:
        work.relative_to(ROOT / "runs")
    except ValueError as exc:
        raise ValueError("Run outputs must stay under the ignored repository runs/ directory") from exc
    if work.exists():
        raise FileExistsError(f"Preserving existing run directory: {work}")
    sources, tasks, keys, source_by_id = load_contract()
    work.mkdir(parents=True)
    (work / "source_excerpts").mkdir()
    resolved = {}
    repository_states = {}
    source_records = []
    for source in sources:
        repo, text, state = git_source(source)
        resolved[source["id"]] = text
        repository_states[source["repository"]] = state
        output = work / "source_excerpts" / f"{source['id']}.txt"
        with output.open("x", encoding="utf-8") as stream:
            stream.write(f"{source['repository']} {source['commit']}:{source['path']}\n")
            stream.write(f"sha256={source['sha256']}\n\n")
            for range_name, spans in source["ranges"].items():
                stream.write(f"[{range_name}]\n")
                for start, end, block in numbered_excerpt(text, spans):
                    stream.write(f"{source['id']}:{start}-{end}\n{block}\n")
        source_records.append({
            "id": source["id"], "repository": source["repository"],
            "commit": source["commit"], "path": source["path"],
            "sha256": source["sha256"], "license_status": source["license_status"],
            "materialized_excerpt": str(output.relative_to(work)),
        })

    task_lines = render_inputs(tasks, source_by_id, resolved)
    with (work / "inputs.jsonl").open("x", encoding="utf-8") as stream:
        for row in task_lines:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
    manifest = {
        "schema_version": "aipostdoc_project_benchmark_run.v1",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "aipostdoc_commit": subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True
        ).strip(),
        "builder_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "task_contract_sha256": sha256((HERE / "tasks.jsonl").read_bytes()).hexdigest(),
        "source_contract_sha256": sha256((HERE / "sources.json").read_bytes()).hexdigest(),
        "repository_states_at_build": repository_states,
        "source_rows": source_records,
        "task_count": len(task_lines),
        "pair_count": len({row["pair"] for row in task_lines}),
        "visible_development_bank": True,
        "answer_key_path": "tests/project_benchmark/answer_key.jsonl",
        "answer_key_sha256": sha256((HERE / "answer_key.jsonl").read_bytes()).hexdigest(),
        "answer_key_materialized_in_run": False,
        "inputs_sha256": sha256((work / "inputs.jsonl").read_bytes()).hexdigest(),
    }
    with (work / "manifest.json").open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    print(json.dumps({"work": str(work), "tasks": len(task_lines), "pairs": manifest["pair_count"]}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    args = parser.parse_args()
    try:
        build(args.work)
    except (OSError, subprocess.CalledProcessError, UnicodeDecodeError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
