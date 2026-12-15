"""Run the source-pinned local tool routes and assemble the matched tool input."""

import argparse
from hashlib import sha256
import importlib
import importlib.util
import io
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tarfile
import tempfile
import time
import types

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def stable_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, default=str)


def object_sha256(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":")).encode("utf-8")
    return sha256(data).hexdigest()


def bytes_sha256(value):
    return sha256(value).hexdigest()


def git(repo, *args, binary=False):
    result = subprocess.run(["git", "-C", str(repo), *args], check=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout if binary else result.stdout.decode("utf-8").strip()


def git_blob(repo, commit, path):
    return git(repo, "show", f"{commit}:{path}", binary=True)


def git_tree_hash(repo, commit, path):
    listing = git(repo, "ls-tree", "-r", "-z", commit, "--", path, binary=True)
    return bytes_sha256(listing)


def require_work(path, label):
    resolved = path.resolve()
    try:
        resolved.relative_to(ROOT / "runs")
    except ValueError as exc:
        raise ValueError(f"{label} must stay under the repository's ignored runs/ directory") from exc
    return resolved


def validate_archive_member(member):
    name = PurePosixPath(member.name)
    if name.is_absolute() or ".." in name.parts or member.issym() or member.islnk():
        raise ValueError(f"Unsafe source archive member: {member.name}")
    if not (member.isfile() or member.isdir()):
        raise ValueError(f"Unsupported source archive member: {member.name}")


def extract_git_paths(repo, commit, paths, destination):
    archive_bytes = git(repo, "archive", "--format=tar", commit, *paths, binary=True)
    destination.mkdir(parents=True, exist_ok=False)
    with tarfile.open(fileobj=io.BytesIO(archive_bytes), mode="r:") as archive:
        members = archive.getmembers()
        for member in members:
            validate_archive_member(member)
        archive.extractall(destination, members=members)


def materialize_blob(repo, commit, relative_path, output, expected_sha256):
    data = git_blob(repo, commit, relative_path)
    actual = bytes_sha256(data)
    if actual != expected_sha256:
        raise ValueError(f"Pinned fixture hash mismatch for {relative_path}: {actual}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as stream:
        stream.write(data)
    return actual


def load_pinned_worktree_module(name, repo, commit, relative_path):
    path = repo / relative_path
    source = git_blob(repo, commit, relative_path)
    if path.read_bytes() != source:
        raise ValueError(f"Working-tree module is dirty relative to its pinned commit: {relative_path}")
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = name.rpartition(".")[0]
    sys.modules[name] = module
    exec(compile(source, str(path), "exec"), module.__dict__)
    return module


def clear_modules(prefix):
    for name in tuple(sys.modules):
        if name == prefix or name.startswith(prefix + "."):
            del sys.modules[name]


def source_records_by_id(manifest):
    return {row["id"]: row for row in manifest["source_rows"]}


def task_source_commits(task, source_by_id):
    return {
        source_by_id[source_id]["repository"]: source_by_id[source_id]["commit"]
        for source_id in task["source_ids"]
    }


def make_tool_record(*, task, request, result, source_commits, tool_code,
                     elapsed_seconds, output_text=None, output_projection=None):
    output_text = output_text if output_text is not None else stable_json(result)
    return {
        "id": task["id"],
        "tool": task["tool"],
        "request": request,
        "request_sha256": object_sha256(request),
        "source_commits": source_commits,
        "tool_code": tool_code,
        "collector_sha256": bytes_sha256(Path(__file__).read_bytes()),
        "elapsed_seconds": round(elapsed_seconds, 6),
        "raw_result": result,
        "raw_result_sha256": bytes_sha256(stable_json(result).encode("utf-8")),
        "output_projection": output_projection or {"profile": "full_result"},
        "output": output_text,
        "output_sha256": bytes_sha256(output_text.encode("utf-8")),
    }


def project_translation_result(result):
    """Keep task-relevant analyzer fields while retaining the full result in the sidecar."""
    summary = result.get("summary", {})
    dynare_json = result.get("dynare_json", {})
    diagnostics = result.get("diagnostics", {})
    equations = []
    for row in result.get("equations", []):
        equations.append({
            key: row[key]
            for key in ("id", "tags", "source_text", "translation_status",
                        "required_symbol_offsets", "errors")
            if key in row
        })
    return {
        "operation": result.get("operation"),
        "status": result.get("status"),
        "summary": {
            key: summary[key]
            for key in ("equation_count", "translatable_count", "unsupported_count",
                        "required_symbol_offsets")
            if key in summary
        },
        "model_local_variables": result.get("model_local_variables", []),
        "dynare_json": {
            key: dynare_json[key]
            for key in ("requested", "available", "model_local_variables")
            if key in dynare_json
        },
        "equations": equations,
        "diagnostics": {
            key: diagnostics[key]
            for key in ("errors", "limitations")
            if key in diagnostics
        },
    }


def write_fixture_json(root, relative, value):
    path = root / "local_research" / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


def write_fixture_text(root, relative, value):
    path = root / "local_research" / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding="utf-8")


def write_ra_library(root, *, authors=False):
    source = {
        "paper_id": "version_one", "title": "Monge maps", "status": "available",
        "provenance": {"arxiv_id": "2201.12220v1"},
        "sections": [{"title": "Feasibility", "line": 10, "labels": ["sec:map", "eq:map"],
                      "raw_latex": "A Monge map does not allow mass splitting.\n\nA feasible map may fail to exist."}],
        "equations": [{"raw_latex": "T(x) = y", "line": 12, "labels": ["eq:map"]}],
        "bibliography": [{"key": "sample", "fields": {"title": "Background on maps", "doi": "10.5555/held"}}],
    }
    write_fixture_json(root, "papers/source/records/version_one.json", source)
    write_fixture_json(root, "papers/source/records/version_two.json", {
        **source, "paper_id": "version_two", "provenance": {"arxiv_id": "2201.12220v2"},
    })
    if authors:
        for edition in ("version_one", "version_two"):
            write_fixture_json(root, f"summaries/{edition}.json", {
                "id": edition, "title": "Monge maps", "authors": ["Anna Reid"], "year": 2020,
            })


def file_tree_sha256(root):
    rows = []
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        rows.append({"path": path.relative_to(root).as_posix(), "sha256": bytes_sha256(path.read_bytes())})
    return object_sha256(rows)


def collect(work, manifest, inputs, mathdev_rows):
    source_by_id = source_records_by_id(manifest)
    sources = read_json(HERE / "sources.json")["sources"]
    source_config = {row["id"]: row for row in sources}
    repository_roots = {
        row["repository"]: (ROOT / row["root"]).resolve()
        for row in sources
    }
    repository_commits = {}
    for source in sources:
        previous = repository_commits.setdefault(source["repository"], source["commit"])
        if previous != source["commit"]:
            raise ValueError(f"Mixed pinned commits for {source['repository']}")

    output_path = work / "tool-outputs.jsonl"
    local_path = work / "local-tool-outputs.jsonl"
    attempts_path = work / "tool-attempts.jsonl"
    collection_manifest_path = work / "tool-collection-manifest.json"
    for path in (output_path, local_path, attempts_path, collection_manifest_path):
        if path.exists():
            raise FileExistsError(f"Preserving existing tool run file: {path}")

    dynare_commit = repository_commits["DynareMCP"]
    dynare_repo = repository_roots["DynareMCP"]
    ra_commit = repository_commits["ResearchAssistant"]
    ra_repo = repository_roots["ResearchAssistant"]
    aipost_commit = repository_commits["AIPostDoc"]
    aipost_repo = ROOT

    code_info = {
        "dynaremcp_translation_gaps": {
            "repository": "DynareMCP", "commit": dynare_commit,
            "tree_path": "src/dynaremcp",
            "tree_sha256": git_tree_hash(dynare_repo, dynare_commit, "src/dynaremcp"),
            "execution_copy": "temporary_directory_deleted_after_collection",
        },
        "researchassistant_source_lookup": {
            "repository": "ResearchAssistant", "commit": ra_commit,
            "tree_path": "src/research_assistant",
            "tree_sha256": git_tree_hash(ra_repo, ra_commit, "src/research_assistant"),
            "execution_copy": "temporary_directory_deleted_after_collection",
        },
        "researchassistant_claim_check": {
            "repository": "ResearchAssistant", "commit": ra_commit,
            "tree_path": "src/research_assistant",
            "tree_sha256": git_tree_hash(ra_repo, ra_commit, "src/research_assistant"),
            "execution_copy": "temporary_directory_deleted_after_collection",
        },
        "aipostdoc_checkpoint_check": {
            "repository": "AIPostDoc", "commit": aipost_commit,
            "source_files": {
                "tests/reuse/program/restart.py": source_config["aipostdoc_restart"]["sha256"],
                "tests/reuse/program/master.py": bytes_sha256(git_blob(aipost_repo, aipost_commit, "tests/reuse/program/master.py")),
            },
            "execution_copy": "pinned_git_objects_verified_against_worktree",
        },
        "aipostdoc_route_selector": {
            "repository": "AIPostDoc", "commit": aipost_commit,
            "source_files": {
                "tests/reuse/program/evaluation.py": source_config["aipostdoc_route_logic"]["sha256"],
            },
            "execution_copy": "pinned_git_objects_verified_against_worktree",
        },
    }

    for tool in ("dynaremcp_translation_gaps", "researchassistant_source_lookup",
                 "researchassistant_claim_check"):
        code = code_info[tool]
        code["repository_root"] = str(repository_roots[code["repository"]])

    local_records = []
    attempt_records = []
    with tempfile.TemporaryDirectory(prefix="aipostdoc-benchmark-tools-") as temporary:
        temporary_root = Path(temporary)
        dynare_root = temporary_root / "dynaremcp"
        extract_git_paths(dynare_repo, dynare_commit, ["src/dynaremcp"], dynare_root)
        sys.path.insert(0, str(dynare_root / "src"))
        clear_modules("dynaremcp")
        dynare_tooling = importlib.import_module("dynaremcp.tooling")

        dynare_fixtures = {
            "DM01-A": "dynare_supported_fixture",
            "DM01-B": "dynare_unsupported_fixture",
            "DM02-A": "dynare_medium_nk_fixture",
            "DM02-B": "dynare_medium_nk_fixture",
        }
        for task in inputs:
            if task["id"] not in dynare_fixtures:
                continue
            fixture_source = source_config[dynare_fixtures[task["id"]]]
            # Dynare turns the entry filename into a MATLAB-style function
            # name, so hyphens in task IDs make optional preprocessing fail.
            fixture_name = task["id"].lower().replace("-", "_")
            fixture_path = work / "tool-fixtures" / "dynare" / f"{fixture_name}.mod"
            fixture_sha = materialize_blob(
                dynare_repo, dynare_commit, fixture_source["path"], fixture_path,
                fixture_source["sha256"],
            )
            request = {"model_path": str(fixture_path)}
            if task["id"] == "DM01-B":
                request.update({
                    "output_root": str(work / "tool-artifacts" / "dynare"),
                    "run_label": "DM01-B",
                    "include_dynare_json": True,
                })
            started = time.monotonic()
            try:
                result = dynare_tooling.analyze_translation_gaps_tool(request)
                elapsed = time.monotonic() - started
                projected = project_translation_result(result)
                record = make_tool_record(
                    task=task, request=request, result=result,
                    source_commits=task_source_commits(task, source_by_id),
                    tool_code={**code_info[task["tool"]],
                               "fixture_path": fixture_source["path"],
                               "fixture_source_commit": fixture_source["commit"],
                               "fixture_sha256": fixture_sha},
                    elapsed_seconds=elapsed,
                    output_text=stable_json(projected),
                    output_projection={"profile": "translation_diagnostic_minimal_v1",
                                       "fields": ["operation", "status", "summary",
                                                  "model_local_variables", "dynare_json",
                                                  "equations", "diagnostics"]},
                )
                local_records.append(record)
                attempt_records.append({"id": task["id"], "tool": task["tool"],
                                        "status": "completed", "request_sha256": record["request_sha256"],
                                        "output_sha256": record["output_sha256"],
                                        "elapsed_seconds": record["elapsed_seconds"]})
            except Exception as exc:
                attempt_records.append({"id": task["id"], "tool": task["tool"],
                                        "status": "failed", "request_sha256": object_sha256(request),
                                        "error": repr(exc),
                                        "elapsed_seconds": round(time.monotonic() - started, 6)})
                raise
        sys.path.remove(str(dynare_root / "src"))
        clear_modules("dynaremcp")

        ra_root = temporary_root / "researchassistant"
        extract_git_paths(ra_repo, ra_commit, ["src/research_assistant"], ra_root)
        sys.path.insert(0, str(ra_root / "src"))
        clear_modules("research_assistant")
        research_tasks = importlib.import_module("research_assistant.query.research_tasks")

        ra_cases = [
            ("RA01-A", "source_lookup", "Reid Monge maps", "eq:map", True),
            ("RA01-B", "source_lookup", "2201.12220", "eq:map", False),
            ("RA02-A", "claim_check", "A Monge map allows mass splitting.", "example", False),
            ("RA02-B", "claim_check", "A Monge map allows mass splitting.", "example", False),
        ]
        for task_id, operation, first, second, authors in ra_cases:
            task = next(row for row in inputs if row["id"] == task_id)
            fixture_root = work / "tool-fixtures" / "researchassistant" / task_id
            fixture_root.mkdir(parents=True, exist_ok=False)
            started = time.monotonic()
            try:
                if operation == "source_lookup":
                    write_ra_library(fixture_root, authors=authors)
                    tool_fixture_sha = file_tree_sha256(fixture_root)
                    if task_id == "RA01-A":
                        request = {"function": "research_assistant.query.research_tasks.read_passages",
                                   "paper": first, "passage": second, "root": str(fixture_root)}
                        result = research_tasks.read_passages(first, second, root=fixture_root)
                    else:
                        datacite = "https://doi.org/10.48550/arXiv.2201.12220"
                        request = {"function": "research_assistant.query.research_tasks.read_passages",
                                   "calls": [
                                       {"paper": first, "passage": "mass splitting"},
                                       {"paper": datacite + "v2", "passage": second},
                                   ], "root": str(fixture_root)}
                        base_result = research_tasks.read_passages(first, "mass splitting", root=fixture_root)
                        v2_result = research_tasks.read_passages(datacite + "v2", second, root=fixture_root)
                        result = {"base_identifier": base_result, "explicit_v2": v2_result}
                else:
                    write_ra_library(fixture_root)
                    if task_id == "RA02-A":
                        source_text = "A Monge map allows mass splitting only if water freezes."
                    else:
                        source_text = ("A Monge map allows mass splitting. "
                                       "A Monge map does not allow mass splitting.")
                    write_fixture_text(fixture_root, "papers/extracted/example.txt", source_text)
                    tool_fixture_sha = file_tree_sha256(fixture_root)
                    request = {"function": "research_assistant.query.research_tasks.check_claim",
                               "claim": first, "paper_id": second, "root": str(fixture_root)}
                    result = research_tasks.check_claim(first, second, root=fixture_root)
                elapsed = time.monotonic() - started
                record = make_tool_record(
                    task=task, request=request, result=result,
                    source_commits=task_source_commits(task, source_by_id),
                    tool_code={**code_info[task["tool"]], "fixture_sha256": tool_fixture_sha},
                    elapsed_seconds=elapsed,
                )
                local_records.append(record)
                attempt_records.append({"id": task["id"], "tool": task["tool"],
                                        "status": "completed", "request_sha256": record["request_sha256"],
                                        "output_sha256": record["output_sha256"],
                                        "elapsed_seconds": record["elapsed_seconds"]})
            except Exception as exc:
                attempt_records.append({"id": task["id"], "tool": task["tool"],
                                        "status": "failed",
                                        "request_sha256": object_sha256(request) if "request" in locals() else None,
                                        "error": repr(exc),
                                        "elapsed_seconds": round(time.monotonic() - started, 6)})
                raise
        sys.path.remove(str(ra_root / "src"))
        clear_modules("research_assistant")

    program_root = aipost_repo / "tests/reuse/program"
    sys.path.insert(0, str(program_root))
    master = load_pinned_worktree_module("master", aipost_repo, aipost_commit,
                                         "tests/reuse/program/master.py")
    restart = load_pinned_worktree_module("restart", aipost_repo, aipost_commit,
                                          "tests/reuse/program/restart.py")
    route_logic = load_pinned_worktree_module("evaluation", aipost_repo, aipost_commit,
                                              "tests/reuse/program/evaluation.py")

    for relative in (
        "docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/deliberately_wrong_explanation.json",
        "tests/small/example_answers.json",
    ):
        if (aipost_repo / relative).read_bytes() != git_blob(aipost_repo, aipost_commit, relative):
            raise ValueError(f"Checkpoint fixture is dirty relative to pinned commit: {relative}")

    saved_state = list(restart.edits())[-1]
    delivered_text = saved_state["paragraph"]
    for task in inputs:
        if task["id"] not in {"AP01-A", "AP01-B", "AP02-A", "AP02-B"}:
            continue
        started = time.monotonic()
        if task["id"].startswith("AP01"):
            evaluated = restart.evaluate(saved_state, delivered_text)
            projected = {key: evaluated[key] for key in (
                "latest", "objection", "matches_file", "validation_current", "delivered_sha256")
            }
            request = {
                "function": "restart.evaluate",
                "state": saved_state,
                "delivered_text": delivered_text,
            }
            tool_code = code_info[task["tool"]]
            result = {"operation": "aipostdoc_checkpoint_check", "state_check": projected}
            if task["id"] == "AP01-B":
                report_source = source_config["aipostdoc_reuse_results"]
                report_bytes = git_blob(aipost_repo, aipost_commit, report_source["path"])
                report_line = report_bytes.decode("utf-8").splitlines()[14]
                result["prior_five_store_report"] = report_line.strip()
                result["five_stores_reexecuted"] = False
                tool_code = {**tool_code, "prior_report_sha256": report_source["sha256"]}
        else:
            first, second = (([1, 2], [1, 3]) if task["id"] == "AP02-A" else ([1, 2], []))
            selected = route_logic.route_selection(first, second)
            request = {"function": "evaluation.route_selection",
                       "first_query_hits": first, "second_query_hits": second}
            result = {"operation": "aipostdoc_route_selector", "selected_ids": selected}
        record = make_tool_record(
            task=task, request=request, result=result,
            source_commits=task_source_commits(task, source_by_id),
            tool_code=tool_code,
            elapsed_seconds=time.monotonic() - started,
        )
        local_records.append(record)
        attempt_records.append({"id": task["id"], "tool": task["tool"],
                                "status": "completed", "request_sha256": record["request_sha256"],
                                "output_sha256": record["output_sha256"],
                                "elapsed_seconds": record["elapsed_seconds"]})

    input_by_id = {row["id"]: row for row in inputs}
    mathdev_by_id = {row["id"]: row for row in mathdev_rows}
    if len(mathdev_by_id) != len(mathdev_rows) or set(mathdev_by_id) != {"BF02-A", "BF02-B"}:
        raise ValueError("MathDevMCP results must contain exactly BF02-A and BF02-B")
    for row in mathdev_rows:
        task = input_by_id[row["id"]]
        prior_attempts = row.pop("prior_attempts", [])
        if not isinstance(prior_attempts, list):
            raise ValueError(f"Prior MathDevMCP attempts must be a list for {row['id']}")
        attempt_records.extend(prior_attempts)
        if row.get("tool") != task["tool"]:
            raise ValueError(f"MathDevMCP route mismatch for {row['id']}")
        request_sha = object_sha256(row["request"])
        if row.get("request_sha256") not in (None, request_sha):
            raise ValueError(f"MathDevMCP request hash mismatch for {row['id']}")
        output_sha = bytes_sha256(row["output"].encode("utf-8"))
        if row.get("output_sha256") not in (None, output_sha):
            raise ValueError(f"MathDevMCP output hash mismatch for {row['id']}")
        if row.get("source_commits") != task_source_commits(task, source_by_id):
            raise ValueError(f"MathDevMCP source snapshot mismatch for {row['id']}")
        normalized = {**row, "request_sha256": request_sha, "output_sha256": output_sha,
                      "raw_result_sha256": bytes_sha256(stable_json(row["raw_result"]).encode("utf-8")),
                      "collector_sha256": bytes_sha256(Path(__file__).read_bytes())}
        normalized.setdefault("output_projection", {"profile": "full_result"})
        local_records.append(normalized)
        attempt_records.append({"id": normalized["id"], "tool": normalized["tool"],
                                "status": "completed", "request_sha256": request_sha,
                                "output_sha256": output_sha,
                                "elapsed_seconds": normalized.get("elapsed_seconds")})

    expected_ids = {row["id"] for row in inputs if row.get("tool") is not None}
    by_id = {row["id"]: row for row in local_records}
    if len(by_id) != len(local_records) or set(by_id) != expected_ids:
        raise ValueError(f"Collected tool outputs differ from the fourteen assigned tasks: {set(by_id)}")
    ordered = [by_id[row["id"]] for row in inputs if row["id"] in by_id]
    with local_path.open("x", encoding="utf-8") as stream:
        for row in ordered:
            if row["tool"].startswith("mathdevmcp"):
                continue
            stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    with output_path.open("x", encoding="utf-8") as stream:
        for row in ordered:
            stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    with attempts_path.open("x", encoding="utf-8") as stream:
        for row in attempt_records:
            stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    summary = {
        "status": "complete",
        "tool_output_count": len(ordered),
        "local_tool_output_count": len(local_records) - len(mathdev_rows),
        "mathdevmcp_output_count": len(mathdev_rows),
        "output": str(output_path),
        "output_sha256": bytes_sha256(output_path.read_bytes()),
        "collector_sha256": bytes_sha256(Path(__file__).read_bytes()),
        "attempts": str(attempts_path),
    }
    summary["inputs_sha256"] = bytes_sha256((work / "inputs.jsonl").read_bytes())
    summary["attempts_sha256"] = bytes_sha256(attempts_path.read_bytes())
    with collection_manifest_path.open("x", encoding="utf-8") as stream:
        json.dump(summary, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    print(json.dumps(summary, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--mathdev-results", type=Path, required=True)
    args = parser.parse_args()
    try:
        work = require_work(args.work, "--work")
        mathdev_path = require_work(args.mathdev_results, "--mathdev-results")
        manifest = read_json(work / "manifest.json")
        input_path = work / "inputs.jsonl"
        if bytes_sha256(input_path.read_bytes()) != manifest.get("inputs_sha256"):
            raise ValueError("Bank input bytes differ from the build manifest")
        inputs = read_jsonl(input_path)
        mathdev_rows = read_jsonl(mathdev_path)
        collect(work, manifest, inputs, mathdev_rows)
    except (OSError, subprocess.CalledProcessError, tarfile.TarError, ValueError,
            ImportError, UnicodeDecodeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
