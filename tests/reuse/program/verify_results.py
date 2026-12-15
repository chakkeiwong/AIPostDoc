"""Check the dated result from the checkout with only Python's standard library."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from evaluation import answerability_expected, citation_check
from master import GROUPS, HERE, ROOT, registry
from model import load_inputs, make_prompt, tasks
from open_rerun import DEFINITION
from prepare import prepare
from route_controls import controls

RESULT = ROOT / "docs/AIpostdoc/results/reuse_2026_12_15"
EVIDENCE = RESULT / "evidence"
SCORES = RESULT / "comparison_final"
LOGS = EVIDENCE / "recordings"


def read(path):
    return json.loads(path.read_text())


def lines(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_sources():
    sources = registry()
    checked = read(EVIDENCE / "source_checks.json")
    require(sources.keys() == checked.keys(), "Source inventory changed")
    decisions = re.findall(r"^\| ([a-z0-9_]+) \| ", (RESULT / "tool_decisions.md").read_text(), re.M)
    require(Counter(decisions) == Counter(sources.keys()), "Expected one disposition per source ID")
    for name, row in sources.items():
        if "revision" in row:
            for field in ("revision", "sha256", "license_sha256"):
                require(checked[name].get(field) == row.get(field), f"Source drift in {name}/{field}")
        else:
            require(checked[name]["access"] == row["status"], f"Missing access limitation for {name}")
    envs = read(HERE / "locks/environment_manifest.json")["python_environments"]
    require(envs.keys() == GROUPS.keys(), "Unrecorded environment")
    clean = EVIDENCE / "clean_locks"
    captured = read(clean / "environment_manifest.json")["python_environments"]
    require(captured.keys() == GROUPS.keys(), "Fresh environment list changed")
    for name, record in envs.items():
        lock = (HERE / "locks" / record["lock"]).read_bytes()
        require(sha256(lock).hexdigest() == record["lock_sha256"], f"Lock mismatch for {name}")
        fresh_record = captured[name]
        fresh_lock = (clean / fresh_record["lock"]).read_bytes()
        require(fresh_record["dependency_check"] == "passed" and
                fresh_record["python"] == record["python"] and
                fresh_lock == lock and
                fresh_record["lock_sha256"] == record["lock_sha256"],
                f"Fresh package environment differs from its original lock: {name}")
    print(f"{len(sources)} dispositions, {len(envs)} version locks")


def check_answers():
    with TemporaryDirectory() as tmp:
        prepare(Path(tmp))
        inputs = load_inputs(Path(tmp))
    key = read(HERE.parent / "key.json")
    original = read(HERE.parent / "baseline.json")
    require(read(LOGS / "replay.json") == original, "Baseline changed")
    expected = {(task, mode, label): (content, instruction)
                for task, mode, label, content, instruction, _ in tasks(inputs)}
    for budget in (160, 320):
        rows = lines(LOGS / f"matched-01/{budget}.jsonl")
        ids = [(r["task"], r["mode"], r["label"]) for r in rows]
        require(Counter(ids) == Counter(expected.keys()), "Unmatched model tasks")
        for row, identity in zip(rows, ids, strict=True):
            require(row["limit"] == budget and row["prompt"] == make_prompt(identity[1], *expected[identity]),
                    f"Wrong prompt or limit for {identity}")
        for arm in ("plain", "checklist"):
            proper = {}
            for row in rows:
                if row["mode"] != arm or row["task"] != "choice":
                    continue
                case, order = row["label"].split("/")
                response = json.loads(row["answer"]) if row["finish"] == "stop" else {}
                correct = key[case]["reference_answer"]
                if order == "ba":
                    correct = {"A": "B", "B": "A"}[correct]
                proper[case, order] = (response.get("response") == correct and
                                       set(response.get("evidence", [])) == set(key[case]["evidence"]))
            passes = sum(all(proper[name[:-1] + variant, order] for order in ("ab", "ba") for variant in "ab")
                         for name in key if name.endswith("_a"))
            result = read(SCORES / "local_comparison.json")[str(budget)]["arms"][arm]
            require(result["choice"]["joint"]["pairs"] == passes, "Choice outcome mismatch")
    queries = {(r["mode"], r["label"]): r for r in rows if r["task"] == "query"}
    repeated = lines(EVIDENCE / "query-replay-01.jsonl")
    require(Counter((r["arm"], r["label"]) for r in repeated) == Counter(queries.keys()), "Query replay missing")
    for row in repeated:
        require(all(row[k] == queries[row["arm"], row["label"]][k]
                    for k in ("prompt", "limit", "answer", "finish")), "Regenerated search differs")
    open_rows = lines(LOGS / "matched-01/open-320.jsonl")
    expected_open = {(arm, label) for task, arm, label in expected if task == "advice"}
    require(Counter((r["arm"], r["label"]) for r in open_rows) == Counter(expected_open), "Advice set changed")
    for row in open_rows:
        text, instruction = expected["advice", row["arm"], row["label"]]
        require(row["prompt"] == make_prompt(row["arm"], text, instruction + DEFINITION), "Open prompt changed")
    routes = lines(LOGS / "matched-02/route-balanced-320.jsonl")
    require(controls(routes, key) == read(SCORES / "route_controls.json"), "Equal-budget control mismatch")
    cases = {row["id"]: row for row in inputs["choice"] if row["order"] == "ab"}
    for row in routes:
        query = json.loads(queries[row["arm"], row["id"][:-2]]["answer"])
        require(row["queries"] == [query["first"], query["second"]], "Search transcript mismatch")
        case = cases[row["id"]]
        shown = "\n".join(f"[{i}] {case['passages'][i - 1]}" for i in row["selected"])
        require(row["prompt"].split("\n", 1)[1] == case["question"] + "\n" + shown, "Routed input mismatch")
    for label, log in (("open_clarified", open_rows), ("pipeline_route_balanced", routes)):
        summaries = read(SCORES / f"{label}.json")
        worksheet = lines(SCORES / f"{label}_reader_review.jsonl")
        indexed = {(r["arm"], r["route"], r["id"]): r for r in worksheet}
        require(len(indexed) == len(log) == len(worksheet), "Incomplete worksheet")
        counts = {name: Counter() for name in summaries}
        for row in log:
            route = row.get("route")
            identity = row["arm"], route, row.get("label", row.get("id"))
            item = indexed[identity]
            if route:
                group, case_id, shown = "fresh_retrieval", row["id"], row["selected"]
            else:
                group, case_id = row["label"].split("/")
                source = next(c for c in inputs[group] if c["id"] == case_id)
                shown = list(map(int, source["passages"]))
            enough = answerability_expected(group, case_id, shown, key)
            required = [1, 2] if group == "transfer" else key[case_id]["evidence"]
            answer = json.loads(row["answer"]) if row["finish"] == "stop" else {}
            cited = citation_check(answer.get("citations", []), shown, required)
            require(item["shown_passages"] == shown and item["citation_checks"] == cited and
                    item["expected_answerable"] == ("yes" if enough else "no") and
                    item["finish"] == row["finish"] and item["answerable"] == answer.get("answerable", "incomplete") and
                    item["citations"] == answer.get("citations", []) and
                    all(item[k] == answer.get(k, "") for k in ("explanation", "next_action")),
                    f"Worksheet drift at {identity}")
            total = counts[row["arm"] + ("/" + route if route else "")]
            total["n"] += 1
            total["complete"] += row["finish"] == "stop"
            total["answerability_correct"] += item["answerable"] == item["expected_answerable"]
            total["citation_shown_only"] += cited["shown_only"]
            total["citations_include_all_required"] += cited["complete_support"]
        for name, fields in counts.items():
            require(all(summaries[name][k] == v for k, v in fields.items()), f"Scoring drift for {name}")
    print(f"{len(expected) * 2} matched calls, {len(open_rows)} clarified replies, {len(routes)} routed replies")


def check_components():
    for name in ("setup", "smoke", "smoke-offline", "score"):
        manifest = read(EVIDENCE / f"{name}_manifest.json")
        require(manifest["gpu_hidden"] and manifest["status"] == "passed" and manifest["commands"] and
                all(c["status"] == "passed" for c in manifest["commands"]), f"Incomplete {name} replay")
    for name in ("graph", "autogen", "framework", "crew", "evo"):
        x = read(EVIDENCE / f"components/restart/{name}.json")
        require(x["latest"] and x["objection"] and x["matches_file"] and
                not x["validation_current"] and not x["changed_file_matches"], f"Restart mismatch {name}")
    rules = read(EVIDENCE / "components/rules.json")
    require(rules["trends_a"]["pause"] and not rules["trends_b"]["pause"] and
            rules["inside"]["meets_range"] is True and rules["outside"]["meets_range"] is False and
            rules["unknown"]["meets_range"] is None, "Explicit rule controls changed")
    source = read(EVIDENCE / "components/source-checks.json")
    require(source["paperorchestra"]["with_known_error"] == 50.0 and
            source["paperorchestra"]["extraction_omits_error"] == 100.0 and
            source["closure"]["marked_control_rejected"] and
            source["ambifc"]["entropy_error"] == 0.0 and
            source["ambifc"]["distribution_error"] == 1.0, "Source-function control changed")
    print("Replay manifests and restart controls verified")


if __name__ == "__main__":
    check_sources()
    check_answers()
    check_components()
